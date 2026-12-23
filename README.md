# Une équipe d'agents IA qui rend des comptes

Des agents IA vont vite, mais ils oublient, se contredisent et disent parfois « c'est fait » alors que non.
Ce dépôt montre, en petit, comment je les encadre : **une mémoire commune, des limites écrites, et un gardien qui bloque ce qui n'est pas prouvé.**

> Projet de démonstration. L'exemple (une boulangerie) est inventé.

## Essayer en 30 secondes

Il faut seulement Python 3.10 ou plus.

```bash
python3 gardien.py exemples/sain
python3 gardien.py exemples/casse
```

Le premier dossier passe. Le second contient une erreur de chaque sorte, et le gardien les trouve toutes.

## Comment ça marche

```mermaid
flowchart LR
  H[Humain : cadre et décide] --> M[(Mémoire commune)]
  M --> A[Agents : un rôle, des limites]
  A --> G{Gardien}
  G -- prouvé --> M
  G -- pas prouvé --> A
```

| Fichier | À quoi il sert |
|---|---|
| `ETAT.md` | Où on en est. Lu en premier, donc court |
| `TACHES.md` | Une tâche cochée pointe vers sa preuve |
| `agents/` | Une fiche par agent : rôle, outils, limites |
| `relais/` | Les messages entre agents |
| `gardien.py` | Les cinq contrôles |

## Les cinq contrôles

| Contrôle | Ce qu'il bloque |
|---|---|
| Liens | Un fichier annoncé qui n'existe pas |
| Fiches d'agents | Un agent sans limites écrites |
| Preuves | Une tâche « faite » sans preuve |
| État | Un résumé qui devient un roman |
| Relais | Un message sans destinataire ou sans statut |

## Ses limites

- Le gardien vérifie qu'une preuve **existe**, pas qu'elle est **bonne**. Ça, c'est le travail de l'humain.
- C'est une version réduite, réécrite pour être lue. Mon système réel est privé.

## Qui a fait quoi

J'ai défini la méthode, les règles et les limites. Le code est écrit avec mes agents IA, puis testé et validé.

Tests : `python3 -m unittest discover -s tests`

Cyril Detout, concepteur d'outils IA et d'automatisations.
