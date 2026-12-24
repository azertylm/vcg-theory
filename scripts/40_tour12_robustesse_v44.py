#!/usr/bin/env python3
"""Note V44, tour 12 : contrôles ajoutés après coup au résultat du script 39 (section 25).

Hors audit (environ 10 min). Demande les sorties des scripts 37 et 39.
A. fsigma8 de c2 et de w0wa aux meilleurs ajustements, par deux méthodes (CLASS, puis équation de croissance résolue à part).
B. Bord sum m_nu = 0 : -2 ln P exact de LCDM et de c2 pour plusieurs masses, autres paramètres réajustés par l'émulateur.
C. Part des chaînes au-dessus de 0,059 eV (ordre normal) et 0,10 eV (ordre inversé).
Sortie : results/tour12_robustesse_v44.json
"""
import importlib.util
import json
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t12duel", os.path.join(BASE, "scripts", "39_tour12_duel_v44.py"))
D = importlib.util.module_from_spec(_s)
_s.loader.exec_module(D)
T = D.T
OUT = os.path.join(BASE, "results", "tour12_robustesse_v44.json")


def ode_fs8(om, w0, wa, c2, s8_ref, a_ref=0.02):
    """f sigma_8(z) from D'' + (2 + dlnH/dx) D' = 1.5 (8 pi G_N rho_m/3H^2) D; normalised to sigma_8 today. om = Omega_m/(1+1.5 c2)."""
    from scipy.integrate import solve_ivp
    b = 1 + 1.5 * c2

    def rhs(x, y):
        a = np.exp(x)
        de = (1 - om) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))
        E2 = om * a**-3 + de
        w = w0 + wa * (1 - a)
        q = -1.5 * (om * a**-3 + (1 + w) * de) / E2
        return [y[1], -(2 + q) * y[1] + 1.5 * b * om * a**-3 / E2 * y[0]]
    p = (-0.5 + np.sqrt(0.25 + 6 * b)) / 2
    s = solve_ivp(rhs, (np.log(a_ref), 0), [1, p], rtol=1e-9, atol=1e-12, dense_output=True)
    y = s.sol(-np.log(1 + T.ZGRID))
    return s8_ref * y[1] / s.y[0, -1]


def main():
    D.setup()
    with open(D.OUT, encoding="utf-8") as f:
        r = json.load(f)
    rd = float(np.load(os.path.join(T.OUT, "fiducial.npz"))["rd"])
    out = {"script": "scripts/40_tour12_robustesse_v44.py", "planned": False, "A_fsigma8": {}, "B_edge": {}, "C_masses": {}}
    lk = {m: D.Like(m, D.DATA["P"], "libre") for m in ("LCDM", "c2", "w0wa")}
    best = {}
    x = None
    for m in lk:
        best[m] = D.optimise(lk[m], [D.start(lk[m])] + ([D.start(lk[m], x, lk["LCDM"])] if x is not None else []))[1]
        x = best["LCDM"]
    # A
    g = {}
    for m in ("c2", "w0wa"):
        u, _ = lk[m].split(best[m])
        par = T.CEN[lk[m].fam] + T.HALF[lk[m].fam] * u[0]
        v = T.vectors(lk[m].fam, par, rd)
        p = dict(zip(lk[m].names, par))
        w0, wa, c2 = (p["w_p"] - T.WP * p["wa_fld"], p["wa_fld"], 0.0) if m == "w0wa" else (-1.0, 0.0, p["c2_khronon"])
        g[m] = {"class": v["fs8_grid"], "ode": ode_fs8(v["der"][6], w0, wa, c2, v["der"][1])}
        out["A_fsigma8"][m] = {"class": v["fs8_grid"].tolist(), "ode": g[m]["ode"].tolist(), "sigma8": float(v["der"][1]), "Omega_m": float(v["der"][2]),
                               "H0": float(100 * v["der"][0]), "omega_m": float(v["der"][2] * v["der"][0] ** 2)}
    out["A_fsigma8"]["z"] = T.ZGRID.tolist()
    out["A_fsigma8"]["ratio_minus_1"] = {k: (g["c2"][k] / g["w0wa"][k] - 1).tolist() for k in ("class", "ode")}
    print(json.dumps(out["A_fsigma8"]["ratio_minus_1"]), {m: out["A_fsigma8"][m]["omega_m"] for m in g}, flush=True)
    # B
    for m in ("LCDM", "c2"):
        res = []
        for mass in (0.0, 0.01, 0.02, 0.03, 0.06):
            k = D.Like(m, D.DATA["P"], "fixe")
            i = k.names.index("sum_mnu")
            k.u0[i] = (mass - T.CEN["c2"][i]) / T.HALF["c2"][i]
            val, y = D.optimise(k, [D.start(k)])
            res.append([mass, val, k.exact(y)])
            print(m, res[-1], flush=True)
        out["B_edge"][m] = res
    e = {m: min(q[2] for q in out["B_edge"][m]) for m in out["B_edge"]}
    out["B_edge"]["exact_gain_c2_free_mass"] = e["LCDM"] - e["c2"]
    # C
    for name, m in (("P_libre_LCDM", "LCDM"), ("P_libre_c2", "c2"), ("P_libre_w0wa", "w0wa")):
        z = np.load(os.path.join(D.CHAINDIR, name + ".npz"), allow_pickle=False)
        p = lk[m].par(lk[m].split(z["x"])[0])
        k = np.ones(len(z["x"]), bool) if m != "c2" else p["c2_khronon"] >= 0
        s = p["sum_mnu"][k]
        out["C_masses"][m] = {"above_0.059": float(np.mean(s > 0.059)), "above_0.10": float(np.mean(s > 0.10)), "upper95": D.C11.quant(s, 0.95)}
    print(out["C_masses"], r["C_chains"]["P"]["libre"]["c2"]["mnu_95_c2_positive"], out["B_edge"]["exact_gain_c2_free_mass"])
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
