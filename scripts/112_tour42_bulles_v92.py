#!/usr/bin/env python3
"""Round 42 (note V92), part A: where does the factor of two on the bubble exponent come from?

Usage: python3 scripts/112_tour42_bulles_v92.py checks | python3 scripts/112_tour42_bulles_v92.py   (about 1 min)
Independent rewrite of the late-blooming calculation of Gouttenoire and Volansky 2023 (eqs. 7, 11-13, C1-C8), as one system of
differential equations with controlled precision, compared with their fit (eq. 15) and with script 107 of round 40.
Units: vacuum energy density 1, so H = sqrt(rho) ; a = 1 at t_n = 0 ; Gamma(t_n) = H_n^4.
"""
import importlib.util, json, math, os, sys
import numpy as np, yaml
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round42"]["bubbles"]


def evolve(alpha, bh, ti=None, rtol=1e-9):
    """ln a, conformal time, radiation and false-vacuum fraction ; nucleation switched on at ti (None: always on)"""
    Hn = math.sqrt(1 + 1 / alpha); beta = bh * Hn
    big = -math.asinh(math.sqrt(alpha)) / 2                                 # a = 0
    t0, t1 = max(0.98 * big, -20 / beta), max(ti or 0.0, 0.0) + 14 / beta + 1.0
    a0 = (math.sinh(2 * (t0 - big)) ** 0.5) * alpha ** -0.25                 # exact vacuum + radiation solution
    def f(t, y, on):
        la, eta, rr, y0, y1, y2, x = y
        a, F = math.exp(min(la, 50.0)), math.exp(-min(max(x, 0.0), 600.0))
        H = math.sqrt(F + max(rr, 0.0)); de = 1 / a
        g = Hn**4 * math.exp(min(beta * t, 600)) * a**3 if on else 0.0
        dx = 4 * math.pi * y2 * de
        return [H, de, -4 * H * rr + F * dx, g, y0 * de, 2 * y1 * de, dx]
    y = [math.log(a0), 0.0, 1 / alpha / a0**4, 0, 0, 0, 0]
    kw = {"method": "DOP853", "rtol": rtol, "atol": [1e-11, 1e-11, 1e-11, 1e-10, 1e-10, 1e-10, 1e-11], "dense_output": True, "first_step": 1e-5, "max_step": 0.2 / beta}
    if ti is None:
        s = solve_ivp(f, (t0, t1), y, args=(True,), **kw).sol
    else:
        A = solve_ivp(f, (t0, ti), y, args=(False,), **kw)
        s2, s1 = solve_ivp(f, (ti, t1), A.y[:, -1], args=(True,), **kw).sol, A.sol
        s = lambda t: np.where(np.asarray(t) < ti, s1(np.minimum(t, ti)), s2(np.maximum(t, ti)))
    return {"s": s, "t0": t0, "t1": t1, "Hn": Hn, "beta": beta}


def rho(e, t):
    y = e["s"](t)
    return np.exp(-np.minimum(y[6], 600)) + y[2]


def late(alpha, bh, dc, bk=None):
    """delay of the first bubble for a contrast peaking at dc, and the time of the peak"""
    bk = bk or evolve(alpha, bh)
    def peak(ti):
        x = evolve(alpha, bh, ti)
        t = np.linspace(ti, min(ti + 14 / x["beta"], x["t1"]), 3000)
        d = rho(x, t) / rho(bk, t) - 1
        i = int(np.argmax(d))
        return d[i], t[i], x
    lo, hi = -2 / bk["beta"], 12 / bk["beta"]
    ti = brentq(lambda z: peak(z)[0] - dc, lo, hi, xtol=1e-7)
    _, tm, x = peak(ti)
    return ti, tm, x, bk


def exponent(alpha, bh, dc, vol="cone", scale="late", when="peak", bk=None, sol=None):
    ti, tm, x, bk = sol or late(alpha, bh, dc, bk)
    if when == "first bubble":
        tm = ti
    y = x["s"](tm); aH = math.exp(float(y[0])) * math.sqrt(float(rho(x, tm)))
    if scale == "background":
        yb = bk["s"](tm); aH = math.exp(float(yb[0])) * math.sqrt(float(rho(bk, tm)))
    src = bk if scale == "background" else x
    t = np.linspace(x["t0"], ti, 20001); z = src["s"](t)
    r = float(src["s"](tm)[1]) - z[1]
    V = {"cone": (1 / aH + r) ** 3, "horizon": np.full_like(r, aH**-3.0), "walls": r**3}[vol] * 4 * math.pi / 3
    return -float(np.trapezoid(x["Hn"]**4 * np.exp(x["beta"] * t) * np.exp(3 * z[0]) * V, t)), ti, tm


def fit(bh, dc):
    a, b, c = D["fit"]
    return -a * bh**b * (1 + dc) ** (c * bh)


def checks():
    out = {}
    e = evolve(100.0, 6.0, 2.0)                                              # no bubble before t = 2 : exact vacuum + radiation
    big = -math.asinh(10.0) / 2; t = np.linspace(e["t0"], 1.5, 50)
    out["exact_expansion_worst_error"] = float(np.max(np.abs(np.exp(e["s"](t)[0]) / (np.sinh(2 * (t - big)) ** 0.5 * 100**-0.25) - 1)))
    b = evolve(1e8, 60.0)                                                     # de Sitter, exact : x = 8 pi Gamma / [b (b+H) (b+2H) (b+3H)]
    tt = 0.5 * math.log(60.0**4 / (8 * math.pi)) / 60 * 1.9
    out["fast_transition"] = {"x": float(b["s"](tt)[6]), "expected": 8 * math.pi * math.exp(60 * tt) / (60 * 61 * 62 * 63)}
    x = evolve(100.0, 7.0, None, 1e-11)
    out["background_precision"] = float(np.max(np.abs(rho(x, np.linspace(-0.5, 3, 40)) / rho(evolve(100.0, 7.0), np.linspace(-0.5, 3, 40)) - 1)))
    return out


def main():
    s = importlib.util.spec_from_file_location("t107", os.path.join(ROOT, "scripts", "107_tour40_bulles_reliques_v90.py"))
    old = importlib.util.module_from_spec(s); s.loader.exec_module(old)
    out = {"rows": [], "variants": {}}
    al = D["alpha"]
    for dc in D["thresholds"]:
        for bh in D["beta_over_h"]:
            sol = late(al, bh, dc)
            n, ti, tm = exponent(al, bh, dc, sol=sol)
            o = old.share(al, bh, dc)
            row = {"beta_over_h": bh, "threshold": dc, "new": n, "old_script": o[0], "published_fit": fit(bh, dc), "delay_beta_t": ti * sol[3]["beta"], "peak_beta_t": tm * sol[3]["beta"],
                   "analytic_c29": -4 * math.pi / 3 / bh * math.exp(sol[3]["beta"] * ti)}
            out["rows"].append(row)
            if dc == 0.45:
                out["variants"][str(bh)] = {f"{v}, {sc}, {w}": exponent(al, bh, dc, v, sc, w, sol=sol)[0] for v in ("cone", "horizon", "walls") for sc in ("late", "background") for w in ("peak", "first bubble")}
            print(row, flush=True)
    r = out["rows"]
    out["worst_gap_new_old"] = max(abs(x["new"] / x["old_script"] - 1) for x in r)
    out["worst_gap_new_fit"] = max(abs(x["new"] / x["published_fit"] - 1) for x in r)
    out["verdict"] = "old script confirmed" if out["worst_gap_new_old"] < D["tolerance"] else ("published fit recovered" if out["worst_gap_new_fit"] < D["tolerance"] else "neither")
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour42_bulles_checks_v92.json" if ck else "tour42_bulles_v92.json"), "w"), indent=1)
    print(json.dumps(res if ck else {k: v for k, v in res.items() if k != "rows"}, indent=1))
