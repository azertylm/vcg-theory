#!/usr/bin/env python3
"""Note V74, tour 24 : qui pourra identifier la matière noire d'ici 2035 ? (section 50)

    python scripts/70_tour24_projections_v44.py convert AXIONLIMITS NEUTRINOFOG   # copie compacte des projections publiques
    python scripts/70_tour24_projections_v44.py                                   # environ 1 min
Sortie : results/tour24_projections_v44.json

Projection, pas une mesure : sensibilités annoncées ou adoptées, chances d'aboutir estimées à la main (paris_v44.yaml, bloc round24).
Chaque famille est un nuage de points de la boîte encore ouverte (limites « à jour » du tour 23), avec un poids ; chaque expérience y couvre
une zone, et une chance p d'atteindre sa sensibilité à temps.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FP = os.path.join(BASE, "data", "literature", "projections_2035.npz")
OUT = os.path.join(BASE, "results", "tour24_projections_v44.json")
_s = importlib.util.spec_from_file_location("pa68b", os.path.join(BASE, "scripts", "68_tour23_particules_v44.py"))
P = importlib.util.module_from_spec(_s)
_s.loader.exec_module(P)
R23 = P.R
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R = P.yaml.safe_load(fh)["round24"]
FAM, BOX = P.FAM, P.BOX
with open(P.OUT, encoding="utf-8") as fh:
    _R = json.load(fh)["versions"]
SHARE = {v: np.array(list(_R[v]["posterior"].values())) / 100 for v in ("gemini", "claude")}          # shares after round 23
KIND = {"xlzd": "counting", "darkside": "counting", "ctao": "astro", "admx": "coupling", "admx_efr": "coupling", "dmradio": "coupling", "madmax": "coupling", "elt": "astro", "xrism": "xray",
        "warm": "astro", "sidm": "astro", "damicm": "counting", "oscura": "counting", "xlzd_s2": "counting"}
HOME = {"xlzd": 0, "darkside": 0, "ctao": 0, "admx": 1, "admx_efr": 1, "dmradio": 1, "madmax": 1, "elt": 2, "xrism": 3, "warm": 3, "sidm": 4, "damicm": 4, "oscura": 4, "xlzd_s2": 4}


def convert(ax, nf):
    p, q = os.path.join(ax, "limit_data", "AxionPhoton", "Projections"), os.path.join(nf, "data", "WIMPLimits", "SI")
    np.savez_compressed(FP, madmax=P.read(os.path.join(p, "MADMAX.txt")), xrism=P.read(os.path.join(p, "XRISM.txt")),
                        darwin=P.read(os.path.join(q, "DARWIN.txt")), darkside=P.read(os.path.join(q, "DarkSide-200ty.txt")))


def heavy(d, x):
    """Limit curve extended proportionally to the mass above its last point."""
    d = d[np.argsort(d[:, 0], kind="stable")]
    t = math.log10(d[-1, 0])
    return np.where(x > t, math.log10(d[-1, 1]) + x - t, P.curve(d, x))


def cells(lo, hi, n):
    s = (hi - lo) / n
    return lo + s * (np.arange(n) + 0.5), s


class Open:
    """Points of the box still open, family by family: x, y, weight (share of the full box), half (0 or 1)."""

    def __init__(self, fine=1):
        L = self.L = P.Limits()
        z = np.load(FP)
        self.f = []
        n = 200 * fine
        x, dx = cells(*BOX["wimp"]["mass_gev"], n)
        y, dy = cells(*BOX["wimp"]["sigma_si_cm2"], 140 * fine)
        X, Y = [a.ravel() for a in np.meshgrid(x, y, indexing="ij")]
        lim = np.interp(X, L.xw, np.minimum(np.minimum(L.lz, L.low), 99))
        o = Y < lim
        w = dx * dy / 35 * 0.5
        xx, yy, h = np.r_[X[o], X[o & (X > L.fermi)]], np.r_[Y[o], Y[o & (X > L.fermi)]], np.r_[np.zeros(o.sum()), np.ones((o & (X > L.fermi)).sum())]
        self.f.append((xx, yy, np.full(len(xx), w), h))
        a, b = np.log10(BOX["axion"]["coupling"])
        q = [cells(-11, -6, 400 * fine), cells(-6, -4, 1000 * fine), cells(-4, -1, 240 * fine)]
        x, dx = np.concatenate([c for c, _ in q]), np.concatenate([np.full(len(c), s) for c, s in q])
        y, dy = cells(a, b, 60 * fine)
        X, Y = [t.ravel() for t in np.meshgrid(x, y, indexing="ij")]
        W = np.repeat(dx, len(y)) * dy / (10 * (b - a))
        k = np.round((X + 6) / 5e-5).astype(int)
        hal = np.where((k >= 0) & (k < len(L.xh)), L.halo[np.clip(k, 0, len(L.xh) - 1)], np.inf)
        o = (Y < hal) & (Y < np.interp(X, L.xa, np.minimum(L.cast, 99))) & (X < math.log10(R23["axion"]["sn1987a_mass_ev"]["value"]))
        self.f.append((X[o], Y[o], W[o], np.zeros(o.sum())))
        x, dx = cells(*BOX["ultralight"]["mass_ev"], 2000 * fine)
        u = R23["ultralight"]
        w = 0.5 * ((x > math.log10(u["lyman_alpha_ev"]["value"])).astype(float) + (x > math.log10(u["dwarfs_ev"]["value"]))) * dx / 5
        o = w > 0
        self.f.append((x[o], np.zeros(o.sum()), w[o], np.zeros(o.sum())))
        x, dx = cells(*BOX["sterile"]["mass_kev"], 800 * fine)
        y, dy = cells(*BOX["sterile"]["sin2_2theta"], 400 * fine)
        X, Y = [t.ravel() for t in np.meshgrid(x, y, indexing="ij")]
        ray = np.min([np.interp(X, L.xs, np.minimum(L.xray[g], 99)) for g in P.XRAY], 0)
        o = (Y > self.warm(X, R23["sterile"]["thermal_kev"]["value"])) & (Y < ray)
        self.f.append((X[o], Y[o], np.full(o.sum(), dx * dy / 16), np.zeros(o.sum())))
        x, dx = cells(*BOX["sub_gev"]["mass_mev"], 150 * fine)
        y, dy = cells(*BOX["sub_gev"]["sigma_e_cm2"], 240 * fine)
        X, Y = [t.ravel() for t in np.meshgrid(x, y, indexing="ij")]
        o = Y < np.interp(X, L.xe, np.minimum(L.e["claude"], 99))
        s, ds = cells(*BOX["sidm"]["sigma_over_m"], 2000 * fine)
        t = s < math.log10(R23["dark_sector"]["clusters"]["andrade"])
        self.f.append((np.r_[X[o], np.zeros(t.sum())], np.r_[Y[o], s[t]], np.r_[np.full(o.sum(), 0.5 * dx * dy / 36), np.full(t.sum(), 0.5 * ds / 4)], np.r_[np.zeros(o.sum()), np.ones(t.sum())]))
        self.w = [q[2] / q[2].sum() for q in self.f]
        self.open_share = [float(q[2].sum()) for q in self.f]
        self.z = z

    @staticmethod
    def warm(x, m):
        c = R23["sterile"]["shi_fuller"]
        return (math.log10(m / c["A"]) - c["a"] * x) / c["b"]

    def curves(self, v):
        """For each experiment: value c(x) such that the point is covered when y >= c (or, for 'below', y <= c); inf means not covered."""
        z, o = self.z, {}
        x, _, _, h = self.f[0]
        e = math.log10(R["xlzd_early_over_full"]["value"]) if v == "claude" else 0.0
        o["xlzd"] = heavy(z["darwin"], x) + e
        o["darkside"] = heavy(z["darkside"], x) + (math.log10(R["darkside_100_over_200"]["value"]) if v == "claude" else 0.0)
        a, b = np.log10(R["ctao"]["mass_gev"])
        o["ctao"] = np.where((h == 1) & (x >= a) & (x <= b), -np.inf, np.inf)
        x = self.f[1][0]
        c, A, D, M = math.log10(R["admx"]["coupling"]), R["admx"], R["dmradio"], R["madmax_announced"]
        band = lambda q: (x >= math.log10(q[0] * 1e-6)) & (x < math.log10(q[1] * 1e-6))  # noqa: E731
        o["admx"] = np.where(band(A["gemini_uev"] if v == "gemini" else A["g2_uev"]), c, np.inf)
        if v == "claude":
            o["admx_efr"] = np.where(band(A["efr_uev"]), c, np.inf)
        f = x - math.log10(D["ev_per_mhz"])
        lo, hi = np.log10(D["dfsz_mhz"])
        e1, e2 = np.log10(D["extended_mhz"])
        o["dmradio"] = np.where((f >= lo) & (f <= hi), math.log10(D["coupling"]), np.where((f >= e1) & (f < e2), math.log10(D["extended_g"]) - math.log10(R23["axion"]["g_over_c_m"]["value"]) - x, np.inf))
        o["madmax"] = np.where(band(M["mass_uev"]), math.log10(M["coupling"]), np.inf) if v == "gemini" else P.curve(z["madmax"], x, -5) - math.log10(R23["axion"]["g_over_c_m"]["value"]) - x
        o["elt"] = np.where(self.f[2][0] <= math.log10(R["ultralight_ev"]["elt"]) + 1e-9, -np.inf, np.inf)
        x = self.f[3][0]
        g = P.curve(z["xrism"], x + 3, -5)
        o["xrism"] = math.log10(2) + 2 * (g - 9) + 3 * (x + 3) - math.log10(64 * math.pi * P.HBAR_EV_S) - math.log10(R23["sterile"]["width"]["coefficient"]) - 5 * x
        o["warm"] = self.warm(x, R["warm_kev"][v])
        x, _, _, h = self.f[4]
        o["sidm"] = np.where(h == 1, math.log10(R["sidm_cm2_g"]["value"]), np.inf)
        k = R["skipper"]
        d = np.interp(x, self.L.xe, P.curve(np.array(R23["dark_sector"]["damicm_points_mev_cm2"]["points"], float), self.L.xe))
        gain = lambda kgyr: math.log10(kgyr * 365.25 / k["damicm_2025_kg_day"])  # noqa: E731
        o["oscura"] = np.where(h == 0, d - gain(k["oscura_kg_yr"]), np.inf)
        if v == "claude":
            o["damicm"] = np.where(h == 0, d - gain(k["damicm_full_kg_yr"]), np.inf)
        s = R23["dark_sector"]["xenonnt_200mev"]["value"]
        t = P.curve(self.L.z["xenon1t_e"], x) + math.log10(s) - float(P.curve(self.L.z["xenon1t_e"], np.array([math.log10(200)]))[0])
        o["xlzd_s2"] = np.where(h == 0, t - math.log10(R["xlzd_s2_gain"]["value"]), np.inf)
        return o

    def covered(self, k, c, shift=0.0):
        """Shift > 0 means a worse sensitivity, in dex of the experiment's own parameter."""
        x, y, _, _ = self.f[HOME[k]]
        if k == "warm":
            return y <= c - shift / R23["sterile"]["shi_fuller"]["b"]
        if k == "elt":
            return x <= math.log10(R["ultralight_ev"]["elt"]) - shift + 1e-9
        return y >= c + shift


def shifts(v):
    d = R["discovery_shift"]
    return {k: (math.log10(d[KIND[k]]) if v == "claude" and KIND[k] != "astro" else 0.0) for k in KIND}


def identify(o, C, p, v, rule, extra=None, drop=None):
    """Chance of identification D_i for each family. rule 'gemini' = his formula, 'product' = 1 - prod(1 - p_k d_k)."""
    s, pd = shifts(v), R["p_discovery"][v]
    miss, unreached, clean = [np.ones(len(w)) for w in o.w], [np.ones(len(w)) for w in o.w], [np.zeros(len(w), bool) for w in o.w]
    for k in C:
        if k == drop:
            continue
        i, c = HOME[k], o.covered(k, C[k], s[k] + (extra or {}).get(k, 0.0))
        q = pd["astro" if KIND[k] == "astro" else "clean"]
        miss[i] *= np.where(c, 1 - p[k] * q, 1)
        unreached[i] *= np.where(c, 1 - p[k], 1)
        clean[i] |= c & (KIND[k] != "astro")
    if rule == "product":
        return np.array([float(w @ (1 - m)) for w, m in zip(o.w, miss)])
    return np.array([float(w @ ((1 - u) * np.where(c, pd["clean"], pd["astro"]))) for w, u, c in zip(o.w, unreached, clean)])


def coverage(o, C, drop=()):
    g = []
    for i, w in enumerate(o.w):
        m = np.zeros(len(w), bool)
        for k in C:
            if HOME[k] == i and k not in drop:
                m |= o.covered(k, C[k])
        g.append(float(w @ m))
    return g


def summary(D, share, v):
    t = share * D
    s = float(t.sum())
    return {"D_family": dict(zip(FAM, D.tolist())), "D_part": s, "D_glob": s * R["particle_share"][v] + (R["gemini_pbh"] if v == "gemini" else 0.0), "share_of_discoveries": dict(zip(FAM, (t / s).tolist()))}


def main():
    o = Open()
    fine = Open(2)
    out = {"script": "scripts/70_tour24_projections_v44.py", "open_share": dict(zip(FAM, o.open_share)), "open_share_round23": dict(zip(FAM, [1 - f for f in o.L.fractions("claude")])), "versions": {}}
    for v in ("gemini", "claude"):
        C, p, sh = o.curves(v), R["p_reach"][v], SHARE[v]
        rule = "gemini" if v == "gemini" else "product"
        D = identify(o, C, p, v, rule)
        q = summary(D, sh, v)
        q["coverage"] = dict(zip(FAM, coverage(o, C)))
        q["coverage_alone"] = {k: float(o.w[HOME[k]] @ o.covered(k, C[k])) for k in C}
        s = shifts(v)
        q["discovery_zone_alone"] = {k: float(o.w[HOME[k]] @ o.covered(k, C[k], s[k])) for k in C}
        q["finer_grid"] = summary(identify(fine, fine.curves(v), p, v, rule), sh, v)["D_part"]
        q["other_rule"] = summary(identify(o, C, p, v, "product" if rule == "gemini" else "gemini"), sh, v)
        q["uniform_50"] = summary(identify(o, C, {k: 0.5 for k in C}, v, rule), sh, v)
        q["ceiling"] = summary(identify(o, C, {k: 1.0 for k in C}, v, rule), sh, v)
        q["loss_without"] = {k: q["D_part"] - float(sh @ identify(o, C, p, v, rule, drop=k)) for k in C}
        out["versions"][v] = q
    # crossed: his chances and dates replaced by mine, one ingredient at a time
    Cg, Cc, pg, pc = o.curves("gemini"), o.curves("claude"), R["p_reach"]["gemini"], R["p_reach"]["claude"]
    pm = {k: pc[k] for k in Cg}
    out["crossed"] = {"gemini_with_claude_p": summary(identify(o, Cg, pm, "gemini", "gemini"), SHARE["gemini"], "gemini"),
                      "gemini_with_claude_shares": summary(identify(o, Cg, pg, "gemini", "gemini"), SHARE["claude"], "gemini"),
                      "claude_with_exclusion_zones": summary(identify(o, Cc, pc, "claude", "product", extra={k: -s for k, s in shifts("claude").items()}), SHARE["claude"], "claude")}
    q, rng = R["random"], np.random.default_rng(24)
    out["random"] = {}
    for v in ("gemini", "claude"):
        C, p, r = o.curves(v), R["p_reach"][v], []
        for _ in range(q["n"]):
            pp = {k: 1 / (1 + math.exp(-(math.log(p[k] / (1 - p[k])) + q["logit_sigma"] * rng.standard_normal()))) for k in C}
            ex = {k: (q["coupling_sigma_dex"] if KIND[k] == "coupling" else q["curve_sigma_dex"]) * rng.standard_normal() for k in C}
            sh = rng.dirichlet(q["dirichlet"] * SHARE[v])
            t = sh * identify(o, C, pp, v, "gemini" if v == "gemini" else "product", extra=ex)
            r.append(np.r_[t.sum() * R["particle_share"][v] + (R["gemini_pbh"] if v == "gemini" else 0), t / t.sum()])
        r = np.array(r)
        out["random"][v] = {"D_glob_p10_p50_p90": np.percentile(r[:, 0], (10, 50, 90)).tolist(), "first": {k: float(np.mean(np.argmax(r[:, 1:], 1) == i)) for i, k in enumerate(FAM)}}
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(*sys.argv[2:4])
        sys.exit()
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))
