#!/usr/bin/env python3
"""Note V84, tour 34 : contrôles ajoutés après coup, une fois le résultat connu.

    python scripts/92_tour34_controles_v84.py    # environ 12 min, deux processus
Sortie : results/tour34_controles_apres_coup_v84.json

1. Que vaut l'avance mesurée ? Quarante univers fictifs par modèle, réglages tirés dans tout l'a priori. 2. L'échantillon mélange des galaxies de masses
différentes : ce mélange aplatit-il assez le signal de LCDM ? 3. Concentration plus libre.
"""
import importlib.util
import json
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.hermite_e import hermegauss

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour34_controles_apres_coup_v84.json")
_s = importlib.util.spec_from_file_location("bl91", os.path.join(BASE, "scripts", "91_tour34_bleues_v84.py"))
E = importlib.util.module_from_spec(_s)
sys.modules["bl91"] = E
_s.loader.exec_module(E)
with open(E.OUT, encoding="utf-8") as fh:
    RES = json.load(fh)
FORM = "mult" if RES["part_a"]["form"] == "mult" else "additive"
X, WX = hermegauss(5)
WX = WX / WX.sum()
N = 40


class Spread(E.Blue):
    """Lens masses spread around the mean (log-normal, dex); every mass is averaged at fixed g_bar, as in the published stack."""

    def __init__(self, *a, width=0.3, **k):
        super().__init__(*a, **k)
        self.width = width

    def model(self, o):
        out = 0.0
        for x, w in zip(X, WX):
            out = out + w * super().model({**o, "lmg": np.clip(o["lmg"] + self.width * x, E.GLM[0], E.GLM[-1])})
        return out


def job(a):
    k = a[0]
    if k == "spread":
        return a, E.C.nested(Spread(a[1], E.profile(), form=FORM, width=a[2]))
    if k == "conc":
        return a, E.C.nested(E.Blue("LCDM", E.profile(), form=FORM, conc=a[1]))
    _, truth, seed = a
    G = E.Blue(truth, E.profile(), form=FORM)
    rng = np.random.default_rng(9000 + seed)
    y = G.model(G.values(rng.standard_normal((1, len(G.p)))))[0] + np.linalg.cholesky(G.d["C"]) @ rng.standard_normal(len(G.d["C"]))
    z = {n: E.Blue(n, {**G.d, "y": y}, form=FORM).fit(n=3000, polish=2, starts=600)["lnZ"] for n in ("LCDM", "VCG")}
    return a, z["VCG"] - z["LCDM"]


def main():
    E.prepare()
    js = [("spread", n, w) for w in (0.3, 0.4) for n in E.NAMES] + [("conc", c) for c in (0.15, 0.20, 0.40)] + [("draw", t, s) for t in ("LCDM", "VCG") for s in range(N)]
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.imap_unordered(job, js, chunksize=1))
    obs = RES["blue"]["official_nested"]["d_VL"]
    zv = RES["fits"][f"nested|VCG|official|{RES['part_a']['form']}"]["lnZ"]
    o = {"script": "scripts/92_tour34_controles_v84.py", "observed_d_VL": obs, "draws": {}}
    for t in ("LCDM", "VCG"):
        d = np.array([q[("draw", t, s)] for s in range(N)])
        o["draws"][t] = {"mean": float(d.mean()), "std": float(d.std(ddof=1)), "p16_p84": np.percentile(d, (16, 84)).tolist(), "min": float(d.min()), "max": float(d.max()), "n_above_observed": int(np.sum(d >= obs)), "n_below_observed": int(np.sum(d <= obs)),
                         "n_near_observed": int(np.sum(np.abs(d - obs) < 1)), "n": N, "all": np.round(np.sort(d), 2).tolist()}
    o["mass_spread"] = {str(w): E.gaps({n: q[("spread", n, w)]["lnZ"] for n in E.NAMES}) | {"LCDM_conc": q[("spread", "LCDM", w)]["posterior"]["conc"]} for w in (0.3, 0.4)}
    o["concentration_prior"] = {str(c): {"d_VL": zv - q[("conc", c)]["lnZ"], "conc": q[("conc", c)]["posterior"]["conc"]} for c in (0.15, 0.20, 0.40)}
    return o


if __name__ == "__main__":
    r = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(r, fh, indent=1)
    print(json.dumps(r))
