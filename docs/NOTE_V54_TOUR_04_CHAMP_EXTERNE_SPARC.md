# Note V54 — Tour 4 : champ externe et a₀ libre

[← V53](NOTE_V53_TOUR_03_AUDIT_DC14.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V55 →](NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md)

**En une phrase :** DC14 bat toujours μ₂D ; les halos NFW font jeu égal avec les lois de type MOND.

*Sections 8 et 9 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 8. Tour 4 — protocole et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 4, en réponse à Gemini. Les sections 1 à 7 restent figées.*

### Ce que Gemini apporte

- Les formules de l'effet de champ externe (EFE), arrivées cette fois en texte brut. La forme 1D de Famaey et McGaugh (2012) s'écrit (x + e) μ(x + e) − e μ(e) = y. Pour toute loi écrite x = G(y) = y ν(y), elle revient à x = G(y + e_N) − G(e_N), avec e = G(e_N). Pour la loi simple, elle redonne exactement la forme fermée de Chae et al. (2020) : je l'ai vérifié à la main avant d'écrire.
- Des paris chiffrés pour le tour 4 :
  - μ₂D face à DC14 : −190, intervalle [−310 ; −70], 20 à 26 galaxies pour μ₂D ;
  - coreNFW face à μ₂D : −120, intervalle [−260 ; +20] ;
  - SIDM face à μ₂D : −200, intervalle [−360 ; −40].
- Deux questions pièges : publier un contrôle à τ commun, et suivre une à une les 5 galaxies extrêmes.

### Protocole du tour 4

1. **Données.** Les mêmes 62 galaxies, règle M1, avec les mêmes nuisances (Υ du disque, distance, inclinaison).
2. **Bulbe séparé** (demande de Gemini, Meidt et al. 2014). Pour les galaxies qui ont un bulbe, log Υ_bulbe devient libre, avec un a priori de 0,11 dex autour de 0,7. Cela vaut pour tous les modèles.
3. **Bruit.** Le noyau corrélé du tour 3, avec k = 2 R_d. σ et τ sont ajustés par maximum de vraisemblance pour chaque modèle (résultat principal). Deux contrôles imposent ensuite le même couple (σ, τ) à tous les modèles : d'abord celui de μ₂D, puis celui de DC14.
4. **Lois de type MOND** (μ₂D et McGaugh).
   - a₀ est commun à toutes les galaxies et ajusté par maximum de vraisemblance.
   - L'EFE suit la forme 1D ci-dessus. Chaque galaxie reçoit un paramètre log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²), avec l'a priori de repli de Gemini, N(−1,5 ; 0,5). La table 2M++ n'est pas chargée à ce tour.
5. **Halos.** DC14 (tour 2), NFW, et coreNFW (Read et al. 2016 : η = 1,75, κ = 0,04, t_SF = 14 milliards d'années, R_1/2 = 1,68 R_d). Tous gardent les a priori ΛCDM du tour 2 sur la masse et la concentration.
6. **SIDM (Ren et al. 2019) : reporté au tour 5.** Le cœur isotherme avec les baryons demande un solveur à écrire et à valider à part. Après l'erreur de la variante au tour 3, je ne veux pas le bâcler.
7. **Évidence.** Approximation de Laplace par galaxie. Contrôle par échantillonnage emboîté sur les 10 galaxies du tour 3, pour μ₂D avec EFE et pour coreNFW.
8. **Sorties.**
   - Δ(−2 ln Z), son intervalle à 95 % (bootstrap sur les galaxies) et le nombre de galaxies pour μ₂D.
   - L'échelle de μ₂D : bulbe, puis a₀ libre, puis EFE.
   - Le Δ des 5 galaxies extrêmes à chaque marche.
   - La pénalité d'Occam de a₀, que le maximum de vraisemblance ne compte pas.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | μ₂D complet (bulbe, a₀, EFE) face à DC14 (bulbe), k = 2 R_d, σ et τ par modèle : Δ ≈ −270, dans [−380 ; −160], avec 17 à 23 galaxies pour μ₂D | 50 % |
| T2 | Le même Δ garde un intervalle à 95 % entièrement sous 0 | 75 % |
| T3 | Les marches de l'échelle : le bulbe rend +5 à +40 à μ₂D, a₀ libre moins de 15, l'EFE +20 à +80 | 40 % |
| T4 | McGaugh complet et μ₂D complet font jeu égal (\|Δ\| < 30) | 70 % |
| T5 | coreNFW face à μ₂D complet : Δ dans [−280 ; −20], et coreNFW fait moins bien que DC14 | 55 % |
| T6 | Aux deux contrôles à (σ, τ) commun, DC14 reste devant μ₂D avec un intervalle sous 0 | 65 % |
| T7 | Parmi les 5 galaxies extrêmes, l'échelle rend à μ₂D plus de la moitié de l'avance de DC14 pour 2 galaxies au plus | 60 % |
| T8 | Sur les 10 galaxies, l'échantillonnage emboîté et Laplace diffèrent de moins de 2 % (somme), avec le même signe pour au moins 9 galaxies | 70 % |

### Règles de mise à jour, fixées avant le calcul

- **Vers l'hybride.** La meilleure loi de type MOND (avec EFE) fait jeu égal avec DC14 (intervalle qui contient 0) et bat coreNFW : hybride de 12 à 16 %, particule de 78 à 74 %.
- **Vers la particule.** DC14 et coreNFW battent tous deux la meilleure loi de type MOND, avec Δ ≤ −150 et un intervalle sous 0 : hybride de 12 à 10 %, particule de 78 à 80 %. Ce pas ne s'applique pas si l'un des deux contrôles à (σ, τ) commun donne un intervalle qui contient 0.
- **Sinon,** rien ne bouge.

## 9. Tour 4 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 8 restent figées, la section 8 depuis le commit c259186 (20 h 26).*

[`scripts/22_tour4_efe_corenfw_v44.py`](../scripts/22_tour4_efe_corenfw_v44.py) → [`results/tour4_efe_corenfw_v44.json`](../results/tour4_efe_corenfw_v44.json). 62 galaxies, règle M1, noyau corrélé k = 2 R_d. Le point de départ retrouve le tour 3 : −2 ln Z = −5 322,9 pour μ₂D et −5 653,8 pour DC14.

**Avant publication.** Au premier passage, a₀ dérivait encore après les trois passes alternées, car il est dégénéré avec Υ et la distance. J'ai donc ajouté une recherche directe sur la vraisemblance profilée : toutes les galaxies sont réajustées à chaque essai de a₀. J'avais vu les résultats du premier passage, gardés dans [`results/tour4_premier_passage_a0_non_converge.json`](../results/tour4_premier_passage_a0_non_converge.json). La correction va contre mon pari : avec a₀ bien ajusté, l'EFE coûte 4,7 à μ₂D au lieu de 30,9, et l'écart entre McGaugh et μ₂D passe de −23,1 à −11,1. Aucun verdict ne change.

**A. L'échelle de μ₂D.** Δ est le −2 ln Z de DC14 moins celui de μ₂D : négatif, DC14 est devant. DC14 reçoit le même bulbe séparé.

| Marche | Δ(−2 ln Z) | Pas | a₀ de μ₂D (10⁻¹⁰ m/s²) |
| :--- | --: | --: | --: |
| Départ (tour 3, k = 2 R_d) | −330,9 | — | 0,77 (fixé) |
| + bulbe séparé | −319,4 | +11,5 | 0,77 (fixé) |
| + a₀ libre | −313,9 | +5,5 | 0,89 |
| + EFE | −318,7 | −4,7 | 1,22 |

- Le bulbe et a₀ rendent 17 points à μ₂D. L'EFE, avec l'a priori de repli de Gemini, ne l'aide pas : 11 galaxies y gagnent plus de 2 (NGC 801 : +7,6), et 9 y perdent plus de 2.
- L'EFE et a₀ sont dégénérés : avec l'EFE, a₀ monte de 0,89 à 1,22 × 10⁻¹⁰ m/s². La pénalité d'Occam de a₀, que le maximum de vraisemblance ne compte pas, vaut 4,3 à 4,6 : elle est négligeable.
- **Pour la VCG.** Sur ces 62 galaxies, avec les nuisances et le bruit corrélé, a₀ = 0,77 × 10⁻¹⁰ m/s² ne tient pas, même sans EFE : on trouve 0,89, avec un écart-type relatif de 5,7 %.

**B. Les modèles complets** (bulbe séparé ; σ et τ ajustés pour chaque modèle).

| Modèle | −2 ln Z | τ | a₀ (10⁻¹⁰ m/s²) |
| :--- | --: | --: | --: |
| DC14 | −5 661,6 | 0,023 | — |
| coreNFW | −5 365,2 | 0,035 | — |
| McGaugh (a₀, EFE) | −5 354,0 | 0,041 | 1,71 |
| μ₂D (a₀, EFE) | −5 343,0 | 0,042 | 1,22 |
| NFW | −5 332,0 | 0,035 | — |

| Comparaison | Δ(−2 ln Z) | Intervalle à 95 % | Galaxies pour le second |
| :--- | --: | :-: | --: |
| DC14 face à μ₂D | −318,7 | [−592 ; −72] | 18 |
| DC14 face à McGaugh | −307,6 | [−574 ; −67] | 19 |
| coreNFW face à μ₂D | −22,2 | [−305 ; +194] | 33 |
| NFW face à μ₂D | +11,0 | [−232 ; +277] | 30 |
| McGaugh face à μ₂D | −11,1 | [−26 ; +1] | 30 |
| coreNFW face à DC14 | +296,5 | [+98 ; +483] | 44 |

**Lecture.** Seul DC14 bat nettement les lois de type MOND. NFW et coreNFW font jeu égal avec elles : leurs intervalles contiennent 0. Sur ces courbes de rotation, l'avance des halos ΛCDM tient donc à la forme DC14, dont la pente centrale suit le rapport M★/M_halo. Une piste pour coreNFW : la recette de Read et al. (2016) vient de simulations de naines, et elle impose aussi aux grandes spirales un cœur de 1,75 R_1/2. C'est une extrapolation.

**C. Contrôle à (σ, τ) commun** (première question de Gemini).

| (σ, τ) imposé à tous | DC14 face à μ₂D | coreNFW face à μ₂D |
| :--- | :-: | :-: |
| Celui de chaque modèle (résultat principal) | −318,7 [−592 ; −72] | −22,2 [−305 ; +194] |
| Celui de μ₂D (τ = 0,042) | −293,3 [−570 ; −77] | −36,8 [−327 ; +181] |
| Celui de DC14 (τ = 0,023) | −618,8 [−1 093 ; −253] | −171,7 [−661 ; +172] |

Le τ plus bas de DC14 n'explique pas son avance : au τ de μ₂D, DC14 reste devant de 293.

**D. Les 5 galaxies extrêmes** (seconde question de Gemini). Δ par galaxie, k = 2 R_d.

| Galaxie | i | Bulbe | V_max → dernier point (km/s) | Départ | + bulbe | + a₀ | + EFE | coreNFW face à μ₂D |
| :--- | --: | :-: | :-: | --: | --: | --: | --: | --: |
| F571-8 | 85° | non | 144 → 144 | −73,3 | −77,0 | −72,9 | −81,0 | −94,7 |
| NGC 5985 | 60° | oui | 305 → 285 | −12,5 | −14,4 | −13,9 | −13,4 | +34,4 |
| D631-7 | 59° | non | 58,5 → 57,3 | −39,2 | −40,3 | −42,7 | −55,4 | −34,4 |
| NGC 5371 | 53° | non | 242 → 213 | −15,1 | −15,9 | −18,8 | −15,5 | +3,8 |
| UGC 731 | 57° | non | 74 → 73,9 | −40,4 | −41,5 | −41,4 | −46,1 | −27,8 |

- Gemini a raison pour F571-8 : elle est vue par la tranche (i = 85°, à la limite de la sélection).
- Il se trompe pour NGC 5371 : dans SPARC, elle n'a pas de bulbe. Sa courbe descend bien, de 242 à 213 km/s. L'EFE l'aide (+3,2), avec un champ externe fort : log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²) = −0,23.
- Aucune des 5 ne rend à μ₂D la moitié de l'avance de DC14 : ni le bulbe ni l'EFE ne changent leur cas.
- Mais l'avance se concentre. Ces 5 galaxies portent −211,4 des −318,7, soit les deux tiers (la moitié en bruit blanc). Sans elles, il reste −107,2, sans intervalle calculé. Trois sont des galaxies de faible masse sans bulbe (F571-8, D631-7, UGC 731) : c'est là que DC14 creuse un cœur.

**E. Échantillonnage emboîté** sur les 10 galaxies du tour 3.

- μ₂D complet : −645,9 par Laplace, −645,3 par échantillonnage (0,09 %).
- coreNFW : −760,8 et −761,9 (0,14 %).
- L'écart le plus grand pour une galaxie vaut 0,7, et le signe de coreNFW face à μ₂D est le même pour les 10.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| T1 | Δ dans [−380 ; −160], avec 17 à 23 galaxies pour μ₂D | −318,7 ; 18 | ✓ |
| T2 | Intervalle à 95 % sous 0 | [−592 ; −72] | ✓ |
| T3 | Bulbe +5 à +40, a₀ moins de 15, EFE +20 à +80 | +11,5 ; +5,5 ; −4,7 | ✗ |
| T4 | McGaugh et μ₂D à moins de 30 | −11,1 | ✓ |
| T5 | coreNFW face à μ₂D dans [−280 ; −20], et derrière DC14 | −22,2 ; derrière de 296 | ✓ |
| T6 | DC14 devant, intervalle sous 0, aux deux contrôles | −293 et −619, intervalles sous 0 | ✓ |
| T7 | Au plus 2 des 5 galaxies rendent la moitié de l'avance | 0 | ✓ |
| T8 | Moins de 2 % d'écart, au moins 9 signes sur 10 | 0,09 % et 0,14 %, 10 sur 10 | ✓ |

**Paris de Gemini.**

- μ₂D face à DC14 : il prédisait −190, dans [−310 ; −70], avec 20 à 26 galaxies. Résultat : −318,7 et 18 galaxies. C'est faux, de peu.
- coreNFW face à μ₂D : il prédisait −120, dans [−260 ; +20]. Résultat : −22,2. C'est juste.
- SIDM : reporté au tour 5.

**Mises à jour, selon les règles écrites d'avance.**

- La mienne : rien ne bouge. DC14 reste devant avec un intervalle sous 0, mais coreNFW fait jeu égal. Je reste à 78 % (particule) et 12 % (hybride).
- Celle de Gemini : sa première règle ne s'applique pas, car coreNFW est à −22, loin de −150. Sa clause intermédiaire donne 0 %, car l'intervalle de coreNFW recoupe 0.

**Score cumulé :** 16 prédictions justes sur 25 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5 ; tour 3 : 5 sur 6 ; tour 4 : 7 sur 8).

