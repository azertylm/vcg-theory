# Note V89 — Tour 39 : l'inertie peut-elle naître du vide ? Et la matière noire, de trous noirs du Big Bang ?

[← V88](NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Idées de Valentin Richaud, réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 39.*

**D'où vient ce tour.** Au tour 38, une piste restait ouverte : l'inertie naîtrait du vide, donc de l'énergie noire (Milgrom 1999). Sa formule donne a₀ = 10,8 × 10⁻¹⁰ m/s², soit 9 fois trop. Gemini a refait ce calcul et confirme le facteur 9. Il propose une famille de lois, teste l'effet Unruh des orbites en espace plat, et pose trois questions. Et Valentin insiste sur les trous noirs et sur l'énergie du Big Bang : il existe une version de cette idée qui n'a pas été calculée ici, celle des **trous noirs nés dans la première seconde**.

### Volet A — Relecture de Gemini

Chaque nombre de sa réponse est recalculé. Trouvé à la main avant tout code : sa loi n = 4 dépasse 1 au plus de 8,9 %, à a = 2,8 a₀ (il dit 6 %, vers 4 à 5 a₀) ; et la formule de sa troisième question mélange a/a₀ et a/a_Λ.

### Volet B — Ce que lit vraiment une étoile en orbite

La formule de Milgrom vaut pour une accélération en ligne droite, éternelle. Une étoile tourne. Gemini ne savait traiter l'orbite que sans énergie noire. Le calcul exact est possible : dans l'espace de de Sitter plongé en cinq dimensions, la fonction du vide le long d'une orbite de rayon r et de pulsation Ω est

W = −1 / {16π² [(1 − r²) sinh²(t/2) − r² sin²(Ωt/2)]}, en unités de l'horizon.

Température lue : T(E) = E / ln[F(−E)/F(E)], pour un écart d'énergie E.

**Critère.** L'idée tient sous cette forme s'il existe un E pour lequel T dépend de l'accélération seule : moins de 10 % de variation entre 30 et 300 km/s, pour a de 0,1 à 10 a₀.

Autre lecture possible, sur un temps très court : là, le vide ne voit que a² + a_Λ², quel que soit le mouvement. C'est la porte qui reste ouverte. Elle permet toute loi g_N = F(√(a² + a_Λ²)), et le volet C la teste.

### Volet C — Les lois du vide face à SPARC (question 3 de Gemini)

Galaxies de qualité 1 ou 2, inclinaison d'au moins 30°. Rapports masse/lumière, distance et inclinaison ajustés avec leurs erreurs ; une dispersion commune, et des résidus corrélés comme au tour 3. Lois, chacune avec **un seul** réglage :

- McGaugh (référence), μ₂D, Milgrom 1999, « standard » (n = 2), n = 4, avec a₀ libre ;
- **officiel : la famille de Gemini, a_Λ fixé par l'énergie noire (5,42 × 10⁻¹⁰ m/s²) et n libre.** C'est la seule qui ne règle pas a₀ à la main.

Δ = −2 ln L (loi) − (−2 ln L (McGaugh)). Échec au-delà de + 9 si l'intervalle à 95 % (tirage des galaxies) reste au-dessus de 0. Et comparaison des galaxies de l'amas de la Grande Ourse aux autres, faute de table des champs externes (le CDS ne la donne pas). SPARC ne modifie plus les parts (tour 10).

### Volet D — Saturne

Précession du périhélie pour chaque loi, contre −0,32 ± 0,47 milliseconde d'arc par siècle (Pitjeva et Pitjev 2013).

### Volet E — Les étoiles doubles (question 2 de Gemini)

Lois du vide avec et sans le champ de la Galaxie, contre les paires de Gaia DR3 (El-Badry et al. 2021) et DR4 (liste de Kadlec, non relue). **Pas à l'aveugle :** les mêmes paires ont servi au tour 18.

### Volet F — a₀ dans le passé (question 1 de Gemini)

Le calcul du tour 38 avec deux erreurs de plus : l'inclinaison (0,03 dex sur la vitesse, propre à chaque relevé) et le gaz moléculaire (masse de gaz fausse de 0,15 dex par unité de z, la même pour tous, gaz = moitié des baryons). Puis chaque relevé retiré tour à tour.

### Volet G — La lumière n'a pas d'inertie

Si seule l'inertie de la matière change, la lumière ne sent que les baryons. Le lentillage de Li et al. 2026 (vrais redshifts, déjà vu) est comparé à ce que donnent les baryons seuls.

### Volet H — Les trous noirs du Big Bang

Entre 10¹⁷ et 10²² g, la masse d'un astéroïde, ils pourraient encore être **toute** la matière noire (revues de 2026 : arXiv:2601.06024, arXiv:2606.12775). Je calcule :

1. la part de l'énergie du Big Bang à mettre dans ces trous noirs, et l'âge de l'Univers à ce moment ;
2. leur nombre près de nous, leur taille, leur durée de vie ;
3. les ondes gravitationnelles que leur naissance aurait laissées, calculées de bout en bout (noyau de Kohri et Terada 2018, bruit de LISA de Robson et al. 2019, 4 ans), avec contrôle sur le cas plat connu, 0,822 A².

**Critère.** L'idée est testable si LISA voit ces ondes à plus de 10 sur toute la fenêtre, dans le cas simple (fluctuations gaussiennes).

### Mes parts

Rien ici n'est une donnée nouvelle : **les parts ne bougent pas.** Je sépare seulement ce que j'appelais « MOND et autres » (6,0 %) : **MOND 3,0, trous noirs du Big Bang 2,5, autre 0,5.** Total inchangé : particules 88,0, hybride 6,0. Gemini garde 90,0 / 0,7 / 6,0 / 3,3.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| P1 | Volet B, petits écarts d'énergie : à 200 km/s, l'orbite lit 1 000 à 2 000 fois moins que la ligne droite, et proportionnellement à v | 95 % |
| P2 | Volet B : aucun E ne passe le critère | 90 % |
| P3 | Volet C, officiel : échec, Δ ≥ + 30 | 85 % |
| P4 | Volet C : Milgrom 1999, a₀ libre, fait moins bien que McGaugh d'au moins 9 | 75 % |
| P5 | Volet C : la Grande Ourse ne diffère pas des autres à 2σ | 70 % |
| P6 | Volet E : sans champ de la Galaxie, les lois du vide sont rejetées à 5σ par DR3 et par DR4 | 85 % |
| P7 | Volet F : avec les deux erreurs de plus, l'écart passe sous 9 en valeur absolue | 80 % |
| P8 | Volet G : baryons seuls rejetés à plus de 10σ | 95 % |
| P9 | Volet H : LISA dépasse 10 sur toute la fenêtre, cas gaussien | 90 % |

**Déjà connu, donc pas à l'aveugle :** SPARC, les étoiles doubles et a₀(z) ont servi aux tours précédents ; que la température d'une orbite dépend de la vitesse est publié en espace plat (Biermann et al. 2020) ; un rapport signal sur bruit de 10³ à 10⁴ pour LISA est publié (arXiv:2601.05069).
