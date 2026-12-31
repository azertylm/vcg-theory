# Note V102 — Tour 52 : la gravité modifiée se forme-t-elle toute seule ?

[← V101](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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

*À venir.*
