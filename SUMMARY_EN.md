# VCG (Variable Chronometric Gravity) — Canonical One-Page Summary

**Author:** Valentin Richaud (independent amateur, outside academia)
**Status:** AI-assisted exploratory work, NOT peer-reviewed, no discovery claimed.
**Public code and protocol:** [https://github.com/azertylm/vcg-theory](https://github.com/azertylm/vcg-theory)

---

## 1. Assumptions and Scope
VCG explores whether a chronometric/scalar framework could connect MOND-like galactic dynamics with cosmological dark-matter behavior, rather than opposing them. Empirically on galaxies, the project tests a phenomenological interpolation function (`μ2D`) against McGaugh's relation and dark-matter halo profiles.

## 2. Permanent Retractions and Negative Results (V37 – V40.2)
Publicly documenting failed mechanisms and errors is a core rule of the repository:
- **Audit V37.0:** Permanently retracted an earlier branch ruled out by Cassini Solar System bounds, as well as previously stated Bayes factors that lacked full likelihood calculations.
- **Note V38.4:** Refuted the proposed physical transition mechanism (`φ = 1`). The driving term proved roughly five times too weak, and `0/145` tested SPARC galaxies undergo the transition. This mechanism is retired: `μ2D` remains an empirical fitting law without an established physical derivation.
- **Audit V40.2:** Retracted the V39 SPARC claim, correcting the galaxy count to `139`.

## 3. Method, Protocol V41, and SPARC Benchmark V44 (with Limitations)
- **Protocol V41 (pre-registered on GitHub, no external timestamp or DOI):** Defines a strict frozen-parameter out-of-SPARC test set prior to data inspection (`a0 = 0.77 × 10⁻¹⁰ m/s²`, baseline model `M1` with `Υ_disk = 0.50`, `Υ_bul = 0.70`). *(State verified on December 20, 2026: the repository's full pytest suite passes locally, 107 tests run, 107 passed, 0 failed; no frozen V41 test was modified.)*
- **Internal SPARC benchmark (Note V44, `62` reference galaxies — a distinct reference subsample from the V38.4/V40.2 counts):** Under correlated radial noise with separate disk/bulge `M/L` priors:
  - `NFW` and `coreNFW` statistically tie with `μ2D` and McGaugh's law;
  - `core-Einasto` and `SIDM` lead in central value, but their `95%` bootstrap confidence intervals cross zero;
  - only `DC14` retains a `95%` interval entirely favoring halos, heavily concentrated on `5` extreme galaxies;
  - adding a `1D` external field effect reveals strong degeneracy with `a0`.

## 4. Out-of-SPARC Verdict: INCONCLUSIVE
The frozen-parameter out-of-SPARC test (Protocol V41 / Amendment B) remains explicitly **INCONCLUSIVE**. Because no admissible native separated baryonic profiles outside SPARC are currently available without fragile reconstruction, selection criteria have not been relaxed. Requests for native tables (`V_gas`, `V_disk`, `V_bulge`) have been sent to authors (2023 super-massive spirals; `3.6 µm` / MIGHTEE-HI sample), subject to blind pre-registration before any profile inspection (see `docs/REGISTRE_AMENDEMENT_B.md`).

## 5. Open Problems and Falsification Tests
- **Open theoretical bottlenecks:** Covariant derivation of `μ` after retiring `φ = 1`, sign of `σ`, Newtonian/PPN limit, uncomputed CMB/BAO spectra, unresolved galaxy clusters and Bullet Cluster.
- **Priority falsification tests:** (1) Cassini / Solar System PPN bounds; (2) pre-registered out-of-SPARC test on native baryonic tables (Amendment B); (3) empirical Universal Rotation Curve (URC) constraints; (4) molecular gas uncertainties at `z ~ 1` (~`0.2 dex`, which alone do not account for an increase in `a0`); (5) full CMB calculation only once a covariant action is formulated.
