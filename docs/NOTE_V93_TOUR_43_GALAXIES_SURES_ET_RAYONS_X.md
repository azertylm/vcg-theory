# Note V93 — Tour 43 : des galaxies plus sûres, et des éclairs de rayons X

[← V92](NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Réponse et prédictions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 43.*

**D'où vient ce tour.** Au tour 42, vingt galaxies naines donnaient 5,6σ. Gemini accepte mes deux corrections, et fait trois prédictions chiffrées. Je les calcule toutes les trois, et j'ajoute une idée qu'il cite en passant.

**Ce que les articles récents disent des galaxies clés :**

| Galaxie | Dispersion | Ce qu'en disent les auteurs |
| :--- | :--- | :--- |
| DELVE 2 | 2,1 (+1,5 / −0,9) km/s, 7 étoiles | « résolution provisoire » ; très probablement une galaxie (Cerny et al. 2026) |
| Tucana V | 1,2 (+0,9 / −0,6) km/s | à peine résolue ; plafond de 3,1 km/s à 95,5 % (Hansen et al. 2024) |
| Willman 1 | 4,7 (+1,5 / −1,3) km/s, 56 étoiles | peut-être déchirée par les marées : masse peu sûre (Chiu et al. 2026) |
| Boötes II | 2,9 (+1,6 / −1,2) km/s, 12 étoiles (Bruce et al. 2023) ; 1,9 dans le catalogue (Geha et al. 2026) | étoiles doubles retirées |

**Un précédent doit rendre prudent :** Ursa Major III semblait pleine de matière noire (3,7 km/s). Une nuit de plus au télescope a tout effacé (Cerny et al. 2025, arXiv:2510.02431).

### Volet A — La prévision nettoyée

- **Version de Gemini, à la lettre :** Tucana V et Willman 1 retirées, Boötes II à 2,9 km/s. Halo pointu, calage du tour 42.
- **Ma version, « chaque galaxie peut être vide » :** une galaxie a une probabilité p de ne pas contenir de matière noire. Elle ne peut alors rien prouver. Le facteur de Bayes de chacune devient 1 / [p + (1 − p) e^(−χ²/2)]. p = 0,02 pour une dispersion connue à mieux que 35 % sans doute sur l'équilibre ; p = 0,20 pour les autres (DELVE 2, Tucana V, Willman 1, Boötes II, Carina III, Horologium I, Boötes III et toute autre au-dessus de 35 %). Le total est donné en σ équivalents, √(2 ln B).

### Volet B — Les marées

Les étoiles ont capturé leurs trous noirs avant que la Voie lactée n'arrache le bord du halo. Halo pointu d'origine de 300 ou 1 000 pc, réduit à 10 % ou 1 % de sa masse (traces de Peñarrubia et al. 2010, pente centrale 1), mêmes étoiles au même endroit. Rapport des captures avant et après, à dispersion observée fixée.

### Volet C — Les éclairs de rayons X

Un trou noir de 10²⁰ à 10²³ g qui passe devant une étoile à neutrons l'amplifie quelques secondes. Source : SMC X-1, à 64 kpc.

- **Officiel :** halo NFW de la Voie lactée (0,42 GeV/cm³ au Soleil, rayon d'échelle 16 kpc), vitesses maxwelliennes à v₀ = 220 km/s, amplification d'au moins 1,34, source de 20 km, optique ondulatoire entre 2 et 10 keV.
- **Contrôles :** profondeur optique publiée (8,4 × 10⁻⁷, Bai et Orlofsky 2019) ; limite publiée de NICER (Tamta et al. 2025).
- **Archives :** 10 jours utiles de RXTE et 1,74 jour de NICER. Exclusion possible si l'on attend au moins 3 éclairs pour f = 1.
- **Temps d'observation nécessaire** pour 3 éclairs, à chaque masse.

### Volet D — Les naines blanches du Grand Nuage de Magellan

Proposées par Sugiyama, Kurita et Takada (2020), avec une image toutes les 10 secondes pendant un an. Je calcule le rapport signal sur bruit d'un éclair pour trois télescopes (James Webb, Rubin, ELT), le nombre de naines blanches dans le champ, et le temps nécessaire pour 3 éclairs à 10²³ g et 10²² g. Valeurs instrumentales adoptées, à un facteur 2 près. **Faisable** si le signal dépasse 5 fois le bruit et si 3 éclairs demandent moins de 100 jours.

### Règle de mise à jour

Ce sont des prévisions : aucune part ne change, sauf si les archives de rayons X excluent déjà f = 1 à une masse (alors 2,5 → 2,0 pour les trous noirs du Big Bang).

### Prédictions

| | Prédiction de Gemini | Confiance |
| :--- | :--- | --: |
| G1 | Prévision nettoyée, version à la lettre : entre 2,5 et 4,2σ | 70 % |
| G2 | Captures avant marées : 0,7 à 1,5 fois celles d'après | 70 % |
| G3 | SMC X-1, 10²¹ g : 1,0 à 2,5 éclairs par an, durée médiane de 4 à 9 s, et archives insuffisantes au-dessus de 5 × 10²⁰ g | 75 % |

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| H1 | Version à la lettre : au-dessus de 4,2σ | 80 % |
| H2 | Ma version « peut être vide » : entre 2,5 et 3,5σ | 55 % |
| H3 | Marées : rapport de 0,7 à 1,0 dans tous les cas | 75 % |
| H4 | SMC X-1, 10²¹ g : 2 à 5 éclairs par an | 65 % |
| H5 | Archives : moins de 0,3 éclair attendu à toute masse au-dessus de 2 × 10²⁰ g | 80 % |
| H6 | À 10²² g, il faut plus de 2 ans d'observation continue de SMC X-1 pour 3 éclairs | 75 % |
| H7 | Naines blanches : faisable avec aucun des trois télescopes | 70 % |

**Déjà estimé de tête avant d'écrire, donc pas à l'aveugle :** H1 (environ 4,5σ), H4 (environ 4 par an) et H7 (le bruit de lecture gêne James Webb).
