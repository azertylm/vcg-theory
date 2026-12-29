# Note V91 — Tour 41 : le télescope Hubble a-t-il déjà exclu les trous noirs du Big Bang ?

[← V90](NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V92 →](NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md)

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Verdict fixé d'avance : le test de Hubble est affaibli, pas renversé.** Mes parts ne bougent pas.
- **Sa première étape est juste.** Je retrouve la capture publiée à 14 % près pour une étoile de 0,8 M☉.
- **Deux études se contredisent sur la destruction des étoiles,** d'un facteur 28 000 environ. La plus récente et la plus détaillée (octobre 2026) donne raison à Hubble.
- **Le maillon faible est la galaxie elle-même.** Personne n'a encore pu mesurer la matière noire de Triangulum II. Avec un halo réaliste, les 3,7σ publiés tombent à 2,4σ \*.
- **Les données penchent quand même contre les trous noirs,** faiblement. Je n'ai trouvé aucun indice en leur faveur.

### A. Combien de trous noirs une étoile capture-t-elle ?

| Masse de l'étoile | Mon calcul | Publié | Rapport |
| :--- | --: | --: | --: |
| 0,2 M☉ | 0,63 | 0,37 | 1,72 |
| 0,4 M☉ | 1,29 | 1,12 | 1,15 |
| 0,6 M☉ | 1,98 | 1,77 | 1,12 |
| 0,8 M☉ | 2,67 | 2,34 | 1,14 |

Pour 100 GeV/cm³ et une dispersion à trois dimensions de 4,95 km/s, sur 12,8 milliards d'années, trous noirs de 10¹⁹ g.

**Mes deux erreurs, à connaître :**

- **Le protocole écrivait 4π² ; le bon coefficient est 8π².** Une mesure directe donne 8,01 π².
- **Mon premier calcul donnait 3,2 fois la valeur publiée.** J'avais laissé les étoiles immobiles, alors qu'elles bougent aussi vite que la matière noire. J'ai trouvé l'oubli en cherchant l'origine de l'écart : je ne me compte donc pas le point S1.

La forme du nuage de départ ne change presque rien. En remontant les orbites dans le temps, la densité utile est conservée à 99,5 % pour un effondrement lent, et à 96,4 % en chute libre.

### B. En combien de temps l'étoile est-elle détruite ?

Étoile de 0,8 M☉ :

| Masse du trou noir | Chute libre du gaz (Bondi) | Chute freinée par la lumière (Bellinger et al. 2023) |
| :--- | --: | --: |
| 10¹⁸ g | 2,5 milliards d'années | 70 809 milliards d'années |
| 10¹⁹ g | 249 millions d'années | 7 084 milliards d'années |
| 10²⁰ g | 25 millions d'années | 711 milliards d'années |
| 10²¹ g | 2 millions d'années | 73,9 milliards d'années |
| 10²² g | moins d'un million d'années | 10,2 milliards d'années |

- **Tout dépend de la lumière émise par le gaz qui tombe.** Si le frein de Bellinger s'applique, il suffit que 0,007 % de la masse avalée ressorte en énergie pour qu'un trou noir de 10¹⁹ g laisse l'étoile en vie \*. La fusion nucléaire en libère 0,7 %.
- **Mais ce frein semble ne pas exister.** Cantiello et al. (arXiv:2606.02726, Astrophysical Journal, octobre 2026) ont simulé la chute du gaz et le transport de la chaleur. Ils trouvent un débit au moins égal à celui de Bondi. Leur seuil pour détruire une étoile comme le Soleil est de 10⁻¹⁶ M☉, soit 2 × 10¹⁷ g (article lu à travers un résumé) ; le mien, sans frein, est de 1,9 × 10¹⁷ g à 0,8 M☉.
- **Mon avis : ce maillon tient sans doute.** La règle fixée d'avance exigeait pourtant les deux régimes ; je l'applique telle quelle.

### C. Triangulum II contient-elle cette matière noire ?

Sa dispersion n'a qu'un plafond (3,5 km/s à 95 %). L'article prend le plafond comme valeur.

| Vraie dispersion | Matière noire | Facteur η |
| :--- | --: | --: |
| 3,4 km/s | 160,3 GeV/cm³ | 0,95 |
| 2,0 km/s | 55,3 GeV/cm³ | 1,61 |
| 1,0 km/s | 13,6 GeV/cm³ | 3,18 |
| 0,5 km/s | 3,2 GeV/cm³ | 5,99 |
| 0,2 km/s | 0,3 GeV/cm³ | 8,56 |
| 0,13 km/s | 0,0 GeV/cm³ | 0,00 |

**Les auteurs ont raison sur un point surprenant :** une dispersion plus faible rend le test plus fort, car des trous noirs lents se font mieux capturer. Leur choix est donc prudent… sauf si la galaxie n'a plus de matière noire. Là, la limite disparaît d'un coup.

| Avis de départ sur Triangulum II | Preuve contre « toute la matière noire » |
| :--- | --: |
| **P1 : une naine comme les autres (officiel)** | **538 contre 1** |
| **P2 : on ne sait pas (officiel)** | **9 contre 1** |
| P1, vraie vitesse dans un halo ΛCDM pointu \* | 31 contre 1 |
| P1, halo à cœur \* | 1,7 contre 1 |
| P1, halo pointu, et répartition des étoiles inconnue \* | 2,6 contre 1 |
| P1, halo pointu, 1 chance sur 20 que la galaxie soit vide \* | 13 contre 1 |

- **La matière noire va plus vite que les étoiles.** L'article suppose la même vitesse. Dans un halo ΛCDM, le vrai facteur η est de 0,51 à 0,66, au lieu de 0,95. Dans un halo à cœur, il tombe entre 0,06 et 0,17. J'avais parié l'inverse. Les auteurs écrivent que des profils non uniformes donnent des résultats proches ; je trouve un écart plus grand.
- Ma première version de ce calcul donnait jusqu'à 35. Elle était fausse : la grille ne voyait pas le centre du halo. J'ai refait le calcul et ajouté le contrôle qui manquait (il converge vers 0,50).

### D. Les autres galaxies

| Jeu | Écart contre « toute la matière noire » (Δχ²) | Part maximale à 95 % |
| :--- | --: | --: |
| **Huit galaxies, sans Triangulum II ni Segue 1 (officiel)** | **0,8** | **aucune limite utile** |
| Les dix (officiel) | 6,9 | 0,6 |
| Les dix, halo pointu \* | 3,5 | 0,9 |
| Sans Triangulum II \* | 3,4 | 0,9 |
| Sans Triangulum II, halo pointu \* | 1,9 | aucune limite utile |
| Les dix, halo à cœur \* | 0,4 | aucune limite utile |

- **Les huit galaxies ne disent rien :** leur η ne dépasse pas 0,17.
- **Segue 1 penche dans le même sens que Triangulum II.** C'est important, car sa dispersion est vraiment mesurée (4,0 km/s). Si les trous noirs faisaient tout, la pente de ses étoiles serait plus raide de 0,7 ; on ne le voit pas. L'indice reste faible.
- Les pentes de Triangulum II et de Segue 1 sont des plages « non rejetées » (Filion et al. 2024), que je traite comme des mesures. C'est une approximation.

### Ce que ce test peut fermer

- **S'il est confirmé, il ferme de 2 × 10¹⁷ à 2 × 10²⁰ g \***, plus que les deux facteurs dix annoncés au tour 40. Il resterait 3,2 facteurs dix, jusqu'à 3,5 × 10²³ g.
- Au-dessus, les orbites de capture sont plus larges que le nuage où naît l'étoile (4 300 fois la distance Terre–Soleil) : à 10²¹ g, il ne reste que 0,3 capture au lieu de 2,3 \*.
- **La mesure à faire : compter les étoiles de Segue 1 aussi bien que celles de Triangulum II.** Avec la méthode publiée, elle donnerait à elle seule environ 2,1σ, sur une galaxie dont la matière noire est mesurée.

### Limites de ce tour

- Étoiles simplifiées (polytropes, rayons à 10 % près), pas de planètes ni d'étoiles doubles.
- Le résultat de Hubble est résumé par trois points publiés ; je n'ai pas refait le comptage des étoiles.
- Triangulum II sert deux fois dans le jeu des dix : les étoiles de Hubble et celles de Filion viennent sans doute des mêmes images.
- Ce n'est pas un test à l'aveugle : pentes et limites étaient déjà publiées.

### Mes prédictions : 6 sur 8

| | Prédiction | Résultat | |
| :--- | :--- | :--- | :--: |
| S1 | Capture à moins d'un facteur 2 | 3,2 au premier calcul, 1,14 une fois corrigé | non |
| S2 | Bondi : 10¹⁹ g détruit en moins d'un milliard d'années | 82 à 249 millions d'années | oui |
| S3 | Freiné : 10¹⁹ et 10²⁰ g ne détruisent rien | 411 milliards d'années au moins | oui |
| S4 | Freiné : seuil entre 10²¹ et 10²³ g | 4,2 × 10²¹ à 7,8 × 10²¹ g | oui |
| S5 | Plus de 20 avec P1, moins avec P2 | 538 et 9 | oui |
| S6 | Vraie densité de vitesses plus élevée | plus basse, d'un facteur 1,4 à 1,9 | non |
| S7 | Les huit autres n'excluent rien | Δχ² = 0,8 | oui |
| S8 | Verdict : affaibli | affaibli | oui |

**Mes parts : inchangées.** Particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %. Gemini n'a pas parié sur ce tour ; les siennes restent 91,0 / 0,7 / 3,3 / 5,0 (particules / hybride / MOND / trous noirs).

### Sources

- Test de Hubble : Esser et al. 2025, [arXiv:2503.03352](https://arxiv.org/abs/2503.03352) ; méthode : [arXiv:2207.07412](https://arxiv.org/abs/2207.07412), [arXiv:2311.12658](https://arxiv.org/abs/2311.12658).
- Destruction des étoiles : Bellinger et al. 2023, [arXiv:2312.06782](https://arxiv.org/abs/2312.06782) ; Cantiello et al. 2026, [arXiv:2606.02726](https://arxiv.org/abs/2606.02726) ; article compagnon, [arXiv:2606.02700](https://arxiv.org/abs/2606.02700).
- Triangulum II : Kirby et al. 2017, [arXiv:1703.02978](https://arxiv.org/abs/1703.02978) ; Buttry et al. 2022, [arXiv:2108.10867](https://arxiv.org/abs/2108.10867).
- Étoiles : Gennaro et al. 2018, [arXiv:1801.06195](https://arxiv.org/abs/1801.06195) ; Filion et al. 2024, [arXiv:2404.11571](https://arxiv.org/abs/2404.11571). Dispersions : Local Volume Database v1.1.3.
- Calculs : `scripts/109_…` à `scripts/111_…`, `results/tour41_*_v91.json`.
