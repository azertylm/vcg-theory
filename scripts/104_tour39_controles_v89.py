#!/usr/bin/env python3
"""Note V89, tour 39 : contrôles faits APRÈS avoir vu les résultats des scripts 101 à 103.

    python scripts/104_tour39_controles_v89.py            # environ 12 min
Sortie : results/tour39_controles_v89.json

1. Volet B : balayage fin des écarts d'énergie, et pente de la température lue avec l'accélération (Newton demande 1).
2. Volet C : a_Lambda libre en plus de n ; famille à n = 2 fixé et a_Lambda libre ; résidus sans corrélation.
3. Volet E : passage par l'ajustement complet du tour 18 (étoiles cachées comprises) au lieu des médianes.
4. Volet H : autre filtre (sphère pleine, seuil 0,51), qui demande des rides moins hautes.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour39_controles_v89.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


V, S, B = _mod("t101", "101_tour39_vide_v89.py"), _mod("t102", "102_tour39_sparc_v89.py"), _mod("t103", "103_tour39_trous_noirs_v89.py")


def fine_scan():
    q = V.Q["vacuum"]
    vs, xs = [x * 1000 / V.C for x in q["speeds_km_s"]], np.array(q["a_over_a0"])
    gaps = np.geomspace(2, 100, 60)
    t = np.array([[[V.reading(E, *V.orbit(x * V.A0 / V.A_LAMBDA, v)) for x in xs] for v in vs] for E in gaps]) - 1
    sp = (t.max(1) / t.min(1) - 1).max(1)
    i = int(np.argmin(sp))
    slope = np.polyfit(np.log(xs), np.log(t[i]).T, 1)[0]
    sl = np.array([np.polyfit(np.log(xs), np.log(np.maximum(z, 1e-12)).T, 1)[0].mean() for z in t])
    return {"best_gap": float(gaps[i]), "smallest_spread": float(sp[i]), "slope_with_acceleration_at_best": slope.tolist(), "newton_needs": 1.0, "reading_over_a_at_best_200_km_s": (t[i, 2] / (xs * V.A0 / V.A_LAMBDA)).tolist(), "gaps": gaps.tolist(), "spread": sp.tolist(), "mean_slope": sl.tolist()}


def sparc_job(kind):
    S.start()
    lim = lambda x, a, b: math.exp(np.clip(x, a, b))                           # noqa: E731
    al0 = S.AL = V.A_LAMBDA / 1e-10                                          # reset : the same worker may have just run another job

    def tot(al, n, s, t):
        S.AL = al
        return S.total("vacuum", n, s, t)
    if kind == "two_free":
        f = lambda q: tot(lim(q[0], -4, 4), lim(q[1], -1, 3), lim(q[2], -8, 0), lim(q[3], -8, 0))    # noqa: E731
        x0 = [math.log(1.5), math.log(2.5), -3, -2.1]
    elif kind == "standard_n2":
        f = lambda q: tot(lim(q[0], -4, 4), 2.0, lim(q[1], -8, 0), lim(q[2], -8, 0))                 # noqa: E731
        x0 = [math.log(1.2), -3, -2.1]
    elif kind == "vacuum_h73":
        f = lambda q: tot(al0 * 73.0 / 67.4, lim(q[0], -1, 3), lim(q[1], -8, 0), lim(q[2], -8, 0))   # noqa: E731
        x0 = [math.log(6), -3, -2.1]
    elif kind == "vacuum_other_start":                                       # is there a second minimum at small n ?
        f = lambda q: tot(al0, lim(q[0], -1, 3), lim(q[1], -8, 0), lim(q[2], -8, 0))                 # noqa: E731
        x0 = [math.log(1.5), -3, -1.5]
    else:                                                                    # no correlation between points
        law = kind.split("_")[-1]
        f = lambda q: S.total(law, lim(q[0], -4, 4), lim(q[1], -8, 0), 1e-4)                         # noqa: E731
        x0 = [math.log(S.LAWS[law][1]), -2.1]
    sx = np.array([x0] + [[y + (0.4 if i == j else 0) for j, y in enumerate(x0)] for i in range(len(x0))])
    r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 3e-3, "fatol": 0.05, "maxiter": 300, "initial_simplex": sx})
    return kind, {"m2lnL": float(r.fun), "x": [math.exp(z) for z in r.x], "evals": int(r.nfev)}


def simple_gn(x):
    return x * x / (1 + x)


def binaries():
    """Round-18 amplitude A (1 = 'simple' law with the galactic field) turned into a speed excess at 10 kau, 1 Msun."""
    q = V.Q["binaries"]
    gi, ge = V.GMSUN / (10e3 * V.AU) ** 2 / V.A0, q["galactic_field"] / V.A0
    g0 = V.gn_law
    V.gn_law = lambda n, x: simple_gn(np.asarray(x, float)) if n == "simple" else g0(n, x)
    e = {n: {"with_field": float(V.boost(gi, k, ge)[0]) - 1, "without_field": float(V.boost(gi, k, 0)[0]) - 1} for n, k in (("simple", "simple"), ("milgrom1999", "family1"), ("standard", "family2"), ("n4", "family4"), ("mcgaugh", "mcgaugh"))}
    V.gn_law = g0
    with open(os.path.join(BASE, "results", "tour39_vide_v89.json"), encoding="utf-8") as fh:
        t = json.load(fh)["binaries"]["round18_full_model"]
    o = {"excess": e}
    for k, d in t.items():
        m, s = d["A"] * e["simple"]["with_field"], d["sigma"] * e["simple"]["with_field"]
        o[k] = {"excess": m, "err": s, "newton_sigma": m / s, "sigma": {n: {w: (m - x[w]) / s for w in x} for n, x in e.items()}}
    return o


def top_hat():
    """Real-space top-hat filter, linear threshold 0.51 on the smoothed density contrast, same Press-Schechter count."""
    from scipy.optimize import brentq
    from scipy.special import erfc

    def area(beta, w):
        x = np.linspace(-6, 6, 4001) * w
        p = np.exp(-x * x / (2 * w * w)) / (math.sqrt(2 * math.pi) * w)
        kr = np.geomspace(0.5, 6, 300)
        q = kr[:, None] * np.exp(x)[None]
        W = 3 * (np.sin(q) - q * np.cos(q)) / q**3
        z = q / math.sqrt(3)
        T = 3 * (np.sin(z) - z * np.cos(z)) / z**3
        y = np.trapezoid(16 / 81 * q**4 * (W * T) ** 2 * p, x, axis=1)
        i = int(np.argmax(y))
        s = math.exp(brentq(lambda u: math.log(max(B.B["collapse_share"] * erfc(0.51 / math.sqrt(2) / math.exp(u)), 1e-300)) - math.log(beta), math.log(0.51 / 35), math.log(0.51)))
        return s * s / float(y[i]), float(kr[i])
    o = []
    for m in np.geomspace(*B.B["window_g"], 11):
        b = B.birth(m)
        for w in (0.1, 0.5):
            A, kr = area(b["energy_share"], w)
            s, om = B.snr(b["frequency_hz"] * kr, A, w)
            o.append({"mass_g": float(m), "width": w, "amplitude": A, "peak_hz": b["frequency_hz"] * kr, "omega_h2_max": om, "snr": s})
    return {"cases": o, "lowest_snr": min(x["snr"] for x in o), "mass_where_snr_exceeds_10": min((x["mass_g"] for x in o if min(y["snr"] for y in o if y["mass_g"] == x["mass_g"]) >= 10), default=None)}


def main():
    o = {"script": "scripts/104_tour39_controles_v89.py", "fine_scan": fine_scan(), "binaries": binaries(), "top_hat": top_hat()}
    with mp.get_context("fork").Pool(2) as p:
        o["sparc"] = dict(p.map(sparc_job, ["two_free", "standard_n2", "vacuum_h73", "vacuum_other_start", "uncorrelated_mcgaugh", "uncorrelated_vacuum", "uncorrelated_standard", "uncorrelated_milgrom1999"], chunksize=1))
    return o


if __name__ == "__main__":
    res = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "fine_scan"}, indent=1)[:9000])
