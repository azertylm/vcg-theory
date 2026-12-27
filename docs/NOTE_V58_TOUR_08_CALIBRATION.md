# Note V58 — Tour 8 : calibration par simulations

[← V57](NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V59 →](NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md)

**En une phrase :** Quand μ₂D est vraie, elle gagne toujours en simulation ; les vraies données se comportent autrement.

*Sections 16 et 17 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 16. Tour 8 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 8, en réponse à Gemini. Les sections 1 à 15 restent figées.*

### Ce que Gemini apporte

- **La calibration.** Comparer Δ à 0 ne suffit pas : il faut situer chaque Δ observé dans la distribution des Δ simulés sous chaque hypothèse.
- **Le témoin « systématiques ».** Des courbes μ₂D avec des mouvements non circulaires et un gradient de M/L, aux amplitudes qu'il tire de Trachternach et al. (2008), Oh et al. (2015), Oman et al. (2019), Meidt et al. (2014) et Schombert, McGaugh et Lelli (2019). Je reprends ses formes telles quelles (ci-dessous). Je n'ai pas relu ces articles : les amplitudes sont les siennes.
- **Ses deux questions pièges.** Le poids des 14 galaxies à k < 1 dans le score de SIDM de Yang ; le double comptage du bruit dans le témoin « systématiques ». Il demande aussi le τ moyen de gNFW et de μ₂D sur les témoins purs.
- **Ses paris** (Δ = gNFW − μ₂D, τ libre sauf mention).
  - Témoins μ₂D purs, 62 galaxies : moyenne +195 dans [+165 ; +225] ; chaque tirage dans [+135 ; +255]. Sur les 53 propres : moyenne +165 dans [+135 ; +195].
  - Témoins « halo vrai », avec le bruit du halo : moyenne −520 dans [−750 ; −300].
  - Témoins « systématiques » : +10 dans [−140 ; +150] sur les 62 ; +45 dans [−65 ; +155] sur les 53 au τ de μ₂D.
- **Son compteur après le tour 7 :** particules 76 %, hybride 16 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle.** Le 5ᵉ centile et l'intervalle à 95 % sont pris sur les témoins.
  - Forte (81 / 11) : sur les 62 et les 53, à τ libre et au τ de μ₂D, les Δ observés de gNFW et de SIDM de Yang sont sous le 5ᵉ centile des témoins « systématiques », et dans l'intervalle à 95 % des témoins « halo vrai ».
  - Modérée (78 / 14) : sous le 5ᵉ centile sur les 62 (aux deux τ), mais dans les témoins « systématiques » sur les 53 au τ de μ₂D, ou hors des témoins « halo vrai ».
  - Hybride (73 / 19) : dans l'intervalle à 95 % des témoins « systématiques » sur les 62 et sur les 53 (au τ de μ₂D), et au-dessus du 95ᵉ centile des témoins « halo vrai ».
  - Sinon, rien ne bouge.

### Protocole du tour 8

1. **Trois familles de témoins,** construites comme au tour 7 (ajustement au maximum, puis bruit gaussien corrélé, k = 2 R_d) :
   - **μ₂D pur** (10 tirages) : vérité μ₂D, bruit de μ₂D (σ, τ = 0,0416).
   - **μ₂D + systématiques** (10 tirages) : vérité μ₂D calculée avec un gradient de M/L du disque, Υ(r) = Υ₀ 10^(g (r/R_d − 1,5)), g ~ N(−0,04 ; 0,03) borné à [−0,12 ; +0,04] ; puis des mouvements non circulaires ΔV = cos(2φ) A (r/r_p) e^(1 − r/r_p), avec φ ~ U(0, π), r_p ~ U(0,5 ; 1,5) R_d, log₁₀ A ~ N(log₁₀ A_med ; 0,25), A_med = max(4,5 km/s ; 0,05 V_max), A borné à min(25 km/s ; 0,25 V_max). Les modèles ajustés gardent un Υ constant. Le bruit de fond τ_base est réglé sur le premier tirage (deux corrections successives de τ_base²) pour que μ₂D y retrouve τ ≈ 0,042.
   - **Halo vrai** (6 tirages, faute de temps de calcul) : vérité SIDM de Yang à son maximum du tour 7, bruit de SIDM de Yang (σ, τ = 0,0254).
2. **Sur chaque témoin :** μ₂D (σ, τ, a₀ par maximum de vraisemblance, Laplace) ; gNFW (σ, τ par maximum de vraisemblance, échantillonnage emboîté) ; SIDM de Yang (σ, τ par maximum de vraisemblance, Laplace).
3. **Au τ de μ₂D :** pour gNFW, l'évidence est obtenue en repondérant les tirages de l'échantillonnage emboîté par le rapport des vraisemblances (même a priori) ; pour SIDM de Yang, par Laplace.
4. **Économie de calcul :** l'échantillonnage emboîté de gNFW passe à 150 points vivants. Pour comparer à méthode égale, je refais gNFW sur les vraies données de la même façon (150 points, repondération), et je vérifie la repondération contre le calcul direct du tour 6 (contrôle E). Pour SIDM, la comparaison se fait Laplace contre Laplace (écart de 0,5 % au tour 7).
5. **Centiles :** pour chaque famille, moyenne et écart-type des Δ simulés ; 5ᵉ centile = moyenne − 1,645 écart-type, intervalle à 95 % = moyenne ± 1,96 écart-type. Je donne aussi le rang du Δ observé parmi les tirages.
6. **Les questions pièges de Gemini.**
   - k < 1 : part des 14 galaxies dans le Δ de SIDM de Yang (tour 7) ; variante à k = 4 fixé (Laplace).
   - σ/m ajusté globalement : Laplace sur la grille 1, 3, 10 et 30 cm²/g.
   - Cored-DZ reste non implémenté : il demande les relations a(M★/M_h) et c(M★/M_h) d'un autre article, que je n'ai pas lues.
7. **Sous-ensembles :** les 62 galaxies et les 53 propres.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | Témoins μ₂D purs, 62, τ libre : moyenne de Δ dans [+170 ; +230] | 70 % |
| Z2 | Témoins μ₂D purs : le τ moyen de gNFW est au moins celui de μ₂D (gNFW ne comprime pas τ quand μ₂D est vrai) | 70 % |
| Z3 | Témoins « systématiques », 62, τ libre : moyenne de Δ au-dessus de +100 | 55 % |
| Z4 | Données, gNFW, 62, τ libre : Δ sous le 5ᵉ centile des témoins « systématiques » | 75 % |
| Z5 | Données, gNFW, 53, τ de μ₂D : Δ sous le 5ᵉ centile des témoins « systématiques » | 55 % |
| Z6 | Témoins « halo vrai », 62, τ libre : moyenne de Δ dans [−550 ; −150] | 60 % |
| Z7 | Les 14 galaxies à k < 1 portent moins de la moitié du Δ de SIDM de Yang (−331,0, 62, τ libre) | 60 % |
| Z8 | Sur la grille, la meilleure section efficace est d'au moins 10 cm²/g | 55 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** Le Δ observé de gNFW est sous le 5ᵉ centile des témoins « systématiques » sur les 62 et sur les 53, à τ libre et au τ de μ₂D. Alors la particule passe de 74 à 78 % et l'hybride de 16 à 12 %.
- **Vers l'hybride.** Sur les 53 au τ de μ₂D, le Δ observé de gNFW est dans l'intervalle à 95 % des témoins « systématiques », et au-dessus du 95ᵉ centile des témoins « halo vrai ». Alors l'hybride passe de 16 à 19 % et la particule de 74 à 71 %.
- **Sinon,** rien ne bouge.

## 17. Tour 8 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 16 restent figées, la section 16 depuis le commit 3f1177a (12 h 35).*

[`scripts/28_tour8_calibration_v44.py`](../scripts/28_tour8_calibration_v44.py) → [`results/tour8_calibration_v44.json`](../results/tour8_calibration_v44.json), environ 1 h 30 sur 2 cœurs, 1 674 échantillonnages emboîtés. Δ = −2 ln Z du modèle moins celui de μ₂D (négatif : le halo est devant).

**Contrôles de méthode.**

- La repondération au τ de μ₂D redonne le calcul direct du tour 6 : −5 610,7 contre −5 610,0 au total (1,2 au plus par galaxie).
- Avec 150 points vivants, gNFW donne −5 629,1 au total, contre −5 625,7 avec 300.
- Le bruit de fond du témoin « systématiques » est réglé à τ_base = 0,0420 ; μ₂D y retrouve τ = 0,0416, comme sur les vraies données. Les systématiques ne sont donc pas comptées en plus du bruit (seconde question de Gemini).

**A. gNFW face à μ₂D : les vraies données et les trois familles de témoins.**

| | 62, τ libre | 62, τ de μ₂D | 53, τ libre | 53, τ de μ₂D |
| :--- | :-: | :-: | :-: | :-: |
| Vraies données | −286,1 | −267,7 | −141,5 | −47,8 |
| μ₂D pur (10) | +231,6 ± 29,5 | +272,4 ± 45,9 | +185,1 ± 26,5 | +216,8 ± 39,5 |
| μ₂D + systématiques (10) | +209,2 ± 23,4 | +239,4 ± 38,4 | +150,5 ± 12,3 | +171,6 ± 23,4 |
| SIDM de Yang vrai (6) | −229,1 ± 22,4 | −243,0 ± 19,5 | −70,8 ± 26,4 | −63,6 ± 15,8 |

(moyenne ± écart-type des témoins)

- Sur les 20 témoins où μ₂D est vrai, avec ou sans systématiques, gNFW perd toujours : le Δ le plus bas vaut +123. Les vraies données sont sous tous les tirages, à environ 20 écarts-types sur les 62 et 9 sur les 53 au τ de μ₂D.
- Les systématiques injectées, aux amplitudes de Gemini, ne mangent qu'environ 20 points sur les 62 et 45 sur les 53 au τ de μ₂D. Elles sont très loin de combler l'écart de 200 à 500 points.
- Quand SIDM de Yang est vrai, le Δ ressemble à celui des données : −229 contre −286 sur les 62, et −64 contre −48 sur les 53 au τ de μ₂D. Sur les 62 à τ libre, les données vont même un peu au-delà des témoins halo (5ᵉ centile −266).

**B. Le τ de chaque modèle (deuxième question de Gemini).**

| τ moyen | μ₂D | gNFW | SIDM de Yang |
| :--- | :-: | :-: | :-: |
| μ₂D pur | 0,032 | 0,039 | 0,040 |
| μ₂D + systématiques | 0,039 | 0,043 | 0,044 |
| SIDM de Yang vrai | 0,037 | 0,017 | 0,014 |
| Vraies données | 0,042 | 0,025 | 0,025 |

- Quand μ₂D est vrai, gNFW ne comprime pas τ : son τ est plus haut que celui de μ₂D.
- Quand un halo est vrai, μ₂D gonfle τ et les halos le baissent : c'est exactement le motif des vraies données. L'écart de τ que je soupçonnais d'avantager les halos est donc ce qu'on attend si un halo est vrai.

**C. SIDM de Yang (Laplace contre Laplace).**

- Vraies données face à μ₂D : −302,3 (62, τ libre), −229,8 (62, τ de μ₂D), −145,5 (53, τ libre), −1,8 (53, τ de μ₂D). Les témoins μ₂D, avec ou sans systématiques, donnent tous au moins +180.
- Sur les 53 au τ de μ₂D, Laplace (−1,8) s'écarte beaucoup de l'échantillonnage emboîté du tour 7 (−59,3). Ce chiffre est donc peu sûr.
- **Première question de Gemini (k < 1).** Les 14 galaxies à k < 1 portent −27,2 des −331,0 du tour 7 sur les 62, et −41,6 des −162,8 sur les 53. Avec k = 4 fixé, Laplace donne −5 650,0, contre −5 645,2 : le score ne vient pas de la transition très douce.
- **Section efficace (Laplace, grille).** −5 570,2 à 1 cm²/g, −5 645,2 à 3, −5 669,7 à 10, −5 599,6 à 30. La meilleure valeur de la grille est 10 cm²/g.
- Cored-DZ n'est toujours pas implémenté.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Z1 | Témoins μ₂D purs, 62, τ libre : moyenne dans [+170 ; +230] | +231,6 | ✗ |
| Z2 | Témoins μ₂D purs : τ de gNFW au moins égal à celui de μ₂D | 0,039 contre 0,032 | ✓ |
| Z3 | Témoins « systématiques », 62 : moyenne au-dessus de +100 | +209,2 | ✓ |
| Z4 | Données, 62, τ libre : sous le 5ᵉ centile des témoins « systématiques » | −286,1 contre +170,7 | ✓ |
| Z5 | Données, 53, τ de μ₂D : sous le 5ᵉ centile des témoins « systématiques » | −47,8 contre +133,0 | ✓ |
| Z6 | Témoins « halo vrai », 62 : moyenne dans [−550 ; −150] | −229,1 | ✓ |
| Z7 | Les galaxies à k < 1 portent moins de la moitié du Δ de SIDM | −27,2 sur −331,0 | ✓ |
| Z8 | Meilleure section efficace d'au moins 10 cm²/g | 10 | ✓ |

**Paris de Gemini :** un juste sur six.

- Témoins μ₂D purs, 62 : +195 dans [+165 ; +225], résultat +231,6. Faux, de peu.
- Chaque tirage pur dans [+135 ; +255] : un tirage vaut +295. Faux.
- Témoins μ₂D purs, 53 : +165 dans [+135 ; +195], résultat +185,1. Juste.
- Témoins halo vrai, 62 : −520 dans [−750 ; −300], résultat −229,1. Faux.
- Témoins « systématiques », 62 : +10 dans [−140 ; +150], résultat +209,2. Faux.
- Témoins « systématiques », 53 au τ de μ₂D : +45 dans [−65 ; +155], résultat +171,6. Faux.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Les Δ observés de gNFW sont sous le 5ᵉ centile des témoins « systématiques » sur les 62 et les 53, aux deux τ : la règle vers la particule s'applique. La particule passe de 74 à 78 % et l'hybride de 16 à 12 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Aucune branche ne s'applique, donc rien ne bouge (76 / 16). Sa branche forte demande aussi que les données restent dans les témoins halo vrai, ce qui échoue deux fois : gNFW sur les 62 à τ libre va au-delà de ces témoins (−286 contre [−273 ; −185]), et SIDM sur les 53 au τ de μ₂D est au-dessus (−1,8, chiffre de Laplace peu sûr). Sa règle ne prévoyait pas le cas « hors des témoins μ₂D, et un peu au-delà des témoins halo ».

**Limites.** Les systématiques sont celles que Gemini a proposées : pas de gauchissement, pas de lissage par le faisceau, pas de correction de pression, pas d'erreur de distance au-delà des a priori. Il n'y a que 10, 10 et 6 témoins, et les centiles supposent une loi normale. Le seul halo simulé est SIDM de Yang.

**Score cumulé :** 35 prédictions justes sur 57 (tour 8 : 7 sur 8).

