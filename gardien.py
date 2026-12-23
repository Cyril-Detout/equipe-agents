#!/usr/bin/env python3
"""Le gardien : relit la mémoire d'une équipe d'agents IA et bloque ce qui cloche.

Usage :
    python3 gardien.py exemples/sain
    python3 gardien.py exemples/casse

Sortie : 0 si tout va bien, 1 s'il y a au moins un problème, 2 si le dossier n'existe pas.
Aucune dépendance : Python 3.10 ou plus suffit.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RUBRIQUES = ("Rôle", "Outils", "Limites")      # une fiche d'agent sans limites écrites est refusée
STATUTS = {"ouvert", "traite"}
LIGNE_MAX = 200                                 # l'état se lit à chaque session : une ligne = un fait
LIEN = re.compile(r"\[[^\]]*\]\(([^)#\s]+)[^)]*\)")
FAIT = re.compile(r"^- \[x\] (?P<tache>.+)$", re.M)
PREUVE = re.compile(r"→ preuve : \[[^\]]+\]\([^)]+\)")


def liens_morts(base: Path) -> list[str]:
    """Un lien vers un fichier absent envoie le prochain agent dans le mur."""
    soucis = []
    for doc in sorted(base.rglob("*.md")):
        for cible in LIEN.findall(doc.read_text(encoding="utf-8")):
            if "://" in cible or cible.startswith("mailto:"):
                continue
            if not (doc.parent / cible).exists():
                soucis.append(f"{doc.relative_to(base)} : lien mort vers {cible}")
    return soucis


def agents_sans_limites(base: Path) -> list[str]:
    """Chaque agent a un rôle, des outils et des limites, tous écrits."""
    soucis = []
    for fiche in sorted((base / "agents").glob("*.md")):
        texte = fiche.read_text(encoding="utf-8")
        for rubrique in RUBRIQUES:
            bloc = re.search(rf"^## {rubrique}\n(.*?)(?=^## |\Z)", texte, re.M | re.S)
            if not bloc or not bloc[1].strip():
                soucis.append(f"agents/{fiche.name} : rubrique « {rubrique} » absente ou vide")
    return soucis


def fait_sans_preuve(base: Path) -> list[str]:
    """Une tâche cochée doit pointer vers sa preuve."""
    taches = base / "TACHES.md"
    if not taches.exists():
        return ["TACHES.md : fichier absent"]
    return [f"TACHES.md : « {m['tache'][:60]} » est cochée sans preuve"
            for m in FAIT.finditer(taches.read_text(encoding="utf-8")) if not PREUVE.search(m["tache"])]


def etat_trop_long(base: Path) -> list[str]:
    """L'état est un sommaire, pas une archive."""
    etat = base / "ETAT.md"
    if not etat.exists():
        return ["ETAT.md : fichier absent"]
    return [f"ETAT.md ligne {n} : {len(l)} caractères, {LIGNE_MAX} au maximum"
            for n, l in enumerate(etat.read_text(encoding="utf-8").splitlines(), 1) if len(l) > LIGNE_MAX]


def relais_incomplets(base: Path) -> list[str]:
    """Un message sans destinataire connu ou sans statut n'arrive jamais."""
    connus = {f.stem for f in (base / "agents").glob("*.md")} | {"humain"}
    soucis = []
    for msg in sorted((base / "relais").glob("*.md")):
        champs = dict(re.findall(r"^(de|a|statut) : (.+)$", msg.read_text(encoding="utf-8"), re.M))
        for qui in ("de", "a"):
            if champs.get(qui) not in connus:
                soucis.append(f"relais/{msg.name} : « {qui} » inconnu ({champs.get(qui, 'absent')})")
        if champs.get("statut") not in STATUTS:
            soucis.append(f"relais/{msg.name} : statut invalide ({champs.get('statut', 'absent')})")
    return soucis


CONTROLES = {
    "Liens": liens_morts,
    "Fiches d'agents": agents_sans_limites,
    "Preuves": fait_sans_preuve,
    "État": etat_trop_long,
    "Relais": relais_incomplets,
}


def controler(base: Path) -> dict[str, list[str]]:
    return {nom: f(base) for nom, f in CONTROLES.items()}


def main(argv: list[str]) -> int:
    base = Path(argv[1]) if len(argv) > 1 else Path("exemples/sain")
    if not base.is_dir():
        print(f"Dossier introuvable : {base}", file=sys.stderr)
        return 2
    resultats = controler(base)
    for nom, soucis in resultats.items():
        print(f"{'✅' if not soucis else '❌'} {nom}")
        for souci in soucis:
            print(f"   {souci}")
    total = sum(map(len, resultats.values()))
    print("\nTout est en ordre." if not total else f"\n{total} problème(s) à corriger.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
