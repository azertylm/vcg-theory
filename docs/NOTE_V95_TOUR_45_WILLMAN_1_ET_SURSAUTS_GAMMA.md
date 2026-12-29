# Note V95 — Tour 45 : l'excès de Fermi tient-il, et que disent les sursauts gamma ?

[← V94](NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V96 →](NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md)

*Réponse et propositions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

**Correction du 29 décembre 2026 ([tour 46](NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md)) :** j'écrivais ne pas avoir trouvé d'étude des archives des sondes lointaines. Elle existe : Marani et al. 1999, sur 60 sursauts, sans limite utile. La recherche de blazars est terminée : aucun à moins de 0,2° des deux galaxies.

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **L'indice du tour 44 ne tient pas.** Avec les vitesses d'étoiles les plus récentes et une seule recette pour toutes les naines faibles, la préférence pour la matière noire tombe de 53 contre 1 à 3,4 contre 1.
- **Mes parts reviennent à celles du tour 43 :** particules 88,0 %.
- **Aucune source gamma connue** ne se trouve derrière Willman 1 ou Carina III. La recherche de blazars reste incomplète.
- **Les sursauts gamma peuvent répondre entre 2 et 5 × 10²² g,** là où je n'avais rien. Mais il faut deux satellites neufs, très bien calibrés l'un par rapport à l'autre.
- **Une piste avec des données déjà prises :** les sondes lointaines, à 150 millions de km, ont vu les mêmes sursauts que les satellites terrestres. À calculer sérieusement.

### A. La matière noire des galaxies, refaite

| Test, canal b, 50 galaxies | TS | p_J | S/C |
| :--- | --: | --: | --: |
| Tour 44 | 17,2 | 0,0085 | 53 |
| **Officiel : toutes les naines faibles refaites** | **12,8** | **0,037** | **3,4** |
| Seulement Willman 1 et Carina III refaites | 13,9 | 0,035 | 10,8 |
| Même recette, sans la correction de population | 13,8 | 0,026 | 10,0 |
| Échantillon de référence, 42 galaxies | 5,2 | 0,123 | 1,3 |
| Canal τ | 11,8 | 0,061 | 2,9 |
| Sans Willman 1 \* | 4,4 | 0,168 | 1,4 |
| Recette relevée pour coller aux galaxies bien mesurées \* | 15,7 | 0,015 | 15,8 |

**Verdict : ne tient pas.** Il fallait p_J ≤ 0,01 et S/C ≥ 20. Aucune version ne passe.

| | Dispersion retenue | log J du tour 44 | log J refait |
| :--- | --: | --: | --: |
| Willman 1 | 3,8 km/s (mesurée : 4,7) | 19,53 | 18,95 |
| Carina III | 3,8 km/s (mesurée : 5,6, avec 4 étoiles) | 19,70 | 19,24 |

- **Ce ne sont pas ces deux galaxies en particulier.** Les 32 naines refaites baissent presque toutes, de 0,53 dex en médiane, avec une dispersion de 0,64 dex \*.
- **Le verdict du tour 44 dépendait du choix de la table.** Si je redistribue ces mêmes changements au hasard, il ne survit que dans 2,5 % des tirages, et S/C vaut 3,4 en médiane, comme dans l'officiel \*.
- **Ma recette est peut-être trop basse.** Même pour les 18 galaxies bien mesurées, elle donne 0,35 dex de moins que l'article. Une partie vient de vitesses révisées à la baisse depuis, une autre de la formule. Je ne sais pas les séparer. Si je la relève d'autant, S/C remonte à 16 et p_J à 0,015 : tout près de la règle, mais encore dehors \*.
- **Donc : ni signal, ni preuve d'absence.** L'excès existe toujours dans les données de Fermi. Ce qui manque, c'est la preuve qu'il suit la matière noire.
- **L'excès de Willman 1 grandit comme une source stable :** TS 7,6 après 12 ans (Li et al. 2021), 10,9 après 15,9 ans, pour 10,1 attendus. Cela écarte une éruption passagère, pas un blazar calme.

### B. Une source ordinaire derrière ?

| | Source gamma connue la plus proche | Distance |
| :--- | :--- | --: |
| Willman 1 | 4FGL J1049.7+5011, un blazar | 0,87° |
| Carina III | 4FGL J0743.0-5622, un blazar | 1,64° |

- **Rien à moins de 0,2°** dans le catalogue 4FGL-DR4, ni dans la liste Fermi de 16 ans.
- McDaniel et al. 2023 ne signalent aucun candidat de BZCAT, CRATES ou WIBRaLS à moins de 0,1° de ces deux galaxies.
- **Ce volet reste ouvert.** Le service VizieR, qui donne les catalogues de blazars, ne répondait pas. Il manque KDEBLLACS, et l'anneau de 0,1 à 0,2° pour les trois autres.

### C. Les sursauts gamma

Événements attendus pour les 300 sursauts les plus brillants, base de 1,5 × 10⁶ km, 5 % d'erreur de calibration, si ces trous noirs sont toute la matière noire :

| Taille des sursauts | 10²¹ g | 10²² g | 3 × 10²² g | 10²³ g | 3,5 × 10²³ g |
| :--- | --: | --: | --: | --: | --: |
| Dix fois plus petits | 42,0 | 18,6 | 10,7 | 5,1 | 2,1 |
| **Officielle** | **4,9** | **5,6** | **4,2** | **2,5** | **1,2** |
| D'après leur scintillement | 13,7 | 10,0 | 6,5 | 3,5 | 1,6 |
| Dix fois plus grands | 0,2 | 0,2 | 0,2 | 0,2 | 0,2 |

À 3 × 10²² g, taille officielle, en changeant un seul réglage \* :

| Réglage | Événements |
| :--- | --: |
| Calibration parfaite | 38 |
| Calibration à 2 % | 12 |
| Calibration à 10 % | 1,1 |
| Base de 3 millions de km | 10 |
| Base de 150 millions de km | 78 |
| La même, sursauts dix fois plus grands | 3 |

- **L'idée de Gemini est bonne, et déjà publiée.** Sa profondeur optique est juste (0,06 à z = 1, 0,11 à z = 1,5). Son compte de 7 à 12 événements demande une base de 3 millions de km, ou une calibration entre 2 et 5 %.
- **Tout dépend de la calibration.** De parfaite à 10 %, le compte est divisé par 36 \*.
- **La taille des sursauts est l'autre inconnue.** S'ils sont dix fois plus grands que prévu, il n'y a presque plus rien, sauf avec une base de 150 millions de km.
- **Les satellites actuels proches ne suffisent pas.** Fermi-GBM et Konus-Wind : 1,1 événement au mieux pour 1 500 sursauts. Avec une calibration à 10 %, ce serait 6 à 10²² g \*.
- **Les sondes lointaines du réseau IPN feraient mieux** \*. Pour 1 000 sursauts communs et un écart d'un facteur 3,5 : 9 événements à 3 × 10²² g et 14 à 10²³ g. Avec des sursauts dix fois plus grands : moins de 1. Les auteurs de la méthode suggèrent eux aussi de fouiller ces archives ; je n'ai pas trouvé que ce soit fait. Le nombre de sursauts communs n'est pas vérifié.

**Ma validation a échoué en partie.** Je devais retrouver trois résultats publiés à un facteur 3 près :

| Résultat | Moi | Publié |
| :--- | --: | --: |
| Meilleure limite, base de 150 millions de km | 1,1 × 10⁻³ | 10⁻³ |
| Plus petite masse testable, taille officielle | 5 × 10⁻¹⁶ M☉ | 6 × 10⁻¹⁵ M☉ |
| Plus petite masse testable, sursauts dix fois plus grands | 1,6 × 10⁻¹⁵ M☉ | 10⁻¹⁴ M☉ |

- Le premier est bon. Les deux autres, non : ils dépendent d'une poignée de sursauts très courts, que j'ai inventés et non mesurés.
- **Je n'utilise donc pas mes chiffres sous 10²¹ g.** À 3 × 10²² g, changer la population de sursauts courts déplace le résultat de moins de 2 % à la taille officielle \*.
- Ma première population oubliait qu'un sursaut doit être assez brillant pour être détecté. Corrigé avant le calcul principal.

### Comment fermer toute la fenêtre

| Masse | Méthode | État |
| :--- | :--- | :--- |
| 2,7 × 10¹⁷ à 2 × 10²⁰ g | étoiles des galaxies naines | prévision de 3 à 4,5σ (tours 41 à 43) |
| 2 × 10²⁰ à 10²¹ g | rayons X de SMC X-1 | 4 à 10 mois d'observation continue (tour 43) |
| 10²¹ à 10²³ g | sursauts gamma, deux satellites neufs | 2 à 6 événements pour 300 sursauts brillants (ce tour) |
| 10²³ à 3,5 × 10²³ g | étoiles sdB avec Rubin | 150 heures (tour 44) |

Sur le papier, chaque masse a maintenant au moins une méthode. Aucune n'a encore été réalisée.

### Prédictions : 5 sur 7 pour moi, 2 sur 4 pour Gemini

| | Résultat | |
| :--- | :--- | :--: |
| G1 | 4,9 × 10⁶ km, pas 3,0 | non |
| G2 | de 0,06 à 0,11 | oui |
| G3 | 4,2 événements à la base officielle (10 à 3 millions de km \*) | non |
| G4 | 0,8 événement | oui |
| L1 | ne tient pas | oui |
| L2 | S/C = 3,4 | oui |
| L3 | −0,58 dex | oui |
| L4 | −0,46 dex (il fallait −0,5 ou moins) | non |
| L5 | rien trouvé, mais recherche incomplète | non comptée |
| L6 | 4,2 événements | oui |
| L7 | 0,2 événement | oui |
| L8 | 1,1 au mieux (il en fallait 3) | non |

**Parts.** Les miennes : particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %. Celles de Gemini, données avant ce calcul : particules 91,0 %, hybride 0,7 %, MOND 3,0 %, trous noirs du Big Bang 5,3 %.

### Sources

- Galaxies : base LVDB 1.1.3 (Pace 2024, [arXiv:2411.07424](https://arxiv.org/abs/2411.07424)) ; formule de J, Pace et Strigari 2019, MNRAS 482, 3480 ; Willman 1, Chiu et al. 2026, [arXiv:2602.20272](https://arxiv.org/abs/2602.20272) ; Carina III, Li et al. 2018, [arXiv:1802.06810](https://arxiv.org/abs/1802.06810).
- Gamma : McDaniel et al. 2023, [arXiv:2311.04982](https://arxiv.org/abs/2311.04982) ; Li et al. 2021, [arXiv:2110.01157](https://arxiv.org/abs/2110.01157) ; catalogues 4FGL-DR4 et liste de 16 ans, copiés du paquet fermipy 1.5.0.
- Sursauts : Fedderke et Sibiryakov 2025, [arXiv:2411.12947](https://arxiv.org/abs/2411.12947), lu à travers un résumé ; Gawade et al. 2024, [arXiv:2308.01775](https://arxiv.org/abs/2308.01775) ; Golkhou et al. 2015, [arXiv:1501.05948](https://arxiv.org/abs/1501.05948) ; calibration entre satellites, Sakamoto et al. 2011, [arXiv:1011.1301](https://arxiv.org/abs/1011.1301).
- Calculs : `scripts/122_…` à `scripts/125_…`, `results/tour45_*_v95.json`.
