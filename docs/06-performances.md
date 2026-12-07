# 06 — Performances et poids

Les tableaux donnent des ordres de grandeur, variables selon le bundle et la machine.
Les mesures exactes, contextualisées par version et plateforme, figurent dans le
[contrat de livraison](09-livraison.md).

## Poids

| Quoi | Échelle | Notes |
|---|---|---|
| Exécutable distribué (NativeAOT) | ~60 Mo | Dominé à >90 % par `assets.zip` (binaires ONLYOFFICE compressés) ; le wrapper .NET lui-même est marginal |
| Exécutable fallback JIT | ~100 Mo | `-p:PublishAot=false`, runtime .NET embarqué (`SelfContained=true`) |
| `resources/` extrait | ~150–200 Mo | Compressé NTFS sur Windows (~moitié sur disque), transparent pour x2t |
| `allfonts/` | quelques Mo | Dépend du nombre de polices de la machine |
| Dépôt git cloné | Sources, corpus et historique | Les exemples sont versionnés ; les binaires ONLYOFFICE se téléchargent au build |

Le poids vient principalement du moteur et de ses dépendances natives, chargées au
démarrage. Leur retrait exige d'analyser les dépendances et de revalider les formats
pris en charge. Toute réduction doit être mesurée avec le corpus. Aucun gain
supplémentaire n'est démontré ici et une archive custom n'est pas retenue à ce stade.
Voir le [contrat de livraison](09-livraison.md) et la tâche
[#20](https://github.com/abnd-corp/AbX2T/issues/20).

## Vitesse

| Étape | Échelle | Notes |
|---|---|---|
| Premier lancement | dizaines de secondes | Extraction (~150–200 Mo) + indexation des polices ; une seule fois par machine/version. La compression NTFS Windows est synchrone, sous le verrou de préparation |
| Lancements suivants | instantané | Vérification des marqueurs = quelques lectures de fichiers |
| Conversion simple (document de quelques pages) | secondes | Coût dominé par le démarrage de x2t (chargement ICU + AllFonts.js) puis la conversion elle-même |
| Gros document (centaines de pages, images) | minutes | Dépend du **contenu**, pas seulement de la taille du fichier |
| Garde-fou | 30 min par défaut | Un x2t figé (fichier malformé) ne finit jamais ; le timeout tranche entre « lent » et « mort » (`--timeout` pour ajuster) |

## Ce qui coûte (et ce qui ne coûte pas)

- **Chemins locaux** : aucune copie intermédiaire — x2t lit la source et écrit la
  destination directement.
- **Chemins réseau** : une copie complète aller (source → TEMP local) et retour
  (TEMP → destination). C'est voulu : x2t ne doit jamais dépendre du comportement d'un
  partage SMB.
- **Overhead du wrapper** (parsing, config XML, spawn du process) : millisecondes,
  négligeable devant x2t.
- **Lots de fichiers** : le mode batch (`--to <ext> <sources...> <dossier>`) convertit
  en parallèle (2-4 x2t simultanés par défaut, `--jobs` pour ajuster) en un seul
  lancement — préférer ça à une boucle shell qui repaie le démarrage d'Abx2t à chaque
  fichier. Au-delà de ~4 jobs, le disque et la mémoire saturent avant le CPU.
- **Parallélisme externe** : chaque instance Abx2t reste indépendante (dossier de
  travail dédié) ; en lancer plusieurs fonctionne aussi. Seule la préparation initiale
  (premier lancement) est sérialisée par le verrou.

---

*Mise à jour : 25 octobre 2026 — vérification des chemins, des prérequis et des livrables.*
