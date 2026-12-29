#!/usr/bin/env python3
"""Note V92, tour 42 : contrôles faits APRÈS avoir vu les résultats des scripts 112 et 113.

    python scripts/114_tour42_controles_v92.py            # environ 3 min
Sortie : results/tour42_controles_v92.json

1. Bulles : quelles conventions rapprochent mon calcul de la formule publiée ? 2. Prévision : dispersions peu sûres retirées, pentes plus variables,
sans calage, taille du halo, nombre de galaxies pour 3 et 5 sigmas. 3. Arithmétique de Gemini : temps de chute, dépendance en dispersion.
"""
import importlib.util
import json
import math
import os

import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour42_controles_v92.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _res(n):
    with open(os.path.join(BASE, "results", f"tour42_{n}_v92.json"), encoding="utf-8") as fh:
        return json.load(fh)


B = _mod("t112", "112_tour42_bulles_v92.py")
G = _mod("t113", "113_tour42_galaxies_v92.py")


def bubbles():
    o = {}
    for bh in (5.0, 6.7, 8.0):
        f = B.fit(bh, 0.45)
        sol = B.late(100.0, bh, 0.45)
        n, ti, tm = B.exponent(100.0, bh, 0.45, sol=sol)
        H = sol[3]["Hn"]
        # instant d'effondrement qu'il faudrait pour retrouver la formule, les autres conventions inchangées
        g = lambda t: B.exponent(100.0, bh, 0.45, sol=(ti, t, sol[2], sol[3]))[0] - f                        # noqa: E731
        try:
            need = brentq(g, tm, sol[2]["t1"] - 0.05, xtol=1e-4)
        except ValueError:
            need = None
        o[str(bh)] = {"mine": n, "published": f, "ratio": f / n, "horizon_of_the_average_region": f / B.exponent(100.0, bh, 0.45, "cone", "background", sol=sol)[0],
                      "extra_delay_that_would_do_hubble_times": math.log(f / n) / sol[3]["beta"] * H, "collapse_time_that_would_do_minus_peak_hubble_times": None if need is None else (need - tm) * H,
                      "alpha_1e4": f / B.exponent(1e4, bh, 0.45)[0], "alpha_1e4_horizon_of_the_average_region": f / B.exponent(1e4, bh, 0.45, "cone", "background")[0],
                      "threshold_that_would_do": brentq(lambda d: B.exponent(100.0, bh, d)[0] - f, 0.45, 0.9, xtol=1e-3)}
    # durée qu'il faut pour toute la matière noire selon mes deux conventions et la formule
    t = math.log(json.load(open(os.path.join(BASE, "results", "tour40_bulles_v90.json"), encoding="utf-8"))["bubbles"]["energy_share"])
    o["beta_over_h_needed"] = {"mine": brentq(lambda x: B.exponent(100.0, x, 0.45)[0] - t, 5, 11, xtol=1e-3), "horizon_of_the_average_region": brentq(lambda x: B.exponent(100.0, x, 0.45, "cone", "background")[0] - t, 5, 11, xtol=1e-3), "published": brentq(lambda x: B.fit(x, 0.45) - t, 4, 11)}
    return o


def forecast():
    r = _res("galaxies")
    k = r["calibration"]["factor"]
    d = G.dwarfs()
    W = G.prior("webb")
    base = r["part_c"]["cusp"]["measured"]

    def total(keys, prior=W, cal=k, scale=None, star=1.0, common=0.0, extra=1.0):
        if scale:
            old, G.F["halo_scale_pc"] = G.F["halo_scale_pc"], scale
            G._H.clear()
        s = 0.0
        for q in keys:
            g = G.galaxy(d[q], "cusp")
            s += (cal * math.sqrt(G.expected(g["stars"] * star, g["eta"] * extra, math.hypot(g["error_ln"], common), prior)))**2
        if scale:
            G.F["halo_scale_pc"] = old
            G._H.clear()
        return math.sqrt(s)
    allk = [g["key"] for g in base]
    rel = {q: 0.5 * (d[q]["vlos_sigma_em"] + d[q]["vlos_sigma_ep"]) / d[q]["vlos_sigma"] for q in allk}
    sure = [q for q in allk if rel[q] < 0.35]
    wide = tuple((m, math.hypot(s, math.sqrt(0.4**2 - 0.2**2))) for m, s in W)
    o = {"relative_error_on_dispersion": {q: rel[q] for q in allk[:9]}, "well_measured": len(sure), "total_official": total(allk), "total_well_measured": total(sure), "total_slopes_vary_by_0.4": total(allk, wide),
         "total_without_calibration": total(allk, cal=1.0), "total_halo_100_pc": total(allk, scale=100.0), "total_halo_1000_pc": total(allk, scale=1000.0), "total_my_capture": total(allk, extra=1.14),
         "total_half_the_stars": total(allk, star=0.5), "total_well_measured_slopes_vary": total(sure, wide), "well_measured_ranking": []}
    c = 0.0
    for q in sure:
        g = [x for x in base if x["key"] == q][0]
        c += g["sigmas"]**2
        o["well_measured_ranking"].append({"name": g["name"], "sigmas": g["sigmas"], "running_total": math.sqrt(c), "stars": g["stars"], "distance": g["distance"], "eta": g["eta"]})
    s2 = np.cumsum([g["sigmas"]**2 for g in base])
    o["galaxies_needed"] = {"3_sigma": int(np.argmax(s2 >= 9)) + 1, "5_sigma": int(np.argmax(s2 >= 25)) + 1}
    a = {c: {g["key"]: g["sigmas"] for g in r["part_c"][c]["measured"] + r["part_c"][c]["limits_only"]} for c in ("published", "cusp")}
    o["gemini_list"] = {c: {q: a[c].get(q) for q in G.D["gemini"]["galaxies"]} for c in a}
    # si toute la matière noire est faite de ces trous noirs : pente attendue pour les meilleures
    x = G.N.MG.get("filion2024") or G.N.shift_table([0.2, 0.8])
    o["steepening_if_true_cusp"] = {g["name"]: float(1.6 + np.interp(-1.6, x[0], [np.interp(g["eta"], x[1], row) for row in x[2]])) for g in base[:5]}
    return o


def arithmetic():
    """borne de Liouville de Gemini : perte uniforme 3 G m lnL / R pour tout péricentre sous R, puis temps de chute intégré ou non"""
    A = _mod("t109", "109_tour41_capture_v91.py")
    M, t, f0 = 0.8 * A.MSUN, 12e9 * A.YR, 4.58e-40
    n = 8 * math.pi**2 * f0 * t * 3 * A.G * 30 * A.G * M                                   # R et m se simplifient ; J^2 max / 2 = G M R
    sig = [float(G.N.merit(s, 16.0)[1]) for s in (3.4, 1.7)]
    cap = json.load(open(os.path.join(BASE, "results", "tour41_capture_v91.json"), encoding="utf-8"))
    mine = {q: 0.95 * cap["capture"][q]["N"] for q in ("0.2", "0.5", "0.8")}
    bon = {q: [cap["destruction"]["1e+19"][q][z] / 1e6 for z in ("bondi_published_form", "bondi")] for q in ("0.2", "0.5", "0.8")}
    ge = G.D["gemini"]
    return {"liouville_bound_0.8_with_integrated_sinking_time": n, "gemini_bound_0.8": 17.5, "ratio": 17.5 / n, "capture_change_if_dispersion_halved": sig[1] / sig[0], "gemini_says": 8.0, "mine_at_triangulum": mine, "mine_bondi_myr": bon,
            "G1": all(ge["capture"][q][0] <= mine[q] <= ge["capture"][q][1] for q in mine), "G2": all(ge["bondi_myr"][q][0] <= bon[q][1] and bon[q][0] <= ge["bondi_myr"][q][1] for q in bon)}


def main():
    o = {"script": "scripts/114_tour42_controles_v92.py", "arithmetic": arithmetic(), "bubbles": bubbles(), "forecast": forecast()}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
