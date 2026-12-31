#!/usr/bin/env python3
"""Note V100, tour 50 : volet C (repère privilégié), contrôles prévus, puis contrôles après coup.

    python scripts/143_tour50_controles_v100.py repere     # moins de 1 s
    python scripts/143_tour50_controles_v100.py controles  # environ 10 min : cellules, bosse isolée, croissance à z = 3
    python scripts/143_tour50_controles_v100.py logarithme # après coup, environ 30 min : la forme témoin, réglée autrement
Sorties : results/tour50_repere_v100.json, tour50_controles_v100.json, tour50_logarithme_v100.json
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour50_{n}_v100.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t141", os.path.join(BASE, "scripts", "141_tour50_formes_v100.py"))
F = importlib.util.module_from_spec(_s)
sys.modules["t141"] = F
_s.loader.exec_module(F)
B, S, M, E, SIM, Q = F.B, F.S, F.M, F.E, F.SIM, F.Q
C = B.C
AU_PC = 4.84813681e-6
DBI = {"dbi_16.9": (16.9338, 1.77828e-05), "dbi_5.4": (5.3954, 5.62341e-06)}


# --- part C ---------------------------------------------------------------------------------------------------------------------------------------------

def alphas(a, b, lam):
    """Preferred-frame parameters of khronometric gravity, equations 15 and 16 of Bonetti and Barausse 2015."""
    return 4 * (a - 2 * b) / (b - 1), (a - 2 * b) * (-b * (3 + b + 3 * lam) - lam + a * (1 + b + 2 * lam)) / ((a - 2) * (b - 1) * (b + lam))


def frame():
    f, lam = Q["frame"], 2.0e-3                                      # canonical c_2, constants.yaml
    r = {"gemini_formula_ratio": [], "tests": []}
    for a in (1e-10, 1e-6, 1e-4):
        x, y = alphas(a, 0.0, lam)
        r["gemini_formula_ratio"].append([abs(x) / (4 * a), abs(y) / (a / 2)])
    sun = 0.00465                                                    # solar radius in au
    for n, au, l1, l2 in (("Earth orbit", 1.0, f["alpha1"], 2.5e-5), ("Neptune orbit", 30.0, f["alpha1"], 2.5e-5), ("Sun spin", sun, f["alpha1"], f["alpha2"]), ("pulsars", 0.01, f["alpha1_pulsar"], f["alpha2_pulsar"])):
        for ell in f["length_pc"]:
            a = (au * AU_PC / ell) ** 2                              # 2 (1 - mu) = 1 / (l k)^2 at k = 1 / r
            x, y = alphas(a, 0.0, lam)
            r["tests"].append({"test": n, "length_pc": ell, "alpha": a, "alpha1": x, "alpha2": y, "margin": min(l1 / abs(x), l2 / abs(y))})
    r["worst_margin"] = min(q["margin"] for q in r["tests"])
    r["respected"] = bool(r["worst_margin"] >= f["margin"])
    r["neptune_scale_against_sun_limit"] = f["alpha2"] / max(abs(q["alpha2"]) for q in r["tests"])
    return r


# --- controls --------------------------------------------------------------------------------------------------------------------------------------------

def run_to(med, z, seed):
    """Sheets of round 49, stopped at redshift z."""
    n, box = SIM["cells"], SIM["box_mpc"]
    ns, dx = SIM["sheets_per_cell"] * n, box / n
    q, psi = S.field(seed, ns, box, SIM["k_max"], 1.0, None)
    d0, f0 = S.linear_growth(SIM["z_start"])
    a = 1 / (1 + SIM["z_start"])
    x = {k: q + d0 * psi for k in "db"}
    v = {k: a**2 * S.H(a) * f0 * d0 * psi for k in "db"}
    steps = int(SIM["steps"] * math.log((1 + SIM["z_start"]) / (1 + z)) / math.log(1 + SIM["z_start"]))
    la, p = np.linspace(math.log(a), -math.log(1 + z), steps + 1), np.zeros(n)

    def forces(a, p):
        nd, nb = S.deposit(x["d"], 0, n, box), S.deposit(x["b"], 0, n, box)
        g = S.gravity((M.OD * nd + M.OB * nb) / M.OM, a, dx)
        gs = 0
        if med is not None:
            p, gs, _, _ = S.solve_s(med, p, nd / a**3, a, dx, float(np.sqrt(np.mean(g**2))))
        return -S.interp_force(x["d"], g + gs, n, box), -S.interp_force(x["b"], g, n, box), p, nd, nb

    fd, fb, p, nd, nb = forces(a, p)
    for i in range(steps):
        h = la[i + 1] - la[i]
        a0, am, a1 = math.exp(la[i]), math.exp(la[i] + h / 2), math.exp(la[i + 1])
        v["d"], v["b"] = v["d"] + fd * h / 2 / S.H(a0), v["b"] + fb * h / 2 / S.H(a0)
        dt = h / S.H(am) / am**2
        x["d"], x["b"] = x["d"] + v["d"] * dt, x["b"] + v["b"] * dt
        fd, fb, p, nd, nb = forces(a1, p)
        v["d"], v["b"] = v["d"] + fd * h / 2 / S.H(a1), v["b"] + fb * h / 2 / S.H(a1)
    return {"pk": np.abs(np.fft.rfft((M.OD * nd + M.OB * nb) / M.OM - 1)) ** 2, "k": 2 * math.pi / box * np.arange(n // 2 + 1)}


def medium(p):
    return None if p is None else B.Smooth(p) if len(p) == 2 and p[0] > 1e-3 else F.Form(p)


class SphereForm(C.Sphere):
    def __init__(self, p, n, dr):
        m = medium(p)
        self.w, self.meds = 1, {1: m}
        f = np.arange(n + 1) * dr
        self.f, self.dr, self.area, self.vol = f, dr, f[1:-1] ** 2, np.diff(f**3) / 3


def _job(a):
    kind, p, x = a
    if kind == "z":
        return a, run_to(medium(p), Q["lyman"]["z"], x)
    if kind == "cells":
        o = S.run(medium(p), seed=0, n=x)
        return a, {"pk": o["pk"], "k": o["k"]}
    C.Sphere = SphereForm
    return a, C.sphere(p, *x)


def controls():
    f = json.load(open(RES("formes"), encoding="utf-8"))["forms"]
    s = json.load(open(RES("recherche"), encoding="utf-8"))["final"]
    ps = {**{n: tuple(f[n]["p"]) for n in ("form_1", "form_2", "form_3")}, **{f"search_{i + 1}": tuple(q["p"]) for i, q in enumerate(s)}, **DBI}
    best = max((n for n in ps if n.startswith("search")), key=lambda n: s[int(n[-1]) - 1]["t"])
    cases = [(1.0, 10.0), (0.6, 10.0), (1.0, 5.0)]
    jobs = [("z", p, k) for p in [None, *ps.values()] for k in range(3)] + [("cells", p, n) for p in (None, ps[best]) for n in (SIM["cells"], 2 * SIM["cells"])]
    jobs += [("sphere", p, c) for p in (None, ps[best], ps["form_1"]) for c in cases]
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        res = pool.map(_job, jobs, chunksize=1)
    get = lambda k, p, x: next(o for (a, b, c), o in res if a == k and b == p and c == x)  # noqa: E731
    band = [0.6, 0.85]                                               # around the Lyman-alpha pivot, 0.69 per Mpc
    out = {"best": best, "z3": {}, "sphere": {}}
    for n, p in ps.items():
        out["z3"][n] = {"sheets": S.ratio([get("z", p, k) for k in range(3)], [get("z", None, k) for k in range(3)], band)}
    out["cells"] = {str(n): S.ratio([get("cells", ps[best], n)], [get("cells", None, n)], SIM["band"])[0] for n in (SIM["cells"], 2 * SIM["cells"])}
    for n in (best, "form_1"):
        out["sphere"][n] = [{"delta": c[0], "radius": c[1], "edge": get("sphere", ps[n], c)["contrast"] / get("sphere", None, c)["contrast"], "half": get("sphere", ps[n], c)["contrast_half"] / get("sphere", None, c)["contrast_half"],
                             "worst": get("sphere", ps[n], c)["worst"]} for c in cases]
    return out


# --- after the fact: the witness, one ramp only, with other settings --------------------------------------------------------------------------------------

LOG = [(a * 1e-6, n) for a in (0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 2.0) for n in (0.5, 1.0, 2.0, 4.0, 8.0, 16.0)]


def _static(p):
    return p, F.static(p), F.linear(p)


def logarithm():
    """s = A ln(1 + n / n0): an isothermal gas, one of the simplest functions."""
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        st = pool.map(_static, LOG, chunksize=1)
        ok = [p for p, r, _ in st if r["ok_galaxies"] and r["ok_far"]]
        res = pool.map(F._run, [(p, k, {}) for p in [None, *ok] for k in range(4)], chunksize=1)
    rows = [{"p": p, "ok_static": p in ok, **r, "linear": t, **(F.growth(res, p, range(4)) if p in ok else {})} for p, r, t in st]
    good = sorted([q for q in rows if q["ok_static"]], key=lambda q: -q["t"])
    return {"n": len(rows), "n_static": len(ok), "n_three": sum(q["t"] >= SIM["t_min"] for q in good), "best": good[:3], "rows": rows}


if __name__ == "__main__":
    what = sys.argv[1]
    r = M.rnd({"repere": frame, "controles": controls, "logarithme": logarithm}[what]())
    json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False)[:6000])
