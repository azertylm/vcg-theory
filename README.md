# Variable Khronometric Gravity (VCG) — V40.2

[![VCG Reproducibility CI](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml/badge.svg)](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-V40.2-1f4e79.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)]()

**Author:** Valentin Richaud (`contact@alphabette.fr` · GitHub: `@azertylm`)  
**Date:** December 18, 2026 (V38.3 core of December 16, 2026 + V40.2 extension)  
**Status:** exploratory research, not peer-reviewed; analytical and numerical work assisted by AI.

VCG (also *Gravitational Coherence Vacuum*, French *Vide à Cohérence Gravitationnelle*) asks whether one time field, the khronon, can act as cold dark matter on cosmic scales and as modified gravity inside quiet galaxies. An order field φ selects the phase:

- **Saddle 0 (φ = 0):** a dust that plays the role of cold dark matter in the early Universe, clusters and giant ellipticals.
- **Saddle 1 (φ = 1):** a polarised phase in quiet galaxies, with the closed law μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)), filtered over a coherence length ξ.

> **Statut : exploratoire. Calculs assistés par IA, non relus par des pairs.**

## Navigation

- [`CORPUS_INTEGRAL_V1_V40_2.md`](CORPUS_INTEGRAL_V1_V40_2.md) : inventaire des 121 PDF, chronologie V1 → V40.2, errata, table des 10 no-go.
- [`notes/`](notes/) : PDF classés (`v01_v11/` 48, `v12_v29/` 28, `v30_v37/` 23, `v38_v40/` 18, `autres/` 4).
- [`data/sparc/`](data/sparc/) : données SPARC (175 fichiers `*_rotmod.dat` + table `SPARC_Lelli2016c.mrt`).
- [`archive/v11.1/`](archive/v11.1/) : scripts, figures, résultats et documents V11.1 (tag Git `v11.1-legacy`).

Résultats réels sur `data/sparc/` (145 galaxies, 2 696 points, `results/summary_v38.3.json`) : μ₂D a₀ = 0,7675 × 10⁻¹⁰ m/s², dispersion 0,057 dex, Δ(−2 ln L) = +4,2 face à McGaugh (a₀ = 1,062 × 10⁻¹⁰, 0,0568 dex). Σ₀ et S_io : non recalculés (suite v40.2 absente).

---

## Where it stands

| Topic | Result | Reading |
| :--- | :--- | :--- |
| Galaxy rotation curves (SPARC, 2,696 points) | a₀ = (0.77 ± 0.02) × 10⁻¹⁰ m/s²; Δ(−2 ln L) = +4.2 against McGaugh | Nearly as good, not better |
| Solar System | Q₂ ∝ ξ⁻³; ξ ≥ 5.2 kau (Cassini 2026, 2σ), ξ ≥ 8.3 kau (dark density at Saturn) | Branch A (ξ = 40 pc) passes |
| Wide binaries | Branch A: Newtonian. At ξ = 8.3 kau: +3% at 10 kau, +10 to +13% at 20 kau | Open test with Gaia DR4 |
| Phase flip φ: 0 → 1 | The dust has to leave the galaxy, which takes about 2 Gyr | No complete equation yet |

1 kau = 1,000 au. These numbers are recomputed by `scripts/07_audit_v38.py`.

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
3. VCG predicts an 18% decline of lensing velocities between 250 and 800 kpc, while KiDS data stay roughly flat to 1 Mpc.
4. The window ξ = 8.3–14 kau follows a mild excess in an early, unrefereed Gaia DR4 analysis (2.3σ), but conflicts with Palomar 14 at more than 4σ.
5. Keeping gravitational waves at the speed of light needs a fine-tuning of about 10⁻¹².
6. The V11.1 catalogue had closed neighbouring mechanisms (obstructions 1, 8 and 9). Why V38.3 would escape them remains to be shown, including the effect on S₈.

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
| `scripts/mu2d_sparc.py` | Direct mu_2D fit and Sigma_0 slope on the local SPARC copy |
| `scripts/06_sparc_fit.py` | Hierarchical SPARC fit (used by script 07) |
| `data/sparc/` | Verified SPARC copy (Rotmod_LTG, Table 1), 175 `*_rotmod.dat` files |
| `tests/`, `scripts/test_suite_v38.py` | Tests of the calculations (not of the theory) |
| `results/summary_v38.3.json`, `summary_v40.2.json`, `summary_v11.1.json` | Script outputs |
| [`HISTORY_V1_V40_2.md`](HISTORY_V1_V40_2.md) | Chronology V1 → V40.2, corrections register, table of the ten closed classes |
| [`notes/`](notes/README.md) | Notes by cycle (`v01_v11` … `v38_v40`) |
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
| Sigma_0 slope, all galaxies | +0.017 ± 0.026 dex/dex (135 galaxies) | `mu2d_sparc.py` |
| Sigma_0 slope, f_gas > 0.7 | +0.10 ± 0.06 dex/dex (30 galaxies) | `mu2d_sparc.py` |

The Sigma_0 slopes are a first, crude estimate: Upsilon_*, distances and inclinations are fixed, the bulge is ignored, and the S_io estimator is not implemented. They are not the 4.7σ forecast of the V40.2 note; the gas-dominated value sits 1.7σ above zero. Not recomputed: lensing velocities (Euclid/KiDS), Gaia DR4 predictions, signal-to-noise forecasts, the nine other obstructions.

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
