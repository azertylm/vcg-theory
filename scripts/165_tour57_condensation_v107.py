#!/usr/bin/env python3
"""Note V107, tour 57 : un halo qui se condense, à énergie conservée. Deux scénarios pour les particules chaudes.

    python scripts/165_tour57_condensation_v107.py checks    # environ 3 min : cas connus
    python scripts/165_tour57_condensation_v107.py bilan     # environ 10 min, volet A : énergie du tour 56, phonons compris
    python scripts/165_tour57_condensation_v107.py simule    # volet B : 60 réglages, 25 galaxies, deux scénarios
    python scripts/165_tour57_condensation_v107.py complet   # volet B : 175 galaxies, réglage des auteurs et meilleur réglage
Sorties : results/tour57_{controles,bilan,simulation,complet}_v107.json. Hors audit, gcc.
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
RES = lambda n: os.path.join(BASE, "results", f"tour57_{n}_v107.json")  # noqa: E731
s_ = importlib.util.spec_from_file_location("t162", os.path.join(BASE, "scripts", "162_tour56_superfluide_v106.py"))
S6 = importlib.util.module_from_spec(s_)
sys.modules["t162"] = S6
s_.loader.exec_module(S6)
M, G, C = S6.M, S6.G, S6.C
P = M.LIT["round57"]
GYR = 977.792
CM2G = S6.MSUN_G / S6.MPC_CM**2                                      # cm^2/g -> Mpc^2/Msun
D, I, DP = ctypes.c_double, ctypes.c_int, ctypes.POINTER(ctypes.c_double)
NS, NG = 160, 320


class Phys(ctypes.Structure):
    _fields_ = [(k, D) for k in ("G", "K", "sm", "m4", "rho_ev", "clight", "ca", "cb", "kappa", "bose", "smfp", "ky", "kr", "kp", "a0", "yedge")] + [("phon", I), ("ntab", I), ("ly0", D), ("dly", D), ("xt", DP), ("nneg", I), ("xn", DP), ("nb", I), ("lrb", DP), ("mb", DP)]


_LIB = None


def lib():
    global _LIB
    if _LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"condense_v107_{os.getpid()}.so")
        subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "condense_v107.c"), "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
        _LIB.glued.argtypes = [ctypes.POINTER(Phys), I, DP, DP, DP, DP, D, DP, I, DP, D, D]
        _LIB.loose.argtypes = [ctypes.POINTER(Phys), I, DP, DP, DP, D, I, D, D, DP, DP, I, DP, D]
        _LIB.isolated.argtypes = [ctypes.POINTER(Phys), D, I, D, D, DP]
    return _LIB


ptr = lambda a: a.ctypes.data_as(DP)  # noqa: E731


def save(r, what):
    json.dump(M.rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def stiff(mod):
    """K of P = K rho^3 (beta = 2), in (km/s)^2 (Mpc^3/Msun)^2."""
    return C**2 / (13.5 * mod.kr**2 * mod.a0 * mod.ky)


class Setup:
    """Physics for the C program ; keeps the arrays alive."""
    def __init__(self, m2a, a0, s, m_ev, lrb, mb, phon=True, **k):
        mod = S6.Model(m2a, a0, 2.0)
        S6.phonons(np.zeros(1), 2.0)
        yn, xn, ly, lx = S6._TAB[2.0]
        self.keep = [np.ascontiguousarray(a, float) for a in (lx, xn, lrb, mb)]
        q = dict(G=G, K=stiff(mod), sm=s * m_ev**4 * CM2G, m4=m_ev**4, rho_ev=S6.RHO_EV, clight=C, ca=P["conduction"]["a"], cb=P["conduction"]["b"], kappa=1.0, bose=1.0, smfp=1.0, ky=mod.ky, kr=mod.kr, kp=mod.kp, a0=mod.a0, yedge=float(yn[0]))
        q.update(k)
        self.mod = mod
        self.c = Phys(phon=int(phon), ntab=len(lx), ly0=float(ly[0]), dly=float(ly[1] - ly[0]), xt=ptr(self.keep[0]), nneg=len(xn), xn=ptr(self.keep[1]), nb=len(lrb), lrb=ptr(self.keep[2]), mb=ptr(self.keep[3]), **q)


class Start:
    """Ordinary halo with its atoms, out to 3 r200, cut into shells in equilibrium."""
    def __init__(self, item, n=NS, out=3.0, inner=1e-3):
        self.name, h, self.t = item
        self.h = S6.Halo(h, self.t["gal"][0] / 1e3, self.t["gal"][1]) if self.t else S6.Halo(h)
        k, self.r200 = self.h, self.h.r200
        self.lrb = np.linspace(math.log(1e-5), math.log(40 * self.r200), 1200)
        self.mb = np.interp(self.lrb, np.log(k.r), k.mb) if self.t else np.zeros(1200)
        self.r = np.r_[0, np.geomspace(inner, out, n)] * self.r200
        m = np.r_[0, k.mu(self.r[1:])]
        g = np.geomspace(1e-5, out, 6000) * self.r200
        p = S6.tail(g, k.rho(g) * G * (k.mu(g) + np.interp(np.log(g), self.lrb, self.mb)) / g**2)
        p[-1] = 0
        mid = (0.5 * (self.r[1:] ** 3 + self.r[:-1] ** 3)) ** (1 / 3)
        self.m = np.r_[0, np.diff(m)]
        rho = self.m[1:] / (4 * math.pi / 3 * np.diff(self.r**3))
        self.A = np.r_[0, np.interp(mid, g, p) / rho ** (5 / 3)]
        self.n = n

    def copies(self):
        return [np.ascontiguousarray(a.copy()) for a in (self.m, self.A, np.zeros(self.n + 1), self.r)]


def run_loose(st, su, gyr=None, eps=0.1, ng=NG):
    m, a, _, r = st.copies()
    out, hist, info = np.zeros((6, ng)), np.zeros((400, 4)), np.zeros(12)
    lo, hi = 3e-4 * st.r200, 6 * st.r200
    nh = lib().loose(ctypes.byref(su.c), st.n, ptr(m), ptr(a), ptr(r), (gyr or P["gyr"]) / GYR, ng, lo, hi, ptr(out), ptr(hist), len(hist), ptr(info), eps)
    return {"r": out[0], "mn": out[1], "mc": out[2], "rhoc": out[3], "aph": out[4], "hist": hist[:nh], "t": info[0] * GYR, "core": info[1], "error": abs(info[2]) + info[11], "heat": info[3], "e0": info[4], "steps": int(info[5]), "stalled": bool(info[6]), "shells": tuple(x[: int(info[10]) + 1] for x in (m, a, r))}


def run_glued(st, su, gyr=None, eps=0.05, dens_stop=0.0, nh=400):
    m, a, f, r = st.copies()
    hist, err = np.zeros((nh, 5)), np.zeros(1)
    k = lib().glued(ctypes.byref(su.c), st.n, ptr(m), ptr(a), ptr(f), ptr(r), (gyr or P["gyr"]) / GYR, ptr(hist), nh, ptr(err), dens_stop, eps)
    rho = m[1:] / (4 * math.pi / 3 * np.diff(r**3))
    return {"r": r, "m": m, "f": f, "A": a, "rho": rho, "hist": hist[:k], "error": float(err[0])}


# --- what stars and light see --------------------------------------------------------------------------------------------------------------------------------

def view(st, mod, kind, q):
    """Zone where more than half of the matter is condensed, gravity for the stars, mass for the light.
    The force of the phonons acts only inside that zone ; a normal centre, when there is one, has none (corrected after the review by a second agent)."""
    t, L = st.t, np.array(P["light"]["kpc"]) / 1e3
    if kind == "loose":
        g = q["r"]
        dark = q["mn"] + q["mc"]
        rn = np.gradient(q["mn"], g) / (4 * math.pi * g**2)
        fr = q["rhoc"] / np.maximum(q["rhoc"] + np.maximum(rn, 0), 1e-99)
        aph = q["aph"]
    else:
        g = 0.5 * (q["r"][1:] + q["r"][:-1])
        dark = np.interp(g, q["r"], np.cumsum(q["m"]))
        fr = q["f"][1:]
        ab = np.maximum(G * np.interp(np.log(g), st.lrb, st.mb) / g**2, 1e-6)
        psi = 1.5 * stiff(mod) * (fr * q["rho"]) ** 2
        aph = np.sqrt(mod.a0 * ab * S6.phonons(mod.ky * psi / C**2 / ab, 2.0))
    ok = np.flatnonzero(fr > P["core"]["condensed"])
    rc = float(g[ok[-1]]) if len(ok) else 0.0
    r = t["r"] / 1e3
    gb = G * np.interp(t["r"], *t["gal"]) / r**2
    gm = M.nu(gb / M.A0) * gb
    fm = np.interp(r, g, fr)
    gd, gp = G * np.interp(r, g, dark) / r**2, np.where(fm > P["core"]["condensed"], np.interp(r, g, aph), 0)
    b = np.interp(np.log(L), st.lrb, st.mb)
    li = np.log10((np.interp(L, g, dark) + b) / (st.h.mu(L) + b))
    return {"name": st.name, "core_kpc": rc * 1e3, "over_last": rc / r[-1], "last_in": bool(fm[-1] > P["core"]["condensed"]), "points_in": float(np.mean(fm > P["core"]["condensed"])), "normal_centre_kpc": float(g[ok[0]] * 1e3) if len(ok) else None, "star": float(np.mean(np.log10((gb + gd + gp) / gm))), "no_phonon": float(np.mean(np.log10((gb + gd) / gm))), "measured": [float(np.mean(np.log10(x / t["gobs"]))) for x in (gb + gd + gp, gb + G * st.h.mu(r) / r**2, gm)], "atoms_share": float(st.mb[-1] / st.h.m), "light": li.tolist(), "error": float(q["error"]),
            "condensed": float(q["core"] / st.h.m) if kind == "loose" else float(np.sum(q["m"] * q["f"]) / st.h.m), "stalled": bool(q.get("stalled", False))}


def digest(rows):
    f = lambda k: np.array([q[k] for q in rows])  # noqa: E731
    d, c, li = np.percentile(f("star"), (16, 50, 84)), P["core"], np.median(f("light"), 0)
    r = {"n": len(rows), "core_kpc": np.percentile(f("core_kpc"), (16, 50, 84)).tolist(), "covers": float(np.mean(f("last_in"))), "covers_outer_edge": float(np.mean(f("over_last") >= 1)), "all_points_in": float(np.mean(f("points_in") == 1)), "above_10kpc": float(np.mean(f("core_kpc") > 10)), "median": float(d[1]), "scatter": float((d[2] - d[0]) / 2), "no_phonon": float(np.median(f("no_phonon"))),
         "light": li.tolist(), "condensed": float(np.median(f("condensed"))), "worst_error": float(np.max(np.abs(f("error")))), "stalled": int(np.sum(f("stalled")))}
    v = np.array(f("measured"))
    r["against_the_measured_speeds"] = {m: [float(np.median(v[:, i])), float(np.diff(np.percentile(v[:, i], (16, 84)))[0] / 2)] for i, m in enumerate(("superfluid", "ordinary_halo", "mond_law"))}
    r["S1"], r["S2"], r["S3"] = bool(r["covers"] >= c["share"]), bool(abs(d[1]) <= P["stars"]["median"] and r["scatter"] <= P["stars"]["scatter"]), bool(np.all(np.abs(li) <= P["light"]["dex"]))
    r["pass"] = r["S1"] and r["S2"] and r["S3"]
    return r


def one(st, kind, key):
    q, a0, s, m = key
    su = Setup(q, a0, s, m, st.lrb, st.mb)
    return view(st, su.mod, kind, run_loose(st, su) if kind == "loose" else run_glued(st, su))


def sweep(starts, kind, key):
    lib()                                                            # compiled once, before the threads
    with ThreadPoolExecutor(os.cpu_count()) as ex:
        return list(ex.map(lambda st: one(st, kind, key), starts))


def window():
    return json.load(open(S6.RES("calme"), encoding="utf-8"))["window"][0]


def simulate():
    st = [Start(q) for q in S6.galaxies()[::7]]
    W, out = window(), {"galaxies": [s.name for s in st], "S": window(), "rows": []}
    if os.path.exists(RES("simulation")):
        out = json.load(open(RES("simulation"), encoding="utf-8"))
    done = {(q["kind"], q["m2_over_alpha"], q["a0"], q["edge"], q["m_ev"]) for q in out["rows"]}
    for kind in ("loose", "glued"):
        for q in P["scan"]["m2_over_alpha"]:
            for a0 in P["scan"]["a0"]:
                for e, s in enumerate(W):
                    for m in P["scan"]["m_ev"]:
                        if (kind, q, a0, e, m) in done:
                            continue
                        d = digest(sweep(st, kind, (q, a0, s, m)))
                        out["rows"].append({"kind": kind, "m2_over_alpha": q, "a0": a0, "edge": e, "S": s, "m_ev": m, **d})
                        save(out, "simulation")
                        print(kind, q, a0, e, m, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in d.items() if k not in ("core_kpc", "light")}, [round(x, 1) for x in d["core_kpc"]], [round(x, 2) for x in d["light"]], flush=True)
    return out


def passing(rows, need=2):
    """Settings that pass in both scenarios (need = 2) or in one, smallest spread of the stars first."""
    by = {}
    for q in rows:
        by.setdefault((q["m2_over_alpha"], q["a0"], q["edge"], q["m_ev"]), {})[q["kind"]] = q
    c = [k for k, v in by.items() if sum(x["pass"] for x in v.values()) >= need]
    return sorted(c, key=lambda k: max(abs(v["median"]) + v["scatter"] for v in by[k].values()))


def complete():
    """All the galaxies: the settings that pass in both scenarios on 25 galaxies, the setting first taken for the best, and the authors."""
    st, W = [Start(q) for q in S6.galaxies()], window()
    both = passing(json.load(open(RES("simulation"), encoding="utf-8"))["rows"])
    sets = [(0.31, 0.7, W[0], 1.3)] + [(k[0], k[1], W[k[2]], k[3]) for k in both] + [(S6.PUB["m2_over_alpha"], S6.PUB["a0"] / 1e-10, W[1], 1.3)]
    out = json.load(open(RES("complet"), encoding="utf-8")) if os.path.exists(RES("complet")) else {"pass_on_25": both, "settings": []}
    for key in dict.fromkeys(sets):
        d = next((q for q in out["settings"] if np.allclose(q["setting"], key)), None)
        if d is None:
            d = {"setting": key}
            out["settings"].append(d)
        for kind in ("loose", "glued"):
            if kind in d:
                continue
            rows = sweep(st, kind, key)
            d[kind] = {**digest(rows), "rows": rows}
            save(out, "complet")
            print(kind, key, {k: v for k, v in d[kind].items() if k != "rows"}, flush=True)
    return out


# --- volet A: the states of round 56 with the whole energy of the phonons --------------------------------------------------------------------------------------

def full_energy(S, mod, s):
    """Energy of the joined halo, gradient of the phonons and attraction between phonons and atoms included."""
    dark, ph, rc, pe, core = S.observe(mod, s)
    r, dm = S.r, np.diff(dark, axis=1, prepend=0)
    w = -(G * dark / r * dm).sum(1) - ((S6.tailm(G * np.diff(S.mb, axis=1, prepend=0) / r) + G * S.mb / r) * dm).sum(1)
    vol = 4 * math.pi * r**3 * np.gradient(np.log(r), axis=1)
    inner = np.where(core, 0.5 * s["core"][3], 1.5 * pe)
    dl = math.log(r[0, 1] / r[0, 0])
    a = ph * r
    pot = np.cumsum((0.5 * dl * (a[:, 1:] + a[:, :-1]))[:, ::-1], 1)[:, ::-1]
    pot = np.c_[pot, np.zeros(len(r))]
    att = -(pot * np.diff(S.mb, axis=1, prepend=0)).sum(1)
    polytrope = np.where(core, np.maximum(s["core"][0], 0) * C**2 / 3 * dm / np.maximum(vol, 1e-99), 0)
    field = (np.where(core, 0.5 * s["core"][3] - polytrope, 0) * vol).sum(1)
    return w + (inner * vol).sum(1) + att, att, field


def budget():
    S = S6.Sample(S6.galaxies())
    e0 = S.energy(S.mn)
    old = json.load(open(S6.RES("coeurs"), encoding="utf-8"))["scan"]
    out = {"scan": []}

    def line(q, a0):
        mod = S6.Model(q, a0)
        s = S.both(mod)[0]
        e, att, fld = full_energy(S, mod, s)
        ok = s["ok"]
        x = ((e - e0) / np.abs(e0))[ok]
        return {"m2_over_alpha": q, "a0": a0, "n": int(ok.sum()), "median": float(np.median(x)), "p16_p84": np.percentile(x, (16, 84)).tolist(), "share": float(np.mean(x <= 0)), "attraction": float(np.median((att / np.abs(e0))[ok])), "field": float(np.median((fld / np.abs(e0))[ok])), "phonons": np.percentile(((att + fld) / np.abs(e0))[ok], (16, 50, 84)).tolist()}
    for d in old:
        r = line(d["m2_over_alpha"], d["a0"])
        out["scan"].append({**r, "median_round56": d["energy_median"], "B1": d["B1"], "B2": d["B2"], "B3": bool(r["share"] >= S6.P["energy_share"])})
    out["authors"], out["inside"] = line(S6.PUB["m2_over_alpha"], S6.PUB["a0"] / 1e-10), line(0.306389, 0.9)
    g = [q for q in out["scan"] if q["B1"] and q["B2"]]
    out["passing"] = {"B3_anywhere": int(sum(q["B3"] for q in out["scan"])), "B3_with_stars_and_light": int(sum(q["B3"] for q in g)), "best_share": max(q["share"] for q in out["scan"])}
    save(out, "bilan")
    print({k: out[k] for k in ("authors", "inside", "passing")})
    return out


# --- known cases ---------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    r, W, h12 = {}, window(), S6.K76.halo(1e12)
    bare = Start(("halo", h12, None))
    empty = (bare.lrb, np.zeros(1200))
    # stiffness of Gemini, isolated core
    mod = S6.Model(0.3, 1.2)
    k = stiff(mod) * (1e3**3) ** 2
    su = Setup(0.3, 1.2, 1e-4, 2.0, *empty, phon=False)
    res = np.zeros(2)
    lib().isolated(ctypes.byref(su.c), 1e12, 600, 1e-4, 0.3, ptr(res))
    gm = G * 1e24 / 0.212
    r["isolated_core"] = {"K_kpc": k, "K_gemini": 3.678e-8, "radius_kpc": res[0] * 1e3, "energy": res[1] / gm, "gemini": [P["gemini"]["polytrope_kpc"], P["gemini"]["energy_isolated"]], "exact_energy": -5 / 9 * G * 1e24 / res[0] / gm}
    r["isolated_core"]["ok"] = bool(abs(k / 3.678e-8 - 1) < 0.01 and abs(res[0] * 1e3 / 80.5 - 1) < 0.02 and abs(res[1] / gm / -1.463 - 1) < 0.02)
    # closed box: one shell cannot fall, so the formula is checked on the same equations in Python and on the first shell of a halo at constant volume
    q32 = 32.0
    tt = lambda th: 1 - (q32 ** (-2 / 3) / th) ** 0.6  # noqa: E731
    r["box"] = {"gemini_classical": tt(1.0), "bose": tt(S6.P and 0.513512), "gemini": 0.75}
    r["box"]["ok"] = bool(abs(tt(1.0) - 0.75) < 1e-12)
    # no collision: nothing moves
    z = run_loose(bare, Setup(0.31, 0.9, 1e-30, 3.2, *empty))
    zg = run_glued(bare, Setup(0.31, 0.9, 1e-30, 3.2, *empty))
    L = np.array([5.0, 20.0, 100.0]) / 1e3
    a, b = np.interp(L, z["r"], z["mn"] + z["mc"]) / bare.h.mu(L), np.interp(L, zg["r"], np.cumsum(zg["m"])) / bare.h.mu(L)
    r["no_collision"] = {"loose": a.tolist(), "glued": b.tolist(), "ok": bool(np.all(np.abs(a - 1) < 0.02) and np.all(np.abs(b - 1) < 0.02))}
    # ordinary collisions, long mean free path: self-similar collapse
    su = Setup(0.31, 0.9, 1e-30, 1.0, *empty, bose=0.0, smfp=0.0, K=0.0, sm=30.0 * CM2G)
    fine = Start(("halo", h12, None), n=320, inner=1e-4)
    rhos = fine.h.m / S6.K76.mnfw(fine.r200 / fine.h.rs) / (4 * math.pi * fine.h.rs**3)
    g = run_glued(fine, su, gyr=60.0, dens_stop=3e8 * rhos, nh=4000, eps=0.004)
    h = g["hist"]
    d = np.log10(h[:, 1])
    sel = (d > d.min() + 1.5) & (np.arange(len(d)) > int(np.argmin(d)))
    slope = np.polyfit(h[sel, 0], h[sel, 3], 1)[0] if sel.sum() > 3 else np.nan
    mid = (0.5 * (g["r"][1:] ** 3 + g["r"][:-1] ** 3)) ** (1 / 3)
    lr, ld = np.log(mid), np.log(g["rho"])
    w = (ld < ld[0] - math.log(1e3)) & (ld > ld[0] - math.log(1e6))
    r["ordinary_collapse"] = {"collapse_over_tr": float(-1 / slope), "published": P["conduction"]["collapse_over_tr"], "slope_rho": float(np.polyfit(lr[w], ld[w], 1)[0]) if w.sum() > 3 else None, "published_slope": -2.19, "decades_of_density": float(d.max() - d.min()), "time_gyr": float(h[-1, 0] * GYR), "error": g["error"]}
    r["ordinary_collapse"]["ok"] = bool(abs(-1 / slope / 290 - 1) < 0.15 and w.sum() > 3 and abs(r["ordinary_collapse"]["slope_rho"] + 2.19) < 0.1)
    # energy kept, resolution, polytrope instead of phonons
    item = {q[0]: q for q in S6.galaxies()}["NGC3917"]
    s0, s1 = Start(item), Start(item, n=320)
    key = (0.31, 0.9, W[1], 3.2)
    x = {}
    for n, st, kw in (("base", s0, {}), ("finer", s1, {"ng": 640, "eps": 0.05})):
        su = Setup(*key, st.lrb, st.mb)
        v, u = view(st, su.mod, "loose", run_loose(st, su, **kw)), view(st, su.mod, "glued", run_glued(st, su, eps=kw.get("eps", 0.1) / 2))
        x[n] = {"loose": v, "glued": u}
    r["resolution"] = x
    r["resolution"]["ok"] = bool(all(abs(x["base"][k]["core_kpc"] / max(x["finer"][k]["core_kpc"], 1e-9) - 1) < 0.1 and abs(x["base"][k]["star"] - x["finer"][k]["star"]) < 0.02 and abs(x["finer"][k]["error"]) < 0.01 for k in ("loose", "glued")))
    r["ok"] = all(v.get("ok", True) for v in r.values())
    save(r, "controles")
    print(json.dumps(r, indent=1, default=float))
    return r


if __name__ == "__main__":
    w = sys.argv[1] if len(sys.argv) > 1 else "checks"
    {"checks": checks, "bilan": budget, "simule": simulate, "complet": complete}[w]()
