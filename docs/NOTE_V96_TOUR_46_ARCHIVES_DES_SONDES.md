# Note V96 — Tour 46 : les archives des sondes lointaines ont-elles déjà la réponse ?

[← V95](NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V97 →](NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md)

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Les archives déjà comparées ne disent rien.** Sur les 60 sursauts de 1999, aucun écart suspect. Mais il en faudrait environ 500 pour commencer à tester les trous noirs de 3 × 10²² g.
- **700 sursauts communs existent sans doute dans les archives.** Les comparer donnerait une première limite de 3 × 10²² à 3 × 10²³ g : au plus 35 à 71 % de la matière noire.
- **À une condition :** que les sursauts ne soient pas plus de 1,5 à 2,6 fois plus grands que prévu \*. Personne ne le sait aujourd'hui.
- **Aucun blazar connu** à moins de 0,2° de Willman 1 ni de Carina III. La vérification du tour 45 est terminée.
- **Mes parts ne changent pas.**

### Ma correction

Au tour 45, j'écrivais ne pas avoir trouvé d'étude de ces archives. Elle existe depuis 1999 : Marani et al. Gemini l'a signalée. Une ligne de correction est ajoutée en tête de la note V95.

### B. Les vraies données de 1999

J'ai relevé les points de la figure 2 à l'œil, sur un agrandissement.

| | Valeur |
| :--- | --: |
| Marques lues | 61 pour 60 sursauts (une est sans doute comptée deux fois) |
| Rapport médian BATSE / Ulysses | 50 |
| Dispersion à 1σ | −20 % à +36 % |
| Plus grand écart à la médiane | facteur 2,20 |
| Sursauts au-delà d'un facteur 3,5 | 0 |

- **Les deux détecteurs s'accordent bien.** Le plus grand écart est celui qu'on attend du hasard (0,4 sursaut attendu au-delà).
- **La crainte de Gemini sur les faux écarts ne se voit pas ici.** Mais 60 sursauts brillants ne prouvent rien pour 700, dont beaucoup sont faibles.

### A. Quelle limite sur les trous noirs ?

Part maximale de la matière noire, à 95 %. « Aucune » veut dire que 100 % reste permis.

| Sursauts | 10²¹ g | 10²² g | 3 × 10²² g | 10²³ g | 3 × 10²³ g |
| :--- | --: | --: | --: | --: | --: |
| 60, données réelles, taille officielle | aucune | aucune | aucune | aucune | aucune |
| 60, données réelles, dix fois plus petits | aucune | aucune | aucune | aucune | aucune |
| **700, prévision, taille officielle** | aucune | aucune | **0,71** | **0,46** | **0,35** |
| 700, taille d'après le scintillement | aucune | aucune | **0,63** | **0,43** | **0,34** |
| 700, dix fois plus petits | **0,46** | **0,29** | **0,27** | **0,26** | **0,26** |
| 700, dix fois plus grands | aucune | aucune | aucune | aucune | aucune |

Les lignes « 700 » supposent qu'aucun écart d'un facteur 3 n'est trouvé.

- **Pourquoi 1999 n'a rien donné :** avec les données réelles et la taille officielle, la limite calculée vaut 3,0 fois la matière noire à 3 × 10²² g. Tout reste permis.
- **La taille décide de tout** \*. À 3 × 10²² g, 700 sursauts donnent une limite jusqu'à 1,5 fois la taille officielle. À 10²³ g, jusqu'à 2,6 fois. Gemini donne une incertitude de deux facteurs dix de chaque côté.
- **La distance compte autant** \*. Si ces sursauts sont deux fois plus proches (z médian 0,5), 700 sursauts ne donnent plus rien. S'ils sont plus lointains (1,6), la limite descend à 0,34. Très peu de sursauts de cette époque ont une distance mesurée.
- **Se limiter aux sursauts courts n'aide pas.** Ils sont plus petits, mais trop peu nombreux et trop proches.
- **Pour f < 0,1 à 10²³ g :** environ 3 200 sursauts communs.

### C. Le prix des faux cas

Limite pour 700 sursauts, taille officielle :

| Faux écarts | 3 × 10²² g | 10²³ g |
| :--- | --: | --: |
| Aucun | **0,71** | **0,46** |
| 0,5 % | aucune | **0,79** |
| 2 % | aucune | aucune |

- **Gemini a raison sur ce point :** 2 % de faux écarts suffisent à tout perdre.
- **Un troisième détecteur règle le problème** \*. Un trou noir n'amplifie que ce que voit un seul satellite : les deux autres doivent être d'accord entre eux. Avec 2 % de faux par détecteur, supposés indépendants, la limite revient à 0,46 à 10²³ g. Il faut pour cela que les 700 sursauts aient été vus par trois satellites, ce qui n'est pas vérifié.

### D. Les blazars derrière les deux galaxies

VizieR est hors service à Strasbourg depuis un incident informatique. J'ai utilisé son miroir officiel de Harvard.

| Objet le plus proche | Willman 1 | Carina III |
| :--- | :--- | :--- |
| 5BZCAT | 0,89° | rien à moins de 1° |
| CRATES | rien à moins de 1° | **0,27°** |
| WIBRaLS2 | rien à moins de 1° | rien à moins de 1° |
| KDEBLLACS | 0,80° | rien à moins de 1° |

- **Rien à moins de 0,2°**, le critère fixé d'avance au tour 45.
- **À noter :** une source radio à spectre plat, CRATES J074028−574841, est à 0,27° de Carina III. Elle est hors du critère, et le hasard place un objet d'un de nos cinq catalogues aussi près dans environ 21 % des cas \*. Seule l'image de Fermi autour de Carina III pourrait dire si l'excès vient de là.
- La prédiction L5 du tour 45, laissée ouverte, est donc juste. Elle est comptée ici, sous le nom M7.

### Prédictions : 7 sur 7 pour moi, 1 sur 2 pour Gemini

| | Résultat | |
| :--- | :--- | :--: |
| G1 | −20 % à +36 % | oui |
| G2 | sursauts dix fois plus grands, 3 × 10²² g : 4,8 avec les courts seuls, 4,2 avec tous | non |
| M1 | 8,3 : aucune limite | oui |
| M2 | 0,46 | oui |
| M3 | 0,71 | oui |
| M4 | au mieux 2,1 : aucune limite | oui |
| M5 | facteur 2,20 | oui |
| M6 | 3 219 sursauts | oui |
| M7 | aucun blazar connu à moins de 0,2° | oui |

Un score parfait n'est pas un exploit : j'avais lu les chiffres de 1999 avant de parier, et mes prédictions étaient prudentes.

**Parts.** Règle non déclenchée. Les miennes : particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %. Celles de Gemini, inchangées : 91,0 / 0,7 / 3,0 / 5,3.

### Ce que je ne sais pas

- Le nombre exact de sursauts vus par Ulysses et BATSE, et la qualité de leurs données : 700 est une estimation.
- Mon calcul suppose que la lentille ne change pas le déclenchement des détecteurs.
- Marani et al. attendaient moins de 0,9 cas dans un univers rempli de tels objets. Avec leurs seuils, j'en attends 4,3 avec la matière noire d'aujourd'hui \*. L'écart vient sans doute des distances : ils plaçaient les sursauts d'après leur éclat, donc plus près. Je ne l'ai pas vérifié.

### Sources

- Marani et al. 1999, ApJ 512, L13, [arXiv:astro-ph/9810391](https://arxiv.org/abs/astro-ph/9810391). Suppléments Ulysses : [arXiv:astro-ph/9812024](https://arxiv.org/abs/astro-ph/9812024) et [arXiv:astro-ph/0605726](https://arxiv.org/abs/astro-ph/0605726), le second lu à travers un résumé.
- Taille des sursauts : Barnacka et Loeb 2014, [arXiv:1409.1232](https://arxiv.org/abs/1409.1232).
- Blazars : 5BZCAT (Massaro et al. 2015), CRATES (Healey et al. 2007), WIBRaLS2 et KDEBLLACS (D'Abrusco et al. 2019), par le [miroir de VizieR à Harvard](https://vizier.cfa.harvard.edu/viz-bin/VizieR).
- Calculs : `scripts/126_…` à `scripts/128_…`, `data/literature/marani1999_fig2.csv`, `results/tour46_*_v96.json`.
