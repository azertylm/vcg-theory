# Note V89 — Tour 39 : l'inertie peut-elle naître du vide ? Et la matière noire, de trous noirs du Big Bang ?

[← V88](NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V90 →](NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md)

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **L'inertie née du vide, sous sa forme simple, ne tient pas.** Une étoile en orbite ne peut pas lire son accélération dans le vide comme le ferait un corps en ligne droite : à 200 km/s, elle lit 1 433 fois trop peu, et ce qu'elle lit dépend de sa vitesse.
- **La valeur non plus.** Si l'énergie noire fixe l'échelle, les galaxies rejettent la meilleure loi de la famille de Gemini : Δ = +242. Le facteur 9 n'est pas un détail à corriger, c'est ce que disent les galaxies elles-mêmes.
- **Et la lumière tranche :** autour des galaxies, elle est déviée 10 à 40 fois plus que ne le peut la matière visible. Or la lumière n'a pas d'inertie à modifier.
- **La version de l'idée de Valentin qui reste debout, ce sont les trous noirs nés du Big Bang.** Il suffirait d'y mettre un millionième de milliardième de l'énergie de départ pour faire toute la matière noire. Rien ne l'interdit aujourd'hui entre 10¹⁷ et 10²² g, et le satellite LISA pourra trancher pour l'essentiel de cette fenêtre.

### A. Ce que Gemini a juste, ce qu'il faut corriger

Son calcul est bon : a_Λ = 5,42 × 10⁻¹⁰, a₀ = 10,84 × 10⁻¹⁰ m/s², facteur 9,03. Ses trois autres vérifications aussi : la famille en n, Saturne, la pesée des énergies.

| Point | Gemini | Recalculé |
| :--- | :--- | :--- |
| Dépassement de sa loi n = 4 | 6 %, vers 4 à 5 a₀ | 8,9 %, à 2,8 a₀ |
| Formule de sa question 3 | écrite avec x = a/a₀ | valable avec a/a_Λ ; sinon a₀ est faux d'un facteur 2 |
| Orbite en espace plat | effet « 1 400 fois trop fort » | l'effet est 1 431 fois trop **faible** |
| Étoiles doubles, avec champ de la Galaxie | + 15 à + 20 % | vrai pour McGaugh (+19 %) ; + 5 % seulement pour la loi standard qu'il compare |
| n qu'il faudrait pour a₀ observé | non donné | 9,0, mais l'inertie dépasserait alors la masse de 46 % |

### B. Ce que lit une étoile en orbite

Calcul exact avec énergie noire, ce que Gemini ne savait pas faire. Vérifié sur trois cas connus à mieux que 0,01 %. Pour a = a₀, avec un thermomètre sensible aux plus petites énergies :

| Vitesse | Lecture, comparée à ce qu'exige Newton |
| :--- | --: |
| 30 km/s | 1 / 9 546 |
| 100 km/s | 1 / 2 865 |
| 200 km/s | 1 / 1 433 |
| 300 km/s | 1 / 956 |

- **La lecture suit la vitesse, pas l'accélération.** Deux étoiles de même accélération mais de vitesses différentes n'auraient pas la même inertie.
- **Aucun réglage du thermomètre ne passe le critère.** Le meilleur laisse 24 % d'écart entre 30 et 300 km/s, contre 10 % admis. \* Et à ce réglage, la lecture ne dépend presque plus de l'accélération : puissance 0,08 à 0,15, alors que Newton demande 1.
- **Aux grandes énergies,** le thermomètre lit surtout la durée du tour.
- **La porte qui reste ouverte :** sur un temps très court, le vide voit bien a² + a_Λ² pour tout mouvement (vérifié : 1,0490 pour 1,0490 attendu). Mais à a = a₀, cette quantité ne change la température que de 2,4 %. Il faudrait que l'inertie réagisse violemment à un changement minuscule, sans que rien ne dise pourquoi.

Le calcul en espace plat était déjà publié (Biermann et al. 2020). Je n'ai pas cherché à fond si la version avec énergie noire l'est : je ne la présente pas comme une découverte.

### C. Les lois du vide face à 149 galaxies

Un réglage par loi. Δ positif : moins bien que McGaugh.

| Loi | Réglage trouvé | Δ | Intervalle à 95 % | χ² par point, erreurs publiées seules |
| :--- | --: | --: | :-: | --: |
| McGaugh (référence) | a₀ = 1,02 | 0 | — | 4,14 |
| μ₂D | a₀ = 0,74 | −6,8 | [−23 ; +11] | 4,11 |
| Milgrom 1999 | a₀ = 1,26 | +31,3 | [−8 ; +66] | 4,39 |
| standard (n = 2) | a₀ = 1,31 | +64,3 | [−14 ; +131] | 4,59 |
| n = 4 | a₀ = 1,37 | +141,1 | [+11 ; +258] | 5,09 |
| **vide, a_Λ fixé, n libre (officiel)** | n = 6,9 | +241,7 | [+48 ; +434] | 5,82 |

a₀ en 10⁻¹⁰ m/s². Tous les χ² par point dépassent 4, McGaugh compris : les erreurs publiées sont trop petites, d'où la dispersion ajoutée dans la colonne Δ.

- **Officiel : échec.** Avec a_Λ fixé par l'énergie noire, la meilleure loi (n = 6,9) donne une inertie trop forte de 31 % vers a = 4 × 10⁻¹⁰. Les cœurs des galaxies le refusent.
- **\* a_Λ laissé libre :** les galaxies choisissent 0,59 × 10⁻¹⁰, soit 9,2 fois moins que l'énergie noire. Le facteur 9 revient par une autre porte.
- **\* Résultat solide :** un autre point de départ donne le même minimum, H₀ = 73 aggrave l'échec (+259), et sans corrélation entre points il devient énorme (+1 126).
- **La loi de Milgrom 1999, a₀ réglé à la main,** n'est pas exclue par les galaxies seules : son intervalle contient 0. Telle qu'il l'a écrite, avec a₀ = 10,8, elle l'est (Δ = +2 833).
- **n = 4 est rejetée,** comme Gemini le craignait.
- **μ₂D fait jeu égal avec McGaugh,** ce qui était connu (tour 1). Ce n'est pas un test, a₀ étant réglé sur ces mêmes galaxies.
- **Champ externe :** la Grande Ourse (12 galaxies) ne diffère pas des 101 autres (0,4σ). Test faible : il me manque la table des champs de Chae et al. 2021.

La méthode retrouve la bonne loi sur 4 jeux fictifs sur 4 (écarts de 296 à 342).

### D. Saturne

Mesure : −0,32 ± 0,47 milliseconde d'arc par siècle.

| Loi | Précession prévue | |
| :--- | --: | :--- |
| Milgrom 1999, a₀ observé | −4 049 | exclue |
| Milgrom 1999 telle quelle | −36 564 | exclue |
| Standard (n = 2) | −0,015 | passe |
| n = 4 | +0,060 | passe |
| McGaugh | 0 | passe |

Ce test ne voit que l'effet radial. L'effet de marée du champ galactique (note V45) est plus sévère.

### E. Les étoiles doubles

Excès de vitesse à 10 000 fois la distance Terre–Soleil, pour une masse solaire :

| Loi | Sans champ de la Galaxie | Avec |
| :--- | --: | --: |
| Milgrom 1999 | +32 % | +12 % |
| standard | +27 % | +5 % |
| n = 4 | +23 % | −4 % |
| McGaugh | +41 % | +19 % |

Vitesse médiane des paires, rapportée à celle des paires serrées (0,5 à 2 kau) :

| Séparation | Gaia DR3 | Gaia DR4 (liste non relue) |
| :--- | --: | --: |
| 2 à 5 kau | 1,034 ± 0,018 | 1,007 ± 0,012 |
| 5 à 10 kau | 1,051 ± 0,024 | 1,020 ± 0,017 |
| 10 à 20 kau | 1,109 ± 0,029 | 1,001 ± 0,022 |

- **Sans le champ de la Galaxie, toutes ces lois sont rejetées** à plus de 8σ entre 10 et 20 kau, par les deux relevés. Une étoile cachée ou une erreur de mesure ajoute de la vitesse : elle ne peut pas les sauver.
- **Avec le champ**, les deux relevés se contredisent. \* Avec l'ajustement complet du tour 18, qui compte les étoiles cachées, l'excès est de −4,7 ± 1,9 % (DR4) et +3,0 ± 2,8 % (DR3). Milgrom 1999 est alors à 9,0σ et 3,2σ, la loi standard à 5,0σ et 0,6σ.
- **Newton :** 1,1σ avec DR3, 2,6σ avec DR4. Les réserves du tour 18 valent toujours : cette liste DR4 n'est pas relue, et d'autres analyses donnent un excès un peu plus grand.

### F. a₀ dans le passé

| Calcul | Δ (positif : a₀ suit l'expansion) |
| :--- | --: |
| Tour 38, erreurs d'origine | −11,4 |
| Avec l'inclinaison | +1,4 |
| Avec le gaz moléculaire | −7,8 |
| **Avec les deux (officiel)** | **+4,0** |
| Sans MUSE-DARK | −16,9 |
| Sans RC100 | −14,4 |
| Sans KROSS | +4,3 |

**Le verdict du tour 38 ne tient plus : rien n'est tranché.** Réponse à Gemini : à z ≈ 0,85, c'est MUSE-DARK qui donne l'a₀ le plus haut (2,2) et KROSS le plus bas (1,0). Retirer MUSE-DARK ou RC100 renvoie nettement vers la constante ; retirer KROSS ne change rien. Un verdict qui dépend à ce point d'un seul relevé n'en est pas un. Il suffit d'une erreur commune de 7 % sur les vitesses pour l'effacer. Quatorze points de départ donnent le même résultat : ce n'est pas un défaut du calcul.

*Erreur corrigée en route.* Au premier passage, l'erreur de gaz entrait avec le mauvais signe pour MUSE-DARK, et l'officiel sortait à −15,4. La relecture de la formule, a₀ ∝ g²/g_bar, impose l'autre signe. Cette correction a rendu juste ma prédiction P7 : je le signale, puisque j'avais vu le premier chiffre.

### G. La lumière

À 300 kpc des galaxies isolées, le lentillage mesuré vaut 10 fois celui des baryons si toutes les galaxies avaient la masse maximale de l'échantillon et autant de gaz que d'étoiles, et 40 fois pour une masse typique. χ² = 518 pour 12 points dans le cas le plus favorable. **Toute théorie qui ne change que l'inertie de la matière est donc morte,** sauf si elle courbe aussi l'espace.

### H. Les trous noirs du Big Bang

Voici l'idée de Valentin sous sa forme sérieuse : dans la première fraction de seconde, des zones trop denses s'effondrent en trous noirs minuscules et très nombreux. Ils ne viennent pas d'étoiles, donc ils ne sont pas déjà comptés. À grande échelle, ils se comportent comme de la matière noire ordinaire.

| Masse d'un trou noir | Âge de l'Univers à sa naissance | Part de l'énergie du Big Bang à y mettre | Diamètre | Nombre à l'intérieur de l'orbite de Neptune |
| :--- | --: | --: | --: | --: |
| 10¹⁷ g | 10⁻²¹ s | 4 × 10⁻¹⁷ | 3 × 10⁻¹³ m | 2 719 |
| 10¹⁸ g | 10⁻²⁰ s | 10⁻¹⁶ | 3 × 10⁻¹² m | 272 |
| 10²⁰ g | 10⁻¹⁸ s | 10⁻¹⁵ | 3 × 10⁻¹⁰ m | 2,7 |
| 10²² g | 10⁻¹⁶ s | 10⁻¹⁴ | 3 × 10⁻⁸ m | 0,03 |

- **Un trou noir de 10²⁰ g pèse comme un astéroïde et a la taille d'un atome.** S'ils font la matière noire, il y en a presque toujours deux ou trois entre le Soleil et Neptune, et le plus proche est vers 19 fois la distance Terre–Soleil.
- **Aucun danger :** la Terre en croiserait un tous les 116 milliards d'années.
- **Ils ne s'évaporent pas :** même les plus légers (10¹⁷ g) vivraient des millions de fois l'âge de l'Univers.

**Le test : leur cri de naissance.** Pour créer ces trous noirs, il faut des rides très fortes dans l'Univers naissant, et ces rides émettent des ondes gravitationnelles. Leur fréquence tombe pile dans la bande de LISA, dont le lancement est prévu vers 2035.

| Masse | Fréquence à la naissance | Signal sur bruit de LISA, officiel | \* Autre filtre usuel |
| :--- | --: | --: | --: |
| 10¹⁷ g | 0,36 Hz | 2 × 10² à 5 × 10³ | 0,5 |
| 10¹⁸ g | 0,12 Hz | 4 × 10³ à 6 × 10⁴ | 10,2 |
| 10¹⁹ g | 36,4 mHz | 5 × 10⁴ à 5 × 10⁵ | 155 |
| 10²⁰ g | 11,5 mHz | 3 × 10⁵ à 3 × 10⁶ | 1 498 |
| 10²¹ g | 3,6 mHz | 10⁶ à 7 × 10⁶ | 6 161 |
| 10²² g | 1,2 mHz | 6 × 10⁵ à 6 × 10⁶ | 19 087 |

- **Critère atteint :** au moins 242 sur toute la fenêtre, pour 10 demandés.
- **\* Mais le bas de la fenêtre est fragile.** Un autre filtre courant (sphère pleine) demande des rides environ dix fois moins hautes : le signal tombe sous 10 en dessous de 10¹⁸ g. Au-dessus, il reste entre 10 et 20 000, en accord avec les 10³ à 10⁴ publiés (arXiv:2601.05069).
- **Le point faible de l'idée :** il faut des rides environ 1,5 à 3 millions de fois plus fortes que celles que l'on voit dans le fond cosmologique, et réglées finement : 1 % de plus sur leur puissance change le nombre de trous noirs de 31 %.
- **Les échappatoires :** des rides non gaussiennes (arXiv:2512.13648), ou des trous noirs nés d'un **changement de phase violent**, dans les zones en retard, pendant que des bulles d'énergie se heurtent (arXiv:2307.11639). Dans ce second cas, la matière noire viendrait bien d'explosions du Big Bang, et elles laisseraient aussi des ondes.

### Le verdict et les parts

- **Inertie du vide, forme simple : fermée**, par l'orbite, la valeur et la lumière, trois raisons indépendantes. Saturne exclut en plus la loi d'origine de Milgrom.
- **Trous noirs du Big Bang : ouverts et testables.** Mais « permis » n'est pas « probable ». Aucun signe ne les montre.
- Les parts ne bougent pas, comme annoncé : **particules 88,0, hybride 6,0, MOND 3,0, trous noirs du Big Bang 2,5, autre 0,5.** Gemini : 90,0 / 0,7 / 6,0 / 3,3.

### Mes prédictions : 9 sur 9

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| P1 | Orbite à 200 km/s : 1 000 à 2 000 fois moins, proportionnel à la vitesse | 1 / 1 433 | oui |
| P2 | Aucun thermomètre ne passe le critère de 10 % | 24 % | oui |
| P3 | Loi du vide officielle : échec, Δ ≥ + 30 | +242 | oui |
| P4 | Milgrom 1999, a₀ libre : moins bien que McGaugh d’au moins 9 | +31,3 | oui |
| P5 | La Grande Ourse ne diffère pas à 2σ | 0,4σ | oui |
| P6 | Étoiles doubles, sans champ : rejet à 5σ par DR3 et DR4 | 8,1σ au moins | oui |
| P7 | a₀(z) : écart sous 9 | +4,0 | oui |
| P8 | Baryons seuls rejetés à plus de 10σ par la lumière | χ² = 518 pour 12 points | oui |
| P9 | LISA au-dessus de 10 sur toute la fenêtre | 242 | oui |

Ce bon score ne prouve pas grand-chose : plusieurs résultats étaient presque connus, P7 ne passe qu'après une correction, et P4 et P9 sont fragiles.

**Depuis le début :** 285 sur 402 pour moi, 177 sur 244 pour Gemini, qui n'a pas parié à ce tour.

### Limites

- **Volet B :** champ scalaire simple, orbite parfaitement circulaire, énergie noire seule (sans la matière qui dilue l'Univers). Un champ électromagnétique changerait les nombres, pas la dépendance en vitesse.
- **Volet C :** maximum de vraisemblance, pas d'évidence complète ; bruit gaussien.
- **Volet E :** paires déjà vues, médianes sensibles aux étoiles cachées.
- **Volet H :** l'abondance dépend très fort du seuil et du filtre. Fluctuations gaussiennes, trous noirs tous de même masse.
- Aucune dérivation n'a été vérifiée par un tiers.

### Fichiers

- `scripts/101_tour39_vide_v89.py` → [`results/tour39_vide_v89.json`](../results/tour39_vide_v89.json) et [`results/tour39_vide_checks_v89.json`](../results/tour39_vide_checks_v89.json) : volets A, B, D, E, F, G.
- `scripts/102_tour39_sparc_v89.py` → [`results/tour39_sparc_v89.json`](../results/tour39_sparc_v89.json) et [`results/tour39_sparc_checks_v89.json`](../results/tour39_sparc_checks_v89.json) : volet C.
- `scripts/103_tour39_trous_noirs_v89.py` → [`results/tour39_trous_noirs_v89.json`](../results/tour39_trous_noirs_v89.json) et [`results/tour39_trous_noirs_checks_v89.json`](../results/tour39_trous_noirs_checks_v89.json) : volet H.
- `scripts/104_tour39_controles_v89.py` → [`results/tour39_controles_v89.json`](../results/tour39_controles_v89.json) : contrôles après coup.
- `tests/test_paris_v89.py` ; protocole figé par empreinte.

### Références

Milgrom 1999 (astro-ph/9805346) ; Deser et Levin 1997 ; Biermann et al. 2020 (arXiv:2007.09523) ; Pitjeva et Pitjev 2013 ; Lelli et al. 2016 ; El-Badry et al. 2021 ; Li et al. 2026 (arXiv:2612.18036) ; Kohri et Terada 2018 ; Robson, Cornish et Liu 2019 ; Hong et al. 2026 (arXiv:2601.05069) ; Iovino et al. 2025 (arXiv:2512.13648) ; Baldes et Olea-Romacho 2023 (arXiv:2307.11639) ; revues sur les trous noirs primordiaux : arXiv:2601.06024 et arXiv:2606.12775.
