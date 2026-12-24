#!/usr/bin/env python3
"""Note V44, tour 11 : les quatre tests de validation du module c2 dans CLASS (section 22).

Hors audit : demande deux versions compilées de CLASS v3.4.5, l'originale et celle qui porte le
correctif patches/class_v3.4.5_c2_khronon.patch (voir patches/README.md).
    CLASS_REF=/chemin/py_ref CLASS_C2=/chemin/py_c2 python scripts/33_tour11_validation_c2_v44.py
Sortie : results/tour11_validation_c2_v44.json (environ 1 min).

Théorie : L = (M^2/2)(R - c2 theta^2), alpha = beta = 0. Avec g = Hdot/(k^2/a^2 - 3 Hdot) et F = 1 - 9/2 c2 g :
  fond          H^2 = (8 pi G_N/3) rho/(1 + 3c2/2)
  synchrone     h' = (k^2 eta + 4 pi G a^2 drho)/(a H F/2), eta' = 4 pi G a^2 (rho+p)theta/k^2 - (3/4) c2 g h'
                h'' = -2 aH h' + (2 k^2 eta - 24 pi G a^2 dP + (9/2) c2 g' h')/F
  newtonienne   phi' + aH psi = 4 pi G a^2 (rho+p)theta/(k^2 F), phi - psi inchangé
"""
import json
import os
import subprocess
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour11_validation_c2_v44.json")
REF = os.environ.get("CLASS_REF", "/home/claude/cosmo/py_ref")
C2 = os.environ.get("CLASS_C2", "/home/claude/cosmo/py_c2")
LCDM = {"omega_b": 0.0224, "omega_cdm": 0.12, "h": 0.675, "tau_reio": 0.055, "A_s": 2.1e-9, "n_s": 0.965,
        "N_ur": 2.0308, "N_ncdm": 1, "m_ncdm": 0.06}


def worker(path, job):
    """Runs in a separate process: one classy version per process."""
    sys.path.insert(0, path)
    from classy import Class
    p = dict(job["par"])
    c = Class()
    c.set(p)
    c.compute()
    out = {}
    if "lmax" in job:
        cl, raw = c.lensed_cl(job["lmax"]), c.raw_cl(job["lmax"])
        out = {x: cl[x][2:].tolist() for x in ("tt", "te", "ee")}
        out["pp"] = raw["pp"][2:].tolist()
        ks = np.geomspace(1e-4, 0.9, 200)
        out["pk"] = [c.pk_lin(k, 0.0) for k in ks]
        out["sigma8"] = c.sigma8()
    if "pert" in job:
        b = c.get_background()
        out["bg"] = {k: np.asarray(v).tolist() for k, v in b.items()}
        out["pert"] = [{k: np.asarray(v).tolist() for k, v in d.items()} for d in c.get_perturbations()["scalar"]]
    return out


def call(path, job):
    r = subprocess.run([sys.executable, os.path.abspath(__file__), "--worker", path], input=json.dumps(job),
                       capture_output=True, text=True, check=False)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return json.loads(r.stdout.splitlines()[-1])


def test1():
    par = dict(LCDM, output="tCl,pCl,lCl,mPk", lensing="yes", l_max_scalars=2700, **{"P_k_max_1/Mpc": 1.0})
    a, b = call(REF, {"par": par, "lmax": 2500}), call(C2, {"par": dict(par, c2_khronon=0.0), "lmax": 2500})
    dev = {}
    for x in ("tt", "te", "ee", "pp", "pk"):
        u, v = np.array(a[x]), np.array(b[x])
        ref = np.sqrt(np.array(a["tt"]) * np.array(a["ee"])) if x == "te" else np.abs(u)
        dev[x] = float(np.max(np.abs(u - v) / ref))
    return {"max_relative_deviation": dev, "criterion": 1e-6, "pass": bool(max(dev.values()) < 1e-6)}


def zeta(out, i, k, c2):
    """Comoving curvature R = phi + aH (phi' + aH psi)/((aH)^2 - (aH)'), with phi' + aH psi from the 0i constraint."""
    bg, p = {k_: np.array(v) for k_, v in out["bg"].items()}, {k_: np.array(v) for k_, v in out["pert"][i].items()}
    abg = 1 / (1 + bg["z"])
    o = np.argsort(abg)
    lin = lambda y: np.exp(np.interp(np.log(p["a"]), np.log(abg[o]), np.log(y[o])))
    a = p["a"]
    H = lin(bg["H [1/Mpc]"])
    rg, rb, rc, ru = (lin(bg["(.)" + n]) for n in ("rho_g", "rho_b", "rho_cdm", "rho_ur"))
    rn, pn = lin(bg["(.)rho_ncdm[0]"]), lin(bg["(.)p_ncdm[0]"])
    bb = 1 + 1.5 * c2
    rpp = 4 / 3 * (rg + ru) + rb + rc + rn + pn
    Hdot = -1.5 * rpp / bb
    g = Hdot / (k**2 / a**2 - 3 * Hdot)
    q = 4 / 3 * (rg * p["theta_g"] + ru * p["theta_ur"]) + rb * p["theta_b"] + rc * p["theta_cdm"] + (rn + pn) * p["theta_ncdm[0]"]
    mom = 1.5 * a**2 / k**2 * q / (1 - 4.5 * c2 * g)
    dr = rg * p["delta_g"] + ru * p["delta_ur"] + rb * p["delta_b"] + rc * p["delta_cdm"] + rn * p["delta_ncdm[0]"]
    poisson = -1.5 * a**2 / k**2 * (dr + 3 * a * H * q / k**2)
    # Poisson residual relative to the density term (phi itself is a small difference of large terms outside the horizon)
    scale = 1.5 * a**2 / k**2 * np.abs(dr) + np.abs(p["phi"])
    # (aH)^2 - (aH)' = -a^2 Hdot
    return a, p["phi"] + H * mom / (-a * Hdot), (poisson - p["phi"]) / scale, a * H


def test2():
    c2, ks = 0.05, [1e-6, 1e-5]
    par = dict(LCDM, output="mPk", c2_khronon=c2, k_output_values="1e-6,1e-5", tol_perturbations_integration=1e-7,
               perturbations_sampling_stepsize=0.02, start_small_k_at_tau_c_over_tau_h=1e-5, start_large_k_at_tau_h_over_tau_k=1e-3,
               tight_coupling_trigger_tau_c_over_tau_h=1e-3, tight_coupling_trigger_tau_c_over_tau_k=1e-3,
               background_Nloga=40000)
    res = {}
    for tag, cc in (("c2_0.05", c2), ("c2_0", 0.0)):
        out = call(C2, {"par": dict(par, c2_khronon=cc), "pert": 1})
        for i, k in enumerate(ks):
            a, z, poi, aH = zeta(out, i, k, cc)
            m = a > 1e-5
            z0 = z[m][0]
            d = z / z0 - 1
            at = lambda x: float(np.interp(np.log(x), np.log(a), d))
            res[f"{tag}_k{k:g}"] = {"drift_z1000": at(1 / 1001), "drift_z10": at(1 / 11), "drift_z0": float(d[-1]),
                                    "max_abs_drift": float(np.max(np.abs(d[m]))), "k_over_aH_today": float(k / aH[-1]),
                                    "zeta_initial": float(z0), "poisson_max_residual": float(np.max(np.abs(poi[m])))}
    r = res["c2_0.05_k1e-05"]["drift_z0"] / res["c2_0.05_k1e-06"]["drift_z0"]
    return {"runs": res, "criterion": 1e-5, "literal_pass": bool(res["c2_0.05_k1e-05"]["max_abs_drift"] < 1e-5),
            "ratio_drift_k1e-5_over_k1e-6": float(r), "k2_scaling_pass": bool(70 <= r <= 130)}


def test3():
    k, res = 0.1, {}
    for c2 in (0.0, 0.05):
        # Omega_m = 1 + 3c2/2 - Omega_r (Lambda = 0), h = 1, 2 % of baryons, no massive neutrino
        om_r = 2.4728e-5 * (1 + 3.044 * 0.2271073)
        par = {"output": "mPk", "omega_b": 0.02, "omega_cdm": 1 + 1.5 * c2 - 0.02 - om_r, "h": 1.0, "A_s": 2e-9, "n_s": 1.0,
               "N_ur": 3.044, "YHe": 0.25, "reio_parametrization": "reio_none", "k_output_values": str(k), "c2_khronon": c2, "P_k_max_1/Mpc": 1.0,
               "tol_perturbations_integration": 1e-7, "perturbations_sampling_stepsize": 0.02}
        out = call(C2, {"par": par, "pert": 1})
        p = out["pert"][0]
        a, d = np.array(p["a"]), np.array(p["delta_cdm"])
        s = np.polyfit(np.log(a[a > 0.25]), np.log(np.abs(d[a > 0.25])), 1)[0]
        res[c2] = float(s)
    exact = (-0.5 + np.sqrt(0.25 + 6 * (1 + 1.5 * 0.05))) / 2
    got = res[0.05] - (res[0.0] - 1)
    return {"p_c2_0": res[0.0], "p_c2_0.05": res[0.05], "p_corrected_for_radiation": got, "p_exact": float(exact),
            "relative_error_on_p_minus_1": float((got - 1) / (exact - 1) - 1), "gemini_value": 1.04400,
            "criterion": 0.01, "pass": bool(abs((got - 1) / (exact - 1) - 1) < 0.01)}


def test4():
    c2 = 0.01
    par = dict(LCDM, output="tCl,pCl,lCl,mPk", lensing="yes", l_max_scalars=2700, **{"P_k_max_1/Mpc": 1.0})
    d, dev = {}, {}
    for gauge in ("synchronous", "newtonian"):
        r0, r1 = (call(C2, {"par": dict(par, c2_khronon=x, gauge=gauge), "lmax": 2500}) for x in (0.0, c2))
        d[gauge] = {x: np.array(r1[x]) - np.array(r0[x]) for x in ("tt", "te", "ee", "pp", "pk")}
        norm = {x: np.abs(np.array(r0[x])) for x in ("tt", "ee", "pp", "pk")}
        norm["te"] = np.sqrt(norm["tt"] * norm["ee"])
        d[gauge]["dlnsigma8_dc2"] = float(np.log(r1["sigma8"] / r0["sigma8"]) / c2)
    for x in ("tt", "te", "ee", "pp", "pk"):
        a, b = d["synchronous"][x] / norm[x], d["newtonian"][x] / norm[x]
        dev[x] = {"rms_effect": float(np.sqrt(np.mean(a**2))), "rms_gauge_difference_over_effect": float(np.sqrt(np.mean((a - b) ** 2) / np.mean(a**2)))}
    return {"c2": c2, "spectra": dev, "dlnsigma8_dc2": {g: d[g]["dlnsigma8_dc2"] for g in d}, "criterion": 0.01,
            "pass": bool(max(v["rms_gauge_difference_over_effect"] for v in dev.values()) < 0.01)}


def main():
    out = {"script": "scripts/33_tour11_validation_c2_v44.py", "class_version": "v3.4.5", "test1_c2_zero": test1()}
    print(json.dumps(out["test1_c2_zero"]))
    out["test2_zeta"] = test2()
    print(json.dumps(out["test2_zeta"], indent=1))
    out["test3_growth"] = test3()
    print(json.dumps(out["test3_growth"]))
    out["test4_two_gauges"] = test4()
    print(json.dumps(out["test4_two_gauges"], indent=1))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--worker":
        print(json.dumps(worker(sys.argv[2], json.load(sys.stdin))))
    else:
        main()
