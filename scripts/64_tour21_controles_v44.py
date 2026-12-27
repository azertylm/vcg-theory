#!/usr/bin/env python3
"""Note V71, tour 21 : contrôles ajoutés après coup (section 43).

    python scripts/64_tour21_controles_v44.py        # environ 10 min (dynesty)
Sortie : results/tour21_controles_v44.json
1. Évidences recoupées par dynesty. 2. Le tableau 1 de Li et al. refait sur V^2, puis sur Delta Sigma, avec et sans les points au-delà
de 1 Mpc. 3. Verdict du volet A selon la masse des rouges. 4. Fourchette de masse élargie pour le volet B. 5. Le tour 19 refait avec
des rouges moins massives. 6. Tout en phi = 1, à masse des rouges imposée.
"""
import importlib.util
import json
import math
import os

import numpy as np
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour21_controles_v44.json")
_s = importlib.util.spec_from_file_location("pb63", os.path.join(BASE, "scripts", "63_tour21_profils_bruts_v44.py"))
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)


def nested(name, d):
    import dynesty
    m = S.Model(name, d)
    s = dynesty.NestedSampler(lambda u: float(m.loglike(u)[0]), lambda x: norm.ppf(np.clip(x, 1e-12, 1 - 1e-12)), m.dim, nlive=300, sample="rwalk", rstate=np.random.default_rng(4))
    s.run_nested(dlogz=0.1, print_progress=False)
    return {"lnZ": float(s.results.logz[-1]), "err": float(s.results.logzerr[-1])}


def flat_against_nfw(y, P, A, shape):
    """chi2 of a free flat curve minus chi2 of a free NFW (1 < c < 30). A maps M(RG) to the data vector, shape is the flat curve."""
    c0 = float(y @ P @ y - (shape @ P @ y) ** 2 / (shape @ P @ shape))
    best = 1e9
    for lm in np.arange(11, 14.01, 0.04):
        r2 = (3 * 10**lm / (800 * math.pi * S.RHOC)) ** (1 / 3)
        for c in np.geomspace(1, 30, 60):
            q = S.RG / r2 * c
            r = y - A @ (10**lm * (np.log1p(q) - q / (1 + q)) / (math.log1p(c) - c / (1 + c)))
            best = min(best, float(r @ P @ r))
    return {"chi2_flat": c0, "chi2_nfw": best, "delta": c0 - best, "n_points": len(y)}


def table1():
    z, out, n = np.load(S.FB), {}, S.R21["li2026"]["n_jackknife"]
    for k in ("low30", "middle40", "high30", "clean1"):
        o = {}
        for name, key, rmax in (("V2_R<1Mpc", "_v2", 1.0), ("DS_R<1Mpc", "", 1.0), ("DS_R<2Mpc", "", 2.0), ("DS_all", "", 99.0)):
            d, C = z[k + key], z[k + key + "_cov"]
            m = d[:, 0] < rmax
            R, y = d[m, 0] * 1000, d[m, 1]
            P = np.linalg.inv(C[np.ix_(m, m)]) * (n - m.sum() - 2) / (n - 1)
            if key:
                A = np.array([np.interp(math.log(x), S.LG, np.eye(len(S.LG))[i]) for x in R for i in range(len(S.LG))]).reshape(len(R), -1) * (S.G / R)[:, None]
                o[name] = flat_against_nfw(y, P, A, np.ones(len(R)))
            else:
                o[name] = flat_against_nfw(y, P, S.operator(R), 1 / R)
        o["published"] = S.R21["li2026"]["published_delta_chi2_sis_minus_nfw"][k]
        d = z[k]
        o["DS_beyond_1Mpc"] = [[float(a), float(b), float(c)] for a, b, c in d[d[:, 0] > 1]]
        out[k] = o
    return out


def round19(shift):
    """Round-19 comparison with the red baryonic masses lowered by `shift` dex; the halo priors are unchanged."""
    s = importlib.util.spec_from_file_location("rb60c", os.path.join(BASE, "scripts", "60_tour19_rouges_bleues_v44.py"))
    T = importlib.util.module_from_spec(s)
    s.loader.exec_module(T)
    d, z = T.Data(), {}
    for n in T.NAMES + ("mu2D",):
        m = T.Model(n, d)
        for c in d.c:
            c["lmb"] -= shift if c["type"] == "ETG" else 0.0
        f = m.fit(8000)
        for c in d.c:
            c["lmb"] += shift if c["type"] == "ETG" else 0.0
        z[n] = f["lnZ"]
        if n == "MOND":
            p = f["p_value"]
    return {"LCDM-MOND": z["LCDM"] - z["MOND"], "VCG-MOND": z["VCG"] - z["MOND"], "all_phi1-VCG": z["mu2D"] - z["VCG"], "p_MOND": p}


def main():
    a, out = S.data_a(), {"script": "scripts/64_tour21_controles_v44.py"}
    out["nested"] = {"A": {n: nested(n, a) for n in S.NAMES}}
    for s in ("clean1", "low30"):
        out["nested"][s] = {n: nested(n, S.data_b(s)) for n in S.NAMES + ("MOND+EFE",)}
    for s in ("kids_photometric", "injection_spec", "injection_noisy"):
        out["nested"][s] = {n: nested(n, S.data_b(s)) for n in ("LCDM", "MOND")}
    out["table1"] = table1()
    out["A_vs_red_mass"] = {}
    for q in (0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.45, 0.55):
        r = S.compare(a, names=S.NAMES, red=(q, q + 1e-4))
        out["A_vs_red_mass"][str(q)] = {k: r[k] for k in ("LCDM-MOND", "VCG-LCDM", "VCG-MOND")} | {"p_MOND": r["fits"]["MOND"]["p_value"]}
    keep = S.R21["li2026"]["log10_mstar_range"]
    S.R21["li2026"]["log10_mstar_range"] = [10.0, 11.6]
    out["wide_mass_range"] = {s: {k: v for k, v in S.compare(S.data_b(s)).items() if isinstance(v, float)} for s in ("clean1", "low30")}
    S.R21["li2026"]["log10_mstar_range"] = keep
    out["round19_vs_red_mass"] = {str(q): round19(q) for q in (0.0, 0.10, 0.20, 0.35)}
    out["A_all_phi1_minus_VCG"] = {str(q): S.Model("mu2D", a, red=(q, q + 1e-4)).fit()["lnZ"] - S.Model("VCG", a, red=(q, q + 1e-4)).fit()["lnZ"] for q in (0.0, 0.20, 0.35, 0.50)}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    r = json.load(open(S.OUT, encoding="utf-8"))
    for s, x in o["nested"].items():
        ref = r["A"]["official"]["fits"] if s == "A" else r["B"]["samples"][s]["fits"]
        print(s, {n: (round(v["lnZ"], 2), round(v["err"], 2), round(ref[n]["lnZ"], 2)) for n, v in x.items()})
    for s, x in o["table1"].items():
        print(s, {n: (round(v["delta"], 1), round(v["chi2_flat"], 1), round(v["chi2_nfw"], 1), v["n_points"]) if isinstance(v, dict) else v for n, v in x.items() if n != "DS_beyond_1Mpc"})
        print("   ", [[round(q, 2) for q in t] for t in x["DS_beyond_1Mpc"]])
    print(json.dumps(o["A_vs_red_mass"]))
    print(o["wide_mass_range"])
    print(json.dumps(o["round19_vs_red_mass"]), o["A_all_phi1_minus_VCG"])
