#!/usr/bin/env python3
"""Note V80, tour 30 : contrôles ajoutés après coup, une fois le verdict du script 83 connu.

    python scripts/84_tour30_controles_v80.py    # environ 40 s
Sortie : results/tour30_controles_apres_coup_v80.json

1. Puissance : si la règle était juste, d0 pouvait-il atteindre 3 ? Dispersions tirées de phi = 1 (puis de phi = 0) pour les naines en phi = 1.
2. Même question pour une règle qui mettrait en phi = 1 les naines faibles. 3. IC 1613, sur le fil. 4. Écart entre les deux phases, naine par naine.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour30_controles_apres_coup_v80.json")
_s = importlib.util.spec_from_file_location("ve83", os.path.join(BASE, "scripts", "83_tour30_verdict_v80.py"))
V = importlib.util.module_from_spec(_s)
sys.modules["ve83"] = V
_s.loader.exec_module(V)
F, D, M, T, N, Q, R17 = V.F, V.D, V.M, V.T, V.N, V.Q, V.R17
SO = np.geomspace(0.1, 200, 300)
SD, NM = 80, 4000
HOST = {"m31": (T.VG[::4], T.PV[::4]), "mw": (M.VG[::4], M.PV[::4])}


def curve(s, p, w, so=SO):
    """ln Z for every possible observed dispersion."""
    s, p = np.asarray(s).ravel(), np.asarray(p).ravel()
    lo, hi = (np.sqrt(e**2 + (T.SA * s) ** 2) for e in w["e"])
    c = np.log(p + 1e-300) + 0.5 * math.log(2 / math.pi) - np.log(lo + hi)
    out = []
    for x in so:
        y = c - 0.5 * ((x - s) / np.where(s > x, hi, lo)) ** 2
        out.append(y.max() + math.log(np.exp(y - y.max()).sum()))
    return np.array(out)


def draw(rng, m, w):
    lo, hi = (np.sqrt(e**2 + (T.SA * m) ** 2) for e in w["e"])
    z = np.abs(rng.standard_normal(len(m)))
    return np.clip(np.where(rng.random(len(m)) < lo / (lo + hi), m - z * lo, m + z * hi), SO[0], SO[-1])


def tables(W, keys):
    """Per dwarf: model A grid, mu_2D grid (one per host velocity for satellites), and their evidence curves."""
    out = {}
    for h in ("m31", "mw"):
        S = {k: W[k] for k in keys if k.startswith(h + "/")}
        surf = T.surfaces(S, "mu2D_0.77") if S else {}
        for k, w in S.items():
            a = M.compress(*M.grid_a(w, F.MH[h])[:2])
            s, p = M.table_b(w, surf[k], HOST[h][0])
            out[k] = {"a": a, "s": s, "p": p, "z0": curve(*a, w), "z1": np.array([curve(x, p, w) for x in s])}
    I = {k: W[k] for k in keys if k.startswith("isolated/")}  # noqa: E741
    mod = Q.models(I) if I else {}
    for k, w in I.items():
        s, p, _, _ = M.grid_a({**w, "d": 1e3}, F.MH["mw"], tides=False)
        a = M.compress(np.sqrt(s**2 + Q.gas_dispersion2(w)), p)
        out[k] = {"a": a, "s": mod[k]["s"][1][None], "p": mod[k]["p"][1], "z0": curve(*a, w), "z1": curve(mod[k]["s"][1], mod[k]["p"][1], w)[None]}
    return out


def mocks(W, X, keys, truth, seed=SD, n=NM):
    """d0 = ln Z(phi = 1 for these dwarfs) - ln Z(phi = 0), and its smallest value when one dwarf is removed."""
    rng = np.random.default_rng(seed)
    parts, tot = {}, np.zeros(n)
    wv = {h: np.exp(-0.5 * (v[1] - v[1].min())) for h, v in HOST.items()}
    wv = {h: v / v.sum() for h, v in wv.items()}
    iv = {h: rng.choice(len(v), n, p=v) for h, v in wv.items()}
    log = {}
    for k in keys:
        x, h = X[k], k.split("/")[0]
        if truth == 1:
            i = iv.get(h, np.zeros(n, int))
            m = x["s"].reshape(len(x["s"]), -1)[i, rng.choice(x["p"].size, n, p=x["p"].ravel() / x["p"].sum())]
        else:
            m = rng.choice(x["a"][0], n, p=x["a"][1] / x["a"][1].sum())
        so = np.log(draw(rng, m, W[k]))
        log[k] = (np.interp(so, np.log(SO), x["z0"]), np.array([np.interp(so, np.log(SO), z) for z in x["z1"]]))

    def d0(ks):
        t = -sum((log[k][0] for k in ks), np.zeros(n))
        for h in ("m31", "mw"):
            q = [log[k][1] for k in ks if k.startswith(h + "/")]
            if q:
                y = sum(q) + np.log(wv[h])[:, None]
                t += y.max(0) + np.log(np.exp(y - y.max(0)).sum(0))
        return t + sum((log[k][1][0] for k in ks if k.startswith("isolated/")), np.zeros(n))
    tot = d0(keys)
    jk = np.min([d0([q for q in keys if q != k]) for k in keys], 0)
    parts = {"mean": float(tot.mean()), "std": float(tot.std()), "p05_p50_p95": np.percentile(tot, (5, 50, 95)).tolist(), "chance_d0_above_3": float(np.mean(tot >= 3)), "chance_success": float(np.mean((tot >= 3) & (jk >= 1.5)))}
    return parts, tot


def main():
    with open(V.OUT, encoding="utf-8") as fh:
        A = json.load(fh)
    with open(F.OUT, encoding="utf-8") as fh:
        B = json.load(fh)
    W = V.data()
    one = [k for k, v in A["dwarfs"].items() if v["phase"]]
    faint = [k for k in W if k not in one]
    o = {"script": "scripts/84_tour30_controles_v80.py", "observed_d0": A["official"]["d0"]}
    X = tables(W, one)
    o["power"] = {}
    ob = {k: float(np.interp(math.log(W[k]["s"]), np.log(SO), X[k]["z0"])) for k in one}
    y = 0.0
    for h in ("m31", "mw", "isolated"):
        z = [np.array([np.interp(math.log(W[k]["s"]), np.log(SO), v) for v in X[k]["z1"]]) for k in one if k.startswith(h + "/")]
        if h == "isolated":
            y += float(sum(v[0] for v in z))
        elif z:
            t = sum(z) - 0.5 * (HOST[h][1] - HOST[h][1].min())
            y += float(np.log(np.exp(t).sum()) - np.log(np.exp(-0.5 * (HOST[h][1] - HOST[h][1].min())).sum()))
    o["d0_from_these_tables"] = y - sum(ob.values())                             # check: same number as script 83
    for lab, t in (("rule_true", 1), ("phi0_true", 0)):
        r, tot = mocks(W, X, one, t)
        o["power"][lab] = {**r, "share_of_draws_below_observed": float(np.mean(tot <= A["official"]["d0"]))}
    # the same number of dwarfs, but faint ones: could phi = 1 be recognised there?
    rng = np.random.default_rng(1)
    pick = [faint[i] for i in sorted(rng.choice(len(faint), len(one), replace=False))]
    Y = tables(W, pick)
    o["faint_dwarfs"] = {"names": [A["dwarfs"][k]["name"] for k in pick], **{lab: mocks(W, Y, pick, t)[0] for lab, t in (("phi1_true", 1), ("phi0_true", 0))}}
    # the two phases side by side
    q = lambda ks: float(np.median([abs(math.log(A["dwarfs"][k]["sigma_phi1"] / A["dwarfs"][k]["sigma_phi0"])) for k in ks]))  # noqa: E731
    o["median_gap_between_phases_ln_sigma"] = {"phi1_dwarfs": q(one), "phi0_dwarfs": q(faint)}
    o["baryons_over_dust_at_reading_radius"] = {}
    for k in one:
        v = B["dwarfs"][k]
        gd = F.G * float(10 ** F.E.C15.K.log_m200(math.log10(v["mstar"])))
        h = F.E.halo(10 ** F.E.C15.K.log_m200(math.log10(v["mstar"])))
        md = gd * float(F.E.mnfw(v["re_kpc"] / h["rs"]) / F.E.mnfw(h["c"])) / F.G
        mhi = W[k].get("mhi") or 0.0
        o["baryons_over_dust_at_reading_radius"][v["name"]] = (F.READ["projected"][1] * v["mstar"] + F.READ["projected"][2] * F.R["helium"] * mhi) / md
    # IC 1613: k critical 139.6 against k = 141
    i = "isolated/IC 1613"
    z = {k: v["phi1_minus_phi0"] for k, v in A["dwarfs"].items()}
    o["ic1613"] = {"k_critical": B["dwarfs"][i]["k_critical"]["official"], "its_share_of_d0": z[i], "d0_without_it_in_phi1": A["official"]["d0"] - z[i], "share_phi1_without_it": (len(one) - 1) / len(W)}
    o["ngc147_share_of_d0"] = z["m31/ngc_0147"]
    # NFW pressure with the H0 = 67.4 of rounds 15 to 17 instead of the H0 = 70 of round 27
    kc, x0 = {}, F.READ["projected"][0]
    for q_ in F.objects():
        a_ = F.dc14_pressure(math.log10(q_["mstar"]), x0 * q_["re"], dc14=False)[0]
        b_ = float(F.E.pressure(F.E.halo(10 ** F.E.C15.K.log_m200(math.log10(q_["mstar"]))), np.array([x0 * q_["re"]]))[0])
        kc[f"{q_['set']}/{q_['key']}"] = F.critical_k(q_) * a_ / b_
    o["h0_67.4"] = {"phases_changed": [B["dwarfs"][k]["name"] for k in kc if (kc[k] <= F.K0) != bool(B["dwarfs"][k]["phase"]["official"])], "k_critical_near_141": {B["dwarfs"][k]["name"]: v for k, v in kc.items() if 100 < v < 200}}
    s = A["scan_of_k"]
    b = max(s, key=lambda x: x["d0"])
    o["best_k_after_the_fact"] = b
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
