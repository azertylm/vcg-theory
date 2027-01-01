#!/usr/bin/env python3
"""Note V103, tour 53, volet C : le lentillage faible avec un frottement idéal de 3 milliards d'années, dans la simulation à trois dimensions.

    python scripts/155_tour53_lentillage_v103.py checks    # environ 3 min : cas connus
    python scripts/155_tour53_lentillage_v103.py rapport   # environ 1 h : R(k, z), mêmes boîtes et mêmes tirages qu'au tour 52
    python scripts/155_tour53_lentillage_v103.py           # environ 15 min : Planck, DESI, DES et KiDS ensemble
Sorties : results/tour53_{frottement_controles,rapport,lentillage}_v103.json. Hors audit, gcc avec OpenMP, CLASS et données du tour 52.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour53_{n}_v103.json")  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


B = _load("t149", "149_tour52_boites_v102.py")
N, M, W = B.N, B.M, B.W
P = M.LIT["round53"]["friction"]
_LIB = None


def lib():
    global _LIB
    if _LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"brake_v103_{os.getpid()}.so")
        subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "brake_v103.c"), "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
    return _LIB


def brake(n, gyr=None, z0=None):
    """Function given to the simulation: the dust (first species) only."""
    gyr, z0 = gyr or P["gyr"], P["z_start"] if z0 is None else z0
    N.library()

    def f(a, dt, x, v):
        if a > 1 / (1 + z0):
            lib().brake(ctypes.c_long(len(x[0])), N._p(x[0]), N._p(v[0]), n, ctypes.c_double(1 - math.exp(-dt * 977.8 / gyr)))
    return f


def checks():
    n, r = 32, {}
    x = np.concatenate([N.lattice(n) + 0.25, N.lattice(n) + 0.75])                                 # two streams, no gravity
    v = np.r_[np.full((n**3, 3), 100.0), np.full((n**3, 3), -100.0)]
    f, t = brake(n, 3.0, 99.0), 0.0
    rows = []
    for i in range(60):
        f(1.0, 0.1 / 977.8, [x], [v])
        t += 0.1
        if i % 20 == 19:
            rows.append({"t_over_tau": t / 3, "here": float(np.sqrt(np.mean(v**2)) / 100), "exact": math.exp(-t / 3)})
    r["two_streams"] = {"rows": rows, "ok": bool(max(abs(q["here"] / q["exact"] - 1) for q in rows) < 0.02)}
    q = {}
    for name, m in (("gentle", (2, 0, 0)), ("sixteen_cells", (8, 0, 0))):
        g = N.Grid(128, 256.0)
        u = N.wave(g, m, 1e-3)
        a, b = (N.run(None, g, u, steps=200, brake=w)[0.0] for w in (None, brake(128)))
        q[name] = N.mode(b, m) / N.mode(a, m) - 1
    r["wave"] = {**q, "ok": bool(abs(q["gentle"]) < 0.005)}
    r["ok"] = r["two_streams"]["ok"] and r["wave"]["ok"]
    return r


def ratio():
    """Same as round 52, cold dust against the function of Gemini with the brake."""
    med, out = N.medium(N.functions()["gemini_51"]), {}
    for L in W["boxes_mpc"]:
        g = N.Grid(W["cells"], L)
        e = np.geomspace(2 * np.pi / L * 0.9, 0.9 * np.pi / g.dx, 15)
        c, d, kw = {}, {}, {}
        for sd in W["seeds"]:
            psi = N.displacement(g, N.field(sd, g))
            for m, t in ((None, c), (med, d)):
                o = N.run(m, g, psi, stops=W["z"], brake=None if m is None else brake(g.n))
                for z in W["z"]:
                    t.setdefault(str(z), []).append(B.spectra(g, o[z], e))
                print(L, sd, m is not None, o["stat"], flush=True)
        for z in c:
            s, t = np.sum([a for a, _ in c[z]], 0), np.sum([a for a, _ in d[z]], 0)
            kw[z] = {"k": (np.sum([b for _, b in c[z]], 0) / np.maximum(s, 1e-300)).tolist(), "ratio": (t / s).tolist(), "by_seed": [(u[0] / v[0]).tolist() for u, v in zip(d[z], c[z])]}
        out[str(L)] = {"edges": e.tolist(), "cells": g.n, "seeds": W["seeds"], "gemini_51": kw}
        json.dump(M.rnd(json.loads(json.dumps(out, default=float))), open(RES("rapport"), "w", encoding="utf-8"))
        print(L, kw["0.0"], flush=True)
    return out


def lensing():
    """The joint fit of round 52 with the new ratio of powers ; the fit of cold dark matter is the one of round 52."""
    T, new = _load("t151", "151_tour52_lentillage_v102.py"), json.load(open(RES("rapport"), encoding="utf-8"))
    base, read = T.OLD("tour52_lentillage_v102.json"), T.OLD
    T.OLD = lambda n: new if n == "tour52_rapport_v102.json" else read(n)
    em, q, ra = T.Emulator(T.cmb_quadratic("cold")["p"]), T.cmb_quadratic("gemini_51"), T.Ratio("gemini_51")
    out = {"ratio_k1": {str(z): float(ra(z, 1.0)) for z in (0.0, 0.25, 0.5, 1.0, 2.0)}, "fits": {}}
    print(out, flush=True)
    for k, sv in {"both": ["des", "kids"], "des": ["des"], "kids": ["kids"]}.items():
        o = T.joint(em, q, [T.Survey(s) for s in sv], ra)
        out["fits"][k] = {**o, "delta": o["total"] - base["fits"][k]["cold"]["total"]}
        print(k, round(out["fits"][k]["delta"], 2), flush=True)
    d = out["fits"]["both"]["delta"]
    out["official"] = {"delta": d, "round_52": base["official"]["delta"], "verdict": "pass" if d < T.P["pass"] else "fail" if d > T.P["fail"] else "open"}
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "lensing"
    r = M.rnd(json.loads(json.dumps({"checks": checks, "rapport": ratio, "lensing": lensing}[what](), default=float)))
    json.dump(r, open(RES({"checks": "frottement_controles", "rapport": "rapport"}.get(what, "lentillage")), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:2500])
