# Architecture

Un seul programme, `gardien.py`, lit un dossier de notes et dit ce qui cloche. Il ne modifie rien.

<picture>
  <source media="(max-width: 600px)" srcset="../images/architecture-telephone.webp">
  <img alt="gardien.py lit le dossier de notes et lance cinq contrôles : liens, fiches d'agents, preuves, état, relais. Le résultat vaut 0, 1 ou 2" src="../images/architecture.webp" width="100%">
</picture>

## Les contrôles

| Contrôle | Fonction | Règle exacte |
|---|---|---|
| Liens | `liens_morts` | Chaque lien vers un fichier local doit exister. Les liens web et les adresses mail sont ignorés |
| Fiches d'agents | `agents_sans_limites` | Trois rubriques remplies : Rôle, Outils, Limites |
| Preuves | `fait_sans_preuve` | Une ligne `- [x]` doit contenir `→ preuve : [nom](fichier)` |
| État | `etat_trop_long` | 200 caractères au maximum par ligne |
| Relais | `relais_incomplets` | Expéditeur et destinataire connus, statut `ouvert` ou `traite` |

## Le résultat

| Code de sortie | Sens |
|---|---|
| 0 | Tout est en ordre |
| 1 | Au moins un problème |
| 2 | Le dossier n'existe pas |

Ce code permet à GitHub Actions de bloquer automatiquement.

## Le contrôle automatique

`.github/workflows/gardien.yml` se lance à chaque envoi de code et à chaque proposition de changement :

1. les 8 tests ;
2. le gardien sur l'exemple sain.

Le contrôle a seulement le droit de lire le dépôt.

## Ajouter un contrôle

1. Écrire une fonction qui reçoit le dossier et renvoie la liste des problèmes.
2. L'ajouter dans le dictionnaire `CONTROLES`.
3. Ajouter une erreur de ce type dans `exemples/casse`, sinon un test échoue.
