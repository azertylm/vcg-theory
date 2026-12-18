"""
04_obstructions_catalog.py
--------------------------
Quantitative verification of key mechanisms in the VCG V11.1 Catalog of 23 Obstructions.
"""
import numpy as np
from vcg_constants import G_ASTRO, G_CGS, C_KMS, C_CGS, A0_ASTRO, RHO_DM_ASTRO, MPC_CM

def run_and_return():
    phi_gal, phi_cl = 2.4e-6, 3.3e-5
    dbi_gap = ((700.0 - 1.0) / 0.09) / (phi_cl / phi_gal)

    u0, eps_sat = 0.529, 7.0e-5
    y_z1 = 8.0 * (u0 / np.sqrt(1.0 - u0**2))
    barrier_z1 = eps_sat * (1.0 - y_z1 / np.sqrt(1.0 + y_z1**2))

    Mb_MW = 6.5e10
    g_obs_1Mpc = np.sqrt(A0_ASTRO * G_ASTRO * Mb_MW) / 1.0
    d_ddm_1Mpc_over_r = (g_obs_1Mpc / (4.0 * np.pi * G_ASTRO)) / (1.09 * RHO_DM_ASTRO)

    Sigma_crit = (C_CGS**2) / (4.0 * np.pi * G_CGS * (693.0 * MPC_CM))
    rc_over_re_max = float(np.sqrt(Sigma_crit / 4.0))

    g_kids_mw = G_ASTRO * Mb_MW / A0_ASTRO
    g_kids_dw = G_ASTRO * 3.0e9 / A0_ASTRO
    g_sig8 = 1.40e-3

    return {
        "Result57_DBI_cluster_vs_KiDS_gap": round(dbi_gap, 1),
        "Result58_DBI2_z1_barrier_over_PhiGal": round(barrier_z1 / phi_gal, 2),
        "Result65A_DDM_dipole_d_over_r_at_1Mpc": round(d_ddm_1Mpc_over_r, 1),
        "Result71_CompactBaryons_SigmaCrit_cgs": round(Sigma_crit, 3),
        "Result71_CompactBaryons_max_Rc_over_RE": round(rc_over_re_max, 3),
        "Result75_sigma8_over_KiDS_MW_acc_ratio": round(g_sig8 / g_kids_mw, 1),
        "Result75_sigma8_over_KiDS_Dwarf_acc_ratio": round(g_sig8 / g_kids_dw, 1),
    }

def main():
    print("=" * 72)
    print("SCRIPT 04 — CATALOG OF 23 QUANTITATIVE OBSTRUCTIONS (VCG V11.1)")
    print("=" * 72)
    res = run_and_return()
    for k, v in res.items():
        print(f"  {k:<42}: {v}")

if __name__ == "__main__":
    main()
