#!/usr/bin/env python3
"""Note V80, tour 30, étape 2 : les phases publiées par le script 82, comparées une seule fois aux dispersions des 57 naines.

    python scripts/83_tour30_verdict_v80.py        # environ 2 min
Entrée : results/tour30_phases_v80.json (figé avant la comparaison). Sortie : results/tour30_verdict_v80.json. Évidences en ln Z.

phi = 0 : modèle A du tour 17 (halo DC14, marées pour les satellites, gaz des isolées). phi = 1 : mu_2D avec champ externe, vitesse de l'hôte
commune à tous ses satellites en phi = 1.
"""
import importlib.util
import json
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour30_verdict_v80.json")
_s = importlib.util.spec_from_file_location("ph82", os.path.join(BASE, "scripts", "82_tour30_phases_v80.py"))
F = importlib.util.module_from_spec(_s)
sys.modules["ph82"] = F
_s.loader.exec_module(F)
D, M, T, N, Q, R17, R = F.D, F.M, F.T, F.N, F.Q, F.R17, F.R
CR = R["criteria"]


def data():
    """Same catalogues, with the observed dispersions."""
    W = {}
    for k, w in T.satellites()[0].items():
        W[f"m31/{k}"] = w
    for k, w in M.satellites(R17["file"], R17["log_lv_main"]).items():
        W[f"mw/{k}"] = w
    I = Q.dwarfs(Q.I16["file"])  # noqa: E741
    for k in Q.samples(I)["main"]:
        if k != R["counted_with_m31"]:
            W[f"isolated/{k}"] = I[k]
    return W


def phase0(q, w, wide=False):
    """ln Z and median dispersion in model A of round 17."""
    old = T.SM
    if wide and R["upsilon_v"] * w["L"] < 1e7:
        T.SM = R["scatter_dex"]["below_1e7"]
    try:
        if q.startswith("isolated/"):
            s, p, _, nom = M.grid_a({**w, "d": 1e3}, F.MH["mw"], tides=False)
            g = Q.gas_dispersion2(w)
            return math.log(float((np.exp(T.lnlike(np.sqrt(s**2 + g), w)) * p).sum())), math.sqrt(nom["sigma"] ** 2 + g)
        v = D.score_a(w, F.MH[q.split("/")[0]])
        return v["lnZ"], v["sigma"]
    finally:
        T.SM = old


def phase1(W, law="mu2D_0.77"):
    """ln Z in phi = 1: an array over the velocity of the host for the satellites, a number for the isolated dwarfs; and the median dispersion."""
    z, s = {}, {}
    for host in ("m31", "mw"):
        S = {k: w for k, w in W.items() if k.startswith(host + "/")}
        surf = T.surfaces(S, law)
        z.update({k: T.lnz1(w, surf[k]) for k, w in S.items()} if host == "m31" else D.lnz_b(S, surf))
        v0 = T.V0 if host == "m31" else M.V0
        s.update({k: float(np.exp(surf[k](math.log(Q.C.UPS), math.log(N.g_ext(v0, w["d"])))[0, 0])) for k, w in S.items()})
    I = {k: w for k, w in W.items() if k.startswith("isolated/")}  # noqa: E741
    mod = Q.models(I, "published", law)
    for k, w in I.items():
        z[k] = float(np.interp(math.log(w["s"]), np.log(Q.SOBS), mod[k]["z"][1]))
        s[k] = float(mod[k]["s"][1][int(np.abs(Q.UG - math.log(Q.C.UPS)).argmin()), len(Q.GG) // 2])
    return z, s


def host_sum(z, keys, host):
    keys = [k for k in keys if k.startswith(host + "/")]
    if not keys:
        return 0.0
    if host == "isolated":
        return sum(z[k] for k in keys)
    return T.shared(z, keys) if host == "m31" else D.shared(z, keys)


def total(z0, z1, one, keys):
    """ln Z of the whole sample when the dwarfs of `one` are in phi = 1."""
    return sum(z0[k] for k in keys if k not in one) + sum(host_sum(z1, [k for k in keys if k in one], h) for h in ("m31", "mw", "isolated"))


def judge(z0, z1, one, keys, r_ell=None):
    def gains(ks):
        t = total(z0, z1, one, ks)
        return t - total(z0, z1, set(), ks), t - total(z0, z1, set(ks), ks)
    d0, d1 = gains(keys)
    jk = {k: gains([x for x in keys if x != k]) for k in keys}
    w = min(jk, key=lambda k: min(jk[k]))
    f = len([k for k in keys if k in one]) / len(keys)
    o = {"n_phi1": len([k for k in keys if k in one]), "share_phi1": f, "d0": d0, "d1": d1, "jackknife_min": min(jk[w]), "jackknife_worst": w}
    if r_ell is not None:
        ok = d0 >= CR["d0"] and d1 >= CR["d1"] and o["jackknife_min"] >= CR["jackknife"]
        b = CR["trivial_band"]
        o["case"] = (1 if r_ell <= CR["r_ell_kpc"] else 2) if ok else 3 if (f <= CR["trivial_low"] and -b <= d0 < b) or (f >= CR["trivial_high"] and -b <= d1 < b) else 4
    return o


def probabilistic(z0, z1, p, keys):
    """Each dwarf is in phi = 1 with probability p."""
    mix = lambda k: np.logaddexp(np.log(max(p[k], 1e-300)) + z1[k], np.log(max(1 - p[k], 1e-300)) + z0[k])  # noqa: E731
    t = sum(mix(k) for k in keys if k.startswith("isolated/"))
    for h, w in (("m31", np.exp(-T.PV / 2) / np.exp(-T.PV / 2).sum()), ("mw", M.WV)):
        x = sum(mix(k) for k in keys if k.startswith(h + "/")) + np.log(w)
        t += float(x.max() + math.log(np.exp(x - x.max()).sum()))
    return {"d0": float(t - total(z0, z1, set(), keys)), "d1": float(t - total(z0, z1, set(keys), keys))}


def scan(z0, z1, kc, keys):
    """Diagnostic: every value of k that changes at least one phase."""
    lo, hi = R["k_scan"]
    e = np.array(sorted({lo, hi, *(x for x in kc.values() if lo < x < hi)}))
    out = []
    for k in e:
        one = {q for q in keys if kc[q] <= k}
        j = judge(z0, z1, one, keys)
        out.append({"k": float(k), **{a: j[a] for a in ("n_phi1", "d0", "d1", "jackknife_min")}})
    return out


def main():
    with open(F.OUT, encoding="utf-8") as fh:
        A = json.load(fh)
    P, W = A["dwarfs"], data()
    keys = list(P)
    assert set(keys) == set(W) and len(keys) == 57
    q0 = {k: phase0(k, W[k]) for k in keys}
    z0, s0 = {k: v[0] for k, v in q0.items()}, {k: v[1] for k, v in q0.items()}
    z1, s1 = phase1(W)
    r_ell = A["ellipticals"]["median_kpc"]
    sel = lambda v: {k for k in keys if P[k]["phase"][v]}  # noqa: E731
    one = sel("official")
    sets = {h: [k for k in keys if k.startswith(h + "/")] for h in ("m31", "mw", "isolated")}
    o = {"script": "scripts/83_tour30_verdict_v80.py", "all_phi0_minus_all_phi1": {h: total(z0, z1, set(), v) - total(z0, z1, set(v), v) for h, v in {**sets, "all": keys}.items()}}
    o["official"] = judge(z0, z1, one, keys, r_ell)
    o["by_sample"] = {h: judge(z0, z1, one, v) for h, v in sets.items()}
    solo = {k: host_sum(z1, [k], k.split("/")[0]) - z0[k] for k in keys}
    o["dwarfs"] = {k: {"name": P[k]["name"], "phase": P[k]["phase"]["official"], "sigma_obs": W[k]["s"], "err": W[k]["e"], "sigma_phi0": s0[k], "sigma_phi1": s1[k], "phi1_minus_phi0": solo[k]} for k in keys}
    o["controls"] = {v: judge(z0, z1, sel(v), keys, r_ell) for v in F.VARIANTS if v != "official"}
    o["probabilistic"] = probabilistic(z0, z1, {k: P[k]["probability_phi1"] for k in keys}, keys)
    zw = {k: phase0(k, W[k], True)[0] for k in keys}
    o["controls"]["wide_scatter_in_phi0"] = judge(zw, z1, one, keys, r_ell)
    zm, _ = phase1(W, "McGaugh_1.20")
    o["controls"]["phi1_with_mcgaugh_law"] = judge(z0, zm, one, keys, r_ell)
    o["scan_of_k"] = scan(z0, z1, {k: P[k]["k_critical"]["official"] for k in keys}, keys)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in o.items() if k not in ("dwarfs", "scan_of_k")}, indent=1, ensure_ascii=False))
    for k in keys:
        v = o["dwarfs"][k]
        if v["phase"] or abs(v["phi1_minus_phi0"]) > 4:
            print(f"{v['name']:18s} phi {v['phase']} obs {v['sigma_obs']} {v['err']} phi0 {v['sigma_phi0']:.1f} phi1 {v['sigma_phi1']:.1f} D {v['phi1_minus_phi0']:+.2f}")
    print([(round(x["k"], 1), x["n_phi1"], round(x["d0"], 1), round(x["d1"], 1), round(x["jackknife_min"], 1)) for x in o["scan_of_k"]])


if __name__ == "__main__":
    main()
