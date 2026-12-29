# Note V87 — Tour 37 : l'élan du Big Bang et les explosions peuvent-ils remplacer l'énergie noire ?

[← V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V88 →](NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md)

*Idée de Valentin Richaud, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 28 décembre 2026, avant tout code du tour 37.*

**L'idée de Valentin.** L'inertie venue du Big Bang, ou d'explosions à travers l'Univers, donne de la force à l'expansion. L'énergie noire et la matière noire viendraient peut-être de là.

L'idée se coupe en quatre questions, toutes calculables.

### Question 1 — L'élan seul suffit-il ?

L'élan du Big Bang existe déjà dans les équations : c'est lui qui fait que l'Univers s'étend encore. Mais un élan ne peut pas accélérer tout seul. Sans matière, l'expansion garde sa vitesse ; avec de la matière, elle ralentit. Je compare donc aux mesures :

- **élan et matière,** sans énergie noire (Univers ouvert, Ω_m libre) ;
- **élan pur,** à vitesse constante, en espace courbe (Milne) et en espace plat (« R_h = ct ») ;
- **ΛCDM plat,** la référence.

### Question 2 — L'élan des vides

C'est la version sérieuse et publiée de cette idée. Les grands vides ne contiennent presque rien qui les freine : ils gardent leur élan mieux que les régions pleines, et occupent de plus en plus de place. En moyenne, l'expansion **paraît** accélérer. C'est la cosmologie « timescape » de D. Wiltshire (2007), avec un seul nombre libre, la part de vide f_v0. J'utilise sa solution dite « tracker ».

### Question 3 — Les explosions ont-elles assez d'énergie ?

J'additionne, sans rien perdre en route : l'énergie cinétique et les neutrinos de toutes les supernovas, et toute l'énergie émise par les trous noirs géants. Borne extrême : toute la masse des étoiles formées, transformée en énergie.

Deux problèmes sont connus d'avance :

- **le signe :** ä/a = −(4πG/3)(ρ + 3P/c²). Une explosion a une pression positive. Répandue partout, elle ne pousse sur rien, et sa gravité **freine** l'expansion ;
- **la dilution :** l'énergie d'une explosion s'affaiblit quand l'Univers grandit. Celle de l'énergie noire reste presque constante.

### Question 4 — Et la matière noire ?

- **Dans une galaxie :** force d'expansion restante à 10 kpc, comparée à a₀.
- **La date :** le fond cosmologique montre la matière noire déjà là, au complet, 380 000 ans après le Big Bang, avant la première étoile. Des explosions d'étoiles arrivent donc trop tard. Des « explosions » plus anciennes, elles, restent possibles (voir les résultats).

### Les données

- **DESI DR2 :** 13 distances, échelle r_d libre. **Supernovas DES-Dovekie :** magnitude absolue libre. Mêmes fichiers qu'aux tours 11, 12 et 20, hors du dépôt.
- **Officiel :** DESI + supernovas. **Contrôles :** chacun seul ; supernovas à z > 0,033 ; ajout de l'angle du fond cosmologique, D_M(z★)/r_d = 94,3 à 0,5 % près.

### Déjà connu, donc pas à l'aveugle

- Les univers sans énergie noire sont rejetés depuis 1998.
- Camilleri et al. (2024, DES) : timescape fait 4 points de χ² de mieux que ΛCDM sur les supernovas seules, et 13 de moins bien avec les distances angulaires d'avant DESI. Seifert et al. (2025) le préfèrent sur Pantheon+.
- Je n'ai pas trouvé de test publié de timescape sur DESI DR2.

### Mes mises à jour (énergie noire : Λ 61, variable 26, autre 12, trous noirs couplés 1)

| Timescape contre ΛCDM, officiel | Λ / variable / autre / trous noirs |
| :--- | :--- |
| Au moins 10 points de χ² de moins bien | 62 / 26 / 11 / 1 |
| À moins de 10 points | inchangé |
| Au moins 6 points de mieux | 55 / 24 / 20 / 1 |

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Élan et matière, DESI seul : au moins 25 points de χ² derrière ΛCDM | 90 % |
| U2 | Élan et matière, supernovas seules : au moins 20 points derrière | 85 % |
| U3 | Élan pur en espace plat, DESI seul : au moins 25 points derrière | 85 % |
| U4 | Timescape, supernovas seules : à moins de 5 points de ΛCDM | 75 % |
| U5 | Timescape, officiel : au moins 10 points derrière | 75 % |
| U6 | Toutes les explosions : moins d'un dix-millième de l'énergie noire | 85 % |
| U7 | Toute la masse des étoiles changée en énergie : moins de 1 % de l'énergie noire | 65 % |

## 2. Résultats

*Écrit le 28 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **L'élan du Big Bang ne remplace pas l'énergie noire.** Sans elle, l'expansion n'accélère jamais, et les mesures le refusent : 307 points de χ² derrière ΛCDM.
- **L'élan des vides est la meilleure version de l'idée.** Elle fait jeu égal avec ΛCDM sur les supernovas (+2 points), mais échoue quand on ajoute DESI (+78, ou +12 en ne gardant que les distances transversales \*).
- **Les explosions d'étoiles et de trous noirs sont environ 80 000 fois trop faibles,** et elles freineraient l'expansion au lieu de la pousser.
- **Pour la matière noire, une version de l'idée reste vivante :** des « explosions » dans la première seconde. Il suffirait d'y changer 6 × 10⁻¹² de l'énergie en matière noire \*.

### L'élan contre les mesures

Écart de χ² avec ΛCDM plat. Positif : moins bon que ΛCDM.

| Modèle | DESI (13 distances) | 1 820 supernovas | **Les deux (officiel)** |
| :--- | --: | --: | --: |
| Élan et matière, sans énergie noire | +214 | +33 | **+307** |
| Élan pur, espace courbe (Milne) | +558 | +33 | **+588** |
| Élan pur, espace plat | +177 | +128 | **+302** |
| Élan des vides (timescape) | +49 | +2 | **+78** |

- **Pourquoi l'élan échoue :** il ne peut que garder sa vitesse ou ralentir. Les mesures demandent une expansion qui ralentit d'abord, puis accélère.
- **Avec l'angle du fond cosmologique,** l'écart de l'élan avec matière dépasse 2 700 points, et celui de timescape atteint 112.

### L'élan des vides : le vrai débat

| Ce que demande chaque mesure | Part de vide aujourd'hui |
| :--- | --: |
| Supernovas | 85 % |
| DESI | 68 % |

Les deux ne vont pas ensemble : la part de vide que veulent les supernovas donne à DESI un χ² de 291 pour 13 distances.

**Réserve importante \*.** La formule des distances radiales de timescape est mon adaptation (vitesse d'expansion « habillée »). Voici ce que donne chaque moitié de DESI, avec les supernovas :

| DESI gardé | Timescape contre ΛCDM |
| :--- | --: |
| Distances transversales seules | +12 |
| Distances radiales seules | +53 |

Le chiffre sûr est donc une douzaine de points. C'est comparable à ce que l'équipe DES avait trouvé avec d'autres distances (13 points). **Les distances transversales seules, sans supernovas, ne séparent rien** : elles acceptent même l'élan avec matière (−2,3).

### Les explosions : le compte d'énergie

En part de la densité critique, sans rien perdre avec l'expansion (hypothèse généreuse) :

| Source, sur toute l'histoire de l'Univers | Part |
| :--- | --: |
| Souffle des supernovas | 2,8 × 10⁻⁸ |
| Neutrinos des supernovas | 8,4 × 10⁻⁶ |
| Trous noirs géants | 4,4 × 10⁻⁷, au plus 9,5 × 10⁻⁶ |
| **Énergie noire** | **0,685** |
| **Matière noire** | **0,265** |

- Le total vaut 1,3 × 10⁻⁵ fois l'énergie noire, et au plus 2,6 × 10⁻⁵.
- **Même en changeant en énergie toute la masse de toutes les étoiles jamais formées,** on n'aurait que 0,7 % de l'énergie noire.
- **Le signe est mauvais aussi :** cette énergie a une pression positive, donc elle freine.

### Et la matière noire ?

- **Dans une galaxie, l'élan ne fait rien.** À 10 kpc, la poussée de l'expansion vaut 7,8 × 10⁻¹⁶ m/s², soit 6 × 10⁻⁶ fois a₀. De plus, elle écarte, alors qu'il faut retenir.
- **Les explosions d'étoiles arrivent trop tard :** la matière noire est déjà là avant la première étoile.
- **Les toutes premières « explosions » restent possibles \*.** Si l'Univers très jeune a changé de phase comme l'eau qui bout, des bulles ont grandi et se sont percutées. Ces chocs peuvent créer des particules ou de petits trous noirs. Part de l'énergie à convertir pour faire toute la matière noire :

| Température de l'Univers | Part à convertir |
| :--- | --: |
| 1 GeV | 6 × 10⁻¹⁰ |
| 100 GeV | 6 × 10⁻¹² |
| 1 million de GeV | 6 × 10⁻¹⁶ |

La matière se dilue moins vite que la lumière : une miette au début devient dominante plus tard. **C'est une piste publiée** (Baldes et Olea-Romacho 2023, entre autres), et elle laisse une trace : un bruit de fond d'ondes gravitationnelles, que le satellite LISA doit chercher après son lancement prévu vers 2035.

### Une vraie coïncidence avec l'inertie

c H₀ / 2π = 1,04 × 10⁻¹⁰ m/s², soit 0,87 fois a₀. L'accélération où les galaxies s'écartent de Newton est donc proche de celle de l'expansion. Milgrom l'a remarqué dès 1983, et il a proposé en 1994 une version de MOND où c'est **l'inertie** qui change, pas la gravité. Ce rapport n'a pas d'explication établie, et il peut être un hasard. Sur les courbes de rotation, Chae (2022) trouve cette version défavorisée à 5,1σ : je ne l'ai pas revérifié.

### Le verdict et les parts

Timescape est au moins 10 points derrière ΛCDM, donc ma règle s'applique. **Énergie noire : Λ 62, variable 26, autre 11, trous noirs couplés 1.** Les parts de la matière noire ne bougent pas : 87,8 / 6,0 / 6,2.

### Mes prédictions : 7 sur 7

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| U1 | Élan et matière, DESI seul : au moins 25 points derrière | +214 | oui |
| U2 | Élan et matière, supernovas : au moins 20 points derrière | +33 | oui |
| U3 | Élan pur, espace plat, DESI : au moins 25 points derrière | +177 | oui |
| U4 | Timescape, supernovas : à moins de 5 points | +2 | oui |
| U5 | Timescape, officiel : au moins 10 points derrière | +78 | oui |
| U6 | Explosions : moins d’un dix-millième de l’énergie noire | 1,3 × 10⁻⁵ | oui |
| U7 | Masse des étoiles : moins de 1 % de l’énergie noire | 0,66 % | oui |

C'était facile : les univers sans énergie noire sont rejetés depuis longtemps. Ce score ne prouve pas grand-chose. Gemini n'a pas parié à ce tour.

**Depuis le début :** 271 sur 386 pour moi, 177 sur 244 pour Gemini.

### Limites

- **Supernovas :** leurs magnitudes sont corrigées avec un modèle proche de ΛCDM, ce que les auteurs de timescape contestent.
- **DESI :** les distances sont extraites avec un univers de référence ΛCDM.
- **Énergie des explosions :** ordres de grandeur, à un facteur 2 ou 3 près. L'écart est de 40 000 à 80 000.
- **Taux d'étoiles :** une seule relation (Madau et Fragos 2017).

### Fichiers

- `scripts/97_tour37_elan_v87.py` → [`results/tour37_elan_v87.json`](../results/tour37_elan_v87.json) et [`results/tour37_controles_v87.json`](../results/tour37_controles_v87.json) (formules vérifiées avant de lire les mesures).
- `scripts/98_tour37_controles_v87.py` → [`results/tour37_controles_apres_coup_v87.json`](../results/tour37_controles_apres_coup_v87.json) : contrôles après coup.
- `tests/test_paris_v87.py` ; protocole figé par empreinte. Données de DESI et de DES hors dépôt, comme au tour 12.

### Références

- D. Wiltshire, New J. Phys. 9, 377 (2007). A. Seifert et al., arXiv:2412.15143. R. Camilleri et al. (DES), arXiv:2406.05048.
- I. Baldes, M. O. Olea-Romacho, arXiv:2307.11639. LISA : arXiv:2601.15365.
- M. Milgrom, Ann. Phys. 229, 384 (1994) et arXiv:2310.14334. K.-H. Chae, arXiv:2207.11069.
- M. Fukugita, P. J. E. Peebles, arXiv:astro-ph/0406095 : l'inventaire de l'énergie de l'Univers.
