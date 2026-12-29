#!/usr/bin/env python3
"""Note V91, tour 41 : contrôles faits APRÈS avoir vu les résultats des scripts 109 et 110.

    python scripts/111_tour41_controles_v91.py            # moins d'une minute
Sortie : results/tour41_controles_v91.json

1. Force du test de Triangulum II maillon par maillon (capture refaite, halo pointu ou à cœur, avis de départ sur les étoiles).
2. Avis de départ P1 avec les galaxies naines qui n'ont qu'un plafond de dispersion. 3. Plafond du facteur de Bayes si la galaxie a pu perdre sa matière noire.
4. Pentes : sans Triangulum II, sans Segue 1, avec la vraie densité de vitesses. 5. Rendement en lumière qui sauverait l'étoile. 6. Orbites trop larges.
"""
import importlib.util
import json
import math
import os

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour41_controles_v91.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _res(n):
    with open(os.path.join(BASE, "results", f"tour41_{n}_v91.json"), encoding="utf-8") as fh:
        return json.load(fh)


A = _mod("t109", "109_tour41_capture_v91.py")
N = _mod("t110", "110_tour41_naines_v91.py")


def censored_prior():
    """log-normal dispersion of faint dwarfs, upper limits included as limits (Triangulum II left out)"""
    r = [x for k, x in N.catalogue().items() if k != "triangulum_2" and float(x["M_V"]) > -7.7]
    s = np.log([float(x["vlos_sigma"]) for x in r if x["vlos_sigma"]])
    u = np.log([float(x["vlos_sigma_ul"]) for x in r if not x["vlos_sigma"] and x["vlos_sigma_ul"]])
    nll = lambda p: -np.sum(norm.logpdf(s, p[0], math.exp(p[1]))) - np.sum(norm.logcdf(u, p[0], math.exp(p[1])))   # noqa: E731
    p = minimize(nll, [1.2, -1.0], method="Nelder-Mead").x
    return {"measured": len(s), "limits": len(u), "mu": float(p[0]), "scatter_ln": math.exp(p[1]), "median_km_s": math.exp(p[0])}


def main():
    cap, dw = _res("capture"), _res("naines")
    slope = N.T["slope_per_f_eta"]
    o = {"script": "scripts/111_tour41_controles_v91.py"}
    h, k = dw["part_c"]["halo"], cap["capture"]["0.8"]["ratio"]
    pr = dw["part_c"]["prior_dwarfs"]
    P1, cen = (math.log(pr["median_km_s"]), pr["scatter_ln"]), censored_prior()
    o["prior_with_limits"] = cen
    PC = (cen["mu"], cen["scatter_ln"])
    weak = 2.0 / (1.2 * N.T["published"]["merit"])                                           # published: with flat priors, 2 sigma needs f = 1.2
    steps = {"published_chain": 1.0, "my_capture": k, "cusp_rs_300": k * h["cusp_rs_300"] / h["published"], "cusp_rs_100": k * h["cusp_rs_100"] / h["published"], "core_rs_100": k * h["core_rs_100"] / h["published"], "core_rs_300": k * h["core_rs_300"] / h["published"]}
    o["triangulum"] = {n: {"factor": f, "sigmas_at_f1_if_3.4_km_s": slope * f * h["published"], "P1": N.bayes(P1, slope, shift=f)["bayes_factor_against_f1"], "P1_with_limits": N.bayes(PC, slope, shift=f)["bayes_factor_against_f1"],
                           "P2": N.bayes(None, slope, shift=f)["bayes_factor_against_f1"], "P1_flat_star_priors": N.bayes(P1, weak, shift=f)["bayes_factor_against_f1"]} for n, f in steps.items()}
    o["flat_star_prior_slope"] = weak
    b = o["triangulum"]["cusp_rs_300"]["P1_with_limits"]
    o["bayes_if_galaxy_may_be_empty"] = {str(p): 1 / (p + (1 - p) / b) for p in (0.0, 0.01, 0.05, 0.1, 0.2)}
    d10 = N.slopes_data(True)
    f_cusp, f_core = steps["cusp_rs_300"], steps["core_rs_100"]
    sel = {"ten": d10, "without_triangulum": [d for d in d10 if d["name"] != "triangulum_2"], "without_segue_1": [d for d in d10 if d["name"] != "segue_1"], "eight": [d for d in d10 if d["name"] not in ("triangulum_2", "segue_1")], "filion_only": [d for d in d10 if d["set"] == "filion2024"]}
    o["slopes"] = {n: {"published_density": N.summary(d), "cusp": N.summary(d, f_cusp), "core": N.summary(d, f_core)} for n, d in sel.items()}
    a0, X, t = N.MG["filion2024"]
    o["expected_steepening_f1"] = {d["name"]: float(np.interp(-1.8, a0, [np.interp(d["eta"], X, row) for row in t]) + 1.8) for d in d10 if d["set"] == "filion2024"}
    # rendement en lumière au-dessous duquel l'étoile est quand même détruite en 6 milliards d'années
    e0 = A.D["destruction"]["braked"]["efficiency"]
    e = {}
    for m in ("1e+18", "1e+19", "1e+20", "1e+21"):
        e[m] = {}
        for M, v in cap["destruction"][m].items():
            q = e0 / (1 - e0) * A.D["destruction"]["limit_years"] / v["braked"]
            e[m][M] = q / (1 + q)
    o["critical_efficiency"] = e
    s = A.star(0.8, 0.76)
    o["braking_factor_0.8"] = cap["destruction"]["1e+19"]["0.8"]["braked"] / cap["destruction"]["1e+19"]["0.8"]["bondi"]
    o["accretion_luminosity_1e19_at_1_percent_lsun"] = 0.01 * A.C**2 * 4 * math.pi * 0.25 * A.G**2 * s["rho_c"] * 1e38 / s["cs_c"]**3 / 3.828e33
    lim = 4300.0
    o["captures_if_orbits_stop_at_4300_au"] = {m: v["N"] * min(1.0, math.sqrt(lim / v["widest_orbit_au"])) for m, v in cap["by_mass"].items()}
    lo = _res("capture")["smallest_destructive_mass_g"]["bondi"]["0.8"]
    ok = [float(m) for m, v in o["captures_if_orbits_stop_at_4300_au"].items() if v > 0.5 * cap["by_mass"][m]["N"]]
    o["if_confirmed"] = {"from_g": lo, "published_from_g": 2e17, "largest_mass_with_half_of_captures_g": 1e20 * (lim / cap["by_mass"]["1e+20"]["widest_orbit_au"] * 4)**0.5, "tested_ok": ok}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
