#!/usr/bin/env python3
"""Note V112, tour 62 : si toute la matière noire se repousse, condensée ou non, que deviennent les amas et les galaxies ? Un interrupteur lié au temps suffit-il ?

    python scripts/176_tour62_tout_se_repousse_v112.py checks     # environ 1 min : cas connus
    python scripts/176_tour62_tout_se_repousse_v112.py amas       # environ 2 min : les 12 amas proches, répulsion allumée lentement
    python scripts/176_tour62_tout_se_repousse_v112.py galaxies   # environ 10 min : 60 réglages sur 25 galaxies, puis 175 galaxies pour les meilleurs
    python scripts/176_tour62_tout_se_repousse_v112.py verdict    # applique les règles écrites d'avance
    python scripts/176_tour62_tout_se_repousse_v112.py apres      # environ 3 min : contrôles ajoutés après le résultat, au réglage retenu
    python scripts/176_tour62_tout_se_repousse_v112.py petits     # quelques secondes, après « apres » : les petits halos et les dates des quasars
Sorties : results/tour62_{controles,amas,galaxies,verdict,apres_coup}_v112.json. Hors audit, gcc.

La loi complète est celle de Sharma, Khoury et Lubensky (arXiv:1809.08286) : pour des forces de contact à trois particules, le gaz non condensé se repousse 6 fois plus que le condensat.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour62_{n}_v112.json")  # noqa: E731
s_ = importlib.util.spec_from_file_location("t165", os.path.join(BASE, "scripts", "165_tour57_condensation_v107.py"))
T = importlib.util.module_from_spec(s_)
sys.modules["t165"] = T
s_.loader.exec_module(T)
S6, G, ptr = T.S6, T.G, T.ptr
P = T.M.LIT["round62"]
ONLY, ALL, LEAST = 0, 1, 2                                              # what repels: the condensate (round 57), everything, everything as weakly as a condensate
_LIB = None


def lib():
    global _LIB
    if _LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"condense_v112_{os.getpid()}.so")
        subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "condense_v112.c"), "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
        D, I, DP = T.D, T.I, T.DP
        _LIB.settle.argtypes = [ctypes.POINTER(T.Phys), I, I, I, DP, DP, DP, DP, I, DP]
        _LIB.balance.argtypes = [ctypes.POINTER(T.Phys), I, I, I, DP, DP, DP, DP]
        _LIB.shared.argtypes = [ctypes.POINTER(T.Phys), I, I, I, DP, DP, DP, DP, D, DP, I, DP, D, I]
        _LIB.energy.argtypes, _LIB.energy.restype = [ctypes.POINTER(T.Phys), I, I, I, DP, DP, DP, DP], D
        _LIB.tables()
    return _LIB


def save(r, what):
    json.dump(T.M.rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def load(what):
    with open(RES(what), encoding="utf-8") as fh:
        return json.load(fh)


def run(st, su, what=ALL, gam=3, gyr=0.0, gap=0, eps=0.1, steps=40, nh=400):
    """The repulsion rises slowly to its value ; then, if gyr > 0, condensation and heat at constant total energy."""
    m, a, f, r = st.copies()
    res, hist, err, k = np.zeros(3), np.zeros((nh, 5)), np.zeros(1), 0
    lib().settle(ctypes.byref(su.c), gam, what, st.n, ptr(m), ptr(a), ptr(f), ptr(r), steps, ptr(res))
    if gyr and res[2]:
        k = lib().shared(ctypes.byref(su.c), gam, what, st.n, ptr(m), ptr(a), ptr(f), ptr(r), gyr / T.GYR, ptr(hist), nh, ptr(err), eps, gap)
    rho = m[1:] / (4 * math.pi / 3 * np.diff(r**3))
    return {"r": r, "m": m, "f": f, "A": a, "rho": rho, "hist": hist[: max(k, 0)], "error": float(err[0]), "stalled": not (res[2] and k >= 0), "energy": res[:2].tolist()}


def many(job, items):
    lib()                                                              # compiled once, before the threads
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        return list(ex.map(job, items))


# --- the twelve nearby clusters ------------------------------------------------------------------------------------------------------------------------------

def clusters(shift=0.0):
    """X-COP clusters: published NFW fits, gas and stars as in round 27, and a central galaxy that completes the published mass at 0.05 R500.
    shift: concentration of the starting halo over the published one, in dex. The published mass stays the reference."""
    t = S6.M._load("t76_v97", "76_tour27_energie_bulle_v44.py")
    b, share, frac = t.R["clusters"]["gas_core_over_r500"], t.R["clusters"]["stars_over_total"], t.R15["clusters"]["objects"]
    gas, out = lambda x: x / b - np.arctan(x / b), []  # noqa: E731
    a = P["clusters"]["central_kpc"] / 1.8153                          # Hernquist scale from the half-light radius
    for n, (z, r5, r2, m2, c) in P["clusters"]["objects"].items():
        m2, r0 = m2 * 1e14, P["clusters"]["inside_r500"][0] * r5
        pub = lambda x, m2=m2, rs=r2 / c, c=c: m2 * t.mnfw(x / rs) / t.mnfw(c)  # noqa: E731
        atoms = lambda x, r5=r5, f5=frac[n][1], pub=pub, m2=m2: f5 * pub(r5) * gas(np.minimum(x / r5, 3)) / gas(1.0) + share * pub(x)  # noqa: E731
        star = max(pub(r0) * (1 - S6.FDM) - atoms(r0), 0) / (r0 / (r0 + a)) ** 2
        x, cs = np.geomspace(0.3, 3.0 * r2, 900), c * 10**shift
        st = T.Start((n, {"m200": m2, "r200": float(r2), "c": cs, "rs": r2 / cs}, {"gal": (x, atoms(x) + star * (x / (x + a)) ** 2)}))
        st.r500, st.z, st.star = r5 / 1e3, z, star
        st.published = pub(np.array(P["clusters"]["inside_r500"]) * r5)
        out.append(st)
    return out


def inside(st, r, m, x):
    """Total mass inside x (Mpc): dark shells, uniform inside each shell, and atoms."""
    return np.interp(x**3, r**3, np.cumsum(m)) + np.interp(np.log(x), st.lrb, st.mb)


def loss(st, r, m):
    """Share of the published total mass that is missing inside 0.05 and 0.1 R500."""
    return (1 - inside(st, r, m, np.array(P["clusters"]["inside_r500"]) * st.r500) / st.published).tolist()


def balance(st, k, x):
    """Without any simulation: K rho^3 over the pressure that the observed halo needs (isotropic Jeans), at x R500."""
    r = np.geomspace(0.5 * min(x) * st.r500, 20 * st.r200, 4000)
    rho = st.h.rho(r)
    need = S6.tail(r, rho * G * (st.h.mu(r) + np.interp(np.log(r), st.lrb, st.mb)) / r**2)
    return [float(k * np.interp(v * st.r500, r, rho) ** 3 / np.interp(v * st.r500, r, need)) for v in x]


def setup(st, key, phon=True, **k):
    return T.Setup(key[0], key[1], key[2], key[3], st.lrb, st.mb, phon=phon, **k)


def keys(late=False):
    q, w = P["scan"], list(T.window())
    return [(a, b, s, q["m_ev"]) for a in q["m2_over_alpha"] for b in q["a0"] for s in (w + [w[0] * P["late"]["more_collisions"]] if late else w)]


def strength(key):
    return T.stiff(S6.Model(key[0], key[1])) / T.stiff(S6.Model(*P["reference"]))


def cluster_row(key, cl, gyr, what=ALL, gap=0):
    z = many(lambda s: run(s, setup(s, key), what, gyr=gyr, gap=gap), cl)
    x = np.array([loss(s, q["r"], q["m"]) for s, q in zip(cl, z)])
    return {"loss": np.median(x, 0).tolist(), "by_cluster": x.tolist(), "condensed": float(np.median([np.sum(q["f"] * q["m"]) / q["m"].sum() for q in z])), "stalled": int(sum(q["stalled"] for q in z)), "worst_error": float(max(abs(q["error"]) for q in z))}


def amas():
    q, W = P["clusters"], list(T.window())
    both = [clusters(s) for s in q["shift_dex"]]
    out = {"before": [np.median([loss(s, *s.copies()[3:], s.copies()[0]) for s in cl], 0).tolist() for cl in both], "central_galaxy": [s.star for s in both[0]], "balance": [], "scan": []}
    for a in P["scan"]["m2_over_alpha"]:
        for b in P["scan"]["a0"]:
            x = np.array([balance(s, T.stiff(S6.Model(a, b)), q["inside_r500"]) for s in both[0]])
            out["balance"].append({"m2_over_alpha": a, "a0": b, "strength": strength((a, b)), "as_condensed": np.median(x, 0).tolist(), "as_published": np.median(6 * x, 0).tolist(), "impossible_clusters": [int(v) for v in np.sum(x > 1, 0)]})
    print("avant :", out["before"], flush=True)
    for key in keys():
        rows = [cluster_row(key, cl, q["gyr"]) for cl in both]
        bal = next(d for d in out["balance"] if np.allclose((d["m2_over_alpha"], d["a0"]), key[:2]))
        d = {"setting": key, "strength": strength(key), "edge": W.index(key[2]), "just_after": [cluster_row(key, cl, 0.0)["loss"] for cl in both], "starts": rows}
        d["tolerated"] = bool(min(max(r["loss"]) for r in rows if r["stalled"] == 0) <= q["largest_loss"] and max(bal["as_condensed"]) <= 1) if any(r["stalled"] == 0 for r in rows) else False
        out["scan"].append(d)
        save(out, "amas")
        print([round(x, 3) for x in key[:2]], d["edge"], "force %.3g" % d["strength"], "perte", [np.round(r["loss"], 3).tolist() for r in rows], "juste après", np.round(d["just_after"], 3).tolist(), "toléré", d["tolerated"], "équilibre", np.round(bal["as_condensed"], 2).tolist(), flush=True)
    return out


# --- the galaxies --------------------------------------------------------------------------------------------------------------------------------------------

KEEP = ("n", "core_kpc", "covers", "median", "scatter", "light", "condensed", "worst_error", "stalled", "S1", "S2", "S3", "pass")


def galaxy_row(key, st, gyr, what=ALL, gap=0):
    def one(s):
        su = setup(s, key)
        return T.view(s, su.mod, "glued", run(s, su, what, gyr=gyr, gap=gap))
    d = T.digest(many(one, st))
    return {k: d[k] for k in KEEP}


def order(rows):
    """Stars and light first, then the share of galaxies covered, then the spread of the stars ; and the setting that covers most galaxies."""
    best = sorted(rows, key=lambda d: (-(d["S2"] and d["S3"]), -d["covers"], abs(d["median"]) + d["scatter"]))[: P["keep"]]
    top = max(rows, key=lambda d: d["covers"]) if rows else None
    return best + ([top] if top is not None and top not in best else [])


def galaxies():
    items = S6.galaxies()
    few, ok = [T.Start(q) for q in items[::7]], load("amas")["scan"]
    out = {"scan": [], "all": []}
    for name, gyr, ks in (("early", T.P["gyr"], keys()), ("late", P["late"]["gyr"], keys(True))):
        for key in ks:
            d = {"setting": key, "strength": strength(key), "when": name, "tolerated": name == "early" and next(v["tolerated"] for v in ok if np.allclose(v["setting"], key, rtol=1e-3)), **galaxy_row(key, few, gyr)}
            out["scan"].append(d)
            save(out, "galaxies")
            print(name, [round(x, 3) for x in key[:2]], "%.1e" % key[2], d["tolerated"], {k: (round(d[k], 3) if isinstance(d[k], float) else d[k]) for k in ("covers", "median", "scatter", "S2", "S3")}, np.round(d["light"], 2).tolist(), flush=True)
    st, both = [T.Start(q) for q in items], [clusters(s) for s in P["clusters"]["shift_dex"]]
    for name, gyr in (("early", T.P["gyr"]), ("late", P["late"]["gyr"])):
        for d in order([d for d in out["scan"] if d["when"] == name and (d["tolerated"] or name == "late")]):
            for gap in (0, 1):
                r = {"setting": d["setting"], "strength": d["strength"], "when": name, "gap": gap, **galaxy_row(d["setting"], st, gyr, gap=gap)}
                if name == "early":
                    r["clusters"] = [cluster_row(d["setting"], cl, P["clusters"]["gyr"], gap=gap)["loss"] for cl in both]
                out["all"].append(r)
                save(out, "galaxies")
                print(name, [round(x, 3) for x in r["setting"][:2]], "gap", gap, {k: v for k, v in r.items() if k in ("covers", "median", "scatter", "S2", "S3", "light", "clusters")}, flush=True)
    return out


def verdict():
    g, a, s = load("galaxies")["all"], load("amas")["scan"], P["share"]
    rows = lambda w: [d for d in g if d["when"] == w]  # noqa: E731
    fine = lambda d, lim: d["S2"] and d["S3"] and d["covers"] >= lim  # noqa: E731
    strict = lambda d: max(map(max, d["clusters"])) <= P["clusters"]["strict_loss"]  # noqa: E731
    pairs = {}
    for d in rows("early"):
        pairs.setdefault(tuple(d["setting"]), []).append(fine(d, s["open"]) and strict(d))
    best = {w: max((d["covers"] for d in rows(w)), default=0.0) for w in ("early", "late")}
    good = {w: max((d["covers"] for d in rows(w) if d["S2"] and d["S3"]), default=0.0) for w in ("early", "late")}
    v = ("ouverte" if any(len(x) == 2 and all(x) for x in pairs.values()) else "à la limite" if any(fine(d, s["limit"]) for d in rows("early")) else "en sursis" if any(fine(d, s["limit"]) for d in rows("late"))
         else "fermée" if max(best.values()) < s["closed"] else "défavorisée")
    ref = [d for d in a if np.allclose(d["setting"][:2], P["reference"])]
    lo, hi = P["expected"]["share"]
    out = {"verdict": v, "best_share": best, "best_share_with_stars_and_light": good, "tolerated_settings": int(sum(d["tolerated"] for d in a)), "settings": len(a), "F1": not any(d["tolerated"] for d in ref), "F2": bool(lo <= best["early"] <= hi), "F3": v == "défavorisée",
           "odds": P["odds"]["closed" if v == "fermée" else "otherwise"]}
    save(out, "verdict")
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return out


# --- added after the first results, at the setting kept ---------------------------------------------------------------------------------------------------------

def equal_energy(st, su, gyr, steps=40, eps=0.1, nh=400):
    """The work of the switch is taken back: after the slow rise, the heat of every shell is lowered by the same factor until the halo has the total energy of the ordinary one."""
    m, a, f, r = st.copies()
    res, n, c, q = np.zeros(3), st.n, ctypes.byref(su.c), lib()
    q.settle(c, 3, ALL, n, ptr(m), ptr(a), ptr(f), ptr(r), steps, ptr(res))

    def cooled(s, r0):
        x, y = a * s, r0.copy()
        ok = q.balance(c, 3, ALL, n, ptr(m), ptr(x), ptr(f), ptr(y))
        return ok >= 0, x, y, q.energy(c, 3, ALL, n, ptr(m), ptr(x), ptr(f), ptr(y))
    hi, lo, r0 = 1.0, 1.0, r
    while lo > 1e-4:
        lo = 0.95 * hi
        ok, x, y, e = cooled(lo, r0)
        if not ok:
            return None
        if e <= res[0]:
            break
        hi, r0 = lo, y
    for _ in range(20):
        s = 0.5 * (lo + hi)
        ok, x, y, e = cooled(s, r0)
        lo, hi = (s, hi) if e <= res[0] else (lo, s)
    hist, err = np.zeros((nh, 5)), np.zeros(1)
    k = q.shared(c, 3, ALL, n, ptr(m), ptr(x), ptr(f), ptr(y), gyr / T.GYR, ptr(hist), nh, ptr(err), eps, 0)
    return {"r": y, "m": m, "f": f, "A": x, "rho": m[1:] / (4 * math.pi / 3 * np.diff(y**3)), "error": float(err[0]), "stalled": k < 0, "heat_kept": s, "work": float((res[1] - res[0]) / abs(res[0]))}


def after():
    W = T.window()
    key = (*P["kept"], W[1], P["scan"]["m_ev"])
    items, short = S6.galaxies(), ("covers", "median", "scatter", "light", "core_kpc", "condensed")
    few, cl = [T.Start(q) for q in items[::7]], [clusters(s) for s in P["clusters"]["shift_dex"]]
    out = {"setting": key, "strength": strength(key)}
    allg = [T.Start(q) for q in items]
    out["same_setting_175"] = {n: {k: v for k, v in galaxy_row(key, allg, T.P["gyr"], what).items() if k in short} for n, what in (("only_condensate", ONLY), ("everything", ALL))}
    save(out, "apres_coup")

    def row(k2, gyr=None, **kw):
        def one(s):
            su = setup(s, k2, **kw)
            return T.view(s, su.mod, "glued", run(s, su, gyr=gyr or T.P["gyr"]))
        d = T.digest(many(one, few))
        x = [np.median([loss(s, q["r"], q["m"]) for s, q in zip(c, many(lambda s: run(s, setup(s, k2, **kw), gyr=min(gyr or 9.0, 9.0)), c))], 0).tolist() for c in cl]
        return {**{k: d[k] for k in short}, "clusters": x}
    tests = {"base": (key, {}), **{f"gyr_{g:g}": (key, {"gyr": g}) for g in (0.64, 1.2, 1.7, 2.3, 2.76, 5.0)}, "heat_x0.1": (key, {"kappa": 0.1}), "heat_x10": (key, {"kappa": 10.0}),
             **{f"particle_{m:g}_eV": ((*key[:3], m), {}) for m in (0.6, 3.2, 8.0)}, "collisions_x0.3": ((*key[:2], 0.3 * key[2], key[3]), {}), "collisions_x3": ((*key[:2], 3 * key[2], key[3]), {})}
    out["controls_25"] = {n: row(k2, **kw) for n, (k2, kw) in tests.items()}
    save(out, "apres_coup")
    z = many(lambda s: equal_energy(s, setup(s, key), T.P["gyr"]), few)
    d = T.digest([T.view(s, S6.Model(*key[:2]), "glued", q) for s, q in zip(few, z) if q and not q["stalled"]])
    out["equal_energy"] = {"possible": sum(bool(q) and not q["stalled"] for q in z), **{k: d[k] for k in short}, "work_over_energy": np.percentile([q["work"] for q in z if q], (0, 50, 100)).tolist(), "heat_kept": float(np.median([q["heat_kept"] for q in z if q])),
                           "clusters": [np.median([loss(s, q["r"], q["m"]) for s, q in zip(c, many(lambda s: equal_energy(s, setup(s, key), 9.0), c)) if q], 0).tolist() for c in cl]}
    s_ = importlib.util.spec_from_file_location("t166", os.path.join(BASE, "scripts", "166_tour57_controles_v107.py"))
    C = importlib.util.module_from_spec(s_)
    sys.modules["t166"] = C
    s_.loader.exec_module(C)
    q = many(lambda s: run(s, setup(s, key), gyr=T.P["gyr"]), few)
    out["light_over_stars"] = dict(zip(("10", "20", "30", "last"), np.median([C.ratio(s, S6.Model(*key[:2]), "glued", v)[0] for s, v in zip(few, q)], 0).tolist()))
    # a cold ball is the densest state allowed: radius and mean density over 200 times the critical density, condensed (g = 1)
    k3, x1, d1 = T.stiff(S6.Model(*key[:2])), 2.752698, 0.499997
    ball = lambda m: (m * k3 * 1.5 * x1**3 / (16 * math.pi**2 * G * d1)) ** 0.2 * 1e3  # noqa: E731
    out["cold_ball"] = {f"{m:.0e}": {"kpc": ball(m), "mean_over_200_critical": m / (4 / 3 * math.pi * ball(m) ** 3) / (200 * 136.0)} for m in (1e8, 1e9, 1e10, 1e11, 1e12)}
    save(out, "apres_coup")
    print(json.dumps(T.M.rnd(json.loads(json.dumps(out, default=float))), indent=1)[:9000])
    return out


def small():
    """What the repulsion does to small haloes without stars, and the time that separates us from the lensed quasars of the JWST survey."""
    from scipy.integrate import quad
    d, key = load("apres_coup"), (*P["kept"], T.window()[1], P["scan"]["m_ev"])
    d["small_haloes"] = {}
    for m in P["small"]["haloes"]:
        h = S6.K76.halo(m)
        st = T.Start(("halo", h, None))
        q, rs = run(st, setup(st, key, phon=False)), h["rs"] / 1e3
        f = lambda r, w, x: float(np.interp(x**3, r**3, np.cumsum(w)))  # noqa: E731
        d["small_haloes"][f"{m:.0e}"] = {"rs_kpc": h["rs"], "left_inside_rs": f(q["r"], q["m"], rs) / f(st.r, st.m, rs), "left_inside_r200": f(q["r"], q["m"], st.r200) / f(st.r, st.m, st.r200), "solved": not q["stalled"]}
    e = lambda z: (0.315 * (1 + z) ** 3 + 0.685) ** 0.5  # noqa: E731
    back = lambda z: 977.8 / 67.4 * quad(lambda x: 1 / ((1 + x) * e(x)), 0, z)[0]  # noqa: E731
    d["lookback_gyr"] = {str(z): back(z) for z in P["small"]["redshifts"]}
    save(d, "apres_coup")
    print(json.dumps({k: d[k] for k in ("small_haloes", "lookback_gyr")}, indent=1))


# --- known cases ---------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    from scipy.integrate import solve_ivp
    r, W = {}, T.window()
    # the law of the repulsion: mean of |psi|^6 and |psi|^4 for a condensate plus a random field
    rng, f = np.random.default_rng(62), 0.4
    psi2 = np.abs(math.sqrt(f) + rng.normal(0, math.sqrt((1 - f) / 2), 4_000_000) + 1j * rng.normal(0, math.sqrt((1 - f) / 2), 4_000_000)) ** 2
    r["law"] = {"cubed": [float(np.mean(psi2**3)), 6 - 9 * f**2 + 4 * f**3], "squared": [float(np.mean(psi2**2)), 2 - f**2]}
    r["law"]["ok"] = bool(all(abs(a / b - 1) < 0.01 for a, b in (r["law"]["cubed"], r["law"]["squared"])))
    # round 57 again when only the condensate repels
    key = (*P["reference"], W[0], P["scan"]["m_ev"])
    st = [T.Start(q) for q in S6.galaxies()]
    r["round57"] = {"covers": galaxy_row(key, st, T.P["gyr"], ONLY)["covers"], "expected": next(d["glued"]["covers"] for d in json.load(open(T.RES("complet"), encoding="utf-8"))["settings"] if np.allclose(d["setting"], key))}
    r["round57"]["ok"] = bool(abs(r["round57"]["covers"] - r["round57"]["expected"]) < 0.006)
    # a cold ball
    bare = T.Start(("halo", S6.K76.halo(1e12), None))
    mass, e = float(bare.m.sum()), (bare.lrb, np.zeros(1200))
    ev = lambda x, y: y[0]  # noqa: E731
    ev.terminal = True
    s = solve_ivp(lambda x, y: [y[1], -max(y[0], 0) ** 0.5 - 2 * y[1] / x], (1e-6, 8), [1, 0], events=ev, rtol=1e-10, atol=1e-12)
    x1, d1 = s.t[-1], -s.y[1][-1]
    k3, k2 = T.stiff(S6.Model(*P["reference"])), 2 * G * 0.0434**2 / math.pi
    want = {3: (mass * k3 * 1.5 * x1**3 / (16 * math.pi**2 * G * d1)) ** 0.2 * 1e3, 2: 43.4}
    r["cold_ball"] = {"ok": True}
    for gam, k in ((3, k3), (2, k2)):
        su = T.Setup(*key, *e, phon=False, K=k)
        m, a, f0, x = bare.copies()
        res = np.zeros(3)
        lib().settle(ctypes.byref(su.c), gam, LEAST, bare.n, ptr(m), ptr(a), ptr(f0), ptr(x), 40, ptr(res))
        for _ in range(120):
            a *= 0.9
            lib().balance(ctypes.byref(su.c), gam, LEAST, bare.n, ptr(m), ptr(a), ptr(f0), ptr(x))
        r["cold_ball"][f"density^{gam}"] = [float(x[-1] * 1e3), want[gam]]
        r["cold_ball"]["ok"] &= bool(abs(x[-1] * 1e3 / want[gam] - 1) < 0.03)
    # the work paid by the switch is the energy of the repulsion: dE / dlnK = U
    r["work"] = {"ok": True}
    for gam, k in ((3, k3), (2, k2)):
        q = [run(bare, T.Setup(*key, *e, phon=False, K=k * math.exp(h)), ALL, gam) for h in (-0.02, 0, 0.02)]
        u = float(np.sum(k * q[1]["rho"] ** (gam - 1) * (6 if gam == 3 else 2) / (gam - 1) * q[1]["m"][1:]))
        r["work"][f"density^{gam}"] = [(q[2]["energy"][1] - q[0]["energy"][1]) / 0.04, u]
        r["work"]["ok"] &= bool(abs(r["work"][f"density^{gam}"][0] / u - 1) < 1e-3)
    # energy and step, with the two treatments of the gas around the condensate
    r["simple_halo"] = {"ok": True}
    for n, what, gap in (("only_condensate", ONLY, 0), ("full", ALL, 0), ("full_gap", ALL, 1)):
        a, b = (run(bare, T.Setup(*key, *e, phon=False), what, gyr=10.0, gap=gap, eps=eps) for eps in (0.1, 0.05))
        m50 = [float(np.interp(0.05**3, q["r"] ** 3, np.cumsum(q["m"]))) for q in (a, b)]
        r["simple_halo"][n] = {"condensed": float(np.sum(a["f"] * a["m"]) / mass), "inside_50kpc": m50, "ordinary_halo": float(bare.h.mu(0.05)), "error": a["error"]}
        r["simple_halo"]["ok"] &= bool(abs(a["error"]) < 0.01 and abs(m50[0] / m50[1] - 1) < 0.02)
    r["ok"] = all(v.get("ok", True) for v in r.values() if isinstance(v, dict))
    save(r, "controles")
    print(json.dumps(r, indent=1, default=float))
    return r


if __name__ == "__main__":
    for what in sys.argv[1:] or ["checks"]:
        {"checks": checks, "amas": amas, "galaxies": galaxies, "verdict": verdict, "apres": after, "petits": small}[what]()
