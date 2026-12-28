# Note V82 — Tour 32 : le gaz chaud peut-il sauver MOND dans les groupes de galaxies ?

[← V81](NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V83 →](NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md)

**En une phrase :** le gaz chaud mesuré aide MOND (retard de 20,7 ramené à 12,0), mais il est trop étalé, et MOND en réclame 3,4 fois plus autour des galaxies lourdes.

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

*Suite : la première place de la VCG sur KiDS disparaît une fois le tri des galaxies corrigé (Note V83).*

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

## 2. Résultats

*Écrit le 27 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse : le gaz aide MOND, mais il n'y en a pas assez

| DESI, douze tranches | Retard de MOND sur ΛCDM, en ln Z |
| :--- | --: |
| Sans gaz chaud | 20,7 |
| **Avec le gaz mesuré (officiel)** | **12,0** |
| Gaz arrêté à 500 kpc (borne basse) | 10,3 |
| Gaz prolongé à 2 Mpc (borne haute) | 11,9 |
| Gaz sans décroissance pour les galaxies légères | 12,2 |
| Tout le gaz au centre | 9,5 |
| Autre mesure du gaz (Popesso) | 8,0 |
| Rappel du tour 31 : gaz libre, au centre des rouges | 10,2 |

- **Le gaz mesuré comble moins de la moitié du retard.** Dans son meilleur cas, MOND reste 8,0 derrière.
- **La VCG et ΛCDM restent à égalité :** ΛCDM devant de 1,2. Le gaz coûte 2,0 à la VCG, à cause de ses galaxies bleues.
- **Second calcul** (échantillonnage emboîté) : 12,5 et 1,3.

### Pourquoi le gaz ne suffit pas

- **Il est au mauvais endroit.** À 10^11,4 M☉ d'étoiles, il multiplie les baryons par 2,8 dans 500 kpc, mais seulement par 1,2 dans 150 kpc. Seuls 10 % du gaz de 500 kpc sont dans 150 kpc.
- **Il est aussi trop abondant là où MOND n'en veut pas.** Sur les neuf tranches légères, le gaz fait perdre 0,9 à MOND au lieu de l'aider.
- **MOND réclame 3,4 fois le gaz mesuré** autour des galaxies de 2,2 × 10¹¹ M☉, et 0,6 fois autour de celles de 5,5 × 10¹⁰.

### Le verdict : cas 3a

| Condition d'échec de MOND (Gemini) | Valeur | Remplie ? |
| :--- | --: | :--- |
| d_LM ≥ 5 | +12,0 | oui |
| d_LM ≥ 3 en borne haute | +11,9 | oui |
| χ²/N > 1,5 (douze) ou > 2,0 (trois lourdes) | 1,11 ; 1,27 | **non** |

**L'échec net n'est donc pas prononcé.** MOND décrit bien les points, mais en étirant ses réglages.

**Mise à jour :**

- **Gemini, cas 3a :** 90,2 / 0,6 / 6,0 / 3,2.
- **Moi, « d_LM ≥ 2 sans échec » :** **87,8 / 6,0 / 6,2** (au lieu de 87,5 / 6,0 / 6,5).

### \* Le χ² ne voit pas ce que MOND paie

| | MOND | VCG | ΛCDM |
| :--- | --: | --: | --: |
| χ²/N du meilleur ajustement | 1,11 | 0,98 | 0,92 |
| \* Coût des réglages étirés (somme des écarts au carré) | 22,6 | 5,5 | 4,4 |

- **\* Si le gaz est fixé exactement à la mesure,** sans marge d'erreur, le χ²/N de MOND monte à 1,90 sur les douze tranches et à 2,83 sur les trois lourdes ; le retard atteint 19,5. L'échec serait alors prononcé.
- **Je ne change pas le verdict pour autant.** La mesure a une erreur, et la règle était écrite. Mais un seuil de χ² était un mauvais juge ici : mieux vaut l'évidence, ou un χ² qui compte les réglages.

### Les galaxies lourdes ne dépendent pas des satellites

C'était la question de Gemini. Sur les trois tranches lourdes seules, MOND a 5,2 de retard. En retirant moitié moins de satellites : 6,8. Moitié plus : 4,1. **Le verdict sur les groupes tient.**

Sur les douze tranches, c'est différent : avec moitié moins de satellites retirés, MOND repasse devant ΛCDM (−1,5), mais les ajustements sont mauvais (χ²/N de 1,41 à 1,96).

### KiDS : le gaz a aussi un prix pour MOND

MOND doit porter ce gaz partout. Sur KiDS, il lui coûte \* 4,1 (échantillonnage emboîté, car le calcul prévu était instable pour MOND).

| KiDS, retard sur le premier | Tour 31 (gaz libre) | \* Avec le gaz mesuré |
| :--- | --: | --: |
| MOND | 0,0 | 2,2 |
| VCG | 4,2 | 0,0 |
| ΛCDM | 5,6 | 3,5 |

**L'avance de MOND du tour 31 sur KiDS disparaît.** La VCG passe première, de peu. **Ce n'est pas un soutien :** elle choisit toujours ses phases par la couleur, sans règle tirée de l'action. Ce contrôle ne change aucune part, comme prévu.

### Les autres contrôles

| Contrôle | d_LM |
| :--- | --: |
| ΛCDM avec gaz expulsé du halo | +12,6 |
| Trois tranches lourdes seules | +5,2 |
| Neuf tranches légères seules | +1,7 |
| \* Champ externe deux fois plus libre | +10,0 |
| \* Gaz fixé, multiplié par 4 autour des trois lourdes | +9,6 |
| \* Gaz fixé, multiplié par 8 autour des trois lourdes | +7,4 |

**Ce qu'on attendait.** Avant les données, j'avais tiré des données fictives : +25,5 si ΛCDM est vrai, −16,7 si MOND l'est. Le résultat, +12,0, est entre les deux. \* En repartant des meilleurs ajustements, on attend +12,3 (de 9,6 à 20,3) si ΛCDM est vrai, et +2,9 (de −1,8 à 9,9) si MOND l'est : le résultat ressemble à ΛCDM.

### Mes prédictions : 7 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| W1 | d_LM entre +5 et +22 | +12,0 | oui |
| W2 | χ²/N de MOND, douze tranches, au-dessus de 1,5 | 1,11 | **non** |
| W3 | χ²/N de MOND, trois lourdes, entre 1,3 et 3,0 | 1,27 | **non** |
| W4 | MOND échoue selon la règle de Gemini | non | **non** |
| W5 | Le gaz coûte à la VCG : d_LV au-dessus de −0,8 | +1,2 | oui |
| W6 | Gaz étalé : MOND y perd moins de 1 | 2,5 | **non** |
| W7 | Borne haute : d_LM change de moins de 3 | −0,1 | oui |
| W8 | Neuf légères : MOND moins bien avec le gaz | perd 0,9 | oui |
| W9 | Trois lourdes, moitié moins de satellites retirés : moins de 2 | +1,6 | oui |
| W10 | Paramètre commun du gaz à moins de 0,15 dex | +0,28 dex | **non** |
| W11 | KiDS avec ce gaz : MOND devant ΛCDM | devant de 1,3 (emboîté) | oui |
| W12 | ΛCDM, gaz expulsé : d_LM change de moins de 2 | +0,6 | oui |

### Les paris de Gemini : 4 sur 8

| | Pari | Intervalle | Résultat | Juste ? |
| :--- | :--- | :--- | --: | :--- |
| 1 | Surcroît de baryons à 10^11,0 M☉ | [0,18 ; 0,48] dex | 0,53 | **non** |
| 2 | Surcroît de baryons à 10^11,4 M☉ | [0,42 ; 0,92] dex | 0,44 | oui |
| 3 | Part du gaz dans 150 kpc | [14 ; 38] % | 11 % | **non** |
| 4 | χ²/N de MOND, douze tranches | [1,25 ; 2,05] | 1,11 | **non** |
| 5 | χ²/N de MOND, trois lourdes | [1,45 ; 3,60] | 1,27 | **non** |
| 6 | d_LM | [+3,5 ; +13,0] | +12,0 | oui |
| 7 | d_LV | [−2,2 ; +1,8] | +1,2 | oui |
| 8 | Gaz ponctuel moins gaz étalé, pour MOND | [+1,0 ; +7,5] | +2,5 | oui |

Nous avons fait la même erreur : attendre un mauvais χ² pour MOND. Les erreurs publiées sur le gaz lui laissent assez de marge.

**Depuis le début :** 240 sur 339 pour moi, 163 sur 220 pour Gemini.

### Limites

- **Table d'eROSITA lue à travers un résumé de l'article,** deux fois, avec les mêmes valeurs. Je ne l'ai pas recopiée depuis le PDF.
- **Au-delà de R_vir, le gaz est extrapolé.** Pour les galaxies de 5,5 × 10¹⁰ M☉, le point à 456 kpc est déjà hors de la zone mesurée (274 kpc).
- **Le gaz tiède, invisible en rayons X, n'est pas compté.** L'effet Sunyaev-Zel'dovich cinétique, qui voit tous les électrons, donne un total du même ordre dans R_vir.
- **Le manque de MOND dans les groupes est connu depuis 2008.** Ce tour le retrouve par le lentillage, avec un gaz mesuré séparément ; ce n'est pas une découverte.
- **Données de DESI déjà vues au tour 31,** sans covariance publiée, et satellites retirés avec ΛCDM.
- **Rouges et bleues reçoivent le même gaz.** Les bleues en ont sans doute moins : cela pénalise peut-être MOND et la VCG sur les galaxies légères.

### Fichiers

- `scripts/87_tour32_gaz_chaud_v82.py` → [`results/tour32_gaz_chaud_v82.json`](../results/tour32_gaz_chaud_v82.json) et [`results/tour32_controles_v82.json`](../results/tour32_controles_v82.json) (contrôles sans données observées).
- `scripts/88_tour32_controles_v82.py` → [`results/tour32_controles_apres_coup_v82.json`](../results/tour32_controles_apres_coup_v82.json) : contrôles ajoutés après coup.
- `tests/test_paris_v82.py` ; protocole figé par empreinte.
