# Note V107 — Tour 57 : un halo qui se condense, à énergie conservée

[← V106](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. La théorie testée ici est celle de L. Berezhiani et J. Khoury (2015), pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 57.*

### La question

Au tour 56, j'ai comparé un halo avant et après. Le cœur superfluide demandait environ 24 % d'énergie en plus. Mais ce n'était pas une simulation. **Si un halo se condense sans jamais gagner ni perdre d'énergie, quel cœur forme-t-il en 10 milliards d'années ?**

### Ce que dit Gemini, et ce que j'ai vérifié à la main

**1. Mon bilan du tour 56 avait un oubli.** J'avais négligé l'énergie des phonons, estimée à 5 %. Gemini montre qu'il faut compter deux termes : l'énergie du champ, positive, et l'attraction entre les phonons et les atomes, négative et plus grande. Loin dans le régime de MOND, la somme vaut −(2/3) M_b V² ln(R/r_b). J'ai refait ce calcul : il est juste. Ce terme réduit le déficit. Il faut donc refaire le bilan (volet A).

**2. Le cœur isolé.** Un halo de 10¹² M☉ entièrement condensé serait 2,3 fois plus lié que le halo ordinaire. Ses nombres sont justes (rayon de 80,5 kpc, énergie de −1,46 G M²/R). À énergie fixée, et si tout le halo avait le temps de s'équilibrer, 62 % de la masse se condenserait dans un cœur de 73 kpc. Donc l'énergie n'interdit pas le superfluide. Elle interdit seulement le petit cœur du tour 56. **Ma phrase « le halo ne se condense pas tout seul » était trop forte.**

**3. Ses équations pour la simulation.** Elles sont bonnes, avec deux corrections :
- sa conduction de la chaleur en milieu dense est 5 fois trop faible : il a écrit b/a au lieu de a × b (Balberg, Shapiro et Inagaki 2002, arXiv:astro-ph/0110561, équations 9 et 10) ;
- son gaz chaud suit la loi classique. Un gaz de bosons au seuil de condensation a une pression deux fois plus faible à la même température (facteur 0,513).

**4. Les supernovas.** Il me fallait 12 % de leur énergie. Une étude publiée mesure cette part dans les galaxies de SPARC : environ 1 % (médiane de 1,6 à 1,7 %, arXiv:2601.13868). Gemini disait 0,5 à 2 %. **La piste des explosions d'étoiles est donc trop faible d'un facteur 7 environ.**

**5. Un test publié que j'avais manqué.** Lisanti et al. (2023, arXiv:1911.12365) ont comparé le superfluide aux étoiles de la Voie lactée. La matière noire ordinaire est nettement préférée (ln B ≈ 32, au moins 12 dans leurs tests de robustesse) : la force des phonons tire trop fort vers le disque. Ce résultat vaut si le Soleil est dans le cœur superfluide. Hossenfelder et Mistele (2020, arXiv:2003.07324) trouvent, eux, que la courbe de rotation passe. Je ne refais pas ce test. Il pèse contre la théorie, quel que soit mon résultat.

**Antécédents.** Des simulations de matière noire condensée existent (Hartman, Winther et Mota 2022), avec une autre pression et sans ces collisions. Dans les articles lus à travers des résumés de page, je n'ai pas trouvé de simulation de cette théorie. Ses auteurs disent qu'elle reste à faire.

### Volet A. Le bilan du tour 56, refait

Mêmes états, mêmes 208 réglages, mêmes 175 galaxies. J'ajoute l'énergie exacte du champ et de l'attraction phonons-atomes. Même critère : l'énergie baisse dans au moins 90 % des galaxies.

### Volet B. La simulation

**Le halo.** En boule, avec les atomes fixes. Départ : halo ordinaire (NFW) en équilibre. Les particules se condensent là où elles ont eu le temps de se calmer, au rythme des tours 56 (effet de Bose compris), sans aller plus vite que la chute libre. L'énergie totale est conservée à chaque pas.

**Après la condensation,** il reste un peu de particules très chaudes. Leur sort est incertain, donc je calcule les deux cas extrêmes :
- **scénario « collé » :** elles restent sur place, et la chaleur s'échappe par conduction. Ce sont les équations de Gemini, corrigées ;
- **scénario « libre » :** elles circulent dans tout le halo, et le condensat prend sa forme d'équilibre, avec la force des phonons.

**Réglages.** m²/α : 0,18, 0,31, 0,5, 1 et 3 eV². a₀ : 0,7 et 0,9 × 10⁻¹⁰ m/s². S : les deux bords de la fenêtre du tour 56. Masse de la particule : 1,3, 3,2 et 8 eV. Soit 60 réglages, sur 25 galaxies (une sur sept, par ordre alphabétique). Ensuite, les 175 galaxies pour le meilleur réglage et pour celui des auteurs.

| Condition | Critère |
| :--- | :--- |
| S1. Le cœur est assez grand | la zone où plus de la moitié de la matière est condensée contient le dernier rayon mesuré, dans au moins 90 % des galaxies |
| S2. Les étoiles | gravité totale face à la loi MOND du dépôt : médiane à moins de 0,05 dex, demi-largeur d'au plus 0,06 dex |
| S3. La lumière | masse à moins de 0,15 dex de celle d'un halo ordinaire, à 50, 100 et 200 kpc, en médiane |

La limite de S2 passe de 0,10 à 0,06 dex, car un halo ordinaire (0,08 dex) passait au tour 56. Il doit maintenant échouer.

**Cas connus à passer avant tout :** une boîte fermée qui se condense (formule exacte) ; un cœur isolé (rayon et énergie de Gemini) ; un halo sans collision qui ne bouge pas ; l'effondrement des halos à collisions ordinaires (Balberg et al. 2002) ; l'énergie conservée à 1 %.

### Verdict et parts, écrits d'avance

| Verdict | Condition | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | :--- | --: | --: | --: | --: | --: |
| Ouverte | un même réglage passe S1 à S3 dans les deux scénarios | 91,5 | 2,5 | 3,0 | 2,5 | 0,5 |
| Partielle | un réglage passe dans un seul scénario | 92,0 | 2,0 | 3,0 | 2,5 | 0,5 |
| Fermée | aucun réglage ne passe | 92,5 | 1,5 | 3,0 | 2,5 | 0,5 |

« Fermée » voudrait dire : avec ce modèle en boule et mes critères. Ce ne serait pas une réfutation.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| A1 | Bilan refait : toujours aucun réglage sous zéro dans 90 % des galaxies | 85 % |
| A2 | Avec les étoiles dans le cœur (0,31 eV²), le coût médian tombe sous 18 % | 65 % |
| B1 | Scénario libre : S1 passe pour au moins un réglage | 60 % |
| B2 | Scénario libre : S1, S2 et S3 passent ensemble pour au moins un réglage | 30 % |
| B3 | Scénario collé : S1, S2 et S3 passent ensemble pour au moins un réglage | 20 % |
| B4 | Les valeurs des auteurs (0,18 eV²) échouent dans les deux scénarios | 80 % |
| B5 | Verdict « fermée » | 60 % |

**Paris de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| H1 | Un cœur de plus de 10 kpc se forme en 10 milliards d'années : 55 % | c'est le cas dans au moins la moitié des galaxies, dans les deux scénarios, à 0,31 eV² et au bord haut de la fenêtre |
| H2 | Ce cœur contient le dernier point mesuré dans la moitié des galaxies : 25 % | ce n'est pas le cas dans les deux scénarios à la fois, au même réglage |
| H3 | Le bilan du tour 56 change de signe : 15 % | la médiane reste positive à 0,31 eV² |
| H4 | Les phonons valent −8 à −17 % de l'énergie du halo | la médiane du calcul exact, à 0,31 eV², est entre −17,5 et −8 % |

**Ses parts :** inchangées, particules 90,5, mixte 1,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*À venir.*
