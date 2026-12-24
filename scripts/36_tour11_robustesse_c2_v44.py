#!/usr/bin/env python3
"""Note V44, tour 11 : contrôles ajoutés après coup au résultat du script 35 (aucun n'était prévu en section 22).

Hors audit (environ 10 min). Demande les sorties des scripts 34 et 35.
A. Écart de chi2 entre le meilleur ajustement libre et LCDM, recalculé exactement : réglages de base, haute précision, halofit.
B. Supernovas DES-Dovekie ajoutées à P et S, par repondération : seul le paramètre Omega_m/(1 + 3c2/2) y intervient.
C. Ce qui porte la préférence : chi2 de chaque bloc, avec et sans c2.
Sortie : results/tour11_robustesse_c2_v44.json
"""
import importlib.util
import json
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t11c2", os.path.join(BASE, "scripts", "35_tour11_contraintes_c2_v44.py"))
C = importlib.util.module_from_spec(_s)
_s.loader.exec_module(C)
T, L = C.T, C.L
OUT = os.path.join(BASE, "results", "tour11_robustesse_c2_v44.json")
SN = os.environ.get("TOUR11_SN", "/home/claude/cosmo/sn_data/DES-Dovekie")
SETTINGS = {
    "base": {},
    "haute précision": {"l_linstep": 20, "l_logstep": 1.04, "perturbations_sampling_stepsize": 0.04, "tol_perturbations_integration": 1e-6,
                        "k_step_sub": 0.03, "k_step_super": 0.0015, "l_max_g": 18, "l_max_ur": 30, "l_max_pol_g": 18},
    "halofit": {"non_linear": "halofit"},
}


def sn_chi2():
    """chi2(Omega_m_eff) of DES-Dovekie, absolute magnitude marginalised, flat universe with constant Lambda."""
    d = np.genfromtxt(os.path.join(SN, "DES-Dovekie_HD.csv"), delimiter=",", names=True)
    z = np.load(os.path.join(SN, "covtot_inv_000.npz"), allow_pickle=False)
    n = int(z["nsn"][0]) if "nsn" in z.files else len(d)
    P = np.zeros((n, n))
    P[np.triu_indices(n)] = z["cov"]
    P = P + P.T - np.diag(np.diag(P))
    zc, zh, mu = d["zHD"], d["zHEL"], d["MU"]
    grid = np.linspace(0, zc.max() * 1.001, 4001)
    oms, out = np.linspace(0.15, 0.5, 141), []
    one = np.ones(n)
    P1 = P @ one
    for om in oms:
        inv = 1 / np.sqrt(om * (1 + grid) ** 3 + 1 - om)
        chi = np.r_[0, np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(grid))]
        r = mu - 5 * np.log10((1 + zh) * np.interp(zc, grid, chi))
        out.append(r @ P @ r - (P1 @ r) ** 2 / P1.sum())
    out = np.array(out)
    w = np.exp(-0.5 * (out - out.min()))
    m = np.sum(w * oms) / w.sum()
    return oms, out, {"n_sn": n, "Omega_m": float(m), "sigma": float(np.sqrt(np.sum(w * (oms - m) ** 2) / w.sum())), "chi2_min": float(out.min())}


def main():
    U, V = C.load()
    emu = C.Emu(U, V)
    b = C.bank(emu)
    res = {"script": "scripts/36_tour11_robustesse_c2_v44.py", "planned": False, "A_exact_delta_chi2": {}, "B_supernovae": {}, "C_blocks": {}}
    oms, sn, info = sn_chi2()
    res["B_supernovae"]["DES-Dovekie seul"] = info
    print(info, flush=True)
    for name in ("P", "S"):
        lk, l0 = C.Like(emu, C.COMBOS[name], b), C.Like(emu, C.COMBOS[name], b, fixed_c2=0.0)
        r = C.run(lk, nstep=8000, burn=2000)
        r0 = C.run(l0, nstep=4000, burn=1000)
        c2 = T.CEN[6] + T.HALF[6] * lk.split(r["x"])[0][:, 6]
        # B
        x2 = np.interp(emu.vec("der", lk.split(r["x"])[0])[:, 6], oms, sn)
        w = np.exp(-0.5 * (x2 - x2.min()))
        q = C.c2_summary(c2, w)
        x20 = np.interp(emu.vec("der", l0.split(r0["x"])[0])[:, 6], oms, sn)
        q["delta_chi2_best"] = float(np.min(-2 * r0["lp"] + x20) - np.min(-2 * r["lp"] + x2))
        q["ess_fraction"] = float(w.sum() ** 2 / (w**2).sum() / len(w))
        res["B_supernovae"][name + " + DES-Dovekie"] = q
        print(name, "+ SN", {k: round(v, 5) for k, v in q.items()}, flush=True)
        # C
        res["C_blocks"][name] = {"free_c2": {k: float(v[0]) for k, v in lk.chi2_parts(r["xbest"]).items()},
                                 "lcdm": {k: float(v[0]) for k, v in l0.chi2_parts(r0["xbest"]).items()}}
        # A
        a = {}
        for tag, e in SETTINGS.items():
            val = []
            for like, x in ((l0, r0["xbest"]), (lk, r["xbest"])):
                u = like.split(x)[0][0]
                val.append(-2 * C.exact_loglike(like, x, T.vectors(T.CEN + T.HALF * u, **e)))
            a[tag] = {"minus2lnP_lcdm": val[0], "minus2lnP_free": val[1], "delta_chi2": val[0] - val[1]}
            print(name, tag, a[tag], flush=True)
        a["émulateur"] = {"delta_chi2": float(r0["best"] - r["best"])}
        res["A_exact_delta_chi2"][name] = a
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
