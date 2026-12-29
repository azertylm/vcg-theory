#!/usr/bin/env python3
"""Round 46 (note V96), parts A and C: bursts seen by both Ulysses and BATSE, after Marani et al. 1999.

A black hole on the line of sight brightens a burst for one spacecraft only. Same engine as script 124 (exact uniform disc, Planck cosmology).
Usage: python3 scripts/126_tour46_ulysses_v96.py checks | python3 scripts/126_tour46_ulysses_v96.py   (about 4 min)
"""
import importlib.util, json, math, os, sys
import numpy as np, yaml
from scipy.stats import poisson
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t124", os.path.join(ROOT, "scripts", "124_tour45_sursauts_v95.py"))
T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
Y = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round46"]
B = Y["bursts"]
for _k in ("long", "short"):
    T.D[_k].update(B[_k])
SEP = B["separation_km"]


def as_difference(x):
    """a ratio of x between the two detectors, written as the difference over the mean used by script 124"""
    return 2 * (x - 1) / (x + 1)


def depth(M, x, size, g, nmc=600):
    """mean number of cases per burst where one detector sees at least x times more than the other, if f = 1"""
    return float(T.mean_depth(M, g, SEP, size, ratio=as_difference(x), nmc=nmc).mean())


def limit(expected):
    return 3 / expected if expected > 0 else float("inf")


def background_limit(expected, b):
    """median 95 percent limit when b false cases are expected and known: median count n, then the signal excluded at 95 percent"""
    n = int(poisson.ppf(0.5, b)) if b > 0 else 0; lo, hi = 0.0, 1000.0
    for _ in range(60):
        m = 0.5 * (lo + hi); lo, hi = (m, hi) if poisson.cdf(n, m + b) > 0.05 * poisson.cdf(n, b) else (lo, m)
    return hi / expected


def checks():
    g = T.bursts(20000); one = {k: v[:1500] for k, v in g.items()}; out = {}
    out["short_share"] = float(np.mean(~g["long"]))
    # point source, far apart: the number is twice pi u_x^2 / pi times the optical depth, u_x being the distance where the brightening is x
    x = 3.0; ux = math.sqrt(2 * x / math.sqrt(x * x - 1) - 2)
    tau = np.mean([T.optical_depth(z, n=400) for z in one["z"]])
    out["point_source"] = {"value": depth(1e24, x, 1e-4, one), "expected": 2 * ux**2 * tau}
    out["zero_background"] = {"value": background_limit(1.0, 0.0), "expected": -math.log(0.05)}
    a, b = depth(1e22, 3.0, 1.0, one), 0.0
    T_sep = T.mean_depth(1e22, one, 3e8, 1.0, ratio=as_difference(3.0), nmc=600).mean()
    out["distance_does_not_matter"] = {"6e8_km": a, "3e8_km": float(T_sep)}
    return out


def main():
    g = T.bursts(3000); short = {k: v[~g["long"]] for k, v in g.items()}; ms = B["masses_g"]; lab = [f"{m:g}" for m in ms]
    out = {"mean_redshift": float(np.mean(g["z"])), "per_burst": {}, "limits": {}}
    for x in B["thresholds"]:
        for s in B["sizes"] + ["variability"]:
            out["per_burst"][f"x{x:g}_{s}"] = dict(zip(lab, (depth(m, x, s, g) for m in ms)))
    for s in (1.0, 10.0):
        out["per_burst"][f"x3_{s}_short_only"] = dict(zip(lab, (depth(m, 3.0, s, short) for m in ms)))
    for k, v in out["per_burst"].items():
        share = B["short"]["share"] if k.endswith("short_only") else 1.0
        out["limits"][k] = {str(n): {l: limit(n * share * d) for l, d in v.items()} for n in (B["compared"], B["shared"])}
    o = out["per_burst"]["x3_1.0"]; n = B["shared"]
    out["false_cases_700"] = {str(p): {l: background_limit(n * d, n * p) for l, d in o.items()} for p in B["false_rates"]}
    out["bursts_needed_for_a_tenth_at_1e23"] = 30 / o["1e+23"]
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour46_ulysses_checks_v96.json" if ck else "tour46_ulysses_v96.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
