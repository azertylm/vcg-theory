#!/usr/bin/env python3
"""Round 45 (note V95), part A: the test of round 44 with the dark matter of every faint dwarf redone by one recipe.

Usage: python3 scripts/122_tour45_facteurs_j_v95.py checks | python3 scripts/122_tour45_facteurs_j_v95.py   (about 1 min)
"""
import csv, importlib.util, json, math, os, sys
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round45"]["dwarfs"]
_s = importlib.util.spec_from_file_location("t118", os.path.join(ROOT, "scripts", "118_tour44_fermi_v94.py"))
F = importlib.util.module_from_spec(_s); _s.loader.exec_module(F)
X = np.linspace(-1.0, 1.5, 1251)                                             # log10 of the dispersion in km/s
ROMAN = {"I": "1", "II": "2", "III": "3", "IV": "4", "V": "5", "VI": "6"}
OTHER = {"Coma_Berenices": "coma_berenices_1", "Hercules": "hercules_1"}


def key(name):
    return OTHER.get(name) or "_".join(ROMAN.get(t, t.lower()) for t in name.split("_"))


def catalogue():
    rows = csv.DictReader(l for l in open(os.path.join(ROOT, "data/literature/lvdb_mw_faint_dwarfs_v1.1.3.csv")) if not l.startswith("#"))
    return {r["key"]: r for r in rows if float(r["M_V"]) > D["faint_limit_mv"] and (r["vlos_sigma"] or r["vlos_sigma_ul"])}


def likelihood(r):
    """of the true dispersion: two half Gaussians around a measurement, or a half Gaussian under a 95 percent upper limit"""
    s = 10**X
    if r["vlos_sigma"]:
        m, a, b = (float(r[k]) for k in ("vlos_sigma", "vlos_sigma_em", "vlos_sigma_ep"))
        return np.exp(-0.5 * ((s - m) / np.where(s < m, a, b)) ** 2)
    return np.exp(-0.5 * (s / (float(r["vlos_sigma_ul"]) / 1.96)) ** 2)


def population(like):
    """mean and scatter of one log-normal law for all the faint dwarfs, by maximum likelihood"""
    best = (-1e99, 0, 0)
    for mu in np.linspace(-0.3, 1.0, 66):
        for t in np.linspace(0.02, 0.6, 59):
            g = np.exp(-0.5 * ((X - mu) / t) ** 2) / np.sum(np.exp(-0.5 * ((X - mu) / t) ** 2))
            v = float(np.sum(np.log(like @ g)))
            if v > best[0]:
                best = (v, float(mu), float(t))
    return best[1], best[2]


def jfactor(logs, r):
    c = D["j_scaling"]
    return c["log10_J0"] + 4 * (logs - math.log10(c["sigma"])) - 2 * math.log10(float(r["distance"]) / c["distance_kpc"]) - math.log10(float(r["rhalf_sph_physical"]) / c["radius_pc"])


def redo(names, logj, shrink=True):
    cat = catalogue(); L = {k: likelihood(r) for k, r in cat.items()}
    mu, t = population(np.array(list(L.values())))
    g = np.exp(-0.5 * ((X - mu) / t) ** 2); new, rows = np.array(logj, float), {}
    for i, n in enumerate(names):
        k = key(str(n))
        if k not in cat:
            continue
        w = L[k] * (g if shrink else 1.0)
        m = float(np.sum(w * X) / np.sum(w)); sd = float(np.sqrt(np.sum(w * (X - m) ** 2) / np.sum(w)))
        if not shrink and cat[k]["vlos_sigma"]:
            m = math.log10(float(cat[k]["vlos_sigma"]))
        if not shrink and not cat[k]["vlos_sigma"]:
            continue                                                         # an upper limit alone gives no value without the population
        new[i] = jfactor(m, cat[k])
        rows[str(n)] = {"sigma_catalogue": cat[k]["vlos_sigma"] or "<" + cat[k]["vlos_sigma_ul"], "sigma_used": 10**m, "error_dex_on_J": 4 * sd, "old": float(logj[i]), "new": float(new[i])}
    return new, rows, {"mean_km_s": 10**mu, "scatter_dex": t, "dwarfs": len(cat)}


def test(d, new, n=50, ch="bb"):
    """the tables move with the change of dark matter ; then exactly the test of round 44"""
    T = F.shift(d[ch][:n].astype(float), new[:n] - d["logj"][:n]); t, m, k = F.peak(T)
    s, u = F.shuffled(T, new[:n], F.D["shuffles"]), F.duel(T)
    return {"TS": t, "mass_gev": 10 ** F.LM[m], "sigmav": 10 ** F.LS[k], "p_shuffle": s["p"], "S_over_C": u["S_over_C"], "own_TS": {str(d["names"][i]): float(T[i, m, k]) for i in np.argsort(-T[:, m, k])[:4]}}


def main():
    d = F.load(); out = {}
    new, rows, pop = redo(d["names"], d["logj"]); raw, rr, _ = redo(d["names"], d["logj"], shrink=False)
    two = d["logj"].copy(); i = [int(np.where(d["names"] == s)[0][0]) for s in D["suspects"]]; two[i] = new[i]
    out["population"], out["galaxies"] = pop, rows
    out["without_population"] = {s: rr[s] for s in D["suspects"]}
    sure = [r["new"] - r["old"] for r in rows.values() if r["error_dex_on_J"] < 0.5]
    out["offset_of_the_recipe"] = {"well_measured": len(sure), "median_dex": float(np.median(sure))}
    out["official"] = test(d, new)
    out["planned_controls"] = {"only_the_two_suspects": test(d, two), "without_population": test(d, raw), "benchmark": test(d, new, 42), "tau": test(d, new, ch="tau")}
    a, R = out["official"], D["rules"]
    out["verdict"] = "holds" if a["p_shuffle"] <= R["p_signal"] and a["S_over_C"] >= R["bayes_signal"] else "does not hold"
    w = D["earlier_willman_1"]; now = float(d["bb"][i[0]].max())
    out["willman_1_growth"] = {"TS_12_years": w["TS_bb"], "expected_now_if_steady": w["TS_bb"] * w["now_years"] / w["years"], "TS_now": now}
    return out


def checks():
    d = F.load(); rng = np.random.default_rng(2); out = {}
    r = {"distance": "28.0", "rhalf_sph_physical": "30.0"}
    out["carina_3_as_published"] = {"mine": jfactor(math.log10(5.6), r), "published": 19.70}
    true = rng.normal(0.5, 0.15, 60); s = 10**true; e = 0.2 * s; obs = np.maximum(s + e * rng.normal(size=60), 0.3)
    mu, t = population(np.array([likelihood({"vlos_sigma": str(o), "vlos_sigma_em": str(x), "vlos_sigma_ep": str(x), "vlos_sigma_ul": ""}) for o, x in zip(obs, e)]))
    out["population_recovered"] = {"mean": mu, "expected_mean": 0.5, "scatter": t, "expected_scatter": 0.15}
    out["unchanged_J_gives_round_44"] = test(d, d["logj"].copy())["TS"]
    out["names_not_in_catalogue"] = [str(n) for n in d["names"] if key(str(n)) not in catalogue()]
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour45_facteurs_j_checks_v95.json" if ck else "tour45_facteurs_j_v95.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
