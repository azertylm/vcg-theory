# Amendement B (V41) — contrôle SPARC de H_B

*Calculs assistés par IA, non relus par des pairs.*

Protocole : [`docs/PROTOCOL_V41_AMENDMENT_B.md`](../docs/PROTOCOL_V41_AMENDMENT_B.md). Moteur : `scripts/11_run_v41_independent.py` (gelé, non modifié). Le contrôle SPARC n'est pas un test : il fixe σ_int et le RMS de référence de H_B.

62 galaxies, 1543 points (mêmes sélections que V41.1). Bootstrap : 2000 tirages, graine 20261218.

| Règle | biais H_B (dex) | RMS | σ_int (gelé) | Δ(−2 ln L) vs McGaugh | vs MOND simple | vs μ₂D(0,77) | pente Σ₀ |
|---|--:|--:|--:|--:|--:|--:|--:|
| M1 | +0.026 ± 0.014 | 0.130 | 0.121 | -9.3 | +81.1 | -9.8 (μ₂D − H_B) | -0.018 ± 0.028 |
| M2a | +0.002 ± 0.015 | 0.132 | 0.123 | +4.8 | -66.8 | +6.9 (μ₂D − H_B) | -0.081 ± 0.028 |

Cohérence avec V41.1 (mêmes quatre modèles d'origine, métriques ponctuelles) : écart maximal 0.0e+00.

Sous-test descriptif T1 (g_bar > y* a₀ = 2.72e-10 m/s²) : M1 : 194 points, résidus moyens H_B +0.014 / McGaugh +0.019 dex ; M2a : 220 points, résidus moyens H_B -0.043 / McGaugh -0.038 dex.

Écart attendu log₁₀(g_pred H_B / g_pred McGaugh) : +0.0016 à g_bar = 1e-11 m/s², +0.0011 à g_bar = 1e-10 m/s², +0.0009 à g_bar = 3e-10 m/s², +0.0090 à g_bar = 1e-09 m/s², +0.0081 à g_bar = 3e-09 m/s² : un jeu indépendant ne pourra pas départager H_B et McGaugh.

SHA-256 des résultats : `9743788fc0d0b9683e6233f224414753ea45bb9caadbc4a95b24f6510bbaf5df`.
