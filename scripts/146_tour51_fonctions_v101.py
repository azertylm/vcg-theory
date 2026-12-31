#!/usr/bin/env python3
"""Note V101, tour 51, volets C et D : la nouvelle fonction de Gemini et sa famille, épreuves 2, 3, 4, 5 et 5 bis.

    python scripts/146_tour51_fonctions_v101.py checks      # environ 1 min
    python scripts/146_tour51_fonctions_v101.py recherche   # environ 30 min : la fonction de Gemini et 216 réglages, épreuves 2, 3, 5, 5 bis
    python scripts/146_tour51_fonctions_v101.py fond        # environ 15 min, après la recherche : épreuve 4, paramètres réajustés
Sorties : results/tour51_recherche_v101.json, tour51_fond_v101.json. Hors audit : CLASS modifié (CLASS_KDBI) et données du tour 11.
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
from scipy.special import erf

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour51_{n}_v101.json")  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


F = _load("t141", "141_tour50_formes_v100.py")
Q = F.M.LIT["round51"]
_OLD = F.shape
OLD = lambda n: json.load(open(os.path.join(BASE, "results", n), encoding="utf-8"))  # noqa: E731


def shape(p, n):
    """s(n). Six numbers, the first being 0: ramp cut like a Gaussian, then a log-normal wall (Gemini, round 51). Otherwise the forms of round 50."""
    if len(p) != 6:
        return _OLD(p, n)
    _, s1, n1, s2, n2, w = p
    n = np.asarray(n, float)
    return s1 * -np.expm1(-(n / n1) ** 2) + 0.5 * s2 * (1 + erf(np.log(n / n2) / (math.sqrt(2) * w)))


F.shape = shape
NEW = (0.0, *Q["gemini"])


def cosmology():
    """Script 142 (CLASS), with the same dispatch of the shapes."""
    x = _load("t142", "142_tour50_cosmologie_v100.py")
    sys.modules["t141"] = x.F = F                                    # one copy only, for the pools
    return x


def history(L, p, model=None):
    """Delta^2 and slope of dust and baryons at the comoving pivot of z = 3, for each redshift of test 5 bis."""
    ly, zs = L.LY, Q["lyman_low"]["z"]
    c = L.T.run(p, model, out="dTk,mTk", **{"P_k_max_1/Mpc": 5.0, "z_max_pk": 4.0})
    kp = ly["k_s_km"] * c.Hubble(ly["z"]) * 299792.458 / (1 + ly["z"])
    r = []
    for z in zs:
        t = c.get_transfer(z)
        k = t["k (h/Mpc)"] * p[2]
        d = (p[0] * t["d_b"] + p[1] * t["d_fld" if model else "d_cdm"]) / (p[0] + p[1])
        y = p[3] + (p[4] - 1) * np.log(k / 0.05) + 2 * np.log(np.abs(d))
        f = lambda q: np.interp(math.log(q), np.log(k), y)  # noqa: E731, B023
        r.append((math.exp(f(kp)) * 1e-10, (f(kp * 1.05) - f(kp / 1.05)) / (2 * math.log(1.05)) - 3))
    c.struct_cleanup()
    return np.array(r)


def forest(L, p, model=None):
    """Tests 5 and 5 bis: chi^2 at z = 3, and with the change averaged from z = 2.2 to 3.4."""
    h, h0, low = history(L, p, model), history(L, p), Q["lyman_low"]
    i = low["z"].index(3.0)
    ly = L.LY
    c = lambda d, n, q: ((d - q["delta2"]) / q["delta2_err"]) ** 2 + ((n - q["slope"]) / q["slope_err"]) ** 2  # noqa: E731
    a, s = h[:, 0] / h0[:, 0], h[:, 1] - h0[:, 1]
    d2, n2 = h0[i, 0] * a.mean(), h0[i, 1] + s.mean()
    return {"chi2_5": c(*h[i], ly), "cold_5": c(*h0[i], ly), "chi2_5b": c(d2, n2, low), "cold_5b": c(*h0[i], low), "delta_5": c(*h[i], ly) - c(*h0[i], ly), "delta_5b": c(d2, n2, low) - c(*h0[i], low),
            "power_ratio": dict(zip(map(str, low["z"]), a.tolist())), "slope_change": dict(zip(map(str, low["z"]), s.tolist()))}


def _forest(p):
    return p, forest(_L, OLD("tour49_cmb_v99.json")["cold"]["p"], _L.write_table(p, "w%d" % (abs(hash(p)) % 10**12)))


def checks():
    global _L
    _L = cosmology()
    s = lambda n: float(shape(NEW, n))  # noqa: E731
    r = {"s_1": s(1), "s_7_minus_1": s(7) - s(1), "s_27": s(27), "plateau": s(1e6)}                 # numbers quoted by Gemini: 0.14e-6, 1.58e-6, 1.75e-6, 8.25e-6
    old = OLD("tour50_recherche_v100.json")["final"][0]["p"]
    f = _forest(tuple(old))[1]
    c = OLD("tour50_elargi_v100.json")["official"][0]
    r["round_50_lyman"], r["same_lyman"] = c["delta_chi2_lyman"], f["delta_5"]
    r["ok"] = bool(abs(r["s_1"] - 1.4e-7) < 1e-8 and abs(r["s_7_minus_1"] - 1.58e-6) < 1e-8 and abs(r["s_27"] - 1.75e-6) < 1e-8 and abs(r["plateau"] - 8.25e-6) < 1e-8 and abs(f["delta_5"] - c["delta_chi2_lyman"]) < 0.05)
    return r


def search():
    global _L
    g = Q["grid"]
    ps = [(0.0, *q) for q in itertools.product(*(g[k] for k in ("s1", "n1", "s2", "n2", "sigma")))]
    limit = Q["lyman_low"]["limit"]
    _L = cosmology()
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        full = F.static(NEW), F.linear(NEW)
        st = pool.map(F._static, ps, chunksize=2)
        ok = [(p, r, t) for p, r, t in st if t]
        ly = dict(pool.map(_forest, [NEW, *(p for p, _, _ in ok)], chunksize=1))
    row = lambda p, r, t: {"p": p, "linear": t, "galaxies": r["galaxies"], "far": r["far"], **ly[p], "ok_5": bool(ly[p]["delta_5"] < limit), "ok_5b": bool(ly[p]["delta_5b"] < limit)}  # noqa: E731
    rows = sorted([row(*q) for q in ok], key=lambda q: -q["linear"]["0.2"])
    best = [q for q in rows if q["ok_5"] and q["ok_5b"]]
    return {"checks": checks(), "gemini": {**row(NEW, *full), "ok_galaxies": full[0]["ok_galaxies"], "ok_far": full[0]["ok_far"], "profile": full[0]["profile"]},
            "n_grid": len(ps), "n_galaxies": sum(bool(r["ok_galaxies"]) for _, r, _ in st), "n_static": len(ok), "n_5": sum(q["ok_5"] for q in rows), "n_all": len(best), "best": best[0] if best else None, "rows": rows}


def background():
    """Test 4: Planck PR4, lensing and DESI DR2, usual parameters refitted ; then tests 5 and 5 bis at the refitted parameters."""
    L, r = cosmology(), OLD("tour51_recherche_v101.json")
    T, old = L.T, OLD("tour49_cmb_v99.json")["cold"]
    fs = {"gemini_51": tuple(r["gemini"]["p"]), **({"best_51": tuple(r["best"]["p"])} if r["best"] else {})}
    path, out = {n: L.write_table(p, n) for n, p in fs.items()}, {}
    jac = T.slopes(old["p"], None)
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        for m, q in pool.imap_unordered(T._fit, [(path[n], old["p"], jac, 5) for n in fs], chunksize=1):
            n = next(k for k, v in path.items() if v == m)
            o = forest(L, q["p"], m)
            cold = forest(L, old["p"])
            for k in ("5", "5b"):
                o[f"delta_{k}"] = o[f"chi2_{k}"] - cold[f"cold_{k}"]
            out[n] = {"p_form": fs[n], "delta_chi2_background": q["chi2"] - old["chi2"], "parts": {k: q["parts"][k] - old["parts"][k] for k in q["parts"]}, "p": q["p"], **o}
            out[n].update(ok_4=bool(out[n]["delta_chi2_background"] < 4), ok_5=bool(o["delta_5"] < 4), ok_5b=bool(o["delta_5b"] < 4))
            print(n, out[n], flush=True)
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "recherche"
    r = F.M.rnd(json.loads(json.dumps({"checks": checks, "recherche": search, "fond": background}[what](), default=float)))
    if what != "checks":
        json.dump(r, open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in r.items() if k != "rows"}, indent=1, ensure_ascii=False)[:6000])
