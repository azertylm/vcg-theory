#!/usr/bin/env python3
"""Note V44, tour 18, contrôles ajoutés après avoir vu les résultats du script 58 (section 37). Ils ne comptent pas pour le verdict.

    python scripts/59_tour18_controles_v44.py        # environ 30 min
Sortie : results/tour18_controles_v44.json

1. Théorie appliquée aux seuls couples à plus de 5 kau (zone 0,5-2 kau strictement newtonienne).   2. Mêmes couples, vitesses DR3 puis DR4.
3. Qualité de l'ajustement newtonien (histogrammes contre témoins).   4. Chaînes plus longues.
"""
import importlib.util
import json
import os
import sys
from multiprocessing import Pool

import numpy as np
from scipy.spatial import cKDTree

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour18_controles_v44.json")
_s = importlib.util.spec_from_file_location("mesure58", os.path.join(BASE, "scripts", "58_tour18_binaires_mesure_v44.py"))
S = importlib.util.module_from_spec(_s)
sys.modules["mesure58"] = S
_s.loader.exec_module(S)
B, R18 = S.B, S.R18


def common_pairs():
    """Pairs of the DR4 list found in El-Badry et al. (2021), with DR4 then DR3 velocities (same masses and separations)."""
    e = np.load(os.path.join(B.CACHE, "elbadry_match.npz"))
    z = np.load(os.path.join(BASE, R18["dr4_pairs"]["file"]))
    g = [z[f"phot_g_mean_mag{i}"].astype(float) for i in (1, 2)]
    th = z["s_kAU"].astype(float) * 1000 / z["d_pc"].astype(float)
    f = lambda t, a, b: np.column_stack([np.log(t) / 2e-3, np.minimum(a, b) / 0.03, np.maximum(a, b) / 0.03])  # noqa: E731
    dist, j = cKDTree(f(e["theta"], e["g1"], e["g2"])).query(f(th, *g))
    d4 = B.load_dr4(True)
    vc = z["v_circ"].astype(float)
    s3 = e["sig_kms"][j] / vc
    ok = (dist < 1.5) & (s3 < 0.25)
    a = {k: v[ok] for k, v in d4.items()}
    b = {**a, "v": e["v_kms"][j][ok] / vc[ok], "sig": s3[ok]}
    b["ceil"] = np.sqrt(S.MD["selection_ceiling_msun"] / b["M"]) + 2 * b["sig"]
    keep = (a["v"] < a["ceil"]) & (b["v"] < b["ceil"]) & (a["v"] > 0) & (b["v"] > 0)
    return {k: v[keep] for k, v in a.items()}, {k: v[keep] for k, v in b.items()}


_D = {}


def job(a):
    kind, sample, theory = a
    d = B.select(_D[sample], B.OFFICIAL)
    tab = B.tables(theory)
    if kind == "window":
        r = S.WindowFit(d, tab, [5, 20]).profile()
    elif kind == "plain":
        r = B.Fit(d, tab).profile()
    else:
        f = B.Fit(d, tab)
        r = S.mcmc(f, f.maximise(f.start())[0], n=14000, burn=2500)
    r["n"] = int(len(d["s"]))
    r.pop("curve", None)
    return f"{kind}_{sample}_{theory}", r


def goodness(n=60, seed=180):
    """Histogram of the velocities of DR4 against catalogues drawn from the best Newtonian fit."""
    d = B.select(_D["dr4"], B.OFFICIAL)
    tab = B.tables("simple")
    f = B.Fit(d, tab)
    th = f.maximise(f.start(), 0.0)[0]
    rng = np.random.default_rng(seed)
    nu = th[0] * d["M"] ** th[1]
    q = {**{k: d[k] for k in ("s", "M", "d")}, "sig": d["sig"] / nu, "ceil": d["ceil"] / nu}
    e = np.concatenate([np.arange(0, 1.6, 0.1), [2.0, 5.0]])
    out = {"theta_newton": [float(x) for x in th]}
    m = [B.mock(q, tab, int(np.argmin(abs(tab["amps"]))), rng, th[:-1])["v"] * nu for _ in range(n)]
    for lab, k in (("0.5_2", d["s"] < 2), ("5_20", d["s"] >= 5)):
        o = np.histogram(d["v"][k], e)[0]
        h = np.array([np.histogram(x[k], e)[0] for x in m])
        mu = h.mean(0)
        c = lambda y: float(((y - mu) ** 2 / mu).sum())  # noqa: E731
        cm = np.array([c(y) for y in h])
        out[lab] = {"edges": e.tolist(), "observed": o.tolist(), "expected": np.round(mu, 1).tolist(), "chi2": c(o), "bins": len(mu), "mock_chi2_mean": float(cm.mean()), "fraction_of_mocks_worse": float(np.mean(cm >= c(o)))}
    return out


def literature(alpha_vcg=0.176, simple=0.1928):
    """Published values on the scale of alpha, their distance to Newton (0), to the VCG at 9.5 kau (0.176) and to full MOND (1)."""
    out = {}
    for k, v in R18["published"].items():
        if "gamma_g" in v:
            a = (v["gamma_g"] ** 0.5 - 1) / simple
            up = dn = v["err"] / (2 * v["gamma_g"] ** 0.5) / simple
        else:
            a, up, dn = v["alpha"], v["up"], v["down"]
        z = lambda x: float((x - a) / (up if x > a else dn))  # noqa: E731
        out[k] = {"alpha": float(a), "up": float(up), "down": float(dn), "data": v["data"], "reviewed": v["reviewed"], "sigma_to_newton": z(0), "sigma_to_vcg_9.5": z(alpha_vcg), "sigma_to_mond": z(1)}
    c, b = out["chae2023"], out["banik2024"]
    out["gap_chae_banik_sigma"] = float((c["alpha"] - b["alpha"]) / (c["down"] ** 2 + b["up"] ** 2) ** 0.5)
    return out


def main():
    a, b = common_pairs()
    _D.update(dr4=B.load_dr4(True), dr3=S.load_dr3(), common_dr4=a, common_dr3=b)
    jobs = [("window", s, t) for s in ("dr4", "dr3") for t in ("simple", "9.5")] + [("plain", s, t) for s in ("common_dr4", "common_dr3") for t in ("simple", "9.5")] + [("mcmc", "dr4", t) for t in ("simple", "9.5")]
    with Pool(2) as p:
        res = dict(p.map(job, jobs, chunksize=1))
    return {"script": "scripts/59_tour18_controles_v44.py", "status": "added after the results of script 58", "fits": res, "goodness": goodness(), "literature": literature()}


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o["fits"].items():
        print(k, {x: (np.round(y, 3).tolist() if isinstance(y, (list, float)) else y) for x, y in v.items()})
    print(json.dumps({k: o[k] for k in ("goodness", "literature")}))
