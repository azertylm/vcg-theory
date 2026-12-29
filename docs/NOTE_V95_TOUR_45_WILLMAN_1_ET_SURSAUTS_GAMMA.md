# Note V95 — Tour 45 : l'excès de Fermi tient-il, et que disent les sursauts gamma ?

[← V94](NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Réponse et propositions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 45 et avant de consulter les catalogues de blazars autour des deux galaxies.*

**D'où vient ce tour.** Au tour 44, un faible excès de rayons gamma suivait la matière noire de 50 galaxies naines. Deux galaxies le portent : Willman 1 et Carina III. J'ai promis de revenir à 88,0 % pour les particules si Willman 1 ne tient pas. Gemini propose de vérifier deux choses : la quantité de matière noire de ces galaxies, et la présence d'une source ordinaire derrière elles. Il propose aussi une méthode pour les trous noirs de 2 à 5 × 10²² g : les sursauts gamma vus par deux satellites éloignés.

**Ce que je sais déjà :**

- Carina III : 4 étoiles seulement, dispersion de 5,6 km/s (+4,3 ; −2,1) (Li et al. 2018).
- Willman 1 : 4,7 km/s (+1,5 ; −1,3), 49 étoiles, et des signes de dislocation (Chiu et al. 2026).
- McDaniel et al. 2023 (arXiv:2311.04982) ont croisé les galaxies avec trois catalogues de blazars (BZCAT, CRATES, WIBRaLS). À moins de 0,1°, ils ne signalent ni Willman 1 ni Carina III.
- Tour 44, après coup : avec Willman 1 abaissée de 0,3 ou 0,6 dex, S/C valait 30 ou 14. Je n'ai jamais essayé de modifier les deux galaxies à la fois.

### Volet A — La matière noire des galaxies, refaite avec une seule recette

Pour **toutes** les naines faibles (M_V > −7,7) qui ont une dispersion mesurée ou un plafond dans la base LVDB 1.1.3, et pas seulement pour les deux suspectes :

1. J = 10^17,87 (σ / 5 km/s)⁴ (d / 100 kpc)⁻² (r / 100 pc)⁻¹ (Pace et Strigari 2019).
2. La dispersion σ est corrigée par la population : je suppose que les naines faibles suivent une même loi log-normale, ajustée sur elles toutes. Une dispersion mal mesurée est ramenée vers la moyenne, une bonne mesure ne bouge pas.
3. Les autres galaxies gardent le J de l'article. La largeur des erreurs reste celle des tables.

Puis je refais exactement le test du tour 44 (échantillon complet, canal b, 2 000 mélanges, duel S/C).

| Verdict | Conditions | Mes parts |
| :--- | :--- | :--- |
| **Tient** | p_J ≤ 0,01 et S/C ≥ 20 | particules 91,0, inchangées |
| **Ne tient pas** | tous les autres cas | retour à 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |

Contrôles prévus : les deux galaxies seules modifiées ; la même recette sans la correction de population ; l'échantillon de référence.

### Volet B — Une source ordinaire derrière ?

Recherche dans les catalogues publics (5BZCAT, CRATES, WIBRaLS2, KDEBLLACS, 4FGL-DR4) à moins de 0,2° de chaque galaxie. Ces cinq catalogues ont environ 0,9 objet par degré carré : le hasard en met 0,11 dans un tel cercle. Un blazar trouvé rend la galaxie suspecte, et je refais le test sans elle ; si le verdict change, retour à 88,0. Si les catalogues sont inaccessibles, je l'écris et ce volet reste ouvert. Les catalogues radio et X profonds (LoTSS, eRASS1) ne servent pas de juge : ils ont tant de sources qu'il y en a toujours une derrière.

### Volet C — Les sursauts gamma vus par deux satellites

Un trou noir placé sur le trajet amplifie le sursaut pour un satellite et pas pour l'autre. Calcul complet : cosmologie de Planck 2018, disque uniforme pour la source, orientation au hasard, critère de Fedderke et Sibiryakov 2025 (arXiv:2411.12947) : différence d'au moins 5 fois l'erreur, plus 5 % d'erreur de calibration entre satellites.

- **Sursauts.** Population simulée : 93 % de longs (durée médiane 45 s, z médian 1,6) et 7 % de courts (0,3 s, z médian 0,5), réglée sur les tailles publiées par Gawade et al. 2024. Diamètre de la source : k × c × durée / (1 + z), avec k = 0,1, 1 (officiel) et 10. Variante : 300 × c × temps de variabilité (45 et 10 ms, Golkhou et al. 2015).
- **Validation avant tout.** Avec 3 000 sursauts, je dois retrouver trois résultats publiés à un facteur 3 près : f = 1 atteint vers 6 × 10⁻¹⁵ M☉ (base Terre–L2, k = 1) ; vers 10⁻¹⁴ M☉ (Terre–L2, k = 10) ; meilleure limite proche de 10⁻³ (base d'une unité astronomique).
- **Officiel.** Nombre d'événements pour les 300 sursauts les plus brillants sur 1 000, base de 1,5 × 10⁶ km, de 10¹⁹ à 10²⁵ g.
- **Et avec l'existant ?** Fermi-GBM (près de la Terre) et Konus-Wind (près du point L1, à 1,5 × 10⁶ km) voient déjà les mêmes sursauts. J'adopte 1 500 sursauts communs (non vérifié), 20 % de dispersion de calibration et 10 % de bruit, et j'exige 5σ : un satellite doit voir 3,5 fois plus que l'autre.

**Déjà vu à la main avant ce protocole :** le rayon d'Einstein projeté de Gemini (3,0 × 10⁶ km à 3 × 10²² g) oublie un facteur (1 + z) ; je trouve 4,9 × 10⁶ km. Je compte donc G1 faux.

### Prédictions

| | Prédiction de Gemini | Confiance |
| :--- | :--- | --: |
| G1 | Rayon d'Einstein projeté de 3,0 × 10⁶ km à 3 × 10²² g | — |
| G2 | Profondeur optique de 0,06 à 0,11 pour z de 1 à 1,5 | — |
| G3 | 7 à 12 événements pour 300 sursauts brillants à 3 × 10²² g | — |
| G4 | Fermi-GBM et Konus-Wind ne suffisent pas (moins de 3 événements entre 2 et 5 × 10²² g) | — |

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| L1 | Volet A : ne tient pas | 80 % |
| L2 | S/C sous 10 | 60 % |
| L3 | Le J de Willman 1 baisse de 0,2 à 0,8 dex | 75 % |
| L4 | Le J de Carina III baisse d'au moins 0,5 dex | 65 % |
| L5 | Aucun blazar connu à moins de 0,2° des deux galaxies | 65 % |
| L6 | Sursauts, k = 1 : moins de 7 événements à 3 × 10²² g | 65 % |
| L7 | Sursauts, k = 10 : moins de 1 événement à 3 × 10²² g | 65 % |
| L8 | Avec l'existant : au moins 3 événements attendus à une masse entre 10²¹ et 10²⁴ g | 45 % |
