#!/usr/bin/env python3
"""Note V93, tour 43 : contrôles faits APRÈS avoir vu les résultats des scripts 115 et 116.

    python scripts/117_tour43_controles_v93.py            # environ 1 min
Sortie : results/tour43_controles_v93.json

1. Galaxies : versions combinées, marées comprises. 2. Rayons X : nombre d'énergies, seuil plus bas, Soleil en mouvement, écart avec NICER.
3. Naines blanches : lumière du Nuage, seuil plus sévère, petit champ.
"""
import importlib.util
import json
import math
import os

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour43_controles_v93.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


A = _mod("t115", "115_tour43_naines_marees_v93.py")
X = _mod("t116", "116_tour43_rayons_x_v93.py")


def _sig(d, tide=1.0):
    g = A.G.galaxy(d, "cusp")
    return A.CAL * math.sqrt(A.G.expected(g["stars"], g["eta"] * tide, g["error_ln"], A.G.prior("webb")))


def galaxies():
    d = A.nearby()
    r = json.load(open(os.path.join(BASE, "results", "tour43_naines_v93.json"), encoding="utf-8"))["part_a"]
    p = {g["key"]: g["p_empty"] for g in r["galaxies"]}
    b2 = dict(d["bootes_2"], vlos_sigma=2.9, vlos_sigma_em=1.2, vlos_sigma_ep=1.6)
    clean = {k: (b2 if k == "bootes_2" else x) for k, x in d.items() if k not in ("tucana_5", "willman_1")}
    o = {}
    for t in (1.0, 0.75, 0.5):
        s, c = {k: _sig(x, t) for k, x in d.items()}, {k: _sig(x, t) for k, x in clean.items()}
        q = lambda z, zero=False: math.sqrt(2 * sum(A.robust(v * v, 0.0 if zero else p[k]) for k, v in z.items()))      # noqa: E731
        o[str(t)] = {"all": q(s, True), "all_may_be_empty": q(s), "cleaned": q(c, True), "cleaned_may_be_empty": q(c), "cleaned_without_delve_2": q({k: v for k, v in c.items() if k != "delve_2"}, True)}
    for w in (0.1, 0.4):
        o[f"all_may_be_empty_with_p_{w}_for_unsure"] = math.sqrt(2 * sum(A.robust(_sig(x)**2, w if p[k] > 0.1 else 0.02) for k, x in d.items()))
    tri = [A.before_after(3.4, 16.0, rs, x) for rs in (300.0, 1000.0) for x in (0.1, 0.01)]
    o["tides_reason_mass_ratio"] = [z["mass_inside_stars_ratio"] for z in tri]
    return o


def xrays():
    Q, s, H = X.X, X.X["source_star"], X.X["halo"]
    first = json.load(open("/tmp/first_x.json", encoding="utf-8")) if os.path.exists("/tmp/first_x.json") else None
    o = {}
    if first:
        o["first_run_9_energies"] = {m: v["events_per_year"] for m, v in first["smc_x1"].items()}
    elif os.path.exists(OUT):
        o["first_run_9_energies"] = json.load(open(OUT, encoding="utf-8"))["xrays"]["first_run_9_energies"]
    M = 1e21
    g = X.flashes(M, s["distance_kpc"], s["l"], s["b"], H, 1.0)
    o["simple_impact_1"] = {"events_per_year": g[0], "median_time_s": g[1]}
    fast = dict(H, v0_km_s=240.0)
    o["v0_240"] = {"events_per_year": X.flashes(M, s["distance_kpc"], s["l"], s["b"], fast, 1.0)[0]}
    # Soleil et source en mouvement : vitesse relative moyenne plus grande
    rng = np.random.default_rng(1)
    v = rng.normal(0, H["v0_km_s"] / math.sqrt(2), (200000, 2))
    o["moving_sun_factor"] = float(np.mean(np.hypot(v[:, 0] + 200, v[:, 1])) / np.mean(np.hypot(v[:, 0], v[:, 1])))
    u = np.linspace(0.1, 5, 20000)
    o["impact_for_1.1"] = float(np.interp(-1.1, -X.geometric(u), u))
    o["published_optical_depth_and_gemini_time"] = 2 / math.pi * 8.4e-7 / 5.9 * X.YR
    o["gemini_formula"] = 2 / math.pi * 5e-7 / 5.9 * X.YR
    P, e = Q["published"], Q["einasto"]
    n = lambda uT, t, ps, h: X.flashes(P["nicer_60_days_mass_msun"] * X.MSUN, s["distance_kpc"], s["l"], s["b"], h, uT, t)[0] * 60 / 365.25 * ps    # noqa: E731
    o["nicer_60_days_limits"] = {"published": P["nicer_60_days_limit"], "mine_with_their_cuts": 2.303 / n(0.4268, 0.3, P["nicer_pass"], e), "mine_without_cuts_threshold_1.34": 2.303 / n(1.0, None, 1.0, e), "same_with_my_halo": 2.303 / n(1.0, None, 1.0, H)}
    return o


def dwarfs_white():
    o = {}
    W = X.W
    sky, snr = {k: v["sky"] for k, v in W["telescopes"].items()}, W["snr"]
    add = lambda a, b: -2.5 * math.log10(10 ** (-0.4 * a) + 10 ** (-0.4 * b))                               # noqa: E731
    for name, light, s in (("light_of_the_cloud", True, 5.0), ("7_sigma", False, 7.0), ("both", True, 7.0)):
        for k in ("rubin", "elt"):
            W["telescopes"][k]["sky"] = add(sky[k], W["surface_brightness_v"]) if light else sky[k]
        W["snr"] = s
        r = X.white_dwarfs()
        o[name] = {k: {f: r[k]["1e+23"][f] for f in ("best_signal_to_noise", "days_for_3_events", "feasible")} for k in ("rubin", "elt")}
        o[name]["elt_1e22_best"] = r["elt"]["1e+22"]["best_signal_to_noise"]
    for k in sky:
        W["telescopes"][k]["sky"] = sky[k]
    W["snr"] = snr
    r = X.white_dwarfs()["elt"]["1e+23"]
    o["elt_small_field_0.7_arcmin2_days"] = r["days_for_3_events"] * W["telescopes"]["elt"]["field"] / 0.7
    o["false_alarms_at_5_sigma"] = 2.87e-7 * r["days_for_3_events"] * 86400 / W["cadence_s"] * sum(r[c]["stars_in_field"] for c in ("hot", "warm"))
    return o


def main():
    o = {"script": "scripts/117_tour43_controles_v93.py", "galaxies": galaxies(), "xrays": xrays(), "white_dwarfs": dwarfs_white()}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
