#!/usr/bin/env python3
"""Note V78, tour 28 : contrôles ajoutés après coup, une fois le résultat du script 78 connu.

    python scripts/79_tour28_controles_v78.py    # environ 2 min 30
Sortie : results/tour28_controles_apres_coup_v78.json

1. Rayons exacts lus sur les courbes. 2. Échantillon réaliste : masses étalées de 0,2 dex et séparations mélangées.
3. Ce qui limite le test : champ externe, incertitude sur LCDM, nombre de paires pour 3 et 5 sigma. 4. LCDM : un halo commun ou deux halos.
5. Autre comparaison : la paire contre une seule galaxie deux fois plus lourde.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour28_controles_apres_coup_v78.json")
_s = importlib.util.spec_from_file_location("pa78", os.path.join(BASE, "scripts", "78_tour28_paires_v78.py"))
C = importlib.util.module_from_spec(_s)
sys.modules["pa78"] = C                                             # needed to send its functions to the worker processes
_s.loader.exec_module(C)
S, B, P, T, LEG, W = C.S, C.B, C.P, C.T, C.LEG, C.W
REF = (C.MB, C.LMS, C.LMH)
D = {"100_300": (100.0, 150.0, 200.0, 250.0, 300.0), "true_separations": (120.0, 170.0, 220.0, 280.0, 350.0, 450.0, 600.0, 850.0)}


def set_mass(x):
    C.MB, C.LMH = REF[0] * 10**x, float(S.m200("blue", np.array([REF[1] + x]))[0])


def _curves(a):
    """Pair and sum of two singles, for one mass shift, separation, model and external field."""
    x, d, model, le = a
    set_mass(x)
    e = 10**le
    o = (B.proj(C.pair(model, d, e), S.RT), B.proj(2 * C.off_centre(C.single(model, e), 0.5 * d), S.RT))
    set_mass(0.0)
    return a, o


def separation_weights(ds):
    """Share of true pairs (projected 100 to 300 kpc, 300 km/s) in each cell of true separation."""
    s, x = np.r_[0, np.geomspace(1e-3, 2, 4000)], np.linspace(0.1, 0.3, 161)
    r = np.hypot(x[:, None], s[None])
    w = r ** -C.F["gamma"] * x[:, None] * np.gradient(s)[None] * (r < C.F["limit_mpc"])
    b = np.r_[0.1, np.sqrt(np.array(ds[1:]) * np.array(ds[:-1])) / 1e3, 1.0]
    h = np.histogram(r.ravel(), b, weights=w.ravel())[0]
    return h / h.sum()


def stacks(pool):
    ds = sorted(set(D["100_300"]) | set(D["true_separations"]))
    jobs = [(float(x), d, m, float(le)) for x in P_X for d in ds for m in ("MOND", "VCG", "LCDM") for le in (LEG if m != "LCDM" else (-2.0,))]
    res = dict(pool.imap_unordered(_curves, jobs, chunksize=8))
    out = {}
    for n, dd in D.items():
        w = separation_weights(dd) if n == "true_separations" else np.array(dd) ** 0.3 / np.sum(np.array(dd) ** 0.3)
        out[n] = {}
        for m in ("MOND", "VCG", "LCDM"):
            q, sg = [], []
            for le in (LEG if m != "LCDM" else (-2.0,)):
                a = sum(wx * wd * res[(float(x), d, m, float(le))][0] for x, wx in zip(P_X, B.W5) for d, wd in zip(dd, w))
                b = sum(wx * wd * res[(float(x), d, m, float(le))][1] for x, wx in zip(P_X, B.W5) for d, wd in zip(dd, w))
                q.append(a / b)
                sg.append(b)
            out[n][m] = {"q": q, "single": sg[0 if m == "LCDM" else int(np.argmin(np.abs(LEG + 2)))]}
        out[n]["weights"] = w.tolist()
    return out


P_X = B.R["mass_width_dex"] * B.X5


def crossing(m, e=0.01):
    r = np.geomspace(500, 900, 400)
    q = C.q_curve(m, 200.0, e, r)
    i = np.flatnonzero(q < 0.95)
    return float(np.interp(0.95, q[i[-1]:i[-1] + 2], r[i[-1]:i[-1] + 2]))


def needed(t, f0, z, **k):
    """Number of pairs for a given significance (both directions), Rubin sources."""
    g = T.source_gain()
    n = np.geomspace(300, 3e6, 60)
    o = {}
    for a, b in (("MOND", "LCDM"), ("VCG", "LCDM")):
        v = np.maximum.accumulate([C.Test(t, x, f0, gain=g, **k).both(a, b)["min"] for x in n])
        o[f"{a}_vs_{b}"] = float(np.exp(np.interp(z, v, np.log(n)))) if v[-1] > z else None
    return o


def twice_as_heavy(r):
    """Pair over ONE galaxy with twice the baryons, at the same place (centre)."""
    o = {}
    for m in ("MOND", "VCG", "LCDM"):
        p = B.proj(C.pair(m, 200.0, 0.01), r)
        lms = float(S.lms_of_mgal(math.log10(2 * REF[0])))
        C.MB, C.LMH = 2 * REF[0], float(S.m200("blue", np.array([lms]))[0])
        one = B.proj(C.single(m, 0.01), r)
        if m == "LCDM":
            o["halo_ratio_for_twice_the_baryons"] = 10 ** (C.LMH - REF[2])
        C.MB, C.LMH = REF[0], REF[2]
        o[m] = dict(zip([str(int(q)) for q in r], (p / one).tolist()))
    o["MOND_by_external_field"] = {}
    for e in (0.001, 0.01, 0.03, 0.1):
        p = B.proj(C.pair("MOND", 200.0, e), r)
        C.MB = 2 * REF[0]
        one = B.proj(C.single("MOND", e), r)
        C.MB = REF[0]
        o["MOND_by_external_field"][str(e)] = dict(zip([str(int(q)) for q in r], (p / one).tolist()))
    return o


def main():
    f0 = C.projection(300.0)["false"]
    n = C.counts()["now"]
    g = T.source_gain() * W["pairs_gain_rubin"]
    r = np.array([200.0, 300.0, 500.0, 700.0])
    with mp.get_context("fork").Pool(2) as pool:
        t0 = C.tables(pool, 200.0)
        st = stacks(pool)
    o = {"script": "scripts/79_tour28_controles_v78.py", "vcg_back_to_0.95_kpc": crossing("VCG")}
    m = {k: C.pair(k, 200.0, 0.01) for k in ("MOND", "VCG", "LCDM")}
    s = {k: 2 * C.off_centre(C.single(k, 0.01), 100.0) for k in m}
    o["mass_ratio_in_spheres"] = {k: {str(int(x)): float(np.interp(math.log(x), S.LG, m[k] / s[k])) for x in (200, 300, 500, 1000, 3000)} for k in m}
    o["realistic_sample"] = {}
    for k, t in st.items():
        z = {a: C.summary(t, a) for a in ("MOND", "VCG", "LCDM")}
        o["realistic_sample"][k] = {"weights": t["weights"], "q": z, "power_now": C.powers(t, n, f0), "power_rubin": C.powers(t, n, f0, g), "power_rubin_0.03_field_0.1_dex": C.powers(t, n, f0, g, lcdm=(1.02, 0.03), e_sigma=0.1)}
    o["realistic_curves"] = {"r_kpc": S.RT.tolist(), **{a: np.asarray(st["true_separations"][a]["q"][0 if a == "LCDM" else 8]).tolist() for a in ("MOND", "VCG", "LCDM")}}
    lim = {}
    for es in (0.4, 0.2, 0.1):
        for sl in (0.09, 0.03):
            lim[f"field_{es}_lcdm_{sl}"] = C.powers(t0, n, f0, g, lcdm=(1.02, sl), e_sigma=es)["MOND_vs_LCDM"]
    o["what_limits_mond"] = lim
    a = C.Test(t0, n, f0, gain=g)
    y = a.signal("LCDM", (0, 0)) * np.ones(len(a.lr))
    o["mond_escape"] = {"fit_shift_in_log10_e": _escape(a, y, t0)}
    o["pairs_needed_rubin"] = {f"{z}_sigma_{k}": needed(t0, f0, z, **q) for z in (3, 5) for k, q in (("official", {}), ("lcdm_0.03_field_0.1", {"lcdm": (1.02, 0.03), "e_sigma": 0.1}))}
    o["lcdm_centre"] = {str(c): C.powers(t0, n, f0, g, lcdm=(c, 0.09))["MOND_vs_LCDM"] for c in (0.92, 1.0, 1.02)}
    o["pairs_if_300_kms_instead_of_160"] = n * math.erf(300 / 130 / math.sqrt(2)) / math.erf(160 / 130 / math.sqrt(2))
    o["against_one_galaxy_twice_as_heavy"] = twice_as_heavy(r)
    o["mond_q_by_external_field"] = {str(e): dict(zip([str(int(x)) for x in r], C.q_curve("MOND", 200.0, e, r).tolist())) for e in (0.001, 0.01, 0.03, 0.1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps({k: v for k, v in o.items() if k != "realistic_curves"}, indent=1))


def _escape(a, y, t):
    """External field chosen by MOND when it has to imitate LCDM."""
    from scipy.optimize import least_squares
    s = np.interp(a.lr, S.LRT, t["LCDM"]["single"])
    w = np.linalg.inv(np.linalg.cholesky(a.C / np.outer(s, s) + a.floor**2 * np.outer(y, y) * a.c))
    b = min((least_squares(lambda p: np.r_[w @ (y - a.signal("MOND", p)), p], (u, 0), diff_step=1e-3, x_scale=0.5) for u in np.linspace(-3, 3, 9)), key=lambda q: q.cost)
    return float(a.es * b.x[0])


if __name__ == "__main__":
    main()
