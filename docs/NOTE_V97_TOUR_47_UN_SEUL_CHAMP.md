# Note V97 — Tour 47 : la VCG avec un seul champ

[← V96](NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini a relu les équations de départ avant ce protocole.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 47.*

**La question.** La VCG à deux phases est bloquée (Note V86). Peut-on la remplacer par un seul champ de temps, sans interrupteur ? Je teste l'équation la plus simple de ce type contre les cinq conditions fixées au tour 36.

### L'équation

C'est celle de Blanchet et Skordis (2024, arXiv:2404.06584 ; 2025, arXiv:2507.00912). Elle n'est pas de nous.

```math
S=\frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,\big[R-2\mathcal J(\mathcal Y)+2\mathcal K(\mathcal Q)\big]+S_{\rm matière}
```

- **Q** dit à quelle vitesse le temps du khronon s'écoule. **K(Q)** est son énergie : c'est elle qui fait la poussière.
- **Y** mesure l'accélération du khronon. **J(Y)** fait la loi de gravité des galaxies. Je garde μ₂D, avec a₀ = 0,77 × 10⁻¹⁰ m/s².

Je note s = Q − 1 et f(s) = dK/dQ. Trois conséquences suffisent :

1. **Dans l'Univers,** f = I₀/a³, avec I₀ = 3 Ω_d H₀²/c². La poussière se dilue comme de la matière.
2. **Autour d'une galaxie au repos,** s = q − Φ/c², où Φ est le potentiel. La densité de poussière vaut c² f(s)/(8πG).
3. **Pour les petites ondulations,** la vitesse du son est celle de leur équation 4.31 :

```math
c_s^2=c_{\rm ad}^2\left[1+\frac{c_{\rm ad}^2k^2}{4\pi Ga^2\rho(1+w)}\right]^{-1}
```

### Ce que cela change pour la VCG

**La règle de phase sort de l'équation, sans rien ajouter.** Le point 2 dit que la quantité de poussière ne dépend que d'une chose : **la profondeur du puits de gravité.** Puits peu profond (une galaxie) : presque pas de poussière, la loi de type MOND domine. Puits profond (un amas) : beaucoup de poussière. Le moratoire du tour 31 l'autorise, car rien n'est choisi à la main.

L'idée d'une gravité qui dépend de la profondeur du puits existe déjà : EMOND (Zhao et Famaey 2012 ; Hodson et Zhao 2017). Des équations voisines ont été testées sur le lentillage (Mistele et al. 2023) et sur des amas simplifiés (Durakovic et Skordis 2023).

### Le point qui m'inquiète

Quand k est grand, la formule 4.31 donne c_s² k²/a² → 4πGρ. **La pression annule alors exactement le poids de la poussière sur elle-même : elle cesse de s'agglomérer.** En général, avec |J_Y| compris entre 0 (forte gravité) et 1 (faible gravité) :

```math
r=\frac{\text{pression}}{\text{poids}}=\frac{k^2}{a^2\mu_{\rm eff}^2+|\mathcal J_{\mathcal Y}|\,k^2},\qquad \mu_{\rm eff}^2=\tfrac12\,\mathcal K''
```

Pour que les galaxies et les amas se forment, il faut r petit. Donc K″ grand. Or K″ grand met beaucoup de poussière dans les galaxies. **Les deux exigences se heurtent.** Les auteurs écrivent qu'ils laissent la comparaison complète aux données pour plus tard. Je n'ai pas trouvé ce calcul publié.

### Ce que je calcule

**A. La fonction K.** Officielle : celle des auteurs, dite DBI, à deux nombres :

```math
\mathcal K=\frac{2\mu^2}{\lambda}\left[1-\sqrt{1-\lambda(\mathcal Q-1)^2}\right]
```

1/μ est une longueur, et s_max = 1/√λ est la profondeur au-delà de laquelle la poussière ne peut plus tenir au repos. Grille : 1/μ de 10 kpc à 30 Mpc, s_max de 10⁻⁷ à 1. Contrôles prévus : une loi de puissance f ∝ (1 + d/d₀)ⁿ, et une « marche », la forme la plus favorable que j'imagine.

**B. La croissance des structures.** Deux fluides, poussière et baryons, de a = 3 × 10⁻⁵ à aujourd'hui, comparés à une matière noire froide dans le même calcul. T(k) est le rapport des amplitudes aujourd'hui. J_Y suit l'accélération moyenne de l'Univers à chaque époque ; contrôles avec J_Y = −1 et J_Y = 0.

**C. Les galaxies.** Les 145 galaxies de SPARC, avec Υ = 0,5 et 0,7. La poussière forme une atmosphère au repos. Sa masse est limitée à celle du halo que la galaxie aurait dans ΛCDM (Moster 2013). Champ externe de 0,03 × 1,2 × 10⁻¹⁰ m/s², comme au tour 15.

**D. Les amas.** Les 12 amas X-COP du tour 15. Même atmosphère, comparée à la masse qui manque à la loi μ₂D à R₅₀₀ et à 0,2 R₅₀₀.

**E. Les deux exemples des auteurs :** 1/μ = 22,3 Mpc avec λ = 1, et 1/μ = 223 kpc avec λ = 30.

**F. Les nombres de Gemini :** pour 1/μ = 1 Mpc et une galaxie à 150 km/s, un effet d'au plus 1 % à 20 kpc et de 15 à 50 % à 100 kpc.

### Les critères

| | Critère |
| :--- | :--- |
| **Galaxies** | La poussière change la gravité de 10 % au plus au dernier point mesuré, dans au moins 90 % des galaxies |
| **Croissance, grande échelle** | T ≥ 0,9 à k = 0,2 par Mpc, et une densité de poussière qui ne s'écarte pas de a⁻³ de plus de 2 % depuis a = 10⁻³ |
| **Croissance, petite échelle** | T ≥ 0,5 à k = 1 par Mpc |
| **Amas** | L'atmosphère au repos fournit de 70 à 150 % de la masse manquante à R₅₀₀, dans au moins 10 amas sur 12 |

### Le verdict

| Résultat | Condition | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- | :--- |
| **Fenêtre large** | Au moins trois points voisins de la grille passent les quatre critères | 85,0 / 9,0 / 3,0 / 2,5 / 0,5 |
| **Fenêtre étroite** | Au moins un point passe « galaxies » et « grande échelle », mais pas de fenêtre large | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |
| **Pas de fenêtre** | Aucun point ne passe les deux | 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |

**Ce que dirait un échec :** cette famille de fonctions, avec une poussière au repos, ne suffit pas. Pas que toute théorie à un seul champ est fausse. **Ce que dirait une réussite :** la VCG a une nouvelle base de travail, empruntée à des équations déjà publiées. Pas qu'elle est vraie.

Les cinq conditions du tour 36 seront notées une par une, au meilleur point de la grille : celui qui passe « galaxies » et a le plus grand T à k = 0,2 par Mpc.

### Ce que je sais déjà

J'ai fait des estimations à la main avant d'écrire ces lignes. Elles donnent une fenêtre très étroite, ou nulle, vers 1/μ = 200 kpc et s_max = 4 × 10⁻⁶. Pour les deux exemples des auteurs, elles donnent une croissance bien trop faible. Mes prédictions ne sont donc pas naïves.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| M1 | Les deux exemples des auteurs : T < 0,3 à k = 0,2 par Mpc | 80 % |
| M2 | Au moins un point DBI passe « galaxies » et « grande échelle » | 60 % |
| M3 | Aucun point DBI ne passe « galaxies » et « petite échelle » | 75 % |
| M4 | Aucun point ne passe « galaxies » et « amas » | 65 % |
| M5 | La marche passe « galaxies » et « petite échelle » | 50 % |
| M6 | Verdict : fenêtre étroite | 55 % |
| M7 | Gemini : l'effet à 20 kpc est bien sous 1 % | 80 % |
| M8 | Gemini : l'effet à 100 kpc est entre 15 et 50 % de la masse des baryons | 55 % |

