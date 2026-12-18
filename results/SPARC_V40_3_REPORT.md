# Rapport SPARC V40.3 : gradient de M/L

*Calculs assistés par IA, non relus par des pairs.*

145 galaxies, 2696 points, a₀ = 0,77e-10 m/s². Bootstrap par galaxie : 2000 tirages, graine 20261218. SHA-256 des données : `ed3c8a9811a248c3c95d2a5b9b3250c131b20d2a7e8f78a40e1f54f8836c4164`. Modèles M1 (fixe), M2a (gradient Σ₀), M2b (gradient T), M3 (ajusté, priors Li+18) : définitions dans l'en-tête de `scripts/09_sparc_ml_gradient_v40_3.py`.

## 1. Pentes Σ₀ (dex/dex)

σ vs μ₂D = écart à 0,000 (en erreurs bootstrap) ; σ vs ΛCDM = écart à −0,076 (global) ou −0,123 (gaz).

| Échantillon | Régime | Modèle | N | pente ± boot | σ vs μ₂D | σ vs ΛCDM |
|---|---|---|--:|--:|--:|--:|
| all_galaxies | all_points | M1 | 145 | +0.031 ± 0.026 | +1.2 | +4.2 |
| all_galaxies | all_points | M2a | 145 | -0.029 ± 0.023 | -1.3 | +2.0 |
| all_galaxies | all_points | M2b | 145 | -0.014 ± 0.024 | -0.6 | +2.6 |
| all_galaxies | all_points | M3 | 145 | +0.039 ± 0.017 | +2.3 | +6.7 |
| all_galaxies | deep | M1 | 125 | +0.026 ± 0.028 | +0.9 | +3.7 |
| all_galaxies | deep | M2a | 124 | -0.026 ± 0.025 | -1.0 | +2.0 |
| all_galaxies | deep | M2b | 124 | -0.013 ± 0.026 | -0.5 | +2.4 |
| all_galaxies | deep | M3 | 127 | +0.030 ± 0.018 | +1.7 | +5.9 |
| precise_distance_TRGB_Cepheid | all_points | M1 | 37 | +0.109 ± 0.041 | +2.7 | +4.5 |
| precise_distance_TRGB_Cepheid | all_points | M2a | 37 | +0.047 ± 0.040 | +1.2 | +3.1 |
| precise_distance_TRGB_Cepheid | all_points | M2b | 37 | +0.069 ± 0.041 | +1.7 | +3.5 |
| precise_distance_TRGB_Cepheid | all_points | M3 | 37 | +0.089 ± 0.028 | +3.2 | +5.9 |
| precise_distance_TRGB_Cepheid | deep | M1 | 32 | +0.089 ± 0.038 | +2.3 | +4.3 |
| precise_distance_TRGB_Cepheid | deep | M2a | 32 | +0.033 ± 0.036 | +0.9 | +3.1 |
| precise_distance_TRGB_Cepheid | deep | M2b | 32 | +0.057 ± 0.036 | +1.6 | +3.7 |
| precise_distance_TRGB_Cepheid | deep | M3 | 33 | +0.067 ± 0.021 | +3.2 | +6.9 |
| gas_gt_0.70 | all_points | M1 | 30 | +0.103 ± 0.060 | +1.7 | +3.8 |
| gas_gt_0.70 | all_points | M2a | 32 | +0.033 ± 0.063 | +0.5 | +2.5 |
| gas_gt_0.70 | all_points | M2b | 45 | +0.111 ± 0.050 | +2.2 | +4.7 |
| gas_gt_0.70 | all_points | M3 | 34 | +0.067 ± 0.043 | +1.6 | +4.4 |
| gas_gt_0.70 | deep | M1 | 30 | +0.107 ± 0.060 | +1.8 | +3.8 |
| gas_gt_0.70 | deep | M2a | 32 | +0.033 ± 0.065 | +0.5 | +2.4 |
| gas_gt_0.70 | deep | M2b | 44 | +0.115 ± 0.050 | +2.3 | +4.8 |
| gas_gt_0.70 | deep | M3 | 33 | +0.070 ± 0.041 | +1.7 | +4.7 |
| gas_gt_0.75 | all_points | M1 | 26 | +0.021 ± 0.077 | +0.3 | +1.9 |
| gas_gt_0.75 | all_points | M2a | 29 | +0.023 ± 0.065 | +0.3 | +2.3 |
| gas_gt_0.75 | all_points | M2b | 33 | +0.120 ± 0.056 | +2.1 | +4.3 |
| gas_gt_0.75 | all_points | M3 | 26 | +0.095 ± 0.041 | +2.3 | +5.4 |
| gas_gt_0.75 | deep | M1 | 26 | +0.021 ± 0.078 | +0.3 | +1.8 |
| gas_gt_0.75 | deep | M2a | 29 | +0.023 ± 0.065 | +0.3 | +2.2 |
| gas_gt_0.75 | deep | M2b | 33 | +0.121 ± 0.058 | +2.1 | +4.2 |
| gas_gt_0.75 | deep | M3 | 25 | +0.098 ± 0.041 | +2.4 | +5.4 |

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
| M1 | +0.109 ± 0.042 | +0.085 ± 0.051 | +0.091 ± 0.044 | +2.6 / +1.7 / +2.1 |
| M2a | +0.047 ± 0.039 | +0.036 ± 0.047 | +0.033 ± 0.040 | +1.2 / +0.8 / +0.8 |
| M2b | +0.069 ± 0.040 | +0.060 ± 0.052 | +0.056 ± 0.042 | +1.7 / +1.1 / +1.4 |
| M3 | +0.089 ± 0.027 | +0.061 ± 0.028 | +0.067 ± 0.026 | +3.3 / +2.2 / +2.5 |

## 4. Autopsie de la dispersion de S_io

Attendu : std = 0.047 (μ₂D + 4 % de bruit), 0.107 (ΛCDM AC+FB) ; pente 0,000 (μ₂D), −0,094 (ΛCDM).

| Modèle | Déf. | N | ⟨S_io⟩ | std total | σ_meas | σ_int ± err | pente Σ₀ ± boot | σ vs μ₂D | σ vs ΛCDM |
|---|---|--:|--:|--:|--:|--:|--:|--:|--:|
| M1 | A_all | 125 | -0.027 | 0.135 ± 0.012 | 0.062 | 0.120 ± 0.013 | +0.039 ± 0.026 | +1.5 | +5.1 |
| M1 | C_all | 83 | -0.036 | 0.153 ± 0.016 | 0.062 | 0.140 ± 0.017 | +0.082 ± 0.041 | +2.0 | +4.3 |
| M1 | C_no_bulge | 63 | -0.056 | 0.158 ± 0.020 | 0.065 | 0.144 ± 0.022 | +0.044 ± 0.046 | +1.0 | +3.0 |
| M1 | C_with_bulge | 20 | +0.030 | 0.118 ± 0.020 | 0.051 | 0.106 ± 0.024 | +0.161 ± 0.086 | +1.9 | +3.0 |
| M2a | A_all | 125 | -0.021 | 0.138 ± 0.011 | 0.062 | 0.123 ± 0.013 | +0.057 ± 0.024 | +2.4 | +6.3 |
| M2a | C_all | 83 | -0.029 | 0.159 ± 0.015 | 0.062 | 0.146 ± 0.016 | +0.102 ± 0.038 | +2.7 | +5.2 |
| M2a | C_no_bulge | 63 | -0.051 | 0.164 ± 0.019 | 0.065 | 0.150 ± 0.021 | +0.075 ± 0.043 | +1.8 | +3.9 |
| M2a | C_with_bulge | 20 | +0.040 | 0.119 ± 0.019 | 0.051 | 0.108 ± 0.022 | +0.156 ± 0.083 | +1.9 | +3.0 |
| M2b | A_all | 125 | -0.037 | 0.143 ± 0.012 | 0.062 | 0.129 ± 0.013 | +0.060 ± 0.025 | +2.4 | +6.2 |
| M2b | C_all | 83 | -0.048 | 0.164 ± 0.016 | 0.062 | 0.152 ± 0.017 | +0.111 ± 0.039 | +2.8 | +5.2 |
| M2b | C_no_bulge | 63 | -0.075 | 0.168 ± 0.020 | 0.065 | 0.154 ± 0.022 | +0.071 ± 0.044 | +1.6 | +3.7 |
| M2b | C_with_bulge | 20 | +0.038 | 0.118 ± 0.020 | 0.051 | 0.107 ± 0.023 | +0.163 ± 0.085 | +1.9 | +3.0 |
| M3 | A_all | 125 | -0.026 | 0.123 ± 0.011 | 0.062 | 0.106 ± 0.013 | +0.031 ± 0.023 | +1.3 | +5.4 |
| M3 | C_all | 83 | -0.034 | 0.140 ± 0.015 | 0.062 | 0.125 ± 0.016 | +0.059 ± 0.038 | +1.6 | +4.1 |
| M3 | C_no_bulge | 63 | -0.051 | 0.146 ± 0.018 | 0.065 | 0.130 ± 0.021 | +0.025 ± 0.047 | +0.5 | +2.5 |
| M3 | C_with_bulge | 20 | +0.022 | 0.103 ± 0.015 | 0.051 | 0.089 ± 0.021 | +0.093 ± 0.079 | +1.2 | +2.4 |

## 5. Notes de méthode

- **Erratum (18 décembre 2026)** : la sélection C imposait r_in ≥ min(1,0 R_d ; 2 kpc), ce qui laissait passer des points internes dans les petites galaxies. Elle impose désormais r_in ≥ max(1,0 R_d ; 2 kpc). Les tableaux S_io « C » ci-dessus utilisent la version corrigée.
- **Plancher d'erreur de M3** : l'ajustement par galaxie ajoute 5 % de V_obs en quadrature à errV (σ² = errV² + (0,05 V_obs)²). Ce plancher représente les erreurs systématiques non modélisées (distance, inclinaison, mouvements non circulaires) ; sans lui, les points à très petite errV dominent le χ² et poussent Υ vers les bornes. Il est conservé tel quel.

## 6. Conclusion

Lecture automatique des résultats (voir tableaux) :
- Pente TRGB/Céphéides (tous points) : M1 +0.109 ± 0.041 (+2.7σ vs μ₂D), M2a +0.047 ± 0.040 (+1.2σ vs μ₂D), M2b +0.069 ± 0.041 (+1.7σ vs μ₂D), M3 +0.089 ± 0.028 (+3.2σ vs μ₂D).
- L'excès tombe sous 2σ avec M2a, M2b ; il persiste avec les autres modèles. Plus faible écart : M2a.
- Régressions robustes (M1) : Theil-Sen +0.085 (+1.7σ), Huber +0.091 (+2.1σ) ; OLS sans les 5 galaxies les plus influentes : +0.020.
- S_io : std(A, M1) = 0.135 dont σ_meas = 0.062 et σ_int = 0.120 ; avec M3 et la sélection C : std = 0.140, σ_int = 0.125. Une dispersion intrinsèque encore bien supérieure à 0,047 dex signifie que ni μ₂D ni ΛCDM ne sont départagés par la dispersion.
- Toutes galaxies (tous points) : M1 +0.031 (+1.2σ vs μ₂D, +4.2σ vs ΛCDM), M2a -0.029 (-1.3σ vs μ₂D, +2.0σ vs ΛCDM), M2b -0.014 (-0.6σ vs μ₂D, +2.6σ vs ΛCDM), M3 +0.039 (+2.3σ vs μ₂D, +6.7σ vs ΛCDM). La pente change de signe selon le M/L supposé (Σ₀ et Υ* sont corrélés) : avec M2a/M2b elle est à au plus ~2,5σ à la fois de μ₂D et de ΛCDM, donc ce test à M/L non ajusté ne tranche pas.
- Pente S_io, sélection propre C : M1 +0.082 (+2.0σ vs μ₂D), M2a +0.102 (+2.7σ vs μ₂D), M2b +0.111 (+2.8σ vs μ₂D), M3 +0.059 (+1.6σ vs μ₂D) ; elle reste positive dans tous les modèles.
- Limites : distance et inclinaison non marginalisées, a₀ unique pour toutes les galaxies, Υ*(3,6 µm) seul, pas d'EFE. Ce n'est pas le test à 4,7σ de la note V40.2.

SHA-256 des résultats : `5fe773edfcabf55aba5f3543191b4157aef73963ecf279e1e90c54443516b112`.
