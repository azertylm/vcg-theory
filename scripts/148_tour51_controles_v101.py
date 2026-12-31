#!/usr/bin/env python3
"""Note V101, tour 51, contrôles après coup : la poussière piégée avant le mur, et les abords au-delà de 400 kpc.

    python scripts/148_tour51_controles_v101.py calcul   # moins de 1 min : abords jusqu'à 1 Mpc, poussière déjà tombée avant le mur
    python scripts/148_tour51_controles_v101.py boite    # environ 40 min : une boîte de 8 Mpc avec ses petits halos
    python scripts/148_tour51_controles_v101.py boite_4mpc    # environ 15 min : cellules deux fois plus fines, même rayon de mesure
    python scripts/148_tour51_controles_v101.py boite_dbi     # environ 15 min : la fonction simple du tour 49
Sorties : results/tour51_calcul_v101.json, tour51_boite_v101.json, tour51_boite_4mpc_v101.json, tour51_boite_dbi_v101.json

Avant z = 2,4, la fonction de Gemini est au-dessus de son mur : la poussière est une matière noire froide, et elle tombe dans les petits halos.
Quand l'Univers passe sous le mur, en sort-elle ?
"""
import importlib.util
import json
import os
import sys

import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter
from scipy.special import erfc

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour51_{n}_v101.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t147", os.path.join(BASE, "scripts", "147_tour51_simulation_v101.py"))
N = importlib.util.module_from_spec(_s)
sys.modules["t147"] = N
_s.loader.exec_module(N)
F, S, M, E = N.F, N.S, N.M, N.E
BOX = {"box_mpc": 8.0, "cells": 128, "stops": (4.0, 3.0, 2.0, 1.0, 0.5, 0.0), "radius_cells": 2, "seeds": (0, 1), "steps": 300, "m_b": (3e9, 3e11)}


def simple():
    """Velocity around galaxies up to 1 Mpc, and dust already in haloes (Lacey and Cole) when the mean density crosses the wall."""
    out, keep = {}, E.CR["far_kpc"]
    o = M.objects()["galaxies"]
    m0 = np.array(o["supply"]) * M.OM / M.OD
    s0 = S.sigma_m(m0)
    s1 = S.sigma_m(S.EARLY["m_min"])[0]
    mb = np.array([np.max(g * r**2) for g, r in zip(o["gb"], o["r"])]) / M.G
    kk = np.geomspace(0.003, 2.2, 400)
    x8 = kk * 8 / (M.H0 / 100)
    w8 = (3 * (np.sin(x8) - x8 * np.cos(x8)) / x8**3) ** 2 * S.delta2(kk)
    for k in ("best_50", "gemini_51", "best_51"):
        p = N.functions()[k]
        ks, t = N.linear_transfer(p)
        s8 = float(np.sqrt(np.trapezoid(w8 * np.interp(np.log(kk), np.log(ks), t) ** 2, np.log(kk)) / np.trapezoid(w8, np.log(kk))))
        kf, wall, r = F.table(p), p[4 if len(p) == 6 else 3], {}
        for x in (400.0, 600.0, 800.0, 1000.0):
            E.CR["far_kpc"] = x
            r[str(int(x))] = E.far(kf, 0.0)
        rest = {}                                                    # dust at rest around the 175 galaxies, same volume as in the box
        for x in (2.0, 1.0, 0.0):
            _, rr, gg = E.grid_z(x)
            q = E.settle(kf, x, rr, gg, o["supply"], E.GE)
            y = np.full(len(rr), (3 / (4 * np.pi)) ** (1 / 3) * 5 * 0.0625 / (1 + x))
            rest[str(x)] = float(np.median(M.at(rr, q["m"], y) / (mb * M.OD / M.OB)))
        z = wall ** (1 / 3) - 1
        d = S.linear_growth(z)[0]
        nu = S.EARLY["delta_c"] * (1 / d - 1) / np.sqrt(2 * np.maximum(s1**2 - s0**2, 1e-12))
        share = erfc(nu)                                             # share of today's supply already in haloes above m_min
        ratio = share * np.array(o["supply"]) / mb
        out[k] = {"velocity": r, "sigma8_over_cold": s8, "z_wall": z, "share_median": float(np.median(share)), "over_baryons_median": float(np.median(ratio)), "dust_over_cosmic_at_rest": rest}
    E.CR["far_kpc"] = keep
    return out


def haloes(rho_d, rho_b, dx):
    """Around each baryon peak: dust over baryons within a cube of (2 r + 1) cells, in units of the cosmic ratio, and the baryon mass."""
    w = 2 * BOX["radius_cells"] + 1
    b, d = (uniform_filter(q, w, mode="wrap") * w**3 for q in (rho_b, rho_d))
    mb = b * M.OB * 3 * M.H0**2 / (8 * np.pi * M.G) * dx**3
    pk = (b == maximum_filter(b, w, mode="wrap")) & (b > 50 * w**3) & (mb > BOX["m_b"][0]) & (mb < BOX["m_b"][1])
    return d[pk] / b[pk], mb[pk]


def box(names=("gemini_51", "best_51", "best_50"), **change):
    BOX.update(change)
    g = N.Grid(BOX["cells"], BOX["box_mpc"])
    out = {}
    for name in names:
        p, rows = N.functions()[name], {}
        for sd in BOX["seeds"]:
            def hook(z, rho, s, nn):
                q, m = haloes(rho[0], rho[1], g.dx)
                rows.setdefault(str(z), []).append((q, m))
                print(name, sd, z, len(q), None if not len(q) else [float(v) for v in np.percentile(q, (16, 50, 84))], float(np.mean(rho[0] ** 2) / np.mean(rho[1] ** 2)), flush=True)
            o = N.run(N.medium(p), g, N.displacement(g, N.field(sd, g)), steps=BOX["steps"], stops=BOX["stops"], hook=hook)
            print(o["stat"], flush=True)
        out[name] = {}
        for z, v in rows.items():
            q = np.concatenate([a for a, _ in v])
            out[name][z] = {"n": len(q), "dust_over_cosmic": [float(x) for x in np.percentile(q, (16, 50, 84))] if len(q) else None,
                            "median_baryon_mass": float(np.median(np.concatenate([b for _, b in v]))) if len(q) else None}
    return {"setup": BOX, **out}


if __name__ == "__main__":
    what = sys.argv[1]
    r = M.rnd(json.loads(json.dumps({"calcul": simple, "boite": box, "boite_4mpc": lambda: box(("gemini_51",), box_mpc=4.0, radius_cells=4), "boite_dbi": lambda: box(("dbi_5.4",))}[what](), default=float)))
    json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:5000])
