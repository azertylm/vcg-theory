# Note V55 — Tour 5 : matière noire à auto-interaction et core-Einasto

[← V54](NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V56 →](NOTE_V56_TOUR_06_GNFW.md)

**En une phrase :** Aucun des deux ne bat nettement μ₂D.

*Sections 10 et 11 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 10. Tour 5 — protocole et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 5, en réponse à Gemini. Les sections 1 à 9 restent figées.*

### L'alerte de Gemini sur a₀ et l'EFE

- **L'a priori portait sur e, pas sur e_N.** Dans le script 22 (`gmod`, ligne 168), le paramètre est log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²). Le code en tire le champ total e = g_ext / a₀, puis le champ newtonien e_N = F(e) = e μ(e). Au maximum, la médiane de ce paramètre vaut −1,50 (fichier du tour 4), soit e ≈ 0,03, et non 0,18. La première cause avancée par Gemini ne s'applique donc pas.
- **Une différence réelle subsiste.** Gemini définit e en unités du a₀ de chaque loi, alors que mon a priori porte sur le champ physique g_ext. Quand a₀ monte, le même g_ext donne un e plus petit, ce qui peut entretenir la dégénérescence entre a₀ et l'EFE. Test du tour 5 : refaire μ₂D et McGaugh complets avec l'a priori N(−1,5 ; 0,5) sur log₁₀(e), e = g_ext / a₀.
- **Seconde cause (forme 1D contre 3D, Chae et Milgrom 2022) :** elle demande un solveur 3D, hors de portée de ce tour. Elle reste une limite écrite.
- **Table 2M++.** Chae et al. (2020) donnent e_env galaxie par galaxie dans leur tableau 2, que leurs pages web proposent aussi. Le réseau de cet espace de travail ne permet pas de télécharger ce fichier, et le recopier à la main ou par un résumé automatique n'est pas fiable. Je garde donc l'a priori de repli.

### Protocole du tour 5

1. **Cadre du tour 4 :** les mêmes 62 galaxies, la règle M1, le bulbe séparé, le noyau corrélé k = 2 R_d, σ et τ par modèle, et les deux contrôles à (σ, τ) commun. Les modèles du tour 4 sont recalculés, pour disposer de leurs valeurs galaxie par galaxie.
2. **SIDM (Ren et al. 2019).**
   - Le halo extérieur est un NFW (M₂₀₀, c₂₀₀), avec les a priori ΛCDM du tour 4.
   - Les constantes sont celles que Gemini confirme : σ/m = 3 cm²/g, t_age = 10 milliards d'années, ⟨v⟩ = (4/√π) σ₀.
   - Le rayon r₁ vérifie (σ/m) ⟨v⟩ ρ(r₁) t_age = 1. En dessous de r₁, le cœur isotherme suit l'équation de Jeans dans le potentiel total, avec des baryons sphériques. Φ_b vient de V_bar²/r, avec V_bar² ∝ r² sous le premier point et une décroissance képlérienne au-delà du dernier.
   - À r₁, la densité et la masse se raccordent au NFW. Quand il y a deux solutions, je garde celle de plus faible densité centrale. Un solveur en C cherche les solutions sur une grille, puis les affine par Newton. Il compte les évaluations et les maxima sans solution ou à deux solutions, sans jamais sauter en silence sur la branche dense.
3. **core-Einasto (Lazar et al. 2020).** Les équations ont été lues dans l'article, en deux rendus qui concordent.
   - ρ = ρ̃_s exp{−(2/α_ε)[((r + r_c)/r̃_s)^α_ε − 1]}, avec α_ε = 0,16.
   - r_c(x) = 10^1,21 (0,71 + x/7,2 × 10⁻³)^(−2,31) (x/0,011)^1,55 kpc, avec x = M★/M_vir.
   - r̃_s/r₋₂ = (1 + x/0,044)^(−31,79) + 1,51 (x/0,28)^0,40.
   - c_F2/c_DM = (1 + x/4,28 × 10⁻³)^(−1,80) + 0,374 (x/4,28 × 10⁻³)^0,66, avec c = R_vir/r₋₂.
   - L'a priori sur c est centré sur c_DMO × c_F2/c_DM. c_DMO vient de Dutton et Macciò (2014), qui remplace Wang et al. (2019). La largeur est 0,11 dex, et l'a priori sur M_vir est celui de DC14.
   - ρ̃_s est fixé par M(< R_vir) = M_vir. x est borné à 10^−0,97, la limite haute de l'étalonnage.
4. **Sous-ensembles** (seconde question de Gemini). Les comparaisons à μ₂D, pour tous les halos et pour McGaugh, sont refaites sans réajustement sur :
   - les 57 galaxies sans les 5 extrêmes ;
   - les galaxies d'inclinaison i < 85° (seule F571-8 est à 85°) ;
   - les galaxies avec i < 80° (5 retirées) ;
   - l'intersection des deux coupes, sans les 5 extrêmes et avec i < 80°.
5. **Évidence.** Laplace. Pour core-Einasto, un contrôle par échantillonnage emboîté sur les 10 galaxies du tour 3. Pour SIDM, pas de contrôle emboîté : il faudrait des centaines de milliers de résolutions par galaxie.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| V1 | SIDM face à μ₂D complet : Δ ≈ −130, dans [−300 ; +20] | 50 % |
| V2 | L'intervalle à 95 % de SIDM face à μ₂D contient 0 | 55 % |
| V3 | core-Einasto face à μ₂D complet : Δ ≈ −200, dans [−350 ; −50], avec un intervalle sous 0 | 45 % |
| V4 | Sans les 5 extrêmes, l'intervalle de DC14 face à μ₂D contient 0 | 60 % |
| V5 | Sans F571-8 (i ≥ 85°), DC14 reste devant avec un intervalle sous 0 | 70 % |
| V6 | Avec l'a priori sur e en unités de a₀, l'a₀ de μ₂D change de moins de 10 % et Δ de moins de 10 | 55 % |
| V7 | Au maximum, le solveur SIDM trouve une solution pour les 62 galaxies, et moins de 5 % des évaluations restent sans solution | 60 % |
| V8 | Pour core-Einasto, l'échantillonnage emboîté et Laplace diffèrent de moins de 2 %, avec le même signe pour au moins 9 galaxies sur 10 | 75 % |

### Paris de Gemini, consignés

- SIDM face à μ₂D : −240, dans [−440 ; −60].
- core-Einasto face à μ₂D : −170, dans [−340 ; −20].
- Sa règle : si SIDM ou core-Einasto bat μ₂D avec Δ ≤ −150 et un intervalle sous 0, l'hybride passe de 14 à 11 %. Si les deux font jeu égal avec μ₂D (intervalles qui coupent 0), l'hybride passe de 14 à 16 %.

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** SIDM ou core-Einasto bat la meilleure loi de type MOND, avec Δ ≤ −150 et un intervalle sous 0. De plus, l'avance de DC14 garde un intervalle sous 0 sans les 5 extrêmes. Alors l'hybride passe de 12 à 10 % et la particule de 78 à 80 %.
- **Vers l'hybride.** SIDM et core-Einasto font tous deux jeu égal avec la meilleure loi de type MOND (intervalles qui contiennent 0), et l'intervalle de DC14 sans les 5 extrêmes contient 0. DC14 apparaît alors comme un cas isolé : l'hybride passe de 12 à 15 % et la particule de 78 à 75 %.
- **Sinon,** rien ne bouge.

## 11. Tour 5 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 10 restent figées, la section 10 depuis le commit 8ded14b (19 décembre, 21 h 25).*

Scripts et fichiers :

- [`scripts/23_tour5_sidm_cein_v44.py`](../scripts/23_tour5_sidm_cein_v44.py) → [`results/tour5_sidm_cein_v44.json`](../results/tour5_sidm_cein_v44.json) ;
- pour l'évidence de SIDM, [`scripts/24_tour5_sidm_importance_v44.py`](../scripts/24_tour5_sidm_importance_v44.py) → [`results/tour5_sidm_importance_v44.json`](../results/tour5_sidm_importance_v44.json) ;
- le solveur SIDM, [`scripts/sidm_ren2019.c`](../scripts/sidm_ren2019.c).

Les cinq modèles du tour 4 sont retrouvés à 0,5 près.

**A. L'alerte de Gemini sur a₀.** Avec l'a priori sur log₁₀(e), où e = g_ext / a₀ s'exprime en unités du a₀ de chaque loi :

| Loi | a₀ (10⁻¹⁰ m/s²), a priori physique | a₀, a priori en unités de a₀ | −2 ln Z, physique | −2 ln Z, en unités de a₀ |
| :--- | --: | --: | --: | --: |
| μ₂D | 1,22 | 1,26 | −5 343,0 | −5 341,2 |
| McGaugh | 1,71 | 1,91 | −5 354,0 | −5 342,3 |

DC14 face à μ₂D passe de −318,7 à −320,4. La montée de a₀ avec l'EFE ne vient donc ni d'une confusion entre e et e_N, ni des unités de l'a priori. Elle tient à la forme 1D, où l'EFE et a₀ se compensent.

**B. core-Einasto (Lazar et al. 2020).**

- −2 ln Z = −5 466,5. Il fait mieux que NFW et coreNFW, mais reste derrière DC14 de 195.
- Face à μ₂D : −123,5, intervalle [−396 ; +98], 25 galaxies pour μ₂D. Face à McGaugh, la meilleure loi de type MOND : −112,5, intervalle [−376 ; +105].
- L'échantillonnage emboîté sur les 10 galaxies s'écarte de Laplace de 0,09 %, avec le même signe pour les 10.

**C. SIDM (Ren et al. 2019).**

- Au maximum, le solveur trouve un raccord pour les 62 galaxies. Pour 31 d'entre elles, il y en a deux ou plus, et je garde le moins dense. Mais 13 % de toutes les évaluations n'ont pas de raccord.
- **Laplace ne vaut rien pour SIDM.** Pour beaucoup de galaxies, le maximum touche le bord de la région où le raccord existe. L'objectif y saute de plusieurs milliers d'une évaluation à sa voisine, et 12 hessiennes sur 62 ne sont pas définies positives. Le −2 ln Z de Laplace (−5 154,0, soit +189 face à μ₂D) est donc faux.
- J'ai refait l'évidence par échantillonnage d'importance (script 24). La loi de tirage est une loi de Student à 5 degrés de liberté, centrée sur le maximum de SIDM et deux fois plus large que la loi a posteriori de NFW pour la même galaxie. Un tirage sans raccord reçoit un poids nul. Sur NFW, cette méthode retrouve Laplace à 0,5 près par galaxie (somme −5 331,8 contre −5 332,0).
- Résultat : −2 ln Z = −5 529,1. Face à μ₂D : −186,1, intervalle [−471 ; +64], 26 galaxies pour μ₂D. Face à McGaugh : −175,0, intervalle [−452 ; +72].
- Réserve : pour 13 galaxies, surtout de grandes spirales, la taille effective de l'échantillon reste sous 200, et leur évidence est incertaine. En médiane, 23 % des tirages tombent hors de la région de raccord, et plus de 30 % pour 22 galaxies.
- Au maximum de vraisemblance, sans le terme d'Occam, SIDM fait presque aussi bien que NFW : −2 ln P vaut −5 967,5 contre −5 984,0.
- Cette correction de méthode aide SIDM, donc mon pari. C'est le code qui l'a signalée (hessiennes non définies positives), pas le sens du résultat. Et la règle s'applique ensuite contre mon pari.

**D. Sous-ensembles** (seconde question de Gemini). Δ face à μ₂D, avec l'intervalle à 95 %, sans réajustement.

| Halo | 62 galaxies | Sans les 5 extrêmes (57) | i < 85° (61) | i < 80° (57) | Sans les 5, i < 80° (53) |
| :--- | :-: | :-: | :-: | :-: | :-: |
| DC14 | −318,7 [−592 ; −72] | −107,2 [−251 ; +64] | −237,7 [−451 ; −28] | −282,1 [−465 ; −117] | −151,7 [−266 ; −33] |
| SIDM (importance) | −186,1 [−471 ; +64] | −9,4 [−186 ; +167] | −104,5 [−320 ; +102] | — | — |
| core-Einasto | −123,5 [−396 ; +98] | +41,4 [−87 ; +173] | −41,0 [−229 ; +131] | −62,9 [−247 ; +104] | +19,6 [−104 ; +150] |
| coreNFW | −22,2 [−305 ; +194] | +96,5 [−18 ; +211] | +72,5 [−92 ; +230] | +68,8 [−92 ; +224] | +92,8 [−19 ; +207] |
| NFW | +11,0 [−232 ; +277] | +135,5 [−30 ; +366] | +58,5 [−152 ; +315] | +41,2 [−170 ; +293] | +118,2 [−39 ; +349] |

- Sans les 5 extrêmes, aucun halo ne bat μ₂D avec un intervalle sous 0, et NFW et coreNFW passent derrière.
- L'avance des halos vient surtout de quelques galaxies de faible masse, dominées par la matière noire, où un cœur aide. Pour SIDM, F571-8, D631-7 et UGC 731 portent à elles trois −167,1 des −186,1.
- Exception : sur les 53 galaxies les plus propres (sans les 5 extrêmes, avec i < 80°), DC14 garde un intervalle sous 0, à −151,7. Les 4 autres galaxies très inclinées favorisent μ₂D.

**E. Contrôles à (σ, τ) commun**, pour DC14 et core-Einasto (pas pour SIDM, dont l'évidence de Laplace ne vaut rien).

| (σ, τ) imposé à tous | DC14 face à μ₂D | core-Einasto face à μ₂D |
| :--- | :-: | :-: |
| Celui de μ₂D (τ = 0,042) | −293,3 [−570 ; −77] | −124,4 [−405 ; +91] |
| Celui de DC14 (τ = 0,023) | −618,8 [−1 093 ; −253] | −354,3 [−825 ; −10] |

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| V1 | SIDM face à μ₂D dans [−300 ; +20] | −186,1 par échantillonnage d'importance (+189 par Laplace, invalide) | ✓ |
| V2 | L'intervalle de SIDM contient 0 | [−471 ; +64] | ✓ |
| V3 | core-Einasto dans [−350 ; −50], avec un intervalle sous 0 | −123,5 ; [−396 ; +98] | ✗ |
| V4 | Sans les 5 extrêmes, l'intervalle de DC14 contient 0 | [−251 ; +64] | ✓ |
| V5 | Sans F571-8, DC14 garde un intervalle sous 0 | [−451 ; −28] | ✓ |
| V6 | a₀ de μ₂D à moins de 10 %, Δ à moins de 10 | +3,7 % ; −1,7 | ✓ |
| V7 | Raccord au maximum pour les 62, moins de 5 % d'évaluations sans raccord | 62 ; 13 % | ✗ |
| V8 | core-Einasto : moins de 2 % d'écart, au moins 9 signes sur 10 | 0,09 % ; 10 sur 10 | ✓ |

**Paris de Gemini.**

- SIDM : il prédisait −240, dans [−440 ; −60]. Résultat : −186,1, c'est juste.
- core-Einasto : il prédisait −170, dans [−340 ; −20]. Résultat : −123,5, c'est juste.
- Sa règle : les intervalles de SIDM et de core-Einasto coupent tous deux 0. Son hybride passe de 14 à 16 %.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** SIDM et core-Einasto font jeu égal avec McGaugh : leurs intervalles contiennent 0. Sans les 5 extrêmes, l'intervalle de DC14 face à McGaugh contient 0 lui aussi ([−244 ; +67]). La règle vers l'hybride s'applique : l'hybride passe de 12 à 15 % et la particule de 78 à 75 %. Les trous noirs primordiaux et MOND seul restent à 5 % chacun.
- **Réserve.** Cette mise à jour repose sur l'évidence de SIDM par échantillonnage d'importance, incertaine pour 13 galaxies. Si un calcul plus précis donnait à SIDM un intervalle entièrement sous 0, la règle vers l'hybride ne s'appliquerait plus, et rien ne bougerait. La règle vers la particule, elle, est exclue de toute façon : l'intervalle de DC14 sans les 5 extrêmes contient 0.

**Score cumulé :** 22 prédictions justes sur 33 (tour 5 : 6 sur 8).

**Ce que je retiens.**

- Sur ces 62 courbes de rotation, l'avantage des halos de matière noire tient à quelques galaxies de faible masse, où les profils à cœur (DC14, SIDM, core-Einasto) gagnent beaucoup. Sur les autres, les lois de type MOND font jeu égal, et même mieux que NFW et coreNFW.
- DC14 reste le seul profil qui garde un intervalle sous 0 sur les 53 galaxies les plus propres.
- Pour la VCG, l'argument « galaxies » redevient défendable : seul DC14 bat nettement μ₂D, pas les autres profils ΛCDM à cœur.

