#!/usr/bin/env python3
"""Round 44 (note V94): post-hoc controls of part D (hot subdwarfs of the Small Magellanic Cloud).

Nothing here was announced before the calculation: these rows are controls, marked with a star in the note.
The frozen inputs give Rubin about twice its official sensitivity ; the official g depth of one visit is put back here.

Usage: python3 scripts/121_tour44_controles_v94.py   (about 4 min)
"""
import importlib.util, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t120", os.path.join(ROOT, "scripts", "120_tour44_nicer_sdb_v94.py"))
T = importlib.util.module_from_spec(_s); _s.loader.exec_module(T)
X, S = T.X, T.S
DEPTH, CROWDED = S["official_depth_g"], S["crowded_depth_g"]


def noise_from_depth(depth):
    """star and sky electrons such that a star of that magnitude is seen at 5 sigma"""
    F, f5 = T.electrons(T.ab_magnitude()), T.electrons(depth)
    return F, f5**2 / 25 - f5


def crossings(M, n=4000):
    """hand estimate: number of black holes that pass in front of the stellar disc, whatever the brightening"""
    h = X.X["halo"]; x, rho = X.sight(S["distance_kpc"], S["l"], S["b"], h, n)
    v = math.sqrt(math.pi) / 2 * h["v0_km_s"] * 1e5
    return float(np.sum(rho / M * 2 * S["radius_rsun"] * T.RSUN * x) / n * S["distance_kpc"] * X.KPC * v) * S["stars"] * S["hours"] * 3600


def main():
    M = [1e22] + S["masses_g"]
    out = {"depths": {}, "crossings_of_the_disc": {f"{m:g}": crossings(m) for m in M}, "variants": {}}
    for name, d in (("official", DEPTH), ("crowded", CROWDED)):
        F, B = noise_from_depth(d); out["depths"][name] = {"depth_g": d, "signal_to_noise_per_frame": F / math.sqrt(F + B)}
    F, B = T.electrons(T.ab_magnitude()), (T.electrons(S["sky"]) + T.electrons(S["cloud"])) * S["aperture_arcsec2"]
    out["depths"]["protocol"] = {"signal_to_noise_per_frame": F / math.sqrt(F + B)}
    o, c = noise_from_depth(DEPTH), noise_from_depth(CROWDED)
    for name, k in (("protocol", {}), ("official_depth", {"noise": o}), ("official_depth_two_frames", {"noise": o, "frames": 2}), ("crowded_1_percent_two_frames", {"noise": c, "floor": 0.01, "frames": 2}),
                    ("severe", {"noise": c, "floor": 0.03, "frames": 3, "stars": 1000})):
        out["variants"][name] = {f"{m:g}": T.events(m, **k)["events"] for m in M}
    return out


if __name__ == "__main__":
    r = main()
    json.dump(r, open(os.path.join(ROOT, "results", "tour44_controles_v94.json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
