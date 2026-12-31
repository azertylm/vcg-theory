#!/usr/bin/env python3
"""Note V102, tour 52, volets A1 et C : ce que contiennent les galaxies de la boîte du tour 51, et le rapport des puissances R(k, z) pour le lentillage.

    python scripts/149_tour52_boites_v102.py boite     # environ 30 min : poussière totale, poussière nue et masse demandée par MOND autour des galaxies
    python scripts/149_tour52_boites_v102.py rapport   # environ 1 h : R(k, z), boîtes de 256 et 64 Mpc, deux tirages
    python scripts/149_tour52_boites_v102.py fin       # environ 1 h : R(k, z), boîte de 64 Mpc et grille de 256^3, un tirage
Sorties : results/tour52_{boite,rapport,fin}_v102.json. Hors audit, gcc avec OpenMP.
"""
import importlib.util
import json
import os
import sys

import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour52_{n}_v102.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t148", os.path.join(BASE, "scripts", "148_tour51_controles_v101.py"))
C = importlib.util.module_from_spec(_s)
sys.modules["t148"] = C
_s.loader.exec_module(C)
N, M, BOX = C.N, C.M, C.BOX
P = M.LIT["round52"]
W = P["lensing"]


def around(rho, nn, dx, z):
    """Cube of 5 cells around each baryon peak, all in units of the cosmic share of dust: total, bare dust, and what MOND asks for these baryons."""
    w, a = 2 * BOX["radius_cells"] + 1, 1 / (1 + z)
    b, d, k = (uniform_filter(q, w, mode="wrap") * w**3 for q in (rho[1], rho[0], nn * a**3))
    mb = b * M.OB * 3 * M.H0**2 / (8 * np.pi * M.G) * dx**3
    pk = (b == maximum_filter(b, w, mode="wrap")) & (b > 50 * w**3) & (mb > BOX["m_b"][0]) & (mb < BOX["m_b"][1])
    r = (3 / (4 * np.pi)) ** (1 / 3) * w * dx * a
    gn = M.G * mb[pk] / r**2
    return {"total": d[pk] / b[pk], "bare": k[pk] / b[pk], "mond": (M.nu(gn / M.A0) - 1) * M.OB / M.OD, "gravity_over_mond": (1 + d[pk] / b[pk] * M.OD / M.OB) / M.nu(gn / M.A0), "m_b": mb[pk]}


def box():
    g, out = N.Grid(BOX["cells"], BOX["box_mpc"]), {}
    fs = N.functions()
    for name in ("cold", "gemini_51", "best_51", "best_50", "dbi_5.4"):
        rows = {}
        for sd in BOX["seeds"]:
            def hook(z, rho, s, nn):
                q = around(rho if nn is not None else [rho[0], rho[0]], nn if nn is not None else rho[0] * (1 + z) ** 3, g.dx, z)
                rows.setdefault(str(z), []).append(q)
            o = N.run(None if name == "cold" else N.medium(fs[name]), g, N.displacement(g, N.field(sd, g)), steps=BOX["steps"], stops=BOX["stops"], hook=hook)
            print(name, sd, o["stat"], flush=True)
        out[name] = {}
        for z, v in rows.items():
            q = {k: np.concatenate([a[k] for a in v]) for k in v[0]}
            out[name][z] = {"n": len(q["m_b"]), **{k: [float(x) for x in np.percentile(u, (16, 50, 84))] for k, u in q.items()}} if len(q["m_b"]) else {"n": 0}
        print(name, json.dumps(out[name].get("0.0")), flush=True)
    return {"setup": {k: v for k, v in BOX.items()}, "note": "units: cosmic share of dust for these baryons", **out}


def spectra(g, p, edges):
    k, w = g.kmag(), np.full(p.shape, 2.0)
    w[..., 0] = w[..., -1] = 1
    return np.histogram(k, edges, weights=p * w)[0], np.histogram(k, edges, weights=k * p * w)[0]


def ratio(cells=None, boxes=None, seeds=None, steps=None, names=("gemini_51", "best_51")):
    fs, out = N.functions(), {}
    for L in boxes or W["boxes_mpc"]:
        g = N.Grid(cells or W["cells"], L)
        ny = np.pi / g.dx
        e = np.geomspace(2 * np.pi / L * 0.9, 0.9 * ny, 15)
        tot = {}
        for sd in seeds or W["seeds"]:
            psi = N.displacement(g, N.field(sd, g))
            for name in ("cold", *names):
                o = N.run(None if name == "cold" else N.medium(fs[name]), g, psi, stops=W["z"], steps=steps)
                for z in W["z"]:
                    tot.setdefault(name, {}).setdefault(str(z), []).append(spectra(g, o[z], e))
                print(L, sd, name, o["stat"], flush=True)
        r = {"edges": e.tolist(), "cells": g.n, "seeds": list(seeds or W["seeds"])}
        s = {n: {z: np.sum([a for a, _ in v], 0) for z, v in q.items()} for n, q in tot.items()}
        kc = {z: np.sum([b for _, b in v], 0) / np.maximum(s["cold"][z], 1e-300) for z, v in tot["cold"].items()}
        for name in names:
            r[name] = {z: {"k": kc[z].tolist(), "ratio": (s[name][z] / s["cold"][z]).tolist(), "by_seed": [(u[0] / v[0]).tolist() for u, v in zip(tot[name][z], tot["cold"][z])]} for z in map(str, W["z"])}
        out[str(L)] = r
        json.dump(M.rnd(json.loads(json.dumps(out, default=float))), open(RES("rapport_partiel"), "w", encoding="utf-8"))
        print(L, name, r["gemini_51"]["0.0"], flush=True)
    return out


if __name__ == "__main__":
    what = sys.argv[1]
    r = M.rnd(json.loads(json.dumps({"boite": box, "rapport": ratio, "fin": lambda: ratio(256, [64.0], [0], 100, ("gemini_51",))}[what](), default=float)))
    json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if what == "rapport":
        os.remove(RES("rapport_partiel"))
    print(json.dumps(r, indent=1, ensure_ascii=False)[:3000])
