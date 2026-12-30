#!/usr/bin/env python3
"""Note V98, tour 48, volet B : la règle de la profondeur sur 16 groupes et 16 elliptiques.

    python scripts/132_tour48_profondeur_v98.py checks     # cas connus
    python scripts/132_tour48_profondeur_v98.py phases     # phases prédites, baryons seuls, à publier avant toute masse totale
    python scripts/132_tour48_profondeur_v98.py            # comparaison aux masses mesurées (bloc round48_masses)
Sorties : results/tour48_puits_controles_v98.json, tour48_phases_v98.json, tour48_profondeur_v98.json (moins de 10 s)

Écart au protocole, décidé avant tout calcul : les masses de Gastaldello et al. sont données à r_Delta, tout proche de r_out ; je compare donc à r_Delta.
Le gaz et les galaxies satellites suivent une loi de puissance jusqu'à 1 Mpc, puis s'arrêtent.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = lambda n: os.path.join(BASE, "results", f"tour48_{n}_v98.json")  # noqa: E731
_s = importlib.util.spec_from_file_location("t129", os.path.join(BASE, "scripts", "129_tour47_un_champ_v97.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["t129"] = M
_s.loader.exec_module(M)
P = M.LIT["round48"]
W, V = P["wells"], P["verdict"]
GE = M.P["external_field"]["value"] * M.P["external_field"]["unit_si"] * M.MPC_M / 1e6
R = np.geomspace(5e-5, W["outer_mpc"], 4000)                         # Mpc
OFFICIAL = {"stars": 1.0, "satellites": W["satellites_over_central"], "slope": W["gas_slope"], "law": "mu2d", "ge": GE}


def mcgaugh_nu(y):
    return 1 / (1 - np.exp(-np.sqrt(y)))


def boost(gb, law, ge):
    """g = boost x g_baryons, with the external field added in quadrature as in round 47."""
    if law == "mu2d":
        gne = ge * M.mu2d(ge / M.A0) if ge else 0.0
        return M.nu(np.sqrt(gb**2 + gne**2) / M.A0)
    a = 1.2e-10 * M.MPC_M / 1e6
    gne = ge * (1 - math.exp(-math.sqrt(ge / a))) if ge else 0.0
    return mcgaugh_nu(np.sqrt(gb**2 + gne**2) / a)


def source(g, law):
    """Newtonian field that the law needs to produce g: g mu(g / a0)."""
    if law == "mu2d":
        return g * M.mu2d(g / M.A0)
    a = 1.2e-10 * M.MPC_M / 1e6
    y = np.geomspace(1e-8, 1e8, 20001)
    return a * np.interp(np.log(g / a), np.log(y * mcgaugh_nu(y)), y)


def hernquist(m, re_kpc, r=R):
    a = re_kpc / 1e3 / 1.8153
    return m * (r / (r + a)) ** 2


def objects(o=OFFICIAL):
    """name -> stars and gas inside R, radius of comparison, set, in the score or not."""
    out = {}
    cut = P["group_gas"]["cut_kpc"] / 1e3
    for n, (_, lk, re, _) in P["groups"].items():
        rd, mg = P["group_gas"][n]
        ms = lk * 1e11 * W["mstar_over_lk"] * o["stars"]
        shape = (np.minimum(R, cut) / (rd / 1e3)) ** o["slope"]
        out[n] = {"set": "group", "score": True, "mb": hernquist(ms, re) + (mg * 1e12 + o["satellites"] * ms) * shape, "rm": rd / 1e3, "central": ms}
    for n, (_, lk, re, sc) in P["xray_ellipticals"].items():
        ms = lk * 1e11 * W["mstar_over_lk"] * o["stars"]
        out[n + ("" if sc else " (X)")] = {"set": "xray", "score": sc, "mb": hernquist(ms, re), "rm": W["xray_radius_re"] * re / 1e3, "central": ms}
    for n, (d, ll, re, ml, _, rmax, env) in P["gc_galaxies"].items():
        ms = 10**ll * ml * o["stars"]
        out[n] = {"set": "gc", "score": env != "C", "mb": hernquist(ms, re), "rm": W["gc_radius_share"] * rmax / 60 * math.pi / 180 * d, "central": ms}
    return out


def depth(mb, law="mu2d", ge=GE, r=R):
    g = M.G * mb / r**2
    return float(np.trapezoid(g * boost(g, law, ge) * r, np.log(r)) / M.CL**2)


def phases(o=OFFICIAL):
    out = {}
    for n, q in objects(o).items():
        d = depth(q["mb"], o["law"], o["ge"])
        out[n] = {"set": q["set"], "score": q["score"], "depth": d, "phase": 0 if d > P["hold"] else 1, "m_baryons": float(np.interp(q["rm"], R, q["mb"])), "r_kpc": q["rm"] * 1e3}
    return out


def checks():
    r = {}
    m, re = 1e11, 3.0
    g = M.G * hernquist(m, re) / R**2
    r["newton_depth"] = float(np.trapezoid(g * R, np.log(R)) / M.CL**2 / (M.G * m / (re / 1e3 / 1.8153) / M.CL**2))    # G M / a
    v2 = math.sqrt(M.G * m * M.A0)
    i, j = np.searchsorted(R, 0.2), np.searchsorted(R, 0.4)
    f = g * boost(g, "mu2d", 0.0) * R
    r["deep_mond_velocity"] = float(np.trapezoid(f[i:j], np.log(R[i:j])) / math.log(R[j - 1] / R[i]) / v2)
    # mu_2D(x) = x (1 - (2/3) sqrt(2 x) + ...): at x = 0.04 the squared velocity is still about 10 % above its deep limit
    r["source_inverse"] = float(np.max(np.abs(source(g * boost(g, "mu2d", 0.0), "mu2d") / g - 1)))
    r["source_inverse_mcgaugh"] = float(np.max(np.abs(source(g * boost(g, "mcgaugh", 0.0), "mcgaugh")[500:3500] / g[500:3500] - 1)))
    r["half_mass_projected"] = 1.8153
    s = importlib.util.spec_from_file_location("t130", os.path.join(BASE, "scripts", "130_tour47_controles_v97.py"))
    t = importlib.util.module_from_spec(s)
    s.loader.exec_module(t)
    d = t.depths()
    r["sparc_deepest"], r["sparc_p90"], r["sparc_share_below_hold"] = float(d.max()), float(np.quantile(d, 0.9)), float(np.mean(d < P["hold"]))
    c = M.objects()["clusters"]
    cd = [depth(np.interp(R, a, b * a**2 / M.G)) for a, b in zip(c["r"], c["gb"])]
    r["clusters_baryons_only"] = [min(cd), max(cd)]
    r["ok"] = bool(abs(r["newton_depth"] - 1) < 0.03 and 0 < r["deep_mond_velocity"] - 1 < 0.15 and r["source_inverse"] < 0.01 and r["source_inverse_mcgaugh"] < 0.01)
    return r


def auc(x, y):
    """Chance that an object with missing mass (y = 0) has a larger x than one without (y = 1)."""
    x, y = np.asarray(x, float), np.asarray(y)
    a, b = x[y == 0], x[y == 1]
    return None if not len(a) or not len(b) else float(np.mean([(p > q) + 0.5 * (p == q) for p in a for q in b]))


def mnfw(x):
    return np.log(1 + x) - x / (1 + x)


def totals():
    """Published total mass inside the radius of comparison (Msun)."""
    m, ob, out = M.LIT["round48_masses"], objects(), {}
    for n, v in m["groups"].items():
        out[n] = v * 1e13
    for n, (mv, rv, c, ml) in m["xray"].items():
        lk, re, sc = P["xray_ellipticals"][n][1:]
        ms = ml * lk * 1e11
        k = n + ("" if sc else " (X)")
        r = ob[k]["rm"]
        out[k] = float((mv * 1e12 - ms) * mnfw(r * 1e3 / (rv / c)) / mnfw(c) + hernquist(ms, re, r))
    for n, (ls, lr, rs) in m["gc"].items():
        r = ob[n]["rm"]
        out[n] = float(4 * math.pi * 10**lr * 10 ** (3 * rs) * mnfw(r * 1e3 / 10**rs) + hernquist(10**ls, P["gc_galaxies"][n][2], r))
    return out


def compare(o=OFFICIAL, border=W["border"], decided=True):
    mt, ob, ph, rows = totals(), objects(o), phases(o), {}
    for n, q in ob.items():
        m = mt[n]                                                    # total mass inside r_m
        r = q["rm"]
        g = M.G * m / r**2
        gb = M.G * ph[n]["m_baryons"] / r**2
        ra = float(source(g, o["law"]) / gb)
        e = math.log(1.05)
        sl = float(math.log(source(g * 1.05, o["law"]) / source(g / 1.05, o["law"])) / (2 * e))
        sig = math.hypot(W["sigma_stars"], sl * W["sigma_mass"])
        rows[n] = {**ph[n], "m_total": m, "ratio": ra, "sigma_ln": sig, "g_over_a0": g / M.A0, "measured": 0 if ra > border else 1, "decided": abs(math.log(ra / border)) > sig}
    u = [q for q in rows.values() if q["score"] and (q["decided"] or not decided)]
    y, p = np.array([q["measured"] for q in u]), np.array([q["phase"] for q in u])
    ok = y == p
    s = {"n": len(u), "n_missing": int((y == 0).sum()), "n_enough": int((y == 1).sum()), "right": int(ok.sum()), "share": float(ok.mean()) if len(u) else None,
         "share_missing": float(ok[y == 0].mean()) if (y == 0).any() else None, "share_enough": float(ok[y == 1].mean()) if (y == 1).any() else None,
         "all_phi0": float((y == 0).mean()), "all_phi1": float((y == 1).mean()), "auc_depth": auc([q["depth"] for q in u], y), "auc_mass": auc([q["m_baryons"] for q in u], y)}
    best = max(s["all_phi0"], s["all_phi1"])
    if s["n"] < W["min_decided"]:
        s["verdict"] = "undecided"
    elif s["share"] >= V["success"] and min(s["share_missing"] or 0, s["share_enough"] or 0) >= V["each_class"] and s["share"] > best:
        s["verdict"] = "success"
    elif s["share"] < V["failure"] or s["share"] <= best:
        s["verdict"] = "failure"
    else:
        s["verdict"] = "undecided"
    return s, rows


def main():
    s, rows = compare()
    var = {"stars_x0.75": {"stars": 0.75}, "stars_x1.5": {"stars": 1.5}, "gas_slope_1.1": {"slope": 1.1}, "gas_slope_1.7": {"slope": 1.7}, "no_satellite_stars": {"satellites": 0.0},
           "satellite_stars_x3": {"satellites": 3.0}, "mcgaugh": {"law": "mcgaugh"}}
    c = {k: compare({**OFFICIAL, **v})[0] for k, v in var.items()}
    c["all_objects"] = compare(decided=False)[0]
    gr = [q for q in rows.values() if q["set"] == "group"]
    return {"official": s, "odds": P["odds"][s["verdict"]], "groups_missing": sum(q["measured"] == 0 for q in gr), "groups": len(gr), "isolated_against": [n for n in ("NGC 720", "NGC 4125", "NGC 6482") if n in rows and rows[n]["measured"] != rows[n]["phase"]],
            "controls": c, "rows": rows}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "profondeur"
    res = M.rnd({"checks": checks, "phases": phases}.get(mode, main)())
    json.dump(res, open(RES({"checks": "puits_controles", "phases": "phases"}.get(mode, "profondeur")), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    if mode == "phases":
        for n, q in sorted(res.items(), key=lambda t: t[1]["depth"]):
            print(f"{n:20s} {q['set']:6s} {'score' if q['score'] else '-':6s} {q['depth']:.2e} phi={q['phase']} Mb={q['m_baryons']:.2e} r={q['r_kpc']:.0f}")
    else:
        print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1, ensure_ascii=False))
        for n, q in sorted(res.get("rows", {}).items(), key=lambda t: t[1]["depth"]):
            print(f"{n:20s} {q['set']:6s} {'score' if q['score'] else '-':6s} {q['depth']:.2e} phi={q['phase']} R={q['ratio']:.2f} sig={q['sigma_ln']:.2f} g/a0={q['g_over_a0']:.2f} mesure={q['measured']} {'decide' if q['decided'] else ''}")
