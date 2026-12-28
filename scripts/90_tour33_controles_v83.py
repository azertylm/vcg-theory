#!/usr/bin/env python3
"""Note V83, tour 33 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/90_tour33_controles_v83.py    # environ 8 min, deux processus
Sortie : results/tour33_controles_apres_coup_v83.json

La forme de la fuite décide du verdict (multiplicative ou additive). 1. Duel avec la fuite additive. 2. Forme laissée libre : la fuite croît avec la masse
de la lentille comme M^k, k entre 0 et 1. 3. Ce que vaut l'écart d'évidence, sur données fictives. 4. Ce qui fait le mauvais chi2 de MOND à réglages fixés.
"""
import importlib.util
import json
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour33_controles_apres_coup_v83.json")
_s = importlib.util.spec_from_file_location("co89", os.path.join(BASE, "scripts", "89_tour33_concentration_v83.py"))
C = importlib.util.module_from_spec(_s)
sys.modules["co89"] = C
_s.loader.exec_module(C)
with open(C.OUT_C, encoding="utf-8") as fh:
    AUX = json.load(fh)
C._AUX.update({k: AUX[k] for k in ("leak", "env")})
REF = C.li("injection_spec")["curves"][0]["lmb"]


class Scaled(C.Fit):
    """Additive leakage that grows with the lens mass as M^k, k uniform between 0 and 1."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.p += ["k"]

    def values(self, u):
        o = super().values(u)
        o["k"] = norm.cdf(np.atleast_2d(u)[:, self.p.index("k")])
        return o

    def curve(self, i, o, dm=0.0):
        c = self.d["curves"][i]
        y = super(C.Fit, self).curve(i, o, dm)
        x = np.log(c["R"] / C.PIV)[None]
        return y + (o["leak1"] * 10 ** (o["k"] * (c["lmb"] - REF)))[:, None] * np.exp(o["leak2"][:, None] * x)


def make(n, form, conc=None):
    if form == "additive":
        return C.build(n, "all+additive", conc, C._AUX)
    if form == "mult":
        return C.build(n, "all", conc, C._AUX)
    ex = n == "LCDM"
    return Scaled(n, C.P.kids(*C.R["range_kpc"]), leak=AUX["leak"]["add"], env_prior=AUX["env"][f"{n}|{ex}|{conc}"]["env"], conc=conc, expelled=ex)


def job(a):
    k = a[0]
    if k == "nested":
        return a, C.nested(make(a[1], a[2]))
    if k == "conc":
        r = make("LCDM", a[1], C.WIDE if a[2] else None).fit(n=8000, polish=5)
        return a, {x: r[x] for x in ("lnZ", "ess", "chi2_per_n")} | {"conc": r["posterior"]["conc"], "k": r["posterior"].get("k")}
    if k == "fixed":
        d = C.P.kids(*C.R["range_kpc"])
        e = AUX["env"]["MOND|False|None"]["env"]
        o = {"gas+leak+env": {"mode": "official", "leak": AUX["leak"]["mult"], "env_prior": e}, "leak+env": {"mode": "none", "leak": AUX["leak"]["mult"], "env_prior": e}, "gas": {"mode": "official"}, "none": {"mode": "none"}}[a[1]]
        f = C.Fit("MOND", d, **o)
        return a, float(f.chi2(np.zeros((1, len(f.p))))[0][0]) / len(d["y"])
    _, truth, seed = a
    G = make(truth, "mult")
    y = G.predict(np.zeros((1, len(G.p))))[0][0] + np.linalg.cholesky(G.d["C"]) @ np.random.default_rng(500 + seed).standard_normal(len(G.d["y"]))
    z = {}
    for n in ("LCDM", "MOND"):
        f = make(n, "mult")
        f.d = {**f.d, "y": y}
        z[n] = f.fit(n=3000, polish=2, starts=600)["lnZ"]
    return a, z["LCDM"] - z["MOND"]


def main():
    C.P.halo_grid(), C.P.X66.tables(), C.W.boost("MOND"), C.W.boost("mu2D")
    js = [("nested", n, f) for f in ("additive", "scaled") for n in C.NAMES] + [("conc", "scaled", w) for w in (False, True)] + [("fixed", x) for x in ("gas+leak+env", "leak+env", "gas", "none")]
    js += [("draw", t, s) for t in ("LCDM", "MOND") for s in range(6)]
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(job, js, chunksize=1))
    with open(C.OUT, encoding="utf-8") as fh:
        res = json.load(fh)
    o = {"script": "scripts/90_tour33_controles_v83.py", "duel": {"mult": res["duel"] | {n: res["fits"][f"nested|{n}|all|None"]["lnZ"] for n in C.NAMES}}}
    for f in ("additive", "scaled"):
        z = {n: q[("nested", n, f)]["lnZ"] for n in C.NAMES}
        o["duel"][f] = {"d_LM": z["LCDM"] - z["MOND"], "d_LV": z["LCDM"] - z["VCG"], "d_VM": z["VCG"] - z["MOND"]} | z
    o["concentration"] = {"mult": res["concentration"]["all"], "additive": res["concentration"]["all+additive"], "scaled": {("wide" if w else "narrow"): q[("conc", "scaled", w)]["conc"] for w in (False, True)}}
    o["anomaly"] = {f: {w: C.anomaly(v[w]) for w in v} for f, v in o["concentration"].items()}
    o["mass_index_of_the_leak"] = {n: q[("nested", n, "scaled")]["posterior"]["k"] for n in C.NAMES}
    o["posterior_scaled"] = {n: q[("nested", n, "scaled")]["posterior"] for n in C.NAMES}
    o["mond_chi2_fixed_per_n"] = {x: q[("fixed", x)] for x in ("gas+leak+env", "leak+env", "gas", "none")}
    o["power"] = {f"{t}_true": {"d_LM": [q[("draw", t, s)] for s in range(6)], "mean": float(np.mean([q[("draw", t, s)] for s in range(6)]))} for t in ("LCDM", "MOND")}
    return o


if __name__ == "__main__":
    r = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(r, fh, indent=1)
    print(json.dumps(r, indent=1))
