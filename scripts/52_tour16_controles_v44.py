#!/usr/bin/env python3
"""Note V44, tour 16, contrôles ajoutés après avoir vu les résultats des scripts 50 et 51 (section 33). Ils ne comptent pas pour le verdict.

    python scripts/52_tour16_controles_v44.py        # environ 1 min
Sortie : results/tour16_controles_v44.json. Évidences en ln Z.

1. Écarts observés face aux écarts attendus si chaque phase est vraie.   2. Qualité absolue de chaque phase sur chaque branche.
3. Halo à cœur (pente 0, mêmes V_max et r_max) à la place du NFW sur les naines isolées.   4. Marées sans les quatre elliptiques naines.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour16_controles_v44.json")
_s = importlib.util.spec_from_file_location("marees51", os.path.join(BASE, "scripts", "51_tour16_marees_v44.py"))
M5 = importlib.util.module_from_spec(_s)
sys.modules["marees51"] = M5
_s.loader.exec_module(M5)
Q, T, K, N = M5.Q, M5.T, M5.K, M5.N
DE = ("M 32", "NGC 147", "NGC 185", "NGC 205")


def core_grid(w):
    """sigma in phi = 0 with a (1, 3, 0) halo of the same V_max and r_max as the NFW halo; stars and gas added."""
    a = w["a"] / N.KPC
    tg = T.TG[::2]
    ls = np.log10(np.exp(Q.UG) * w["L"])
    g = np.linspace(ls.min() - 0.7, ls.max() + 0.7, 80)
    lm = np.interp(ls[:, None] + T.SM * tg[None], g, [K.log_m200(x) for x in g])
    v, r = M5.halo0(lm[:, :, None], tg[None, None, :])
    rr = np.geomspace(1e-4, 200, 3000) * a
    rho = 3 / a**3 * rr**3 * (1 + (rr / a) ** 2) ** -2.5
    st = np.trapezoid(rho * K.G * rr**2 / (rr * rr + a * a) ** 1.5, np.log(rr)) / 3
    return np.sqrt(v**2 * M5.CORE3[1](a / r) + st * (np.exp(Q.UG) * w["L"])[:, None, None] + Q.gas_dispersion2(w))


def absolute(W, M, keys, q, n=1000, seed=16):
    """Total ln Z of the data in phase q against samples drawn from phase q."""
    rng = np.random.default_rng(seed)
    data = sum(float(np.interp(math.log(W[k]["s"]), np.log(Q.SOBS), M[k]["z"][q])) for k in keys)
    mock = sum(np.interp(np.log(Q.draw(rng, M[k]["s"][q], M[k]["p"][q], W[k], n)), np.log(Q.SOBS), M[k]["z"][q]) for k in keys)
    return {"lnZ_data": data, "mock_mean": float(mock.mean()), "mock_std": float(mock.std()), "z": float((data - mock.mean()) / mock.std()), "fraction_below": float(np.mean(mock <= data))}


def main():
    W = Q.dwarfs(Q.I16["file"])
    M = Q.models(W)
    main_ = Q.samples(W)["main"]
    gas, dry = [k for k in main_ if W[k]["gas"]], [k for k in main_ if not W[k]["gas"]]
    pw = json.load(open(Q.OUT, encoding="utf-8"))["power"]["published"]["main"]["expected"]
    r = json.load(open(os.path.join(BASE, "results", "tour16_naines_isolees_v44.json"), encoding="utf-8"))["results"]["published"]["main"]
    out = {"script": "scripts/52_tour16_controles_v44.py", "status": "added after the results of scripts 50 and 51"}
    g, d = r["R1_minus_all_phi0"], r["R1_minus_all_phi1"]
    out["observed_vs_expected"] = {"gas_phi1_minus_phi0": {"data": g, "z_if_phi1": (g - pw["gas_phi1_true"]["mean"]) / pw["gas_phi1_true"]["std"], "z_if_phi0": (g - pw["gas_phi0_true"]["mean"]) / pw["gas_phi0_true"]["std"]},
                                   "no_gas_phi0_minus_phi1": {"data": d, "z_if_phi0": (d - pw["no_gas_phi0_true"]["mean"]) / pw["no_gas_phi0_true"]["std"], "z_if_phi1": (d - pw["no_gas_phi1_true"]["mean"]) / pw["no_gas_phi1_true"]["std"]}}
    out["absolute"] = {f"{lab}_phi{q}": absolute(W, M, s, q) for lab, s in (("gas", gas), ("no_gas", dry)) for q in (0, 1)}
    quiet = [k for k in gas if k not in ("IC 1613", "Phoenix")]
    out["absolute"]["gas_without_IC1613_Phoenix_phi1"] = absolute(W, M, quiet, 1)
    out["core_halo"] = {}
    for k in W:
        s = core_grid(W[k])
        z = Q.evidence_curve(s, Q.W0, W[k])
        lz = float(np.interp(math.log(W[k]["s"]), np.log(Q.SOBS), z))
        z1, z0 = (float(np.interp(math.log(W[k]["s"]), np.log(Q.SOBS), M[k]["z"][q])) for q in (1, 0))
        out["core_halo"][k] = {"sigma": float(s[len(Q.UG) // 2, 10, 10]), "phi1_minus_core": z1 - lz, "core_minus_nfw": lz - z0}
    out["core_halo_sums"] = {"gas_phi1_minus_core": sum(out["core_halo"][k]["phi1_minus_core"] for k in gas), "no_gas_core_minus_phi1": -sum(out["core_halo"][k]["phi1_minus_core"] for k in dry)}
    sat, _ = T.satellites()
    out["tides_without_four_dE"] = M5.self_check({k: w for k, w in sat.items() if w["name"] not in DE}, float(M5.R["m31_m200"]))
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o.items():
        print(k, json.dumps(v, ensure_ascii=False))
