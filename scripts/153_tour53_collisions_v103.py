#!/usr/bin/env python3
"""Note V103, tour 53, volet B : une poussière dont les collisions perdent de l'énergie. MOND se forme-t-il, et les amas tiennent-ils ?

    python scripts/153_tour53_collisions_v103.py checks      # environ 20 min : cas connus
    python scripts/153_tour53_collisions_v103.py             # environ 3 h : 25 galaxies et 12 amas, tous les réglages du protocole
    python scripts/153_tour53_collisions_v103.py controles   # environ 50 min, après coup : frottement contre les atomes, pas fins du tour 52
    python scripts/153_tour53_collisions_v103.py loin        # quelques secondes, après coup : gravité loin des galaxies
    python scripts/153_tour53_collisions_v103.py uniforme    # environ 30 min, après coup : même rythme partout, vers l'écoulement local
Sorties : results/tour53_collisions_{controles,}_v103.json, tour53_collisions_apres_coup_v103.json. Hors audit, gcc.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour53_{n}_v103.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t150", os.path.join(BASE, "scripts", "150_tour52_coquilles_v102.py"))
T = importlib.util.module_from_spec(_s)
sys.modules["t150"] = T
_s.loader.exec_module(T)
M, N, Q = T.M, T.N, T.Q
P = M.LIT["round53"]
B = P["collisions"]
_d = ctypes.c_double
CAL = json.load(open(T.RES("coquilles_controles"), encoding="utf-8"))["calibrate"]
J, SHARE = CAL["j"], float(np.mean([q["m200_over_m0"] for q in CAL["final"]]))
SINGLE = 1e9                                                         # cm^2/g: streams that meet merge at once


def lib():
    """The library of round 52 with the collisions added ; script 150 then uses it everywhere."""
    if T._LIB is None:
        so = os.path.join(tempfile.gettempdir(), f"shells_v103_{os.getpid()}.so")
        subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", so, os.path.join(BASE, "scripts", "shells_v103.c"), "-lm"], check=True)
        T._LIB = ctypes.CDLL(so)
        os.remove(so)
    return T._LIB


def collisions(kappa=0.0, nu=0.0):
    lib().collisions(_d(kappa), _d(nu))


# --- clusters ------------------------------------------------------------------------------------------------------------------------------------------------

_C = {}


def cluster_table():
    """X-COP clusters of round 47: baryons up to r200, and the measured mass (NFW fit) at 0.2 and 1 R500."""
    if not _C:
        o = M.objects()["clusters"]
        t = sys.modules["t76_v97"]
        for i, q in enumerate(o["obj"]):
            h, r = q["halo"], o["r"][i] * 1e3
            mb = np.maximum.accumulate(o["gb"][i] * o["r"][i] ** 2 / M.G)
            r2 = h["r200"]
            mb = np.minimum(mb, np.interp(r2, r, mb))
            rt = np.array(B["r500"]) * o["r500"][i] * 1e3
            _C[q["name"]] = {"m0": h["m200"], "gal": (r, mb), "r": rt, "obs": np.array([h["m200"] * t.mnfw(x / h["rs"]) / t.mnfw(h["c"]) for x in rt]), "mbar": float(np.interp(rt[1], r, mb))}
    return _C


def cluster_share():
    """Share of the collapsed mass inside r200, measured on cold dust at the masses of the clusters (0.74 was measured on galaxies)."""
    lib()
    collisions()
    q = [T.concentration(J, m / SHARE) for m in P["cluster_masses"]]
    return {"masses": P["cluster_masses"], "cold": q, "published_c": [T.published_c(m) for m in P["cluster_masses"]], "share200": float(np.mean([u["m200_over_m0"] for u in q]))}


def one_cluster(a):
    name, model, kappa, nu, j, kw, share = a
    collisions(kappa, nu)
    lib().precision(_d(20e-3), _d(0.01))                             # twice coarser than in galaxies, to save time
    g = cluster_table()[name]
    q = T.simulate(None if model == "cold" else T.medium(model), g["m0"] / share, g["r"], gal=g["gal"], j=j, seed=sum(map(ord, name)), share200=share, **kw)
    b = np.interp(g["r"], *g["gal"])
    return {"name": name, "log_dyn_over_obs": np.log10((b + q["dust"] + q["gas"]) / g["obs"]).tolist(), "baryons_over_obs": (b / g["obs"]).tolist(), "bare_over_dust": (q["bare"] / q["dust"]).tolist(), "stat": q["stat"]}


def one_galaxy(a):
    name, model, kappa, nu, j, kw = a
    collisions(kappa, nu)
    lib().precision(_d(20e-3), _d(0.005))
    q = T.one((name, model, j, SHARE, kw))
    q.pop("points")
    return q


def small_sample():
    g = T.galaxy_table()
    return sorted(g, key=lambda n: g[n]["mbar"])[3::7]


def cluster_digest(rows):
    d = np.array([q["log_dyn_over_obs"] for q in rows])
    m = np.median(d, 0)
    return {"n": len(rows), "median": m.tolist(), "p16_p84": np.percentile(d, (16, 84), 0).T.tolist(), "bare_over_dust": np.median([q["bare_over_dust"] for q in rows], 0).tolist(),
            "bad_steps": int(sum(q["stat"]["bad"] for q in rows)), "ok": bool(np.max(np.abs(m)) <= B["cluster_dex"])}


def point(pool, share, kappa=0.0, nu=0.0, j=None, model="gemini_51", names=None, clusters=True, galaxies=True, kw=None):
    j, out, kw = J if j is None else j, {"kappa_cm2_g": kappa, "nu_kpc2_gyr": nu, "j": J if j is None else j, "model": model}, kw or {}
    if galaxies:
        r = pool.map(one_galaxy, [(n, model, kappa, nu, j, kw) for n in names or small_sample()], chunksize=1)
        out["galaxies"] = {**T.digest(r), "rows": r}
    if clusters:
        r = pool.map(one_cluster, [(n, model, kappa, nu, j, kw, share) for n in cluster_table()], chunksize=1)
        out["clusters"] = {**cluster_digest(r), "rows": r}
    return out


def show(k, r):
    g, c = r.get("galaxies"), r.get("clusters")
    print(k, *(["galaxies %.3f +- %.3f, last %.3f, %s, bad %d" % (g["median"], g["scatter"], g["last_point"], g["verdict"], g["bad_steps"])] if g else []),
          *(["| amas %s %s bad %d" % (np.round(c["median"], 3).tolist(), c["ok"], c["bad_steps"])] if c else []), flush=True)


def points():
    q = {f"kappa_{k:g}": {"kappa": k} for k in B["kappa_cm2_g"]}
    return {"none": {}, **q, "single_flow": {"kappa": SINGLE, "j": 0.0}, **{f"nu_{n:g}": {"nu": n} for n in B["nu_kpc2_gyr"]}}


# --- known cases ---------------------------------------------------------------------------------------------------------------------------------------------

def check_cooling():
    """Uniform layer at rest: w = w0 / (1 + rho kappa w0 t)."""
    n, k, w0, rng, rows = 60000, 10.0, 100.0, np.random.default_rng(53), []
    x0, x1, rho = 0.005, 2.0, 1e13                                   # Mpc, Msun / Mpc^3
    lo, hi = 0.05, 0.08
    x = (rng.uniform(lo**3, hi**3, n)) ** (1 / 3)
    w = np.full(n, rho * 4 * math.pi / 3 * (hi**3 - lo**3) / n)
    u = rng.normal(0, w0 / math.sqrt(3), (3, n))
    v, L = u[0].copy(), np.hypot(u[1], u[2]) * x
    p = T.Par(np=n, nc=200, x0=x0, x1=x1)
    in_ = (x > 0.056) & (x < 0.072)
    tm = 1 / (rho * k * 2.08854e-16 * w0)
    for m in range(1, 4):
        collisions(k)
        lib().collide_only(ctypes.byref(p), _d(1.0), _d(tm / 50), 50, T._p(x), T._p(v), T._p(L), T._p(w), np.zeros(n, np.int32).ctypes.data_as(T._IP))
        s = math.sqrt(np.mean(v[in_] ** 2 + (L[in_] / x[in_]) ** 2))
        rows.append({"t_over_tau": m, "here": s / w0, "exact": 1 / (1 + m)})
    return {"rows": rows, "ok": bool(max(abs(q["here"] / q["exact"] - 1) for q in rows) < 0.02)}


def check_smooth_flow():
    """Added to the protocol: a smooth flow, v proportional to r, feels nothing, and the momentum of the dust does not change."""
    rng = np.random.default_rng(1)
    n = 20000
    x = np.sort(rng.uniform(0.02, 1.0, n))
    w = rng.uniform(0.5, 1.5, n) * 1e9
    v = 300 * x + 0.0
    p = T.Par(np=n, nc=200, x0=0.005, x1=2.0)
    u = v.copy()
    collisions(1e6, 1e9)
    lib().collide_only(ctypes.byref(p), _d(1.0), _d(1e-3), 200, T._p(x), T._p(u), T._p(np.zeros(n)), T._p(w), np.zeros(n, np.int32).ctypes.data_as(T._IP))
    a = float(np.max(np.abs(u - v)[200:-200]) / 300)
    z = rng.normal(0, 100, n)
    s = float(np.sum(w * z))
    lib().collide_only(ctypes.byref(p), _d(1.0), _d(1e-3), 200, T._p(x), T._p(z), T._p(np.zeros(n)), T._p(w), np.zeros(n, np.int32).ctypes.data_as(T._IP))
    b = float(abs(np.sum(w * z) - s) / (np.sum(w) * 100))
    return {"flow_change": a, "momentum_change": b, "ok": bool(a < 1e-6 and b < 1e-9)}


def check_deep_well(mass=1e14, n=400):
    """Added after the first run: shells released at rest 20 and 200 kpc from a dense lump (half of it inside 0.5 kpc). They must come back to the same height, not fly away."""
    rk = np.geomspace(0.05, 2000, 2000)
    enc = mass * rk**3 / (rk**2 + 0.38**2) ** 1.5
    a0 = 0.7
    r0 = np.r_[np.linspace(18, 22, n // 2), np.linspace(180, 220, n // 2)] / 1e3
    x, v, L = r0 / a0, -a0 * T.hubble(a0) * r0, np.zeros(n)
    L[::2] = 0.02 * r0[::2] * np.sqrt(M.G * mass / r0[::2])
    pot = lambda r: -M.G * mass / np.sqrt((r * 1e3) ** 2 + 0.38**2) * 1e3  # noqa: E731
    collisions(1e-12)
    T._raw(dict(steps=3000, a_start=a0, x1=5.0, nc=400, rhod=1e-3, rhom=0.0), x, v, L, np.full(n, 1e-3), np.ones(n), rout=(50.0,), lr=np.linspace(math.log(rk[0] / 1e3), math.log(rk[-1] / 1e3), 2000), mg=enc)
    v = v + T.hubble(1.0) * x
    e = 0.5 * (v**2 + (L / x) ** 2) + pot(x)
    b = r0 * 0
    for i in range(n):                                               # largest radius that this energy allows
        b[i] = M.G * mass / max(-e[i], 1e-9) if e[i] < 0 else np.inf
    d = b / r0 - 1
    return {"highest_over_start": [float(np.max(d[: n // 2]) + 1), float(np.max(d[n // 2:]) + 1)], "median": [float(np.median(d[: n // 2]) + 1), float(np.median(d[n // 2:]) + 1)], "escaped": int(np.sum(~np.isfinite(b))), "ok": bool(np.all(np.isfinite(b)) and max(abs(np.median(d[: n // 2])), abs(np.median(d[n // 2:]))) < 0.10)}


def checks():
    r = {"deep_well": check_deep_well(), "cooling": check_cooling(), "smooth_flow": check_smooth_flow(), "cluster_share": cluster_share()}
    print(json.dumps(r), flush=True)
    sh = r["cluster_share"]["share200"]
    old = json.load(open(T.RES("coquilles_variantes"), encoding="utf-8"))
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        zero = point(pool, sh, names=small_sample()[:4], clusters=False)                          # kappa = 0: the program of round 52 itself
        q = point(pool, sh, kappa=1e-12)                                                         # collisions switched on, but too rare to matter
        c = point(pool, sh, model="cold", galaxies=False)
        first = point(pool, SHARE, model="cold", galaxies=False)                                 # as first run: share measured on galaxies
    a, b = ({u["name"]: u["log_dyn_over_mond"] for u in old["rows"][k]} for k in ("reference", "double"))
    f = lambda w: {"largest": float(np.max(np.abs(w))), "median": float(np.median(np.abs(w)))}  # noqa: E731
    d = lambda rows: np.array([10 ** (u["log_dyn_over_mond"] - a[u["name"]]) - 1 for u in rows])  # noqa: E731
    r["same_as_round_52"] = {"kappa_zero": f(d(zero["galaxies"]["rows"])), "tiny_kappa": f(d(q["galaxies"]["rows"])), "doubled_resolution_in_round_52": f(np.array([10 ** (b[n] - a[n]) - 1 for n in a])),
                             "medians": [old["summary"]["reference"]["median"], q["galaxies"]["median"]], "ok": bool(f(d(zero["galaxies"]["rows"]))["largest"] < 0.01)}
    r["cold_clusters"], r["cold_clusters_first_run"] = c["clusters"], {k: v for k, v in first["clusters"].items() if k != "rows"}
    r["no_collision"] = q
    r["ok"] = bool(r["cooling"]["ok"] and r["deep_well"]["ok"] and r["same_as_round_52"]["ok"] and r["cold_clusters"]["ok"])
    show("none", q)
    return r


def main():
    """All the settings on the galaxies first ; the clusters then, for some of them only (the galaxies alone already decide)."""
    o = json.load(open(RES("collisions_controles"), encoding="utf-8"))
    sh = o["cluster_share"]["share200"]
    out = {"names": small_sample(), "j": J, "share200": SHARE, "points": {"none": o["no_collision"]}}
    if os.path.exists(RES("collisions")):                            # a run that was cut goes on where it stopped
        out["points"].update(json.load(open(RES("collisions"), encoding="utf-8"))["points"])
    save = lambda: json.dump(M.rnd(json.loads(json.dumps(out, default=float))), open(RES("collisions"), "w", encoding="utf-8"), ensure_ascii=False)  # noqa: E731
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        for k, kw in points().items():
            if k not in out["points"]:
                out["points"][k] = point(pool, sh, **kw, clusters=False)
                save()
            show(k, out["points"][k])
        for k in ("single_flow", "kappa_0.3", "kappa_3", "kappa_30", "kappa_300"):
            if "clusters" not in out["points"][k]:
                out["points"][k].update(clusters=point(pool, sh, **points()[k], galaxies=False)["clusters"])
                save()
            show(k, {"clusters": out["points"][k]["clusters"]})
    f = lambda q: q["galaxies"]["verdict"] == "forms"  # noqa: E731
    out["verdict"] = {"galaxies_form": [k for k, q in out["points"].items() if f(q)], "clusters_ok": [k for k, q in out["points"].items() if "clusters" in q and q["clusters"]["ok"]], "success": bool([k for k, q in out["points"].items() if k.startswith("kappa") and f(q) and q.get("clusters", {}).get("ok", True)])}
    return out


# --- after the fact ------------------------------------------------------------------------------------------------------------------------------------------

def one_drag(a):
    """Dust that rubs on the atoms of the galaxy: rate = kappa_b x density of the atoms x speed. Same galaxy, same history."""
    name, kb = a
    g = T.galaxy_table()[name]
    lr = np.linspace(math.log(0.2e-3), math.log(g["gal"][0][-1] / 1e3), 800)
    m = np.interp(lr, np.log(g["gal"][0] / 1e3), g["gal"][1])
    rb = np.maximum(np.gradient(m, lr), 0) / (4 * math.pi * np.exp(3 * lr))
    a0, n = 1 / (1 + Q["z_start"]), Q["steps"]
    sa = np.exp(math.log(a0) - math.log(a0) / n * (np.arange(n) + 0.5))
    gr = np.minimum(T.progenitor(g["m0"] / SHARE, sa), 1.0)
    collisions()
    lib().precision(_d(20e-3), _d(0.005))
    lib().drag_on_atoms(_d(kb), len(lr), T._p(rb), _d(lr[0]), _d(lr[1] - lr[0]), n, T._p(gr))
    q = T.one((name, "gemini_51", J, SHARE, {}))
    q.pop("points")
    return q


def one_even(a):
    """Random motions lost at the same rate everywhere, towards the local flow and not towards the galaxy."""
    name, gyr, z = a
    lib().even_rate(_d(gyr), _d(1 / (1 + z)))
    q = one_galaxy((name, "gemini_51", 1e-12, 0.0, J, {}))
    lib().even_rate(_d(0.0), _d(0.0))
    return q


def even():
    """After the fact, last question: does the brake have to push against the galaxy, or is an even rate enough?"""
    out = json.load(open(RES("collisions_apres_coup"), encoding="utf-8"))
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        for k, g, z in (("3_gyr_after_2.4", 3.0, 40.0 ** (1 / 3) - 1), ("3_gyr_always", 3.0, 60.0), ("1_gyr_after_2.4", 1.0, 40.0 ** (1 / 3) - 1)):
            r = pool.map(one_even, [(n, g, z) for n in small_sample()], chunksize=1)
            out.setdefault("even_rate_local_flow", {})[k] = {**T.digest(r), "rows": r}
            show("even " + k, {"galaxies": out["even_rate_local_flow"][k]})
    return out


def far():
    """After the fact: gravity at 50, 100 and 200 kpc with the even brake, over that of cold matter in the same galaxies (round 52)."""
    out = json.load(open(RES("collisions_apres_coup"), encoding="utf-8"))
    cold = {q["name"]: q["extra"] for q in json.load(open(T.RES("coquilles_variantes"), encoding="utf-8"))["rows"]["cold"]}
    d = np.array([np.array(q["extra"]) - cold[q["name"]] for q in out["even_rate_local_flow"]["3_gyr_after_2.4"]["rows"]])
    out["far_over_cold"] = {str(k): (10 ** np.percentile(d[:, i], (16, 50, 84))).tolist() for i, k in enumerate(T.EXTRA)}
    return out


def one_wind(a):
    """Dust of one galaxy around the crossing of the wall: what is left inside 30 kpc, its mean radial speed and its random motions."""
    name, kappa, z = a
    g = T.galaxy_table()[name]
    collisions(kappa)
    a1 = 1 / (1 + z)
    q = T.simulate(T.medium("gemini_51"), g["m0"] / SHARE, [30.0], gal=g["gal"], j=J, seed=sum(map(ord, name)), share200=SHARE, a1=a1, avg=0.0)
    n = Q["n_dust"]
    r, vr = q["x"][:n] * a1 * 1e3, q["v"][:n] / a1 + a1 * T.hubble(a1) * q["x"][:n]
    vt = q["L"][:n] / (r / 1e3)
    m = T.shells(g["m0"] / SHARE, n * 3 // 4, n // 4, 1 / (1 + Q["z_start"]), 0)[2]
    s = r < 30
    if not s.any():
        return {"name": name, "kappa": kappa, "z": z, "mass_30kpc": 0.0}
    u = np.average(vr[s], weights=m[s])
    return {"name": name, "kappa": kappa, "z": z, "mass_30kpc": float(m[s].sum()), "mean_speed": float(u), "random": float(np.sqrt(np.average((vr[s] - u) ** 2 + vt[s] ** 2, weights=m[s])))}


def controls():
    out, names = {"drag": {}, "wind": []}, small_sample()
    with Pool(int(os.environ.get("SHELL_PROCS", os.cpu_count() or 1))) as pool:
        zs = (3.0, 2.5, 2.4, 2.35, 2.3, 2.2, 2.0, 1.5)
        out["wind"] = pool.map(one_wind, [(n, k, z) for n in names[2::5] for k in (0.0, 30.0) for z in zs], chunksize=1)
        r = pool.map(one_galaxy, [(n, "gemini_51", 1e-12, 0.0, J, {"fric_gyr": 3.0, "z_fric": 40.0 ** (1 / 3) - 1}) for n in names], chunksize=1)
        out["friction_round_52_fine_steps"] = {**T.digest(r), "rows": r}                         # are the weak galaxies of round 52 a matter of step length?
        show("friction 3 Gyr", {"galaxies": out["friction_round_52_fine_steps"]})
        for kb in (1.0, 10.0, 100.0, 1000.0):
            r = pool.map(one_drag, [(n, kb) for n in names], chunksize=1)
            out["drag"][f"{kb:g}"] = {**T.digest(r), "rows": r}
            show(f"drag {kb:g}", {"galaxies": out["drag"][f"{kb:g}"]})
    out["published_limit_cm2_g"] = P["atoms_limit_cm2_g"]
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "main"
    r = M.rnd(json.loads(json.dumps({"checks": checks, "main": main, "controles": controls, "uniforme": even, "loin": far}[what](), default=float)))
    json.dump(r, open(RES({"checks": "collisions_controles", "controles": "collisions_apres_coup", "uniforme": "collisions_apres_coup", "loin": "collisions_apres_coup"}.get(what, "collisions")), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps(r.get("verdict", {k: q for k, q in r.items() if k != "no_collision"}), indent=1)[:2500])
