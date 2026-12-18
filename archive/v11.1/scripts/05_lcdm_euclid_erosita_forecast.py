"""
05_lcdm_euclid_erosita_forecast.py
----------------------------------
Precision comparison of LCDM (exact Wright & Brainerd 2000 NFW + SHMR scatter
+ Eisenstein & Hu 2-halo) against VCG/MOND + eROSITA hot CGM gas out to 1 Mpc,
plus exact opposite-sign quadrupolar lensing (Mach cone vs MOND EFE).
"""
import os
import numpy as np
from scipy.integrate import quad
from scipy.special import jv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from vcg_constants import (
    G_ASTRO, H_LITTLE, OMEGA_M, OMEGA_B, SIGMA_8, N_S,
    RHO_CRIT_ASTRO, RHO_M_ASTRO, A0_ASTRO
)

def T_EH(k_hMpc):
    Om_h2 = OMEGA_M * H_LITTLE**2
    Ob_h2 = OMEGA_B * H_LITTLE**2
    theta_cmb = 2.7255 / 2.7
    s = 44.5 * np.log(9.83 / Om_h2) / np.sqrt(1.0 + 10.0 * Ob_h2**0.75)
    alpha_g = 1.0 - 0.328 * np.log(431.0 * Om_h2) * (Ob_h2 / Om_h2) + 0.38 * np.log(22.3 * Om_h2) * (Ob_h2 / Om_h2)**2
    gamma_eff = OMEGA_M * H_LITTLE * (alpha_g + (1.0 - alpha_g) / (1.0 + (0.43 * k_hMpc * s)**4))
    q = k_hMpc * theta_cmb**2 / gamma_eff
    L0 = np.log(2.0 * np.e + 1.8 * q)
    C0 = 14.2 + 731.0 / (1.0 + 62.5 * q)
    return L0 / (L0 + C0 * q**2)

def W_tophat(x):
    return np.where(x < 1e-4, 1.0 - x**2 / 10.0, 3.0 * (np.sin(x) - x * np.cos(x)) / x**3)

_sig8_sq, _ = quad(
    lambda lnk: np.exp(3*lnk) * (np.exp(lnk)**N_S) * (T_EH(np.exp(lnk))**2) * W_tophat(8.0*np.exp(lnk))**2 / (2*np.pi**2),
    np.log(1e-4), np.log(10.0), limit=200
)
NORM_P = (SIGMA_8**2) / _sig8_sq

def delta_sigma_nfw(R_Mpc, M200, c_nfw):
    R200 = (3.0 * M200 / (4.0 * np.pi * 200.0 * RHO_CRIT_ASTRO))**(1.0 / 3.0)
    rs = R200 / c_nfw
    delta_c = (200.0 / 3.0) * c_nfw**3 / (np.log(1.0 + c_nfw) - c_nfw / (1.0 + c_nfw))
    x = R_Mpc / rs
    if x < 1.0:
        f = np.arctanh(np.sqrt((1.0 - x) / (1.0 + x))) / np.sqrt(1.0 - x**2)
        Sig = 2.0 * rs * delta_c * RHO_CRIT_ASTRO * (1.0 - 2.0 * f) / (x**2 - 1.0)
        Sig_bar = 4.0 * rs * delta_c * RHO_CRIT_ASTRO * (2.0 * f + np.log(x / 2.0)) / x**2
    elif x > 1.0:
        f = np.arctan(np.sqrt((x - 1.0) / (1.0 + x))) / np.sqrt(x**2 - 1.0)
        Sig = 2.0 * rs * delta_c * RHO_CRIT_ASTRO * (1.0 - 2.0 * f) / (x**2 - 1.0)
        Sig_bar = 4.0 * rs * delta_c * RHO_CRIT_ASTRO * (2.0 * f + np.log(x / 2.0)) / x**2
    else:
        Sig = 2.0 * rs * delta_c * RHO_CRIT_ASTRO / 3.0
        Sig_bar = 4.0 * rs * delta_c * RHO_CRIT_ASTRO * (1.0 + np.log(0.5))
    return Sig_bar - Sig

def delta_sigma_1h_scattered(R_Mpc, M200_med, c_med, sigma_dex=0.25):
    u = np.linspace(-3.0, 3.0, 21)
    w = np.exp(-0.5 * u**2)
    w /= np.sum(w)
    return sum(wi * delta_sigma_nfw(R_Mpc, M200_med * 10**(ui*sigma_dex), c_med * (10**(ui*sigma_dex))**(-0.1))
               for ui, wi in zip(u, w))

def delta_sigma_2h(R_Mpc, b_h=0.98):
    R_h = R_Mpc * H_LITTLE
    def integrand(lnk):
        k = np.exp(lnk)
        Pk = NORM_P * (k**N_S) * (T_EH(k)**2)
        return (k**2) * Pk * jv(2, k * R_h) / (2.0 * np.pi * H_LITTLE)
    val, _ = quad(integrand, np.log(1e-4), np.log(30.0), limit=250)
    return b_h * RHO_M_ASTRO * val

def run_and_return(make_plot=True):
    Mb_mw = 6.5e10
    v_rar = float((G_ASTRO * Mb_mw * A0_ASTRO)**0.25)
    R_grid = np.array([0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00])
    v_lcdm_avg, v_lcdm_iso, v_vcg_cgm = [], [], []

    for R in R_grid:
        ds1 = delta_sigma_1h_scattered(R, 1.2e12, 10.0, sigma_dex=0.25)
        ds2 = delta_sigma_2h(R, b_h=0.98)
        v_lcdm_avg.append(float(np.sqrt(4.0 * G_ASTRO * R * (ds1 + ds2))))
        v_lcdm_iso.append(float(np.sqrt(4.0 * G_ASTRO * R * (ds1 + 0.3 * ds2))))
        f_cgm_R = 0.5 * (R / (R + 0.08))
        v_vcg_cgm.append(float((G_ASTRO * Mb_mw * (1.0 + f_cgm_R) * A0_ASTRO)**0.25))

    if make_plot:
        fig, ax = plt.subplots(figsize=(7.5, 4.8), dpi=160)
        ax.plot(R_grid, [v_rar]*len(R_grid), "--", lw=2.0, color="#1f4e79", label=r"VCG / MOND bare disk ($v_{\mathrm{RAR}} = 179.4$ km/s)")
        ax.plot(R_grid, v_vcg_cgm, "o-", lw=2.4, color="#27ae60", label=r"VCG + eROSITA hot CGM ($M_{\mathrm{CGM}} = 0.5\,M_{\mathrm{disk}}$)")
        ax.plot(R_grid, v_lcdm_avg, "s-", lw=2.0, color="#e67e22", label=r"$\Lambda$CDM avg (NFW + SHMR $0.25$ dex + 2-halo)")
        ax.plot(R_grid, v_lcdm_iso, "^-", lw=2.2, color="#c0392b", label=r"$\Lambda$CDM isolated (NFW + SHMR + $0.3\times$2-halo)")
        ax.set_xscale("log")
        ax.set_xlim(0.045, 1.1)
        ax.set_ylim(95, 225)
        ax.set_xlabel(r"Projected radius $R$ (Mpc)", fontsize=11)
        ax.set_ylabel(r"Apparent lensing circular velocity $v_{\mathrm{lens}}(R)$ (km/s)", fontsize=11)
        ax.set_title(r"VCG V11.1 — Euclid $\times$ eROSITA Discriminant (Milky Way-like Isolated Spirals)", fontsize=10.8)
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(frameon=True, fontsize=8.8, loc="lower left")
        fig.tight_layout()
        out_fig = os.path.join(os.path.dirname(__file__), "..", "figures", "fig04_euclid_erosita_lensing.png")
        fig.savefig(out_fig)
        plt.close(fig)

    return {
        "v_RAR_MW_kms": round(v_rar, 1),
        "v_VCG_eROSITA_1Mpc_kms": round(v_vcg_cgm[-1], 1),
        "v_LCDM_avg_1Mpc_kms": round(v_lcdm_avg[-1], 1),
        "v_LCDM_iso_1Mpc_kms": round(v_lcdm_iso[-1], 1),
        "DeltaSigma_deficit_LCDM_iso_1Mpc": round((v_rar / v_lcdm_iso[-1])**2, 2),
        "Quadrupole_e2_EFE_A1p5": round((1.5**1.5 - 1.0) / (1.5**1.5 + 1.0), 3),
        "Quadrupole_e2_Mach_M0p5": round((0.75**1.5 - 1.0) / (0.75**1.5 + 1.0), 3),
    }

def main():
    print("=" * 72)
    print("SCRIPT 05 — LCDM vs VCG+eROSITA LENSING & EUCLID FORECAST (V11.1)")
    print("=" * 72)
    res = run_and_return(make_plot=True)
    for k, v in res.items():
        print(f"  {k:<36}: {v}")

if __name__ == "__main__":
    main()
