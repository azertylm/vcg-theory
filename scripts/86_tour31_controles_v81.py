#!/usr/bin/env python3
"""Note V81, tour 31 : contrôles ajoutés après coup, une fois les résultats de KiDS et de DESI connus.

    python scripts/86_tour31_controles_v81.py          # environ 9 min, deux processus
    python scripts/86_tour31_controles_v81.py bilan    # ajoute la somme des deux jeux, sans rien refaire
Sortie : results/tour31_controles_apres_coup_v81.json

1. D'où vient le désaccord : mêmes masses que KiDS, sans les galaxies les plus lourdes, ou elles seules ? 2. Plus de gaz chaud pour MOND.
3. Satellites mal retirés. 4. Dispersion étoiles-halo. 5. KiDS avec une concentration plus libre. 6. Puissance de chaque sous-ensemble.
"""
import importlib.util
import json
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour31_controles_apres_coup_v81.json")
_s = importlib.util.spec_from_file_location("pe85", os.path.join(BASE, "scripts", "85_tour31_pente_v81.py"))
P = importlib.util.module_from_spec(_s)
sys.modules["pe85"] = P
_s.loader.exec_module(P)
R = P.R


def subset(d, keep):
    """Keep some mass bins."""
    k, c, m = 0, [], []
    for q in d["curves"]:
        n = len(q["R"])
        if keep(q):
            c.append(q)
            m += list(range(k, k + n))
        k += n
    return {**d, "curves": c, "y": d["y"][m], "C": d["C"][np.ix_(m, m)]}


def satellites(a):
    """Central signal with the satellite term of the authors multiplied by a."""
    lo, hi = R["range_kpc"]
    c, t = P.desi(lo, hi), P.desi(lo, hi, column="total")
    return {**c, "y": t["y"] - a * (t["y"] - c["y"])}


def job(a):
    name, = a
    lo, hi = R["range_kpc"]
    K, D = P.kids(lo, hi), P.desi(lo, hi)
    hot, sp = dict(R["hot_gas"]), dict(P.SP)
    kw = {}
    if name == "desi_same_masses_as_kids":
        d = subset(D, lambda q: 10.1 <= q["lmb"] <= 11.05)
    elif name == "desi_without_three_heaviest":
        d = subset(D, lambda q: q["lmb"] < 11.2)
    elif name == "desi_three_heaviest":
        d = subset(D, lambda q: q["lmb"] >= 11.2)
    elif name == "desi_without_heaviest":
        d = subset(D, lambda q: q["lmb"] < 11.5)
    elif name.startswith("desi_hot_gas_up_to_"):
        d, R["hot_gas"]["max_dex_at_11"] = D, float(name.split("_")[-1])
    elif name.startswith("desi_satellites_x"):
        d = satellites(float(name.split("x")[-1]))
    elif name.startswith("desi_scatter_"):
        d, kw = D, {"scatter": float(name.split("_")[-1])}
    elif name == "kids_concentration_0.25":
        d, P.SP["concentration_dex"] = K, 0.25
    elif name == "kids_without_lightest":
        d = subset(K, lambda q: q["lmb"] > 10.3)
    r = {n: P.Fit(n, d, **kw).fit(n=6000, polish=4) for n in P.NAMES}
    R["hot_gas"].update(hot)
    P.SP.update(sp)
    z = {n: v["lnZ"] for n, v in r.items()}
    return name, {"n_points": len(d["y"]), "LCDM_minus_MOND": z["LCDM"] - z["MOND"], "VCG_minus_MOND": z["VCG"] - z["MOND"], "LCDM_minus_VCG": z["LCDM"] - z["VCG"],
                  "chi2_per_n": {n: v["chi2_per_n"] for n, v in r.items()}, "min_ess": min(v["ess"] for v in r.values()), "MOND_hot": r["MOND"]["posterior"]["hot"], "LCDM_conc": r["LCDM"]["posterior"]["conc"]}


JOBS = ("desi_same_masses_as_kids", "desi_without_three_heaviest", "desi_three_heaviest", "desi_without_heaviest", "desi_hot_gas_up_to_0.60", "desi_hot_gas_up_to_1.00", "desi_satellites_x0.5", "desi_satellites_x1.5",
        "desi_scatter_0.05", "desi_scatter_0.30", "kids_concentration_0.25", "kids_without_lightest")


def power(a):
    """Mean gap when one model is true, on the bins that both surveys share."""
    lab, truth, seed = a
    lo, hi = R["range_kpc"]
    d = P.kids(lo, hi) if lab == "kids" else subset(P.desi(lo, hi), lambda q: 10.1 <= q["lmb"] <= 11.05)
    G = P.Fit(truth, d)
    rng = np.random.default_rng(seed)
    y = G.predict(np.zeros((1, len(G.p))))[0][0] + np.linalg.cholesky(d["C"]) @ rng.standard_normal(len(d["y"]))
    z = {n: P.Fit(n, {**d, "y": y}).fit(n=3000, polish=2, starts=600)["lnZ"] for n in ("LCDM", "MOND")}
    return a, z["LCDM"] - z["MOND"]


def both():
    """Sum of ln Z over the two independent data sets (added after the fact: no weight in the verdict)."""
    z = {}
    for k in ("kids", "desi"):
        with open(P.OUT[k], encoding="utf-8") as fh:
            z[k] = {n: v["lnZ"] for n, v in json.load(fh)["official"]["fits"].items()}
    t = {n: z["kids"][n] + z["desi"][n] for n in P.NAMES}
    with open(OUT, encoding="utf-8") as fh:
        o = json.load(fh)
    o["sum_of_both"] = {"VCG_minus_LCDM": t["VCG"] - t["LCDM"], "VCG_minus_MOND": t["VCG"] - t["MOND"], "LCDM_minus_MOND": t["LCDM"] - t["MOND"]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(o["sum_of_both"])


def main():
    P.halo_grid(), P.X66.tables()
    with mp.get_context("fork").Pool(2) as pool:
        o = {"script": "scripts/86_tour31_controles_v81.py", "variants": dict(pool.imap_unordered(job, [(n,) for n in JOBS], chunksize=1))}
        q = dict(pool.imap_unordered(power, [("desi", t, s) for t in ("LCDM", "MOND") for s in range(8)], chunksize=1))
    o["power_same_masses"] = {f"{t}_true": {"LCDM_minus_MOND_mean": float(np.mean([v for k, v in q.items() if k[1] == t])), "std": float(np.std([v for k, v in q.items() if k[1] == t]))} for t in ("LCDM", "MOND")}
    # share of the published satellite term in the total signal, bin by bin (between 50 and 800 kpc)
    lo, hi = R["range_kpc"]
    c, t = P.desi(lo, hi), P.desi(lo, hi, column="total")
    k, sh = 0, []
    for b in c["curves"]:
        n = len(b["R"])
        sh.append([b["lmb"], b["fsat"], float(np.sum(t["y"][k:k + n] - c["y"][k:k + n]) / np.sum(np.abs(t["y"][k:k + n])))])
        k += n
    o["satellite_share"] = sh
    a = P.amplitude(c)
    o["slope_same_masses"] = {"desi": P.slope_and_bend(a[(a[:, 0] >= 10.1) & (a[:, 0] <= 11.05)])["slope"], "desi_light": P.slope_and_bend(a[a[:, 0] < 11.1])["slope"]}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    for n, v in o["variants"].items():
        print(n, {k: (round(x, 2) if isinstance(x, float) else x) for k, x in v.items() if k in ("n_points", "LCDM_minus_MOND", "VCG_minus_MOND", "LCDM_minus_VCG", "min_ess")}, {k: round(x, 2) for k, x in v["chi2_per_n"].items()}, [round(x, 2) for x in v["MOND_hot"] + v["LCDM_conc"]])
    print({k: v for k, v in o.items() if k != "variants"})


if __name__ == "__main__":
    if sys.argv[1:] != ["bilan"]:
        main()
    both()
