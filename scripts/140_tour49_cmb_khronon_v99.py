#!/usr/bin/env python3
"""Note V99, complément du tour 49 : la fonction DBI de Blanchet et Skordis (2024) face à Planck PR4, au lentillage et à DESI DR2.

    python scripts/140_tour49_cmb_khronon_v99.py checks     # environ 2 min
    python scripts/140_tour49_cmb_khronon_v99.py            # environ 2 h sur deux coeurs
    python scripts/140_tour49_cmb_khronon_v99.py loin       # 20 min : premier exemple publié, sans les bas multipôles, dont la vraisemblance n'est pas définie si loin
Sortie : results/tour49_cmb_v99.json. Hors audit : demande CLASS v3.4.5 avec patches/class_v3.4.5_khronon_dbi.patch (CLASS_KDBI) et les données du tour 11.

La matière noire froide est remplacée par le fluide de leurs équations 4.34 et 4.35, avec la vitesse du son 4.31. Tout est linéaire.
"""
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_cmb_v99.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))
sys.path.insert(0, os.environ.get("CLASS_KDBI", "/home/claude/cosmo/py_gdm"))
import tour11_likelihoods as L  # noqa: E402

LMAX, TCMB, TINY = 2800, 2.7255e6, 1e-6
START = np.array([0.02226, 0.1182, 0.6790, 3.045, 0.9680, 0.057])                      # omega_b, omega_dm, h, ln A, n_s, tau
STEP = np.array([1.5e-4, 1.2e-3, 5e-3, 0.02, 5e-3, 8e-3])
PUBLISHED = {"22.3 Mpc, lambda 1": (22.3, 1.0), "223 kpc, lambda 30": (0.223, 30.0)}
BEST = {"5.4 Mpc, lambda 3.2e10": (5.3954, 1 / 5.62341e-06**2), "16.9 Mpc, lambda 3.2e9": (16.8702, 1 / 1.77828e-05**2)}
MU = (0.223, 1.0, 5.4, 22.3)
SEEN = [0.02, 0.05, 0.1]
_K = {}


def run(p, model=None, out="tCl,pCl,lCl", jy=1.0, **extra):
    """model : (1/mu in Mpc, lambda_D) or None for cold dark matter."""
    from classy import Class
    c = Class()
    q = {"output": out, "modes": "s", "N_ur": 2.0308, "N_ncdm": 1, "m_ncdm": 0.06, "omega_b": p[0], "h": p[2], "ln10^{10}A_s": p[3], "n_s": p[4], "tau_reio": p[5]}
    if "Cl" in out:
        q.update({"lensing": "yes", "l_max_scalars": LMAX})
    if model is None:
        q["omega_cdm"] = p[1]
    else:
        q.update({"omega_cdm": TINY, "Omega_fld": (p[1] - TINY) / p[2] ** 2, "fluid_equation_of_state": "KDBI", "use_ppf": "no", "khr_mu": 1 / model[0], "khr_lambda": model[1], "khr_jy": jy})
    q.update(extra)
    c.set({k: v if isinstance(v, (str, int)) else float(v) for k, v in q.items()})
    c.compute()
    return c


def spectra(p, model=None, **k):
    c = run(p, model, **k)
    cl, raw = c.lensed_cl(LMAX), c.raw_cl(LMAX)
    l = np.arange(LMAX + 1.0)
    f = l * (l + 1) / (2 * np.pi) * TCMB**2
    s = {x: cl[x] * f for x in ("tt", "te", "ee")}
    s["pp"] = raw["pp"].copy()
    s["bao"] = likes()["bao"].theory(lambda z: (1 + z) * c.angular_distance(z), lambda z: 1 / c.Hubble(z), c.rs_drag())
    c.struct_cleanup()
    return s


def likes():
    if not _K:
        _K.update(cs=L.CamSpec(), lt=L.LowTT(), le=L.LowEE(), bao=L.BAO(), pr4=L.CMBLikesLensing("pr4lens", "pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1"))
    return _K


NO_LOW = []


def chi2(s, n=(1.0, 1.0, 1.0), parts=False):
    """n : absolute calibration (0.0025), TE and EE calibrations (0.01)."""
    k = likes()
    r = {"cmb": L.chi2(k["cs"], k["cs"].theory(s), k["cs"].cal(*n)) + ((n[0] - 1) / 0.0025) ** 2 + ((n[1] - 1) / 0.01) ** 2 + ((n[2] - 1) / 0.01) ** 2,
         "low": -2 * float(k["lt"].loglike(s["tt"][2:30], np.array(n[0]))) - 2 * float(k["le"].loglike(s["ee"][2:30], np.array(n[0]))),
         "lensing": L.chi2(k["pr4"], k["pr4"].theory(s)), "bao": L.chi2(k["bao"], s["bao"])}
    if NO_LOW:
        r["low"] = 0.0
    t = sum(r.values())
    t = t if np.isfinite(t) else 1e9
    return (t, r) if parts else t


def slopes(p, model):
    """Change of the spectra for one step of each parameter."""
    jac = []
    for j in range(6):
        a, b = np.array(p, float), np.array(p, float)
        a[j] += STEP[j] / 2
        b[j] -= STEP[j] / 2
        u, v = spectra(a, model), spectra(b, model)
        jac.append({x: u[x] - v[x] for x in u})
    return jac


def fit(model=None, p=START, rounds=6, tol=0.05, jac=None):
    """Best fit: spectra linear in the parameters around the current point, then exact spectra again, until chi2 stops moving. jac: slopes of cold dark matter, reused."""
    p, best, own = np.array(p, float), None, jac is None
    for i in range(rounds):
        s0 = spectra(p, model)
        if own and (i < 4 or NO_LOW):
            jac = slopes(p, model)

        def total(y):
            return chi2({x: s0[x] + sum(y[j] * jac[j][x] for j in range(6)) for x in s0}, 1 + 0.01 * y[6:]) + 1e-3 * np.sum(np.maximum(np.abs(y[:6]) - 4, 0) ** 2) * 1e3
        y = np.zeros(9)
        for _ in range(3):
            y = minimize(total, y, method="Powell", options={"xtol": 1e-4, "ftol": 1e-9, "maxiter": 60}).x
        q = p + y[:6] * STEP
        q[5] = max(q[5], 0.012)
        s1 = spectra(q, model)
        t, parts = chi2(s1, 1 + 0.01 * y[6:], True)
        if best is None or t < best["chi2"] - 1e-3:
            done = best is not None and best["chi2"] - t < tol
            best = {"chi2": t, "parts": parts, "p": q.tolist(), "cal": (1 + 0.01 * y[6:]).tolist()}
            p = q
            if done:
                break
        else:
            break
    return best


def growth(p, model, ks=SEEN):
    """Total matter (dust and baryons) today over cold dark matter with the same parameters."""
    r = []
    for m in (model, None):
        c = run(p, m, out="dTk,mTk", **{"P_k_max_1/Mpc": 1.0})
        t = c.get_transfer(0.0)
        k = t["k (h/Mpc)"] * p[2]
        d = p[0] * t["d_b"] + (p[1] * t["d_fld"] if m else p[1] * t["d_cdm"])
        r.append(np.interp(ks, k, np.abs(d)))
        c.struct_cleanup()
    return (r[0] / r[1]).tolist()


def _fit(a):
    model, p, jac, rounds = a
    return model, fit(model, p, rounds, jac=jac)


def checks():
    s = spectra(START)
    r = {"cold": chi2(s), "stiff": chi2(spectra(START, (1e-4, 1e10)))}
    r["difference"] = r["stiff"] - r["cold"]
    r["two_fluids"] = {}
    import importlib.util
    q = importlib.util.spec_from_file_location("t138", os.path.join(BASE, "scripts", "138_tour49_exemples_publies_v99.py"))
    B = importlib.util.module_from_spec(q)
    sys.modules["t138"] = B
    q.loader.exec_module(B)
    p = np.array([B.M.OB * 0.6766**2, B.M.OD * 0.6766**2, 0.6766, 3.045, 0.968, 0.057])
    for n, m in {**PUBLISHED, **BEST}.items():
        a = growth(p, m)
        b = B.linear((m[0], m[1] ** -0.5))
        r["two_fluids"][n] = {"k": SEEN, "class": a, "mine": [b["0.02"], b["0.05"], b["0.1"]]}
    r["ok"] = bool(abs(r["difference"]) < 0.1)
    return r


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        print(json.dumps(checks(), indent=1))
        sys.exit()
    if sys.argv[1:] == ["loin"]:
        out = json.load(open(OUT, encoding="utf-8"))
        NO_LOW.append(1)
        n, m = next(iter(PUBLISHED.items()))
        cold = sum(v for k, v in out["cold"]["parts"].items() if k != "low")
        q = fit(m, out["cold"]["p"], 9, tol=20.0)
        out["models"][n]["without_low_l"] = {"delta_chi2": q["chi2"] - cold, "p": q["p"], "same_parameters_as_cold": chi2(spectra(out["cold"]["p"], m), out["cold"]["cal"]) - cold}
        json.dump(json.loads(json.dumps(out, default=float)), open(OUT, "w", encoding="utf-8"), indent=1)
        print(json.dumps(out["models"][n], indent=1, default=float))
        sys.exit()
    if not checks()["ok"]:
        sys.exit("contrôles en échec")
    cold = fit(None)
    p0, ref = cold["p"], cold["chi2"]
    jac = slopes(p0, None)
    print("cold", ref, p0, flush=True)
    todo = [(m, p0, None, 7) for m in PUBLISHED.values()] + [(m, p0, jac, 5) for m in BEST.values()]
    todo += [((mu, 10.0**e), p0, jac, 5) for mu in MU for e in range(4, 12)]
    with Pool(max(1, os.cpu_count() or 2)) as pool:
        got = {}
        for m, q in pool.imap_unordered(_fit, todo, chunksize=1):
            got[m] = q
            print(m, round(q["chi2"] - ref, 2), {k: round(q["parts"][k] - cold["parts"][k], 2) for k in q["parts"]}, flush=True)
        dif = lambda q: {"delta_chi2": q["chi2"] - ref, "parts": {k: q["parts"][k] - cold["parts"][k] for k in q["parts"]}, "p": q["p"]}  # noqa: E731
    out = {"cold": cold, "models": {n: {"inverse_mu_mpc": m[0], "lambda": m[1], **dif(got[m]), "growth": growth(p0, m)} for n, m in {**PUBLISHED, **BEST}.items()},
           "scan": [{"inverse_mu_mpc": mu, "lambda": 10.0**e, **dif(got[(mu, 10.0**e)])} for mu in MU for e in range(4, 12)], "k_growth": SEEN}
    json.dump(json.loads(json.dumps(out, default=float)), open(OUT, "w", encoding="utf-8"), indent=1)
