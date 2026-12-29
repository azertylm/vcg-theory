# Note V91 — Tour 41 : le télescope Hubble a-t-il déjà exclu les trous noirs du Big Bang ?

[← V90](NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Suite du tour 40, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 41.*

**D'où vient ce tour.** Au tour 40, un seul article menaçait vraiment les trous noirs nés du Big Bang : Esser et al. 2025 (arXiv:2503.03352). Dans la galaxie naine Triangulum II, des trous noirs de 10¹⁹ g ne pourraient pas être toute la matière noire (3,7σ), car ils auraient détruit trop d'étoiles, surtout les plus lourdes. Gemini a refusé de répondre au message du tour 40. Valentin me demande de faire les calculs moi-même. Gemini n'a donc fait aucune prédiction ici ; un message plus court lui a été proposé.

**La chaîne du raisonnement** compte quatre maillons. Je les teste un par un.

1. L'étoile capture des trous noirs à sa naissance : N = f × η × ν(M), avec ν(M) = 3,76 M^0,685 − 0,883 et η = (ρ / 100 GeV/cm³) × (7 km/s / √2 σ)³, σ étant la dispersion à trois dimensions.
2. Le trou noir dévore l'étoile en un temps court (accrétion de Bondi, 52 millions d'années pour 10¹⁹ g).
3. Triangulum II est pleine de matière noire : 161 GeV/cm³, η = 0,95.
4. Il manque donc des étoiles lourdes, et on ne le voit pas.

**Ce que j'ai trouvé avant tout calcul :**

- **La dispersion de Triangulum II n'est pas mesurée.** On n'a qu'un plafond : 3,4 à 3,5 km/s à 95 % (Buttry et al. 2022, Kirby et al. 2017, « Not especially dense after all »). L'article prend ce plafond comme valeur. Il le dit prudent, ce qui est vrai seulement si la matière noire domine.
- **Le temps de destruction est disputé.** Bellinger et al. 2023 (arXiv:2312.06782) freinent la chute de matière par la lumière qu'elle émet : sous 10⁻¹³ M☉ (2 × 10²⁰ g), un trou noir ne changerait rien à une étoile. Un article de 2026 (arXiv:2606.02700) trouve au contraire que ce frein ne joue pas, et garde Bondi.
- **D'autres galaxies ont des étoiles comptées :** six chez Gennaro et al. 2018 (arXiv:1801.06195), quatre chez Filion et al. 2024 (arXiv:2404.11571). Personne, à ma connaissance, ne les a confrontées ensemble à cette idée ; je n'ai pas cherché à fond.

### Volet A — La capture

Calcul indépendant. Une étoile entourée d'une densité f₀ dans l'espace des positions et des vitesses capture en un temps t : N = 4π² f₀ t ∫ ε(J) J dJ, où ε est l'énergie perdue par passage (friction dynamique dans une étoile polytropique) et J le moment cinétique. Étoiles de 0,2 à 0,8 M☉, 12,8 milliards d'années. Contrôle : une simulation de nuage qui se contracte, lentement puis vite. **Confirmé** si mon ν(M) est à moins d'un facteur 2 du leur à 0,8 M☉.

### Volet B — La destruction

Temps pour dévorer l'étoile, de 10¹⁸ à 10²³ g : régime de Bondi, et régime freiné de Bellinger et al. (rendement 0,08, convection, plafond d'Eddington).

### Volet C — La matière noire de Triangulum II

- Dispersion σ : vraisemblance d'un plafond à 3,5 km/s (95 %). Deux avis de départ : **P1**, une galaxie naine comme les autres (dispersions mesurées des galaxies naines ultra-faibles du catalogue, en loi log-normale) ; **P2**, on ne sait pas (loi uniforme en logarithme, de 0,1 à 10 km/s).
- Masse totale par la formule de Wolf et al. 2010, étoiles retirées (560 M☉). S'il ne reste pas de matière noire, pas de limite.
- La limite publiée se résume à : écart en σ = 3,9 × f × η (2σ à f = 0,55, 3σ à 0,78, 3,7σ à 1).
- **Résultat : le facteur de Bayes contre f = 1,** pour P1 et P2.
- Et la vraie densité dans l'espace des vitesses pour un halo ΛCDM (inversion d'Eddington), au lieu de supposer que la matière noire va à la vitesse des étoiles.

### Volet D — Les autres galaxies

Pentes de la répartition des masses d'étoiles : Boötes I, Canes Venatici II, Coma Berenices, Hercules, Leo IV, Ursa Major I (0,5 à 0,8 M☉) ; Reticulum II et Ursa Major II (0,2 à 0,8 M☉). Densités et dispersions : Local Volume Database. Les trous noirs rendent la pente plus raide d'autant plus que η est grand. J'ajuste ensemble f, la pente de naissance (une par jeu de données) et sa dispersion naturelle. **Triangulum II et Segue 1 à part,** avec leurs plages non rejetées (−1,5 à −2,5 et −1,5 à −2,25), prises comme ± 2σ.

### Le verdict, fixé d'avance

| Verdict | Conditions | Mes parts (particules / hybride / MOND / trous noirs / autre) |
| :--- | :--- | :--- |
| **Confirmé** | A confirmé, **et** 10¹⁹ g détruit l'étoile en moins de 6 milliards d'années dans les deux régimes, **et** facteur de Bayes d'au moins 20 avec P1 et avec P2 | 88,5 / 6,0 / 3,0 / 2,0 / 0,5 |
| **Renversé** | Capture plus de 3 fois plus faible que publié, **ou** aucune destruction dans les deux régimes | 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |
| **Affaibli** | Tous les autres cas | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |

Un test renversé ne fait pas monter les trous noirs : perdre une objection n'est pas gagner une preuve. Gemini n'a pas parié ; ses parts restent 91,0 / 0,7 / 3,3 / 5,0.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Capture à 0,8 M☉ : à moins d'un facteur 2 de la valeur publiée | 80 % |
| S2 | Bondi : 10¹⁹ g détruit toutes les étoiles de 0,2 à 0,8 M☉ en moins d'un milliard d'années | 85 % |
| S3 | Régime freiné : 10¹⁹ et 10²⁰ g ne détruisent rien en 12,8 milliards d'années | 85 % |
| S4 | Régime freiné : la masse qui détruit en 12,8 milliards d'années est entre 10²¹ et 10²³ g | 75 % |
| S5 | Facteur de Bayes au-dessus de 20 avec P1, au-dessous avec P2 | 65 % |
| S6 | La vraie densité de vitesses d'un halo ΛCDM est plus élevée que l'estimation publiée | 60 % |
| S7 | Les huit autres galaxies seules n'excluent pas f = 1 à 95 % | 75 % |
| S8 | Verdict : affaibli | 80 % |

**Déjà connu, donc pas à l'aveugle :** les limites publiées, les pentes des dix galaxies, et la conclusion de Bellinger et al. sous 10⁻¹³ M☉, sur laquelle s'appuient S3 et S4. J'ai aussi fait de tête une estimation grossière de la capture (1,3 pour 2,3 publié) avant d'écrire S1.
