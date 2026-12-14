"""
01_high_branch_and_dark_energy.py
---------------------------------
Verifies the microscopic 1D High-Branch mechanism, vacuum energy normalization
(M_1 = 61.19 for a_0 = 1.20e-10 m/s^2), the honest RC100 statistical test (~1.2-1.4 sigma),
and the UV-IR dimensional scale coincidence.
"""
import os
import numpy as np
from scipy.special import gamma as gamma_fn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from vcg_constants import (
    A0_SI, C_SI, H0_SI, OMEGA_L, E_LAMBDA_EV, L0_M, L_PL_M, R_HUBBLE_M, AU_M, PC_M
)

_trapz = np.trapezoid if hasattr(np, "trapezoid") else np.trapz

def mu_1d_single_band(x):
    return np.where(x < 1.0, (2.0 / np.pi) * np.arcsin(np.clip(x, 0.0, 1.0)), 1.0)

def mu_1d_ensemble(x, k=3.18, p=4.28, x_scale=1.0):
    x_arr = np.atleast_1d(np.asarray(x, dtype=float))
    u_grid = np.linspace(1e-4, 30.0, 6000)
    du = u_grid[1] - u_grid[0]
    pdf = (u_grid**(k - 1.0) * np.exp(-u_grid)) / gamma_fn(k)
    inv_sqrt_W_mean = np.sum(pdf * (u_grid**(-0.5 * p))) * du
    B0 = ((2.0 / np.pi) * inv_sqrt_W_mean)**2
    out = np.empty_like(x_arr)
    for i, xi in enumerate(x_arr):
        arg = (xi / x_scale) / np.sqrt(B0 * (u_grid**p))
        mu_u = np.where(arg < 1.0, (2.0 / np.pi) * np.arcsin(np.clip(arg, 0.0, 1.0)), 1.0)
        out[i] = np.sum(pdf * mu_u) * du
    return out if np.ndim(x) > 0 else float(out[0])

def run_and_return(make_plot=True):
    prefactor = (A0_SI**2) / (3.0 * (C_SI**2) * (H0_SI**2))
    M1_req = OMEGA_L / prefactor

    y_grid = np.logspace(-6, 3, 20000)
    mu_y = 1.0 - np.exp(-np.sqrt(y_grid))
    x_y = y_grid / mu_y
    M1_mcgaugh = float(_trapz(2.0 * x_y * (1.0 - mu_y), x_y))
    Om_mcgaugh = prefactor * M1_mcgaugh

    x_ens = np.logspace(-4, 2.5, 4000)
    mu_ens = mu_1d_ensemble(x_ens, k=3.18, p=4.28, x_scale=1.0)
    M1_ens = float(_trapz(2.0 * x_ens * (1.0 - mu_ens), x_ens))
    Om_ens = prefactor * M1_ens

    x_uv = 250.0
    f_uv_exact = (M1_req - M1_ens) / (x_uv**2)

    z1_obs, z1_err = 0.38, 0.23
    z2_obs, z2_err = 0.27, 0.18
    sig_z1_dil = abs(0.42 - z1_obs) / z1_err
    sig_z2_dil = abs(0.52 - z2_obs) / z2_err
    chi2_const = ((0.23 - z1_obs)/z1_err)**2 + ((0.23 - z2_obs)/z2_err)**2
    chi2_dil   = ((0.42 - z1_obs)/z1_err)**2 + ((0.52 - z2_obs)/z2_err)**2
    rc100_sigma = float(np.sqrt(max(chi2_dil - chi2_const, 0.0)))

    xi_coinc_AU = float(((L0_M * (R_HUBBLE_M**2))**(1.0 / 3.0)) / AU_M)

    if make_plot:
        fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=160)
        x_plot = np.logspace(-2, 1.5, 400)
        mu_mc_plot = np.interp(x_plot, x_y, mu_y)
        mu_ens_plot = mu_1d_ensemble(x_plot, k=3.18, p=4.28, x_scale=1.0)
        mu_single_plot = mu_1d_single_band(x_plot)
        mu_simple_plot = x_plot / (1.0 + x_plot)

        ax.plot(x_plot, mu_ens_plot, lw=2.4, color="#1f4e79", label="VCG 1D Ensemble ($k=3.18, p=4.28$)")
        ax.plot(x_plot, mu_mc_plot, lw=2.0, ls="--", color="#c0392b", label="McGaugh RAR (2016)")
        ax.plot(x_plot, mu_simple_plot, lw=1.6, ls=":", color="#7f8c8d", label=r"Simple $\mu(x)=x/(1+x)$")
        ax.plot(x_plot, mu_single_plot, lw=1.6, ls="-.", color="#d35400", label=r"Single 1D band (excluded $9\sigma$)")
        ax.set_xscale("log")
        ax.set_xlabel(r"$x = g_{\mathrm{obs}} / a_0$", fontsize=11)
        ax.set_ylabel(r"Interpolation function $\mu(x)$", fontsize=11)
        ax.set_title("VCG V11.1 — 1D High-Branch Interpolation Function vs Empirical MOND", fontsize=11.5)
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(frameon=True, fontsize=9.5)
        fig.tight_layout()
        out_fig = os.path.join(os.path.dirname(__file__), "..", "figures", "fig01_mu_high_branch.png")
        fig.savefig(out_fig)
        plt.close(fig)

    return {
        "prefactor_Omega_per_M1": round(prefactor, 6),
        "M1_required_for_OmegaL_0p685": round(M1_req, 2),
        "M1_mcgaugh": round(M1_mcgaugh, 2),
        "Omega_VCG_mcgaugh": round(Om_mcgaugh, 3),
        "M1_1D_ensemble": round(M1_ens, 2),
        "Omega_VCG_1D_ensemble": round(Om_ens, 3),
        "f_UV_percent_at_250a0": round(f_uv_exact * 100.0, 4),
        "RC100_z1_dilution_sigma": round(sig_z1_dil, 2),
        "RC100_z2_dilution_sigma": round(sig_z2_dil, 2),
        "RC100_combined_preference_sigma": round(rc100_sigma, 2),
        "E_Lambda_meV": round(E_LAMBDA_EV * 1e3, 3),
        "l0_um": round(L0_M * 1e6, 2),
        "xi_coincidence_AU_not_derivation": round(xi_coinc_AU, 0),
    }

def main():
    print("=" * 72)
    print("SCRIPT 01 — 1D HIGH-BRANCH SPECTRUM & VACUUM DARK ENERGY (VCG V11.1)")
    print("=" * 72)
    res = run_and_return(make_plot=True)
    for k, v in res.items():
        print(f"  {k:<36}: {v}")

if __name__ == "__main__":
    main()
