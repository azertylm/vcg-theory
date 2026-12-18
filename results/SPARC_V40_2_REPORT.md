# Rapport SPARC V40.2 (mesure réelle)

*Calculs assistés par IA, non relus par des pairs. Rapports M/L fixes : estimateurs grossiers.*

Données : 145 galaxies, 2696 points (`data/sparc/`). Empreinte SHA-256 des données : `ed3c8a9811a248c3c95d2a5b9b3250c131b20d2a7e8f78a40e1f54f8836c4164`.
Bootstrap par galaxie : 2000 tirages, graine 20261218. a₀ = 0,77e-10 m/s² (stabilité testée à 0,7675e-10).

## Pente Σ₀ : dΔ_RAR / dlog₁₀Σ₀ (a₀ = 0,77)

| Échantillon | Régime | N | pente | err OLS | err boot | σ vs μ₂D | σ vs ΛCDM | pente (a₀=0,7675) |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| all_galaxies | all_points | 145 | +0.031 | 0.022 | 0.026 | +1.1 | +4.2 | +0.031 |
| all_galaxies | deep_gbar_lt_3e-11 | 125 | +0.026 | 0.024 | 0.028 | +0.8 | +3.7 | +0.026 |
| gas_gt_0.70 | all_points | 30 | +0.103 | 0.058 | 0.062 | +1.6 | +3.7 | +0.103 |
| gas_gt_0.70 | deep_gbar_lt_3e-11 | 30 | +0.107 | 0.059 | 0.062 | +1.7 | +3.7 | +0.107 |
| gas_gt_0.75 | all_points | 26 | +0.021 | 0.072 | 0.078 | +0.2 | +1.9 | +0.021 |
| gas_gt_0.75 | deep_gbar_lt_3e-11 | 26 | +0.021 | 0.072 | 0.077 | +0.2 | +1.9 | +0.021 |
| precise_distance_TRGB_Cepheid | all_points | 37 | +0.109 | 0.041 | 0.042 | +2.5 | +4.4 | +0.109 |
| precise_distance_TRGB_Cepheid | deep_gbar_lt_3e-11 | 32 | +0.089 | 0.038 | 0.037 | +2.3 | +4.5 | +0.089 |

Attendu : μ₂D +0,003 (global) / +0,002 (HI pur) ; ΛCDM AC+FB −0,076 (global) / −0,123 (HI pur).

## S_io (double-immunisé)

| Déf. | Échantillon | N | ⟨S_io⟩ ± err | std ± err | σ(std) vs 0,047 | σ(std) vs 0,107 | pente Σ₀ ± boot | σ vs μ₂D | σ vs ΛCDM |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| A | all_galaxies | 125 | -0.027 ± 0.012 | 0.135 ± 0.012 | +7.5 | +2.4 | +0.039 ± 0.026 | +1.4 | +5.2 |
| A | gas_gt_0.70 | 22 | -0.048 ± 0.039 | 0.187 ± 0.021 | +6.7 | +3.8 | +0.031 ± 0.091 | +0.3 | +1.4 |
| Aprime | all_galaxies | 115 | -0.027 ± 0.012 | 0.131 ± 0.008 | +10.6 | +3.0 | +0.036 ± 0.028 | +1.2 | +4.6 |
| Aprime | gas_gt_0.70 | 23 | -0.012 ± 0.038 | 0.184 ± 0.022 | +6.2 | +3.5 | +0.050 ± 0.096 | +0.5 | +1.5 |
| B | all_galaxies | 70 | -0.011 ± 0.017 | 0.143 ± 0.018 | +5.4 | +2.0 | +0.064 ± 0.056 | +1.1 | +2.8 |
| B | gas_gt_0.70 | 8 | -0.087 ± 0.074 | 0.215 ± 0.034 | +5.0 | +3.2 | +0.211 ± 0.161 | +1.3 | +1.9 |

Attendu pour la pente S_io : μ₂D +0,003 ; ΛCDM AC+FB −0,094. Définitions : voir l'en-tête du script.

## Contrôle R_d (piège des distances, Résultat 355)

| Échantillon | N | pente dΔ_RAR/dlog₁₀R_d (profond) | err boot |
|---|--:|--:|--:|
| all_galaxies | 125 | -0.011 | 0.036 |
| precise_distance_TRGB_Cepheid | 32 | -0.041 | 0.066 |

Empreinte SHA-256 des résultats : `41a8b73169e5f34c24468b16cf45699fb5017e35648dee8c972f7d9ce3ca5f2f`.
