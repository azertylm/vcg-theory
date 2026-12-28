# Note V87 — Tour 37 : l'élan du Big Bang et les explosions peuvent-ils remplacer l'énergie noire ?

[← V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
