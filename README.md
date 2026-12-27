# Variable Khronometric Gravity (VCG) — V40.2

> **Navigation :** [Résumé canonique d'une page (FR)](SUMMARY_FR.md) · [Canonical One-Page Summary (EN)](SUMMARY_EN.md) · [Registre Amendement B — Protocole hors-SPARC pré-enregistré](docs/REGISTRE_AMENDEMENT_B.md)
>
> **Application interactive :** [VCG — L'Enquête en Clair (application web interactive, V37–V45)](https://azertylm.github.io/VCG-l-enqu-te/) — compagnon visuel et pédagogique (vulgarisation des tests, retraits et limites), strictement distinct des scripts d'audit Python/C reproductibles de ce dépôt. · [VCG — The Investigation Explained (interactive web app, V37–V45)](https://azertylm.github.io/VCG-l-enqu-te/) — visual and educational companion (overview of tests, retractions, and limits), strictly distinct from the reproducible Python/C audit scripts in this repository.

[![VCG Reproducibility CI](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml/badge.svg)](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-V40.2-1f4e79.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)]()

**Author:** Valentin Richaud (`contact@alphabette.fr` · GitHub: `@azertylm`)  
**Date:** December 18, 2026 (V38.3 core of December 16, 2026 + V40.2 extension)  
**Status:** exploratory research, not peer-reviewed; analytical and numerical work assisted by AI.

VCG (also *Gravitational Coherence Vacuum*, French *Vide à Cohérence Gravitationnelle*) asks whether one time field, the khronon, can act as cold dark matter on cosmic scales and as modified gravity inside quiet galaxies. An order field φ selects the phase:

- **Saddle 0 (φ = 0):** a dust that plays the role of cold dark matter in the early Universe, clusters and giant ellipticals.
- **Saddle 1 (φ = 1):** a polarised phase in quiet galaxies, with the closed law μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)), filtered over a coherence length ξ. This law is a closed-form interpolating function fitted to SPARC, not derived from first principles. An explicit action reproduces it and the repository's filtered field equation, but in a khronometric embedding μ₂D is **unstable where the filtered acceleration exceeds (2 + √3) a₀ ≈ 2.9 × 10⁻¹⁰ m/s²** ([Note V42](docs/NOTE_V42_ACTION_SELLE1.md)).

> **Document exploratoire : calculs assistés par IA, non relus par des pairs.**

## Navigation

- [`CORPUS_INTEGRAL_V1_V40_2.md`](CORPUS_INTEGRAL_V1_V40_2.md) : inventaire cliquable des PDF, chronologie V1 → V40.2 (362 résultats), errata, 10 no-go, mesures SPARC.
- [`HISTORY_V1_V40_2.md`](HISTORY_V1_V40_2.md) · [`docs/`](docs/SYNTHESE_V38.3_FR.md) · [`archive/notes_historiques/`](archive/notes_historiques/README.md) (111 PDF historiques, **à ne pas lire en entrée** ; [journal de dédoublonnage](archive/notes_historiques/DEDUPLICATION_LOG.md)) · [`notes/reflexions_v41/`](notes/reflexions_v41/README.md) (8 notes de réflexion théorique exploratoires, non relues par des pairs)
- [`docs/PREPRINT_VCG_SYNTHESIS.md`](docs/PREPRINT_VCG_SYNTHESIS.md) : ébauche du préprint unique (6 sections de la Note 8) · [`V41_SHA256SUMS.txt`](V41_SHA256SUMS.txt) : empreintes des fichiers gelés V41.
- [`docs/NOTE_V42_ACTION_SELLE1.md`](docs/NOTE_V42_ACTION_SELLE1.md) : action explicite du Selle 1, dictionnaire khronométrique corrigé, instabilité de μ₂D au-delà de (2 + √3) a₀, loi stable candidate (`scripts/13_action_selle1_v42.py`).
- [`docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md`](docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md) : matière noire et énergie noire fin 2026 (données publiées, sourcées), place de la VCG, couloir de c₂ resserré par la cosmologie (`scripts/15_dark_sector_v43.py`).
- [`docs/NOTE_V44_PARIS_CHIFFRES.md`](docs/NOTE_V44_PARIS_CHIFFRES.md) : paris chiffrés de Claude (avis, pas un résultat de la VCG), relus par Gemini ; prédictions horodatées puis calculs. Tour 2 (`scripts/18_tour2_dc14_v44.py`) : avec nuisances complètes, des halos ΛCDM avec rétroaction (DC14) l'emportent sur μ₂D sur les 62 galaxies du contrôle.
- [`data/sparc/`](data/sparc/) : données SPARC (175 fichiers `*_rotmod.dat` + table 1).
- [`results/SPARC_V40_2_REPORT.md`](results/SPARC_V40_2_REPORT.md) : rapport des mesures réelles.
- [`archive/v11.1/`](archive/v11.1/) : V11.1 (tag `v11.1-legacy`, voir [`TAG_LEGACY_COMMIT.md`](archive/v11.1/TAG_LEGACY_COMMIT.md)).

## Real SPARC results (V40.2)

<!-- SPARC-REAL:BEGIN (généré par scripts/make_docs_v40_2.py) -->

Mesure réelle sur `data/sparc/` (145 galaxies, 2696 points). Ajustement μ₂D : a₀ = 0,7675 × 10⁻¹⁰ m/s², dispersion 0,057 dex, Δ(−2 ln L) = +4,2 face à McGaugh (`scripts/07_audit_v38.py`).

| Pente Σ₀ (dex/dex), a₀ = 0,77 | N | pente ± err boot | σ vs μ₂D | σ vs ΛCDM AC+FB | a₀ = 0,7675 |
|---|--:|--:|--:|--:|--:|
| Toutes galaxies, tous points | 145 | +0.031 ± 0.026 | +1.1 | +4.2 | +0.031 |
| Toutes galaxies, profond g_bar < 3e-11 | 125 | +0.026 ± 0.028 | +0.8 | +3.7 | +0.026 |
| Gaz f_gas > 0,70, tous points | 30 | +0.103 ± 0.062 | +1.6 | +3.7 | +0.103 |
| Gaz f_gas > 0,70, profond g_bar < 3e-11 | 30 | +0.107 ± 0.062 | +1.7 | +3.7 | +0.107 |
| Gaz f_gas > 0,75, tous points | 26 | +0.021 ± 0.078 | +0.2 | +1.9 | +0.021 |
| Gaz f_gas > 0,75, profond g_bar < 3e-11 | 26 | +0.021 ± 0.077 | +0.2 | +1.9 | +0.021 |
| Distances TRGB / Céphéides, tous points | 37 | +0.109 ± 0.042 | +2.5 | +4.4 | +0.109 |
| Distances TRGB / Céphéides, profond g_bar < 3e-11 | 32 | +0.089 ± 0.037 | +2.3 | +4.5 | +0.089 |

| S_io | Échantillon | N | ⟨S_io⟩ | std(S_io) | pente Σ₀ ± boot | σ vs μ₂D (+0,003) | σ vs ΛCDM (−0,094) |
|---|---|--:|--:|--:|--:|--:|--:|
| Déf. A | all_galaxies | 125 | -0.027 ± 0.012 | 0.135 ± 0.012 | +0.039 ± 0.026 | +1.4 | +5.2 |
| Déf. A | gas_gt_0.70 | 22 | -0.048 ± 0.039 | 0.187 ± 0.021 | +0.031 ± 0.091 | +0.3 | +1.4 |
| Déf. B | all_galaxies | 70 | -0.011 ± 0.017 | 0.143 ± 0.018 | +0.064 ± 0.056 | +1.1 | +2.8 |
| Déf. B | gas_gt_0.70 | 8 | -0.087 ± 0.074 | 0.215 ± 0.034 | +0.211 ± 0.161 | +1.3 | +1.9 |

- Pente naïve dΔ_RAR/dlog R_d (régime profond) : -0.011 ± 0.036 (toutes, N=125) ; -0.041 ± 0.066 (distances TRGB/Céphéides, N=32).

Lecture honnête :
- Les pentes Σ₀ sont positives (+0,03 global, +0,10 en HI pur, +0,09 à +0,11 avec distances précises) : elles excluent la pente ΛCDM AC+FB à 3,7–4,5σ, mais celles à distances précises sont aussi à 2,3–2,5σ **au-dessus** de μ₂D (+0,003).
- La dispersion de S_io (0,13–0,21 dex) dépasse nettement les 0,047 dex attendus pour μ₂D et les 0,107 dex de ΛCDM : avec des rapports M/L fixes et sans ajustement des nuisances, cette dispersion ne départage pas les modèles.
- Les pentes S_io (+0,04 à +0,06) sont compatibles avec μ₂D à 1,1–1,4σ et écartées de ΛCDM à 2,8–5,2σ (échantillon complet).
- Estimateurs grossiers (Υ\* fixes 0,5/0,7, distances et inclinaisons non ajustées) : ce n'est pas le test à 4,7σ de la note V40.2.

Rapport complet : [`results/SPARC_V40_2_REPORT.md`](results/SPARC_V40_2_REPORT.md). Méthodes et définitions : en-tête de `scripts/08_sparc_sigma0_sio_v40_2.py`.

<!-- SPARC-REAL:END -->

## Méta-théorème des 3 axiomes et 10 no-go

Le dépôt parle d'un **catalogue** de classes d'actions fermées, pas d'une preuve formelle absolue. Seul le ratio du 10e no-go est recalculé ici : |Q_FLRW(0)| / |Q_gal(a₀)| = 217,0 (`scripts/09_verification_v40_2.py`). Les autres chiffres (par exemple |α₂| = 3,35e-6, soit 1 675 fois la borne GW170817, pour la classe VCG-SF disforme) viennent des notes et sont **non recalculés** ; table complète dans [`HISTORY_V1_V40_2.md`](HISTORY_V1_V40_2.md#3-les-10-classes-dactions-fermées-méta-théorème-des-axiomes-a-b-c).

## Tests observationnels 2027–2029 (état)

Aucune valeur de prédiction n'est affichée ici : les chiffres de prévision (ΛCDM, Euclid, Gaia DR4, SNR) viennent de notes non versées ou ne sont pas recalculés. Seules les mesures réelles ci-dessus sont reproduites par un script.

| Test | Ce qu'il discrimine | État |
| :--- | :--- | :--- |
| Pentes immunisées Σ₀ et S_io (SPARC, puis WALLABY / SKA) | μ₂D contre ΛCDM avec rétroaction | SPARC mesuré (estimateurs grossiers) ; WALLABY / SKA non disponibles |
| Lentillage faible à grand rayon (Euclid, KiDS) | déclin de 18 % de V_c entre 250 et 800 kpc | Test sur les spirales isolées de KiDS : 1,5σ, ni réfuté ni soutenu ([Note V44](docs/NOTE_V44_PARIS_CHIFFRES.md), section 27). **Abandonné au tour 26** : une fois la poussière conservée, aucune règle testée ne le donne (section 55) |
| Binaires larges, Gaia DR4 purgé par `nss_acceleration` | Branche A (newtonienne) contre fenêtre 8,3–14 kau | Non recalculé ; données DR4 requises |
| a₀(z) à z ≈ 1–2 (JWST, ERIS) | a₀ constant contre a₀ lié à H(z) | Hors dépôt ; voir `notes/reflexions_v41/` |

## a₀ et tailles d'échantillon

- **a₀ = 0,77 × 10⁻¹⁰ m/s²** est la valeur de la loi μ₂D (2D) ajustée sur SPARC (ajustement libre : 0,7675). Les autres valeurs ne sont pas interchangeables : 1,062 (McGaugh), 1,20 (MOND simple, aussi celle de l'archive V11.1). 0,875 est retirée.
- Son voisinage avec cH_Λ/(2π) (≈ 0,86 × 10⁻¹⁰, soit un écart de 11 %) est une coïncidence d'ordre de grandeur, pas une dérivation (`tests/test_conventions_v41.py`).
- **175 → 145 → 135 galaxies :** SPARC en compte 175 ; 145 passent les coupes (Q < 3, i ≥ 30°, erreur ≤ 10 %, ≥ 2 points ; 2 696 points). L'estimateur grossier de `mu2d_sparc.py` n'en garde que **135**, celles qui ont au moins 3 points avec g_bar < a₀ et un R_d > 0. Les mesures de `08_sparc_sigma0_sio_v40_2.py` utilisent les 145. Le chiffre « 139 » d'une note de travail ne correspond à aucun décompte du dépôt.

---

## Where it stands

| Topic | Result | Reading |
| :--- | :--- | :--- |
| Galaxy rotation curves (SPARC, 2,696 points) | a₀ = (0.77 ± 0.02) × 10⁻¹⁰ m/s²; Δ(−2 ln L) = +4.2 against McGaugh | Nearly as good, not better |
| Solar System | Q₂ ∝ ξ⁻³; ξ ≥ 5.2 kau (Cassini 2026, 2σ), ξ ≥ 8.3 kau (dark density at Saturn) | Branch A (ξ = 40 pc) passes |
| Wide binaries | Branch A: Newtonian. At ξ = 8.3 kau: +3% at 10 kau, +10 to +13% at 20 kau | Open test with Gaia DR4 |
| Phase flip φ: 0 → 1 | The dust has to leave the galaxy, which takes about 2 Gyr | No complete equation yet |
| Dark energy and dark matter ([Note V43](docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md)) | Background: Saddle 0 dust + Λ added by hand, so w = −1 (same status as ΛCDM against DESI). The polarisation energy is at most 4.4 × 10⁻⁶ ρ_Λc² on average. Transposed published bounds give c₂ ≲ 6.3 × 10⁻⁴ to 2.9 × 10⁻³; the canonical c₂ = 2 × 10⁻³ is excluded by the 7 combinations that include supernovae. **Recomputed with CLASS and 2026 data** ([Note V44](docs/NOTE_V44_PARIS_CHIFFRES.md), section 23): c₂ < 5.8 × 10⁻³ (95%), so 2 × 10⁻³ is allowed | VCG does not explain dark energy; c₂ > 0 is preferred at 2.8σ, driven by the CMB–DESI mismatch and not specific to VCG; it drops to 2.2σ when neutrino masses are free (Note V44, section 25) |
| Saddle 1 action ([Note V42](docs/NOTE_V42_ACTION_SELLE1.md)) | Explicit action, whose field equation is the one solved by script 07. In a khronometric embedding μ₂D is unstable above (2 + √3) a₀ (17% of SPARC points). A stable McGaugh-type law: Δ(−2 ln L) = +0.16 against McGaugh, ξ ≥ 5.1 kau (Cassini), ξ ≥ 8.2 kau (Saturn) | Law chosen on SPARC itself: not a test |

1 kau = 1,000 au. These numbers are recomputed by `scripts/07_audit_v38.py` (last two rows: `scripts/15_dark_sector_v43.py` and `scripts/13_action_selle1_v42.py`).

## Retracted claims

The notes of cycles V30–V37 contained errors that are now corrected:

- the ξ⁻⁷ law for the Solar System quadrupole, and with it "Branch B" (ξ = 3.1–4.1 kau), excluded by Cassini;
- a₀ = 0.875 × 10⁻¹⁰ m/s² and its 1.4% match with the de Sitter horizon;
- a phase flip completed in 9 Myr;
- Bayes factors against ΛCDM and MOND, for which no likelihood was shown.

The full list is in the [corrections register](docs/REGISTRE_CORRECTIONS_V30_V38.3.md) (French).

## Open problems

1. The action does not yet describe the flip itself, nor the expulsion of the dust.
2. A single-stream dust cannot pass through itself, as the Bullet Cluster requires. A complex scalar field is the proposed cure; it has not been simulated.
3. VCG notes predict an 18% decline of lensing velocities between 250 and 800 kpc. Against isolated KiDS spirals (Mistele et al. 2024) this is neither refuted nor supported: 1.5σ with a bounded two-halo term, 2.5σ without; a flat curve fits slightly better, and the test had no power to reach 3σ (Note V44, section 27). The original derivation is missing from the repository. **Dropped in round 26** (section 55): once the expelled dust is conserved, none of the six edge rules tested gives 18%.
4. The window ξ = 8.3–14 kau follows a mild excess in an early, unrefereed Gaia DR4 analysis (2.3σ), but conflicts with Palomar 14 at more than 4σ.
5. Keeping gravitational waves at the speed of light needs a fine-tuning of about 10⁻¹².
6. The V11.1 catalogue had closed neighbouring mechanisms (obstructions 1, 8 and 9). Why V38.3 would escape them remains to be shown, including the effect on S₈.
7. In a khronometric embedding, μ₂D is unstable where the filtered acceleration exceeds (2 + √3) a₀ (criterion of Flanagan 2023). The choice of a stable Saddle 1 law is open; it needs an independent test (V41 protocol, amendment B written beforehand). The khronon speed 0.0724 c used in R304/R306 does not follow from the Blas–Pujolàs–Sibiryakov formula.
8. VCG puts Λ in by hand: it does not explain dark energy (w = −1). Cosmologically it is the α = β = 0 corner of the khronon, where G_cos/G_N = 1/(1 + 3c₂/2); published CMB, lensing and supernova bounds, transposed, gave c₂ ≲ 6.3 × 10⁻⁴ to 2.9 × 10⁻³ ([Note V43](docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md)). A direct calculation with a modified CLASS ([patch](patches/README.md)), Planck PR4, CMB lensing and DESI DR2 supersedes them: c₂ < 5.8 × 10⁻³ at 95%, with (3.6 ± 1.3) × 10⁻³ preferred at 2.8σ ([Note V44](docs/NOTE_V44_PARIS_CHIFFRES.md), section 23). Hořava gravity predicts the same shift, so this is not evidence for VCG. With free neutrino masses the preference drops to 2.2σ (Δχ² ≈ 3), a phenomenological A_L does as well on Planck + ACT + SPT, and w₀wₐ wins by Δχ² ≈ 7 once supernovae are added (section 25). Dropping large-scale CMB polarisation leaves Δχ² ≈ 2.3 for c₂ > 0 with Planck PR4, and 0.6 with Planck + ACT + SPT (section 27).

---

## Quick start

```bash
git clone https://github.com/azertylm/vcg-theory.git
cd vcg-theory
pip install -r requirements.txt
python run_all.py
```

`run_all.py` takes about three minutes. It uses the local SPARC copy when present, otherwise downloads it and checks their fingerprints, runs both suites, writes the JSON summaries in `results/` and runs the tests. The tests check calculations, not the physical validity of the theory.

```bash
python vcg_suite_v40_2.py --sparc-dir data/sparc   # blocks B1-B6 (full V40.2 audit)
python scripts/08_sparc_sigma0_sio_v40_2.py        # Sigma_0, S_io, R_d on real SPARC; writes results/sparc_v40_2_real_audit.json
python scripts/09_sparc_ml_gradient_v40_3.py       # V40.3: M/L gradient test, writes results/sparc_v40_3_ml_audit.json
python scripts/make_docs_v40_2.py  # regenerate corpus and README tables
python scripts/13_action_selle1_v42.py  # Note V42: Saddle 1 action, stability, stable laws on SPARC (about 1 min)
python scripts/15_dark_sector_v43.py    # Note V43: c2 corridor, w = -1 against DESI, polarisation energy (under 10 s)
python scripts/16_lcdm_halos_sparc_v44.py   # Note V44: LambdaCDM haloes vs MOND-type laws on the 62 control galaxies (about 10 s)
python scripts/17_lambda_anthropique_v44.py # Note V44: Weinberg's anthropic Lambda, DESI scaling (a few s; needs colossus)
python scripts/18_tour2_dc14_v44.py         # Note V44 round 2: DC14 haloes, full nuisances, Laplace evidence; Q scanning (about 3 min)
# Note V44 rounds 11 and 12: cosmic khronon c2 with a modified CLASS, see patches/README.md (not in the audit)
python scripts/mu2d_sparc.py      # SPARC fit and Sigma_0 slope on data/sparc/ (no network needed)
python scripts/09_verification_v40_2.py
python scripts/vcg_checks.py      # V40.2 checks (Q2 with prefactor 1/15)
pytest -v                          # tests/test_vcg_v40_2.py
```

Do not run Python with `-I`: the scripts import their neighbours.

| Path | Content |
| :--- | :--- |
| [`constants.yaml`](constants.yaml) | Single source of constants (V38.3 core, section `v40_2` for the extension) |
| `scripts/07_audit_v38.py`, `08_verification_v38_3.py` | V38.3 field-equation audit and closed formulas |
| `scripts/09_verification_v40_2.py`, `scripts/vcg_checks.py` | V40.2 checks (Results 357, 359, 362): Upsilon_* bias, 10th obstruction ratio, Cassini law |
| `vcg_suite_v40_2.py` | V40.2 entry point: blocks B1–B6, `evaluate_sparc_directory()` |
| `scripts/08_sparc_sigma0_sio_v40_2.py` | Real SPARC audit: Σ₀ slopes, S_io (definitions A, A′, B), R_d control, bootstrap |
| `scripts/mu2d_sparc.py` | Direct mu_2D fit and Sigma_0 slope on the local SPARC copy |
| `scripts/06_sparc_fit.py` | Hierarchical SPARC fit (used by script 07) |
| `data/sparc/` | Verified SPARC copy (Rotmod_LTG, Table 1), 175 `*_rotmod.dat` files |
| `tests/`, `scripts/test_suite_v38.py` | Tests of the calculations (not of the theory) |
| `results/summary_v38.3.json`, `summary_v40.2.json`, `summary_v11.1.json` | Script outputs |
| [`HISTORY_V1_V40_2.md`](HISTORY_V1_V40_2.md) | Chronology V1 → V40.2, corrections register, table of the ten closed classes |
| [`archive/notes_historiques/`](archive/notes_historiques/README.md) | 111 historical PDF notes V1–V40.2 (not a reading entry point) |
| [`notes/reflexions_v41/`](notes/reflexions_v41/README.md) | 8 exploratory post-V41 theory notes |
| [`docs/PROTOCOL_V41_AMENDMENT_B.md`](docs/PROTOCOL_V41_AMENDMENT_B.md), `scripts/14_run_v41b.py` | V41 amendment B: frozen stable law H_B, SPARC control, decision rule (`V41B_SHA256SUMS.txt`) |
| [`docs/NOTE_V42_ACTION_SELLE1.md`](docs/NOTE_V42_ACTION_SELLE1.md), `scripts/13_action_selle1_v42.py` | Saddle 1 action, khronometric dictionary, stability, stable laws (`results/action_selle1_v42.json`) |
| [`docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md`](docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md), `scripts/15_dark_sector_v43.py`, [`data/literature/dark_sector_2026.yaml`](data/literature/dark_sector_2026.yaml) | Dark matter and dark energy in 2026, c₂ corridor, polarisation energy (`results/dark_sector_v43.json`); published values with their sources |
| [`docs/NOTE_V44_PARIS_CHIFFRES.md`](docs/NOTE_V44_PARIS_CHIFFRES.md), `scripts/16_lcdm_halos_sparc_v44.py`, `scripts/17_lambda_anthropique_v44.py`, `scripts/18_tour2_dc14_v44.py` | Claude's dated bets (an opinion, not a VCG result), reviewed by Gemini. Round 2, on the 62 control galaxies with distance, inclination and M/L nuisances for every model and Laplace evidence: feedback-modified ΛCDM haloes (DC14) beat μ₂D by 330 to 1,000 in −2 ln Z depending on the noise model. A round-3 audit (`scripts/19_tour3_audit_v44.py`) found that nested sampling agrees with the Laplace evidence to 0.6%, and with correlated radial residuals the gap is −331, 95% galaxy-bootstrap interval −579 to −97, 46 of 62 galaxies preferring DC14. Round 4 (`scripts/22_tour4_efe_corenfw_v44.py`) added a separate bulge M/L, a free a0 and the external field effect to the MOND-type laws: DC14 still leads μ₂D by 319 (interval −592 to −72), but NFW and coreNFW haloes are level with the MOND-type laws (intervals include 0), so the ΛCDM lead rests on the DC14 profile alone. Round 5 (`scripts/23_tour5_sidm_cein_v44.py`, `scripts/24_tour5_sidm_importance_v44.py`) added SIDM (Ren et al. 2019, solved with baryons) and the core-Einasto profile (Lazar et al. 2020): both are level with μ₂D (−186, interval −471 to +64; −124, interval −396 to +98). Without the 5 most extreme galaxies, no halo model beats μ₂D with an interval below 0, except DC14 on the 53 cleanest discs (−152, interval −266 to −33). Round 6 (`scripts/25_tour6_gnfw_dc14libre_v44.py`, nested sampling) shows that this is not specific to DC14: a generalised NFW halo with a free inner slope and ΛCDM priors also beats μ₂D (−283 on 62 galaxies, −141 on the 53 clean ones), although on the 53 the interval includes 0 when gNFW is given μ₂D's correlated-noise amplitude; and DC14 with X decoupled from M*/M_halo does at least as well as DC14 itself, so the MaGICC relation adds nothing to the fit. Round 7 (`scripts/27_tour7_yang_diversite_v44.py`) gives every halo model μ₂D's correlated-noise amplitude: all of them (gNFW, DC14, DC14 with X free, and the SIDM halo of Yang 2024 with one fixed cross-section and no per-galaxy shape freedom) still beat μ₂D on the 62 galaxies (−267 to −321, intervals below 0), but on the 53 clean discs every interval includes 0. The correlation between the fitted inner slope and disc surface brightness (+0.21) is reproduced by μ₂D mocks (+0.23), so it does not discriminate. In an added check, gNFW loses to μ₂D by 151 to 205 on μ₂D mocks, whereas it wins on the real curves: either μ₂D is wrong or the curves carry structure that the Gaussian noise model ignores. Round 8 (`scripts/28_tour8_calibration_v44.py`) calibrates this by simulation: on 20 mocks where μ₂D is true, 10 of them with non-circular motions and an M/L gradient at the amplitudes proposed by Gemini, gNFW always loses (Δ ≥ +123), while on 6 mocks where the SIDM halo of Yang is true Δ looks like the real data (−229 and −64 against −286 and −48). The systematics tested are limited (no warps, beam smearing or pressure support), so this does not exclude μ₂D. Round 9 (`scripts/29_tour9_systematiques_dc14_v44.py`) adds those asymmetric effects: at the amplitudes tried they erase gNFW's lead on μ₂D mocks, but they leave about three times more correlated residuals than the real curves (τ ≈ 0.11 against 0.042), and the real data stay 12 standard deviations away on the 62 galaxies (1.9 on the 53 clean discs at μ₂D's τ). `scripts/30_tour9_filtre_xi_v44.py` finds that the V38.3 filter gives 1.55 times the AQUAL quadrupole in QUMOND, still below the Cassini bound. Round 10, the last one on SPARC (`scripts/31_tour10_recalibre_coupe_v44.py`), rescales these systematics until μ₂D recovers the observed τ: gNFW then loses on all 16 μ₂D mocks, and the real curves stay 10 standard deviations away on the 53 clean discs at μ₂D's τ (3.4 in the case most favourable to μ₂D). This is not an exclusion of μ₂D: the forms of the systematics are unverified and the noise is assumed Gaussian. `scripts/32_tour10_filtre_amas_v44.py` gives a minimum ξ of 6.0 kau for Cassini in QUMOND and finds that the 8.3–14 kau window over-predicts the velocity dispersions of Palomar 14 (+5.4σ, +0.5σ in the most favourable variant) and NGC 2419 (+3.4σ), while ξ = 40 pc passes both. Round 11 leaves SPARC for dark energy: a modified CLASS (`patches/`, `scripts/33_tour11_validation_c2_v44.py` to `scripts/36_tour11_robustesse_c2_v44.py`) bounds the cosmic khronon coupling at c₂ < 5.8 × 10⁻³ (95%, Planck PR4 + lensing + DESI DR2); c₂ > 0 is preferred at 2.8σ, below the 3σ threshold set in advance, and only when DESI is included. Round 12 (`scripts/37_tour12_entrainement_v44.py` to `scripts/40_tour12_robustesse_v44.py`) frees the neutrino masses (the preference drops to 2.2σ, and the bound on their sum relaxes from 0.069 to 0.175 eV), shows that a phenomenological A_L does as well as c₂ on Planck + ACT + SPT, and finds c₂ and w₀wₐ level without supernovae but w₀wₐ ahead by 7 in χ² with DES-Dovekie. Round 13 (`scripts/41_tour13_entrainement_v44.py` to `scripts/43_tour13_tau_v44.py`) removes large-scale CMB polarisation (τ = 0.078 ± 0.015 in ΛCDM; the weak c₂ preference survives with Planck PR4 but not with Planck + ACT + SPT) and tests the 18% lensing decline on isolated KiDS galaxies (1.5σ on spirals: no verdict). Round 14 (`scripts/44_tour14_naines_v44.py`, `scripts/45_tour14_kids_concentration_v44.py`) puts six classical dwarf spheroidals in phase φ = 1 with the Milky Way external field: μ₂D fails (χ² = 89.8 for five dwarfs; Draco, Ursa Minor and Sextans are underpredicted), and so does McGaugh's law (74.6). It also records that VCG currently has no operational law for the φ = 0 / φ = 1 boundary, and shows that ΛCDM fits the KiDS profiles once the halo concentration is a nuisance (halved). Round 15 (`scripts/46_tour15_regles_v44.py` to `scripts/48_tour15_controles_v44.py`) calibrates four simple phase rules (two thresholds, no velocities) on 375 objects, then applies them once to 34 Andromeda satellites: none meets the criteria pre-registered on GitHub. The best one (gas-rich and isolated → φ = 1) classifies 99% of the calibration set but sends every satellite to φ = 0, so it is not put to the test. In φ = 1 μ₂D fits these satellites poorly (χ²/N = 5.02); a simple ΛCDM halo without tides does better but is also poor (4.19). Round 16 (`scripts/49_tour16_puissance_v44.py` to `scripts/52_tour16_controles_v44.py`) applies that rule, thresholds frozen, to 13 isolated dwarfs after a blind power calculation (98–99%): it beats both pure phases (ln Z +8.9 and +3.6), but only because of Andromeda XVIII, so there is no verdict. μ₂D describes eight of the ten gas-rich isolated dwarfs with no tuning; a cored dark-matter halo (post-hoc control) does as well. Adding published tidal stripping to the ΛCDM halos of the Andromeda satellites lowers χ²/N from 4.19 to 2.07, 44 in ln Z ahead of φ = 1. Round 17 (`scripts/53_tour17_modeles_v44.py` to `scripts/55_tour17_controles_v44.py`) compares a ΛCDM model with published cores and tides, and no tuning, with μ₂D on eleven Milky Way satellites: ΛCDM wins by 38 in ln Z (χ²/N = 2.09 against 9.57), though its own mocks show that it is not perfect. Applied unchanged to the isolated dwarfs of round 16 (post-hoc control), it also removes the lead of μ₂D on the gas-rich ones. This does not refute VCG, which may place these satellites in φ = 0. Round 18 (`scripts/56_tour18_binaires_modele_v44.py` to `scripts/59_tour18_controles_v44.py`) tests wide binary stars with a public Gaia DR4 pair list: gravity follows Newton within 2% between 7 and 20 kau, full MOND is excluded at 14.6σ, and the short-range VCG (ξ = 9.5 kau) is rejected at 5.1σ. A DR3 sample still accepts it and the DR4 pair selection cannot be checked here, so the 8.3–14 kau window is disfavoured, not closed. The main branch (ξ = 40 pc) predicts Newton for these stars and is not tested. Round 19 (`scripts/60_tour19_rouges_bleues_v44.py`, `scripts/62_tour19_controles_v44.py`) compares red and blue isolated galaxies of equal baryonic mass in weak lensing, from 50 to 800 kpc: a single MOND-type law beats VCG (blue in φ = 1, red in φ = 0) by 11.5 and a simple two-halo ΛCDM model by 16.8 in ln Z; VCG beats ΛCDM by 5.4. VCG loses on the red galaxies only, which questions the assumption that they are in φ = 0. The lead shrinks to 1.8 and 4.8 when the two points below 50 kpc are kept, and all three models then fit poorly; this is not a refutation of ΛCDM. Round 21 (`scripts/63_tour21_profils_bruts_v44.py`, `scripts/64_tour21_controles_v44.py`) repeats the test on raw ΔΣ profiles and the MOND lead is not recovered: MOND and ΛCDM are level on the published red/blue profiles, MOND needs red galaxies about twice as massive as published, and with spectroscopic isolation (DESI, arXiv:2612.18036, not refereed) ΛCDM leads by 5.9 in ln Z, but only by 1.1 in low-density environments. VCG is level with ΛCDM or slightly behind (−2.3), and red galaxies in φ = 0 is again the best choice. With the published covariance (`scripts/65_tour21_covariance_v44.py`) nothing changes, and most of the earlier MOND lead is traced to the deprojection into velocities: the same profiles give 3.4 raw and 8.5 once deprojected. Round 22 (`scripts/66_tour22_champ_externe_v44.py`, `scripts/67_tour22_controles_v44.py`) fits low-, medium- and high-density environments jointly with the exact QUMOND external field: ΛCDM leads MOND by 6.0 and VCG by 1.8 in ln Z, and all three describe the data acceptably. The gap comes from the high-density sample and from requiring stronger external fields in denser environments, and it assumes the ΛCDM form for the neighbour term, so it is not a refutation of MOND. Round 23 (`scripts/68_tour23_particules_v44.py`, `scripts/69_tour23_controles_v44.py`) asks which particle dark matter would be, if it is one: within log-uniform boxes, published limits exclude about 63% of the thermal WIMP box but only 11% of the QCD axion box. The axion therefore leads both sets of bets (47% and 37%), mostly because it has been searched for less, and it comes first in only 75% of random draws of the boxes and starting shares: no clear winner. This round tests neither VCG nor MOND. Round 24 (`scripts/70_tour24_projections_v44.py`, `scripts/71_tour24_controles_v44.py`) is a projection, not a measurement: with announced sensitivities, realistic dates and hand-estimated chances of success, dark matter has about a 4% chance of being identified by the end of 2035 (10% with Gemini's assumptions), and 11 to 17% even if every project considered delivers on time. Round 25 forecasts when the VCG itself could be refuted: around 2035, with a 5% systematic floor, lensing would reject it at only 3.5σ if ΛCDM is true (4.5σ with satellite velocities), mostly because the external field is poorly known; if the VCG is true, MOND would be rejected at 5.5σ but ΛCDM at only 3.6σ. Round 26 conserves the dust expelled from the φ = 1 bubble: the lensing signal then shows a bump (×1.49 near 290 kpc) and a hole (×0.51 near 420 kpc). Current data neither show nor exclude it; around 2035 a frozen rule could be rejected at 6.4σ, but only 2.2σ if its four settings stay free. Round 27 tries to derive the bubble edge from a local energy balance: it fails, mainly on ellipticals (best score 67%, the same as putting every object in φ = 0). It also quantifies an idea of Valentin Richaud, the negative apparent mass known since Milgrom (1986): two isolated neighbouring spirals should weigh only 72 to 77% of their sum, a possible lensing test. Round 20 (`scripts/61_tour20_trous_noirs_couples_v44.py`) tests an idea outside VCG, black holes whose mass grows as a³ as the source of dark energy: the expansion history allows it, but 26 to 56% of the baryons must be converted, and old black holes require k < 0.85 (95%) if none is born below 2.2 solar masses. On SPARC in this setting μ₂D's a0 comes out at 0.89 × 10⁻¹⁰ m/s² without the external field and 1.22 × 10⁻¹⁰ with it, not 0.77. The round-1 claim that MOND-type laws won "at equal footing" does not survive. Weinberg's anthropic Λ works only if the fluctuation amplitude Q does not scan |
| [`docs/SYNTHESE_V38.3_FR.md`](docs/SYNTHESE_V38.3_FR.md) | Current synthesis (French) |
| [`archive/v11.1/`](archive/v11.1) | V11.1 scripts, documents and figures; Git tag `v11.1-legacy` |

## V40.2 extension: verified figures

| Check | Result | Source |
| :--- | :--- | :--- |
| Upsilon_* bias on the Sigma_0 slope | −0.0037 (SPARC), −0.0063 (WALLABY), −0.0009 dex/dex (gas-dominated) | `09_verification_v40_2.py`; LCDM −0.079 not recomputed |
| 10th obstruction, \|Q_FLRW(0)\| / \|Q_gal(a0)\| | 217.0 | `09_verification_v40_2.py` |
| Q2 at ξ = 8.3 kau, with prefactor 1/15 | below the 3e-27 s⁻² bound | `vcg_checks.py` |
| SPARC sample | 145 galaxies, 2,696 points | `mu2d_sparc.py` |
| Rough RMS, fixed Upsilon_* = 0.5/0.7, no nuisance fit | 0.133 dex (the 0.0570 dex of the hierarchical fit is not comparable) | `mu2d_sparc.py` |
| Sigma_0 slope, all galaxies (rough, per-galaxy mean over g_bar < a0) | +0.017 ± 0.026 dex/dex (135 galaxies) | `mu2d_sparc.py` |
| Sigma_0 slope, f_gas > 0.7 | +0.10 ± 0.06 dex/dex (30 galaxies) | `mu2d_sparc.py` |

The Sigma_0 slopes are a first, crude estimate: Upsilon_*, distances and inclinations are fixed, the bulge is ignored, and S_io is implemented in `scripts/08_sparc_sigma0_sio_v40_2.py`. They are not the 4.7σ forecast of the V40.2 note; the gas-dominated value sits 1.7σ above zero. Not recomputed: lensing velocities (Euclid/KiDS), Gaia DR4 predictions, signal-to-noise forecasts, the nine other obstructions.

## V40.3 test: does a physical M/L gradient remove the V40.2 excess?

The V40.2 estimators used fixed Upsilon_* (0.5 / 0.7), which left two open limits: a +2.3σ to +2.5σ excess of the Sigma_0 slope for the 32–37 galaxies with TRGB/Cepheid distances, and a large scatter of S_io (0.135–0.215 dex). `scripts/09_sparc_ml_gradient_v40_3.py` repeats the measurement with M1 (fixed), M2a (Upsilon_d linear in log Sigma_0), M2b (linear in Hubble type) and M3 (per-galaxy fit with SPARC priors). Full tables: [`results/SPARC_V40_3_REPORT.md`](results/SPARC_V40_3_REPORT.md).

| TRGB/Cepheid slope (all points, N = 37) | M1 | M2a | M2b | M3 |
| :--- | :--- | :--- | :--- | :--- |
| dΔ_RAR/dlog Sigma_0 ± bootstrap (σ vs μ₂D) | +0.109 ± 0.041 (+2.7σ) | +0.047 ± 0.040 (+1.2σ) | +0.069 ± 0.042 (+1.6σ) | +0.089 ± 0.027 (+3.3σ) |

Reading: the excess drops below 2σ (1.2σ and 1.6σ) with the gradient models M2a/M2b but persists with the fixed M1 (2.7σ) and the per-galaxy fit M3 (3.3σ). The all-galaxy slope changes sign with the M/L assumption, so with M2a/M2b it sits within about 2.5σ of both μ₂D and ΛCDM: this test does not settle the question without fitted M/L, distances and inclinations. The intrinsic scatter of S_io stays far above 0.047 dex in every model, and the S_io slope on the clean selection C (corrected on 18 Dec 2026: r_in ≥ max(R_d, 2 kpc)) stays positive, 1.6σ to 2.8σ above μ₂D. Numbers come from `results/sparc_v40_3_ml_audit.json`.

## V41: pre-registered independent validation (in progress)

The protocol [`docs/PROTOCOL_INDEPENDENT_V41.md`](docs/PROTOCOL_INDEPENDENT_V41.md) was committed before any look at the independent data (Zenodo 10.5281/zenodo.21768240: LITTLE THINGS, THINGS). It freezes a₀ (0.77 for μ₂D, 1.062 for McGaugh, 1.20 for simple MOND), the M/L rule (M1, with M2a as a pre-registered variant), neutral inclusion cuts and the pass/fail criteria. An amendment A, written after the structure inspection but before any score, adds secondary variants only. Step 2 (inspection and overlap with SPARC, no residuals): [`results/ZENODO_21768240_INSPECTION.md`](results/ZENODO_21768240_INSPECTION.md). Finding: the Zenodo corpus (Flynn v7) gives baryonic components (Vgas, Vdisk, Vbul) for SPARC only; LITTLE THINGS (Rad, Vobs, errV) and THINGS (Rad, Vrot, e_Vrot) have none. After removing SPARC duplicates, 11 LITTLE THINGS and 6 THINGS galaxies pass the neutral cuts, but under the frozen protocol they can enter the test only once their published mass models (Oh et al. 2015; de Blok et al. 2008) are added.

### V41.1 run (18 Dec 2026)

`scripts/11_run_v41_independent.py` applies the frozen protocol; `scripts/12_fetch_vizier_v41.py` audits the public baryonic tables. Oh et al. 2015 (VizieR J/AJ/149/180) publishes total and dark-matter-only rotation curves in scaled units, plus integrated gas and stellar masses, but **no Vgas(r) or V★(r) profiles**; de Blok et al. 2008 (J/AJ/136/2648) is **not on VizieR**. Under the frozen protocol (no reconstructed baryons, frozen M/L), no LITTLE THINGS or THINGS galaxy outside SPARC is admissible. Mechanical verdict: **inconclusive (no admissible independent data)**. The SPARC control (62 galaxies) is reported in [`results/V41_INDEPENDENT_REPORT.md`](results/V41_INDEPENDENT_REPORT.md); at fixed M/L without nuisance parameters, μ₂D(0.77) is not the best of the four frozen laws there.

### V41 amendment B (18 Dec 2026): the stable Saddle 1 law

[`docs/PROTOCOL_V41_AMENDMENT_B.md`](docs/PROTOCOL_V41_AMENDMENT_B.md) adds, before any independent data, the hypothesis H_B of [Note V42](docs/NOTE_V42_ACTION_SELLE1.md): McGaugh's law made stable, with a₀ = 1.071 × 10⁻¹⁰ m/s² frozen from SPARC. It keeps every frozen rule of V41, widens the admissible data sources, and fixes a decision rule between μ₂D and H_B. The frozen files are listed in [`V41B_SHA256SUMS.txt`](V41B_SHA256SUMS.txt); the runner `scripts/14_run_v41b.py` reuses the frozen V41 engine unchanged. SPARC control ([report](results/V41B_CONTROL_REPORT.md)): at fixed M/L the ranking of μ₂D and H_B flips with the M/L rule (μ₂D better by 9.8 in M1, H_B better by 6.9 in M2a), so a robust decision must hold under both rules. No independent galaxy has been scored.

## V11.1 archive

V11.1 (December 14, 2026) explored a different microscopic origin, a one-dimensional "high branch" of the vacuum, and stopped at the growth of cosmic structures. It is kept for traceability in `archive/v11.1/` (scripts 01–05, `vcg_constants.py`, its tests, the four figures) and at Git tag `v11.1-legacy`. Script 06 stays in `scripts/` because script 07 uses it. Documents:

- [Synthesis V11.1 (FR)](archive/v11.1/docs/SYNTHESE_SCIENTIFIQUE_V11.1_FR.md) · [Letter V11.1 (EN)](archive/v11.1/docs/LETTER_GREAT_DICHOTOMY_EN.md)
- [Catalogue of 23 obstructions (FR)](archive/v11.1/docs/CATALOGUE_OBSTRUCTIONS_23.md) · [Corrections V1.0 → V11.1 (FR)](archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md)

Its lower bound from Saturn's orbit, ξ ≥ 8,200 au, agrees with the 7,700 to 8,300 au found in V38.3. One caveat from V11.1 still applies to the archive: the ensemble's best-fit a₀ is 0.875 × 10⁻¹⁰ m/s², whereas figure 1 and the vacuum-energy numbers use 1.20 × 10⁻¹⁰.

## Main external data

- Cassini quadrupole: R. S. Park et al. 2026, [arXiv:2602.17884](https://arxiv.org/abs/2602.17884)
- Galactic acceleration at the Sun: Gaia Collaboration (Klioner et al.) 2021, [arXiv:2012.02036](https://arxiv.org/abs/2012.02036)
- Dark density at Saturn: N. P. Pitjev & E. V. Pitjeva 2013, [arXiv:1306.5534](https://arxiv.org/abs/1306.5534)
- SPARC: F. Lelli, S. S. McGaugh & J. M. Schombert 2016, AJ 152, 157
- Gaia DR4 wide binaries: C. Kupferberg 2026, [unrefereed analysis](https://github.com/connerkup/gaia-dr4-wide-binaries)
- Weak lensing of isolated galaxies: T. Mistele et al. 2024, [arXiv:2406.09685](https://arxiv.org/abs/2406.09685)
- Complex-field completion of dust: E. Babichev & S. Ramazanov 2017, [arXiv:1704.03367](https://arxiv.org/abs/1704.03367)

## License & contact

MIT License — **Valentin Richaud** (`contact@alphabette.fr`).
