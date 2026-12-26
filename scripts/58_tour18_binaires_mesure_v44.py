#!/usr/bin/env python3
"""Note V44, tour 18, étape 2 : la mesure sur Gaia DR4 et DR3 (section 36). Écrit avant la lecture des vitesses.

    python scripts/58_tour18_binaires_mesure_v44.py        # environ 40 min
Sortie : results/tour18_binaires_v44.json
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

import emcee
import numpy as np
from scipy.spatial import cKDTree

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour18_binaires_v44.json")
_s = importlib.util.spec_from_file_location("binaires56", os.path.join(BASE, "scripts", "56_tour18_binaires_modele_v44.py"))
B = importlib.util.module_from_spec(_s)
sys.modules["binaires56"] = B
_s.loader.exec_module(B)
R18, MD = B.R18, B.MD


def load_dr3():
    z = np.load(os.path.join(BASE, "data", "literature", "elbadry2021_dr3_pairs.npz"))
    d = {"s": z["s_kAU"].astype(float), "M": z["M_tot"].astype(float), "d": z["d_pc"].astype(float), "sig": z["sig_v_tilde"].astype(float), "v": z["v_tilde"].astype(float)}
    d["ceil"] = np.sqrt(MD["selection_ceiling_msun"] / d["M"]) + 2 * d["sig"]
    return d


def with_perspective(d, rv=35.0):
    """Extra blur for pairs whose radial velocity may be unknown (35 km/s times the angle, along one direction)."""
    e = rv * (d["s"] * 1000 / d["d"] / 206264.8) / math.sqrt(2) / (B.VUNIT * np.sqrt(d["M"] / d["s"]))
    return {**d, "sig": np.hypot(d["sig"], e)}


class WindowFit(B.Fit):
    """Theory-free excess: velocities multiplied by 1 + A for the pairs of one window of separation, unchanged for the others."""

    def __init__(self, d, tab, window):
        super().__init__(d, tab)
        k = (d["s"] >= window[0]) & (d["s"] < window[1])
        V = self.V.reshape(self.n, len(B.NUG), self.na, -1)
        i0 = int(np.argmin(abs(tab["amps"])))
        V[~k] = V[~k][:, :, i0:i0 + 1]


def flat_table():
    """Newtonian templates stretched in velocity by 1 + A, A from -0.2 to 0.3."""
    base = B.tables("simple")
    amps = np.linspace(-0.2, 0.3, 6)
    h0 = base["H"][int(np.argmin(abs(base["amps"])))].reshape(-1, B.NU).astype(float)
    u = (np.arange(B.NU) + 0.5) * B.DU
    H = np.array([[np.interp(u / (1 + a), u, h, right=0) / (1 + a) for h in h0] for a in amps]).astype(np.float32)
    H /= H.sum(-1, keepdims=True)
    P, C = B.rice()
    T = [np.ascontiguousarray(np.einsum("ru,tuv->rtv", H.reshape(-1, B.NU), X.astype(np.float32), optimize=True).reshape(len(amps), B.NM, B.NS, B.NE, B.NT, B.NV)) for X in (P, C)]
    return {"theory": "flat", "amps": amps, "H": H.reshape(len(amps), B.NM, B.NS, B.NE, B.NU), "P": T[0], "C": T[1]}


def mcmc(fit, start, n=2200, burn=700, nw=30, seed=18):
    rng = np.random.default_rng(seed)
    act = fit._active()
    scale = np.array([0.004, 0.01, 0.08, 0.05] + [0.01] * 5 + [0.004, 0.05 * abs(fit.da) * 2])
    p0 = []
    while len(p0) < nw:
        t = np.array(start) + scale * rng.standard_normal(len(start)) * act
        t[4:10] = np.abs(t[4:10])
        if np.isfinite(fit.lnp(t)):
            p0.append(t[act])
    full = np.array(start, float)

    def f(x):
        t = full.copy()
        t[act] = x
        return fit.lnp(t)
    s = emcee.EnsembleSampler(nw, int(act.sum()), f)
    s.run_mcmc(np.array(p0), n)
    c = s.get_chain(discard=burn, flat=True)
    tau = float(np.max(s.get_autocorr_time(quiet=True)))
    A = c[:, -1]
    w = c[:, 4:4 + int(fit.kicks.sum())]
    q = lambda x: [float(v) for v in np.percentile(x, [2.5, 16, 50, 84, 97.5])]  # noqa: E731
    m, sd = float(A.mean()), float(A.std())
    return {"A": q(A), "A_mean": m, "A_std": sd, "f_triple": q(w.sum(1)), "f_triple_kick_ge_0.2kms": q(w[:, 2:].sum(1)) if w.shape[1] == 5 else None, "eta0": q(c[:, 2]), "nu0": q(c[:, 0]), "autocorr_steps": tau, "effective_steps": float(nw * (n - burn) / tau),
            "lnZ_newton_minus_theory": float(((1 - m) ** 2 - m**2) / (2 * sd**2)), "acceptance": float(np.mean(s.acceptance_fraction))}


_D = {}


def job(a):
    kind, sample, theory, opt = a
    d = _D[sample]
    ranges = opt.get("ranges", B.OFFICIAL)
    d = B.select(d, ranges, opt.get("dmax", 1e9))
    if opt.get("perspective"):
        d = with_perspective(d)
    tab = _D["flat"] if theory == "flat" else B.tables(theory, opt.get("g", B.G_MW))
    f = WindowFit(d, tab, opt["window"]) if theory == "flat" else B.Fit(d, tab)
    if opt.get("rigid"):
        f.free_eta1 = False
        f.kicks = np.array([False, False, True, True, True])
    if kind == "mcmc":
        r0 = f.maximise(f.start())[0]
        r = mcmc(f, r0)
    else:
        r = f.profile()
        r["f_triple"] = float(sum(r["theta"][4:9]))
    r["n"] = int(len(d["s"]))
    return opt.get("name"), r


def drift(sample):
    """Velocity scale fitted separately in 0.5-1 and 1-2 kau, Newtonian orbits (A = 0)."""
    tab = B.tables("simple")
    out = []
    for r in ([0.5, 1.0], [1.0, 2.0]):
        f = B.Fit(B.select(_D[sample], [r]), tab)
        th, l0 = f.maximise(f.start(), 0.0)
        x, y = [], []
        for e in (-0.02, 0.0, 0.02):
            t = th.copy()
            t[0] += e
            g = f.maximise

            def fixed(v, t=t, f=f):
                lo = MD["velocity_scale_range"]
                MD["velocity_scale_range"] = [v, v]
                try:
                    return g(t, 0.0)[1]
                finally:
                    MD["velocity_scale_range"] = lo
            x.append(t[0])
            y.append(fixed(float(np.clip(t[0], 0.9, 1.1))))
        c = np.polyfit(np.array(x) - th[0], y, 2)
        out.append((float(th[0]), float(1 / math.sqrt(max(-2 * c[0], 1e-9)))))
    z = (out[1][0] - out[0][0]) / math.hypot(out[0][1], out[1][1])
    return {"nu0_0.5_1": out[0], "nu0_1_2": out[1], "z": z}


def compare_catalogues():
    """DR4 list against El-Badry et al. (2021): same pairs, DR3 and DR4 velocities."""
    p = os.path.join(B.CACHE, "elbadry_match.npz")
    if not os.path.exists(p):
        return None
    e = np.load(p)
    z = np.load(os.path.join(BASE, R18["dr4_pairs"]["file"]))
    q = {k: z[k].astype(float) for k in ("s_kAU", "d_pc", "phot_g_mean_mag1", "phot_g_mean_mag2", "v_tilde", "v_circ", "sig_v_tilde")}
    th = q["s_kAU"] * 1000 / q["d_pc"]
    f = lambda t, a, b: np.column_stack([np.log(t) / 2e-3, np.minimum(a, b) / 0.03, np.maximum(a, b) / 0.03])  # noqa: E731
    dist, j = cKDTree(f(e["theta"], e["g1"], e["g2"])).query(f(th, q["phot_g_mean_mag1"], q["phot_g_mean_mag2"]))
    ok = dist < 1.5
    v4, v3 = q["v_tilde"], e["v_kms"][j] / q["v_circ"]
    r3, s3 = e["v_kms_raw"][j] / q["v_circ"], e["sig_kms"][j] / q["v_circ"]
    out = {"n_list": len(th), "n_matched": int(ok.sum()), "median_distance_ratio": float(np.median(q["d_pc"][ok] / e["d"][j][ok])), "fraction_ruwe_dr3_below_1.2": float(np.mean((e["ruwe1"][j][ok] < 1.2) & (e["ruwe2"][j][ok] < 1.2))),
           "fraction_r_chance_below_0.01": float(np.mean(e["rcha"][j][ok] < 0.01))}
    for lab, a, b in (("all", 0.5, 30), ("0.5_2", 0.5, 2), ("5_20", 5, 20)):
        k = ok & (q["s_kAU"] >= a) & (q["s_kAU"] < b) & (s3 < 0.15)
        out[lab] = {"n": int(k.sum()), "median_dr4_minus_dr3": float(np.median(v4[k] - v3[k])), "median_dr4": float(np.median(v4[k])), "median_dr3": float(np.median(v3[k])), "median_dr3_without_perspective_correction": float(np.median(r3[k])),
                    "robust_scatter_over_dr3_error": float(1.4826 * np.median(np.abs(v4[k] - v3[k])) / np.median(s3[k]))}
    return out


def main():
    _D.update(dr4=B.load_dr4(True), dr3=load_dr3())
    for t in ["simple"] + [f"{x:.1f}".rstrip("0").rstrip(".") for x in R18["xi_kau"]]:
        B.tables(t)
    B.tables("9.5", 2.32e-10)
    _D["flat"] = flat_table()
    full = [MD["full_kau"]]
    jobs = [("profile", "dr4", t, {"name": f"dr4_{t}"}) for t in ("simple", "6", "8.3", "9.5", "11", "14", "20")]
    jobs += [("profile", "dr3", t, {"name": f"dr3_{t}"}) for t in ("simple", "9.5")]
    jobs += [("profile", "dr4", t, {"name": f"dr4_full_{t}", "ranges": full}) for t in ("simple", "8.3", "9.5", "14")] + [("profile", "dr3", t, {"name": f"dr3_full_{t}", "ranges": full}) for t in ("simple", "9.5")]
    for t in ("simple", "9.5"):
        jobs += [("profile", "dr4", t, {"name": f"dr4_200pc_{t}", "dmax": 200.0}), ("profile", "dr4", t, {"name": f"dr4_rigid_{t}", "rigid": True}), ("profile", "dr4", t, {"name": f"dr4_perspective_{t}", "perspective": True})]
    jobs += [("profile", "dr4", "9.5", {"name": "dr4_g2.32_9.5", "g": 2.32e-10})]
    for w in ((7, 20), (2, 5), (5, 7), (7, 10), (10, 14), (14, 20), (20, 30)):
        jobs += [("profile", "dr4", "flat", {"name": f"excess_{w[0]}_{w[1]}", "window": w, "ranges": [MD["calibration_kau"], list(w)]})]
    jobs += [("mcmc", "dr4", "simple", {"name": "mcmc_dr4_simple"}), ("mcmc", "dr4", "9.5", {"name": "mcmc_dr4_9.5"})]
    with Pool(2) as p:
        res = dict(p.map(job, jobs, chunksize=1))
        dr = p.map(drift, ["dr4", "dr3"], chunksize=1)
    out = {"script": "scripts/58_tour18_binaires_mesure_v44.py", "fits": res, "drift": {"dr4": dr[0], "dr3": dr[1]}, "catalogue_comparison": compare_catalogues()}
    a = {float(t): res[f"dr4_{t}"] for t in ("6", "8.3", "9.5", "11", "14", "20")}
    out["xi_scan"] = {str(x): {"m2dlnL_theory": r["m2dlnL_at_1"], "m2dlnL_newton": r["m2dlnL_at_0"]} for x, r in a.items()}
    return out


if __name__ == "__main__":
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    for k, v in o["fits"].items():
        print(k, {a: (np.round(b, 3).tolist() if isinstance(b, (list, float)) else b) for a, b in v.items() if a not in ("lnL", "curve")})
    print(json.dumps({k: o[k] for k in ("drift", "catalogue_comparison", "xi_scan")}, indent=0))
