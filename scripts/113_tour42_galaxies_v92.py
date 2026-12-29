#!/usr/bin/env python3
"""Round 42 (note V92), parts B and C: the James Webb control galaxy, and which dwarf galaxy could settle the question.

Usage: python3 scripts/113_tour42_galaxies_v92.py checks | python3 scripts/113_tour42_galaxies_v92.py   (about 1 min)
"""
import csv, importlib.util, json, math, os, sys
import numpy as np, yaml
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))
D = Q["round42"]; F = D["forecast"]
_s = importlib.util.spec_from_file_location("t110", os.path.join(ROOT, "scripts", "110_tour41_naines_v91.py"))
N = importlib.util.module_from_spec(_s); _s.loader.exec_module(N)
CASES = ("published", "cusp", "core")


def dwarfs():
    rows = [l for l in open(os.path.join(ROOT, "data/literature/lvdb_mw_faint_dwarfs_v1.1.3.csv")) if not l.startswith("#")]
    fl = lambda x: float(x) if x not in ("", None) else None
    out = {}
    for r in csv.DictReader(rows):
        d = {k: fl(r[k]) for k in r if k not in ("key", "name", "host", "ref_vlos", "ref_structure")}
        d["name"] = r["name"]; d["key"] = r["key"]
        out[r["key"]] = d
    return out


_H = {}
def halo_factor(rproj, case):
    """true merit factor over the published one ; depends only on the size of the galaxy over the halo scale"""
    if case == "published":
        return 1.0
    k = (round(rproj, 2), case)
    if k not in _H:
        _H[k] = N.halo_merit(3.4, rproj, F["halo_scale_pc"], case, n=20000) / float(N.merit(3.4, rproj)[1])
    return _H[k]


def galaxy(d, case, sigma=None):
    s = sigma or d["vlos_sigma"]; R = d["rhalf_sph_physical"]; m = 10 ** d["mass_stellar"]
    rho, eta = N.merit(s, R, m)
    es = 0.5 * ((d["vlos_sigma_em"] or 0) + (d["vlos_sigma_ep"] or 0)) / s
    er = 0.5 * ((d["rhalf_sph_physical_em"] or 0) + (d["rhalf_sph_physical_ep"] or 0)) / R
    return {"eta": float(eta) * halo_factor(R, case), "density": float(rho), "error_ln": math.sqrt(es**2 + (2 * er)**2 + F["halo_scatter_ln"]**2), "stars": min(F["stars_per_msun"] * m, F["max_stars"])}


# ---- expected significance ---------------------------------------------------------------------------------------------
MM = np.geomspace(*F["mass_range_msun"], 400); LM = np.log(MM); WM = np.gradient(LM) * MM
NUM = N.NU(MM)


def law(lo, hi, x):
    mb = D["control"]["break_msun"]
    p = np.where(MM < mb, (MM / mb)**lo, (MM / mb)**hi) * np.exp(-np.clip(x * NUM, 0, 600))
    return p * WM / np.sum(p * WM)


def expected(stars, eta, err, prior, f_true=0.0, f_model=1.0):
    """expected chi2 difference (Asimov) of a model with f_model when f_true holds ; slopes and merit factor left free inside their priors"""
    (a, sa), (b, sb) = prior
    t = law(a, b, f_true * eta)
    def c(p):
        q = law(p[0], p[1], f_model * eta * math.exp(p[2]))
        return 2 * stars * float(np.sum(t * (np.log(t) - np.log(np.maximum(q, 1e-300))))) + ((p[0] - a) / sa)**2 + ((p[1] - b) / sb)**2 + ((p[2] / err)**2 if err > 0 else 1e12 * p[2]**2)
    best = min((minimize(c, x0, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-5, "maxiter": 4000}) for x0 in ([a, b, 0.0], [a + 0.3, b + 0.5, -0.1], [a - 0.3, b - 0.5, 0.1])), key=lambda r: r.fun)
    return max(float(best.fun), 0.0)


def prior(which):
    if which == "flat":
        c = D["control"]; return (c["low"][0], 3.0), (c["high"][0], 3.0)
    if which == "hubble":
        c = D["hubble_control"]; return tuple(c["low"]), tuple(c["high"])
    c = D["control"]; s = F["scatter_slopes"]
    return (c["low"][0], math.hypot(c["low"][1], s)), (c["high"][0], math.hypot(c["high"][1], s))


# ---- part B: common birth slope with the James Webb control -----------------------------------------------------------------
def joint(case, with_control=True, boost=1.0):
    """marginal likelihood of f with one birth slope for all galaxies, one offset per team and a free natural scatter"""
    g = [d for d in N.slopes_data(True) if d["name"] != "bootes_1"]
    c = D["control"]
    S = N.D["slopes"]
    rng = {"gennaro2018": S["gennaro2018"]["range_msun"], "filion2024": S["filion2024"]["range_msun"], "jwst": c["range_msun"]}
    if with_control:
        eta = [d for d in N.slopes_data(True) if d["name"] == "bootes_1"][0]
        g.append({"name": "bootes_1", "set": "jwst", "slope": c["single_slope"][0], "em": c["single_slope"][1], "ep": c["single_slope"][1], "eta": eta["eta"], "elog": eta["elog"]})
    R = {k: v["rhalf_sph_physical"] for k, v in dwarfs().items()}
    for s in rng:
        if s not in N.MG:
            N.MG[s] = N.shift_table(rng[s])
    FF = np.concatenate([np.linspace(0, 2, 21), np.linspace(2.5, 20, 36)])
    ag, off = np.linspace(-3.4, 0.4, 153), np.linspace(-0.6, 0.6, 25)
    sc = np.linspace(0.0, 1.0, 21); po = np.exp(-0.5 * (off / D["offsets_between_teams"])**2); po /= po.sum()
    zq = np.array([-1.645, -1.036, -0.674, -0.385, -0.126, 0.126, 0.385, 0.674, 1.036, 1.645])
    L = np.zeros(len(FF))
    for k, f in enumerate(FF):
        tot = np.ones((len(sc), len(ag)))
        for s in rng:
            mem = [d for d in g if d["set"] == s]
            if not mem:
                continue
            A0, X, tab = N.MG[s]
            birth = ag[:, None] + off[None, :]
            P = np.ones((len(sc),) + birth.shape)
            for d in mem:
                h = halo_factor(R[d["name"]], case); acc = np.zeros_like(P)
                for z in zq:
                    x = f * boost * h * d["eta"] * math.exp(z * d["elog"])
                    mod = np.interp(birth, A0, [np.interp(x, X, row) for row in tab])
                    e = np.where(mod > d["slope"], d["ep"], d["em"])
                    S2 = np.sqrt(e[None]**2 + sc[:, None, None]**2)
                    acc += np.exp(-0.5 * ((mod[None] - d["slope"]) / S2)**2) / S2 / len(zq)
                P *= acc
            tot *= P @ po
        L[k] = tot.mean()
    chi = -2 * np.log(L / L.max()); i1 = int(np.argmin(np.abs(FF - 1))); j = int(np.argmax(L))
    up = [a for a, x in zip(FF[j:], chi[j:]) if x > 2.71]
    return {"galaxies": len(g), "best_f": float(FF[j]), "chi2_f1": float(chi[i1]), "limit_95": float(up[0]) if up else None}


def checks():
    out = {}
    p = prior("webb")
    out["no_black_holes_no_signal"] = expected(1000, 0.0, 0.2, p)
    a, b = expected(500, 0.5, 0.0, ((-1.31, 1e-4), (-1.99, 1e-4))), expected(2000, 0.5, 0.0, ((-1.31, 1e-4), (-1.99, 1e-4)))
    out["grows_as_number_of_stars"] = {"ratio": b / a, "expected": 4.0}
    rng = np.random.default_rng(2)                                            # Asimov value against simulated counts, slopes fixed
    t, q = law(-1.31, -1.99, 0.0), law(-1.31, -1.99, 0.5)
    s = [2 * float(np.sum(rng.multinomial(500, t) * np.log(t / q))) for _ in range(4000)]
    out["against_simulated_counts"] = {"mean": float(np.mean(s)), "asimov": a}
    d = dwarfs()
    out["dwarfs"] = {"n": len(d), "measured_within_100_kpc": len([1 for x in d.values() if x["vlos_sigma"] and x["distance"] < F["max_distance_kpc"]])}
    out["cusp_factor_of_triangulum"] = halo_factor(d["triangulum_2"]["rhalf_sph_physical"], "cusp")
    return out


def main():
    out = {"part_b": {}, "calibration": {}, "part_c": {}}
    for c in CASES:
        out["part_b"][c] = joint(c)
    out["part_b"]["published_without_control"] = joint("published", False)
    # calibration on the published analysis
    T, H = Q["round41"]["triangulum"]["published"], prior("hubble")
    et, es = T["merit"], 0.39                                                # published merit factor of Segue 1 (arXiv:2207.07412)
    pub = F["published"]
    raw = {"triangulum_hubble_prior": math.sqrt(expected(pub["triangulum_2"]["stars"], et, 0.0, H)), "segue_hubble_prior": math.sqrt(expected(pub["segue_1"]["stars"], es, 0.0, H)),
           "triangulum_flat_prior_f_1.2": math.sqrt(expected(pub["triangulum_2"]["stars"], et, 0.0, prior("flat"), f_model=1.2))}
    k = pub["triangulum_2"]["sigmas"] / raw["triangulum_hubble_prior"]
    out["calibration"] = {**raw, "factor": k, "segue_calibrated": k * raw["segue_hubble_prior"], "triangulum_flat_calibrated": k * raw["triangulum_flat_prior_f_1.2"]}
    W = prior("webb"); d = dwarfs()
    for c in CASES:
        lst, ul = [], []
        for x in d.values():
            if x["distance"] is None or x["distance"] > F["max_distance_kpc"] or not x["rhalf_sph_physical"]:
                continue
            if x["vlos_sigma"]:
                g = galaxy(x, c)
            elif x["vlos_sigma_ul"]:
                g = galaxy(x, c, x["vlos_sigma_ul"])
            else:
                continue
            g["sigmas"] = k * math.sqrt(expected(g["stars"], g["eta"], g["error_ln"], W)) if g["eta"] > 0 else 0.0
            g["sigmas_if_true"] = k * math.sqrt(expected(g["stars"], g["eta"], g["error_ln"], W, 1.0, 0.0)) if g["eta"] > 0 else 0.0
            g.update(name=x["name"], key=x["key"], distance=x["distance"])
            (lst if x["vlos_sigma"] else ul).append(g)
        lst.sort(key=lambda g: -g["sigmas"]); ul.sort(key=lambda g: -g["sigmas"])
        q = lambda L, key="sigmas": math.sqrt(sum(g[key]**2 for g in L))
        out["part_c"][c] = {"measured": lst, "limits_only": ul, "total_measured": q(lst), "total_measured_if_true": q(lst, "sigmas_if_true"), "total_with_limits": q(lst + ul)}
    t = out["part_c"]["cusp"]["total_measured"]
    out["verdict"] = "decidable" if t >= 5 else ("hint only" if t >= 3 else "insufficient")
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour42_galaxies_checks_v92.json" if ck else "tour42_galaxies_v92.json"), "w"), indent=1)
    if ck:
        print(json.dumps(res, indent=1))
    else:
        print(json.dumps({"part_b": res["part_b"], "calibration": res["calibration"], "verdict": res["verdict"]}, indent=1))
        for c in CASES:
            p = res["part_c"][c]; print(c, {k: round(v, 2) for k, v in p.items() if k.startswith("total")})
            for g in p["measured"][:9] + p["limits_only"][:4]:
                print("   ", g["name"], round(g["eta"], 3), round(g["error_ln"], 2), int(g["stars"]), round(g["sigmas"], 2), round(g["sigmas_if_true"], 2))
