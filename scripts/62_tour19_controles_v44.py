#!/usr/bin/env python3
"""Note V44, tour 19 : contrôles ajoutés après coup (section 40). Pourquoi LCDM perd-il, et que valent les deux phases de la VCG ?

    python scripts/62_tour19_controles_v44.py        # environ 2 min
Sortie : results/tour19_controles_v44.json
"""
import importlib.util
import json
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour19_controles_v44.json")
_s = importlib.util.spec_from_file_location("rb60", os.path.join(BASE, "scripts", "60_tour19_rouges_bleues_v44.py"))
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)
REF = dict(S.R19)


def data(types=S.TYPES, lo=50.0, hi=800.0, **k):
    d = S.Data(lo, hi)
    if k:
        for c in d.c:
            b = next(x for x in S.K.load(c["type"]) if x["bin"] == c["bin"])
            c["R"], c["y"], c["P"] = S.K.cut(b, hi, rmin=lo, **k)
            c["C"] = np.linalg.inv(c["P"])
    d.c = [c for c in d.c if c["type"] in types]
    d.n = sum(len(c["R"]) for c in d.c)
    return d


FULL = S.Data()


class One(S.Model):
    """Same model restricted to one galaxy type (the other one is absent from the data)."""

    def __init__(self, name, d, **k):
        super().__init__(name, d, **k)
        self.h = ({(c["type"], c["bin"]): S.halo_centre(c["type"], c["lms"]) for c in FULL.c} | self.h)

    def parts(self, u):
        return {t: v for t, v in super().parts(u).items() if np.any(v[0])}


def run(d, names=S.NAMES, prior=None, **k):
    S.R19 = dict(REF, **(prior or {}))
    f = {n: One(n, d, **k).fit() for n in names}
    S.R19 = REF
    o = {n: {q: x[q] for q in ("lnZ", "chi2", "n_points", "p_value", "b_two_halo", "ess") + (("c_ratio", "log10_m200c") if "c_ratio" in x else ())} for n, x in f.items()}
    r = {"fits": o, "order": sorted(o, key=lambda n: -o[n]["lnZ"])}
    if "MOND" in o:
        r.update({n + "-MOND": o[n]["lnZ"] - o["MOND"]["lnZ"] for n in o if n != "MOND"})
    return r


def residuals(name, d):
    """Mean of (V_obs - V_model) / V_model over the three bins at the best fit, per type and radius."""
    m = S.Model(name, d)
    f = m.fit(4000)
    v = m.curves(np.array(f["mode"]))
    o = {}
    for t in S.TYPES:
        q = [0.5 * np.log(c["y"] / (x[0] + f["b_two_halo"][t] * c["t2"])) for c, x in zip(d.c, v) if c["type"] == t]
        w = [4 * c["y"] ** 2 / np.diag(c["C"]) for c in d.c if c["type"] == t]
        o[t] = (np.sum([a * b for a, b in zip(q, w)], 0) / np.sum(w, 0)).tolist()
    return o


def main():
    d = data()
    wide = {"common_mass_prior_dex": 0.5, "red_blue_prior_dex": [0.5, 0.5, 0.5]}
    out = {"script": "scripts/62_tour19_controles_v44.py", "R_kpc": d.c[0]["R"].tolist()}
    out["free_halo_masses"] = run(d, prior=wide)
    out["concentration_prior_0.30"] = run(d, prior={"concentration_prior_dex": 0.30})
    out["two_halo_up_to_3"] = run(d, bmax=3.0)
    out["all_three_relaxed"] = run(d, prior=dict(wide, concentration_prior_dex=0.30), bmax=3.0)
    out["blue_only"] = run(data(("LTG",)), names=S.NAMES + ("mu2D",))
    out["red_only"] = run(data(("ETG",)), names=S.NAMES + ("mu2D",))
    out["with_points_under_50"] = run(data(lo=0.0))
    out["systematics_uncorrelated"] = run(data(syst="diag"))
    out["diagonal_noise"] = run(data(diag=True))
    out["residuals"] = {n: residuals(n, d) for n in S.NAMES}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, r in o.items():
        if isinstance(r, dict) and "fits" in r:
            print(k, r["order"], {n: "%+.2f" % r[n] for n in r if n.endswith("-MOND")}, {n: (round(x["chi2"], 1), x["n_points"], round(x["p_value"], 4), round(x["ess"]), [round(v, 2) for v in x["b_two_halo"].values()], round(x.get("c_ratio", [0])[0], 2)) for n, x in r["fits"].items()})
    print(o["R_kpc"], json.dumps(o["residuals"]))
