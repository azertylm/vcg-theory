"""
02_form_s_khronon_relativity.py
-------------------------------
Verifies the relativistic Form S khronometric sector (Blas+11 sound speed,
E_sc vs p_sc, PPN, Solar System cross-relation, 1-loop naturalness, Eot-Wash & GW170817).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from vcg_constants import (
    C_KMS, C_SI, G_SI, HBAR, EV_J, M_PL_RED_GEV, MSUN_KG, AU_M, A0_SI, L0_M
)

def cs_khronon_over_c(c2, mu_0, k_xi=0.0, alpha_nu=1e-9):
    c14_eff = alpha_nu + ((1.0 + k_xi**2)**(-2)) * 2.0 * (1.0 - mu_0)
    cs2 = c2 * (2.0 - c14_eff) / (c14_eff * (2.0 + 3.0 * c2))
    return np.sqrt(cs2)

def run_and_return(make_plot=True):
    alpha_nu = 1e-9
    c2_bench = 2.0e-3
    cs_uv   = float(cs_khronon_over_c(c2_bench, 0.01, k_xi=1e4, alpha_nu=alpha_nu))
    cs_cmb  = float(cs_khronon_over_c(c2_bench, 0.92, k_xi=0.0, alpha_nu=alpha_nu))
    cs_cos  = float(cs_khronon_over_c(c2_bench, 0.05, k_xi=0.0, alpha_nu=alpha_nu))
    cs_kids = float(cs_khronon_over_c(c2_bench, 0.009, k_xi=0.0, alpha_nu=alpha_nu))

    E_sc = float(M_PL_RED_GEV * ((alpha_nu * c2_bench)**0.25))
    p_sc = float(M_PL_RED_GEV * (alpha_nu**0.75) * (c2_bench**(-0.25)))
    kxi_ch = np.sqrt(np.sqrt(2.0 / c2_bench) - 1.0)
    lam_ch_8200 = float(2.0 * np.pi * 8200.0 / kxi_ch)
    m_xi_eV = HBAR * C_SI / (8200.0 * AU_M * EV_J)
    dc14_1loop = float((c2_bench / (16.0 * np.pi**2)) * np.log(E_sc * 1e9 / m_xi_eV))

    xi_min_m = 8200.0 * AU_M
    eotwash_supp = float((L0_M / xi_min_m)**4)
    gw170817_quad_supp = float((30e3 / xi_min_m)**2)

    if make_plot:
        fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=160)
        xi_AU = 10000.0
        lam_AU = np.logspace(1, 10, 500)
        k_xi = 2.0 * np.pi * xi_AU / lam_AU
        for c2, col, lbl in [(6e-4, "#2980b9", r"$c_2 = 6\times 10^{-4}$"),
                             (2e-3, "#27ae60", r"$c_2 = 2\times 10^{-3}$"),
                             (5.3e-3, "#c0392b", r"$c_2 = 5.3\times 10^{-3}$")]:
            cs_vals = cs_khronon_over_c(c2, 0.05, k_xi=k_xi, alpha_nu=alpha_nu)
            ax.plot(lam_AU, cs_vals, lw=2.2, color=col, label=lbl)
        ax.axhline(1.0, color="black", ls="--", lw=1.2, label=r"$c_s = c$ (Cherenkov threshold)")
        ax.axvline(xi_AU, color="gray", ls=":", lw=1.2, label=r"$\lambda = \xi = 10^4\ \mathrm{AU}$")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel(r"Wavelength $\lambda$ (AU)", fontsize=11)
        ax.set_ylabel(r"Khronon sound speed $c_s(\lambda) / c$", fontsize=11)
        ax.set_title(r"VCG V11.1 — Scale-Dependent Khronon Speed ($\alpha_{\mathrm{nu}}=10^{-9}$, $\mu=0.05$)", fontsize=11)
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(frameon=True, fontsize=9)
        fig.tight_layout()
        out_fig = os.path.join(os.path.dirname(__file__), "..", "figures", "fig02_khronon_speed.png")
        fig.savefig(out_fig)
        plt.close(fig)

    return {
        "benchmark_alpha_nu": alpha_nu,
        "benchmark_c2": c2_bench,
        "abs_alpha2_PPN": alpha_nu / 2.0,
        "cs_UV_over_c": round(cs_uv, 1),
        "cs_CMB_over_c": round(cs_cmb, 4),
        "cs_cosmo_over_c": round(cs_cos, 5),
        "cs_cosmo_kms": round(cs_cos * C_KMS, 1),
        "cs_KiDS_kms": round(cs_kids * C_KMS, 1),
        "E_sc_GeV": float(f"{E_sc:.3e}"),
        "p_sc_GeV": float(f"{p_sc:.3e}"),
        "Cherenkov_threshold_AU_at_xi8200": round(lam_ch_8200, 1),
        "delta_c14_1loop": float(f"{dc14_1loop:.3e}"),
        "EotWash_suppression_88um": float(f"{eotwash_supp:.3e}"),
        "GW170817_quadrupole_suppression": float(f"{gw170817_quad_supp:.3e}"),
    }

def main():
    print("=" * 72)
    print("SCRIPT 02 — FORM S KHRONOMETRIC RELATIVITY & QUANTUM STABILITY (V11.1)")
    print("=" * 72)
    res = run_and_return(make_plot=True)
    for k, v in res.items():
        print(f"  {k:<36}: {v}")

if __name__ == "__main__":
    main()
