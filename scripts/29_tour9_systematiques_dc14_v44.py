#!/usr/bin/env python3
"""
29_tour9_systematiques_dc14_v44.py
----------------------------------
Note V59, round 9, part A. Protocol and predictions Q1-Q8 committed before this script was written
(docs/NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md, section 18, commit 05b978b).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

Frame of round 8 (script 28 imported: same fits, 150 live points, reweighting to mu_2D's tau, Laplace for mu_2D
and SIDM of Yang). Two new families of mocks:
  strong  10 mocks: mu_2D truth with the M/L gradient of round 8, then pressure (V_max < 80 km/s), warp, beam
          smearing and doubled non-circular motions (forms of section 18); tau_base tuned on the first mock.
  dc14     6 mocks: DC14 truth at its maximum, noise of DC14 (round 5 sigma, tau).
The observed Deltas are those of round 8 (same data, same method).

Usage: python scripts/29_tour9_systematiques_dc14_v44.py   (about 1 h on 2 cores; writes results/tour9_systematiques_dc14_v44.json)
"""
import copy
import importlib.util
import json
import math
import os
import sys
import time

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour9_systematiques_dc14_v44.json")
IN8 = os.path.join(BASE, "results", "tour8_calibration_v44.json")
sys.path.insert(0, os.path.join(BASE, "scripts"))


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S28 = _module("s28_tour8", "28_tour8_calibration_v44.py")
S27, S23, T22, E11 = S28.S27, S28.S23, S28.T22, S28.E11
SPECS, SEED, r6 = S28.SPECS, S28.SEED, S28.r6
S28.CACHE = os.path.join(os.path.dirname(BASE), "tour9_cache_v44.json")
N_FAM = {"strong": 10, "dc14": 6}
T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f} s] {msg}", flush=True)


def make_strong(theta, hyp, rep, tau_base, info=None):
    spec = SPECS["mu2D_full"]
    out = []
    for i, gx in enumerate(S28.DATA):
        th = np.array(theta[gx.name])
        rng = np.random.default_rng(SEED + 70000 + 1000 * rep + i)
        gml = float(np.clip(rng.normal(-0.04, 0.03), -0.12, 0.04))
        t = copy.copy(gx)
        t.vd = gx.vd * np.sqrt(10 ** (gml * (gx.r / gx.rd - 1.5)))
        conv = S28._frame(gx, th)
        r, rd = gx.r, gx.rd
        v0 = np.sqrt(t.gmod(th, spec, hyp["a0"]) * r * E11.KPC / 1e6 * conv)
        vmax = float(v0.max())
        v = v0.copy()
        d = {"ml_gradient": gml}
        if vmax < 80:                                                    # pressure support residual
            sr = rng.uniform(6.0, 10.0)
            v = np.sqrt(np.maximum(v ** 2 - 2 * sr ** 2 * (r / rd) * np.exp(1 - r / rd), (0.3 * v0) ** 2))
            d["sigma_r"] = sr
        dimax = rng.uniform(5.0, 8.0) * (1 if rng.random() < 0.5 else -1)  # warp
        rl = float(r.max())
        di = np.where((r > 2 * rd) & (rl > 2 * rd), dimax * (r - 2 * rd) / max(rl - 2 * rd, 1e-9), 0.0)
        inc_t = np.clip(gx.inc + di, 10.0, 89.0)
        v = v * np.sin(np.radians(inc_t)) / math.sin(math.radians(gx.inc))
        rb = rng.uniform(0.3, 0.7) * rd                                  # beam smearing
        x = np.linspace(-(rl + 4 * rb), rl + 4 * rb, 4001)
        vx = np.sign(x) * np.interp(np.abs(x), np.concatenate([[0.0], r]), np.concatenate([[0.0], v]))
        k = np.exp(-0.5 * ((x[None, :] - r[:, None]) / rb) ** 2)
        v = (k * vx[None, :]).sum(1) / k.sum(1)
        rp = rng.uniform(0.5, 1.5) * rd                                  # doubled non-circular motions
        phi = rng.uniform(0.0, math.pi)
        amed = 2 * max(4.5, 0.05 * vmax)
        amp = min(10 ** rng.normal(math.log10(amed), 0.25), 50.0, 0.5 * vmax)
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


def make_dc14(theta, hyp, rep):
    spec = SPECS["DC14_bulge"]
    out = []
    for i, gx in enumerate(S28.DATA):
        th = np.array(theta[gx.name])
        lg = np.log10(gx.gmod(th, spec, None))
        rng = np.random.default_rng(SEED + 80000 + 1000 * rep + i)
        lg = lg + T22.chol(gx, hyp["sig"], hyp["tau"])[0] @ rng.standard_normal(len(lg))
        gx._conv = S28._frame(gx, th)
        out.append(S28._finish(gx, lg))
        del gx._conv
    return out


def _job(job):
    if job[0] == "tune":
        theta, hyp = job[1], job[2]
        tb, hist = 0.035, []
        for _ in range(2):
            T22.GALS = make_strong(theta, hyp, 0, tb)
            tr = T22.run_spec("mu2D_full", None)["hyp"]["tau"]
            hist.append({"tau_base": tb, "tau_recovered": tr})
            tb = math.sqrt(max(tb ** 2 + hyp["tau"] ** 2 - tr ** 2, 1e-6))
            log(f"tune: tau_base -> {tb:.4f} (recovered {tr:.4f})")
        return "tune", "tune", {"tau_base": tb, "history": hist}
    if job[0] == "dc14map":
        hyp = job[1]
        out = {}
        for gx in S28.DATA:
            th, f = T22.fit(gx, SPECS["DC14_bulge"], None, T22.chol(gx, hyp["sig"], hyp["tau"]))
            out[gx.name] = [float(v) for v in th]
        return "fit", "dc14_truth", out
    return S28._job(job)


def run():
    from multiprocessing import get_context
    ctx = get_context("fork")
    prev = json.load(open(S28.IN5, encoding="utf-8"))
    c7 = json.load(open(S28.CACHE7, encoding="utf-8"))
    cache = {"fit": {}, "tune": {}, "lapmu": {}, "nest": {}}
    if os.path.exists(S28.CACHE):
        cache = json.load(open(S28.CACHE, encoding="utf-8"))
    S28.DATA = S27.galaxies()
    S27.DATA = S28.DATA
    T22.GALS = S28.DATA
    names = [gx.name for gx in S28.DATA]
    m = prev["models"]["mu2D_full"]
    hyp_mu = {"sig": m["sigma"], "tau": m["tau"], "a0": m["a0"]}
    S28.TAU_TARGET = hyp_mu["tau"]
    hd = {"sig": prev["models"]["DC14_bulge"]["sigma"], "tau": prev["models"]["DC14_bulge"]["tau"], "a0": None}
    th_mu = {n: v["theta"] for n, v in c7["maps"]["mu2D_truth"].items()}
    jobs = [j for j in (("tune", th_mu, hyp_mu), ("dc14map", hd))
            if (j[0] == "tune" and "tune" not in cache["tune"]) or (j[0] == "dc14map" and "dc14_truth" not in cache["fit"])]
    with ctx.Pool(2) as pool:
        for kind, tag, r in pool.imap_unordered(_job, jobs):
            cache[kind][tag] = r
            S28._save(cache)
    tb = cache["tune"]["tune"]["tau_base"]
    for rep in range(N_FAM["strong"]):
        S28.MOCKS[("strong", rep)] = make_strong(th_mu, hyp_mu, rep, tb)
    for rep in range(N_FAM["dc14"]):
        S28.MOCKS[("dc14", rep)] = make_dc14(cache["fit"]["dc14_truth"], hd, rep)
    log(f"mocks built, tau_base {tb:.4f}")
    models = (("mu2D", "mu2D_full"), ("gNFW", "gNFW_bulge"), ("SIDMY", "SIDMY_bulge"))
    jobs = [("fit", f"{fam}{rep}_{a}", fam, rep, k, None) for fam in N_FAM for rep in range(N_FAM[fam]) for a, k in models]
    jobs = [j for j in jobs if j[1] not in cache["fit"]]
    log(f"stage A: {len(jobs)} fits")
    _pool(cache, jobs, ctx)
    jobs = []
    for k, fam in enumerate(N_FAM):
        for rep in range(N_FAM[fam]):
            hm, hg = cache["fit"][f"{fam}{rep}_mu2D"]["hyp"], cache["fit"][f"{fam}{rep}_gNFW"]["hyp"]
            jobs.append(("lapmu", f"{fam}{rep}", fam, rep, hm))
            jobs += [("nest", f"{fam}{rep}", fam, rep, i, hg, hm, SEED + 90000 + 1000 * (10 * k + rep) + i) for i in range(len(names))]
    jobs = [j for j in jobs if (j[1] not in cache["lapmu"] if j[0] == "lapmu" else f"{j[1]}|{names[j[4]]}" not in cache["nest"])]
    log(f"stage B: {len(jobs)} jobs")
    _pool(cache, jobs, ctx)
    info = {}
    make_strong(th_mu, hyp_mu, 0, tb, info)
    return analyse(cache, names, info)


def _pool(cache, jobs, ctx):
    if not jobs:
        return
    n = 0
    with ctx.Pool(2) as pool:
        for kind, tag, r in pool.imap_unordered(_job, jobs):
            cache[kind][tag] = r
            n += 1
            if kind != "nest" or n % 20 == 0:
                S28._save(cache)
            if n % 100 == 0:
                log(f"  {n} / {len(jobs)}")
    S28._save(cache)


def analyse(cache, names, info):
    err = S27.T18.read_errors()
    subsets = {"all": names, "clean_53": [n for n in names if n not in S23.EXTREME and err[n]["inc"] < 80]}
    r8 = json.load(open(IN8, encoding="utf-8"))
    obs = r8["observed"]
    nes, fit, lmu = cache["nest"], cache["fit"], cache["lapmu"]
    stats, taus = {}, {}
    for fam, nrep in N_FAM.items():
        vals = []
        for rep in range(nrep):
            t = f"{fam}{rep}"
            zm, zy = fit[f"{t}_mu2D"]["per"], fit[f"{t}_SIDMY"]["per"]
            g = {n: nes[f"{t}|{n}"] for n in names}
            vals.append({s: {"gNFW_own": sum(g[n]["m2lnZ"] - zm[n] for n in sub), "gNFW_mu": sum(g[n]["m2lnZ_alt"] - zm[n] for n in sub),
                             "SIDMY_own": sum(zy[n] - zm[n] for n in sub), "SIDMY_mu": sum(lmu[t][n] - zm[n] for n in sub)}
                         for s, sub in subsets.items()})
            taus.setdefault(fam, []).append({a: fit[f"{t}_{a}"]["hyp"]["tau"] for a in ("mu2D", "gNFW", "SIDMY")})
        stats[fam] = {}
        for s in subsets:
            stats[fam][s] = {}
            for q in ("gNFW_own", "gNFW_mu", "SIDMY_own", "SIDMY_mu"):
                x = np.array([v[s][q] for v in vals])
                mu, sd = float(x.mean()), float(x.std(ddof=1))
                o = obs[s][q]
                stats[fam][s][q] = {"values": [r6(v) for v in x], "mean": r6(mu), "sd": r6(sd), "p5": r6(mu - 1.645 * sd),
                                    "p95": r6(mu + 1.645 * sd), "ci95": [r6(mu - 1.96 * sd), r6(mu + 1.96 * sd)], "obs": r6(o),
                                    "z": r6((o - mu) / sd), "n_mocks_below_obs": int((x < o).sum())}
    tau_mean = {fam: {a: r6(float(np.mean([t[a] for t in v]))) for a in ("mu2D", "gNFW", "SIDMY")} for fam, v in taus.items()}
    St, D, H8 = stats["strong"], stats["dc14"], r8["calibration"]["halo"]
    z = {(s, t): St[s][f"gNFW_{t}"]["z"] for s in subsets for t in ("own", "mu")}
    verdicts = {"Q1_dc14_mean_62_-330_-150": bool(-330 <= D["all"]["gNFW_own"]["mean"] <= -150),
                "Q2_strong_mean_62_above_+100": bool(St["all"]["gNFW_own"]["mean"] > 100),
                "Q3_strong_mean_53_mu_above_+50": bool(St["clean_53"]["gNFW_mu"]["mean"] > 50),
                "Q4_z_62_own_at_most_-3": bool(z[("all", "own")] <= -3),
                "Q5_z_53_mu_at_most_-3": bool(z[("clean_53", "mu")] <= -3),
                "Q6_strong_tau_gNFW_at_least_mu2D": bool(tau_mean["strong"]["gNFW"] >= tau_mean["strong"]["mu2D"])}
    G = {("all", "own"): (-310, -410, -210), ("all", "mu"): (-280, -380, -180), ("clean_53", "own"): (-130, -210, -50),
         ("clean_53", "mu"): (-75, -145, -10)}
    Gs = {("all", "own"): (95, 10, 180), ("all", "mu"): (115, 20, 210), ("clean_53", "own"): (75, 10, 140), ("clean_53", "mu"): (90, 15, 165)}
    gem = {}
    for (s, t), (_, lo, hi) in G.items():
        gem[f"dc14_{s}_{t}_{lo}_{hi}"] = bool(lo <= D[s][f"gNFW_{t}"]["mean"] <= hi)
    for (s, t), (_, lo, hi) in Gs.items():
        gem[f"strong_{s}_{t}_{lo}_{hi}"] = bool(lo <= St[s][f"gNFW_{t}"]["mean"] <= hi)
    halo_ok = all(St[s][f"gNFW_{t}"]["obs"] <= max(D[s][f"gNFW_{t}"]["p95"], H8[s][f"gNFW_{t}"]["p95"]) for s in subsets for t in ("own", "mu"))
    strong_b = all(v <= -3 for v in z.values()) and halo_ok
    moderate = z[("all", "own")] <= -3 and z[("all", "mu")] <= -3 and -3 < z[("clean_53", "mu")] <= -1
    rescue = z[("all", "mu")] > -2 and z[("clean_53", "mu")] > -2 and all(D[s]["gNFW_mu"]["obs"] > D[s]["gNFW_mu"]["p95"] for s in subsets)
    gem["rule"] = ("particles 76 -> 82, hybrid 16 -> 10" if strong_b else "particles 76 -> 79, hybrid 16 -> 13" if moderate
                   else "particles 76 -> 73, hybrid 16 -> 19" if rescue else "no change (76 / 16)")
    mine = ("particle 78 -> 81, hybrid 12 -> 9" if all(v <= -3 for v in z.values())
            else "hybrid 12 -> 15, particle 78 -> 75" if z[("clean_53", "mu")] > -2 else "no change (78 / 12)")
    checks = {"tune": cache["tune"]["tune"], "strong0_tau_recovered_by_mu2D": r6(fit["strong0_mu2D"]["hyp"]["tau"]),
              "any_hit_maxcall": any(v["hit_maxcall"] for v in nes.values()), "n_nested": len(nes),
              "ess_min": r6(min(v["ess_alt"] for v in nes.values()))}
    return {"n_mocks": N_FAM, "observed_round8": obs, "calibration": stats, "z_sys_gNFW": {f"{s}_{t}": v for (s, t), v in z.items()},
            "tau_mean_per_family": tau_mean, "tau_data": {"mu2D": r6(json.load(open(S28.IN5))["models"]["mu2D_full"]["tau"]), "gNFW": r6(json.load(open(S28.IN6))["hyperparameters"]["gNFW_bulge"]["tau"]),
                         "SIDMY": r6(json.load(open(S28.IN7))["hyperparameters"]["SIDMY"]["tau"])},
            "checks": checks, "strong_mock0_draws": {n: {k: r6(v) for k, v in d.items()} for n, d in info.items()},
            "verdicts": verdicts, "gemini": gem, "update_mine": mine}


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, default=S27._jsonable)
    print(json.dumps({k: out[k] for k in ("z_sys_gNFW", "tau_mean_per_family", "checks", "verdicts", "gemini", "update_mine")}, indent=1))
    log(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
