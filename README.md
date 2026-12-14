# Gravitational Coherence Vacuum (VCG) — Scientific Repository (V11.1)

[![VCG Reproducibility CI](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml/badge.svg)](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-V11.1-1f4e79.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)]()

**Author:** Valentin Richaud (`contact@alphabette.fr` · GitHub: `@azertylm`)  
**Date:** December 14, 2026  
**Status:** Exploratory theoretical physics research repository (not peer-reviewed; analytical & numerical verification assisted by AI).

---

## Overview

This repository consolidates the **Gravitational Coherence Vacuum (VCG)** research program (**V1.0 → V11.1**), including complete documentation (French synthesis, English preprint letter, errata ledger, and 23-mechanism catalog), a self-contained Python verification suite, automated unit tests, and publication-grade figures.

### What Holds (Constructive Sector)
1. **1D High-Branch Mechanism (`scripts/01_high_branch_and_dark_energy.py`):** While any positive-temperature equilibrium medium screens gravity ($F''(Y) = -\mathrm{Var}(W)/T \le 0$, Lock A), two-level quantum modes adiabatically following their upper energy branch yield a strictly convex action. Tully–Fisher fixes a 1D van Hove singularity $\rho(\Delta) \propto \Delta^{-1/2}$; a Gamma ensemble of 1D chains matches 2,696 SPARC data points as well as the McGaugh relation, not better ($0.057\,\mathrm{dex}$ residual, $0.036\,\mathrm{dex}$ intrinsic scatter after per-galaxy marginalization; $\Delta\mathrm{AIC}=+2.8$, $\Delta\mathrm{BIC}=+14.6$; `scripts/06_sparc_fit.py`).
2. **Vacuum Dark Energy ($w = -1$):** Threshold energy stored on the upper branch generates $\varepsilon_{\mathrm{vac}} = (a_0^2 / 8\pi G)\,M_1$ ($M_1 = 61.19$ for $\Omega_\Lambda = 0.685$ at $a_0 = 1.20 \times 10^{-10}\,\mathrm{m/s^2}$). Only the order of magnitude emerges without tuning; RC100 ($z \approx 1\text{--}2$) provides a modest $\sim 1.2\text{--}1.4\sigma$ preference for constant $a_0$.
3. **Chronometric Form S & Quantum Stability (`scripts/02_form_s_khronon_relativity.py`):** Elliptic smoothing on $\xi \in [8\,200\,\mathrm{AU},\ 90\,\mathrm{pc}]$ with bare aether regulator $\alpha_{\mathrm{nu}} \le 3 \times 10^{-9}$ and $c_1+c_3=0$ passes Solar System bounds ($Q_2$, Saturn), GW170817, pulsar PPN limits, UV strong coupling ($E_{\mathrm{sc}} \sim 3 \times 10^{15}\,\mathrm{GeV}$, $p_{\mathrm{sc}} \sim 2 \times 10^{12}\,\mathrm{GeV}$), 1-loop radiative naturalness of $c_{14}(0)=2$, Eöt-Wash/Casimir bounds at $88\,\mu\mathrm{m}$, and adiabatic survival during BNS mergers.
   - **Reconciled Khronon Speed (Correction #6):** Using Blas et al. (2011), $c_s^2 = c_2(2-c_{14})/[c_{14}(2+3c_2)]$ with $c_{14} = 2(1-\mu)$ yields $c_s \approx 0.01\,c$ on cosmic scales, placing VCG on the $c_s < 1$ branch of Wen et al. (2026) for DESI DR2 ($G_{\mathrm{cosmo}}/G_N = 0.9920 \pm 0.0025$).

### What Remains Open (Cosmological Bottleneck)
- **Catalog of 23 Quantitative Obstructions (`docs/CATALOGUE_OBSTRUCTIONS_23.md`, `scripts/04_obstructions_catalog.py`):** Explicitly retains methodological caveats (Newtonian Lyman-$\alpha$ bounds require MOND hydro re-evaluation; $11\,\mathrm{eV}$ sterile neutrinos $\nu$HDM are not closed by SPARC per Wittenburg et al. 2023, but fail cosmic growth per Russell et al. 2026; $\xi = (l_0 R_H^2)^{1/3} \approx 79\,100\,\mathrm{AU}$ is flagged as a dimensional coincidence).
- **The Core Bottleneck (`scripts/03_growth_and_dynamical_khronon.py`):** Linear and dynamical khronon calculations confirm excess structure growth on $10\text{--}50\,\mathrm{Mpc}$ scales ($\sigma_8$, $f\sigma_8$), even though khronon free-fall shuts off MOND at Gpc scales.

---

## Documentation

- [Synthèse scientifique consolidée V11.1 (FR)](docs/SYNTHESE_SCIENTIFIQUE_V11.1_FR.md)
- [Short Preprint / Letter V11.1 (EN)](docs/LETTER_GREAT_DICHOTOMY_EN.md)
- [Catalogue des 23 obstructions (FR)](docs/CATALOGUE_OBSTRUCTIONS_23.md)
- [Registre chronologique des corrections V1.0 → V11.1 (FR)](docs/REGISTRE_CORRECTIONS_V1_V11.1.md)
- [Claude Code Technical Briefing (`CLAUDE.md`)](CLAUDE.md)

> **Reproducibility scope:** the SPARC fit is recomputed by `scripts/06_sparc_fit.py`, which downloads the SPARC data (Lelli, McGaugh & Schombert 2016, AJ 152, 157) and checks their fingerprints. The ensemble's best-fit $a_0$ is $0.875 \times 10^{-10}\,\mathrm{m/s^2}$, whereas figure 1 and the vacuum-energy numbers use $1.20 \times 10^{-10}$ (at the fitted value, the ensemble gives $\Omega \approx 0.15$). The unit tests check numerical invariants, not the physical validity of the theory.

---

## Quick Start

```bash
git clone https://github.com/azertylm/vcg-theory.git
cd vcg-theory
pip install -r requirements.txt
python run_all.py
```

Running `python run_all.py` executes all six verification scripts, runs the automated unit test suite (`scripts/test_suite.py`), exports `results/summary_v11.1.json`, and regenerates all four figures in `figures/`:

| Script | Scope | Output |
| :--- | :--- | :--- |
| `scripts/01_high_branch_and_dark_energy.py` | 1D High-Branch $\mu(x)$, $M_1 = 61.19$, RC100 ($1.2\text{--}1.4\sigma$) | `figures/fig01_mu_high_branch.png` |
| `scripts/02_form_s_khronon_relativity.py` | Exact $c_s(\lambda)$, $E_{\mathrm{sc}}/p_{\mathrm{sc}}$, PPN, 1-loop $c_{14}(0)=2$, GW170817 | `figures/fig02_khronon_speed.png` |
| `scripts/03_growth_and_dynamical_khronon.py` | Late $z_t$ scan, $a_0(z)$ pinch, exact dynamical khronon on FLRW | `figures/fig03_dynamical_khronon_growth.png` |
| `scripts/04_obstructions_catalog.py` | DBI 1 & 2-param ($\times 565$), DDM, Compact baryons, KiDS/$\sigma_8$ inversion | stdout + JSON |
| `scripts/05_lcdm_euclid_erosita_forecast.py` | $\Lambda$CDM (NFW+SHMR+2h) vs VCG+eROSITA CGM, Mach vs EFE lensing | `figures/fig04_euclid_erosita_lensing.png` |
| `scripts/06_sparc_fit.py` | SPARC per-galaxy marginalized fit, 4 interpolation functions | stdout + JSON |
| `scripts/test_suite.py` | Automated assertions verifying all V11.1 numerical invariants | pass/fail |

---

## License & Contact

MIT License — **Valentin Richaud** (`contact@alphabette.fr`).
