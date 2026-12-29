#!/usr/bin/env python3
"""Round 46 (note V96), part B: the 60 bursts really compared by Marani et al. 1999, read from their figure 2.

No burst lies beyond the largest ratio found ; the number expected beyond it, for f = 1, gives the 95 percent limit (3 / expected).
This holds whatever the ordinary scatter, which can only add cases.
Usage: python3 scripts/127_tour46_figure_v96.py   (about 2 min)
"""
import csv, importlib.util, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t126", os.path.join(ROOT, "scripts", "126_tour46_ulysses_v96.py"))
U = importlib.util.module_from_spec(_s); _s.loader.exec_module(U)


def ratios():
    r = list(csv.DictReader(l for l in open(os.path.join(ROOT, "data/literature/marani1999_fig2.csv")) if not l.startswith("#")))
    d = np.array([float(x["log10_batse"]) - float(x["log10_ulysses"]) for x in r])
    return d - np.median(d), float(10 ** np.median(d))


def main():
    d, med = ratios(); xmax = float(10 ** np.max(np.abs(d))); s = np.sort(np.abs(d))
    out = {"marks": len(d), "median_ratio": med, "scatter_dex": float(np.std(d)), "one_sigma_percent": [100 * (10 ** float(np.quantile(d, q)) - 1) for q in (0.16, 0.84)],
           "largest_ratio": xmax, "second_largest": float(10 ** s[-2]), "beyond_3.5": int(np.sum(np.abs(d) > math.log10(3.5))), "gaussian_expected_beyond_largest": float(len(d) * math.erfc(s[-1] / np.std(d) / math.sqrt(2)))}
    g = U.T.bursts(3000); n = U.B["compared"]; R = U.Y["rules"]
    out["real_limits"] = {str(k): {f"{m:g}": U.limit(n * U.depth(m, xmax, k, g)) for m in U.B["masses_g"]} for k in U.B["sizes"] + ["variability"]}
    inside = [f"{m:g}" for m in U.B["masses_g"] if R["masses_g"][0] <= m <= R["masses_g"][1]]
    out["odds_move"] = all(out["real_limits"][str(k)][m] < R["f_max"] for k in R["sizes"] for m in inside)
    return out


if __name__ == "__main__":
    r = main()
    json.dump(r, open(os.path.join(ROOT, "results", "tour46_figure_v96.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
