# 09 — Livraison minimale

## Ce que télécharge l'utilisateur

Chaque plateforme dispose de deux assets de release :

| Asset | Contenu |
|---|---|
| `Abx2t-v<core>-windows-x86_64.zip` | Uniquement `Abx2t.exe` |
| `Abx2t-v<core>-macos-arm64.zip` | Uniquement `Abx2t` |
| `Abx2t-v<core>-linux-x86_64.zip` | Uniquement `Abx2t` |
| `<archive>.zip.sha256` | Empreinte SHA-256 de l'archive correspondante |

Il y a donc un ZIP et une empreinte par plateforme, soit six fichiers pour les
trois plateformes. Les ZIP n'embarquent ni `testdata`, ni documentation de test,
ni rapports, ni symboles de débogage. Le programme embarque les notices de licence
nécessaires avec son moteur : minimiser la distribution ne retire pas ces notices.

Les originaux et conversions de démonstration restent dans
[`testdata/`](../testdata/README.md), versionnés dans Git. Les résultats des essais
restent accessibles dans les artefacts CI `testdata-*`, sans être joints à la
release. Aucun changement n'est apporté à leur suivi Git.

## Contrôles avant publication

Le workflow assemble le ZIP depuis le chemin exact de l'exécutable publié. Il
exécute ensuite :

```sh
python3 build/test_distribution.py
python3 build/check_distribution.py --archive dist/Abx2t-v10.0.0.169-macos-arm64.zip --executable-name Abx2t --assets src/assets.zip
```

Adapter la version et la plateforme à [`VERSIONS`](../VERSIONS). Le contrôle
refuse tout fichier supplémentaire dans le ZIP et vérifie l'empreinte. Il examine
aussi l'archive embarquée pour détecter l'inclusion accidentelle de documents de
test. La publication utilise les deux noms exacts autorisés, pas un glob `dist/*`
ou `dist/*.zip` : une ancienne archive locale de tests ne peut pas être jointe.

Les tests du contrôle comprennent des ZIP volontairement contaminés par un
corpus, un rapport ou des symboles de débogage et une empreinte incorrecte.
L'archive binaire réellement produite est également inspectée.

## Exports source

`.gitattributes` applique `export-ignore` à `testdata/` lors des exports
`git archive`. Les sources du produit et leurs licences restent exportées. Cela
n'exclut pas les exemples du dépôt Git : utiliser `git clone` pour obtenir le
corpus et exécuter les tests. Vérifier le contenu des téléchargements source
proposés par l'hébergeur avant la release ; le contrôle local ne remplace pas
l'inspection du fichier effectivement publié.

## Taille et pistes de réduction

Mesure locale macOS arm64, ONLYOFFICE 10.0.0.169, le 25 octobre 2026 :

| Élément | Octets | Mio |
|---|---:|---:|
| Exécutable NativeAOT | 59 963 592 | 57,19 |
| Archive embarquée `assets.zip` | 56 644 343 | 54,02 |
| ZIP binaire distribué | 57 928 230 | 55,24 |

Le corpus n'est pas présent dans l'exécutable mesuré. Le retrait de l'archive
`testdata` des assets de release réduit les pièces jointes, pas la taille de ce
binaire. Les principaux volumes compressés viennent de `x2t`,
`UnicodeConverter.framework`, `graphics.framework`, `PdfFile.framework` et des
ressources du moteur JavaScript.

Une réduction supplémentaire reste à évaluer dans
[#20](https://github.com/abnd-corp/AbX2T/issues/20) : mesurer avant/après sur les trois
plateformes, vérifier les dépendances natives, les formats, la gestion des polices
et les licences. Aucun gain n'est annoncé sans mesure ; aucune bibliothèque
nécessaire ni famille de formats n'est retirée pour réduire artificiellement le ZIP.

## Avant la prochaine release

- Terminer la relecture documentaire [#19](https://github.com/abnd-corp/AbX2T/issues/19),
  coordonnée au README bilingue [#8](https://github.com/abnd-corp/AbX2T/issues/8).
- Suivre le référencement SEO/GEO dans [#18](https://github.com/abnd-corp/AbX2T/issues/18).
- Distinguer les contrôles verts et les limites de contenu
  [#16](https://github.com/abnd-corp/AbX2T/issues/16) et
  [#17](https://github.com/abnd-corp/AbX2T/issues/17).
- Valider le contenu livré et les tests sur les trois OS.

La création d'un tag ou d'une release attend une décision explicite du mainteneur.

*Mise à jour : 25 octobre 2026 — contrat de livraison préparé ; aucune release créée.*
