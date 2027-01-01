#!/usr/bin/env python3
"""Note V103, tour 53, volet A : quelle place reste-t-il au terme c2 quand la poussière est le khronon lui-même ?

    python scripts/154_tour53_terme_c2_v103.py        # quelques secondes
Sortie : results/tour53_terme_c2_v103.json. Hors audit, sympy pour la relation de dispersion.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t147", os.path.join(BASE, "scripts", "147_tour51_simulation_v101.py"))
N = importlib.util.module_from_spec(_s)
sys.modules["t147"] = N
_s.loader.exec_module(N)
M, F = N.M, N.F
P = M.LIT["round53"]
C = P["c2"]


def dispersion():
    """Flat space, unitary gauge, all of general relativity kept: quadratic action of R - 2 J(Y) + 2 K(Q) - c2 theta^2, the constraints solved by sympy."""
    import sympy as sp
    k, m, c2, j, al, z, zd, X = sp.symbols("k mu c2 J_Y alpha zeta zetadot X", real=True)
    th, kk = 3 * zd - X, 3 * zd**2 - 2 * zd * X + X**2               # trace and square of the extrinsic curvature
    act = kk - (1 + c2) * th**2 + 4 * k**2 * al * z + 2 * k**2 * z**2 + 2 * m**2 * al**2 - 2 * j * k**2 * al**2
    s = sp.solve([sp.diff(act, X), sp.diff(act, al)], [X, al], dict=True)[0]
    act = sp.expand(sp.simplify(act.subs(s)))
    kin, pot = sp.simplify(act.coeff(zd, 2)), sp.simplify(-act.coeff(z, 2).subs(zd, 0))
    w2 = sp.simplify(pot / kin)
    r = k**2 / (m**2 - j * k**2)
    gem = (r - 1) * c2 * k**2 / 2                                    # formula of Gemini without matter, c = 1
    return {"omega2": str(sp.factor(w2)), "kinetic": str(sp.factor(kin)), "over_gemini": str(sp.simplify(w2 / gem)), "ok": bool(sp.simplify(w2 / gem - 2 / (2 + 3 * c2)) == 0)}


def extra(k, a, c2):
    """The c2 term over the density of the dust in the equation of continuity."""
    return M.CL**2 * c2 * k**2 * a / (3 * M.H0**2 * M.OD)


def grow(kf, k, c2, a_end):
    """Two fluids of round 47 in the linear regime J_Y = -1 ; c2 multiplies the flux of the dust. Returns the contrast of matter at a_end."""
    f, rd, e2, dlnh = M.background(kf)
    od, ob = rd * M.CL**2 / (3 * M.H0**2) / e2, M.OB / M.AA**3 / e2
    r = np.zeros(len(M.AA)) if kf is None else np.minimum(M.pressure_ratio(kf, k, np.ones(len(M.AA))), 1e4)
    free, e = (M.AA >= M.GR["a_drag"]).astype(float), extra(k, M.AA, c2)

    def rhs(i, y):
        dd, vd, db, vb = y
        fr, b = 2 + dlnh[i], ob[i] * db
        return np.array([vd * (1 + e[i]), -fr * vd + 1.5 * (od[i] * dd * (1 - r[i]) + b), vb * free[i], (-fr * vb + 1.5 * (od[i] * dd + b)) * free[i]])
    y, h = np.array([1.0, 0.3, 0, 0]), M.LNA[2] - M.LNA[0]
    for n in range(M.N_A):
        i = 2 * n
        if M.AA[i] >= a_end:
            break
        k1 = rhs(i, y)
        k2 = rhs(i + 1, y + h / 2 * k1)
        k3 = rhs(i + 1, y + h / 2 * k2)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + rhs(i + 2, y + h * k3))
        if abs(y[0]) > 1e30:
            return math.inf
    return (M.OD * y[0] + M.OB * y[2]) / M.OM


def bound(kf, k, z, tol):
    a, g0 = 1 / (1 + z), grow(kf, k, 0.0, 1 / (1 + z))
    out = {"amplitude_without": g0 / grow(None, k, 0.0, a)}
    for name, sg in (("positive", 1), ("negative", -1)):
        f = lambda x: abs(grow(kf, k, sg * 10**x, a) / g0 - 1) - tol  # noqa: E731
        out[name] = sg * 10 ** brentq(f, -14, math.log10(0.5 / extra(k, 1.0, 1.0)) + 1.0)
    return out


def main():
    N.E.set_grid()
    fs, out = N.functions(), {"dispersion": dispersion(), "functions": {}}
    print(out["dispersion"], flush=True)
    for n in ("gemini_51", "best_51", "best_50", "dbi_5.4", "cold"):
        p = None if n == "cold" else fs[n]
        kf = None if p is None else M.DBI(*p) if len(p) == 2 and p[0] > 1e-3 else F.table(p)
        out["functions"][n] = {x: bound(kf, C[x]["k"], C[x]["z"], C[x]["tolerance"]) for x in ("lyman", "large")}
    g = out["functions"]["gemini_51"]
    out["bound"] = {s: min((g[x][s] for x in g), key=abs) for s in ("positive", "negative")}
    kf = F.table(fs["gemini_51"])
    out["canonical"] = {"c2": C["canonical"], "extra_over_density_k0.2_today": extra(0.2, 1.0, C["canonical"]), "growth_k0.2_today": grow(kf, 0.2, C["canonical"], 1.0) / grow(None, 0.2, 0.0, 1.0),
                        "over_bound": C["canonical"] / out["bound"]["positive"], "gemini_extra_at_5.8e-3": extra(0.2, 1.0, 5.8e-3), "rate_over_H0_mu4": M.CL / 4 * math.sqrt(5.8e-3 / 2) / M.H0}
    # uniform brake of Gemini: 3 billion years after z = 2.4, linear growth
    g3, e2 = 977.8 / P["friction"]["gyr"], lambda a: M.OM / a**3 + M.OR / a**4 + M.OL  # noqa: E731

    def growth(brake):
        la = np.linspace(math.log(1e-2), 0, 8001)
        y, h = np.array([1e-2, 1e-2]), la[1] - la[0]

        def rhs(u, y):
            a = math.exp(u)
            q = e2(a)
            dl = -0.5 * (3 * M.OM / a**3 + 4 * M.OR / a**4) / q
            return np.array([y[1], -(2 + dl + (g3 / (M.H0 * math.sqrt(q)) if brake and a > 1 / (1 + P["friction"]["z_start"]) else 0)) * y[1] + 1.5 * M.OM / a**3 / q * y[0]])
        for u in la[:-1]:
            k1 = rhs(u, y)
            k2 = rhs(u + h / 2, y + h / 2 * k1)
            k3 = rhs(u + h / 2, y + h / 2 * k2)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + rhs(u + h, y + h * k3))
        return y[0]
    out["uniform_brake_loss"] = 1 - growth(True) / growth(False)
    return out


if __name__ == "__main__":
    r = M.rnd(json.loads(json.dumps(main(), default=float)))
    json.dump(r, open(os.path.join(BASE, "results", "tour53_terme_c2_v103.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1))
