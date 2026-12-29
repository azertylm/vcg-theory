#!/usr/bin/env python3
"""Round 43 (note V93), parts A and B: the forecast of round 42 with safer galaxies, and what tides change.

Usage: python3 scripts/115_tour43_naines_marees_v93.py checks | python3 scripts/115_tour43_naines_marees_v93.py   (about 30 s)
"""
import importlib.util, json, math, os, sys
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round43"]
_s = importlib.util.spec_from_file_location("t113", os.path.join(ROOT, "scripts", "113_tour42_galaxies_v92.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
N = G.N
CAL = json.load(open(os.path.join(ROOT, "results", "tour42_galaxies_v92.json")))["calibration"]["factor"]


def sigmas(d, case="cusp"):
    g = G.galaxy(d, case)
    return CAL * math.sqrt(G.expected(g["stars"], g["eta"], g["error_ln"], G.prior("webb"))) if g["eta"] > 0 else 0.0


def nearby():
    return {k: x for k, x in G.dwarfs().items() if x["distance"] and x["distance"] <= G.F["max_distance_kpc"] and x["rhalf_sph_physical"] and x["vlos_sigma"]}


def robust(chi2, p):
    """ln of the Bayes factor when the galaxy may be empty of dark matter with probability p"""
    return -math.log(p + (1 - p) * math.exp(-0.5 * chi2))


# ---- tides ------------------------------------------------------------------------------------------------------------
def track(x, p):
    return 2 ** p[0] * x ** p[1] / (1 + x) ** p[0]


def mass_ratio(r, rs):
    """NFW mass inside r for unit (scale density) x (scale radius)^3 x 4 pi"""
    y = r / rs
    return rs**3 * (math.log1p(y) - y / (1 + y))


def before_after(sig, rproj, rs0, x):
    """captures before stripping over captures computed from the halo seen today, stars at the same place"""
    T = D["tides"]
    qv, qr = track(x, T["vmax"]), track(x, T["rmax"])
    rs1, r3 = rs0 * qr, 4 / 3 * rproj
    # Vmax^2 scales as rho_s rs^2, so rho_s(before) / rho_s(after) = qr^2 / qv^2
    m = (qr / qv) ** 2 * mass_ratio(r3, rs0) / mass_ratio(r3, rs1)
    s0 = sig * math.sqrt(m)
    return {"mass_inside_stars_ratio": m, "dispersion_before": s0, "captures_ratio": N.halo_merit(s0, rproj, rs0) / N.halo_merit(sig, rproj, rs1), "scale_after_pc": rs1}


def checks():
    out = {"no_stripping": before_after(3.4, 16.0, 300.0, 1.0)["captures_ratio"]}
    x = 0.01; q = track(x, D["tides"]["vmax"])**2 / track(x, D["tides"]["rmax"])
    out["inner_cusp_left_at_1_percent"] = {"value": q, "gemini": 0.84}
    out["never_empty_equals_simple_sum"] = {"value": 2 * robust(7.3, 0.0), "expected": 7.3}
    out["saturation"] = {"value": math.exp(robust(400.0, 0.2)), "expected": 5.0}
    r42 = json.load(open(os.path.join(ROOT, "results", "tour42_galaxies_v92.json")))["part_c"]["cusp"]
    out["total_of_round_42"] = {"value": math.sqrt(sum(sigmas(d)**2 for d in nearby().values())), "expected": r42["total_measured"]}
    return out


def main():
    L = D["dwarfs"]["literal"]; E = D["dwarfs"]["empty"]
    d = nearby(); all_ = {k: sigmas(x) for k, x in d.items()}
    b = dict(d["bootes_2"]); b.update(vlos_sigma=L["bootes_2"]["sigma"], vlos_sigma_em=L["bootes_2"]["em"], vlos_sigma_ep=L["bootes_2"]["ep"])
    lit = {k: v for k, v in all_.items() if k not in L["removed"]}
    lit["bootes_2"] = sigmas(b)
    out = {"part_a": {"total_round_42": math.sqrt(sum(v**2 for v in all_.values())), "bootes_2_at_2.9": lit["bootes_2"], "bootes_2_before": all_["bootes_2"], "literal_total": math.sqrt(sum(v**2 for v in lit.values()))}}
    rel = {k: 0.5 * (x["vlos_sigma_em"] + x["vlos_sigma_ep"]) / x["vlos_sigma"] for k, x in d.items()}
    p = {k: (E["unsure"] if k in E["unsure_list"] or rel[k] >= E["threshold"] else E["sure"]) for k in d}
    lb = {k: robust(all_[k]**2, p[k]) for k in d}
    out["part_a"]["may_be_empty_total"] = math.sqrt(2 * sum(lb.values()))
    out["part_a"]["ln_bayes"] = sum(lb.values())
    out["part_a"]["galaxies"] = sorted(({"key": k, "name": d[k]["name"], "sigmas": all_[k], "p_empty": p[k], "relative_error": rel[k], "sigmas_may_be_empty": math.sqrt(2 * lb[k])} for k in d), key=lambda g: -g["sigmas"])
    out["part_b"] = []
    for name, s, R in (("Triangulum II", 3.4, 16.0), ("Bootes II", 1.92, 0.75 * 4 / 3 * 33.0)):
        for rs in D["tides"]["scales_pc"]:
            for x in D["tides"]["bound_fractions"]:
                out["part_b"].append({"galaxy": name, "scale_pc": rs, "bound_fraction": x, **before_after(s, R, rs, x)})
    q = [r["captures_ratio"] for r in out["part_b"]]
    out["part_b_range"] = [min(q), max(q)]
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour43_naines_checks_v93.json" if ck else "tour43_naines_v93.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
