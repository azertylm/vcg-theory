# Note V96 — Tour 46 : les archives des sondes lointaines ont-elles déjà la réponse ?

[← V95](NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 46 et avant de regarder la figure 2 de Marani et al. 1999.*

**D'où vient ce tour.** Au tour 45, je proposais de fouiller les archives des sondes lointaines : si un trou noir du Big Bang passe devant l'une d'elles, elle voit un sursaut gamma plus brillant que les satellites terrestres. J'écrivais ne pas avoir trouvé que ce soit fait.

**C'était faux.** Gemini m'a signalé Marani et al. 1999 (arXiv:astro-ph/9810391). Ils ont comparé 60 sursauts vus à la fois par Ulysses et par BATSE, sans trouver d'écart suspect. Leur limite est faible : environ 1σ, pour des masses de 10⁻¹²,⁵ à 10⁻⁹ M☉ (6 × 10²⁰ à 2 × 10²⁴ g).

**Ce que je sais déjà :**

- Leur rapport BATSE / Ulysses, ramené à une médiane de 1, reste entre 0,68 et 2 à 2σ. Aucun tableau de valeurs n'est publié, seulement la figure 2.
- Ulysses était à 1 500 à 3 100 secondes-lumière de la Terre à la fin de la mission de BATSE (Hurley et al. 2006). À cette distance, un seul des deux détecteurs peut être amplifié.
- Hurley et al. donnent 428 sursauts communs jusqu'en août 1996 (supplément 4B), puis 343 vus par Ulysses ou NEAR. J'adopte 700 sursauts communs avec Ulysses.
- Taille de la zone qui émet : 2 × 10¹⁰ cm pour les courts et 4 × 10¹¹ cm pour les longs, soit environ c × durée (Barnacka et Loeb 2014, arXiv:1409.1232). Gemini donne 1 à 3 × 10¹¹ cm, à deux facteurs dix près.

### Volet A — Refaire Marani et al. avec les connaissances de 2026

Même moteur que le script 124. Population : 75 % de longs (45 s, z médian 1,0) et 25 % de courts (0,3 s, z médian 0,4), plus proches qu'au tour 45, car Ulysses ne déclenchait que sur les plus brillants. Seuil : un détecteur voit X fois plus que l'autre, dans un sens ou dans l'autre.

- **Officiel :** X = 3, diamètre de la source c × durée / (1 + z) (k = 1), 60 sursauts puis 700, de 10²¹ à 10²⁴ g.
- **Variantes prévues :** X = 2 ; k = 0,1 et 10 ; taille d'après le scintillement ; sursauts courts seuls.
- **Limite à 95 % :** f < 3 / (nombre attendu pour f = 1), si aucun cas n'est vu.

### Volet B — Les vraies données

Je relève les 60 points de la figure 2 de l'article. Je mesure leur dispersion et le plus grand écart à la médiane, X_max. Aucun sursaut ne dépasse X_max : la limite réelle est donc celle du volet A avec X = X_max et 60 sursauts. Si la figure est illisible, je l'écris et je garde les chiffres publiés.

### Volet C — Les faux cas

Gemini craint les faux écarts (sonde qui fait écran, détecteur saturé, bandes d'énergie différentes). Je calcule la limite atteinte par 700 sursauts si 0, 0,5 ou 2 % d'entre eux donnent un faux écart, ce taux étant connu. Je calcule aussi combien de sursauts il faut pour f < 0,1.

### Volet D — Finir la recherche de blazars du tour 45

Nouvel essai sur VizieR : BZCAT, CRATES, WIBRaLS2, KDEBLLACS, à moins de 0,2° de Willman 1 et de Carina III. Si un blazar apparaît, je l'écris ; les parts sont déjà revenues à 88,0 et ne bougent pas.

### Règle pour les parts

| Résultat | Trous noirs du Big Bang |
| :--- | :--- |
| Les vraies données (60 sursauts) donnent f < 0,3 de 3 × 10²¹ à 3 × 10²³ g, pour k = 1 **et** k = 10 | 2,5 → 1,5 %, le reste réparti en proportion |
| Tout autre cas | inchangé |

Une prévision pour 700 sursauts ne change aucune part : ces sursauts n'ont pas été comparés.

### Prédictions

| | Prédiction de Gemini | Confiance |
| :--- | :--- | --: |
| G1 | Dispersion Ulysses contre BATSE de 20 à 40 % | — |
| G2 | Les sursauts courts seuls font mieux que tout l'échantillon si les sursauts sont dix fois plus grands que prévu | — |

G1 était « supposé » par Gemini. Les chiffres de Marani et al. que j'ai lus (−19 % et +41 % à 1σ) semblent lui donner raison ; je le vérifie sur les points.

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| M1 | 60 sursauts, officiel : aucune limite sous f = 1 à 3 × 10²² g | 90 % |
| M2 | 700 sursauts, officiel : f entre 0,3 et 1 à 10²³ g | 60 % |
| M3 | 700 sursauts, officiel : f sous 1 à 3 × 10²² g | 55 % |
| M4 | 700 sursauts, k = 10 : aucune limite sous f = 1 de 10²¹ à 3 × 10²³ g | 70 % |
| M5 | Figure 2 : le plus grand écart à la médiane est sous un facteur 3 | 75 % |
| M6 | Il faut plus de 3 000 sursauts communs pour f < 0,1 à 10²³ g, officiel | 75 % |
| M7 | Aucun blazar connu à moins de 0,2° des deux galaxies | 65 % |
