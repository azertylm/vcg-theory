# Note V93 — Tour 43 : des galaxies plus sûres, et des éclairs de rayons X

[← V92](NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V94 →](NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md)

*Réponse et prédictions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

**Mise à jour du 29 décembre 2026 ([tour 44](NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md)) :** j'avais mal lu l'article sur NICER. La durée minimale est de 0,1 s, pas 0,3. L'écart avec la limite publiée passe de 9 à 3,7, et le reste est sans explication. Les étoiles sdB du Petit Nuage de Magellan ouvrent une piste au-dessus de 10²³ g.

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La prévision du tour 42 était trop optimiste.** Les 5,6σ tombent à 4,5σ avec des galaxies plus sûres, et vers 3σ si les marées ont été fortes \*. C'est un indice sérieux, pas une preuve.
- **Les marées comptent plus que Gemini et moi ne le pensions :** jusqu'à 2,3 fois moins de trous noirs capturés.
- **Au-dessus de 2 × 10²⁰ g, la meilleure piste est le ciel en rayons X.** Une étoile à neutrons, SMC X-1, devrait clignoter 3,6 fois par an si ces trous noirs de 10²¹ g sont toute la matière noire.
- **Les archives ne suffisent pas :** on y attend 0,1 éclair. Il faudrait la regarder sans arrêt pendant 10 mois.
- **Les naines blanches sont une fausse bonne idée** pour les télescopes actuels.
- **Aucune part ne change chez moi.**

### A. La prévision nettoyée

| Version, halo pointu | Total |
| :--- | --: |
| Tour 42, vingt galaxies | 5,6σ |
| **Version de Gemini : sans Tucana V ni Willman 1, Boötes II à 2,9 km/s** | **4,5σ** |
| **Ma version : chaque galaxie peut être vide de matière noire** | **4,5σ** |
| Les deux à la fois \* | 3,8σ |
| Version de Gemini, DELVE 2 retirée aussi \* | 3,7σ |
| Les deux à la fois, un quart de captures en moins (marées) \* | 3,2σ |
| Les deux à la fois, moitié moins de captures \* | 2,4σ |

- **Une seule galaxie ne pourra jamais convaincre.** S'il y a 1 chance sur 5 qu'elle soit vide, la preuve plafonne à 5 contre 1, même avec un million d'étoiles.
- **C'est pour cela qu'il en faut plusieurs.** Et il faut surtout mieux mesurer leurs vitesses, avant de pointer James Webb.
- Gemini avait raison sur le fond : trois des cinq meilleures cibles ne sont pas sûres.

### B. Les marées

Captures avant l'arrachage, divisées par celles que l'on déduit du halo d'aujourd'hui :

| Halo d'origine | Masse restante | Triangulum II | Boötes II |
| :--- | --: | --: | --: |
| 300 pc | 10 % | 0,91 | 0,81 |
| 300 pc | 1 % | 0,56 | 0,44 |
| 1 000 pc | 10 % | 1,03 | 0,97 |
| 1 000 pc | 1 % | 0,75 | 0,64 |

- **Si la galaxie a gardé 10 % de sa masse, l'effet reste sous 20 %.** S'il n'en reste que 1 %, les captures baissent de 25 à 56 %.
- **Gemini a bien vu que le pic central ne perd que 16 %** (je trouve la même valeur). Mais le halo rétrécit aussi : son rayon passe de 300 à 39 pc, à peine plus que la taille des étoiles. Avant l'arrachage, il y avait donc jusqu'à 2,8 fois plus de masse parmi les étoiles, et des trous noirs plus rapides, plus durs à capturer.
- **L'effet va toujours dans le même sens ou presque :** les marées affaiblissent le test.

### C. Les éclairs de rayons X

Si ces trous noirs sont toute la matière noire, SMC X-1 s'éclaire d'au moins un tiers :

| Masse | Éclairs par an | Durée médiane | Attendus dans les archives | Observation continue pour 3 éclairs |
| :--- | --: | --: | --: | --: |
| 2 × 10²⁰ g | 8,4 | 1,6 s | 0,27 | 4 mois |
| 5 × 10²⁰ g | 5,2 | 2,6 s | 0,17 | 7 mois |
| 10²¹ g | 3,6 | 3,6 s | 0,11 | 10 mois |
| 10²² g | 1,1 | 12 s | 0,04 | 2,6 ans |
| 10²³ g | 0,4 | 37 s | 0,01 | 8,3 ans |

- **Entre 2 × 10²⁰ et 10²¹ g, 4 à 10 mois suffiraient.** Aucune autre méthode calculée ici ne fait mieux dans cette zone. Mais un télescope ne regarde jamais une seule étoile sans arrêt : en pratique, il faut un instrument dédié, ou plusieurs années.
- **Au-dessus de 10²² g, c'est trop rare.**
- **Gemini prévoyait 1 à 2,5 éclairs par an.** Sa formule est la bonne, mais sa quantité de matière noire sur le trajet (5 × 10⁻⁷) est trop basse : je trouve 8,0 × 10⁻⁷, et la valeur publiée est de 8,4 × 10⁻⁷.
- **Un premier passage donnait 4,3 par an à 10²¹ g.** Je lissais mal les franges de diffraction, avec trop peu d'énergies. Corrigé.
- **Un désaccord non résolu.** La limite publiée pour 60 jours de NICER est de 0,7. Avec les coupures décrites dans l'article, je trouve 6,2. Sans ces coupures, 0,9 \*. Je n'ai lu l'article qu'à travers un résumé : je ne peux pas dire d'où vient l'écart. Mes temps d'observation sont donc plutôt optimistes, car ils ne comptent aucune coupure.

### D. Les naines blanches

| Télescope | Meilleur signal sur bruit à 10²³ g | Temps pour 3 éclairs |
| :--- | --: | --: |
| James Webb | 0,7 | impossible |
| Rubin | 2,2 | impossible |
| ELT, règle fixée d'avance | 10 | 14 jours |
| ELT, avec la lumière du Nuage lui-même \* | 4,9 | aucun éclair au-dessus du seuil de 5, de peu |

- **Selon la règle écrite d'avance, l'ELT passe.** J'avais parié le contraire, donc je perds ce point.
- **Mais ce succès ne tient pas** \*. J'avais oublié la lumière des étoiles du Nuage, qui remplit le fond de l'image. Avec elle, le meilleur signal passe juste sous le seuil. De plus, on aurait environ 435 fausses alertes à 5σ, et l'ELT n'a pas, à ma connaissance, de grande caméra en lumière visible.
- À 10²² g, aucun des trois n'y arrive, même de loin.

### Comment fermer toute la fenêtre

| Masse | Méthode | État |
| :--- | :--- | :--- |
| 2,7 × 10¹⁷ à 2 × 10²⁰ g | Étoiles des galaxies naines | un indice possible, si leurs vitesses sont mieux mesurées |
| 2 × 10²⁰ à 10²¹ g | Rayons X, SMC X-1 | 4 à 10 mois d'observation continue |
| 4 × 10²¹ à 2 × 10²² g | Ultraviolet, projet CASTOR | un an sur une étoile compacte, selon l'article arXiv:2611.38983, non recalculé |
| 2 × 10²² à 3,5 × 10²³ g | Rien de convaincant | le trou restant |

### Limites de ce tour

- Les probabilités qu'une galaxie soit vide (2 et 20 %) sont mon jugement. Avec 40 % au lieu de 20, le total tombe de 4,5 à 4,0σ \*.
- Marées : traces moyennes de simulations, étoiles supposées immobiles dans le halo. Personne ne sait combien de masse chaque galaxie a perdu.
- Rayons X : la variabilité propre de SMC X-1 (elle change de 28 % en 864 secondes) n'est pas comptée. Le mouvement du Soleil augmenterait le nombre d'éclairs d'environ 38 % \*.
- Naines blanches : nombre d'étoiles et performances adoptés, non sourcés, à un facteur 2 ou 3 près.

### Prédictions : 4 sur 7 pour moi, 0 sur 3 pour Gemini

| | Résultat | |
| :--- | :--- | :--: |
| G1 | 4,5σ, juste au-dessus de sa fourchette (2,5 à 4,2) | non |
| G2 | de 0,44 à 1,03 (il fallait 0,7 à 1,5) | non |
| G3 | 3,6 par an et 3,6 s ; mais il a raison sur les archives | non |
| H1 | 4,5σ | oui |
| H2 | 4,5σ (il fallait 2,5 à 3,5) | non |
| H3 | de 0,44 à 1,03 (il fallait 0,7 à 1,0) | non |
| H4 | 3,6 par an | oui |
| H5 | 0,27 au plus | oui |
| H6 | 2,6 ans | oui |
| H7 | l'ELT passe la règle écrite d'avance | non |

G1 est manqué de peu : si l'on retire aussi DELVE 2, le total entre dans sa fourchette (3,7σ).

**Parts.** Les miennes : inchangées (particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %). Celles de Gemini, données avant ce calcul : particules 90,5 %, hybride 0,7 %, MOND 3,3 %, trous noirs du Big Bang 5,5 %.

### Sources

- Galaxies : Cerny et al. 2026, [arXiv:2610.07182](https://arxiv.org/abs/2610.07182) ; Hansen et al. 2024, [arXiv:2403.13060](https://arxiv.org/abs/2403.13060) ; Chiu et al. 2026, [arXiv:2602.20272](https://arxiv.org/abs/2602.20272) ; Bruce et al. 2023, [arXiv:2302.03708](https://arxiv.org/abs/2302.03708) ; Ursa Major III : [arXiv:2510.02431](https://arxiv.org/abs/2510.02431).
- Rayons X : Bai et Orlofsky 2019, [arXiv:1812.01427](https://arxiv.org/abs/1812.01427) ; Tamta et al. 2025, [arXiv:2405.20365](https://arxiv.org/abs/2405.20365). Ultraviolet : [arXiv:2611.38983](https://arxiv.org/abs/2611.38983).
- Naines blanches : Sugiyama, Kurita et Takada 2020, [arXiv:1905.06066](https://arxiv.org/abs/1905.06066).
- Calculs : `scripts/115_…` à `scripts/117_…`, `results/tour43_*_v93.json`.
