# Documentation AbX2T

Documentation unique du projet : tout ce qu'il faut pour comprendre, utiliser,
construire et maintenir AbX2T se trouve dans ce dossier. Les README ailleurs dans le
dépôt donnent aussi les instructions propres à chaque composant et au corpus de tests.

## Parcours

- **Utiliser** : [convertir un document, gérer les polices et les erreurs](02-utilisation.md).
- **Contribuer** : [construire le programme](04-build.md), puis [exécuter les tests et comparer les fichiers](../testdata/README.md).
- **Livrer** : [contenu minimal des releases](09-livraison.md), puis [maintenance](08-maintenance.md).

## Sommaire

| Fichier | Contenu | Pour qui |
|---|---|---|
| [00-couverture.md](00-couverture.md) | Page de garde | — |
| [01-vue-ensemble.md](01-vue-ensemble.md) | Le besoin, les trois composants, le schéma global, l'organisation du dépôt | Tout le monde — **commencer ici** |
| [02-utilisation.md](02-utilisation.md) | Installer, convertir, options, codes retour, formats, polices, chemins réseau, dépannage | Utilisateurs |
| [03-architecture.md](03-architecture.md) | Déroulé d'une conversion, cycle de vie auto-réparant, détails par plateforme | Développeurs |
| [04-build.md](04-build.md) | Prérequis et pipeline complet par OS, conteneurs/glibc, fallback manuel | Mainteneurs |
| [05-composants.md](05-composants.md) | VERSIONS, x2t/sdkjs, allfontsgen (invariants), core-master | Mainteneurs |
| [06-performances.md](06-performances.md) | Ordres de grandeur de poids et de vitesse | Tout le monde |
| [07-licences.md](07-licences.md) | AGPLv3, attribution ONLYOFFICE, conformité | Tout le monde |
| [08-maintenance.md](08-maintenance.md) | Monter de version, releases/tags, veille sécurité, chantiers futurs | Mainteneurs |
| [09-livraison.md](09-livraison.md) | Contrat de livraison, exclusions, contrôles et mesures de taille | Mainteneurs |

## Conventions

- Donner des ordres de grandeur pour les usages courants. Les mesures exactes doivent
  préciser version, plateforme et méthode afin de rester interprétables.
- **État de vérification** : indiquer un commit ou une date et le périmètre relu.
  Ne pas actualiser cette mention sans vérifier les commandes et affirmations concernées.
- La version du bundle ONLYOFFICE n'est jamais écrite en dur ici : voir
  [`VERSIONS`](../VERSIONS).

## Générer le PDF

```sh
python3 docs/generate-pdf.py        # produit docs/PDF/documentation-abx2t.pdf
```

Nécessite [pandoc](https://pandoc.org) (et un moteur PDF : wkhtmltopdf, weasyprint ou
une distribution LaTeX). Sans pandoc, le script explique quoi installer.

---

*Mise à jour : 25 octobre 2026 — vérification des chemins, des prérequis et des livrables.*
