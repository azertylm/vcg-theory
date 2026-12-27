#!/usr/bin/env python3
"""Note V77, tour 27 : contrôles ajoutés après coup, une fois le résultat du script 76 connu (section 57).

    python scripts/77_tour27_controles_v44.py    # environ 1 min
Sortie : results/tour27_controles_apres_coup_v44.json

1. Ce que mesure vraiment la règle de Gemini : k critique contre le rapport baryons / poussière.
2. Le tri par pression (epsilon constant) tient-il plus loin du centre ?
3. « Un et un ne font pas deux » : masse apparente de deux galaxies voisines contre deux galaxies isolées, et nombre de paires pour le voir en lentillage.
"""
import importlib.util
import json
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour27_controles_apres_coup_v44.json")
_s = importlib.util.spec_from_file_location("en76", os.path.join(BASE, "scripts", "76_tour27_energie_bulle_v44.py"))
E = importlib.util.module_from_spec(_s)
_s.loader.exec_module(E)
S, G, RR = E.S, E.G, E.RR
CLS = ("sparc", "elliptical", "cluster")


def meaning(O):
    """Baryon over dust mass at the test radius, against the critical k."""
    o, q = {}, []
    for c in CLS:
        f, g, k = [], [], []
        for x in (y for y in O if y["class"] == c):
            h, r = x["halo"], x["rtest"]
            gb, gd = float(np.interp(r, RR, x["g"])), G * h["m200"] * E.mnfw(r / h["rs"]) / E.mnfw(h["c"]) / r**2
            f.append(gb / gd)
            g.append((gb + gd) / E.A0)
            k.append(E.critical_k(x))
        f, k = np.array(f), np.array(k)
        q += list(k * f * f)
        o[c] = {"baryons_over_dust_median": float(np.median(f)), "total_field_over_a0_median": float(np.median(g)), "k_times_ratio_squared_median": float(np.median(k * f * f))}
    o["k_times_ratio_squared_p10_p90"] = np.percentile(q, (10, 90)).tolist()
    return o


def pressure_rule(O, eps):
    """Same threshold in pressure, read further out."""
    P = lambda x, r: float(E.pressure(x["halo"], np.array([r]))[0]) * E.EPS_SI  # noqa: E731
    g = {c: [x for x in O if x["class"] == c] for c in CLS}
    o = {"epsilon_J_m3": eps}
    for n, m in (("elliptical", (1, 2, 3, 5, 10)), ("cluster", (1, 2, 3, 5))):
        o[n + "_phi0_at_multiples_of_test_radius"] = {str(a): float(np.mean([P(x, a * x["rtest"]) > eps for x in g[n]])) for a in m}
    o["sparc_phi1_at_fraction_of_last_point"] = {str(a): float(np.mean([P(x, max(a * x["rtest"], x["rfirst"])) <= eps for x in g["sparc"]])) for a in (1, 0.5, 0.25, 0.1)}
    o["edge_of_phi0_core_in_clusters_over_r500"] = float(np.median([np.interp(-math.log(eps), -np.log(E.pressure(x["halo"], RR) * E.EPS_SI), RR) / (5 * x["rtest"]) for x in g["cluster"]]))
    return o


def local_rule(O):
    """Same rule read at the test radius only, so that the gas adopted far outside the clusters does not matter."""
    def k(x):
        i = int(np.argmin(np.abs(np.log(RR / x["rtest"]))))
        return float(E.pressure(x["halo"], RR[i:i + 1])[0] / (x["g"][i] ** 2 / (8 * math.pi * G)))
    c = {a: np.array([k(x) for x in O if x["class"] == a]) for a in CLS}
    two = E.best(c, (0, 2))
    return {"critical_k_median": {a: float(np.median(v)) for a, v in c.items()}, "three_classes": E.best(c), "sparc_vs_clusters": two, "three_classes_score_at_that_k": float(E.score(two["k"], c).mean()),
            "at_k_18": dict(zip(CLS, E.score(18.0, c).tolist()))}


def bubbles(O, k):
    """Bubble edges at the k that separates SPARC from clusters, for spirals and ellipticals of comparable mass, with Moster halos or halos by type."""
    out = {"k": k}
    for n, cls, kind in (("spirals", "sparc", "blue"), ("ellipticals", "elliptical", "red")):
        g = [x for x in O if x["class"] == cls and 10.3 < math.log10(x["mstar"]) < 11.5]
        t = [{**x, "halo": E.halo(10 ** float(S.m200(kind, np.array([math.log10(x["mstar"])]))[0]))} for x in g]
        out[n] = {"n": len(g), "edge_kpc_median": float(np.median([E.radius(x, k) for x in g])), "edge_kpc_median_halo_by_type": float(np.median([E.radius(x, k) for x in t]))}
    out["reference"] = E.energy_balance(E.reference(), k)
    return out


# --- two galaxies -------------------------------------------------------------------------------------------------------------------------

RP = np.geomspace(1, 3e4, 260)


def apparent(d, m, ge):
    """Apparent mass (baryons + phantom) in spheres centred between two galaxies: together, and as the sum of the two taken alone."""
    c = ((0, 0, -0.5 * d), (0, 0, 0.5 * d))
    b = np.where(RP > 0.5 * d, 2 * m, 0.0)
    nt = 1200
    pair = np.array([E.flux_mass(r, (m, m), c, ge, nt=nt) for r in RP]) + b
    one = np.array([2 * E.flux_mass(r, (m,), (c[1],), ge, nt=nt) for r in RP]) + b
    return pair, one


def lensing(d, m, e):
    """Delta Sigma averaged over the orientation of the pair; number of pairs for 5 sigma (statistics only)."""
    ge = (0, 0, E.y_ext(e * 1.2e-10) if e else 0.0)
    pair, one = apparent(d, m, ge)
    x = S.data_b("clean1")
    k = x["R"] > 0.75 * d
    A = S.operator(x["R"])
    f = lambda q: A @ np.interp(S.LG, np.log(RP), q)  # noqa: E731
    a, b = f(pair), f(one)
    C = x["C"][np.ix_(k, k)]
    q = (a - b)[k]
    chi = float(q @ np.linalg.solve(C, q))
    n = E.B.T.LE["base"]["n_lenses"]
    i = lambda r, v: float(np.interp(math.log(r), np.log(RP), v))  # noqa: E731
    return {"mass_ratio": {str(z): i(z * d, pair) / i(z * d, one) for z in (1, 2, 3)}, "delta_sigma_together": {str(round(r)): [float(u), float(v)] for r, u, v in zip(x["R"][k], a[k], b[k])},
            "pairs_for_5_sigma_now": 25 * n / chi, "pairs_for_5_sigma_rubin": 25 * n / chi / E.B.T.source_gain()}


def main():
    with open(E.OUT, encoding="utf-8") as fh:
        A = json.load(fh)["A"]
    O = E.sparc() + E.ellipticals() + E.clusters()
    m = E.R["negative_mass"]["galaxy_msun"]
    loc = local_rule(O)
    o = {"script": "scripts/77_tour27_controles_v44.py", "meaning_of_the_rule": meaning(O), "rule_at_test_radius": loc, "bubbles": bubbles(O, loc["sparc_vs_clusters"]["k"]), "pressure_rule": pressure_rule(O, A["constant_epsilon"]["at_last_point"]["epsilon_J_m3"]),
         "one_plus_one": {f"{d:.0f}": {n: lensing(d, m, e) for n, e in (("isolated", 0.0), ("field_0.01", 0.01), ("field_0.03", 0.03))} for d in (100.0, 200.0, 300.0)}}
    o["deep_limit"] = 1 / math.sqrt(2)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
    print(json.dumps(o, indent=1))


if __name__ == "__main__":
    main()
