# Rapport SPARC V40.3 : gradient de M/L

*Calculs assistés par IA, non relus par des pairs.*

145 galaxies, 2696 points, a₀ = 0,77e-10 m/s². Bootstrap par galaxie : 2000 tirages, graine 20261218. SHA-256 des données : `ed3c8a9811a248c3c95d2a5b9b3250c131b20d2a7e8f78a40e1f54f8836c4164`. Modèles M1 (fixe), M2a (gradient Σ₀), M2b (gradient T), M3 (ajusté, priors Li+18) : définitions dans l'en-tête de `scripts/09_sparc_ml_gradient_v40_3.py`.

## 1. Pentes Σ₀ (dex/dex)

σ vs μ₂D = écart à 0,000 (en erreurs bootstrap) ; σ vs ΛCDM = écart à −0,076 (global) ou −0,123 (gaz).

| Échantillon | Régime | Modèle | N | pente ± boot | σ vs μ₂D | σ vs ΛCDM |
|---|---|---|--:|--:|--:|--:|
| all_galaxies | all_points | M1 | 145 | +0.031 ± 0.026 | +1.2 | +4.2 |
| all_galaxies | all_points | M2a | 145 | -0.029 ± 0.023 | -1.3 | +2.0 |
| all_galaxies | all_points | M2b | 145 | -0.014 ± 0.025 | -0.6 | +2.5 |
| all_galaxies | all_points | M3 | 145 | +0.039 ± 0.017 | +2.3 | +6.8 |
| all_galaxies | deep | M1 | 125 | +0.026 ± 0.028 | +0.9 | +3.7 |
| all_galaxies | deep | M2a | 124 | -0.026 ± 0.026 | -1.0 | +1.9 |
| all_galaxies | deep | M2b | 124 | -0.013 ± 0.026 | -0.5 | +2.4 |
| all_galaxies | deep | M3 | 127 | +0.030 ± 0.019 | +1.6 | +5.7 |
| precise_distance_TRGB_Cepheid | all_points | M1 | 37 | +0.109 ± 0.041 | +2.7 | +4.5 |
| precise_distance_TRGB_Cepheid | all_points | M2a | 37 | +0.047 ± 0.040 | +1.2 | +3.1 |
| precise_distance_TRGB_Cepheid | all_points | M2b | 37 | +0.069 ± 0.042 | +1.6 | +3.5 |
| precise_distance_TRGB_Cepheid | all_points | M3 | 37 | +0.089 ± 0.027 | +3.3 | +6.0 |
| precise_distance_TRGB_Cepheid | deep | M1 | 32 | +0.089 ± 0.038 | +2.3 | +4.3 |
| precise_distance_TRGB_Cepheid | deep | M2a | 32 | +0.033 ± 0.036 | +0.9 | +3.1 |
| precise_distance_TRGB_Cepheid | deep | M2b | 32 | +0.057 ± 0.037 | +1.6 | +3.6 |
| precise_distance_TRGB_Cepheid | deep | M3 | 33 | +0.067 ± 0.021 | +3.1 | +6.7 |
| gas_gt_0.70 | all_points | M1 | 30 | +0.103 ± 0.060 | +1.7 | +3.8 |
| gas_gt_0.70 | all_points | M2a | 32 | +0.033 ± 0.063 | +0.5 | +2.5 |
| gas_gt_0.70 | all_points | M2b | 45 | +0.111 ± 0.050 | +2.2 | +4.7 |
| gas_gt_0.70 | all_points | M3 | 34 | +0.067 ± 0.043 | +1.6 | +4.5 |
| gas_gt_0.70 | deep | M1 | 30 | +0.107 ± 0.060 | +1.8 | +3.8 |
| gas_gt_0.70 | deep | M2a | 32 | +0.033 ± 0.065 | +0.5 | +2.4 |
| gas_gt_0.70 | deep | M2b | 44 | +0.115 ± 0.049 | +2.3 | +4.8 |
| gas_gt_0.70 | deep | M3 | 33 | +0.070 ± 0.042 | +1.7 | +4.6 |
| gas_gt_0.75 | all_points | M1 | 26 | +0.021 ± 0.077 | +0.3 | +1.9 |
| gas_gt_0.75 | all_points | M2a | 29 | +0.023 ± 0.065 | +0.3 | +2.2 |
| gas_gt_0.75 | all_points | M2b | 33 | +0.120 ± 0.057 | +2.1 | +4.2 |
| gas_gt_0.75 | all_points | M3 | 26 | +0.095 ± 0.040 | +2.4 | +5.5 |
| gas_gt_0.75 | deep | M1 | 26 | +0.021 ± 0.078 | +0.3 | +1.8 |
| gas_gt_0.75 | deep | M2a | 29 | +0.023 ± 0.066 | +0.3 | +2.2 |
| gas_gt_0.75 | deep | M2b | 33 | +0.121 ± 0.058 | +2.1 | +4.2 |
| gas_gt_0.75 | deep | M3 | 25 | +0.098 ± 0.042 | +2.3 | +5.2 |

## 2. Stabilité en a₀ libre

| Modèle | a₀ libre (10⁻¹⁰) | Υ_d moyen | rms Δ_RAR (dex) | pente toutes (a₀ libre) | pente TRGB (a₀ libre) |
|---|--:|--:|--:|--:|--:|
| M1 | 0.831 | 0.500 | 0.133 | +0.034 | +0.111 |
| M2a | 0.724 | 0.525 | 0.134 | -0.032 | +0.045 |
| M2b | 0.843 | 0.456 | 0.136 | -0.011 | +0.071 |
| M3 | 0.782 | 0.525 | 0.085 | +0.039 | +0.090 |

M3 : corrélation de Spearman entre Υ_d ajusté et log₁₀Σ₀ : ρ = +0.28 (p = 0.00055, N = 145) ; 38 ajustements sur un bord de [0,25 ; 0,90].

## 3. Galaxies TRGB/Céphéides à fort levier (tous points)

### M1 (N = 37)

| Galaxie | log₁₀Σ₀ | f_gas | Q | contribution à la pente | ⟨Δ_RAR⟩ M1 | ⟨Δ_RAR⟩ ce modèle |
|---|--:|--:|--:|--:|--:|--:|
| CamB | 1.59 | 0.30 | 2 | +0.0297 | -0.489 | -0.489 |
| UGC08837 | 1.56 | 0.63 | 2 | +0.0180 | -0.297 | -0.297 |
| D564-8 | 1.37 | 0.70 | 2 | +0.0158 | -0.218 | -0.218 |
| NGC2841 | 3.11 | 0.12 | 1 | +0.0134 | +0.186 | +0.186 |
| NGC0055 | 1.27 | 0.47 | 2 | +0.0131 | -0.170 | -0.170 |

Pente sans ces 5 galaxies : +0.020.

### M2a (N = 37)

| Galaxie | log₁₀Σ₀ | f_gas | Q | contribution à la pente | ⟨Δ_RAR⟩ M1 | ⟨Δ_RAR⟩ ce modèle |
|---|--:|--:|--:|--:|--:|--:|
| CamB | 1.50 | 0.37 | 2 | +0.0251 | -0.489 | -0.440 |
| UGC08837 | 1.51 | 0.70 | 2 | +0.0131 | -0.297 | -0.251 |
| D564-8 | 1.33 | 0.77 | 2 | +0.0108 | -0.218 | -0.182 |
| NGC2841 | 3.21 | 0.10 | 1 | +0.0102 | +0.186 | +0.135 |
| NGC0055 | 1.20 | 0.56 | 2 | +0.0082 | -0.170 | -0.135 |

Pente sans ces 5 galaxies : -0.039.

### Régressions robustes (TRGB/Céphéides, tous points)

| Modèle | OLS ± boot | Theil-Sen ± boot | Huber ± boot | σ vs μ₂D (OLS / TS / Huber) |
|---|--:|--:|--:|--|
| M1 | +0.109 ± 0.042 | +0.085 ± 0.052 | +0.091 ± 0.044 | +2.6 / +1.6 / +2.1 |
| M2a | +0.047 ± 0.040 | +0.036 ± 0.047 | +0.033 ± 0.041 | +1.2 / +0.8 / +0.8 |
| M2b | +0.069 ± 0.041 | +0.060 ± 0.052 | +0.056 ± 0.043 | +1.7 / +1.2 / +1.3 |
| M3 | +0.089 ± 0.027 | +0.061 ± 0.028 | +0.067 ± 0.026 | +3.3 / +2.2 / +2.5 |

## 4. Autopsie de la dispersion de S_io

Attendu : std = 0.047 (μ₂D + 4 % de bruit), 0.107 (ΛCDM AC+FB) ; pente 0,000 (μ₂D), −0,094 (ΛCDM).

| Modèle | Déf. | N | ⟨S_io⟩ | std total | σ_meas | σ_int ± err | pente Σ₀ ± boot | σ vs μ₂D | σ vs ΛCDM |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| M1 | A_all | 125 | -0.027 | 0.135 ± 0.012 | 0.062 | 0.120 ± 0.013 | +0.039 ± 0.026 | +1.5 | +5.1 |
| M1 | C_all | 87 | -0.016 | 0.196 ± 0.020 | 0.070 | 0.183 ± 0.021 | +0.103 ± 0.041 | +2.5 | +4.8 |
| M1 | C_no_bulge | 65 | -0.035 | 0.207 ± 0.026 | 0.073 | 0.194 ± 0.028 | +0.069 ± 0.052 | +1.3 | +3.1 |
| M1 | C_with_bulge | 22 | +0.043 | 0.147 ± 0.022 | 0.061 | 0.134 ± 0.025 | +0.199 ± 0.062 | +3.2 | +4.7 |
| M2a | A_all | 125 | -0.021 | 0.138 ± 0.011 | 0.062 | 0.123 ± 0.013 | +0.057 ± 0.024 | +2.4 | +6.3 |
| M2a | C_all | 87 | -0.008 | 0.200 ± 0.020 | 0.070 | 0.187 ± 0.021 | +0.122 ± 0.039 | +3.1 | +5.5 |
| M2a | C_no_bulge | 65 | -0.029 | 0.213 ± 0.025 | 0.073 | 0.200 ± 0.027 | +0.100 ± 0.048 | +2.1 | +4.1 |
| M2a | C_with_bulge | 22 | +0.053 | 0.144 ± 0.020 | 0.061 | 0.131 ± 0.023 | +0.174 ± 0.057 | +3.0 | +4.7 |
| M2b | A_all | 125 | -0.037 | 0.143 ± 0.012 | 0.062 | 0.129 ± 0.013 | +0.060 ± 0.025 | +2.4 | +6.2 |
| M2b | C_all | 87 | -0.031 | 0.205 ± 0.020 | 0.070 | 0.192 ± 0.022 | +0.126 ± 0.040 | +3.2 | +5.6 |
| M2b | C_no_bulge | 65 | -0.058 | 0.215 ± 0.026 | 0.073 | 0.202 ± 0.028 | +0.090 ± 0.050 | +1.8 | +3.7 |
| M2b | C_with_bulge | 22 | +0.049 | 0.149 ± 0.021 | 0.061 | 0.136 ± 0.024 | +0.191 ± 0.063 | +3.0 | +4.5 |
| M3 | A_all | 125 | -0.026 | 0.123 ± 0.011 | 0.062 | 0.106 ± 0.013 | +0.031 ± 0.023 | +1.3 | +5.4 |
| M3 | C_all | 87 | -0.012 | 0.184 ± 0.020 | 0.070 | 0.170 ± 0.022 | +0.090 ± 0.042 | +2.1 | +4.4 |
| M3 | C_no_bulge | 65 | -0.027 | 0.202 ± 0.026 | 0.073 | 0.189 ± 0.028 | +0.066 ± 0.056 | +1.2 | +2.8 |
| M3 | C_with_bulge | 22 | +0.032 | 0.104 ± 0.012 | 0.061 | 0.085 ± 0.018 | +0.139 ± 0.035 | +4.0 | +6.7 |

## 5. Conclusion

Lecture automatique des résultats (voir tableaux) :
- Pente TRGB/Céphéides (tous points) : M1 +0.109 ± 0.041 (+2.7σ vs μ₂D), M2a +0.047 ± 0.040 (+1.2σ vs μ₂D), M2b +0.069 ± 0.042 (+1.6σ vs μ₂D), M3 +0.089 ± 0.027 (+3.3σ vs μ₂D).
- L'excès tombe sous 2σ avec M2a, M2b ; il persiste avec les autres modèles. Plus faible écart : M2a.
- Régressions robustes (M1) : Theil-Sen +0.085 (+1.6σ), Huber +0.091 (+2.1σ) ; OLS sans les 5 galaxies les plus influentes : +0.020.
- S_io : std(A, M1) = 0.135 dont σ_meas = 0.062 et σ_int = 0.120 ; avec M3 et la sélection C : std = 0.184, σ_int = 0.170. Une dispersion intrinsèque encore bien supérieure à 0,047 dex signifie que ni μ₂D ni ΛCDM ne sont départagés par la dispersion.
- Toutes galaxies (tous points) : M1 +0.031 (+1.2σ vs μ₂D, +4.2σ vs ΛCDM), M2a -0.029 (-1.3σ vs μ₂D, +2.0σ vs ΛCDM), M2b -0.014 (-0.6σ vs μ₂D, +2.5σ vs ΛCDM), M3 +0.039 (+2.3σ vs μ₂D, +6.8σ vs ΛCDM). La pente change de signe selon le M/L supposé (Σ₀ et Υ* sont corrélés) : avec M2a/M2b elle est à au plus ~2,5σ à la fois de μ₂D et de ΛCDM, donc ce test à M/L non ajusté ne tranche pas.
- Pente S_io, sélection propre C : M1 +0.103 (+2.5σ vs μ₂D), M2a +0.122 (+3.1σ vs μ₂D), M2b +0.126 (+3.2σ vs μ₂D), M3 +0.090 (+2.1σ vs μ₂D) ; elle reste positive dans tous les modèles.
- Limites : distance et inclinaison non marginalisées, a₀ unique pour toutes les galaxies, Υ*(3,6 µm) seul, pas d'EFE. Ce n'est pas le test à 4,7σ de la note V40.2.

SHA-256 des résultats : `cc5c071fd41349314802333bdf2b0163ca2e1d999355523a4fab84d2dc7d4b40`.
