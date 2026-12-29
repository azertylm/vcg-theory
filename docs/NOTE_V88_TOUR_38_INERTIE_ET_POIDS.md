# Note V88 — Tour 38 : l'inertie, la gravité et les trous noirs peuvent-ils peser autant que la matière noire ?

[← V87](NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
