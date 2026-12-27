# Note V57 — Tour 7 : SIDM de Yang et diversité des galaxies

[← V56](NOTE_V56_TOUR_06_GNFW.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V58 →](NOTE_V58_TOUR_08_CALIBRATION.md)

**En une phrase :** À bruit égal, aucun halo ne gagne nettement sur les 53 galaxies propres.

*Sections 14 et 15 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 14. Tour 7 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 7, en réponse à Gemini. Les sections 1 à 13 restent figées.*

### Ce que Gemini apporte

- **Le témoin synthétique (sa première question).** Mon test du tour 6 était un faux dilemme, et Gemini a raison. Une corrélation entre γ et la brillance de surface ne prouve pas la physique des halos : dans un monde régi par μ₂D, la forme de la matière noire fantôme dépend elle aussi de la brillance. Il faut donc ajuster gNFW sur des courbes simulées purement μ₂D, puis comparer les deux corrélations.
- **Le contrôle de τ manquant (sa seconde question).** DC14 et DC14 à X libre n'ont pas encore été évalués au (σ, τ) de μ₂D sur les 53 galaxies propres.
- **Yang (2024).** Gemini donne la structure du modèle, mais refuse d'en citer les constantes de mémoire. Je les ai lues dans les deux articles (ci-dessous). Une correction : sa formule de t_c,0 prend C = 0,75, la valeur de Yang et al. (2024), alors que Yang (2024) prend C ≈ 0,9.
- **Ses paris.**
  - Corrélation de Spearman entre la médiane a posteriori de γ et SBdisk, sur les 62 : +0,45 dans [+0,22 ; +0,68]. À V_max fixé (corrélation partielle) : +0,30 dans [+0,05 ; +0,55].
  - SIDM de Yang face à μ₂D : −210 dans [−460 ; +10] sur les 62 à τ libre ; −160 dans [−390 ; +40] sur les 62 au τ de μ₂D ; −25 dans [−130 ; +80] sur les 53 au τ de μ₂D.
- **Son compteur après le tour 6 :** particules 79 %, hybride 13 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle.**
  - Si SIDM de Yang bat μ₂D avec un intervalle sous 0, à τ libre et au (σ, τ) de μ₂D, sur les 62 et sur les 53 : particules 79 → 82 %, hybride 13 → 10 %.
  - Si l'intervalle de SIDM de Yang contient 0 au (σ, τ) de μ₂D sur les 53, et que le témoin μ₂D reproduit la corrélation observée à 2σ près : particules 79 → 76 %, hybride 13 → 16 %.
  - Sinon, rien ne bouge.

### Le modèle de Yang (2024), tel que je l'ai lu

Sources : Yang, Nadler, Yu et Zhong (2024, JCAP 02, 032, arXiv:2305.16176), éq. 2.1 à 2.3, 3.1 et 3.2 ; Yang (2024, PRD 110, 103044, arXiv:2405.03787), éq. 5, 8 à 10 et 15 à 17. Les constantes sont dans `data/literature/paris_v44.yaml` (bloc round7).

1. **Halo initial :** le NFW de ΛCDM (M₂₀₀, c₂₀₀), avec les a priori de NFW. Il donne ρ_s,0 et r_s,0.
2. **Baryons :** un profil de Hernquist (ρ_H, r_H), de masse 2π ρ_H r_H³. J'y mets les étoiles (disque et bulbe, avec Υ et la distance ajustés), pas le gaz. Le rayon vient du rayon de demi-masse, r_1/2 = (1 + √2) r_H, avec r_1/2 = 1,678 R_d pour le disque. Quand il y a un bulbe, je prends la moyenne pondérée par la masse, avec le rayon de demi-masse du bulbe lu sur sa courbe SPARC.
3. **Facteur de forme (éq. 8 et 10),** avec ρ̂_H = ρ_H/ρ_s,0, r̂_H = r_H/r_s,0, α = 1,6 et γ_Y = 20 :
   - r̂_eff = (1 + α ρ̂_H r̂_H³/2) / (1 + α ρ̂_H r̂_H²/2) ;
   - F_t = [1/r̂_eff + γ_Y ρ̂_H r̂_H³ / (r̂_eff (r̂_eff + r̂_H)²)]⁻¹ (1 + α ρ̂_H r̂_H²/2)^(−1/2).
4. **Temps d'effondrement (éq. 5) :** t_c,0 = (150/C) [1/((σ/m) ρ_s,0)] (4πG ρ_s,0 r_s,0²)^(−1/2), avec C = 0,9. Avec les baryons, t_c,b = F_t t_c,0. La section efficace vaut σ/m = 3 cm²/g pour toutes les galaxies, comme au tour 5.
5. **Âge :** le temps écoulé depuis la formation, t_L(z_f), avec z_f et t_L(z) des éq. 3.1 et 3.2 de Yang et al. (2024), en prenant M_vir égal à M₂₀₀.
6. **Phase :** τ = t_L(z_f)/t_c,b, figée à 1,1 au-delà, comme le prescrit l'article.
7. **Profil (« Contracted β4 », éq. 15 à 17) :** ρ = ρ_s / {[(r^k + r_c^k)^(1/k) / r_s] (1 + r/r_s)²}, avec ρ_s = ρ_s,0 g_ρ(τ), r_s = r_s,0 g_r(τ), r_c = r_s,0 g_c(τ) F_t² et k = 4 √F_t. Les fonctions g sont celles de l'éq. 2.3 de Yang et al. (2024). L'article ne réécrit pas le profil avec k : remplacer 4 par k est ma lecture de sa liste de trajectoires.
8. **Limite assumée :** je n'implémente pas le second modèle de l'article, « Cored-DZ », recommandé pour les galaxies massives où la contraction adiabatique compte. Ce tour teste donc Contracted β4 seul.
9. **Sensibilité, au maximum et hors verdicts :** C = 0,75, et σ/m = 1 et 10 cm²/g.

### Protocole du tour 7

1. **Cadre du tour 5 :** 62 galaxies, règle M1, bulbe séparé, noyau corrélé k = 2 R_d, σ et τ par maximum de vraisemblance pour chaque modèle. Les halos sont évalués par échantillonnage emboîté (réglages du tour 3) ; μ₂D garde Laplace (a₀ = 1,219 × 10⁻¹⁰ m/s², −2 ln Z = −5 342,95).
2. **A. Le contrôle de τ demandé par Gemini :** DC14 et DC14 à X libre, avec le (σ, τ) de μ₂D, sur les 62 galaxies.
3. **B. SIDM de Yang :** évidence avec son propre (σ, τ) (3 passes alternées), puis avec celui de μ₂D.
4. **C. Diversité.**
   - Pour chaque galaxie, je prends la médiane a posteriori de γ. Pour cela, je relance gNFW avec les graines et le (σ, τ) du tour 6, ce qui vérifie au passage que le calcul se reproduit.
   - Je calcule sa corrélation de Spearman avec SBdisk (brillance centrale du disque, table 1 de SPARC), puis la corrélation partielle à V_max fixé (V_max est la plus grande vitesse observée). Les intervalles viennent d'un bootstrap sur les galaxies (10 000 tirages).
   - À titre descriptif, je donne aussi les corrélations avec M★ et V_max, celle de X (DC14 à X libre) avec SBdisk, et celles des pentes prédites à 0,5 R_d, à leur maximum, par SIDM de Yang et par core-Einasto (Lazar 2020).
5. **D. Le témoin μ₂D (question de Gemini).**
   - Pour chaque galaxie, je pars de l'ajustement de μ₂D au maximum, et j'y ajoute un bruit gaussien de même covariance : erreurs de mesure, σ et τ de μ₂D, k = 2 R_d. Cela donne 62 courbes synthétiques.
   - Sur ces courbes, je refais la procédure des données : σ et τ de gNFW par maximum de vraisemblance, puis l'échantillonnage emboîté.
   - Il y a deux réalisations du bruit : la première décide, la seconde sert de contrôle.
   - Le témoin reproduit la corrélation observée si l'intervalle à 95 % de ρ_S(données) − ρ_S(témoin), par bootstrap apparié sur les galaxies, contient 0.
6. **Sous-ensembles :** les 62 galaxies et les 53 propres.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | Sur les 53, au (σ, τ) de μ₂D, l'intervalle de DC14 face à μ₂D reste sous 0 | 50 % |
| Y2 | Sur les 53, au (σ, τ) de μ₂D, DC14 à X libre fait au moins aussi bien que DC14 | 60 % |
| Y3 | Sur les 62, au (σ, τ) de μ₂D, DC14 et DC14 à X libre gardent tous deux un intervalle sous 0 | 85 % |
| Y4 | Sur les 62, à τ libre, l'intervalle de SIDM de Yang face à μ₂D contient 0 | 60 % |
| Y5 | Sur les 53, au (σ, τ) de μ₂D, l'intervalle de SIDM de Yang face à μ₂D contient 0 | 75 % |
| Y6 | Sur les 62, ρ_S(γ, SBdisk) est entre −0,30 et +0,20 | 60 % |
| Y7 | Le témoin μ₂D reproduit la corrélation observée | 60 % |
| Y8 | Dans le témoin, ρ_S(γ, SBdisk) est négative | 55 % |
| Y9 | La médiane des γ du témoin est plus basse que celle des données d'au moins 0,1 | 55 % |

Pourquoi je parie contre Gemini sur le témoin (Y6, Y8 et Y9) :

- Dans μ₂D, l'écart à Newton décroît comme une exponentielle quand g dépasse a₀. Au centre des galaxies brillantes, la matière noire fantôme est donc presque nulle : son profil est creux, et gNFW devrait y trouver un γ bas.
- Au centre d'une galaxie diffuse, en régime profond, g ≈ √(g_N a₀), avec g_N ∝ r au centre d'un disque exponentiel. La masse croît alors comme r^(5/2), et la densité fantôme comme r^(−1/2) : γ ≈ 0,5.
- J'attends donc, dans le témoin, des γ plus bas que dans les données, et une corrélation faible ou négative avec SBdisk, pas +0,45.

### Mes règles de mise à jour, fixées avant le calcul (avec le contrôle à τ commun)

- **Vers la particule.** SIDM de Yang bat μ₂D avec un intervalle sous 0, sur les 62 et sur les 53, à τ libre et au (σ, τ) de μ₂D. Alors la particule passe de 77 à 80 % et l'hybride de 13 à 10 %.
- **Vers l'hybride.** Au (σ, τ) de μ₂D, aucun halo (gNFW, DC14, DC14 à X libre, SIDM de Yang) ne bat μ₂D avec un intervalle sous 0 sur les 53, et le témoin μ₂D reproduit la corrélation observée. Alors l'hybride passe de 13 à 16 % et la particule de 77 à 74 %.
- **Sinon,** rien ne bouge.

## 15. Tour 7 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 14 restent figées, la section 14 depuis le commit ecdeb19 (11 h 30).*

[`scripts/27_tour7_yang_diversite_v44.py`](../scripts/27_tour7_yang_diversite_v44.py) → [`results/tour7_yang_diversite_v44.json`](../results/tour7_yang_diversite_v44.json), environ 30 min sur 2 cœurs. Δ est le −2 ln Z du halo moins celui de μ₂D (négatif : le halo est devant). Les halos sont évalués par échantillonnage emboîté (434 passages, aucun n'atteint la limite d'appels).

**A. Le contrôle de τ demandé par Gemini.**

| Face à μ₂D, au (σ, τ) de μ₂D | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| DC14 | −311,9 [−586 ; −99] | −68,7 [−163 ; +25] |
| DC14 à X libre | −320,8 [−602 ; −104] | −66,5 [−160 ; +26] |
| gNFW (tour 6, contrôle E) | −267,1 [−530 ; −68] | −47,6 [−129 ; +37] |
| SIDM de Yang | −296,1 [−572 ; −80] | −59,3 [−149 ; +33] |

- Sur les 62 galaxies, les quatre halos gardent un intervalle sous 0.
- Sur les 53 propres, aucun ne le garde : au τ de μ₂D, tous les intervalles contiennent 0. Gemini avait raison : sur les disques propres de SPARC, aucun halo n'a encore battu μ₂D indépendamment de τ.
- Au τ de μ₂D, X libre ne fait plus mieux que DC14 sur les 53 (+2,2). Sur les 62, il garde une petite avance (−8,9).

**B. SIDM de Yang (Contracted β4, σ/m = 3 cm²/g pour toutes les galaxies).**

| SIDM de Yang face à | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| μ₂D, τ de chaque modèle | −331,0 [−596 ; −105] | −162,8 [−277 ; −33] |
| μ₂D, τ de μ₂D | −296,1 [−572 ; −80] | −59,3 [−149 ; +33] |
| SIDM de Ren (tour 5, poids nul) | −144,9 [−345 ; +71] | −195,9 [−356 ; −39] |
| DC14 | +23,2 [−89 ; +137] | +20,1 [−54 ; +103] |

- Sans paramètre de forme par galaxie, et avec une section efficace fixée d'avance, SIDM de Yang fait jeu égal avec DC14. À τ libre, il bat μ₂D sur les 62 comme sur les 53. Il fait aussi mieux que le raccord de Ren (2019), nettement sur les 53.
- Son τ ajusté (0,025) est, comme celui des autres halos, bien plus bas que celui de μ₂D (0,042).
- Laplace donne −5 645,2, contre −5 674,0 par échantillonnage emboîté (0,5 % d'écart).
- Au maximum, la phase τ vaut 0,25 en médiane, et 9 galaxies sont dans la phase d'effondrement (τ figé à 1,1). Le facteur F_t vaut 0,21 en médiane : les étoiles accélèrent l'évolution et réduisent le cœur (r_c ≈ 0,11 R_d en médiane).
- Pour 14 galaxies, k < 1 : la transition du cœur devient très douce. Cela tient à ma lecture de l'article (remplacer 4 par k).
- Sensibilité au maximum, hors verdicts : σ/m = 10 cm²/g améliore −2 ln P de 20,7 ; σ/m = 1 cm²/g le dégrade de 88,1 ; C = 0,75 le dégrade de 6,4.

**C. Diversité.** La relance de gNFW reproduit le tour 6 à 0,43 près au plus par galaxie (les hyperparamètres sont arrondis à 6 chiffres).

| Spearman, 62 galaxies | Données | Témoin 1 | Témoin 2 |
| :--- | :-: | :-: | :-: |
| ρ_S(γ, SBdisk) | +0,21 [−0,04 ; +0,46] | +0,23 [−0,04 ; +0,47] | +0,22 [−0,05 ; +0,44] |
| à V_max fixé | −0,04 [−0,30 ; +0,25] | −0,01 [−0,27 ; +0,28] | −0,03 [−0,34 ; +0,27] |
| médiane des γ | 0,73 | 0,87 | 0,80 |

- Données moins témoin 1 : −0,01 [−0,21 ; +0,19]. Le témoin μ₂D reproduit donc la corrélation observée, et le témoin 2 donne la même chose (−0,00 [−0,34 ; +0,34]).
- La corrélation avec SBdisk disparaît à V_max fixé, dans les données comme dans le témoin. γ suit surtout la masse : ρ_S(γ, M★) = +0,47 [+0,22 ; +0,67], ρ_S(γ, V_max) = +0,47.
- Galaxie par galaxie, les γ des données et du témoin 1 se ressemblent (ρ_S = +0,65 [+0,47 ; +0,77]).
- Gemini avait raison sur le piège : μ₂D produit la même corrélation. Et je m'étais trompé de sens : les γ du témoin ne sont pas plus bas que ceux des données, mais plus hauts (13 galaxies sous 0,5 dans le témoin 1, contre 21 dans les données). Les vraies galaxies ont donc un peu plus de cœurs que le monde μ₂D, mais ce constat n'était pas prévu, et je ne l'ai pas testé.
- Descriptif : la pente prédite par SIDM de Yang à 0,5 R_d suit SBdisk (+0,25 [+0,00 ; +0,48]), celle de core-Einasto non (−0,02). Pour X libre (moyenne a posteriori du tour 6) : +0,15 [−0,11 ; +0,39].

**D. Contrôle ajouté, non prévu : gNFW face à μ₂D sur le témoin.** Sur les courbes du témoin, j'ai aussi réajusté μ₂D (σ, τ et a₀ par maximum de vraisemblance), pour voir ce que donne la comparaison quand μ₂D est vrai.

| gNFW face à μ₂D | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| Témoin 1 | +205,1 [+137 ; +273] | +176,8 [+121 ; +233] |
| Témoin 2 | +191,8 [+123 ; +262] | +151,3 [+88 ; +218] |
| Vraies données, τ de chaque modèle | −282,7 [−524 ; −85] | −141,3 [−240 ; −37] |
| Vraies données, τ de μ₂D | −267,1 [−530 ; −68] | −47,6 [−129 ; +37] |

- Quand μ₂D est vrai et que le bruit suit notre modèle, l'évidence choisit bien μ₂D, de 151 à 205 : la souplesse de gNFW ne suffit pas à le faire gagner.
- Sur les vraies courbes, l'écart au témoin va de 199 à 488 en faveur de gNFW, selon l'échantillon et le τ. Les vraies données ne ressemblent donc pas à un monde μ₂D bruité comme le suppose notre modèle de bruit.
- Deux lectures restent possibles. Soit la loi μ₂D est fausse. Soit les courbes contiennent des structures que notre modèle de bruit ignore (mouvements non circulaires, gradients de M/L, erreurs de distance), et que les halos absorbent mieux. Ce contrôle ne tranche pas entre les deux.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Y1 | Sur les 53, au τ de μ₂D, l'intervalle de DC14 reste sous 0 | [−163 ; +25] | ✗ |
| Y2 | Sur les 53, au τ de μ₂D, X libre fait au moins aussi bien que DC14 | +2,2 | ✗ |
| Y3 | Sur les 62, au τ de μ₂D, DC14 et X libre gardent un intervalle sous 0 | [−586 ; −99] et [−602 ; −104] | ✓ |
| Y4 | Sur les 62, à τ libre, l'intervalle de SIDM de Yang contient 0 | [−596 ; −105] | ✗ |
| Y5 | Sur les 53, au τ de μ₂D, l'intervalle de SIDM de Yang contient 0 | [−149 ; +33] | ✓ |
| Y6 | Sur les 62, ρ_S(γ, SBdisk) entre −0,30 et +0,20 | +0,214 | ✗ |
| Y7 | Le témoin reproduit la corrélation observée | [−0,21 ; +0,19] | ✓ |
| Y8 | Dans le témoin, ρ_S(γ, SBdisk) est négative | +0,227 | ✗ |
| Y9 | La médiane des γ du témoin est plus basse d'au moins 0,1 | 0,87 contre 0,73 | ✗ |

**Paris de Gemini :** trois justes sur cinq.

- ρ_S(γ, SBdisk) sur les 62 : il prédisait +0,45, dans [+0,22 ; +0,68]. Résultat : +0,214, juste sous sa borne. C'est faux, de peu, comme mon Y6 (borne haute +0,20).
- À V_max fixé : il prédisait +0,30, dans [+0,05 ; +0,55]. Résultat : −0,04. C'est faux.
- SIDM de Yang sur les 62 à τ libre : il prédisait −210, dans [−460 ; +10]. Résultat : −331,0. C'est juste.
- Sur les 62, au τ de μ₂D : il prédisait −160, dans [−390 ; +40]. Résultat : −296,1. C'est juste.
- Sur les 53, au τ de μ₂D : il prédisait −25, dans [−130 ; +80]. Résultat : −59,3. C'est juste.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Au τ de μ₂D, aucun halo ne bat μ₂D avec un intervalle sous 0 sur les 53, et le témoin reproduit la corrélation : la règle vers l'hybride s'applique. L'hybride passe de 13 à 16 % et la particule de 77 à 74 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Sa branche « retour hybride » s'applique : particules 79 → 76 %, hybride 13 → 16 %.
- **Réserve.** Nos règles ignoraient le contrôle D, qui va dans l'autre sens. Si μ₂D était vrai, avec notre modèle de bruit, gNFW perdrait de 151 à 177 sur les 53 ; sur les vraies courbes, il gagne de 48 à 141. J'applique ma règle telle qu'écrite, mais au tour 8, mes règles compareront aussi chaque Δ à celui du témoin.

**Score cumulé :** 28 prédictions justes sur 49 (tour 7 : 3 sur 9).

