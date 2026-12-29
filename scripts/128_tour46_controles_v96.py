#!/usr/bin/env python3
"""Round 46 (note V96): post-hoc controls. Nothing here was announced before the calculation ; marked with a star in the note.

Usage: python3 scripts/128_tour46_controles_v96.py   (about 6 min)
"""
import importlib.util, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t126", os.path.join(ROOT, "scripts", "126_tour46_ulysses_v96.py"))
U = importlib.util.module_from_spec(_s); _s.loader.exec_module(U)
T, B, Y = U.T, U.B, U.Y


def one_side(M, x, size, g):
    """cases where one given detector sees at least x times more"""
    return 0.5 * U.depth(M, x, size, g)


def main():
    g = T.bursts(2000); n = B["shared"]; xm = json.load(open(os.path.join(ROOT, "results", "tour46_figure_v96.json")))["largest_ratio"]; out = {}
    lo, hi = B["published_two_sigma"]
    out["marani_thresholds_60_bursts_f1_point_source"] = B["compared"] * (one_side(1e23, hi, 1e-3, g) + one_side(1e23, 1 / lo, 1e-3, g))
    z0 = T.D["long"]["z_median"], T.D["short"]["z_median"]; r = {}
    for zl, zs in ((0.5, 0.2), (1.6, 0.5)):
        T.D["long"]["z_median"], T.D["short"]["z_median"] = zl, zs; h = T.bursts(2000)
        r[str(zl)] = {f"{M:g}": {"real_60": U.limit(B["compared"] * U.depth(M, xm, 1.0, h)), "700_x3": U.limit(n * U.depth(M, 3.0, 1.0, h))} for M in (3e22, 1e23)}
    T.D["long"]["z_median"], T.D["short"]["z_median"] = z0
    out["other_redshifts"] = r
    ks = [float(k) for k in np.geomspace(0.01, 100, 9)]; out["limit_700_by_size"] = {}
    for M in (3e22, 1e23):
        L = [U.limit(n * U.depth(M, 3.0, k, g)) for k in ks]; i = max((j for j, v in enumerate(L) if v < 1), default=None)
        edge = None if i is None else ks[-1] if i == len(ks) - 1 else float(10 ** np.interp(0.0, [math.log10(L[i]), math.log10(L[i + 1])], [math.log10(ks[i]), math.log10(ks[i + 1])]))
        out["limit_700_by_size"][f"{M:g}"] = {"limits": {f"{k:.3g}": v for k, v in zip(ks, L)}, "largest_size_with_a_limit": edge}
    out["bursts_needed_for_f1"] = {f"{M:g}": {str(k): 3 / U.depth(M, 3.0, k, g) for k in (1.0, 10.0)} for M in (3e21, 1e22, 3e22, 1e23)}
    d = U.depth(1e23, 3.0, 1.0, g); out["two_percent_false_cases_1e23"] = {"two_detectors": U.background_limit(n * d, n * 0.02), "three_detectors": U.background_limit(n * d, n * 0.02**2)}
    b = Y["blazars"]; dens = sum(b["rows"].values()) / 41253
    out["blazars"] = {"density_per_deg2": dens, "expected_within_0.2": dens * math.pi * 0.04, "expected_within_0.274": dens * math.pi * 0.274**2, "inside_0.2": {p: sum(v < 0.2 for c in b[p].values() for v in c.values()) for p in ("Willman_1", "Carina_III")}}
    return out


if __name__ == "__main__":
    r = main()
    json.dump(r, open(os.path.join(ROOT, "results", "tour46_controles_v96.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
