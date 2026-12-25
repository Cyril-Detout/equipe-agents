<img alt="Équipe d'agents : je dirige, ils exécutent, je valide" src="images/banniere.webp" width="100%">

# 🎼 Diriger une équipe d'agents IA

Des agents IA vont vite. Mais ils oublient, se contredisent, et disent parfois « c'est fait » alors que non.

**Il leur faut un chef d'orchestre.** Ce dépôt montre ma méthode en modèle réduit : je donne les rôles et les limites, les agents travaillent, un gardien vérifie les preuves, et je garde la décision.

> Projet de démonstration. L'exemple, une boulangerie, est inventé.

## Le trajet d'une tâche

<picture>
  <source media="(max-width: 600px)" srcset="images/trajet-tache-telephone.webp">
  <img alt="Le trajet d'une tâche : je conçois et je distribue, les agents lisent la mémoire commune et travaillent, le gardien cherche la preuve. Sans preuve, retour aux agents. Avec la preuve, je vérifie, je décide et la mémoire est mise à jour" src="images/trajet-tache.webp" width="100%">
</picture>

## Essayer en 30 secondes

Il faut seulement Python 3.10 ou plus.

```bash
python3 gardien.py exemples/sain
python3 gardien.py exemples/casse
```

Le premier dossier passe. Le second contient une erreur de chaque sorte, et le gardien les trouve toutes.

## Ce que le gardien bloque

| Contrôle | Problème évité |
|---|---|
| 🔗 Liens | Un fichier annoncé qui n'existe pas |
| 🪪 Fiches d'agents | Un agent sans limites écrites |
| 📎 Preuves | Une tâche « faite » sans preuve |
| 📏 État | Un résumé qui devient un roman |
| 📬 Relais | Un message sans destinataire ou sans statut |

## Dans le dossier

| Élément | À quoi il sert |
|---|---|
| `ETAT.md` | Où on en est. Lu en premier, donc court |
| `TACHES.md` | Une tâche cochée pointe vers sa preuve |
| `agents/` | Une fiche par agent : rôle, outils, limites |
| `relais/` | Les messages entre agents |
| `gardien.py` | Les cinq contrôles |

## Ses limites

- Le gardien vérifie qu'une preuve **existe**, pas qu'elle est **bonne**. Ce jugement reste le mien.
- C'est une version réduite, faite pour être lue. Mon système réel est privé.

## Qui a fait quoi

**Moi :** le besoin, la méthode, les règles, les limites et la validation.
**Mes agents IA :** l'écriture du code, sous ma direction.

Tests : `python3 -m unittest discover -s tests`

## Documentation

| Document | Pour quoi faire |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Comprendre comment c'est construit |
| [Décisions](docs/DECISIONS.md) | Savoir pourquoi c'est fait ainsi |

[Portfolio](https://portfolio.cissouhub.cloud/technique/) · [Voir aussi : lecteur de dossier](https://github.com/Cyril-Detout/lecteur-de-dossier)
