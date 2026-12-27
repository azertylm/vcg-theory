#!/usr/bin/env python3
"""Note V44, tour 23 : quelle particule ? Part de chaque famille déjà exclue par les limites publiées (section 48).

    python scripts/68_tour23_particules_v44.py convert AXIONLIMITS NEUTRINOFOG S2ONLY   # copie compacte des courbes publiques
    python scripts/68_tour23_particules_v44.py                                          # environ 30 s
Sortie : results/tour23_particules_v44.json

Chaque boîte est log-uniforme : la fraction exclue est la part de l'aire (en décades) située au-dessus des limites. Aucune donnée n'est
ajustée ici. Les courbes de LZ, SENSEI et DAMIC-M sont reconstruites (voir data/literature/paris_v44.yaml, bloc round23).
"""
import csv
import json
import math
import os
import sys

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FP = os.path.join(BASE, "data", "literature", "particles_2026.npz")
OUT = os.path.join(BASE, "results", "tour23_particules_v44.json")
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R = yaml.safe_load(fh)["round23"]
FAM = tuple(R["families"])
BOX = R["boxes_log10"]
HALO = ("ADMX ADMX2018 ADMX2019_1 ADMX2019_2 ADMX2021 ADMX2024 ADMX2025 ADMX_Sidecar ADMX_Sidecar_AC ADMX_Sidecar_JTWPA CAPP-1 CAPP-2 CAPP-3 CAPP-4 CAPP-5 CAPP-6 "
        "CAPP-7 CAPP-8 CAPP-9 CAPP-MAX CAST-CAPP HAYSTAC HAYSTAC_PhaseI HAYSTAC_PhaseII_ab HAYSTAC_PhaseII_cd RBF_UF_Haloscopes ORGAN ORGAN-1a ORGAN-1b ORGAN-Q QUAX QUAX2 "
        "QUAX3 QUAX4 QUAX5 RADES RADES2 TASEH GrAHal MADMAX").split()
XRAY = ("XMM-Newton", "NuSTAR", "eROSITA", "INTEGRAL")
HBAR_EV_S = 6.582119569e-16


def read(path):
    o = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for ln in fh:
            q = ln.split("#")[0].replace(",", " ").split()
            try:
                o.append([float(q[0]), float(q[1])])
            except (ValueError, IndexError):
                pass
    return np.array(o)


def convert(ax, nf, s2):
    p = os.path.join(ax, "limit_data", "AxionPhoton")
    o = {"halo_" + f: read(os.path.join(p, f + ".txt")) for f in HALO}
    o["CAST"] = read(os.path.join(p, "CAST.txt"))
    o["combined"] = read(os.path.join(p, "Haloscopes_Combined_microeV-meV.txt"))
    for f in XRAY:
        d = read(os.path.join(p, f + ".txt"))
        d = d[np.argsort(d[:, 0], kind="stable")]
        o["xray_" + f] = d[:: max(1, len(d) // 2500)] if len(d) > 2500 else d
    o["spins"] = read(os.path.join(ax, "limit_data", "fa", "BlackHoleSpins_Witte.txt"))
    o["xenon1t_si"] = read(os.path.join(nf, "data", "WIMPLimits", "SI", "XENON1T-2018.txt"))
    with open(os.path.join(s2, "limits", "5d_results_dmelectron.csv"), encoding="utf-8") as fh:
        o["xenon1t_e"] = np.array([[float(r["mass_gev"]) * 1e3, float(r["limit_cm2"])] for r in csv.DictReader(fh)])
    np.savez_compressed(FP, **o)


def curve(d, x, cut=None):
    """log10 of a limit at log10 mass x, log-log interpolation, +inf outside the published range (and where the file marks 'no limit')."""
    d = d[np.argsort(d[:, 0], kind="stable")]
    y = np.interp(x, np.log10(d[:, 0]), np.log10(d[:, 1]), left=np.inf, right=np.inf)
    return y if cut is None else np.where(y > cut, np.inf, y)


def above(lim, lo, hi):
    """Share of the interval [lo, hi] above the limit."""
    return np.clip((hi - np.maximum(lim, lo)) / (hi - lo), 0, 1)


def grid(b, n=20001):
    return np.linspace(b[0], b[1], n)


class Limits:
    def __init__(self):
        z = np.load(FP)
        self.z = {k: z[k] for k in z.files}
        w = R["wimp"]
        self.xw = grid(BOX["wimp"]["mass_gev"])
        s = self.z["xenon1t_si"]
        lz = curve(s, self.xw)
        top = np.log10(s[:, 0].max())
        lz = np.where(self.xw > top, np.interp(top, *np.log10(s[np.argsort(s[:, 0])]).T) + self.xw - top, lz)       # proportional to the mass above the published range
        lz = lz + math.log10(w["lz"]["sigma_40gev"]) - float(curve(s, np.array([math.log10(40)]))[0])
        a, b = np.log10(w["lz"]["mass_range_gev"])
        self.lz = np.where((self.xw >= a - 1e-9) & (self.xw <= b + 1e-9), lz, np.inf)
        p = np.array(w["low_mass"]["points_gev_cm2"] + [[w["lz"]["mass_range_gev"][0], 10 ** float(self.lz[np.argmax(np.isfinite(self.lz))])]])
        self.low = curve(p, self.xw)
        self.fermi = math.log10(w["fermi"]["max_mass_gev"])
        self.xa = grid(BOX["axion"]["mass_ev"], 40001)
        self.xh = np.arange(-6, -4, 5e-5)                            # fine grid for the narrow haloscope bands
        self.gc = math.log10(R["axion"]["g_over_c_m"]["value"])
        self.halo = np.min([curve(self.z["halo_" + f], self.xh, -5) for f in HALO], 0) - self.gc - self.xh
        self.halo_combined = curve(self.z["combined"], self.xh, -5) - self.gc - self.xh
        self.cast = curve(self.z["CAST"], self.xa) - self.gc - self.xa
        q = curve(np.maximum(self.z["spins"], 1e-40), self.xa)
        self.spins = np.isfinite(q) & (self.xa - math.log10(5.691e6) < q)
        self.xs = grid(BOX["sterile"]["mass_kev"])
        self.xray = {}
        for f in XRAY:
            g = curve(self.z["xray_" + f], self.xs + 3, -5)
            ga = 2 * (g - 9) + 3 * (self.xs + 3) - math.log10(64 * math.pi * HBAR_EV_S)                                # ALP width in 1/s
            self.xray[f] = math.log10(2) + ga - math.log10(R["sterile"]["width"]["coefficient"]) - 5 * self.xs         # two photons against one
        self.xe = grid(BOX["sub_gev"]["mass_mev"])
        d = R["dark_sector"]
        x1 = curve(self.z["xenon1t_e"], self.xe)
        shift = math.log10(d["xenonnt_200mev"]["value"]) - float(curve(self.z["xenon1t_e"], np.array([math.log10(200)]))[0])
        self.e = {"gemini": np.minimum(x1, curve(np.array(d["sensei_points_mev_cm2"]["points"], float), self.xe)),
                  "claude": np.minimum(x1 + shift, curve(np.array(d["damicm_points_mev_cm2"]["points"], float), self.xe))}

    def wimp(self, v, floor=None, s_wave=None):
        lo, hi = BOX["wimp"]["sigma_si_cm2"]
        s = BOX["wimp"]["s_wave_share"] if s_wave is None else s_wave
        k = above(self.lz if v == "gemini" else np.minimum(self.lz, self.low), lo if floor is None else floor, hi)
        return float(np.mean((1 - s) * k + s * np.where(self.xw < self.fermi, 1.0, k)))

    def axion(self, v="", cmin=None, sn=True, spins=False, halo=True, cast=True):
        a, b = np.log10(BOX["axion"]["coupling"])
        a = a if cmin is None else cmin
        k = above(self.cast, a, b) if cast else np.zeros(len(self.xa))
        if sn:
            k = np.where(self.xa > math.log10(R["axion"]["sn1987a_mass_ev"]["value"]), 1.0, k)
        if spins:
            k = np.where(self.spins, 1.0, k)
        h = float(np.sum(above(self.halo, a, b)) * (self.xh[1] - self.xh[0]) / (self.xa[-1] - self.xa[0])) if halo else 0.0
        return float(np.mean(k)) + h                                 # haloscopes and the other bounds do not overlap (checked in checks())

    def ultralight(self, v="", top=None, which=None):
        lo, hi = BOX["ultralight"]["mass_ev"]
        hi = hi if top is None else top
        u = R["ultralight"]
        f = [min(max((math.log10(u[k]["value"]) - lo) / (hi - lo), 0), 1) for k in ("lyman_alpha_ev", "dwarfs_ev")]
        return float(np.mean(f)) if which is None else f[which]

    def sterile(self, v, floor=None, mode=None):
        lo, hi = BOX["sterile"]["sin2_2theta"]
        lo = lo if floor is None else floor
        q = R["sterile"]
        mode = mode or {"gemini": "literal", "claude": "shi_fuller"}[v]
        x = np.min([self.xray[f] for f in (XRAY[:2] if v == "gemini" else XRAY)], 0)
        if mode != "shi_fuller":
            m = math.log10(q["thermal_kev"]["value"] if mode == "literal" else q["dodelson_widrow_kev"]["value"])
            return float(np.mean(np.where(self.xs < m, 1.0, above(x, lo, hi))))
        c = q["shi_fuller"]                                          # excluded below the mixing where m_th reaches the bound, and above the X-ray limit
        t = (math.log10(q["thermal_kev"]["value"] / c["A"]) - c["a"] * self.xs) / c["b"]
        warm = np.clip((np.minimum(t, hi) - lo) / (hi - lo), 0, 1)
        both = np.clip((np.minimum(t, hi) - np.maximum(x, lo)) / (hi - lo), 0, 1)
        return float(np.mean(warm + above(x, lo, hi) - both))

    def dark(self, v, floor=None, smin=None, part=None):
        lo, hi = BOX["sub_gev"]["sigma_e_cm2"]
        e1 = float(np.mean(above(self.e[v], lo if floor is None else floor, hi)))
        a, b = BOX["sidm"]["sigma_over_m"]
        a = a if smin is None else smin
        c = R["dark_sector"]["clusters"]
        f = [min(max((b - math.log10(c[k])) / (b - a), 0), 1) for k in ("andrade", "sagunski")]
        e2 = float(np.mean(f)) if v == "gemini" else f[0]
        return {None: 0.5 * (e1 + e2), "e1": e1, "e2": e2}[part]

    def fractions(self, v, edges=None):
        """edges: shifts (dex) of the invisible edge of each box, in the order wimp, axion, ultralight, sterile, sub-GeV, SIDM."""
        d = np.zeros(6) if edges is None else edges
        return [self.wimp(v, BOX["wimp"]["sigma_si_cm2"][0] - d[0]), self.axion(v, math.log10(BOX["axion"]["coupling"][0]) - d[1]), self.ultralight(v, BOX["ultralight"]["mass_ev"][1] + d[2]),
                self.sterile(v, BOX["sterile"]["sin2_2theta"][0] - d[3]), self.dark(v, BOX["sub_gev"]["sigma_e_cm2"][0] - d[4], BOX["sidm"]["sigma_over_m"][0] - d[5])]


def update(prior, kappa, f):
    w = np.asarray(prior, float) * (1 - np.asarray(kappa) * np.asarray(f))
    return (100 * w / w.sum()).tolist()


def checks(L):
    a, b = np.log10(BOX["axion"]["coupling"])
    c = float(np.sum(above(L.halo_combined, a, b)) * 5e-5 / 10)
    i = int(np.argmin(np.abs(L.xw - math.log10(40))))
    return {"haloscope_share_from_files": L.axion(sn=False, cast=False), "haloscope_share_from_published_combination": c,
            "cast_share_in_haloscope_range": float(np.max(above(L.cast, a, b)[L.xa < -4])), "lz_at_40gev": 10 ** float(L.lz[i]),
            "gemini_formula": {"with_his_fractions": update(R["prior"]["gemini"], R["kappa"]["gemini"], [.60, .11, .72, .74, .38]), "his_bets": [27, 36]},
            "xray_at_7.1kev": {f: 10 ** float(np.interp(math.log10(7.1), L.xs, L.xray[f])) for f in XRAY[:3]}}


def random_boxes(L):
    q = R["random_boxes"]
    rng = np.random.default_rng(23)
    s = np.array([1, q["coupling_sigma_dex"], 1, 1, 1, 1]) * q["edge_sigma_dex"]
    o = {}
    E = rng.standard_normal((q["n"], 6)) * s
    for v in ("gemini", "claude"):
        F = np.array([L.fractions(v, e) for e in E])
        for mode in ("boxes_only", "boxes_and_prior"):
            P = np.array(R["prior"][v], float) / 100
            pr = np.tile(P, (q["n"], 1)) if mode == "boxes_only" else rng.dirichlet(q["dirichlet"] * P, q["n"])
            w = pr * (1 - np.array(R["kappa"][v]) * F)
            w = 100 * w / w.sum(1, keepdims=True)
            o[f"{v}_{mode}"] = {"first": {k: float(np.mean(np.argmax(w, 1) == i)) for i, k in enumerate(FAM)},
                                "p10_p50_p90": {k: np.percentile(w[:, i], (10, 50, 90)).tolist() for i, k in enumerate(FAM)}}
    return o


def main():
    L = Limits()
    out = {"script": "scripts/68_tour23_particules_v44.py", "checks": checks(L), "versions": {}}
    for v in ("gemini", "claude"):
        f, k, p = L.fractions(v), R["kappa"][v], R["prior"][v]
        s = [1 - a * b for a, b in zip(k, f)]
        w = L.fractions(v, np.array([2, 1, 2, 2, 2, 2.0]))
        out["versions"][v] = {"fractions": dict(zip(FAM, f)), "posterior": dict(zip(FAM, update(p, k, f))), "survival": dict(zip(FAM, s)), "survival_axion_over_wimp": s[1] / s[0],
                              "parts": {"sub_gev": L.dark(v, part="e1"), "sidm": L.dark(v, part="e2"), "lyman_alpha": L.ultralight(which=0), "dwarfs": L.ultralight(which=1), "wimp_no_s_wave": L.wimp(v, s_wave=0.0),
                                        "wimp_all_s_wave": L.wimp(v, s_wave=1.0)},
                              "wide_boxes": {"fractions": dict(zip(FAM, w)), "posterior": dict(zip(FAM, update(p, k, w)))}}

        def swap(i, x, f=f, p=p, k=k):
            g = list(f)
            g[i] = x
            return {"fraction": x, "posterior": dict(zip(FAM, update(p, k, g)))}
        out["versions"][v]["controls"] = {"wimp_no_s_wave": swap(0, L.wimp(v, s_wave=0.0)), "wimp_all_s_wave": swap(0, L.wimp(v, s_wave=1.0)), "axion_without_sn1987a": swap(1, L.axion(sn=False)),
                                          "axion_with_black_hole_spins": swap(1, L.axion(spins=True)), "axion_haloscopes_only": swap(1, L.axion(sn=False, cast=False)),
                                          "sterile_no_resonance": swap(3, L.sterile(v, mode="dodelson_widrow")), "sterile_other_reading": swap(3, L.sterile(v, mode="shi_fuller" if v == "gemini" else "literal"))}
    out["crossed"] = {"claude_prior_and_rule_on_gemini_limits": dict(zip(FAM, update(R["prior"]["claude"], R["kappa"]["claude"], L.fractions("gemini")))),
                      "gemini_prior_and_rule_on_updated_limits": dict(zip(FAM, update(R["prior"]["gemini"], R["kappa"]["gemini"], L.fractions("claude"))))}
    out["random"] = random_boxes(L)
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(*sys.argv[2:5])
        sys.exit()
    o = main()
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1, ensure_ascii=False)
    print(json.dumps(o, indent=1, ensure_ascii=False))
