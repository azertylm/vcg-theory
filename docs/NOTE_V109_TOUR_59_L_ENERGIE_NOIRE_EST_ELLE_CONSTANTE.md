# Note V109 — Tour 59 : l'énergie noire est-elle vraiment constante ?

[← V108](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V110 →](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md)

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

*Écrit le 2 janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Personne ne peut encore dire si l'énergie noire est constante, et 2027 ne suffira sans doute pas.** Avec DESI et le fond cosmologique seuls, presque aucun univers simulé n'atteint 5 sigmas. Avec les supernovas déjà publiées, 1 à 2 % au plus y arrivent \*.
- **Attention aux annonces « à 4 sigmas » \*.** Même si l'énergie noire est constante, DESI et les supernovas déjà publiées afficheraient encore 2,7 à 4,1 sigmas en 2027.
- **Il faudra sans doute un nouveau lot de supernovas, et un bon étalonnage.** Entre les deux, mon test ne tranche pas.
- **L'étalonnage a bougé de 9 millièmes de magnitude** entre deux versions du même catalogue. C'est moins de la moitié de l'erreur annoncée (20 \*). Cela suffit pourtant à expliquer environ la moitié de la baisse du signal.
- **Mon pari pour 2027 est gelé.** Aujourd'hui, les parts ne bougent pas.

![Les mêmes supernovas, deux étalonnages](img/tour59_etalonnage_fr.png)

### Volet A. Le pari pour 2027

| Univers supposé | « il grossit » (9,9 ou plus) | « il fond » (6,3 ou moins) | 3 sigmas ou plus | 5 sigmas |
| :--- | --: | --: | --: | --: |
| constante | 10 % | 48 % | 3 % | 0 % |
| variable, comme DESI et le fond cosmologique | 59 % | 10 % | 40 % | 0 % |
| variable, comme avec DES-Dovekie | 31 % | 21 % | 13 % | 0 % |

*1 000 univers par ligne : DESI cinq ans et fond cosmologique résumé, sans supernova. Avec le fond cosmologique complet, le second agent trouve 0,2 % à 5 sigmas (calcul approché \*).*

**DESI donnera donc un penchant, pas un verdict.** J'attends une erreur de 0,18 sur w₀ et de 0,53 sur wₐ. Gemini annonçait 0,05 à 0,08 sur w₀ : sans supernovas, c'est trop optimiste.

**Et avec les supernovas déjà publiées ? \*** Leurs distances sont connues, seules les données neuves de DESI restent à venir.

| Supernovas déjà publiées | Signal publié | Attendu en 2027, si l'énergie noire varie | Attendu en 2027, si elle est constante | 5 sigmas, si elle varie |
| :--- | --: | --: | --: | --: |
| Pantheon+ | 2,8 sigmas | 2,9 | 2,7 | 0 % |
| DES-Dovekie | 3,2 | 3,4 | 3,1 | 0 % |
| Union3 | 3,8 | 4,0 | 3,7 | 0 % |
| DES-SN5YR, l'ancien catalogue | 4,2 | 4,4 | 4,1 | 1 % (2 % pour le premier agent) |

*1 000 univers par case. Le fond cosmologique complet est approché par un décalage constant.*

**Un signal qui reste à 3 ou 4 sigmas en 2027 ne dira donc presque rien.** Les données d'aujourd'hui y pèsent encore trop lourd.

### Volet B. L'étalonnage a bougé de 9 millièmes

| Marche entre supernovas proches et lointaines | Millièmes de magnitude |
| :--- | --: |
| **Règle gelée** (1 659 supernovas communes, dont 186 proches) | **−8,7 ± 2,0** |
| Le second agent, avec un autre programme | −8,7 ± 2,1 |
| Sans poids ; médiane | −11,7 ; −12,6 |
| Limite entre proches et lointaines à z = 0,05 ; 0,08 ; 0,15 ; 0,2 \* | −11,2 ; −8,4 ; −8,0 ; −8,5 |
| Erreur commune annoncée par l'ancien catalogue sur cette marche \* | 20 |

**Verdict de la règle gelée : « pas tranché »** (entre 5 et 10). C'est trop peu pour dire que l'étalonnage décide, et trop pour dire qu'il ne compte pas.

**Ce n'est pas vraiment une marche, c'est une pente \*.** L'image le montre : l'écart change de 17 millièmes d'un bout à l'autre, pour une erreur annoncée de 34. Cette pente se trouve à l'intérieur même du relevé DES (−11,6 ± 2,5 entre ses supernovas sous z = 0,3 et les autres). Elle ne vient pas d'un désaccord entre télescopes : à distance voisine, l'écart entre DES et les autres n'a bougé que de 0,9 ± 2,9.

**Ce que la marche fait au signal,** avec DESI et le fond cosmologique :

| Supernovas | Gain Δχ² | Sigmas |
| :--- | --: | --: |
| Ancien catalogue (DES-SN5YR) | 18,0 | 3,8 |
| Ancien catalogue, avec la marche ajoutée | 13,4 | 3,2 |
| Nouveau catalogue (DES-Dovekie) | 10,8 | 2,8 |

La marche explique 65 % de la baisse. **Ce chiffre est fragile \* :** 51 à 78 % selon l'erreur sur la marche, 54 % en partant du nouveau catalogue. Avec les seules supernovas communes, toutes les nouvelles distances réunies n'en expliquent que 44 % ; le reste vient des poids et des supernovas ajoutées ou retirées. **Je retiens « environ la moitié ».** Le nouveau catalogue ne change pas que l'étalonnage : il change aussi le modèle des supernovas et une loi de couleur.

**Le signal tient aux supernovas proches \*.** Sans elles, il tombe à 1,5 sigma avec l'ancien catalogue et à 1,2 avec le nouveau. Une étude publiée les avait déjà mises en cause (Huang, Cai et Wang, arXiv:2502.04212).

### Une dérive cachée peut-elle fabriquer un faux signal ?

Je suppose une énergie noire constante et un réglage faux que personne ne voit.

| Supernovas | Univers à 5 sigmas, avec une marche de 9 millièmes | Faux signal avec la pente réelle \*, si toutes les erreurs baissent | Le même \*, si les erreurs communes restent |
| :--- | --: | --: | --: |
| 3,9 fois DES | moins de 0,01 % | 1,4 sigma | 0,9 à 1,1 sigma |
| 10 fois | | 2,4 sigmas | 1,5 à 1,8 sigma |
| 30 fois | | 3,7 sigmas | 2,5 à 2,9 sigmas |

**Une fausse découverte à 5 sigmas est donc peu probable avec une dérive de cette taille.** Il faudrait une marche d'environ 40 millièmes pour en fabriquer une dans la moitié des univers. Un faux indice à 2 ou 3 sigmas reste possible.

### Volet C. Le nombre ou l'étalonnage ?

Part d'univers à 5 sigmas, avec DESI cinq ans et un lot **nouveau** de supernovas. Hypothèse prudente : les erreurs communes ne baissent pas avec le nombre.

| L'énergie noire varie comme avec | 1 fois DES, marche à 5 millièmes | 4 fois, connue exactement | 4 fois, à 5 | 10 fois, à 5 | 10 fois, à 10 | 30 fois, inconnue |
| :--- | --: | --: | --: | --: | --: | --: |
| Pantheon+ | 1 % | 15 % | 7 % | 22 % | 8 % | 21 % |
| DES-Dovekie | 5 % | 51 % | 30 % | 66 % | 32 % | 67 % |
| DES-SN5YR | 20 % | 91 % | 74 % | 97 % | 78 % | 98 % |
| Union3 | 74 % | 100 % | 100 % | 100 % | 100 % | 100 % |

**Ce que ce tableau dit :**
- **Il faut les deux.** Dans les deux premiers univers, passer de 4 à 10 fois DES multiplie les chances par 2 à 3. Passer la marche de 10 à 5 millièmes aussi.
- **Beaucoup de supernovas finissent par compenser** un étalonnage inconnu, sauf si l'effet est petit, comme avec Pantheon+. Ma prédiction C1 disait le contraire : elle est fausse.

### Cas connus

| | Moi | Publié |
| :--- | --: | --: |
| Gain de DESI avec le fond cosmologique | 8,1 | 8,0 |
| w₀ avec DES-Dovekie | −0,82 | −0,80 |
| wₐ avec DES-Dovekie | −0,64 | −0,72 |

Mon fond cosmologique résumé donne des signaux un peu plus faibles que le calcul complet : 3,8 et 2,8 sigmas avec les deux catalogues de DES, contre 4,2 et 3,2 publiés.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| B1 | La marche vaut entre 10 et 40 millièmes | 70 % | ✗ (8,7) |
| B2 | Elle est négative | 75 % | ✓ |
| B3 | Ajoutée seule, elle explique au moins la moitié de la baisse | 60 % | ✓ (65 %) |
| C1 | Marche inconnue : même 30 fois DES reste sous 50 %, partout | 65 % | ✗ (67, 98 et 100 % dans trois univers) |
| **G1 (Gemini)** | Si le signal est réel, DESI cinq ans et la première année de Rubin dépassent 5 sigmas | | ✓ (trois univers sur quatre) |

**2 sur 4 pour moi, 1 sur 1 pour Gemini.**

### Ce que le débat a corrigé

Ma première conclusion disait « pas avant 2028-2029 » et « les deux tiers de la baisse ». Le second agent a bloqué les deux phrases. Le premier agent a ensuite corrigé le second : ses 1 à 74 % de chances valent pour un lot nouveau, pas pour les supernovas déjà publiées. Le second l'a reconnu, puis a demandé d'ajouter l'avertissement sur les « 4 sigmas ». J'ai refait chaque contrôle avec mon programme avant de changer le texte. Il ne reste aucun désaccord.

### Les parts pour l'énergie noire

| | Constante | Variable | Autre explication | Trous noirs couplés |
| :--- | --: | --: | --: | --: |
| Avant et après ce tour | 62 % | 26 % | 11 % | 1 % |
| En 2027, si « il grossit » | 49 % | 41 % | 9 % | 1 % |
| En 2027, si « il fond » | 71 % | 15 % | 13 % | 1 % |

Les parts pour la matière noire ne changent pas.

### Réserves, toujours à citer

- fond cosmologique résumé en trois nombres, énergie noire décrite par deux nombres seulement (w₀ et wₐ) ; ni le satellite Euclid ni la « forme complète » de DESI ne sont simulés ;
- DESI cinq ans est simulé à partir de ses données de trois ans : ce n'est pas un résultat de DESI ;
- une dérive de l'étalonnage n'est qu'une explication possible, et rien ne montre qu'il en reste une ;
- **la VCG met l'énergie noire à la main.** Rien ici ne la soutient ni ne la contredit ;
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante.

### Ce que ce tour change

1. **Un pari daté, gelé avant les données.** Quand DESI publiera ses cinq ans, un seul calcul dira « il grossit » ou « il fond ».
2. **Une règle pour lire les annonces.** Ne croire à 5 sigmas que si le signal survit à une pente d'étalonnage de la taille annoncée, soit 34 millièmes d'un bout à l'autre pour DES.
3. **Suite :** refaire le calcul à la publication de DESI, puis mesurer la même pente quand un autre catalogue sera réétalonné.

### Complément du 2 janvier 2027 : les paris, avant les données

Gemini a donné ses chances pour le résultat de DESI cinq ans. J'ajoute les miennes, tirées du tableau du volet A et de mes parts.

| Gain Δχ² de DESI avec le fond cosmologique | Gemini | Claude |
| :--- | --: | --: |
| « il grossit » (9,9 ou plus) | 25 % | 20 % |
| entre les deux | 33 % | 41 % |
| « il fond » (6,3 ou moins) | 42 % | 39 % |

*Pour les miennes : « autre explication » compte comme une énergie noire constante, et « variable » est partagée à égalité entre les deux univers variables du tableau. Le jour venu, le meilleur pari sera celui qui a le score de Brier le plus bas. Il ne compte pas dans les prédictions justes.*
