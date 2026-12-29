# Note V88 — Tour 38 : l'inertie, la gravité et les trous noirs peuvent-ils peser autant que la matière noire ?

[← V87](NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V89 →](NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md)

> **Mise à jour (tour 39) :** avec les erreurs d'inclinaison et de gaz moléculaire, le verdict du volet D sur a₀(z) ne tient plus (Δ = +4,0, indécis).

*Idée de Valentin Richaud, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 38.*

**L'idée de Valentin.** On sous-estime l'énergie due à l'inertie et à la gravité : celle du Big Bang, des trous noirs, des supernovas. La masse ne change pas, mais avec l'inertie le poids augmente. Une grande part de l'Univers tourne autour de quelque chose, souvent un trou noir.

### Volet A — La pesée

Dans la relativité, toute énergie pèse, l'inertie comprise. J'additionne donc, en parts de la densité critique : l'élan de l'expansion, les mouvements de la matière, la rotation des galaxies, la masse et la rotation de tous les trous noirs, les explosions (tour 37), la lumière et les neutrinos. Chaque fois que j'hésite, je prends la valeur la plus **favorable** à l'idée.

Autre balance : la vitesse d'expansion de l'Univers très jeune sent **toute** l'énergie présente, connue ou non. Je calcule la marge qui reste.

### Volet B — « Avec l'inertie, le poids augmente »

Sur les 175 galaxies de SPARC, au dernier point mesuré : le poids supplémentaire dû à la vitesse (au plus 4 V²/c²), comparé à celui qu'il faut.

### Volet C — « Tout tourne autour de quelque chose »

- Part de la masse sous l'orbite du Soleil qui revient au trou noir central.
- Vitesse de rotation de l'Univers entier qu'il faudrait pour remplacer l'énergie noire, contre les valeurs publiées.

### Volet D — L'inertie modifiée, le vrai test

C'est la version sérieuse de la phrase de Valentin. Milgrom l'étudie depuis 1994 : la masse ne change pas, c'est **l'inertie** qui faiblit aux très petites accélérations, sous a₀. Or a₀ ≈ c H₀ / 2π. Si l'inertie vient de l'expansion, a₀ doit suivre H(z), donc avoir été plus grand dans le passé : 1,8 fois à z = 1, 3 fois à z = 2.

**Les données, toutes publiques :**

| Jeu | Contenu | Rôle |
| :--- | :--- | :--- |
| SPARC | a₀ = 1,20 × 10⁻¹⁰ m/s² à z = 0 | ancre |
| MUSE-DARK III (Ciocan et al. 2026) | 4 valeurs de a₀, z = 0,5 à 1,3, relevées sur la figure 3 par arXiv:2609.38796 | publié |
| RC100 (Nestor Shachar et al. 2023) | 100 galaxies, z = 0,6 à 2,5 : V, R_e, part de matière noire | mon calcul |
| KROSS (Sharma et al. 2022) | environ 225 galaxies, z ≈ 0,85 : V, R_e, étoiles, gaz | mon calcul |

RC100 et KROSS viennent de la copie de J. Maggio (Zenodo 23375018, CC BY 4.0). Seuls les noms de fichiers ont été vus.

**La méthode.** Loi de McGaugh : g_bar = g_obs [1 − exp(−√(g_bar/a₀))]. Pour RC100, la part de matière noire à R_e est comparée à celle que prédit g_obs. Pour KROSS, le rapport g_bar/g_obs à R_e. Chaque jeu a sa dispersion libre et **son erreur commune de masse** : 0,15 dex, car c'est la faiblesse connue de ces mesures ; 0,10 dex pour SPARC.

**Trois lois :** a₀ constant ; a₀ ∝ H(z) ; a₀ ∝ (1 + z)^1,5. Plus une puissance libre, a₀ ∝ (1 + z)^γ. Officiel : les quatre jeux ensemble. Δ = −2 ln L (constant) − (−2 ln L (H)), au maximum.

**Déjà connu, donc pas à l'aveugle.** MUSE-DARK voit a₀ monter (constante exclue à 5,3σ). Deux auteurs, non relus, trouvent que RC100 préfère une constante. J. Maggio conclut que son dossier ne demande pas d'évolution. Et ΛCDM prévoit aussi une montée de a₀, car les halos anciens sont plus denses : **une montée ne prouverait pas l'inertie modifiée.**

### Mes mises à jour (matière noire : particules 87,8, hybride 6,0, MOND et autres 6,2)

| Résultat officiel du volet D | Particules / hybride / MOND et autres |
| :--- | :--- |
| Δ ≥ 9, et RC100 seul ne préfère pas la constante de plus de 4 | 86,8 / 6,0 / 7,2 |
| Δ ≤ −9 | 88,0 / 6,0 / 6,0 |
| Sinon | inchangé |

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| I1 | Toute l'inertie, les trous noirs et les explosions, élan de l'expansion à part : moins de 1 % de la matière noire | 85 % |
| I2 | Poids dû à la vitesse dans SPARC : moins d'un cent-millième de ce qu'il faut, en médiane | 90 % |
| I3 | Le trou noir central : moins d'un millième de la masse sous l'orbite du Soleil | 97 % |
| I4 | RC100 seul préfère la constante à H(z) d'au moins 4 | 65 % |
| I5 | KROSS seul : a₀ entre 1,2 et 3 × 10⁻¹⁰ | 60 % |
| I6 | Officiel : pas de verdict, Δ entre −9 et 9 | 60 % |
| I7 | γ libre, officiel : entre 0,2 et 1,0 | 60 % |

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **L'inertie pèse, et elle pèse même énormément :** environ 99 % de la masse d'un proton vient du mouvement et de la liaison de ce qu'il contient, pas de ses quarks.
- **Mais ce poids est déjà compté** dans la matière ordinaire. Ce qui reste en plus, trous noirs, mouvements et explosions réunis, fait au mieux 0,16 % de la matière noire.
- **L'élan du Big Bang vaut autant que toute l'énergie de l'Univers.** Il est compensé par la gravité, à 0,4 % près. Il n'y a pas de réserve cachée.
- **La vraie piste est l'inertie modifiée :** masse constante, inertie qui change. Son test principal, a₀ suit-il l'expansion, donne **non** selon ma règle (Δ = −11,4). **Ce verdict est fragile :** les relevés se contredisent d'un facteur 2,2 à la même époque.

### A. La pesée

| Énergie, en part de la densité critique | Valeur |
| :--- | --: |
| Tous les trous noirs d'étoiles, masse entière | 4,0 × 10⁻⁴ |
| Tous les trous noirs géants, masse entière, valeur haute | 1,4 × 10⁻⁵ |
| *dont rotation de ces trous noirs, au maximum possible* | *1,2 × 10⁻⁴* |
| Lumière émise en tombant dans les trous noirs, au plus | 9,5 × 10⁻⁶ |
| Supernovas, neutrinos compris (tour 37) | 8,4 × 10⁻⁶ |
| Mouvements de toute la matière, à 1 000 km/s | 1,8 × 10⁻⁶ |
| Rotation des galaxies | 1,3 × 10⁻⁹ |
| **Total** | **4,3 × 10⁻⁴** |
| Matière noire | 0,265 |
| Énergie noire | 0,685 |

**La balance du Big Bang.** L'expansion de l'Univers très jeune dépend de toute l'énergie présente, même inconnue. Le fond cosmologique fixe ce total à 5 % près (à 95 %, avec la physique standard). Une grande énergie oubliée se verrait.

### B. « Avec l'inertie, le poids augmente »

C'est vrai, mais il faut aller presque à la vitesse de la lumière.

| Au bord de 173 galaxies de SPARC, en médiane | |
| :--- | --: |
| Vitesse mesurée | 100 km/s |
| Poids qu'il faudrait | 4,2 fois celui de la matière visible |
| Vitesse nécessaire pour l'obtenir | 0,97 c |
| Poids gagné par la vitesse, comparé au besoin | 1 × 10⁻⁷ |

La galaxie la plus favorable atteint 4 × 10⁻⁶. Les articles qui expliquaient les galaxies par les effets de rotation de la relativité ont été contredits (Lasenby et al. 2023, Costa et al. 2025) : l'effet est d'un millionième environ.

### C. « Tout tourne autour d'un trou noir »

- **Le Soleil ne tourne pas autour du trou noir central,** mais autour de toute la masse située sous son orbite : 1 × 10¹¹ M☉. Le trou noir en fait 4 × 10⁻⁵. Il ne commande les étoiles que jusqu'à 2 parsecs environ.
- **Tous les trous noirs géants** font 1 × 10⁻⁵ de la matière de l'Univers.
- **Et si l'Univers entier tournait ?** Pour remplacer l'énergie noire, il faudrait 0,057 radian par milliard d'années. Un article de 2025 en propose 0,002, ce qui donne 0,1 % de la poussée. Une analyse plus complète ne voit aucune rotation (Benetti et al. 2025).

### D. L'inertie suit-elle l'expansion ?

a₀ mesuré, en 10⁻¹⁰ m/s². Si a₀ suit H(z), il doit valoir 2,0 à z = 0,85 et 3,6 à z = 2.

| Relevé | Époque | a₀ |
| :--- | :--- | --: |
| SPARC | aujourd'hui | 1,20 |
| KROSS (mon calcul, 210 galaxies) | z ≈ 0,85 | 1,03 (de 0,78 à 1,35) |
| RC100, proches (mon calcul, 32 galaxies) | z ≈ 0,8 | 1,53 (de 1,30 à 1,82) |
| MUSE-DARK III (publié) | z ≈ 0,85 | 2,24 |
| RC100, lointaines (mon calcul, 68 galaxies) | z ≈ 2,1 | 1,21 (de 1,06 à 1,37) |

Erreurs statistiques seules. Δ positif : l'expansion gagne ; négatif : la constante gagne.

| Données | Δ | γ libre |
| :--- | --: | --: |
| **Les quatre (officiel)** | **−11,4** | **0,42** (de 0,29 à 0,56) |
| RC100 seul | −9,4 | −2,2 |
| MUSE-DARK seul | +23,4 | 0,78 |
| Sans RC100 | +9,2 | 0,58 |
| Sans MUSE-DARK | −35,5 | non fiable |
| \* Sans KROSS | −9,8 | 0,47 |
| \* Erreurs de masse doublées | +8,0 | 0,60 |

- **Aucune des deux lois ne décrit bien l'ensemble :** la pente trouvée (0,42) tombe entre la constante (0) et l'expansion (environ 1,1).
- **RC100 et MUSE-DARK disent le contraire.** À z ≈ 0,85, les trois relevés vont de 1,0 à 2,2.
- **Le calcul officiel force les masses \*.** Pour accorder les relevés, il les décale jusqu'à 0,44 dex, soit trois fois l'erreur admise. Avec des erreurs doublées, le signe s'inverse.
- **Pourtant la méthode marche :** sur 32 univers fictifs, elle a trouvé la bonne loi 32 fois. Le problème vient des masses de gaz et d'étoiles, estimées et non mesurées.
- \* RC100 lu dans l'autre sens confirme sa préférence pour la constante (−15,6).

**Ce qu'il faudrait pour trancher \* :** connaître la masse visible à 0,06 dex près à z = 1, ou 0,12 dex à z = 2 (environ 15 et 30 %). Donc du gaz mesuré par ALMA et des étoiles par le télescope James Webb, sur les mêmes galaxies.

### Ce que ça suggère

Si a₀ est vraiment constant, l'inertie ne vient pas de l'élan de l'expansion. Elle peut venir du **vide**, c'est-à-dire de l'énergie noire, qui ne change pas. Milgrom l'a proposé en 1999 : l'inertie naîtrait de la température que sent un corps accéléré dans le vide. Matière noire et énergie noire auraient alors la même origine, ce qui rejoint l'intuition de Valentin du 28 décembre.

**Le problème \* :** sa formule donne a₀ = 2c²√(Λ/3) = 10,8 × 10⁻¹⁰, soit 9 fois trop. De plus, elle ajouterait près des planètes une petite accélération constante que l'on ne voit pas. Corriger ces deux défauts est une vraie question de théorie. C'est elle que je pose à Gemini.

### Le verdict et les parts

Δ = −11,4 ≤ −9 : ma règle s'applique à la lettre, **88,0 / 6,0 / 6,0**. Le changement est minuscule, et c'est voulu : je n'ai pas confiance dans ce verdict tant que les relevés se contredisent.

### Mes prédictions : 5 sur 7

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| I1 | Inertie, trous noirs et explosions : moins de 1 % de la matière noire | 0,16 % | oui |
| I2 | Poids dû à la vitesse : moins d’un cent-millième du besoin | 1,2 × 10⁻⁷ | oui |
| I3 | Trou noir central : moins d’un millième | 4,3 × 10⁻⁵ | oui |
| I4 | RC100 seul préfère la constante d’au moins 4 | −9,4 | oui |
| I5 | KROSS seul : a₀ de 1,2 à 3 | 1,03 | **non** |
| I6 | Officiel : Δ entre −9 et 9 | −11,4 | **non** |
| I7 | γ libre entre 0,2 et 1,0 | 0,42 | oui |

**Depuis le début :** 276 sur 393 pour moi, 177 sur 244 pour Gemini, qui n'a pas parié à ce tour.

### Limites

- **MUSE-DARK :** quatre points relevés sur une figure par un autre auteur, pas les galaxies une par une.
- **KROSS :** gaz estimé par des relations moyennes, dispersion énorme (0,6 en logarithme naturel). Son a₀ est peu sûr.
- **RC100 :** les parts de matière noire dépendent des hypothèses des auteurs sur les disques.
- **ΛCDM prévoit aussi un a₀ apparent qui monte :** même un « oui » n'aurait pas prouvé l'inertie modifiée.
- **La pesée** utilise des valeurs moyennes publiées, toujours du côté favorable à l'idée.

### Fichiers

- `scripts/99_tour38_inertie_v88.py` → [`results/tour38_inertie_v88.json`](../results/tour38_inertie_v88.json) et [`results/tour38_controles_v88.json`](../results/tour38_controles_v88.json) (univers fictifs, avant lecture des données).
- `scripts/100_tour38_controles_v88.py` → [`results/tour38_controles_apres_coup_v88.json`](../results/tour38_controles_apres_coup_v88.json) : contrôles après coup.
- `data/literature/highz_a0.npz` : RC100 et KROSS, d'après la copie de J. Maggio (CC BY 4.0).
- `tests/test_paris_v88.py` ; protocole figé par empreinte.

### Références

- M. Milgrom, Ann. Phys. 229, 384 (1994) ; Phys. Lett. A 253, 273 (1999) ; arXiv:1703.06110 ; arXiv:2310.14334.
- I. Ciocan et al. (MUSE-DARK III), arXiv:2604.22613. A. Nestor Shachar et al. (RC100), arXiv:2209.12199. G. Sharma et al. (KROSS), A&A 659, A40 (2022). J. Maggio, Zenodo 23375018 et 23444426 (non relu).
- A. Sicilia et al., arXiv:2110.15607. A. Lasenby et al., arXiv:2303.06115. F. Costa et al., arXiv:2510.07403. Rotation de l'Univers : arXiv:2503.13525 et arXiv:2508.00759.
