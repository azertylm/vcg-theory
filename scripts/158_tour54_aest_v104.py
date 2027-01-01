#!/usr/bin/env python3
"""Note V104, tour 54, volet B : la théorie AeST (Skordis et Zlosnik 2021) quand la poussière bouge. Calcul formel, sans simulation.

    python scripts/158_tour54_aest_v104.py        # environ 2 min, sympy
Sortie : results/tour54_aest_v104.json. Hors audit.

Mouvement lent : d/dt compte e, les vitesses e, les potentiels e^2, et l'action est gardée jusqu'à e^4. Unités c = 1.
Champs : g_00 = -(1 + 2 Psi), g_ij = (1 - 2 Phi) delta_ij ; phi = Q0 t + f ; A_i = (X_i - d_i f) / Q0, avec X d'ordre e^2 et f d'ordre e ; A_0 par la norme A^2 = -1.
X est la partie du vecteur qui n'est pas alignée sur le gradient du scalaire. Le cas statique publié (A_i = 0) est X = grad f.
"""
import json
import os

import sympy as sp

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T, x, y, z, e = sp.symbols("T x y z e", real=True)                   # t = T / e
Q0, KB, G = sp.symbols("Q_0 K_B G", positive=True)
S3 = (x, y, z)
co = (T, x, y, z)
d = lambda q, m: e * sp.diff(q, T) if m == 0 else sp.diff(q, co[m])  # noqa: E731
grad = lambda q: [sp.diff(q, s) for s in S3]  # noqa: E731
div = lambda v: sum(sp.diff(u, s) for u, s in zip(v, S3))  # noqa: E731
dot = lambda a, b: sum(p * q for p, q in zip(a, b))  # noqa: E731


def cut(q, n):
    """Coefficients of e^0 ... e^n of a polynomial in e."""
    q = sp.expand(q)
    return [q.coeff(e, k) for k in range(n + 1)]


def power(a, k, n=6):
    """(1 + a)^k as a polynomial in e, up to e^n ; a starts at e^2."""
    r, c, p = 1, 1, 1
    for i in range(1, n // 2 + 1):
        c, p = c * sp.Rational(k - i + 1) / i if isinstance(k, int) else c * (k - i + 1) / i, short(p * a, n)
        r += c * p
    return r


def short(q, n):
    q = sp.expand(q)
    return sum(q.coeff(e, k) * e**k for k in range(n + 1))


def covariant():
    """Y, Q, F^2 and J.grad(phi) from their definitions, order by order."""
    Ph, Ps, f = (sp.Function(n)(*co) for n in ("Phi", "Psi", "f"))
    X = [sp.Function(f"X{i}")(*co) for i in range(3)]
    g = sp.diag(-(1 + 2 * e**2 * Ps), *[1 - 2 * e**2 * Ph] * 3)
    gi = sp.diag(-power(2 * e**2 * Ps, -1), *[power(-2 * e**2 * Ph, -1)] * 3)
    al = [(e**2 * X[i] - e * sp.diff(f, S3[i])) / Q0 for i in range(3)]
    a2 = short(sum(q**2 for q in al) * gi[1, 1], 6)
    A = [-short(power(a2, sp.Rational(1, 2)) * power(2 * e**2 * Ps, sp.Rational(1, 2)), 6)] + al              # covariant components
    Au = [short(gi[i, i] * A[i], 6) for i in range(4)]
    dp = [Q0 + e * d(f, 0)] + [e * d(f, m) for m in (1, 2, 3)]       # d_mu phi ; t itself is not scaled
    Q = sum(Au[m] * dp[m] for m in range(4))
    Y = sum(gi[m, m] * dp[m] ** 2 for m in range(4)) + Q**2
    F = [[d(A[n], m) - d(A[m], n) for n in range(4)] for m in range(4)]
    F2 = sum(gi[m, m] * gi[n, n] * F[m][n] ** 2 for m in range(4) for n in range(4))
    J = [sum(Au[m] * F[m][n] for m in range(4)) for n in range(4)]   # A^m nabla_m A_n = A^m F_mn, as A^2 = -1
    JP = sum(gi[n, n] * J[n] * dp[n] for n in range(4))
    dt = sp.diff(f, T)
    s = dt / Q0 - Ps - dot(grad(f), grad(f)) / (2 * Q0**2)
    E = [-q for q in grad(s)]
    curl = [sp.diff(X[2], y) - sp.diff(X[1], z), sp.diff(X[0], z) - sp.diff(X[2], x), sp.diff(X[1], x) - sp.diff(X[0], y)]
    q, r = cut(Q, 2), {}
    r["Q = Q0 (1 + s), s = f_t / Q0 - Psi - |grad f|^2 / (2 Q0^2)"] = [sp.simplify(q[0] - Q0), sp.simplify(q[1]), sp.simplify(q[2] - Q0 * s)]
    c = cut(Y, 4)
    r["Y = |X|^2, X = grad f + Q0 A"] = [*map(sp.simplify, c[:4]), sp.simplify(c[4] - dot(X, X))]
    c = cut(F2, 4)
    r["F^2 = -2 |grad s|^2 + 2 |curl X|^2 / Q0^2"] = [*map(sp.simplify, c[:4]), sp.simplify(c[4] + 2 * dot(E, E) - 2 * dot(curl, curl) / Q0**2)]
    c = cut(JP, 4)
    r["J.grad phi = -grad s . X"] = [*map(sp.simplify, c[:4]), sp.simplify(c[4] - dot(E, X))]
    return {k: {"remainders": [str(u) for u in v], "ok": all(u == 0 for u in v)} for k, v in r.items()}


def einstein():
    """sqrt(-g) R at the order e^4, checked through its field equations: they must be those of Newton."""
    Ph, Ps = sp.Function("Phi")(*S3), sp.Function("Psi")(*S3)
    m = [x, y, z]
    a, b = 1 + 2 * e**2 * Ps, 1 - 2 * e**2 * Ph                      # static part: time derivatives only enter at e^6
    g, gi = sp.diag(-a, b, b, b), sp.diag(-power(2 * e**2 * Ps, -1), *[power(-2 * e**2 * Ph, -1)] * 3)
    D = lambda q, i: 0 if i == 0 else sp.diff(q, m[i - 1])  # noqa: E731
    Ga = [[[gi[i, i] * (D(g[i, j], k) + D(g[i, k], j) - D(g[j, k], i)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    ric = lambda i: sum(D(Ga[k][i][i], k) - D(Ga[k][i][k], i) + sum(Ga[k][k][n] * Ga[n][i][i] - Ga[k][i][n] * Ga[n][i][k] for n in range(4)) for k in range(4))  # noqa: E731
    L = cut(short(power(2 * e**2 * Ps, sp.Rational(1, 2)) * power(-2 * e**2 * Ph, sp.Rational(3, 2)), 4) * sum(gi[i, i] * ric(i) for i in range(4)), 4)
    lap = lambda q: sum(sp.diff(q, u, 2) for u in S3)  # noqa: E731
    eq = [el(L[4], q) for q in (Ph, Ps)]
    return {"d / d Phi": str(sp.simplify(eq[0] - 4 * (lap(Ps) - lap(Ph)))), "d / d Psi": str(sp.simplify(eq[1] - 4 * lap(Ph))),
            "ok": bool(sp.simplify(eq[0] - 4 * (lap(Ps) - lap(Ph))) == 0 and sp.simplify(eq[1] - 4 * lap(Ph)) == 0)}


def el(L, q):
    """Euler-Lagrange derivative, up to second derivatives."""
    v = [u for u in co if q.has(u)]
    r = sp.diff(L, q)
    for i, u in enumerate(v):
        r -= sp.diff(sp.diff(L, sp.diff(q, u)), u)
        for w in v[i:]:
            r += sp.diff(sp.diff(L, sp.diff(q, u, w)), u, w)
    return r


def dynamics():
    """Action at the order e^4, one direction of space (X is then a gradient), K and J left free. What is conserved, what makes the gravity?"""
    P, f, X, rb = (sp.Function(n)(T, x) for n in ("Phi", "f", "X", "rho_b"))
    K, Jf, V = sp.Function("K"), sp.Function("J"), 2 - KB
    s = sp.diff(f, T) / Q0 - P - sp.diff(f, x) ** 2 / (2 * Q0**2)
    sx = sp.diff(s, x)
    q = Q0 * s                                                       # Q - Q0
    L = -2 * sp.diff(P, x) ** 2 + KB * sx**2 - 2 * V * sx * X - V * (X**2 + Jf(X**2)) + 2 * K(q) - 16 * sp.pi * G * rb * P
    u = sp.Symbol("u")
    Kp = sp.Subs(sp.diff(K(u), u), u, q).doit()
    Jp = sp.Subs(sp.diff(Jf(u), u), u, X**2).doit()
    bare = Q0 * Kp / (8 * sp.pi * G)                                 # the dust of the published papers
    pol = sp.diff(V * X - KB * sx, x) / (8 * sp.pi * G)              # what MOND adds
    tot, v = bare + pol, -sp.diff(f, x) / Q0
    r = {}
    r["vector: -grad s = (1 + J') X"] = sp.simplify(el(L, X) + 2 * V * (sx + (1 + Jp) * X))
    r["gravity: lap Phi = 4 pi G (rho_b + bare + polarised)"] = sp.simplify(el(L, P) / (16 * sp.pi * G) - (sp.diff(P, x, 2) / (4 * sp.pi * G) - rb - tot))
    r["conservation: d_t (bare + polarised) + div[(bare + polarised) v] = 0"] = sp.simplify(el(L, f) * Q0 / (16 * sp.pi * G) + sp.diff(tot, T) + sp.diff(tot * v, x))
    only = sp.simplify(el(L, f) * Q0 / (16 * sp.pi * G) + sp.diff(bare, T) + sp.diff(bare * v, x))
    return {"identities": {k: str(u) for k, u in r.items()}, "bare_dust_alone_conserved": bool(only == 0), "ok": all(u == 0 for u in r.values())}


def limits():
    """Dust at rest and dust in free fall, K_B small: the gravity around a mass M, with the law of the khronon 1 / (1 + J') = 1 - mu."""
    g, s, mu, N = sp.symbols("g s_r mu g_N", real=True)              # g = Phi', s_r = s'
    X = -(1 - mu) * s                                                # -s' = (1 + J') X
    eq = sp.Eq(g, N + X)                                             # lap Phi = 4 pi G rho_b + div X, spherical, no bare dust
    rest = sp.solve(eq.subs(s, -g), g)[0]                            # at rest: s = -Phi + constant
    fall = sp.solve(eq.subs(s, 0), g)[0]                             # free fall: D v / D t = -grad Phi, so grad s = 0
    return {"at_rest": f"g = {rest}", "free_fall": f"g = {fall}", "ok": bool(sp.simplify(rest - N / mu) == 0 and fall == N)}


if __name__ == "__main__":
    r = {"definitions": covariant(), "einstein": einstein(), "dynamics": dynamics(), "limits": limits()}
    r["ok"] = all(q["ok"] for q in r["definitions"].values()) and all(r[k]["ok"] for k in ("einstein", "dynamics", "limits"))
    r["answers"] = {"mond_mass_in_the_conservation_law": r["dynamics"]["ok"] and not r["dynamics"]["bare_dust_alone_conserved"], "mond_in_free_fall": False, "published_law_at_rest": r["limits"]["ok"]}
    json.dump(r, open(os.path.join(BASE, "results", "tour54_aest_v104.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r, indent=1, ensure_ascii=False))
