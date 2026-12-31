# Note V101 — Tour 51 : une vraie simulation à trois dimensions

[← V100](NOTE_V100_TOUR_50_FONCTION_LISSE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. La nouvelle fonction et les cas de vérification viennent de Gemini. L'équation est celle de L. Blanchet et C. Skordis.*

## 1. Protocole et engagements avant le calcul

*Écrit le 31 décembre 2026, avant tout code du tour 51.*

**La question.** Au tour 50, une fonction lisse passait quatre épreuves sur cinq. Mais la première, la croissance des structures, était mesurée dans une simulation à une seule dimension, trop clémente. Que devient-elle en trois dimensions ? Et la nouvelle fonction de Gemini réussit-elle les cinq ?

**Ce que je sais déjà.** L'équation simple donne 87 % pour ma meilleure forme, la simulation à une dimension 95 %. Toutes les mesures ont déjà servi : SPARC, Planck, son lentillage, DESI, la forêt Lyman-α à z = 3. Je n'ai lancé ni la nouvelle fonction de Gemini, ni aucun calcul à trois dimensions.

**Un antécédent ?** Je n'en trouve pas pour cette équation. Le livre blanc de décembre 2026 sur MOND (arXiv:2612.15663, lu en partie) range les simulations du khronon parmi les travaux à faire. Russell et al. 2026 (arXiv:2602.21975) ont simulé une autre théorie, avec des neutrinos.

### Volet A. Le code, et ses preuves

L'équation est celle du tour 49, sans la linéariser, sur une grille à trois dimensions :

```math
\rho_K(s)-\frac{c^2}{4\pi G}\nabla\!\cdot\!\big[(1-\mu)\,\nabla s\big]=\rho_\tau ,\qquad \dot{\mathbf v}=-\nabla\Phi-c^2\nabla s
```

- Boîte de 256 Mpc, grille de 128³, autant de particules de poussière et de baryons, de z = 49 à aujourd'hui, deux tirages.
- La même boîte est simulée avec une matière noire froide. Le rapport des deux efface presque tout le hasard du tirage.
- Croissance : racine du rapport des puissances entre k = 0,15 et 0,25 par Mpc, comme avant. But : 90 %.

**Le code ne sert que s'il passe ces cas connus :**

| Cas | Tolérance |
| :--- | :--- |
| Onde plane sans pression (Zel'dovich), selon un axe et selon la diagonale (cas 1 de Gemini) | 0,5 % sur le mode, jusqu'à 80 % du premier croisement |
| Deux fluides, petite onde, limite k grand : exposant de croissance 0,6133 et rapport 0,3515 (cas 2 de Gemini) | 1 % |
| Sphère isolée au repos : gravité de MOND, et s qui suit le potentiel (cas 3 de Gemini) | 3 % |
| Densité choisie d'avance, source calculée, solution retrouvée | 0,1 % de la force |
| Onde plane avec pression et grands contrastes : même résultat que la simulation à une dimension | 1 % |
| Matière noire tiède de 0,5 keV à z = 1 : formule publiée de Viel et al. 2012 (arXiv:1107.4094) | 5 % sur l'amplitude, k de 1 à 3 h par Mpc |

Le dernier cas compte double pour moi : il vérifie que mon code reproduit un effet de rattrapage déjà mesuré par d'autres en trois dimensions.

### Volet B. La croissance en trois dimensions

Six fonctions : ma meilleure forme du tour 50, la forme 1 de Gemini, la fonction DBI de 5,4 Mpc, le meilleur logarithme, la nouvelle fonction de Gemini, et la meilleure du volet D.

**Le témoin du tour 50** est refait en trois dimensions pour trois d'entre elles : une matière noire froide dont les vagues de départ sont réduites selon l'équation simple.

**Contrôle prévu :** grille de 256³ pour ma meilleure forme, un tirage. Si le résultat bouge de plus d'un point, le chiffre officiel est celui de la grille fine.

### Volet C. La nouvelle fonction de Gemini

Les formules n'ont pas survécu au copier-coller. Je les ai reconstruites avec les nombres qu'il donne, et elles les redonnent tous :

```math
s(n)=s_1\left[1-e^{-(n/n_1)^2}\right]+\frac{s_2}{2}\left[1+\mathrm{erf}\,\frac{\ln(n/n_2)}{\sqrt2\,\sigma}\right]
```

avec s₁ = 1,75 × 10⁻⁶, n₁ = 3,5, s₂ = 6,5 × 10⁻⁶, n₂ = 40, σ = 0,09.

Elle passe les cinq épreuves du tour 50, avec les mêmes critères. L'épreuve 1 se lit maintenant en trois dimensions.

**Une épreuve de plus, 5 bis.** Gemini le dit lui-même : sa fonction évite z = 3 exactement, mais son mur est franchi vers z = 2,4. Or DESI mesure la forêt Lyman-α de z = 2,2 à 4,2. L'article donne aussi un résultat pour z ≤ 3,4 seulement : Δ² = 0,411 ± 0,043 et pente −2,295 ± 0,030. Je calcule l'effet de la fonction dans les sept tranches de z = 2,2 à 3,4, j'en fais la moyenne à poids égaux, et je la compare à ce résultat. Δχ² sous 4 face à la matière noire froide. Les poids égaux sont mon hypothèse.

**Mesuré aussi, sans compter :** une petite boîte de 64 Mpc, grille de 128³, arrêtée à z = 3, 2,6 et 2,2. Elle montre si les régions peu denses, qui franchissent le mur plus tôt, changent la réponse entre k = 0,5 et 1 par Mpc.

### Volet D. Je cherche dans la même famille

216 réglages : s₁ = 1,5, 1,75, 2,0 ou 2,25 × 10⁻⁶ ; n₁ = 2,5, 3,5 ou 5 ; s₂ = 5, 6,5 ou 8 × 10⁻⁶ ; n₂ = 35, 40 ou 45 ; σ = 0,09 ou 0,15. Je garde ceux qui passent les épreuves 2, 3, 5 et 5 bis, à paramètres cosmologiques fixes. Celui qui grandit le mieux selon l'équation simple passe l'épreuve 4 et la simulation à trois dimensions.

### Volet E. Une raison physique pour s ≈ 10⁻⁵ ?

Gemini répond non. Je n'ai pas de calcul à ajouter. Je note une erreur : il attribue à EMOND (Zhao et Famaey 2012) une échelle de (1 000 km/s)², soit 10⁻⁵ c². L'article (arXiv:1207.6232, lu à travers un résumé) utilise environ (2 400 km/s)², soit 6 × 10⁻⁵ c², sans la tirer d'une théorie.

### Règle pour les parts, écrite d'avance

| Résultat | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Une fonction réussit les cinq épreuves et la 5 bis, croissance lue en trois dimensions | 89,0 | 5,0 | 3,0 | 2,5 | 0,5 |
| Une fonction réussit 1 (en trois dimensions), 2 et 3, aucune ne réussit tout | 89,5 | 4,5 | 3,0 | 2,5 | 0,5 |
| Aucune ne réussit 1 (en trois dimensions), 2 et 3 | 90,0 | 4,0 | 3,0 | 2,5 | 0,5 |

Si le code échoue à ses cas connus, rien ne bouge.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | En trois dimensions, ma meilleure forme garde entre 85 et 90 % de la croissance | 65 % |
| T2 | Elle dépasse 90 % | 20 % |
| T3 | Le témoin de ma meilleure forme finit à 91 % ou moins (95 % en une dimension) | 75 % |
| T4 | La nouvelle fonction de Gemini passe les épreuves 2 et 3 | 70 % |
| T5 | Elle passe l'épreuve du fond cosmologique | 85 % |
| T6 | Elle passe la forêt Lyman-α à z = 3 | 85 % |
| T7 | Elle passe l'épreuve 5 bis | 60 % |
| T8 | Dans la petite boîte, à z = 2,2, elle change l'amplitude de plus de 5 % | 65 % |
| T9 | Au moins une fonction réussit tout, 5 bis comprise | 15 % |

**Paris de Gemini (tour 51).** Croissance en trois dimensions de ma meilleure forme : 87 %, fourchette de 83 à 91 % (68 % de confiance), avec l'effet MOND, que mon code inclut. Plus de 90 % : 15 %. Sa nouvelle fonction passe les cinq épreuves telles qu'énoncées : « oui, calculé ». Parts : particules 87,5, mixte 4,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.
