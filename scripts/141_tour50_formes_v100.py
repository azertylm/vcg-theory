#!/usr/bin/env python3
"""Note V100, tour 50, volets A et B : fonctions lisses à deux étages, épreuves 1 à 3 (croissance, galaxies, abords).

    python scripts/141_tour50_formes_v100.py checks      # environ 1 min
    python scripts/141_tour50_formes_v100.py formes      # environ 10 min : les quatre formes de Gemini
    python scripts/141_tour50_formes_v100.py recherche   # environ 40 min : 432 réglages
Sorties : results/tour50_formes_v100.json, results/tour50_recherche_v100.json
"""
import importlib.util
import itertools
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour50_{n}_v100.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t138", os.path.join(BASE, "scripts", "138_tour49_exemples_publies_v99.py"))
B = importlib.util.module_from_spec(_s)
sys.modules["t138"] = B
_s.loader.exec_module(B)
S, M, E, SIM = B.S, B.M, B.E, B.SIM
Q = M.LIT["round50"]
CR, CG = E.CR, M.CRIT


def shape(p, n):
    """s(n). Five numbers: ramp and wall ; two numbers: logarithm."""
    n = np.asarray(n, float)
    if len(p) == 2:
        return p[0] * np.log1p(n / p[1])
    s1, n1, s2, n2, q = p
    return s1 * n / (n + n1) + s2 / (1 + np.exp(np.clip(-q * np.log(n / n2), -700, 700)))


def table(p):
    return M.Table(lambda f: shape(p, f / M.I0), n=40001)


class Form(B.Smooth):
    """Medium of the sheet simulation for any s(n)."""

    def __init__(self, p):
        self.y = np.linspace(math.log(1e-2), math.log(1e9), 400001)
        self.n = np.exp(self.y)
        self.s = shape(p, self.n) * M.CL**2
        self.s = np.maximum.accumulate(self.s + 1e-9 * np.arange(len(self.n)) / len(self.n))
        self.sn, self.it = np.gradient(self.s, self.n), 0


def static(p, full=True):
    """Tests 2 and 3, and the velocity between 50 and 400 kpc. Without full, stops at the first failure."""
    kf, r = table(p), {"galaxies": {}, "far": {}}
    for z in (2.0, 1.0, 0.5, 0.0):
        r["galaxies"][str(z)] = E.galaxies(kf, z)
        if not full and r["galaxies"][str(z)] < CR["share"]:
            return {**r, "ok_galaxies": False, "ok_far": None}
    for z in CR["far_redshifts"]:
        r["far"][str(z)] = E.far(kf, z)
    r["ok_galaxies"] = bool(min(r["galaxies"].values()) >= CR["share"])
    r["ok_far"] = bool(max(r["far"].values()) <= CR["far_ratio"])
    if full:
        keep = CR["far_kpc"]
        r["profile"] = {}
        for x in Q["profile_kpc"]:
            CR["far_kpc"] = x
            r["profile"][str(int(x))] = E.far(kf, 0.0)
        CR["far_kpc"] = keep
    return r


def linear(p, ks=(0.05, 0.1, 0.2, 1.0)):
    E.set_grid()
    return dict(zip(map(str, ks), map(float, E.transfer(table(p), list(ks), "mond"))))


def _run(a):
    p, seed, kw = a
    o = S.run(None if p is None else Form(p), seed=seed, **kw)
    return p, seed, {k: o[k] for k in ("pk", "pk_b", "k", "worst", "bad")}


def growth(res, p, seeds):
    v, w = ([o for a, s, o in res if a == b and s in seeds] for b in (p, None))
    return {**{n: S.ratio(v, w, SIM[k])[0] for n, k in (("t", "band"), ("t_large", "band_large"), ("t_small", "band_small"))}, "t_err": S.ratio(v, w, SIM["band"])[1], "worst": max(o["worst"] for o in v), "bad_steps": sum(o["bad"] for o in v)}


def checks():
    """Tiny waves against equation 4.31 for form 1, and the general table against the DBI class."""
    k, r = 2 * math.pi / 200 * 6, {}
    p = tuple(Q["forms"]["form_1"])
    c, z = (S.run(m, single=(k, 1e-5), box=200.0, n=512, steps=2000) for m in (Form(p), None))
    i = int(np.argmax(z["pk"]))
    keep = M.DBI
    M.DBI = lambda *a: table(p)
    r["equation_4_31"] = B.since_start((1.0, 1.0), [k])[0]
    M.DBI = keep
    r["tiny_wave"] = math.sqrt(c["pk"][i] / z["pk"][i])
    d = M.DBI(16.9338, 1.77828e-05)
    t = M.Table(d.s, wall=d.wall, n=40001)
    r["dbi_galaxies"], r["table_galaxies"] = E.galaxies(d, 1.0), E.galaxies(t, 1.0)
    r["ok"] = bool(abs(r["tiny_wave"] / r["equation_4_31"] - 1) < 0.01 and abs(r["dbi_galaxies"] - r["table_galaxies"]) < 0.02)
    return r


def forms():
    fs, seeds = {n: tuple(p) for n, p in Q["forms"].items()}, range(SIM["seeds"])
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        res = pool.map(_run, [(p, s, {}) for p in [None, *fs.values()] for s in seeds], chunksize=1)
        st = dict(zip(fs, pool.map(static, fs.values(), chunksize=1)))
    out = {}
    for n, p in fs.items():
        g = growth(res, p, seeds)
        out[n] = {"p": p, **g, "linear": linear(p), **st[n], "ok_growth": bool(g["t"] >= SIM["t_min"])}
        out[n]["three"] = bool(out[n]["ok_growth"] and out[n]["ok_galaxies"] and out[n]["ok_far"])
    return {"checks": checks(), "forms": out}


def _static(p):
    r = static(p, False)
    return p, r, (linear(p) if r["ok_galaxies"] and r["ok_far"] else None)


def search():
    g, c = Q["grid"], Q["search"]
    ps = list(itertools.product(*(g[k] for k in ("s1", "n1", "s2", "n2", "p"))))
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        st = pool.map(_static, ps, chunksize=2)
        ok = sorted([(p, r, t) for p, r, t in st if t], key=lambda q: -q[2]["0.2"])
        best = [p for p, _, _ in ok[:c["keep"]]]
        res = pool.map(_run, [(p, s, {}) for p in [None, *best] for s in c["seeds"]], chunksize=1)
        first = sorted([{"p": p, **growth(res, p, c["seeds"]), "linear": t, "galaxies": r["galaxies"], "far": r["far"]} for p, r, t in ok[:c["keep"]]], key=lambda q: -q["t"])
        fin = [q["p"] for q in first[:c["final"]]]
        res = pool.map(_run, [(p, s, {}) for p in [None, *fin] for s in c["final_seeds"]], chunksize=1)
        full = dict(zip(fin, pool.map(static, fin, chunksize=1)))
    last = [{"p": p, **growth(res, p, c["final_seeds"]), "linear": linear(p), **full[p]} for p in fin]
    for q in last:
        q["ok_growth"] = bool(q["t"] >= SIM["t_min"])
        q["three"] = bool(q["ok_growth"] and q["ok_galaxies"] and q["ok_far"])
    return {"n_grid": len(ps), "n_galaxies": sum(r["ok_galaxies"] for _, r, _ in st), "n_static": len(ok), "first": first, "final": last,
            "linear_of_all_static": [{"p": p, "t": t["0.2"]} for p, _, t in ok]}


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "formes"
    r = M.rnd({"checks": checks, "formes": forms, "recherche": search}[what]())
    if what != "checks":
        json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:9000])
