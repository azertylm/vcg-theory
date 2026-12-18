"""Recalcul des chiffres des Notes 5, 6 et 7 du lot VCG_Reflexions_V41 (annexes Python des notes).

Calculs assistés par IA, non relus par des pairs. Ne pas utiliser python -I.
Chaque contrôle compare une valeur recalculée à celle imprimée dans la note (tolérance relative explicite).
Les constantes physiques viennent des annexes des notes (CODATA / Planck 2018 : H0 lu dans constants.yaml,
Omega_m = 0,315 et Omega_cdm = 0,264 repris de l'annexe de la Note 5). La Note 4 (lentillage) ne contient aucun calcul.

Usage : python scripts/verify_notes_v41.py      -> écrit results/notes_v41_checks.json
"""
import hashlib
import json
import os
import sys

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "notes_v41_checks.json")

G, C, MSUN = 6.67430e-11, 2.99792458e8, 1.98847e30
AU, PC = 1.495978707e11, 3.085677581e16
KPC, MPC = 1e3 * PC, 1e6 * PC
YR = 365.25 * 86400.0
GYR = 1e9 * YR
OMEGA_M, OMEGA_CDM = 0.315, 0.264                      # Note 5, annexe (Planck 2018)
RHO_DM_SOLAR = 0.3 * (1e9 * 1.602176634e-19 / C ** 2) * 1e6   # 0,3 GeV/cm^3 en kg/m^3


def _h0_si():
    c = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))
    return c["v40_2"]["h0_km_s_mpc"] * 1e3 / MPC, c["fundamental_constants"]["a0_2d_si"]


def mdot_michel_k2(M, rho_inf, x_inf):
    """Accrétion de Michel pour K(Q) = K2 (Q - Q0)^2 (annexe de la Note 5)."""
    q_inf = 1.0 + x_inf
    roots = np.roots([1.0, 0.0, -4.0 * q_inf ** 2, 3.0 * q_inf ** 2])
    q_c = min(r.real for r in roots if abs(r.imag) < 1e-10 and r.real > q_inf)
    r_c = q_c ** 3 / (2.0 * (q_c - 1.0) * q_inf ** 2)
    dimless = (2.0 * q_inf / (q_inf ** 2 - 1.0)) * r_c ** 2 * (q_c - 1.0) / np.sqrt(2.0 * r_c)
    return 4.0 * np.pi * (G * M / C ** 2) ** 2 * rho_inf * C * dimless


def run():
    H0, a0 = _h0_si()
    checks = []

    def chk(note, label, computed, printed, rtol):
        ok = bool(abs(computed - printed) <= rtol * abs(printed))
        checks.append({"note": note, "label": label, "computed": float(computed), "printed_in_note": printed, "rtol": rtol, "match": ok})

    # Note 5, §2.4 : fenêtre (alpha, lambda) à beta = 0
    for eps, a_p, l_s, l_m in [(0.05, 0.02500, 0.02632, 0.03509), (0.10, 0.05000, 0.05556, 0.07407), (0.13, 0.06500, 0.07471, 0.09962)]:
        a = ((4 + eps) - np.sqrt((4 + eps) ** 2 - 16 * eps)) / 4.0
        chk(5, f"BBN {eps:.0%} alpha_max", a, a_p, 2e-3)
        chk(5, f"BBN {eps:.0%} lambda au sommet", a / (1 - 2 * a), l_s, 2e-3)
        chk(5, f"BBN {eps:.0%} lambda_max", 2 * eps / (3 * (1 - eps)), l_m, 2e-3)
    # Note 5, §3.1 : contrainte CMB sur dQ0/Q0 (H0 de constants.yaml n'intervient pas ici)
    for z, w, x0_p, cad_p in [(1100.0, 1e-2, 1.51e-11, 3.89e-6), (1100.0, 1e-3, 1.50e-12, 1.22e-6),
                              (3400.0, 1e-2, 5.14e-13, 7.17e-7), (3400.0, 1e-3, 5.09e-14, 2.26e-7)]:
        x_ref = 2 * w / (1 - w)
        x0 = x_ref / (1 + z) ** 3
        chk(5, f"CMB z={z:.0f} w<={w:g} dQ0/Q0", x0, x0_p, 1e-2)
        chk(5, f"CMB z={z:.0f} w<={w:g} c_ad(0)/c", np.sqrt(x0 / (1 + x0)), cad_p, 1e-2)
    # Note 5, §3.2 : vides cosmiques (H0 = 67,4 de constants.yaml)
    for R, d, phi_p, cs_p in [(10.0, -0.7, 8.36e-7, 274.0), (20.0, -0.8, 3.82e-6, 586.0), (40.0, -0.8, 1.53e-5, 1172.0)]:
        phi = -(3 / 4) * OMEGA_M * (H0 * R * MPC / C) ** 2 * d
        chk(5, f"vide R={R:.0f} Mpc Phi/c^2", phi, phi_p, 1e-2)
        chk(5, f"vide R={R:.0f} Mpc |c_ad| (km/s)", np.sqrt(phi) * C / 1e3, cs_p, 1e-2)
    # Note 5, §4.2 : accrétion de Michel
    rho_cdm0 = OMEGA_CDM * 3 * H0 ** 2 / (8 * np.pi * G)
    for name, M, rho, x0, mdot_p in [("Sgr A* CMB doux", 4.3e6 * MSUN, RHO_DM_SOLAR, 1.514e-11, 1.27e-4),
                                     ("Sgr A* CMB strict", 4.3e6 * MSUN, RHO_DM_SOLAR, 5.089e-14, 3.79e-2),
                                     ("M87* rho_DM,sol CMB doux", 6.5e9 * MSUN, RHO_DM_SOLAR, 1.514e-11, 2.91e2),
                                     ("M87* rho_DM,sol CMB strict", 6.5e9 * MSUN, RHO_DM_SOLAR, 5.089e-14, 8.65e4),
                                     ("M87* rho_CDM,0 CMB strict", 6.5e9 * MSUN, rho_cdm0, 5.089e-14, 3.65e-1)]:
        chk(5, f"Mdot Michel {name} (Msun/an)", mdot_michel_k2(M, rho, x0) * YR / MSUN, mdot_p, 3e-2)
    # Note 6, §3-4 : Saturne, Branche A, borne pulsar
    g_sat = G * MSUN / (9.54 * AU) ** 2
    chk(6, "g_N(Saturne) (m/s^2)", g_sat, 6.5e-5, 2e-2)
    chk(6, "Branche A 40 pc en UA", 40.0 * PC / AU, 8.25e6, 1e-2)
    chk(6, "alpha < alpha_1_max/4 (pulsar)", 4.0e-5 / 4.0, 1.0e-5, 1e-9)
    # Note 7, §4 : cH0/6 selon H0 (valeurs imprimées : 1,09e-10 pour Planck, 1,13e-10 pour H0 = 70)
    chk(7, "cH0/6, H0 = 67,4 (m/s^2)", C * (67.4e3 / MPC) / 6.0, 1.09e-10, 1e-2)
    chk(7, "cH0/6, H0 = 70 (m/s^2)", C * (70.0e3 / MPC) / 6.0, 1.13e-10, 1e-2)

    payload = {"script": "scripts/verify_notes_v41.py", "n_checks": len(checks), "n_match": sum(c["match"] for c in checks),
               "a0_repo_si": a0, "cH0_over_6_vs_a0_repo": C * H0 / 6.0 / a0,
               "scope": "annexes Python des Notes 5, 6 et 7 ; la Note 4 n'a aucun calcul ; aucun chiffre des Notes 1-3 ni 8",
               "checks": checks}
    payload["payload_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return payload


def main():
    p = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(p, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for c in p["checks"]:
        if not c["match"]:
            print(f"ÉCART note {c['note']} : {c['label']} : recalculé {c['computed']:.4g} vs note {c['printed_in_note']:.4g}")
    print(f"{p['n_match']}/{p['n_checks']} chiffres des notes reproduits ; cH0/6 / a0(repo) = {p['cH0_over_6_vs_a0_repo']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
