# Chronometric Form S, 1D High-Branch Vacuum, and the Cosmological Growth Bottleneck in Modified Gravity (VCG V11.1)

> **V11.1 archive (December 14, 2026).** The current version is V38.3: see the [README](../README.md).

**Author:** Valentin Richaud (`contact@alphabette.fr`)  
**Date:** December 14, 2026  
**Status:** Exploratory preprint draft (not peer-reviewed; AI-assisted symbolic and numerical verification).

---

## Abstract

We summarize the consolidated V11.1 status of the **Gravitational Coherence Vacuum (VCG)** framework, which derives Milgrom's galactic dynamics (MOND / Radial Acceleration Relation, $a_0 \approx 1.20 \times 10^{-10}\,\mathrm{m/s^2}$) from a non-equilibrium quantum vacuum medium coupled to chronometric gravity. We establish two complementary results:

1. **A viable, radiatively stable, and falsifiable galactic/relativistic sector:** Two-level quantum modes adiabatically following their upper energy branch (avoided Landau–Zener crossings) evade the equilibrium screening lock ($F''(Y) = -\mathrm{Var}(W)/T \le 0$). Matching the baryonic Tully–Fisher law fixes a 1D van Hove singularity $\rho(\Delta) \propto \Delta^{-1/2}$; a Gamma-distributed 1D chain ensemble fits 2,696 SPARC data points as well as the McGaugh relation ($0.057\,\mathrm{dex}$ residual after per-galaxy marginalization). Filtering the 4-acceleration on a coherence length $\xi \in [8\,200\,\mathrm{AU},\ 90\,\mathrm{pc}]$ via an elliptic khronometric constraint (Form S regularized by a bare aether term $\alpha_{\mathrm{nu}} \le 3 \times 10^{-9}$, $c_1+c_3=0$) passes Solar System bounds ($Q_2$, Saturn), GW170817, pulsar PPN limits, UV strong coupling ($E_{\mathrm{sc}} \sim 3 \times 10^{15}\,\mathrm{GeV}$, $p_{\mathrm{sc}} \sim 2 \times 10^{12}\,\mathrm{GeV}$), 1-loop radiative naturalness of $c_{14}(0)=2$, laboratory Eöt-Wash bounds at $88\,\mu\mathrm{m}$, and adiabatic survival during BNS mergers. Vacuum threshold energy naturally generates a strict cosmological constant ($w = -1$) of order $\Omega_\Lambda \sim 0.12\text{--}0.685$ ($M_1 = 61.19$).
2. **A catalog of 23 cosmological obstructions isolating the core structure-growth bottleneck:** Reconciling the exact Blas et al. (2011) scalar khronon dispersion confirms that VCG is subluminal on cosmological scales ($c_s \approx 0.01\,c$), placing it on the $c_s < 1$ branch of Wen et al. (2026) for DESI DR2 ($G_{\mathrm{cosmo}}/G_N = 0.9920 \pm 0.0025$). While a hot collisionless dark component (such as $11\,\mathrm{eV}$ sterile neutrinos, $\nu$HDM) is not excluded by SPARC and can address clusters and the Bullet Cluster, exact dynamical khronon integration on FLRW confirms that MOND-boosted structure growth on $10\text{--}50\,\mathrm{Mpc}$ scales ($\sigma_8$, $f\sigma_8$) remains the central unresolved bottleneck. We specify immediate 2026–2030 observational discriminants, led by the **Euclid $\times$ eROSITA** weak-lensing profile ($50\text{--}1\,000\,\mathrm{kpc}$) and opposite-sign quadrupolar lensing anisotropy.

---

## 1. Constructive Sector: 1D High Branch, Form S, and Vacuum Energy

In AQUAL ($Y = |\nabla\Phi|^2/a_0^2$, $\mu(\sqrt{Y}) = F'(Y)$), any positive-temperature equilibrium medium with affine Hamiltonian $H(Y) = V + Y W$ satisfies $F''(Y) = -\mathrm{Var}(W)/T \le 0$ and screens gravity. Conversely, the maximum eigenvalue $\lambda_{\max}(Y) = \max_\psi\langle\psi|V+YW|\psi\rangle$ is convex by construction. Distributing two-level avoided-crossing thresholds $\Delta$ with density $\rho(\Delta) \propto \Delta^{-1/2}$ (1D van Hove edge) reproduces the deep-MOND slope, and a Gamma ensemble ($k=3.18$, $p=4.28$) matches 2,696 SPARC measurements from 145 galaxies ($0.057\,\mathrm{dex}$ residual, $0.036\,\mathrm{dex}$ intrinsic scatter; $\Delta\mathrm{AIC}=+2.8$ and $\Delta\mathrm{BIC}=+14.6$ relative to McGaugh 2016, i.e. no improvement; `scripts/06`).

To pass DE440 Solar System quadrupole limits ($Q_2$), the 4-acceleration $a_\mu$ is smoothed on $\xi \in [8\,200\,\mathrm{AU},\ 90\,\mathrm{pc}]$ via $(1 - \xi^2 D_\perp^2)\chi = \ln N$:

$$S_{\mathrm{VCG}} = \frac{M_{\mathrm{Pl}}^2}{2}\int d^4x\,\sqrt{-g}\,\Big[R - c_2\,\theta^2 + \alpha_{\mathrm{nu}}\,a_\mu a^\mu + c_{14}^{\mathrm{VCG}}(Y_{\mathrm{sm}})\,(K_\xi * a_\mu)^2\Big]$$

Key verified properties (reproducible via `scripts/01` and `scripts/02`):
- **Khronon speed across scales:** $c_s^2 = c_2(2 - c_{14}^{\mathrm{eff}})/[c_{14}^{\mathrm{eff}}(2 + 3 c_2)]$ with $c_{14}^{\mathrm{eff}} = \alpha_{\mathrm{nu}} + (1+k^2\xi^2)^{-2}\,2(1-\mu_0)$. Subluminal on cosmic scales ($c_s \approx 0.004\text{--}0.012\,c$), superluminal in the UV ($c_s \sim 1\,400\,c$, cutting off gravitational Cherenkov radiation below $\sim 9\,300\,\mathrm{AU}$ for $\xi = 8\,200\,\mathrm{AU}$).
- **Quantum stability & laboratory safety:** 1-loop radiative corrections to $c_{14}(0)=2$ scale as $\delta c_{14} \approx 0.69\,c_2 \le 3.6 \times 10^{-3}$ (within KiDS $< 1.5 \times 10^{-2}$). Eöt-Wash deviations at $l_0 = 88.1\,\mu\mathrm{m}$ are suppressed by $(l_0/\xi)^4 = 2.7 \times 10^{-77}$, and BNS merger quadrupole perturbations (GW170817) by $(r_{\mathrm{orb}}/\xi)^2 = 6.0 \times 10^{-22}$.
- **Vacuum energy:** $\varepsilon_{\mathrm{vac}} = (a_0^2 / 8\pi G)\,M_1$ yields $w = -1$ ($M_1 = 61.19$ for $\Omega_\Lambda = 0.685$). RC100 rotation curves at $z \approx 1\text{--}2$ offer a modest $\sim 1.2\text{--}1.4\sigma$ preference for constant $a_0$ over particle dilution.

---

## 2. Cosmological Obstructions and the Growth Bottleneck

Testing 23 dark-sector completions (detailed in `docs/CATALOGUE_OBSTRUCTIONS_23.md` and `scripts/03`–`04`) isolates the following picture:
- **DBI khronon dust (Blanchet & Skordis 2024):** reproduces the CMB and passes KiDS ($\mu^{-1} \ge 37\,\mathrm{Mpc}$), but its $P \propto \rho^2$ equation of state yields linear hydrostatic overdensity $\rho/\bar{\rho} = 1 + |\Delta\Phi|/c_s^2$, leaving a $\times 565$ gap between rich clusters and KiDS galaxies (and 2-parameter $(\mu, \lambda_D)$ re-saturation triggers galactic collapse by $z=1$).
- **Sterile neutrinos ($11\,\mathrm{eV}$, $\nu$HDM):** not excluded by SPARC (Wittenburg et al. 2023) and capable of addressing clusters and the Bullet Cluster, but severely overproducing large-scale structures (Russell et al. 2026).
- **Exact dynamical khronon on FLRW (`scripts/03`):** free-fall of the khronon ($a_i = -\partial_i \delta Q \to 0$) naturally shuts off MOND at Gpc scales ($k \lesssim 0.01\,h/\mathrm{Mpc}$), but cannot simultaneously keep the khronon in free-fall on $\sigma_8$ scales ($k \sim 0.15\,h/\mathrm{Mpc}$, requiring $c_2 \le 5 \times 10^{-5}$) and subsonic in moving galaxies ($c_2 \ge 5 \times 10^{-4}$).
- **Methodological caveats:** Lyman-$\alpha$ lower mass bounds (fermions, decaying DM, fuzzy DM, $a_0(z)$) assume Newtonian growth and require MOND hydrodynamical re-evaluation.

---

## 3. Decisive Observational Tests (2026–2030)

1. **Euclid $\times$ eROSITA Weak Lensing (`scripts/05`):** For isolated Milky Way-like spirals ($M_{\mathrm{disk}} = 6.5 \times 10^{10}\,M_\odot$, $M_{200} = 1.2 \times 10^{12}\,M_\odot$, $0.25\,\mathrm{dex}$ SHMR scatter), $\Lambda$CDM predicts a drop from $188\,\mathrm{km/s}$ ($50\,\mathrm{kpc}$) to $142\,\mathrm{km/s}$ ($500\,\mathrm{kpc}$) and $120\,\mathrm{km/s}$ ($1\,\mathrm{Mpc}$, $\times 2.24$ lower $\Delta\Sigma$), whereas VCG predicts a flat-to-rising profile ($+7\text{--}11\%$) correlated with the hot CGM mass measured by eROSITA.
2. **Opposite-Sign Quadrupolar Lensing (Euclid / Rubin):** The khronon Mach cone predicts $\kappa_\parallel / \kappa_\perp = A^{3/2}$ with $A = 1 - M^2 < 1$ ($e_2 < 0$, oblate perpendicular to $\vec{v}_{\mathrm{pec}}$), strictly opposite in sign to standard MOND EFE ($A > 1$, $e_2 > 0$).
3. **DESI DR3 / Euclid:** $w = -1$ with $G_{\mathrm{cosmo}} < G_N$ (requires Boltzmann MCMC for the $c_s < 1$ branch).
4. **Gaia DR4 & Planetary Ephemerides:** Mass-independent wide-binary transition at $s_{1/2} \approx 2.7\text{--}3.1\,\xi \ge 25\,000\,\mathrm{AU}$ linked without free parameters to $Q_2$ and Saturn (observable if $\xi \sim 8\,200\text{--}15\,000\,\mathrm{AU}$).
