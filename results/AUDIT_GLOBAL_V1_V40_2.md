# Audit global V1 → V40.2 + statut V41

Calculs assistés par IA, non relus par des pairs. Rapport généré par `scripts/audit_all_v1_v40_2.py` ; données brutes dans `results/audit_global_v1_v40_2.json`.

- Commit audité : `f274593f2bba7ca29709d558ae3df4c460935966` (branche `main`).
- Étapes exécutées : 7 ; réussies : 7 ; en échec : 0.
- `pytest` : {'passed': 38}.

## 0. Inventaire vérifié

| Élément | Présent |
| :--- | :--- |
| `archive/v11.1` | oui |
| `archive/v11.1/TAG_LEGACY_COMMIT.md` | oui |
| `data/sparc` | oui |
| `CORPUS_INTEGRAL_V1_V40_2.md` | oui |
| `HISTORY_V1_V40_2.md` | oui |
| `constants.yaml` | oui |
| `vcg_suite_v40_2.py` | oui |
| `scripts/08_sparc_sigma0_sio_v40_2.py` | oui |
| `scripts/09_sparc_ml_gradient_v40_3.py` | oui |
| `run_all.py` | oui |
| `docs/PROTOCOL_INDEPENDENT_V41.md` | oui |
| `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` | oui |
| `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` | oui |
| `notes/DEDUPLICATION_LOG.md` | oui |

- PDF dans `notes/` : 111, empreintes SHA-256 distinctes : 111, doublons : 0.
- Fichiers `*_rotmod.dat` dans `data/sparc/` : 175 (SPARC complet : 175 galaxies ; 145 retenues après coupes, 2 696 points).
- Tag `v11.1-legacy` : **absent de GitHub** (proxy HTTP 403) ; hash cible conservé dans `archive/v11.1/TAG_LEGACY_COMMIT.md`. Non tenté ici.

## (i) Contrôles numériques exécutés

| Étape | Commande | Code | Durée (s) | SHA-256 de la sortie |
| :--- | :--- | :-: | -: | :--- |
| vcg_suite_v40_2 | `vcg_suite_v40_2.py` | 0 | 1.5 | `d4cdfcd8dae929ec…` |
| audit SPARC Σ₀/S_io (V40.2) | `scripts/08_sparc_sigma0_sio_v40_2.py` | 0 | 2.4 | `d1bb8442f4b2934e…` |
| audit M/L (V40.3) | `scripts/09_sparc_ml_gradient_v40_3.py` | 0 | 49.8 | `b403bb2598d5608f…` |
| vérif. V38.3 | `scripts/08_verification_v38_3.py` | 0 | 0.1 | `24893de34d5f6de7…` |
| vérif. V40.2 | `scripts/09_verification_v40_2.py` | 0 | 0.1 | `7acc9b8b1c0428b0…` |
| run_all | `run_all.py` | 0 | 168.3 | `b0bf4c6122b70769…` |
| pytest | `-m pytest -v --tb=short -p no:cacheprovider` | 0 | 46.1 | `a82a6a530249ac89…` |

Périmètre numérique (lu dans les JSON régénérés) :

- **SPARC V40.2 réel** : 145 galaxies, 2696 points (a₀ = 0,77e-10).
  - Σ₀ `all_galaxies` / `all_points` : N = 145, pente +0.031 ± 0.026 dex/dex (+1.1σ vs μ₂D, +4.2σ vs ΛCDM).
  - Σ₀ `all_galaxies` / `deep_gbar_lt_3e-11` : N = 125, pente +0.026 ± 0.028 dex/dex (+0.8σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.70` / `all_points` : N = 30, pente +0.103 ± 0.062 dex/dex (+1.6σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.70` / `deep_gbar_lt_3e-11` : N = 30, pente +0.107 ± 0.062 dex/dex (+1.7σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.75` / `all_points` : N = 26, pente +0.021 ± 0.078 dex/dex (+0.2σ vs μ₂D, +1.9σ vs ΛCDM).
  - Σ₀ `gas_gt_0.75` / `deep_gbar_lt_3e-11` : N = 26, pente +0.021 ± 0.077 dex/dex (+0.2σ vs μ₂D, +1.9σ vs ΛCDM).
  - Σ₀ `precise_distance_TRGB_Cepheid` / `all_points` : N = 37, pente +0.109 ± 0.042 dex/dex (+2.5σ vs μ₂D, +4.4σ vs ΛCDM).
  - Σ₀ `precise_distance_TRGB_Cepheid` / `deep_gbar_lt_3e-11` : N = 32, pente +0.089 ± 0.037 dex/dex (+2.3σ vs μ₂D, +4.5σ vs ΛCDM).
- **V40.3 (gradient M/L)** : 145 galaxies, 2696 points ; sélection C corrigée `max`.
  - M1 : RMS 0.1327 dex ; pente Σ₀ globale +0.031 ± 0.026 ; TRGB/Cépheides +0.109 ± 0.041 (N = 37).
  - M2a : RMS 0.1343 dex ; pente Σ₀ globale -0.029 ± 0.023 ; TRGB/Cépheides +0.047 ± 0.040 (N = 37).
  - M2b : RMS 0.1355 dex ; pente Σ₀ globale -0.014 ± 0.024 ; TRGB/Cépheides +0.069 ± 0.041 (N = 37).
  - M3 : RMS 0.0852 dex ; pente Σ₀ globale +0.039 ± 0.017 ; TRGB/Cépheides +0.089 ± 0.028 (N = 37).
- Contrôle V41 M1 / MOND_MLS_1.20 : 62 galaxies, 1543 points, biais +0.009 ± 0.013, RMS 0.128.
- Contrôle V41 M1 / MOND_simple_1.20 : 62 galaxies, 1543 points, biais +0.004 ± 0.014, RMS 0.127.
- Contrôle V41 M1 / McGaugh_1.062 : 62 galaxies, 1543 points, biais +0.028 ± 0.014, RMS 0.131.
- Contrôle V41 M1 / mu2D_0.77 : 62 galaxies, 1543 points, biais +0.026 ± 0.014, RMS 0.130.
- Contrôle V41 M2a / MOND_MLS_1.20 : 62 galaxies, 1543 points, biais -0.016 ± 0.014, RMS 0.133.
- Contrôle V41 M2a / MOND_simple_1.20 : 62 galaxies, 1543 points, biais -0.021 ± 0.015, RMS 0.135.
- Contrôle V41 M2a / McGaugh_1.062 : 62 galaxies, 1543 points, biais +0.004 ± 0.015, RMS 0.132.
- Contrôle V41 M2a / mu2D_0.77 : 62 galaxies, 1543 points, biais +0.001 ± 0.015, RMS 0.132.

Réserves :
- La pente Σ₀ de `mu2d_sparc.py` est un estimateur grossier (Υ★ fixes) ; ce n'est pas le test à 4,7σ.
- Le contrôle SPARC V41 (62 galaxies, 1 543 points) est lu depuis `results/v41_independent_results.json`, non relancé.

## (ii) Rétractations et errata archivés

Synthèse factuelle ; les fiches complètes restent dans `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `HISTORY_V1_V40_2.md` (non réécrits).

| Élément | Correction | Statut de vérification |
| :--- | :--- | :--- |
| Q₂ en ξ⁻⁷ (V30.0) | Remplacé par ξ⁻³ | Recalculé (`vcg_checks.py`, bloc B2) |
| Facteur 1/6 de Q₂ (V38.0) | Facteur 1/15 | Recalculé (B2, scripts 08/09) |
| Branche B (3,1–4,1 kau) | Exclue (Cassini) | Recalculé (B2) ; Gaia DR4 : analyse préliminaire non relue |
| a₀ = 0,875e-10 | a₀ = 0,77e-10 m/s² (SPARC) ; accord 1,4 % avec cH_Λ/(2π) retiré | Ajustement recalculé (B5) |
| Quench en 9 Myr | Suspendu ; ≈ 2 Gyr | Non recalculé |
| ln B de V35.2 | Retiré (aucune vraisemblance) | Sans objet |
| Sélection C (V40.3) | `min` → `max` (erratum 18/12/2026) | Corrigé et testé (`tests/test_vcg_v40_3.py`) |
| Notes V38.1 et V38.3 | Absentes du dépôt | Résultats 300–302 et 307–310 **non vérifiés** |

## (iii) 10 no-go théoriques

Catalogue d'obstructions (pas une preuve formelle). Seul le ratio du n° 10 est recalculé par le code ; les neuf autres sont rapportés par les notes V38.4 → V40.1, **non recalculés**.

| N° | Classe | Obstruction rapportée | Vérification ici |
| :-: | :--- | :--- | :--- |
| 1 | VCG expulsion (V38.4) | R_pol = 0,21 | non recalculé |
| 2 | VCG-SF une métrique (V38.5) | double comptage +0,43 à +0,55 dex | non recalculé |
| 3 | VCG-SF disforme (V38.7) | GW170817 : |α₂| = 3,35e-6 | non recalculé |
| 4 | VCG-Uni / AeST-K(Q) (V38.8) | Ly-α : c_s² ≤ 3e-10 | non recalculé |
| 5 | Dipolaire BLT/BH (V39.0) | fantôme, instabilité UV | non recalculé |
| 6 | Verlinde / DEW (V39.1) | Saturne 8,4e6 × la borne | non recalculé |
| 7 | Inertie modifiée (V39.2) | déficit de lentillage 3,8× à 30 kpc | non recalculé |
| 8 | Couplage baryon–MN (V39.4) | σ/m ≥ 0,126 cm²/g | non recalculé |
| 9 | Horndeski c_T = c, Palatini (V40.0) | invariance conforme de Maxwell 4D | non recalculé |
| 10 | f(T), f(Q), bimétrique (V40.1) | |Q_FLRW|/|Q_gal| = 217 | **recalculé** (bloc B4, 217,0) |

Réserve Lyman-α : en φ = 0 la croissance est newtonienne, donc les bornes Ly-α dérivées en gravité newtonienne s'y appliquent. Points analytiques non recoupés : décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité, verrou A'.

## (iv) Blocage externe V41

Verdict mécanique du protocole gelé : **non concluant** pour LITTLE THINGS et THINGS, faute de profils baryoniques admissibles.

- Oh+2015 (VizieR J/AJ/149/180) : pas de Vgas(r) ni V★(r) ; seulement courbes totales/DM en unités normalisées et masses intégrées.
- de Blok+2008 (J/AJ/136/2648) : absent de VizieR (seul Walter+2008, sans courbes).
- Zenodo 21768240 : Vgas/Vdisk/Vbul uniquement pour SPARC.
- 24 galaxies exclues (18 LITTLE THINGS + 6 THINGS), motif `baryonic_tables_unavailable` (`results/EXCLUSIONS_LOG_V41.csv`).
- Contrôle SPARC (62 galaxies) exécuté ; aucun score sur données indépendantes.
- Test indépendant réel : nécessite une autre source et un amendement B écrit avant tout calcul.


Intégrité des fichiers gelés (SHA-256 avant / après l'audit) :

| Fichier | Inchangé |
| :--- | :-: |
| `docs/PROTOCOL_INDEPENDENT_V41.md` | oui |
| `results/EXCLUSIONS_LOG_V41.csv` | oui |
| `results/ZENODO_21768240_INSPECTION.md` | oui |
| `results/V41_INDEPENDENT_REPORT.md` | oui |
| `results/v41_independent_results.json` | oui |

## Exclusions et limites

- Scripts V41 10, 11, 12 non relancés (ils réécrivent des fichiers gelés).
- Tag `v11.1-legacy` non poussé.
- Les prévisions SNR/Euclid/Gaia et les nombres des 9 premiers no-go restent « non recalculés ».
