# Note V102 — Tour 52 : la gravité modifiée se forme-t-elle toute seule ?

[← V101](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V103 →](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini a trouvé l'erreur corrigée ici, et propose la méthode du volet C. L'équation est celle de L. Blanchet et C. Skordis.*

## 1. Protocole et engagements avant le calcul

*Écrit le 31 décembre 2026, avant tout code du tour 52.*

### D'abord, une erreur du tour 51

J'avais écrit : il reste 40 % de la poussière autour des galaxies, alors que l'équilibre en laisserait moins de 1 %. **Ces deux nombres ne mesurent pas la même chose.** Gemini l'a vu, et il a raison.

La poussière du khronon a deux parties :

```math
\rho_\tau=\underbrace{\rho_K(s)}_{\text{poussière nue}}-\underbrace{\frac{c^2}{4\pi G}\nabla\!\cdot\!\big[(1-\mu)\,\nabla s\big]}_{\text{effet MOND, compté comme une masse}}
```

C'est le total ρ_τ qui se conserve et qui pèse. L'article d'origine le dit (Blanchet et Skordis 2024, arXiv:2404.06584, équations 3.13a, 3.15a et 3.16, lues à travers un résumé). Ma boîte comptait le total. Mon chiffre d'équilibre ne comptait que la poussière nue.

**Ce que cela change.** Dans cette théorie, la gravité modifiée d'une galaxie est faite de poussière polarisée, qui doit être là pour de vrai. À 200 kpc d'une galaxie de 10 milliards de masses solaires, MOND demande environ 46 fois la masse des baryons (calcul de tête, loi profonde). La boîte en laissait 2. La bonne question n'est donc pas « la poussière est-elle partie ? » mais :

> **En suivant la poussière depuis le début de l'Univers, retrouve-t-on la loi MOND dans les galaxies ?**

L'article d'origine ne montre MOND que pour un système stationnaire, et laisse le reste à plus tard. Le livre blanc de décembre 2026 (arXiv:2612.15663) répète cette restriction. Je n'ai pas trouvé de calcul déjà publié de cette formation.

**Ce que je sais déjà.** Toutes les données ont déjà servi, sauf le lentillage faible. J'en ai vu les résultats publiés dans des recherches : S₈ = 0,815 pour KiDS-Legacy, 0,798 (modèle NLA) ou 0,783 (TATT) pour DES an 6. Je sais que la fonction de Gemini abaisse σ₈ de 6 %. Je n'ai lu aucun des vecteurs de données. J'ai lu les fichiers de réglages (coupes, a priori) pour écrire ce protocole.

### Volet A. La poussière suivée dans 175 galaxies

**A1. La boîte du tour 51, relue correctement.** Mêmes tirages. Autour de chaque galaxie, je compte séparément la poussière totale, la poussière nue, et la masse que MOND demande pour ces baryons.

**A2. Une simulation à coquilles pour chaque galaxie de SPARC.**
- Symétrie sphérique, 175 galaxies, de z = 49 à aujourd'hui. L'équation complète est résolue à chaque pas.
- Le halo vient des tables du tour 47 (Moster 2013). Sa croissance suit Giocoli et al. (médiane, α_f = 1,365 e^(−2f³) / f^0,65, lue dans arXiv:1501.01977). Au-delà du halo, le profil est celui d'un pic moyen.
- Chaque coquille reçoit un moment cinétique au hasard à son demi-tour. Un seul nombre règle son importance. Il est calé **sur la matière noire froide seulement**, pour redonner la concentration publiée (Dutton et Macciò 2014), puis figé.
- Les baryons de la galaxie grandissent comme le halo, avec leur forme mesurée. Les autres baryons restent au bord du halo (r₂₀₀). C'est le choix le plus favorable à MOND.
- Fonctions : celle de Gemini (officielle), la meilleure de sa famille, ma meilleure du tour 50, la fonction DBI de 5,4 Mpc, et la matière noire froide comme témoin.
- Mesure : la gravité totale aux rayons mesurés par SPARC (au-delà de 1 kpc), moyennée sur le dernier milliard d'années, divisée par celle de MOND pour les mêmes baryons.

**Critère.** « MOND se forme » : la médiane des galaxies est à moins de 0,05 dex de la loi, et 68 % d'entre elles à moins de 0,10 dex de cette médiane. « MOND ne se forme pas » : médiane à plus de 0,10 dex, ou dispersion au-delà de 0,15 dex. Entre les deux : indécis.

**Le code ne sert que s'il passe ces cas connus :**

| Cas | Tolérance |
| :--- | :--- |
| Effondrement d'une sphère uniforme : instant du demi-tour (formule exacte) | 0,5 % |
| Poussière libre sans gravité depuis z = 2,4 : part restée sous 50 et 200 kpc (formule de Gemini, que j'ai refaite) | 5 % |
| Champ s : densité choisie d'avance, solution retrouvée | 0,1 % de la force |
| Galaxie déjà à l'équilibre MOND, poussière au repos : la gravité reste celle de MOND pendant 5 milliards d'années | 2 % |
| Matière noire froide : concentration à 10¹¹ et 10¹² masses solaires, avec le même réglage | 0,10 dex |

**Variantes prévues :** toute la galaxie déjà là à z = 2 ; les autres baryons libres de tomber ; deux fois plus de coquilles et de pas.

**Limite connue.** La théorie décrit un fluide à une seule vitesse. Après le premier croisement, des particules sont une extension, comme pour la matière noire ordinaire. Une sphère qui s'effondre doucement n'est pas une vraie histoire de fusions.

### Volet B. Jusqu'où s peut monter avant z = 3

Gemini borne la montée permise : 4 à 6 × 10⁻⁹ près de z = 3, 1,0 à 1,7 × 10⁻⁸ près de z = 10. Il en déduit qu'aucune fonction lisse n'empêche la poussière d'entrer dans les petits halos. Je vérifie avec CLASS : une marche douce (largeur 0,35 en ln n) ajoutée à sa fonction à z = 3, 5, 10, 20 ou 50, et la plus grande hauteur qui passe les épreuves 5 et 5 bis.

### Volet C. Le lentillage faible

**Données.** DES an 6 (arXiv:2602.10065, 282 points avec les coupes publiées pour TATT) et KiDS-Legacy (arXiv:2503.19441, 126 points COSEBIs), tirées de la bibliothèque publique CosmoSIS (commit a51c641c). Je n'exécute pas son code, je réécris la chaîne.

**Modèle.** Spectre non linéaire HMCode 2020 avec gaz, calculé par CLASS, multiplié par le rapport des puissances R(k, z) de ma simulation à trois dimensions (boîtes de 256 et 64 Mpc, deux tirages, z de 0 à 2). Au-delà de k = 4 par Mpc, R reste constant. Limber, alignement intrinsèque NLA pour DES et NLA avec masse pour KiDS, n(z) et calibration avec leurs a priori publiés. Le chauffage du gaz est libre (log T de 7,3 à 8,3) pour les deux relevés.

**Validation, avec la matière noire froide seule :**
- KiDS : χ² minimal entre 122 et 134 (publié : 127,8), S₈ à moins de 0,018 de 0,815.
- DES (NLA) : S₈ à moins de 0,015 de 0,803 (maximum publié, avec d'autres coupes), χ² réduit entre 1,0 et 1,2.

**Le test.** Chaque modèle ajuste en même temps Planck PR4, son lentillage, DESI DR2, DES et KiDS, avec ses six paramètres et tous les réglages. Δχ² = fonction de Gemini moins matière noire froide.
- Sous 4 : passe. De 4 à 9 : indécis. Au-delà de 9 : ne passe pas.
- Deuxième passe, sans compter : DES seul, au-delà de 20 minutes d'arc (ξ₊) et 150 (ξ₋).

DES et KiDS se recouvrent un peu ; je les traite comme indépendants. Le rapport R est calculé pour une seule cosmologie.

### Règle pour les parts, écrite d'avance

| Résultat | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| MOND se forme, et le lentillage passe | 88,0 | 6,0 | 3,0 | 2,5 | 0,5 |
| Aucun des deux tests n'échoue, l'un au moins est indécis | 89,5 | 4,5 | 3,0 | 2,5 | 0,5 |
| Un seul des deux échoue | 90,0 | 4,0 | 3,0 | 2,5 | 0,5 |
| Les deux échouent | 90,5 | 3,5 | 3,0 | 2,5 | 0,5 |

Un volet dont les contrôles échouent ne compte pas. Au tour 51, je n'avais pas monté la part de l'hybride, avec un argument qui était faux. Je ne reviens pas dessus après coup : c'est ce tour-ci qui tranche.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Dans la boîte, la poussière nue autour des galaxies est sous 10 % de la part cosmique aujourd'hui | 65 % |
| U2 | Dans les coquilles, la gravité médiane est sous celle de MOND | 65 % |
| U3 | « MOND se forme », selon mon critère | 12 % |
| U4 | « MOND ne se forme pas », selon mon critère | 65 % |
| U5 | La hauteur permise à z = 3 et z = 10 est celle de Gemini, à un facteur 2 près | 60 % |
| U6 | La chaîne de lentillage passe ses deux validations | 70 % |
| U7 | Le lentillage ne passe pas (Δχ² au-delà de 9) | 55 % |
| U8 | Le lentillage passe (Δχ² sous 4) | 25 % |
| U9 | À k = 1 par Mpc aujourd'hui, le rapport des puissances est sous 0,65 | 60 % |

**Paris de Gemini (tour 52).** Lentillage faible, avec gaz et toutes les échelles : 35 % ; coupes prudentes seules : environ 60 %. Une fonction lisse qui vide les galaxies de la vieille poussière : 3 %. La poussière reste vers 35 à 40 % de la part cosmique à cause des baryons : « calculé ». Aucune montée lisse ne bloque les halos de 10⁹ à 10¹¹ masses solaires : « calculé ». Parts : particules 88,0, mixte 3,5, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 1er janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La gravité modifiée ne se forme pas toute seule.** Suivies depuis le début de l'Univers, 175 galaxies ne reçoivent que 41 % de la gravité de MOND. Leur matière visible seule en donnerait 27 %. La matière noire ordinaire, dans le même programme, en donne 106 %.
- **La cause : la poussière est trop agitée.** Elle tombe d'abord dans les galaxies comme une matière noire et prend de la vitesse. Puis elle cesse de sentir son propre poids, et elle s'échappe.
- **Une piste \* :** si la poussière perdait son agitation en trois milliards d'années, la loi MOND apparaîtrait, à 3 % près en moyenne. Il manquerait donc un frottement, plutôt qu'une autre fonction.
- **Le lentillage faible ne passe pas non plus :** Δχ² = 120, pour une limite de 4.
- **Mes parts baissent pour la VCG,** selon la règle écrite d'avance : 3,5 % au lieu de 4,5.

![La gravité des galaxies, suivie depuis le Big Bang](img/galerie/09_poussiere_fr.png)

### Volet A1. La boîte du tour 51, relue

Gemini avait raison : je comparais deux choses différentes. Voici ce que contiennent vraiment les galaxies de la boîte, à moins de 0,2 Mpc environ, en parts de la poussière normale :

| | z = 3 | z = 2 | z = 1 | Aujourd'hui |
| :--- | --: | --: | --: | --: |
| Poussière totale | 100 % | 63 % | 46 % | 40 % |
| dont poussière nue | 97 % | 2 % | 5 % | 1 % |
| Ce que MOND demande pour ces baryons | 192 % | 244 % | 372 % | 605 % |

**Le problème est donc l'inverse de ce que j'écrivais.** Il ne reste pas trop de poussière nue : il n'en reste presque pas. C'est la poussière polarisée, celle qui fait la gravité modifiée, qui manque. La gravité y est 10 fois plus faible que celle de MOND.

Cette boîte n'est pas un test des vraies galaxies : tous les baryons y tombent, et aucun n'est chassé. Même la matière noire ordinaire n'y donne que 20 % de la gravité de MOND. D'où le volet A2.

### Volet A2. 175 galaxies suivies une par une

**Le code passe tous ses cas connus :**

| Cas | Résultat | Tolérance |
| :--- | :--- | --: |
| Demi-tour d'une sphère uniforme | Écart de 0,33 % au pire | 0,5 % |
| Poussière libre sans gravité | 11,1 kpc par km/s, comme Gemini ; parts restées retrouvées | 5 % |
| Champ s choisi d'avance | Force retrouvée à 0,0003 % près | 0,1 % |
| Galaxie à l'équilibre pendant 5 milliards d'années | La gravité reste celle de MOND à 0,4 % près | 2 % |
| Concentration de la matière noire froide, un seul réglage | −0,04 et −0,02 dex | 0,10 dex |

Le cas de l'équilibre compte beaucoup. Il montre que l'équation donne bien MOND **si** la poussière est déjà en place et au repos. Une galaxie deux fois plus compacte \* passe aussi, à 0,5 % près.

**Le résultat, aux rayons mesurés par SPARC :**

| | Gravité, en % de celle de MOND (médiane) | 68 % des galaxies | Écart avec les mesures de SPARC |
| :--- | --: | --: | --: |
| Étoiles et gaz visibles seuls | 27 % | — | — |
| **VCG, fonction de Gemini** | **41 %** | 30 à 65 % | + 0,32 dex |
| Matière noire froide | 106 % | 91 à 133 % | −0,06 dex |
| La loi MOND elle-même | 100 % | — | −0,02 dex |

Un écart positif veut dire que les vraies galaxies ont plus de gravité que le calcul. Pour la VCG, il leur en manque la moitié.

**Verdict, selon mon critère : MOND ne se forme pas** (médiane à −0,38 dex, pour une limite de 0,10). L'ironie est que la matière noire ordinaire, elle, passe ce critère. C'est un fait connu : la loi MOND ressort aussi des halos de matière noire.

**Variantes, sur 25 galaxies réparties en masse.** Pour gagner du temps, je n'ai pas refait les 175.

| | Médiane | 68 % des galaxies | Verdict |
| :--- | --: | --: | :--- |
| Référence | 41 % | 35 à 66 % | ne se forme pas |
| Galaxie déjà en place à z = 2 | 45 % | 36 à 71 % | ne se forme pas |
| Deux fois plus de coquilles et de pas | 41 % | 33 à 68 % | ne se forme pas |
| **Autres baryons libres de tomber** | **97 %** | 77 à 136 % | indécis |
| Meilleure fonction de la famille de Gemini | 42 % | 34 à 68 % | ne se forme pas |
| Ma meilleure forme du tour 50 | 43 % | 37 à 66 % | ne se forme pas |
| Fonction DBI, 5,4 Mpc | 45 % | 36 à 74 % | ne se forme pas |

**La quatrième ligne demande une explication.** J'avais écrit que retenir les autres baryons au bord du halo était le choix le plus favorable à MOND. C'est faux : libres, ils donnent la bonne gravité en moyenne. Mais ils mettent alors dans la galaxie 0,8 fois la masse visible en gaz invisible \*. Et la gravité ne vaut que 55 % de ce que MOND prédit pour tous ces baryons. Le bon chiffre vient donc d'une masse cachée, pas de la loi.

### Ce qui manque : un frottement \*

La poussière au repos obéit à MOND, la poussière agitée s'en va. J'ai donc ajouté un frottement à la main, après z = 2,4, pour voir combien il en faut :

| La poussière perd son agitation en… | Médiane | 68 % des galaxies |
| :--- | --: | --: |
| jamais | 41 % | 35 à 66 % |
| 10 milliards d'années | 69 % | 57 à 81 % |
| **3 milliards d'années** | **97 %** | 74 à 99 % |
| 1 milliard d'années | 98 % | 60 à 100 % |
| 300 millions d'années | 98 % | 60 à 100 % |
| 3 milliards d'années, depuis le Big Bang | 97 % | 69 à 99 % |

**C'est la bonne surprise du tour.** Avec 3 milliards d'années, la loi MOND apparaît sans qu'on la demande. 15 galaxies sur 25 tombent à moins de 5 % de la loi. Une est trop faible de 8 %, et neuf autres, massives pour la plupart, de 18 à 32 %, surtout vers leur bord. Un frottement plus rapide ne les aide pas. Je n'ai pas établi pourquoi.

**À dire avec ce résultat :** ce frottement n'est pas dans l'équation. Je l'ai ajouté après coup, et je ne lui connais pas de cause. La théorie décrit un fluide à une seule vitesse, et elle ne dit pas ce qui arrive quand deux courants se croisent. Mes particules, qui se traversent, sont une hypothèse. Des physiciens étudient des termes qui évitent ces croisements : Mirzagholi et Vikman 2014 (arXiv:1412.7136), Gorji 2025 (arXiv:2510.23838), lus à travers des résumés.

**Une limite qui reste, même avec frottement \*.** Au dernier rayon de SPARC, MOND demande 12 % de la poussière du halo. À 100 kpc, il en demande 1,3 fois ce que le halo a reçu. Loin des galaxies, la gravité doit donc passer sous la loi MOND.

### Volet B. Jusqu'où s peut monter

| Époque de la marche | Hauteur permise | Borne de Gemini | Profondeur d'un halo de 10¹⁰ masses solaires |
| :--- | --: | --: | --: |
| z = 3 | 6,6 × 10⁻⁷ | 4 à 6 × 10⁻⁹ | 1,4 × 10⁻⁷ |
| z = 5 | 4,4 × 10⁻⁸ | — | 2,1 × 10⁻⁷ |
| z = 10 | 5,1 × 10⁻⁸ | 1,0 à 1,7 × 10⁻⁸ | 3,8 × 10⁻⁷ |
| z = 20 | 8,9 × 10⁻⁸ | — | 7,2 × 10⁻⁷ |
| z = 50 | 2,1 × 10⁻⁷ | — | 1,8 × 10⁻⁶ |

Les bornes de Gemini sont trop sévères, d'un facteur 4 à z = 10 et de plus de 100 à z = 3. **Sa conclusion tient quand même :** au-delà de z = 5, rien ne peut empêcher la poussière d'entrer dans des halos de 10 milliards de masses solaires. Seule la forêt Lyman-α est testée ici, pas le fond cosmologique.

### Volet C. Le lentillage faible

**La chaîne est validée.** Je retrouve le résultat de KiDS presque au chiffre près, et celui de DES dans la tolérance :

| | χ² | S₈ | Publié |
| :--- | --: | --: | :--- |
| KiDS-Legacy | 127,8 pour 126 points | 0,814 ± 0,017 | 127,8 et 0,815 |
| DES an 6, NLA | 308,2 pour 282 points | 0,796 ± 0,012 | 0,803, avec d'autres coupes |

**La fonction de Gemini ne passe pas :**

| Données ajustées avec Planck et DESI | Δχ² | χ² de DES | χ² de KiDS |
| :--- | --: | --: | --: |
| **DES et KiDS, toutes les échelles** | **+ 120** | 311 → 333 | 130 → 212 |
| DES seul | + 36 | 309 → 336 | — |
| KiDS seul | + 97 | — | 130 → 217 |
| DES, grandes échelles seulement (deuxième passe) | + 3,3 | 134 → 134 | — |

**Pourquoi ?** Les halos perdent leur poussière, donc les petites structures s'effacent. À k = 1 par Mpc, il reste 52 % de la puissance normale aujourd'hui, et 40 % à z = 0,5. Le ciel n'en montre pas trace. À grande échelle, l'effet est petit et la fonction passe.

**Est-ce à cause des petites échelles seulement ? \*** Non. Si l'on suppose que rien de plus ne se passe au-delà de k = 0,3 par Mpc, Δχ² vaut encore 37.

**Réserves.** La grande et la petite boîte ne s'accordent pas bien à k = 1 aujourd'hui (68 contre 52 %) ; j'utilise la petite, plus fine. Les baryons de ma simulation n'ont pas de pression. Le rapport est calculé pour une seule cosmologie. Et l'évaporation des halos dépend, elle aussi, de l'absence de frottement : avec un frottement, ce test serait à refaire.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| U1 | Poussière nue sous 10 % dans la boîte | 65 % | ✓ (1 %) |
| U2 | Gravité médiane sous celle de MOND | 65 % | ✓ |
| U3 | « MOND se forme » | 12 % | ✗ |
| U4 | « MOND ne se forme pas » | 65 % | ✓ |
| U5 | Hauteurs permises de Gemini justes à un facteur 2 près | 60 % | ✗ |
| U6 | La chaîne de lentillage passe ses deux validations | 70 % | ✓ |
| U7 | Le lentillage ne passe pas | 55 % | ✓ |
| U8 | Le lentillage passe | 25 % | ✗ |
| U9 | Rapport des puissances sous 0,65 à k = 1 aujourd'hui | 60 % | ✓ (0,52) |

**6 sur 9.** U9 n'est juste que dans la petite boîte.

**Gemini : 3 sur 4.** Il a vu mon erreur sur les 40 %, il donnait le lentillage perdant sur toutes les échelles (35 %) et gagnant sur les grandes seules (60 %). Ses bornes du volet B sont trop sévères.

### Les parts

Les deux tests échouent et leurs contrôles passent. La règle écrite d'avance s'applique :

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 89,5 % | **90,5 %** | 88,0 % |
| Hybride, dont la VCG | 4,5 % | **3,5 %** | 3,5 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **La fonction K n'est plus le problème principal.** Aucune des quatre essayées ne fait apparaître MOND sans frottement.
2. **La question devient : qu'est-ce qui calme la poussière ?** C'est une question précise, et elle se pose dans l'équation : que devient le khronon quand deux courants se croisent ?
3. **Deux limites à ne pas oublier :** même avec un frottement, plusieurs galaxies massives restent trop faibles. Et loin des galaxies, il n'y a pas assez de poussière pour faire durer la loi MOND.
