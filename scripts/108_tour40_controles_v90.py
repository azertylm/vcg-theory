#!/usr/bin/env python3
"""Note V90, tour 40 : contrôles faits APRÈS avoir vu les résultats des scripts 105 à 107.

    python scripts/108_tour40_controles_v90.py            # quelques secondes
Sortie : results/tour40_controles_v90.json

1. Fenêtre encore ouverte selon ce que l'on compte (limite publiée de SPI, trous noirs en rotation, Hubble).
2. Précision qu'il faudrait sur la distance Terre-Mars. 3. L'estimation de Loeb refaite, contre la simulation.
4. Bulles : durée tirée de la formule publiée, au lieu de mon calcul. 5. Reliques : variante « l'évaporation s'arrête à mi-chemin ».
"""
import importlib.util
import json
import math
import os

import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour40_controles_v90.json")


def _mod(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def _res(n):
    with open(os.path.join(BASE, "results", f"tour40_{n}_v90.json"), encoding="utf-8") as fh:
        return json.load(fh)


P = _mod("t107", "107_tour40_bulles_reliques_v90.py")
M = _mod("t106", "106_tour40_mars_v90.py")
Q = P.Q


def main():
    e, m, b = _res("bords"), _res("mars"), _res("bulles")
    lo, sp, hi = e["hawking"]["spins"]["0.0"]["m_min_g"], e["hawking"]["spins"]["0.9"]["m_min_g"], 1e22
    h = Q["hubble"]["extended_g"]
    dec = lambda a: math.log10(hi / a)                                       # noqa: E731
    o = {"script": "scripts/108_tour40_controles_v90.py"}
    o["open_decades"] = {"mine": dec(lo), "with_published_spi_limit": dec(Q["hawking"]["published_limit_g"]), "spinning_holes": dec(sp), "if_hubble_counts": dec(lo) - math.log10(h[1] / h[0]), "up_to_subaru": math.log10(e["subaru"]["official"]["m_max_g"] / lo)}
    x = m["mars_20"]["masses"]["1e+20"]
    y = m["mars_10"]["masses"]["1e+20"]
    s = Q["mars"]["snr_min"]
    o["mars"] = {"precision_gain_needed_20_years_if_asteroids_known": s / x["snr_white_noise_only"]["median"], "precision_gain_needed_with_asteroids": s / x["snr_with_asteroids"]["median"], "one_day_error_needed_mm_20_years": 1000 * m["noise_one_day_m"]["mars"] * x["snr_white_noise_only"]["median"] / s, "gemini_low_estimate_over_mine_10_years": 1.0 / y["refitted_rms_cm"]["median"]}
    n = M.RHO / 1e20
    r, v = 50.0, 257 * M.KMS * 365.25
    N = n * 4 / 3 * math.pi * r**3
    est = math.sqrt(N) * 1e20 / M.MSUN_G / (r / v)
    sim = max(m[k]["masses"]["1e+20"]["false_sun_loss_std_msun_per_year"] for k in ("mars_10", "mars_20", "saturn_13"))
    o["loeb"] = {"his_estimate_recomputed_1e20": est, "simulation_1e20": sim, "ratio": est / sim, "margin_below_limit_1e20": Q["loeb"]["limit_msun_per_year"] / sim, "margin_below_limit_any_mass": Q["loeb"]["limit_msun_per_year"] / m["loeb"]["largest_false_loss_1e19_to_1e22"]}
    t = math.log(b["bubbles"]["energy_share"])
    bh = brentq(lambda z: P.published_fit(z, Q["bubbles"]["threshold"]) - t, 3, 12)
    o["bubbles"] = {"beta_over_h_published_formula": bh, "mine_strongest": b["bubbles"]["alpha"]["100.0"]["beta_over_h"], "waves": P.waves(100.0, bh, b["bubbles"]["temperature_gev"]), "beta_over_h_range_by_convention": [b["bubbles"]["alpha"]["10.0"]["beta_over_h"], b["bubbles"]["alpha"]["10.0"]["beta_over_h_compared_at_same_size"]]}
    lim = Q["relics"]["gravitational_wave_limit"]
    o["relics"] = {"gemini_limit_over_published": 1e-4 / (lim["beta"] * lim["at_g"] ** -lim["power"]), "decades_open": math.log10(b["relics"]["largest_starting_mass_g"] / Q["relics"]["inflation_min_g"])}
    # evaporation frozen at half the starting mass : such holes behave as ordinary dark matter of mass M / 2, share needed at birth
    o["frozen_at_half_mass"] = [{"mass_g": float(g), "share_at_birth": 2 * P.B.birth(float(g))["energy_share"], "temperature_gev": P.B.birth(float(g))["temperature_gev"]} for g in (1e2, 1e5, 1e8)]
    o["fall_through_neptune_orbit_days"] = float(2 * 30.07 / (300 * M.KMS))
    o["check_numpy"] = np.__version__
    return o


if __name__ == "__main__":
    res = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
