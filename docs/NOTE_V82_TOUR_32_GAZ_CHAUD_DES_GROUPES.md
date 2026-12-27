# Note V82 — Tour 32 : le gaz chaud peut-il sauver MOND dans les groupes de galaxies ?

[← V81](NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 32, avec les règles et les paris de Gemini.*

**La question.** Au tour 31, les galaxies lourdes de DESI rejetaient MOND, sauf si beaucoup de gaz chaud les entoure. Ce gaz était laissé libre. Des télescopes l'ont mesuré : j'impose la mesure et je refais le test.

### Ce qui est déjà publié

- **Le manque de masse de MOND dans les groupes n'est pas nouveau :** Angus, Famaey et Buote 2008 (arXiv:0709.0108) le montrent avec les rayons X.
- **Un article de 2026 (ApJ, ae4ecc, « Baryonic Mass–Halo Mass Relation ») propose l'échappatoire que je teste :** il chiffre le manque à un facteur 2,3 dans les groupes et suggère que le gaz autour des galaxies pourrait le combler.

### Le gaz mesuré

**Source officielle : Zhang et al. 2024 (eROSITA, arXiv:2401.17308).** Rayons X empilés autour de galaxies centrales, par masse d'étoiles. C'est la bonne mesure : mêmes galaxies que DESI, et rangées par étoiles, pas par halo.

| Masse d'étoiles (M☉) | M_vir publiée | (étoiles + gaz) / M_vir, dans R_vir | β | r_c (kpc) |
| --: | --: | --: | --: | --: |
| 5,5 × 10¹⁰ | 1,3 × 10¹² | 0,12 ± 0,06 | 0,43 | 6 |
| 1,3 × 10¹¹ | 4,2 × 10¹² | 0,07 ± 0,02 | 0,37 | 4 |
| 2,2 × 10¹¹ | 1,2 × 10¹³ | 0,06 ± 0,01 | 0,37 | 10 |

- **Masse de gaz :** fraction × M_vir − étoiles. La masse du halo s'annule : elle avait servi à diviser, je remultiplie par la même. Il ne reste d'elle que le rayon et la température supposés.
- **R_vir :** l'article ne le donne pas en kpc. Je prends la définition de Bryan et Norman (1998), au redshift de l'échantillon.
- **Profil :** modèle β publié. La masse de gaz croît à peu près comme r^1,8 : il est **très étalé**.
- **Entre les trois masses :** interpolation linéaire en log. Au-delà de 2,2 × 10¹¹ M☉ : prolongement. Au-dessous de 5,5 × 10¹⁰ : le rapport gaz / étoiles baisse linéairement jusqu'à zéro à 10¹⁰ M☉, car les rayons X n'y sont plus détectés.
- **Erreurs :** les trois erreurs publiées, plus 0,15 dex en commun (métallicité, température, grumeaux ; valeur adoptée par moi).
- **Biais connu :** les rayons X voient le carré de la densité, donc un gaz grumeleux paraît plus massif. Cette erreur **aide MOND**.
- **Rouges et bleues reçoivent le même gaz :** l'empilement contient toutes les centrales. Au tour 31, seules les rouges en avaient.

**Recoupement publié :** l'effet Sunyaev-Zel'dovich cinétique autour des galaxies de DESI (arXiv:2604.19745) voit tous les électrons, chauds ou tièdes. Il donne environ 0,3 fois la part cosmique vers le rayon viriel, et la part entière vers 2 à 3 rayons. C'est cohérent avec eROSITA. Je ne l'utilise pas dans l'ajustement.

### Où s'arrête le gaz

| | Gaz au-delà de R_vir |
| :--- | :--- |
| **Officiel** | profil prolongé jusqu'à 2 R_vir, rien après |
| Borne basse (Gemini) | rien au-delà de 500 kpc |
| Borne haute (Gemini) | prolongé jusqu'à 2 Mpc |

La mesure s'arrête à R_vir : 270 à 550 kpc environ. Tout le reste est une extrapolation.

### Le calcul

- **Tout le reste est celui du tour 31 :** douze tranches de DESI, 36 points, de 50 à 800 kpc, mêmes a priori, même code.
- **MOND et VCG (φ = 1) :** étoiles et gaz froid au centre, gaz chaud étalé, moyenne angulaire exacte de QUMOND avec champ externe. Cette formule reste exacte pour toute masse à symétrie sphérique.
- **ΛCDM et φ = 0 :** aucun gaz ajouté, il est déjà dans le halo.
- **Le paramètre libre de gaz chaud du tour 31 disparaît.** À sa place : quatre paramètres serrés par la mesure.
- **χ²/N des trois tranches lourdes :** ajustement séparé de ces neuf points, comme au tour 31.

### Contrôles prévus

1. Bornes basse et haute.
2. **Gaz ponctuel :** toute la masse à 500 kpc mise au centre (pari 8 de Gemini).
3. **Autre mesure du gaz :** Popesso et al. (arXiv:2411.16555), f_gaz(R₂₀₀) = 2,09 × 10⁻⁶ M₂₀₀^0,33. Elle est rangée par masse de halo, donc elle dépend de ΛCDM : contrôle seulement.
4. **Sans aucun gaz.**
5. **Gaz à rapport constant** sous 5,5 × 10¹⁰ M☉, au lieu de décroître.
6. **Satellites :** retrait multiplié par 0,5 puis 1,5, sur les trois tranches lourdes seules et sur les douze.
7. **ΛCDM avec gaz expulsé :** halo réduit à sa matière noire (× 0,843), plus le gaz mesuré.
8. **Les neuf tranches légères seules,** avec et sans gaz.
9. **KiDS avec le même gaz :** MOND doit porter ce gaz partout, pas seulement là où il l'aide.
10. **Données fictives :** quel écart attendre si ΛCDM est vrai, ou si MOND est vrai avec ce gaz ?

### Mes corrections à Gemini

- **« Neutrinos stériles de 2 eV » :** ce sont les neutrinos **ordinaires** qui étaient supposés à 2 eV. Les stériles de cette famille d'idées sont à 11 eV.
- **La concentration de KiDS n'est pas « comprise » :** l'isolement photométrique la fait passer de 0,95 à 0,63, mais KiDS demande 0,44. Il reste un écart.
- **La borne haute n'est pas forcément la plus favorable à MOND.** Trop de gaz peut lui nuire, surtout autour des galaxies légères. Je donnerai donc aussi le meilleur cas de MOND parmi tous les contrôles de gaz.

### Ce que je sais déjà en écrivant

En lisant la table de Zhang, j'ai fait le calcul à la main. **Les paris 1, 2 et 3 de Gemini sont donc presque joués avant le code :** environ 0,53 dex à 10^11,0 M☉ (hors de son intervalle), 0,44 dex à 10^11,4 (tout juste dedans), et environ 10 % du gaz dans 150 kpc (hors de son intervalle). Je les compte pour Gemini, pas pour moi.

### Le verdict

**L'échec de MOND, selon Gemini,** exige trois choses à la fois : d_LM ≥ 5 ; χ²/N de MOND > 1,5 sur les douze tranches, ou > 2,0 sur les trois lourdes ; et d_LM ≥ 3 dans la borne haute.

Notations : d_LM = ln Z(ΛCDM) − ln Z(MOND) ; d_LV = ln Z(ΛCDM) − ln Z(VCG) ; d_VM = ln Z(VCG) − ln Z(MOND).

| Cas | Condition (χ²/N du meilleur ≤ 3, sauf cas 1) | Gemini : particules / hybride / trous noirs / MOND |
| :--- | :--- | :--- |
| 1 | χ²/N du meilleur > 3 | 89,6 / 0,6 / 6,0 / 3,8 |
| 2a | échec de MOND, d_LV > −2 | 90,9 / 0,6 / 6,0 / 2,5 |
| 2b | échec de MOND, d_LV ≤ −2 | 90,4 / 1,1 / 6,0 / 2,5 |
| 3a | pas d'échec, d_LM ≥ 2, d_LV > −2 | 90,2 / 0,6 / 6,0 / 3,2 |
| 3b | pas d'échec, d_LM ≥ 2, d_LV ≤ −2 | 89,8 / 1,0 / 6,0 / 3,2 |
| 4a | −2 < d_LM < 2, hors 4b | 89,1 / 0,6 / 6,0 / 4,3 |
| 4b | −2 < d_LM < 2, d_LV ≤ −2, d_VM ≥ 2 | 89,0 / 1,2 / 6,0 / 3,8 |
| 5a | −5 < d_LM ≤ −2, d_VM < 2 | 88,2 / 0,6 / 6,0 / 5,2 |
| 5b | d_LM ≤ −5, d_VM < 2 | 86,6 / 0,5 / 6,0 / 6,9 |
| 5c | d_LM ≤ −2, d_VM ≥ 2 | 88,0 / 1,4 / 6,0 / 4,6 |

**Mes parts (demi-mise à jour, car le manque de MOND dans les groupes est déjà connu) :**

| Condition | Particules / hybride / MOND et autres |
| :--- | :--- |
| **Échec robuste :** échec selon Gemini, et d_LM ≥ 3 dans tous les contrôles de gaz (1, 2, 3 et 5) | 88,2 / 6,0 / 5,8 |
| Échec selon Gemini, mais pas dans tous les contrôles, ou d_LM ≥ 2 sans échec | 87,8 / 6,0 / 6,2 |
| −2 < d_LM < 2 | 87,0 / 6,0 / 7,0 |
| d_LM ≤ −2 | 85,5 / 6,0 / 8,5 |
| En plus, si la VCG devance ΛCDM de 2 ou davantage | + 0,5 pour l'hybride, pris aux particules |

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | d_LM entre +5 et +22 | 65 % |
| W2 | χ²/N de MOND sur les douze tranches au-dessus de 1,5 | 65 % |
| W3 | χ²/N de MOND sur les trois lourdes seules entre 1,3 et 3,0 | 75 % |
| W4 | MOND échoue selon la règle de Gemini | 60 % |
| W5 | Le gaz coûte à la VCG : d_LV au-dessus de −0,8, sa valeur du tour 31 | 75 % |
| W6 | Gaz étalé contre gaz ponctuel : MOND y perd moins de 1 | 55 % |
| W7 | Borne haute : d_LM change de moins de 3 | 75 % |
| W8 | Sur les neuf tranches légères, MOND fait moins bien avec le gaz mesuré que sans | 70 % |
| W9 | Trois lourdes : retirer moitié moins de satellites change d_LM de moins de 2 | 65 % |
| W10 | MOND garde un gaz à moins de 0,15 dex de la mesure (paramètre commun) | 65 % |
| W11 | KiDS avec ce gaz : MOND reste devant ΛCDM | 70 % |
| W12 | ΛCDM avec gaz expulsé : d_LM change de moins de 2 | 75 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Surcroît de baryons dû au gaz dans 500 kpc, à 10^11,0 M☉ d'étoiles | [0,18 ; 0,48] dex |
| 2 | Même chose à 10^11,4 M☉ | [0,42 ; 0,92] dex |
| 3 | Part du gaz de 500 kpc déjà dans 150 kpc | [14 ; 38] % |
| 4 | χ²/N de MOND, douze tranches | [1,25 ; 2,05] |
| 5 | χ²/N de MOND, trois lourdes seules | [1,45 ; 3,60] |
| 6 | d_LM, douze tranches | [+3,5 ; +13,0] |
| 7 | d_LV, douze tranches | [−2,2 ; +1,8] |
| 8 | ln Z(MOND, gaz ponctuel) − ln Z(MOND, gaz étalé) | [+1,0 ; +7,5] |

### Limites connues d'avance

- **Les données de DESI ne sont plus aveugles :** elles ont servi au tour 31. Seul le gaz est nouveau.
- **Les satellites restent retirés avec un modèle ΛCDM.**
- **Trois rayons seulement par tranche :** environ 92, 205 et 456 kpc.
- **Le moratoire tient :** aucune nouvelle règle de phase pour la VCG.
