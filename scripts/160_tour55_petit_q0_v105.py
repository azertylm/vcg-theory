#!/usr/bin/env python3
"""Note V105, tour 55 : AeST (Skordis et Zlosnik 2021) avec un petit Q0. La porte est-elle ouverte ?

    python scripts/160_tour55_petit_q0_v105.py formel    # environ 1 min, sympy : loi de conservation, masse du vecteur, alpha 1
    python scripts/160_tour55_petit_q0_v105.py carte     # environ 1 min : croissance de l'instabilité, carte (Q0, KB), gravité à 10 kpc sans frein
Sorties : results/tour55_{formel,carte}_v105.json. Hors audit.

Unités du calcul formel : c = 1, G = 1. Champs : phi = Q0 t + f, vecteur A (vitesse), potentiel P ; X = grad f + Q0 A ; V = 2 - KB.
"""
import importlib.util
import json
import math
import os
import random
import sys

import numpy as np
from scipy.integrate import solve_ivp

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour55_{n}_v105.json")  # noqa: E731
C_KMS, GYR = 299792.458, 977.792                                     # km/s ; Gyr in 1 Mpc/(km/s)


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


def save(r, what):
    json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=float)


# --- formal part ---------------------------------------------------------------------------------------------------------------------------------------------

def el(sp, L, q, co):
    """Euler-Lagrange derivative for a Lagrangian with first derivatives."""
    return sp.diff(L, q) - sum(sp.diff(sp.diff(L, sp.diff(q, u)), u) for u in co)


def covariant():
    """Y, Q, F^2 and J.grad(phi) from their definitions, when Q0 is as small as a velocity: d/dt, Q0 and A count e, f and P count e^2."""
    import sympy as sp
    T, x, y, z, e = sp.symbols("T x y z e", real=True)
    Q0 = sp.symbols("Q_0", positive=True)
    co = (T, x, y, z)
    P, f = (sp.Function(n)(*co) for n in ("P", "f"))
    A3 = [sp.Function(f"A{i}")(*co) for i in range(3)]
    t = _load("t158", "158_tour54_aest_v104.py")
    short, power = (lambda q, n: sum(sp.expand(q).coeff(t.e, k) * t.e**k for k in range(n + 1))), t.power
    e = t.e
    d = lambda q, m: e * sp.diff(q, T) if m == 0 else sp.diff(q, co[m])  # noqa: E731
    g = [-power(2 * e**2 * P, -1)] + [power(-2 * e**2 * P, -1)] * 3  # inverse metric, Phi = Psi = P
    al = [e * q for q in A3]
    a2 = short(sum(q**2 for q in al) * g[1], 6)
    A = [-short(power(a2, sp.Rational(1, 2)) * power(2 * e**2 * P, sp.Rational(1, 2)), 6)] + al
    Au = [short(g[i] * A[i], 6) for i in range(4)]
    dp = [e * Q0 + e**3 * sp.diff(f, T)] + [e**2 * sp.diff(f, u) for u in co[1:]]
    Q = sum(Au[m] * dp[m] for m in range(4))
    Y = sum(g[m] * dp[m] ** 2 for m in range(4)) + Q**2
    F = [[d(A[n], m) - d(A[m], n) for n in range(4)] for m in range(4)]
    J = [sum(Au[m] * F[m][n] for m in range(4)) for n in range(4)]
    JP = sum(g[n] * J[n] * dp[n] for n in range(4))
    X = [sp.diff(f, u) + Q0 * a for u, a in zip(co[1:], A3)]
    half = sum(a**2 for a in A3) / 2
    s = sp.diff(f, T) / Q0 - P + half + sum(a * sp.diff(f, u) for a, u in zip(A3, co[1:])) / Q0
    acc = [sp.diff(A3[i], T) + sp.diff(P, co[i + 1]) + sum(A3[k] * sp.diff(A3[i], co[k + 1]) for k in range(3)) for i in range(3)]
    f0 = [sp.diff(A3[i], T) + sp.diff(P + half, co[i + 1]) for i in range(3)]
    c = lambda q, k: sp.expand(q).coeff(e, k)  # noqa: E731
    r = {"Q = Q0 (1 + s)": [c(Q, 1) - Q0, c(Q, 2), sp.simplify(c(Q, 3) - Q0 * s)],
         "Y = |X|^2": [c(Y, 2), c(Y, 3), sp.simplify(c(Y, 4) - sum(q**2 for q in X))],
         "J.grad phi = J.X": [c(JP, 2), c(JP, 3), sp.simplify(c(JP, 4) - sum(a * b for a, b in zip(acc, X)))],
         "F_0i = d_t A + grad(P + A^2/2)": [sp.simplify(c(F[0][i + 1], 2) - f0[i]) for i in range(3)]}
    return {k: {"remainders": [str(q) for q in v], "ok": all(q == 0 for q in v)} for k, v in r.items()}


def conservation():
    """Gemini's law: d_t (bare + pol) + div[(bare + pol) A] = div[bare X / Q0]. One direction of space, then spherical symmetry ; K and U left free."""
    import sympy as sp
    T, x, u = sp.symbols("T x u", real=True)
    Q0, KB = sp.symbols("Q_0 K_B", positive=True)
    V, out = 2 - KB, {}
    P, f, A, rb = (sp.Function(n)(T, x) for n in ("P", "f", "A", "rho_b"))
    K, U = sp.Function("K"), sp.Function("U")
    for name, w in (("planar", 1), ("spherical", x**2)):
        div = lambda q: sp.diff(w * q, x) / w  # noqa: E731
        X = sp.diff(f, x) + Q0 * A
        q = sp.diff(f, T) + Q0 * (-P + A**2 / 2) + A * sp.diff(f, x)
        E = sp.diff(A, T) + A * sp.diff(A, x) + sp.diff(P, x)
        L = w * (-2 * sp.diff(P, x) ** 2 + KB * E**2 + 2 * V * E * X - V * X**2 - U(X**2) + 2 * K(q) - 16 * sp.pi * rb * P)
        Kp, Up = (sp.Subs(sp.diff(F(u), u), u, a).doit() for F, a in ((K, q), (U, X**2)))
        bare, pol = Q0 * Kp / (8 * sp.pi), div(V * X + KB * E) / (8 * sp.pi)
        co = (T, x)
        ef, ea, ep = (el(sp, L, g, co) / w for g in (f, A, P))
        law = sp.diff(bare + pol, T) + div((bare + pol) * A) - div(bare * X / Q0)
        out[name] = {"law": str(sp.simplify(sp.expand(law + Q0 * ef / (16 * sp.pi) + div(ea) / (16 * sp.pi)))),
                     "gravity": str(sp.simplify(ep / (16 * sp.pi) - (div(sp.diff(P, x)) / (4 * sp.pi) - rb - bare - pol))),
                     "phi": str(sp.simplify(Q0 * ef / (16 * sp.pi) + sp.diff(bare, T) + div(bare * A) + V * Q0 / (8 * sp.pi) * div(E - (1 + Up / V) * X)))}
    out["ok"] = all(v == "0" for k in ("planar", "spherical") for v in out[k].values())
    return out


def conservation_3d(tries=3, seed=55):
    """The same law in three dimensions, with the extra term div[X x curl A] / (4 pi G_N): exact rational test on random polynomial fields."""
    import sympy as sp
    rng = random.Random(seed)
    T, x, y, z = co = sp.symbols("T x y z", real=True)
    S3, out = co[1:], []
    Q0, KB = sp.Rational(3, 7), sp.Rational(2, 5)
    V = 2 - KB
    fs = [sp.Function(n)(*co) for n in ("f", "P", "A0", "A1", "A2")]
    f, P, A = fs[0], fs[1], fs[2:]
    grad = lambda q: [sp.diff(q, u) for u in S3]  # noqa: E731
    div = lambda v: sum(sp.diff(a, u) for a, u in zip(v, S3))  # noqa: E731
    dot = lambda a, b: sum(p * q for p, q in zip(a, b))  # noqa: E731
    cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]  # noqa: E731
    curl = [sp.diff(A[2], y) - sp.diff(A[1], z), sp.diff(A[0], z) - sp.diff(A[2], x), sp.diff(A[1], x) - sp.diff(A[0], y)]
    X = [a + Q0 * b for a, b in zip(grad(f), A)]
    q = sp.diff(f, T) + Q0 * (-P + dot(A, A) / 2) + dot(A, grad(f))
    F0 = [sp.diff(a, T) + b for a, b in zip(A, grad(P + dot(A, A) / 2))]
    J = [sp.diff(A[i], T) + sp.diff(P, S3[i]) + sum(A[k] * sp.diff(A[i], S3[k]) for k in range(3)) for i in range(3)]
    k2, k3, u1, u2 = sp.Rational(5, 3), sp.Rational(1, 4), sp.Rational(1, 6), sp.Rational(2, 9)
    Y = dot(X, X)
    L = KB * dot(F0, F0) - KB * dot(curl, curl) + 2 * V * dot(J, X) - V * Y - u1 * Y - u2 * Y**2 + 2 * (k2 * q**2 + k3 * q**3)
    bare = Q0 * (2 * k2 * q + 3 * k3 * q**2) / (8 * sp.pi)
    pol = div([V * a + KB * b for a, b in zip(X, F0)]) / (8 * sp.pi)
    v = [-a / Q0 for a in grad(f)]
    law = sp.diff(bare + pol, T) + div([bare * a + pol * b for a, b in zip(v, A)]) - V / (8 * sp.pi) * div(cross(X, curl))
    ef, ea = el(sp, L, f, co), [el(sp, L, a, co) for a in A]
    full = law + Q0 * ef / (16 * sp.pi) + div(ea) / (16 * sp.pi)
    noturn = full + V / (8 * sp.pi) * div(cross(X, curl))
    for _ in range(tries):
        poly = {g: sum(sp.Rational(rng.randint(-9, 9), rng.randint(1, 5)) * T**i * x**a * y**b * z**c for i in range(3) for a in range(3) for b in range(3) for c in range(3) if i + a + b + c <= 3) for g in fs}
        at = {u: sp.Rational(rng.randint(-5, 5), 3) for u in co}
        val = lambda q: sp.nsimplify(sp.simplify(q.subs(poly).doit().subs(at)))  # noqa: E731, B023
        out.append({"law": str(val(full)), "without_the_turning_term": float(val(noturn))})
    return {"tests": out, "ok": all(o["law"] == "0" for o in out), "turning_term_needed": all(abs(o["without_the_turning_term"]) > 1e-9 for o in out)}


def vector_mass():
    """Small perturbation of the vector on an expanding background, without the perturbation of the metric (short against the horizon)."""
    import sympy as sp
    t, x, y, z, e = co5 = sp.symbols("t x y z e", real=True)
    co = co5[:4]
    KB = sp.symbols("K_B", positive=True)
    a, ph = sp.Function("a")(t), sp.Function("phi")(t)
    V, H = 2 - KB, sp.diff(a, t) / a
    K0, K1, K2 = sp.symbols("K_0 K_1 K_2")
    b, f = sp.Function("b")(t, z), sp.Function("f")(t, z)
    K1t = sp.Function("K_1")(t)
    res = {}
    for name, i, ff in (("across", 1, 0), ("along", 3, f)):
        Ai = [0, 0, 0]
        Ai[i - 1] = e * b
        A0 = -(1 + e**2 * b**2 / (2 * a**2))
        A = [A0, *Ai]
        g = [-1, 1 / a**2, 1 / a**2, 1 / a**2]
        dp = [sp.diff(ph, t) + e * sp.diff(ff, t) if ff != 0 else sp.diff(ph, t)] + [e * sp.diff(ff, u) if ff != 0 else 0 for u in co[1:]]
        Au = [g[m] * A[m] for m in range(4)]
        F = [[sp.diff(A[n], co[m]) - sp.diff(A[m], co[n]) for n in range(4)] for m in range(4)]
        Q = sum(Au[m] * dp[m] for m in range(4))
        Yy = sum(g[m] * dp[m] ** 2 for m in range(4)) + Q**2
        F2 = sum(g[m] * g[n] * F[m][n] ** 2 for m in range(4) for n in range(4))
        JP = sum(g[n] * dp[n] * sum(Au[m] * F[m][n] for m in range(4)) for n in range(4))
        dQ = Q - sp.diff(ph, t)
        L = a**3 * (-KB / 2 * F2 + 2 * V * JP - V * Yy + 2 * (K0 + K1t * dQ + K2 * dQ**2 / 2))
        L2 = sp.expand(sp.series(sp.expand(L), e, 0, 3).removeO()).coeff(e, 2)
        eq = sp.expand(el(sp, L2, b, (t, z)) / (2 * a))
        qb = sp.diff(ph, t)
        if ff == 0:
            want = -KB * (sp.diff(b, t, 2) + H * sp.diff(b, t) - sp.diff(b, z, 2) / a**2) + (K1t * qb - V * qb * (qb + H) - V * sp.diff(ph, t, 2)) * b
            res[name] = str(sp.simplify(eq - want))
        else:                                                        # no pressure: d f / dt = 0, as in the published limit Pi -> 0
            chi = sp.diff(f, z) + qb * b
            want = -KB * (sp.diff(b, t, 2) + H * sp.diff(b, t)) + (K1t - V * (qb + H)) * chi - V * sp.diff(ph, t, 2) * b
            d = sp.expand(eq - want)
            d = d.subs(sp.diff(f, t, z), 0).subs(sp.diff(f, z, t), 0)
            res[name] = str(sp.simplify(d))
    res["ok"] = all(v == "0" for v in res.values())
    res["reading"] = "K_B (d_t^2 + H d_t) chi = Q0 [K' - (2 - K_B)(Q0 + H)] chi, as in equation 12 of the 2021 article ; Gemini's formula has no H"
    return res


def decoupling():
    """Flat space, no dust: a moving source only acts through g_0i = W_i. F^2, Y and J.grad(phi) do not contain W when the vector is written with its lower index, so W obeys Einstein's equation with the bare constant."""
    import sympy as sp
    t, x, y, z, e = sp.symbols("t x y z e", real=True)
    Q0 = sp.symbols("Q_0", positive=True)
    b, W = sp.Function("b")(t, z), sp.Function("W")(t, z)            # transverse: along x, depending on z
    g = sp.Matrix([[-1, e * W, 0, 0], [e * W, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    gi = g.inv()
    a0 = sp.symbols("a0")
    A = [-1 + a0, e * b, 0, 0]
    unit = sum(gi[m, n] * A[m] * A[n] for m in range(4) for n in range(4)) + 1
    c2 = sp.solve(sp.series(sp.expand(unit.subs(a0, e**2 * sp.Symbol("c"))), e, 0, 3).removeO().coeff(e, 2), sp.Symbol("c"))[0]
    A[0] = -1 + e**2 * c2
    co, dp = (t, x, y, z), [Q0, 0, 0, 0]
    Au = [sum(gi[m, n] * A[n] for n in range(4)) for m in range(4)]
    F = [[sp.diff(A[n], co[m]) - sp.diff(A[m], co[n]) for n in range(4)] for m in range(4)]
    Q = sum(Au[m] * dp[m] for m in range(4))
    two = lambda q: sp.expand(sp.series(sp.simplify(q), e, 0, 3).removeO()).coeff(e, 2)  # noqa: E731
    Y = two(sum(gi[m, n] * dp[m] * dp[n] for m in range(4) for n in range(4)) + Q**2)
    F2 = two(sum(gi[m, p] * gi[n, q] * F[m][n] * F[p][q] for m in range(4) for n in range(4) for p in range(4) for q in range(4)))
    JP = two(sum(gi[n, p] * dp[p] * sum(Au[m] * F[m][n] for m in range(4)) for n in range(4) for p in range(4)))
    r = {"Y - Q0^2 b^2": str(sp.simplify(Y - Q0**2 * b**2)), "F^2 + 2 b_t^2 - 2 b_z^2": str(sp.simplify(F2 + 2 * sp.diff(b, t) ** 2 - 2 * sp.diff(b, z) ** 2)), "J.grad phi - Q0 d_t(b^2)/2": str(sp.simplify(JP - Q0 * sp.diff(b**2, t) / 2))}
    return {**r, "ok": all(v == "0" for v in r.values())}


def alpha1():
    """Preferred-frame parameter: the transverse part of g_0i is that of Einstein with the bare constant, g_00 has G_N ; compared with Einstein-aether (Foster and Jacobson 2006)."""
    import sympy as sp
    KB, lam = sp.symbols("K_B lambda_s", positive=True)
    ratio = (1 - KB / 2) / (1 + 1 / lam)                             # bare constant / G_N (2022 article, equation 2)
    a = 8 * (ratio - 1)                                              # transverse g_0i = -(4 + alpha_1 / 2) V_i, in units of G_N
    c1, c3, c4 = KB, -KB, (2 - KB) / (1 + lam)
    fj = -8 * (c3**2 + c1 * c4) / (2 * c1 - c1**2 + c3**2)
    gem = -4 * (KB + (2 - KB) / (1 + lam))
    return {"from_the_vector_action_minus_gemini": str(sp.simplify(a - gem)), "einstein_aether_minus_gemini": str(sp.simplify(fj - gem)), "ok": bool(sp.simplify(a - gem) == 0 and sp.simplify(fj - gem) == 0), "large_lambda": "alpha_1 = -4 K_B"}


def formal():
    r = {"definitions": covariant(), "conservation": conservation(), "conservation_3d": conservation_3d(), "vector_mass": vector_mass(), "decoupling": decoupling(), "alpha1": alpha1()}
    r["ok"] = all(q["ok"] for q in r["definitions"].values()) and all(r[k]["ok"] for k in ("conservation", "conservation_3d", "vector_mass", "decoupling", "alpha1"))
    save(r, "formel")
    print(json.dumps(r, indent=1, ensure_ascii=False))
    return r


# --- growth of the instability -------------------------------------------------------------------------------------------------------------------------------

def setting():
    T2 = _load("t150", "150_tour52_coquilles_v102.py")
    return T2, T2.M, T2.M.LIT["round55"]


class Sky:
    def __init__(self, M):
        self.m, self.c, self.l, self.r, self.h = M.OM, M.OD, M.OL, M.OR, M.H0 / C_KMS        # h in 1/Mpc

    def hubble(self, a):
        return self.h * np.sqrt(self.m / a**3 + self.r / a**4 + self.l)

    def drift(self, a):                                              # d ln H / d ln a
        e = self.m / a**3 + self.r / a**4 + self.l
        return -(3 * self.m / a**3 + 4 * self.r / a**4) / (2 * e)

    def source(self, a, Q0, KB):
        """S in chi'' + (1 + dlnH/dlna) chi' = S chi, derivatives in ln a: positive = unstable."""
        H = self.hubble(a)
        return (3 * self.h**2 * self.c / a**3 - (2 - KB) * Q0 * (Q0 + H)) / (KB * H * H)


def growth(sky, Q0, KB, a0, a1):
    """ln of the largest amplification of the velocity of the vector against the dust, |chi| / a, between a0 and a1."""
    def rhs(n, y):
        a = math.exp(n)
        return [sky.source(a, Q0, KB) - y[0] ** 2 - (1 + sky.drift(a)) * y[0], y[0] - 1]

    n0, n1 = math.log(a0), math.log(a1)
    top = lambda n, y: y[0] - 1 + 1e-9  # noqa: E731
    top.terminal, top.direction = True, -1
    best, u, tot = 0.0, 1.0, 0.0
    while n0 < n1 - 1e-9:                                            # u = dln chi / dln a ; the velocity only grows while u > 1
        q = solve_ivp(rhs, (n0, n1), [u, 0.0], method="LSODA", rtol=1e-8, atol=1e-10, events=top, max_step=0.05)
        tot += q.y[1, -1]
        best = max(best, tot)
        if q.status != 1:
            break
        n0 = q.t[-1]
        if sky.source(math.exp(min(n0 + 1.0, 0.0)), Q0, KB) <= 0 and sky.source(1.0, Q0, KB) <= 0:
            break                                                    # stable from now on
        n0, u = n0 + 0.05, 1.0                                       # friction of the matter era ; restart a little later
    return best


def check_growth(sky):
    """Known case: S constant in the radiation era gives u (u - 1) = S."""
    class Flat(Sky):
        def __init__(self):
            pass

        def drift(self, a):
            return -2.0

        def source(self, a, Q0, KB):
            return 6.0
    got = growth(Flat(), 0, 0, 1e-6, 1e-2)
    want = (3 - 1) * math.log(1e4)
    return {"got": got, "want": want, "ok": bool(abs(got / want - 1) < 0.1)}


def brute(sky, Q0, KB, a0, a1):
    """The same growth, chi and its derivative integrated directly (for mild cases)."""
    f = lambda n, y: [y[1], sky.source(math.exp(n), Q0, KB) * y[0] - (1 + sky.drift(math.exp(n))) * y[1]]  # noqa: E731
    n = np.linspace(math.log(a0), math.log(a1), 4000)
    q = solve_ivp(f, (n[0], n[-1]), [a0, a0], method="DOP853", t_eval=n, rtol=1e-10, atol=1e-30)
    return float(np.log(np.max(np.abs(q.y[0]) / np.exp(n))))


def limit(sky, a):
    """Smallest Q0 (1/Mpc) for which the vector is stable at a, K_B small ; with the H term and without it (Gemini)."""
    H, k = sky.hubble(a), 1.5 * sky.h**2 * sky.c / a**3
    return {"with_H": float((-H + math.sqrt(H * H + 4 * k)) / 2), "gemini": float(math.sqrt(k))}


def chart():
    T2, M, P = setting()
    sky, G, D = Sky(M), P["growth"], P["map"]
    a0, ac, l10 = G["a_start"], 1 / (1 + G["z_cmb"]), math.log(10)
    r = {"check": check_growth(sky), "limits": {str(z): limit(sky, 1 / (1 + z)) for z in (0, 1090, 3400)}}
    r["examples"] = {k: {**q, "log10_cmb": growth(sky, q["Q0"], q["KB"], a0, ac) / l10, "log10_today": growth(sky, q["Q0"], q["KB"], a0, 1.0) / l10, "brute_log10_cmb": brute(sky, q["Q0"], q["KB"], 1e-7, ac) / l10} for k, q in P["examples"].items()}
    # galaxies of SPARC, law mu_2D alone, last measured radius
    dv, tm = [], []
    for g in T2.galaxy_table().values():
        x = g["r"][-1] / 1e3
        gn = M.G * np.interp(g["r"][-1], *g["gal"]) / x**2
        gg = float(M.nu(gn / M.A0) * gn)
        dv.append((gg - gn) / math.sqrt(gg * x) / C_KMS)             # velocity gap over rotation velocity, times Q0 (1/Mpc)
        tm.append((1 - gn / gg) / C_KMS * GYR)                       # shortest time, Gyr, times Q0
    dv, tm = np.median(dv), np.median(tm)
    r["galaxies"] = {"n": len(T2.galaxy_table()), "Q0_max_for_a_real_difference": float(dv / D["drift"]), "Q0_min_to_have_the_time": float(tm / D["build_gyr"]), "years_for_Q0_1e-4": float(tm / 1e-4), "gap_over_rotation_at_Q0_1": float(dv)}
    qs, ks = np.geomspace(*D["Q0"], 57), np.geomspace(D["KB"][0], D["KB"][1], 51)
    lo, hi = r["galaxies"]["Q0_min_to_have_the_time"], r["galaxies"]["Q0_max_for_a_real_difference"]
    use = np.unique(np.r_[qs[(qs >= lo) & (qs <= hi)], lo, hi])
    grid = np.array([[growth(sky, q, k, a0, 1.0) / l10 for q in qs] for k in ks])
    win = np.array([[growth(sky, q, k, a0, 1.0) / l10 for q in use] for k in ks])
    r["grid"] = {"Q0": qs.tolist(), "KB": ks.tolist(), "log10_today": np.round(grid, 2).tolist()}
    r["window"] = {"Q0": use.tolist(), "log10_today": np.round(win, 2).tolist()}
    mild, kp = math.log10(G["mild"]), P["alpha1"]["pulsars"] / 4
    ok = win < mild
    r["KB_max_pulsars"], r["KB_max_solar_system"] = kp, P["alpha1"]["solar_system"] / 4
    r["KB_min_without_pulsars"] = float(ks[ok.any(1)].min()) if ok.any() else None
    small = {str(k): min(growth(sky, q, k, a0, 1.0) / l10 for q in use) for k in (kp, P["alpha1"]["solar_system"] / 4)}
    r["smallest_growth_in_the_window"] = small
    r["verdict"] = "closed" if not ok.any() else "open" if small[str(kp)] < mild else "closed_by_pulsars"
    r["cells"] = {"total": int(win.size), "pass": int(ok.sum())}
    r["after_the_fact"] = {"KB_min_by_threshold": {str(n): float(ks[(win < n).any(1)].min()) for n in (3, 5, 7, 10)}, "factor_to_the_pulsars": r["KB_min_without_pulsars"] / kp if ok.any() else None,
                           "examples_over_the_pulsar_limit": {k: q["KB"] / kp for k, q in P["examples"].items()}}
    # no brake: gravity at 10 kpc in the runs of round 52 (large Q0 is the one-field theory)
    rows = json.load(open(T2.RES("coquilles"), encoding="utf-8"))["rows"]["gemini_51"]
    v = [float(np.interp(10.0, *np.array(q["points"]).T)) for q in rows if q["points"][0][0] <= 10 <= q["points"][-1][0]]
    r["no_brake_10_kpc"] = {"n": len(v), "median": float(10 ** np.median(v)), "p16_p84": [float(10**u) for u in np.percentile(v, (16, 84))]}
    save(r, "carte")
    print(json.dumps({k: v for k, v in r.items() if k not in ("grid", "window")}, indent=1))
    return r


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "carte"
    {"formel": formal, "carte": chart}[w]()
