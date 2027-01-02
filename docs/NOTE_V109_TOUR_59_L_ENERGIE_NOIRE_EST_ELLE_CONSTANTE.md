# Note V109 — Tour 59 : l'énergie noire est-elle vraiment constante ?

[← V108](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Idée de Valentin Richaud. Travail de Claude (IA), exploratoire et non relu. Ce tour ne teste pas la VCG : elle met l'énergie noire à la main et ne l'explique pas.*

## 1. Protocole et engagements avant le calcul

*Écrit le 2 janvier 2027, avant tout calcul de ma part. Les deux agents avaient déjà fait des essais pendant leur débat : je dis lesquels.*

### La question

L'énergie noire accélère l'expansion de l'Univers. Est-elle constante, ou change-t-elle avec le temps ? Le relevé DESI voit un indice de changement, à environ 3 sigmas. Il en faut 5 pour parler de découverte. **Qui tranchera, quand, et à quelle condition ?**

### Où en sont les télescopes (vérifié aujourd'hui)

| Projet | État | Prochain résultat |
| :--- | :--- | :--- |
| DESI, carte de 47 millions de galaxies et de quasars | relevé de cinq ans fini le 15 avril 2026, prolongé jusqu'en 2028 | énergie noire avec les cinq ans : 2027 |
| Rubin, supernovas | relevé en cours | première étude complète prévue pour l'année fiscale 2028 ou 2029 |
| Roman, supernovas lointaines | **déjà lancé, le 30 août 2026** | observations scientifiques à partir de janvier 2027 |

Gemini plaçait le lancement de Roman au printemps 2027. C'est dépassé. Ses numéros arXiv sont bons.

### Ce qui est déjà publié

- DESI avec trois ans de données et le fond cosmologique : 3,1 sigmas (arXiv:2503.14738). Avec des supernovas : 2,8, 3,8 ou 4,2 selon le catalogue.
- L'un de ces catalogues, celui du relevé DES, a été réétalonné. Le signal est passé de 4,2 à 3,2 sigmas (arXiv:2511.07517).
- **Une énergie noire variable n'est pas la seule explication.** Au tour 12, un simple changement de la gravité cosmique (c₂) faisait jeu égal sans les supernovas, et moins bien avec elles.

### L'idée de Gemini, et sa limite

Gemini propose de comparer les distances de DESI et celles des supernovas. C'est un bon test, mais il ne voit pas le point sensible. L'étalonnage douteux est celui des supernovas **proches** (z < 0,1), et DESI n'a aucune distance sous z = 0,295.

### Volet A. Un pari gelé pour 2027

Si l'énergie noire change vraiment, le signal de DESI doit grossir avec cinq ans de données. Si c'est un hasard, il doit fondre.

**La mesure :** le gain Δχ² d'une énergie noire variable (w₀, wₐ) sur une constante, avec les distances de DESI et le fond cosmologique résumé en trois nombres. Aujourd'hui, 8,1 (DESI publie 8,0). Le calcul sera refait une seule fois, avec ce programme, quand DESI publiera ses distances.

| Univers supposé | 9,9 ou plus : « il grossit » | entre les deux | 6,3 ou moins : « il fond » |
| :--- | --: | --: | --: |
| constante | 10 % | 41 % | 49 % (le Sceptique : 55 %) |
| variable, comme DESI et le fond cosmologique | 62 % (le Sceptique : 54 %) | 28 % | 10 % |
| variable, comme avec les supernovas de DES | 29 % | 52 % | 19 % |

*Essais des deux agents. Je les referai avec mon programme. Hypothèse : 1,13 fois plus d'information pour les galaxies proches, 1,57 fois pour les autres.*

Si DESI ne publie pas ses distances, j'utiliserai son chiffre officiel, avec le fond cosmologique complet : 3,4 sigmas ou plus, ou 2,8 ou moins.

**Mes parts pour l'énergie noire, et ce qu'elles deviendront :**

| | Constante | Variable | Autre explication | Trous noirs couplés |
| :--- | --: | --: | --: | --: |
| Aujourd'hui (tour 37) | 62 % | 26 % | 11 % | 1 % |
| Si « il grossit » | 49 % | 41 % | 9 % | 1 % |
| Si « il fond » | 71 % | 15 % | 13 % | 1 % |

Je prends un facteur 2, le plus prudent des facteurs trouvés (2 à 6).

### Volet B. De combien l'étalonnage a-t-il bougé ? (mesure à l'aveugle)

Deux versions du catalogue de DES existent, avec presque les mêmes supernovas : l'ancienne (DES-SN5YR) et la nouvelle (DES-Dovekie).

**La mesure :** la marche S. C'est le changement moyen de distance des supernovas proches (zHD < 0,1), moins celui des lointaines, entre l'ancienne et la nouvelle version. Je prends les supernovas présentes une seule fois dans chaque catalogue (même relevé, même redshift zHEL), avec un seul poids pour les deux versions : 1/MUERR² de la nouvelle. Erreur par 2 000 rééchantillonnages. **Personne n'a encore calculé S ici.** Je lirai l'article de DES après le calcul, pour voir s'il donne déjà ce nombre.

Ensuite, deux questions :
- en ajoutant cette seule marche à l'ancien catalogue, quelle part de la baisse du signal retrouve-t-on ?
- si l'énergie noire est constante et qu'une marche de cette taille reste cachée, dans combien d'univers verrait-on un faux signal à 5 sigmas, avec 3,9 fois plus de supernovas ?

| Marche trouvée | Conclusion écrite d'avance |
| :--- | :--- |
| moins de 5 millièmes de magnitude | l'étalonnage a peu bougé : le nombre de supernovas compte plus |
| de 5 à 10 | pas tranché |
| 10 ou plus | **l'étalonnage décide :** il a bougé de deux fois la précision visée par Rubin la première année (5 millièmes, arXiv:1809.01669) |

### Volet C. Le nombre ou l'étalonnage ?

Un tableau : 1, 2, 4, 10 et 30 fois les supernovas de DES, avec une marche connue exactement, à 1, à 5, à 10 millièmes, ou inconnue. Pour chaque case, la part d'univers à 5 sigmas, dans quatre univers variables : ceux que DESI publie avec chaque catalogue. Deux hypothèses : toutes les erreurs baissent avec le nombre, ou les erreurs communes restent.

**Ce volet n'est pas aveugle.** Les agents ont déjà vu qu'avec 3,9 fois DES, une marche à 5 millièmes fait tomber la réussite de 79 à 47 %, et une marche inconnue à 2 %. C'est une prévision, pas une mesure.

### Cas connus à retrouver

- le gain de 8,0 publié par DESI, à 0,5 près ;
- w₀ = −0,80 et wₐ = −0,72 avec DES-Dovekie, à 0,06 et 0,3 près (je n'ai pas exactement le même fond cosmologique).

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| B1 | La marche vaut entre 10 et 40 millièmes de magnitude | 70 % |
| B2 | Elle est négative : dans la nouvelle version, les proches se rapprochent par rapport aux lointaines | 75 % |
| B3 | Ajoutée seule à l'ancien catalogue, elle explique au moins la moitié de la baisse du signal | 60 % |
| C1 | Marche inconnue et erreurs communes fixes : même 30 fois DES reste sous 50 % de réussite, dans les quatre univers | 65 % |

**Pari de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| G1 | Si le signal est réel, DESI cinq ans et la première année de Rubin dépassent 5 sigmas | avec 10 fois DES et une marche connue à 5 millièmes, la moitié des univers ou plus y arrive, dans au moins deux des quatre univers |

Son autre chiffre, une erreur de 0,05 à 0,08 sur w₀ pour DESI seul avec le fond cosmologique, sera comparé à mon calcul sans compter dans les scores : les agents trouvent déjà 0,19.

**Les parts pour la matière noire ne bougeront pas :** ce tour ne parle que de l'énergie noire.

## 2. Résultats
