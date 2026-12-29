#!/usr/bin/env python3
"""Round 45 (note V95): post-hoc controls. Nothing here was announced before the calculation ; marked with a star in the note.

Usage: python3 scripts/125_tour45_controles_v95.py   (about 6 min)
"""
import importlib.util, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "scripts", fn)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


A, B = _load("t122", "122_tour45_facteurs_j_v95.py"), _load("t124", "124_tour45_sursauts_v95.py")
F = A.F


def dwarfs(n=200, seed=9):
    """does any change of J of the same size break the verdict ?"""
    d = F.load(); new, rows, _ = A.redo(d["names"], d["logj"]); done = np.array([str(x) in rows for x in d["names"]]); diff = (new - d["logj"])[done]
    rng = np.random.default_rng(seed); T0 = d["bb"].astype(float); r = []
    for _ in range(n):
        lj = d["logj"].copy(); lj[done] += rng.permutation(diff)                                       # the same changes, given to other galaxies
        T = F.shift(T0, lj - d["logj"]); r.append((F.duel(T)["S_over_C"], F.shuffled(T, lj, 200, int(rng.integers(1e9)))["p"]))
    r = np.array(r); base = d["logj"].copy(); base[done] += np.median(diff)
    keep = [i for i in range(50) if str(d["names"][i]) != "Willman_1"]; Tn = F.shift(T0, new - d["logj"])
    return {"change_of_J_dex": {"median": float(np.median(diff)), "scatter": float(np.std(diff))},
            "same_changes_given_at_random": {"S_over_C_median": float(np.median(r[:, 0])), "S_over_C_16_84": [float(v) for v in np.quantile(r[:, 0], [0.16, 0.84])], "share_below_official": float(np.mean(r[:, 0] <= A.test(d, new)["S_over_C"])),
                                             "share_that_keep_the_verdict": float(np.mean((r[:, 0] >= 20) & (r[:, 1] <= 0.01)))},
            "same_median_change_for_all": A.test(d, base), "recipe_raised_to_match_well_measured": A.test(d, np.where(done, new - np.median([r["new"] - r["old"] for r in rows.values() if r["error_dex_on_J"] < 0.5]), new)), "without_willman_1": {"S_over_C": F.duel(Tn[keep])["S_over_C"], "TS": F.peak(Tn[keep])[0], "p": F.shuffled(Tn[keep], new[keep], 2000)["p"]}}


def bursts():
    D = B.D; g = B.bursts(3000); n = D["bright"]["number"]; pick = lambda g: {k: v[g["quality"] >= np.quantile(g["quality"], 0.7)] for k, v in g.items()}; b = pick(g); out = {}
    ev = lambda M, b, base, k, cal: float(n * B.mean_depth(M, b, base, k, cal, nmc=300).mean())
    out["baseline_3e22"] = {name: {str(k): ev(3e22, b, base, k, 0.05) for k in (1.0, 10.0)} for name, base in (("1.5e6_km", 1.5e6), ("3e6_km", 3e6), ("1_au", 1.496e8))}
    out["calibration_3e22"] = {str(c): ev(3e22, b, 1.5e6, 1.0, c) for c in (0.0, 0.02, 0.05, 0.10)}
    e = D["existing"]; r = lambda c: 5 * math.hypot(c, e["noise"])
    out["existing_1e22_by_calibration"] = {str(c): float(e["number"] * B.mean_depth(1e22, g, 1.5e6, 1.0, ratio=r(c), nmc=600).mean()) for c in (0.0, 0.10, 0.20)}
    ratio = lambda q: 2 * (q - 1) / (q + 1)
    out["existing_one_au_per_1000_bursts"] = {f"{M:g}": {f"ratio_{q}_k_{k:g}": float(1000 * B.mean_depth(M, g, 1.496e8, k, ratio=ratio(q), nmc=600).mean()) for q in (3.5, 6.0) for k in (1.0, 10.0)} for M in (1e22, 3e22, 1e23, 3.5e23)}
    pop = {}
    for name, (z, slope) in {"short_closer": (0.3, 1.5), "short_much_closer": (0.2, 1.5)}.items():
        old = D["short"]["z_median"], D["trigger"]["slope"]; D["short"]["z_median"], D["trigger"]["slope"] = z, slope
        h = pick(B.bursts(3000)); pop[name] = {str(k): ev(3e22, h, 1.5e6, k, 0.05) for k in (1.0, 10.0)}; D["short"]["z_median"], D["trigger"]["slope"] = old
    out["other_populations_3e22"] = pop
    return out


if __name__ == "__main__":
    res = {"dwarfs": dwarfs(), "bursts": bursts()}
    json.dump(res, open(os.path.join(ROOT, "results", "tour45_controles_v95.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
