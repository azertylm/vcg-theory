#!/usr/bin/env python3
"""
31_tour10_recalibre_coupe_v44.py
--------------------------------
Note V60, round 10 (last round on SPARC), parts A and C. Protocol and predictions U1-U10 committed before this
script was written (docs/NOTE_V60_TOUR_10_CLOTURE_SPARC.md, section 20, commit 7429f6c).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

A. mu_2D mocks with the strong systematics of round 9 multiplied by a factor lambda (pressure term, warp angle,
   beam width, non-circular amplitude; the M/L gradient of round 8 is unchanged). lambda is tuned on the first mock
   so that mu_2D recovers tau = 0.0416:
     cal  10 mocks, background noise tau_base = 0.0225 (main family);
     max   6 mocks, tau_base = 0.001 (all the correlated noise comes from the systematics).
   Same fits as rounds 8 and 9 (mu_2D by Laplace, gNFW by nested sampling with 150 live points, reweighted to the
   tau of mu_2D). The observed Deltas are those of round 8.
C. Radial cut on the 53 clean galaxies at the (sigma, tau) of mu_2D, r < 2 R_d and r > 2 R_d:
     map  both models fitted to the whole curve, -2 ln L of each zone with its block of the covariance;
     evi  each zone fitted on its own (gNFW nested, mu_2D Laplace, a0 fixed);
     signed residual (V_obs - V_model) / V_model at the maximum. The map metric is also computed on the cal mocks.

Usage: python scripts/31_tour10_recalibre_coupe_v44.py   (about 1.5 h on 2 cores; writes results/tour10_recalibre_coupe_v44.json)
A cache outside the repository (../tour10_cache_v44.json) lets an interrupted run resume.
"""
import copy
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour10_recalibre_coupe_v44.json")
IN8 = os.path.join(BASE, "results", "tour8_calibration_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S29 = _module("s29_tour9", "29_tour9_systematiques_dc14_v44.py")
S28, S27, S23, T22, T19, E11 = S29.S28, S29.S27, S29.S23, S29.T22, S29.S28.T19, S29.E11
SPECS, SEED, r6 = S28.SPECS, S28.SEED, S28.r6
S28.CACHE = os.path.join(os.path.dirname(BASE), "tour10_cache_v44.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    R10 = yaml.safe_load(_f)["round10"]
N_FAM = {"cal": 10, "max": 6}
TAU_BASE = {"cal": R10["tau_base_main"], "max": R10["tau_base_max"]}
SEED_FAM = {"cal": 100000, "max": 120000}
ZONES = ("inner", "outer")
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


# ======================================================================= mocks
def make_scaled(theta, hyp, rep, tau_base, lam, seed0, info=None):
    """make_strong of round 9 with its systematics multiplied by lam (same draws in the same order)."""
    spec = SPECS["mu2D_full"]
    out = []
    for i, gx in enumerate(S28.DATA):
        th = np.array(theta[gx.name])
        rng = np.random.default_rng(SEED + seed0 + 1000 * rep + i)
        gml = float(np.clip(rng.normal(-0.04, 0.03), -0.12, 0.04))
        t = copy.copy(gx)
        t.vd = gx.vd * np.sqrt(10 ** (gml * (gx.r / gx.rd - 1.5)))
        conv = S28._frame(gx, th)
        r, rd = gx.r, gx.rd
        v0 = np.sqrt(t.gmod(th, spec, hyp["a0"]) * r * E11.KPC / 1e6 * conv)
        vmax = float(v0.max())
        v = v0.copy()
        d = {"ml_gradient": gml}
        if vmax < 80:
            sr = rng.uniform(6.0, 10.0)
            v = np.sqrt(np.maximum(v ** 2 - lam * 2 * sr ** 2 * (r / rd) * np.exp(1 - r / rd), (0.3 * v0) ** 2))
            d["sigma_r"] = sr
        dimax = lam * rng.uniform(5.0, 8.0) * (1 if rng.random() < 0.5 else -1)
        rl = float(r.max())
        di = np.where((r > 2 * rd) & (rl > 2 * rd), dimax * (r - 2 * rd) / max(rl - 2 * rd, 1e-9), 0.0)
        inc_t = np.clip(gx.inc + di, 10.0, 89.0)
        v = v * np.sin(np.radians(inc_t)) / math.sin(math.radians(gx.inc))
        rb = lam * rng.uniform(0.3, 0.7) * rd
        x = np.linspace(-(rl + 4 * rb), rl + 4 * rb, 4001)
        vx = np.sign(x) * np.interp(np.abs(x), np.concatenate([[0.0], r]), np.concatenate([[0.0], v]))
        k = np.exp(-0.5 * ((x[None, :] - r[:, None]) / rb) ** 2)
        v = (k * vx[None, :]).sum(1) / k.sum(1)
        rp = rng.uniform(0.5, 1.5) * rd
        phi = rng.uniform(0.0, math.pi)
        amed = 2 * max(4.5, 0.05 * vmax)
        amp = lam * min(10 ** rng.normal(math.log10(amed), 0.25), 50.0, 0.5 * vmax)
        v = v + math.cos(2 * phi) * amp * (r / rp) * np.exp(1 - r / rp)
        v = np.maximum(v, 0.3 * v0)
        lg = np.log10(v ** 2 * 1e6 / (r * E11.KPC) / conv)
        lg = lg + T22.chol(gx, hyp["sig"], tau_base)[0] @ rng.standard_normal(len(lg))
        gx._conv = conv
        out.append(S28._finish(gx, lg))
        del gx._conv
        if info is not None:
            info[gx.name] = d | {"warp_deg": dimax, "beam_over_rd": rb / rd, "nc_kms": amp * math.cos(2 * phi)}
    return out


# ======================================================================= radial cut
def zone_mask(gx, zone):
    return gx.r < 2 * gx.rd if zone == "inner" else gx.r >= 2 * gx.rd


def zone_copy(gx, zone):
    """Galaxy restricted to one zone; the correlation length of the whole curve is kept."""
    k = zone_mask(gx, zone)
    m = copy.copy(gx)
    for a in ("r", "v", "vg", "vd", "vb", "sm"):
        setattr(m, a, getattr(gx, a)[k])
    m.g = dict(gx.g, Rd=max(gx.g["Rd"], 0.05 * float(gx.r.max())))
    m._su, m._ssign, m._scache = None, 0.0, None
    return m


def zone_map(gx, hyp):
    """-2 ln L of each zone and signed residuals, both models at their maximum on the whole curve."""
    ch = T22.chol(gx, hyp["sig"], hyp["tau"])
    out = {}
    for tag, key in (("mu2D", "mu2D_full"), ("gNFW", "gNFW_bulge")):
        a0 = hyp["a0"] if tag == "mu2D" else None
        th, _ = T22.fit(gx, SPECS[key], a0, ch)
        d = gx.resid4(th, SPECS[key], a0)
        o = {"m2lnL_all": float(T19.corr_data(d, ch))}
        for z in ZONES:
            k = zone_mask(gx, z)
            if k.any():
                zc = zone_copy(gx, z)
                o[f"m2lnL_{z}"] = float(T19.corr_data(d[k], T22.chol(zc, hyp["sig"], hyp["tau"])))
                o[f"dv_{z}"] = float(np.mean(10 ** (d[k] / 2) - 1))
                o[f"n_{z}"] = int(k.sum())
        out[tag] = o
    return out


# ======================================================================= jobs
def _job(job):
    t = time.time()
    if job[0] == "tune":
        _, fam, theta, hyp = job
        f = {}
        lam = 0.33
        for it in range(5):
            T22.GALS = make_scaled(theta, hyp, 0, TAU_BASE[fam], lam, SEED_FAM[fam])
            f[lam] = T22.run_spec("mu2D_full", None)["hyp"]["tau"]
            log(f"tune {fam}: lambda {lam:.4f} -> tau {f[lam]:.4f}")
            if abs(f[lam] - hyp["tau"]) < 0.0007:
                break
            xs = sorted(f, key=lambda x: abs(f[x] - hyp["tau"]))
            if len(xs) == 1:
                lam = lam * hyp["tau"] / f[lam]
            else:
                a, b = xs[0], xs[1]
                lam = a + (hyp["tau"] - f[a]) * (b - a) / (f[b] - f[a])
            lam = float(np.clip(lam, 0.02, 1.5))
        best = min(f, key=lambda x: abs(f[x] - hyp["tau"]))
        return "tune", fam, {"lambda": best, "tau_base": TAU_BASE[fam], "history": [[a, b] for a, b in f.items()]}
    if job[0] == "zmap":
        _, tag, fam, rep, hyp, clean = job
        r = {gx.name: zone_map(gx, hyp) for gx in S28._gals(fam, rep) if gx.name in clean}
        log(f"radial cut (map) {tag} ({time.time() - t:.0f} s)")
        return "zmap", tag, r
    if job[0] == "zevi":
        _, i, zone, hyp, seed = job
        gz = zone_copy(S28.DATA[i], zone)
        g = S28.nested8(gz, hyp, hyp, seed)
        th, f = T22.fit(gz, SPECS["mu2D_full"], hyp["a0"], T22.chol(gz, hyp["sig"], hyp["tau"]))
        return "zevi", f"{zone}|{gz.name}", {"gNFW": g["m2lnZ"], "mu2D": float(T22.laplace(f, th, gz, SPECS["mu2D_full"])[0]),
                                             "hit_maxcall": g["hit_maxcall"], "n": len(gz.r)}
    return S28._job(job)


def _pool(cache, jobs, ctx):
    if not jobs:
        return
    n = 0
    with ctx.Pool(2) as pool:
        for kind, tag, r in pool.imap_unordered(_job, jobs):
            cache[kind][tag] = r
            n += 1
            if kind not in ("nest", "zevi") or n % 20 == 0:
                S28._save(cache)
            if n % 100 == 0:
                log(f"  {n} / {len(jobs)}")
    S28._save(cache)


def run():
    from multiprocessing import get_context
    ctx = get_context("fork")
    prev = json.load(open(S28.IN5, encoding="utf-8"))
    c7 = json.load(open(S28.CACHE7, encoding="utf-8"))
    cache = {k: {} for k in ("fit", "tune", "lapmu", "nest", "zmap", "zevi")}
    if os.path.exists(S28.CACHE):
        cache = json.load(open(S28.CACHE, encoding="utf-8"))
    S28.DATA = S27.galaxies()
    S27.DATA = S28.DATA
    T22.GALS = S28.DATA
    names = [gx.name for gx in S28.DATA]
    err = S27.T18.read_errors()
    clean = [n for n in names if n not in S23.EXTREME and err[n]["inc"] < 80]
    m = prev["models"]["mu2D_full"]
    hyp_mu = {"sig": m["sigma"], "tau": m["tau"], "a0": m["a0"]}
    S28.TAU_TARGET = hyp_mu["tau"]
    th_mu = {n: v["theta"] for n, v in c7["maps"]["mu2D_truth"].items()}
    # lambda = 1 with the seeds of round 9 must give back the mocks of round 9
    a, b = make_scaled(th_mu, hyp_mu, 0, 0.03, 1.0, 70000), S29.make_strong(th_mu, hyp_mu, 0, 0.03)
    same = max(float(np.max(np.abs(x.v / y.v - 1))) for x, y in zip(a, b))
    log(f"lambda = 1 against round 9: largest relative difference {same:.1e}")
    _pool(cache, [("tune", fam, th_mu, hyp_mu) for fam in N_FAM if fam not in cache["tune"]], ctx)
    for fam, nrep in N_FAM.items():
        for rep in range(nrep):
            S28.MOCKS[(fam, rep)] = make_scaled(th_mu, hyp_mu, rep, TAU_BASE[fam], cache["tune"][fam]["lambda"], SEED_FAM[fam])
    jobs = [("fit", f"{fam}{rep}_{a}", fam, rep, k, None) for fam in N_FAM for rep in range(N_FAM[fam])
            for a, k in (("mu2D", "mu2D_full"), ("gNFW", "gNFW_bulge"))]
    jobs = [j for j in jobs if j[1] not in cache["fit"]]
    log(f"stage A: {len(jobs)} fits")
    _pool(cache, jobs, ctx)
    jobs = [("zmap", "data", "data", None, hyp_mu, clean)] if "data" not in cache["zmap"] else []
    jobs += [("zmap", f"cal{rep}", "cal", rep, cache["fit"][f"cal{rep}_mu2D"]["hyp"], clean) for rep in range(N_FAM["cal"])
             if f"cal{rep}" not in cache["zmap"]]
    for i, gx in enumerate(S28.DATA):
        if gx.name in clean:
            for q, z in enumerate(ZONES):
                if zone_mask(gx, z).any() and f"{z}|{gx.name}" not in cache["zevi"]:
                    jobs.append(("zevi", i, z, hyp_mu, SEED + 140000 + 2 * i + q))
    for k, fam in enumerate(N_FAM):
        for rep in range(N_FAM[fam]):
            hm, hg = cache["fit"][f"{fam}{rep}_mu2D"]["hyp"], cache["fit"][f"{fam}{rep}_gNFW"]["hyp"]
            jobs += [("nest", f"{fam}{rep}", fam, rep, i, hg, hm, SEED + 150000 + 1000 * (10 * k + rep) + i)
                     for i in range(len(names)) if f"{fam}{rep}|{names[i]}" not in cache["nest"]]
    log(f"stage B: {len(jobs)} jobs")
    _pool(cache, jobs, ctx)
    return analyse(cache, names, clean, hyp_mu, same)


# ======================================================================= analysis
def bounds(x):
    mu, sd = float(np.mean(x)), float(np.std(x, ddof=1))
    return {"mean": r6(mu), "sd": r6(sd), "p5_normal": r6(mu - 1.645 * sd), "p95_normal": r6(mu + 1.645 * sd),
            "p5_student": r6(mu - 1.833 * sd) if len(x) == 10 else None, "min": r6(min(x)), "max": r6(max(x)), "values": [r6(v) for v in x]}


def analyse(cache, names, clean, hyp_mu, same):
    subsets = {"all": names, "clean_53": clean}
    obs = json.load(open(IN8, encoding="utf-8"))["observed"]
    tau_g = json.load(open(S28.IN6, encoding="utf-8"))["hyperparameters"]["gNFW_bulge"]["tau"]
    r_obs = tau_g / hyp_mu["tau"]
    fams = {}
    for fam, nrep in N_FAM.items():
        d = {(s, t): [] for s in subsets for t in ("own", "mu")}
        tm, tg = [], []
        for rep in range(nrep):
            zm = cache["fit"][f"{fam}{rep}_mu2D"]["per"]
            g = {n: cache["nest"][f"{fam}{rep}|{n}"] for n in names}
            for s, sub in subsets.items():
                d[(s, "own")].append(sum(g[n]["m2lnZ"] - zm[n] for n in sub))
                d[(s, "mu")].append(sum(g[n]["m2lnZ_alt"] - zm[n] for n in sub))
            tm.append(cache["fit"][f"{fam}{rep}_mu2D"]["hyp"]["tau"])
            tg.append(cache["fit"][f"{fam}{rep}_gNFW"]["hyp"]["tau"])
        o = {"lambda": r6(cache["tune"][fam]["lambda"]), "tau_base": TAU_BASE[fam], "tune_history": cache["tune"][fam]["history"],
             "tau_mu2D": bounds(tm), "tau_gNFW": bounds(tg), "r_tau": bounds([a / b for a, b in zip(tg, tm)]), "delta": {}}
        for (s, t), x in d.items():
            b = bounds(x)
            b["obs"] = obs[s][f"gNFW_{t}"]
            b["z_sys"] = r6((b["obs"] - np.mean(x)) / np.std(x, ddof=1))
            o["delta"][f"{s}_{t}"] = b
        lo, hi = R10["tau_window"]
        o["admissible"] = bool(lo <= np.mean(tm) <= hi)
        o["r_tau_obs_below_p5"] = bool(r_obs < o["r_tau"]["p5_normal"])
        fams[fam] = o
    # radial cut
    zm = cache["zmap"]["data"]
    cut = {"map": {}, "evidence": {}, "signed_residual": {}, "n_points": {}}
    rng = np.random.default_rng(SEED + 1010)
    for z in ZONES:
        sub = [n for n in clean if f"m2lnL_{z}" in zm[n]["mu2D"]]
        cut["map"][z] = S23.summary(np.array([zm[n]["gNFW"][f"m2lnL_{z}"] - zm[n]["mu2D"][f"m2lnL_{z}"] for n in sub]))
        cut["evidence"][z] = S23.summary(np.array([cache["zevi"][f"{z}|{n}"]["gNFW"] - cache["zevi"][f"{z}|{n}"]["mu2D"] for n in sub]))
        cut["n_points"][z] = {"points": int(sum(zm[n]["mu2D"][f"n_{z}"] for n in sub)), "galaxies": len(sub)}
        cut["signed_residual"][z] = {}
        for m in ("mu2D", "gNFW"):
            x = np.array([zm[n][m][f"dv_{z}"] for n in sub])
            bt = x[rng.integers(0, len(x), (10000, len(x)))].mean(1)
            cut["signed_residual"][z][m] = {"mean_percent": r6(100 * x.mean()), "median_percent": r6(100 * np.median(x)),
                                            "boot_95_percent": [r6(100 * np.percentile(bt, q)) for q in (2.5, 97.5)],
                                            "n_negative": int((x < 0).sum())}
    cut["map"]["whole_curve"] = S23.summary(np.array([zm[n]["gNFW"]["m2lnL_all"] - zm[n]["mu2D"]["m2lnL_all"] for n in clean]))
    cut["map_on_cal_mocks"] = {
        z: bounds([sum(cache["zmap"][f"cal{r}"][n]["gNFW"][f"m2lnL_{z}"] - cache["zmap"][f"cal{r}"][n]["mu2D"][f"m2lnL_{z}"]
                       for n in clean if f"m2lnL_{z}" in cache["zmap"][f"cal{r}"][n]["mu2D"]) for r in range(N_FAM["cal"])]) for z in ZONES}
    cut["signed_residual_mu2D_on_cal_mocks_percent"] = {
        z: bounds([100 * float(np.mean([v["mu2D"][f"dv_{z}"] for v in cache["zmap"][f"cal{r}"].values() if f"dv_{z}" in v["mu2D"]]))
                   for r in range(N_FAM["cal"])]) for z in ZONES}
    C, M = fams["cal"]["delta"], fams["max"]["delta"]
    mean = lambda k: C[k]["mean"]
    verdicts = {"U1_lambda_0.25_0.45": bool(0.25 <= fams["cal"]["lambda"] <= 0.45), "U2_cal_62_own_+60_+180": bool(60 <= mean("all_own") <= 180),
                "U3_z_53_mu_at_most_-3": bool(C["clean_53_mu"]["z_sys"] <= -3), "U4_r_tau_obs_below_p5": fams["cal"]["r_tau_obs_below_p5"],
                "U7_map_outer_below_-30": bool(cut["map"]["outer"]["delta"] < -30), "U8_evidence_outer_above_0": bool(cut["evidence"]["outer"]["delta"] > 0)}
    gem = {"62_own_+10_+170": bool(10 <= mean("all_own") <= 170), "53_mu_+35_+185": bool(35 <= mean("clean_53_mu") <= 185),
           "r_tau_0.78_0.98": bool(0.78 <= fams["cal"]["r_tau"]["mean"] <= 0.98),
           "map_inner_-95_-5": bool(-95 <= cut["map"]["inner"]["delta"] <= -5), "map_outer_-45_+35": bool(-45 <= cut["map"]["outer"]["delta"] <= 35),
           "evidence_inner_-80_+30": bool(-80 <= cut["evidence"]["inner"]["delta"] <= 30),
           "evidence_outer_0_+120": bool(0 <= cut["evidence"]["outer"]["delta"] <= 120)}
    z3 = lambda D: all(D[k]["z_sys"] <= -3 for k in ("all_own", "all_mu", "clean_53_mu"))
    conditions = {
        "gemini_up": bool(fams["cal"]["admissible"] and z3(C) and fams["cal"]["r_tau_obs_below_p5"]),
        "gemini_down_mock": bool(fams["cal"]["admissible"] and abs(C["all_own"]["z_sys"]) <= 1.5 and abs(C["clean_53_mu"]["z_sys"]) <= 1.5
                                 and not fams["cal"]["r_tau_obs_below_p5"]),
        "gemini_down_radial_half": bool(cut["evidence"]["outer"]["delta"] >= 0),
        "mine_up": bool(all(f["admissible"] for f in fams.values()) and z3(C) and z3(M) and fams["cal"]["r_tau_obs_below_p5"]),
        "mine_down": bool(any(f["admissible"] and abs(f["delta"]["all_own"]["z_sys"]) <= 1 for f in fams.values()))}
    checks = {"lambda_1_against_round9_max_rel_diff": same, "n_nested": len(cache["nest"]), "n_zone_nested": len(cache["zevi"]),
              "any_hit_maxcall": bool(any(v["hit_maxcall"] for v in cache["nest"].values()) or any(v["hit_maxcall"] for v in cache["zevi"].values())),
              "ess_min": r6(min(v["ess_alt"] for v in cache["nest"].values()))}
    return {"n_mocks": N_FAM, "r_tau_obs": r6(r_obs), "families": fams, "radial_cut_53": cut, "checks": checks, "verdicts": verdicts,
            "gemini": gem, "rule_conditions": conditions}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, default=S27._jsonable)
    print(json.dumps({k: out[k] for k in ("r_tau_obs", "checks", "verdicts", "gemini", "rule_conditions")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
