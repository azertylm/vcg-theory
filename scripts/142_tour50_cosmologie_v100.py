#!/usr/bin/env python3
"""Note V100, tour 50, épreuves 4 et 5 : fond cosmologique (Planck PR4, lentillage, DESI DR2) et forêt Lyman-alpha (DESI DR1).

    python scripts/142_tour50_cosmologie_v100.py checks   # environ 3 min
    python scripts/142_tour50_cosmologie_v100.py          # environ 40 min, après le script 141
Sortie : results/tour50_cosmologie_v100.json. Hors audit : CLASS v3.4.5 avec patches/class_v3.4.5_khronon_dbi.patch (CLASS_KDBI) et les données du tour 11.
"""
import importlib.util
import json
import math
import os
import sys
import tempfile
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("CLASS_KDBI", "/home/claude/cosmo/py_gdm2")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", n)  # noqa: E731


def _load(name, fn):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", fn))
    x = importlib.util.module_from_spec(s)
    sys.modules[name] = x
    s.loader.exec_module(x)
    return x


T = _load("t140", "140_tour49_cmb_khronon_v99.py")
F = _load("t141", "141_tour50_formes_v100.py")
Q = F.Q
LY = Q["lyman"]
TMP = tempfile.mkdtemp(prefix="khronon_")
_RUN = T.run


def _run(p, model=None, **k):
    """A string is the path of a table s(n)."""
    return _RUN(p, (1.0, 1.0), khr_table=model, **k) if isinstance(model, str) else _RUN(p, model, **k)


T.run = _run


def write_table(p, name, s_of_n=None):
    y = np.linspace(-0.5, 34.5, 70001)
    n = np.exp(y)
    s = F.shape(p, n) if s_of_n is None else s_of_n(n)
    ds = np.gradient(s, y)
    k = np.r_[0, np.cumsum(0.5 * (n[1:] + n[:-1]) * np.diff(s))]
    k += (s_of_n(n[:1]) if s_of_n else F.shape(p, n[:1]))[0] * n[0] / 2                       # below the table: s about linear in n
    path = os.path.join(TMP, name + ".dat")
    with open(path, "w", encoding="ascii") as fh:
        fh.write(f"{len(y)} {y[0]:.12e} {y[1] - y[0]:.12e}\n")
        np.savetxt(fh, np.c_[s, k, ds], fmt="%.12e")
    return path


def lyman(p, model=None):
    """Linear power of dust and baryons at the pivot: Delta^2 and slope."""
    c = T.run(p, model, out="dTk,mTk", **{"P_k_max_1/Mpc": 5.0, "z_max_pk": 4.0})
    t = c.get_transfer(LY["z"])
    k = t["k (h/Mpc)"] * p[2]
    d = (p[0] * t["d_b"] + p[1] * t["d_fld" if model else "d_cdm"]) / (p[0] + p[1])
    y = p[3] + (p[4] - 1) * np.log(k / 0.05) + 2 * np.log(np.abs(d))
    kp = LY["k_s_km"] * c.Hubble(LY["z"]) * 299792.458 / (1 + LY["z"])
    c.struct_cleanup()
    f = lambda q: np.interp(math.log(q), np.log(k), y)  # noqa: E731
    d2 = math.exp(f(kp)) * 1e-10
    slope = (f(kp * 1.05) - f(kp / 1.05)) / (2 * math.log(1.05)) - 3
    return {"k_1_mpc": kp, "delta2": d2, "slope": slope, "chi2": ((d2 - LY["delta2"]) / LY["delta2_err"]) ** 2 + ((slope - LY["slope"]) / LY["slope_err"]) ** 2}


def ratio_z3(p, model):
    """Amplitude at the pivot, z = 3, over cold dark matter with the same parameters (equation 4.31)."""
    return math.sqrt(lyman(p, model)["delta2"] / lyman(p)["delta2"])


def checks():
    kf = F.M.DBI(16.8702, 1.77828e-05)
    i0 = 3 * (T.START[1] - T.TINY) * (100 / 299792.458) ** 2                               # charge density today for these parameters, as in CLASS
    a = T.spectra(T.START, (16.8702, 1 / 1.77828e-05**2))
    b = T.spectra(T.START, write_table(None, "dbi", lambda n: kf.s(i0 * n)))
    r = {"dbi_formula": T.chi2(a), "dbi_table": T.chi2(b), "lyman_planck": lyman([0.02237, 0.1200, 0.6736, 3.044, 0.9649, 0.0544])}
    r["difference"] = r["dbi_table"] - r["dbi_formula"]
    r["ok"] = bool(abs(r["difference"]) < 0.1 and 0.30 < r["lyman_planck"]["delta2"] < 0.40)
    return r


def main():
    chk = checks()
    if not chk["ok"]:
        print(json.dumps(chk, indent=1))
        sys.exit("contrôles en échec")
    old = json.load(open(RES("tour49_cmb_v99.json"), encoding="utf-8"))
    cold, p0 = old["cold"], old["cold"]["p"]
    ref = lyman(p0)
    out = {"checks": chk, "cold": {"chi2": cold["chi2"], "lyman": ref}, "dbi": {}, "forms": {}}
    for n, m in T.BEST.items():
        ly = lyman(old["models"][n]["p"], m)
        out["dbi"][n] = {"delta_chi2_background": old["models"][n]["delta_chi2"], "lyman": ly, "delta_chi2_lyman": ly["chi2"] - ref["chi2"], "linear_z3": ratio_z3(p0, m)}
        print(n, out["dbi"][n], flush=True)
    forms = {n: q["p"] for n, q in json.load(open(RES("tour50_formes_v100.json"), encoding="utf-8"))["forms"].items() if n != "form_3"}
    forms.update({f"search_{i + 1}": q["p"] for i, q in enumerate(json.load(open(RES("tour50_recherche_v100.json"), encoding="utf-8"))["final"])})
    path = {n: write_table(p, n) for n, p in forms.items()}
    jac = T.slopes(p0, None)
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        for m, q in pool.imap_unordered(T._fit, [(path[n], p0, jac, 5) for n in forms], chunksize=1):
            n = next(k for k, v in path.items() if v == m)
            ly = lyman(q["p"], m)
            out["forms"][n] = {"p_form": forms[n], "delta_chi2_background": q["chi2"] - cold["chi2"], "parts": {k: q["parts"][k] - cold["parts"][k] for k in q["parts"]}, "p": q["p"], "lyman": ly,
                               "delta_chi2_lyman": ly["chi2"] - ref["chi2"], "growth": T.growth(q["p"], m), "linear_z3": ratio_z3(p0, m)}
            print(n, out["forms"][n], flush=True)
    for q in [*out["dbi"].values(), *out["forms"].values()]:
        q["ok_background"], q["ok_lyman"] = bool(q["delta_chi2_background"] < 4), bool(q["delta_chi2_lyman"] < LY["limit"])
    return out


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        print(json.dumps(checks(), indent=1, default=float))
        sys.exit()
    json.dump(json.loads(json.dumps(main(), default=float)), open(RES("tour50_cosmologie_v100.json"), "w", encoding="utf-8"), indent=1)
