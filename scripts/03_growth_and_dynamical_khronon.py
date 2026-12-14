"""
03_growth_and_dynamical_khronon.py
----------------------------------
Reproduces cosmological structure growth in VCG V11.1:
  - Late-transition scan z_t in [1, 45]
  - Result 61: a_0(z) = a_0,0 (H_0/H)^gamma fails f*sigma_8(0)
  - Result 77: Exact dynamical khronon perturbation solver on FLRW
"""
import os
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from vcg_constants import H0_KMS_MPC, H_LITTLE, C_KMS, OMEGA_M, OMEGA_B, OMEGA_L, SIGMA_8, nu_mcgaugh

def E(a):
    return np.sqrt(OMEGA_M * a**(-3) + OMEGA_L)

def run_lcdm(z_start=100.0):
    a_s = 1.0 / (1.0 + z_start)
    d0 = a_s / 0.785
    def rhs(N, y):
        d, dp = y
        a = np.exp(N)
        Om_a = OMEGA_M * a**(-3) / E(a)**2
        return [dp, -(2.0 - 1.5 * Om_a) * dp + 1.5 * Om_a * d]
    sol = solve_ivp(rhs, [np.log(a_s), 0.0], [d0, d0], rtol=1e-9, atol=1e-12)
    return float(sol.y[0, -1]), float(sol.y[1, -1] / sol.y[0, -1])

def run_baryon_mond(z_start=20.0, gamma_a0=0.0, aqual_efe=False):
    a_s = 1.0 / (1.0 + z_start)
    sol_pre = solve_ivp(
        lambda N, y: [y[1], -(2.0 - 1.5*OMEGA_M*np.exp(-3*N)/E(np.exp(N))**2)*y[1]
                      + 1.5*OMEGA_M*np.exp(-3*N)/E(np.exp(N))**2*y[0]],
        [np.log(1e-3), np.log(a_s)], [1e-3/0.785, 1e-3/0.785], rtol=1e-9, atol=1e-12
    )
    d0, dp0 = sol_pre.y[0, -1], sol_pre.y[1, -1]

    def rhs(N, y):
        d, dp = y
        a = np.exp(N)
        e2 = E(a)**2
        Om_a = OMEGA_M * a**(-3) / e2
        Ob_a = OMEGA_B * a**(-3) / e2
        g_N_over_a0 = 0.00140 * abs(d) / (a**2) * (np.sqrt(e2)**gamma_a0)
        nv = nu_mcgaugh(g_N_over_a0)
        boost = (1.0 + 0.75 * (nv - 1.0)) if aqual_efe else nv
        return [dp, -(2.0 - 1.5 * Om_a) * dp + 1.5 * Ob_a * boost * d]

    sol = solve_ivp(rhs, [np.log(a_s), 0.0], [d0, dp0], rtol=1e-8, atol=1e-12)
    return float(sol.y[0, -1]), float(sol.y[1, -1] / sol.y[0, -1])

def run_dynamical_khronon(k_hMpc, c2, scenario="nuHDM", z_start=100.0):
    a_s = 1.0 / (1.0 + z_start)
    k_dim = (k_hMpc * H_LITTLE * C_KMS) / H0_KMS_MPC
    Om_c0 = OMEGA_M if scenario == "nuHDM" else OMEGA_B
    d0 = a_s / 0.785
    dp0 = d0
    e0 = E(a_s)
    Om_c_s = Om_c0 * a_s**(-3) / e0**2
    phi_N0 = -1.5 * (a_s**2 * e0**2 / k_dim**2) * Om_c_s * d0
    tau0 = (2.0 / 3.0) * phi_N0 / e0
    W0 = 0.0

    def rhs(N, y):
        d, dp, tau_h, W = y
        a = np.exp(N)
        e = E(a)
        Om_a = OMEGA_M * a**(-3) / e**2
        Om_c = Om_c0 * a**(-3) / e**2
        dlnE = -1.5 * Om_a
        g_fac = 0.0090 if scenario == "nuHDM" else 0.0014
        g_N = g_fac * abs(d) / (a**2)
        mu = np.clip(1.0 - np.exp(-np.sqrt(max(g_N, 1e-10))), 1e-4, 0.9999)
        phi_N = -1.5 * (a**2 * e**2 / k_dim**2) * Om_c * d
        Psi = phi_N - W / (2.0 * a)
        dpp = -(2.0 + dlnE) * dp - (k_dim**2 / (a**2 * e**2)) * Psi
        dtau_h = (phi_N + (mu / (2.0 * a * (1.0 - mu))) * W) / e
        dW = -(c2 / e) * (k_dim**2 / a) * tau_h
        return [dp, dpp, dtau_h, dW]

    sol = solve_ivp(rhs, [np.log(a_s), 0.0], [d0, dp0, tau0, W0], method="Radau", rtol=1e-7, atol=1e-12)
    return float(sol.y[0, -1]), float(sol.y[1, -1] / sol.y[0, -1])

def run_and_return(make_plot=True):
    d_lcdm, f_lcdm = run_lcdm(100.0)
    d_q20, _ = run_baryon_mond(20.0, 0.0, False)
    d_a20, _ = run_baryon_mond(20.0, 0.0, True)
    d_a0_q, f_a0_q = run_baryon_mond(20.0, 0.90, False)
    d_a0_a, f_a0_a = run_baryon_mond(20.0, 0.46, True)

    k_grid = np.array([0.01, 0.02, 0.03, 0.05, 0.07, 0.10, 0.20, 0.50])
    rat_nuhdm, rat_dbi = [], []
    for k in k_grid:
        dn, _ = run_dynamical_khronon(k, 2.0e-3, "nuHDM", 100.0)
        db, _ = run_dynamical_khronon(k, 2.0e-3, "DBI_baryons", 20.0)
        rat_nuhdm.append(dn / d_lcdm)
        rat_dbi.append(db / d_lcdm)

    if make_plot:
        fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=160)
        ax.plot(k_grid, rat_nuhdm, "o-", lw=2.2, color="#c0392b", label=r"VCG + 11 eV $\nu$HDM (dynamical khronon, $c_2=2\times 10^{-3}$)")
        ax.plot(k_grid, rat_dbi, "s-", lw=2.2, color="#1f4e79", label=r"VCG + DBI baryons ($z_t=20$, dynamical khronon)")
        ax.axhline(1.0, color="black", ls="--", lw=1.3, label=r"$\Lambda$CDM = 1")
        ax.axvspan(0.07, 0.25, color="#f39c12", alpha=0.15, label=r"$\sigma_8$ band ($0.07 - 0.25\ h/\mathrm{Mpc}$)")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel(r"Comoving wavenumber $k\ (h/\mathrm{Mpc})$", fontsize=11)
        ax.set_ylabel(r"Linear amplitude ratio $\delta(z=0) / \delta_{\Lambda\mathrm{CDM}}(z=0)$", fontsize=11)
        ax.set_title(r"VCG V11.1 — Exact Dynamical Khronon Growth (Free-Fall Cut at Gpc, Excess at $\sigma_8$)", fontsize=10.5)
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(frameon=True, fontsize=8.8)
        fig.tight_layout()
        out_fig = os.path.join(os.path.dirname(__file__), "..", "figures", "fig03_dynamical_khronon_growth.png")
        fig.savefig(out_fig)
        plt.close(fig)

    return {
        "LCDM_f_sigma8_0": round(f_lcdm * SIGMA_8, 3),
        "QUMOND_zt20_ratio": round(d_q20 / d_lcdm, 2),
        "AQUAL_EFE_zt20_ratio": round(d_a20 / d_lcdm, 2),
        "Result61_a0z_QUMOND_fsigma8_0": round(f_a0_q * SIGMA_8 * (d_a0_q / d_lcdm), 3),
        "Result61_a0z_AQUAL_fsigma8_0": round(f_a0_a * SIGMA_8 * (d_a0_a / d_lcdm), 3),
        "DynamicalKhronon_nuHDM_k0p01": round(rat_nuhdm[0], 2),
        "DynamicalKhronon_nuHDM_k0p20": round(rat_nuhdm[6], 2),
        "DynamicalKhronon_DBI_k0p01": round(rat_dbi[0], 2),
        "DynamicalKhronon_DBI_k0p20": round(rat_dbi[6], 2),
    }

def main():
    print("=" * 72)
    print("SCRIPT 03 — COSMIC STRUCTURE GROWTH & DYNAMICAL KHRONON (VCG V11.1)")
    print("=" * 72)
    res = run_and_return(make_plot=True)
    for k, v in res.items():
        print(f"  {k:<36}: {v}")

if __name__ == "__main__":
    main()
