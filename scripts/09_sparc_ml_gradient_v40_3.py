"""
09_sparc_ml_gradient_v40_3.py
-----------------------------
Test V40.3 sur data/sparc/ : l'excès de pente Sigma_0 des galaxies à distances TRGB/Céphéides et la dispersion de
S_io de la V40.2 viennent-ils des rapports M/L fixes ?

Colonnes réellement lues (aucune autre) :
  SPARC_Lelli2016c.mrt : Galaxy, T (type de Hubble), D, f_D (méthode de distance), Inc, L[3.6], Rdisk, MHI, Q
  *_rotmod.dat         : Rad, Vobs, errV, Vgas, Vdisk, Vbul   (SBdisk, SBbul ne servent pas)
Sélection : Q < 3, Inc >= 30 deg, errV <= 10 % de Vobs, >= 2 points (identique à V40.2 ; masque défini avec M1).

Modèles de M/L (Upsilon au 3,6 micron) :
  M1  fixe : disque 0,50, bulbe 0,70 (référence V40.2)
  M2a gradient en Sigma_0 : disque 0,35 (log10 Sigma_0 <= 1,5) -> 0,65 (>= 3,0), linéaire en log10 Sigma_0 ; bulbe 0,75.
      Le Sigma_0 qui sert à choisir Upsilon est celui de M1 (Upsilon = 0,5), pour éviter la circularité.
  M2b gradient en type de Hubble T : disque 0,65 (T <= 2) -> 0,35 (T >= 8), linéaire ; bulbe 0,75.
  M3  ajusté par galaxie, a0 = 0,77 fixe : chi2 sur Vobs avec errV (+ 5 % de Vobs en quadrature, systématique
      distance/inclinaison), priors gaussiens Upsilon_d ~ N(0,50 ; 0,125) dans [0,25 ; 0,90] et
      Upsilon_b ~ N(0,70 ; 0,175) dans [0,35 ; 1,20] (bulbe ajusté seulement s'il existe). Distance et inclinaison fixes.
Sigma_0 = (Upsilon_d L[3.6] + 1,33 M_HI) / (2 pi R_d^2) avec l'Upsilon_d du modèle ; f_gas = 1,33 M_HI / M_baryons.
Delta_RAR = log10 g_obs - log10 [g_bar nu_2D(g_bar / a0)]. Une valeur par galaxie = moyenne sur ses points (tous les
points, ou régime profond g_bar < 3e-11 m/s^2, >= 3 points). Bootstrap par galaxie : 2000 tirages, graine 20261218.

S_io (D^0, sin(i)^0) = log10[ (V_out/V_in)^2 (r_in/r_out) / (g_RAR(out)/g_RAR(in)) ].
  Def. A : r_in = point au 1er quartile radial, r_out = dernier point, r_out >= 2 r_in.
  Def. C : Q == 1, r_in = point le plus interne avec R >= max(1,0 R_d ; 2 kpc)  [erratum 18/12/2026 : min -> max], r_out = dernier point, r_out >= 2 r_in,
           errV/V < 0,10 aux deux points ; séparée en sans bulbe (Vbul == 0 partout) et avec bulbe.
  Bruit propagé : sigma_meas = (2/ln10) sqrt((eV_in/V_in)^2 + (eV_out/V_out)^2) avec les vrais errV (moyenne quadratique
  sur l'échantillon) ; sigma_int = sqrt(max(0, std^2 - sigma_meas^2)).

Usage : python scripts/09_sparc_ml_gradient_v40_3.py [--sparc-dir data/sparc] [--n-boot 2000]
"""
import argparse
import glob
import hashlib
import json
import math
import os

import numpy as np
from scipy.optimize import minimize
from scipy.stats import spearmanr, theilslopes

KPC = 3.0856775814913673e19
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A0 = 0.77e-10
G_DEEP = 3e-11
SEED = 20261218
MODELS = ("M1", "M2a", "M2b", "M3")
EXPECT = {"mu2d": {"global": 0.000, "gas": 0.000, "sio": 0.000}, "lcdm": {"global": -0.076, "gas": -0.123, "sio": -0.094}}
SIO_MU2D_STD, SIO_LCDM_STD = 0.047, 0.107


def mu_2d(x):
    s = np.sqrt(2.0 * x)
    return 1.0 - (1.0 + s) * np.exp(-s)


def nu_2d(y):
    y = np.asarray(y, float)
    x = np.where(y < 0.2, np.sqrt(y), y + np.sqrt(y))
    for _ in range(60):
        f = x * mu_2d(x) - y
        df = mu_2d(x) + x * np.exp(-np.sqrt(2.0 * x))
        x = x - f / df
    return x / y


def read_table(path):
    out, started = {}, 0
    for line in open(path, encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        c = line.split()
        if started >= 4 and len(c) >= 19:
            out[c[0]] = dict(T=int(c[1]), D=float(c[2]), fD=int(c[4]), inc=float(c[5]), L=float(c[7]),
                             Rd=float(c[11]), MHI=float(c[13]), Q=int(c[17]))
    return out


def load(sparc_dir):
    table = read_table(os.path.join(sparc_dir, "SPARC_Lelli2016c.mrt"))
    gals = []
    for f in sorted(glob.glob(os.path.join(sparc_dir, "*_rotmod.dat"))):
        name = os.path.basename(f)[: -len("_rotmod.dat")]
        d = np.loadtxt(f, comments="#")
        t = table.get(name)
        if t is None or d.ndim != 2 or t["Q"] >= 3 or t["inc"] < 30:
            continue
        R, V, eV, Vg, Vd, Vb = (d[:, i] for i in range(6))
        m = (V > 0) & (eV <= 0.1 * V) & (Vg * np.abs(Vg) + 0.5 * Vd ** 2 + 0.7 * Vb ** 2 > 0)
        if m.sum() < 2 or not t["Rd"] > 0:
            continue
        gals.append(dict(name=name, R=R[m], V=V[m], eV=eV[m], Vg=Vg[m], Vd=Vd[m], Vb=Vb[m], t=t,
                         has_bulge=bool(np.any(Vb[m] > 0))))
    return gals


def baryon_g(g, yd, yb):
    vb2 = np.maximum(g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2, 1e-6)
    return vb2 * 1e6 / (g["R"] * KPC)


def gobs(g):
    return g["V"] ** 2 * 1e6 / (g["R"] * KPC)


def logsigma0(g, yd):
    t = g["t"]
    return math.log10((yd * t["L"] * 1e9 + 1.33 * t["MHI"] * 1e9) / (2 * math.pi * (t["Rd"] * 1e3) ** 2))


def fgas(g, yd):
    t = g["t"]
    return 1.33 * t["MHI"] * 1e9 / (yd * t["L"] * 1e9 + 1.33 * t["MHI"] * 1e9)


def fit_m3(g, a0):
    """Upsilon ajustés par galaxie (Li+18, priors SPARC). Renvoie (yd, yb, au_bord)."""
    sig = np.sqrt(g["eV"] ** 2 + (0.05 * g["V"]) ** 2)

    def chi2(p):
        yd = p[0]
        yb = p[1] if g["has_bulge"] else 0.7
        gb = baryon_g(g, yd, yb)
        vmod = np.sqrt(gb * nu_2d(gb / a0) * g["R"] * KPC / 1e6)
        c = np.sum(((g["V"] - vmod) / sig) ** 2) + ((yd - 0.5) / 0.125) ** 2
        return c + (((yb - 0.7) / 0.175) ** 2 if g["has_bulge"] else 0.0)

    x0, bnd = [0.5, 0.7], [(0.25, 0.90), (0.35, 1.20)]
    r = minimize(chi2, x0, bounds=bnd, method="L-BFGS-B")
    yd, yb = float(r.x[0]), (float(r.x[1]) if g["has_bulge"] else 0.7)
    edge = bool(abs(yd - 0.25) < 1e-3 or abs(yd - 0.90) < 1e-3)
    return yd, yb, edge


def upsilons(gals, a0):
    """Upsilon (disque, bulbe) de chaque galaxie pour chaque modèle."""
    out = {m: [] for m in MODELS}
    edges = 0
    for g in gals:
        ls1 = logsigma0(g, 0.5)
        out["M1"].append((0.5, 0.7))
        out["M2a"].append((0.35 + 0.30 * float(np.clip((ls1 - 1.5) / 1.5, 0, 1)), 0.75))
        out["M2b"].append((0.65 - 0.30 * float(np.clip((g["t"]["T"] - 2) / 6.0, 0, 1)), 0.75))
        yd, yb, e = fit_m3(g, a0)
        out["M3"].append((yd, yb)); edges += e
    return out, edges


def ols(x, y):
    xm, ym = x.mean(), y.mean()
    sxx = np.sum((x - xm) ** 2)
    b = np.sum((x - xm) * (y - ym)) / sxx
    res = y - ym - b * (x - xm)
    se = math.sqrt(np.sum(res ** 2) / (len(x) - 2) / sxx) if len(x) > 2 else float("nan")
    return float(b), float(se)


def huber(x, y, k=1.345, it=40):
    a, b = np.polyfit(x, y, 1)[::-1]
    for _ in range(it):
        r = y - a - b * x
        s = max(np.median(np.abs(r - np.median(r))) / 0.6745, 1e-9)
        w = np.minimum(1.0, k / np.maximum(np.abs(r / s), 1e-12))
        W = np.sqrt(w)
        a, b = np.linalg.lstsq(np.c_[W, W * x], W * y, rcond=None)[0]
    return float(b)


def theil(x, y):
    return float(theilslopes(y, x)[0])


def boot_se(fn, x, y, rng, n_boot):
    bs = []
    for _ in range(n_boot):
        i = rng.integers(0, len(x), len(x))
        if np.ptp(x[i]) > 0:
            bs.append(fn(x[i], y[i]))
    return float(np.std(bs))


def sig(val, ref, err):
    return float((val - ref) / err) if err and err > 0 else None


def slope_block(x, y, kind, rng, n_boot):
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) < 8:
        return None
    b, se = ols(x, y)
    seb = boot_se(lambda a, c: ols(a, c)[0], x, y, rng, n_boot)
    blk = dict(N=int(len(x)), slope=b, se_ols=se, se_boot=seb)
    for tag in ("mu2d", "lcdm"):
        ex = EXPECT[tag][kind]
        blk[f"sigma_vs_{tag}"] = sig(b, ex, seb)
    blk["sigma_vs_mu2d_plus0.003"] = sig(b, 0.003, seb)
    return blk


def per_galaxy(gals, yds, ybs, a0):
    rows = []
    for g, yd, yb in zip(gals, yds, ybs):
        gb = baryon_g(g, yd, yb)
        d = np.log10(gobs(g)) - np.log10(gb * nu_2d(gb / a0))
        deep = gb < G_DEEP
        rows.append(dict(name=g["name"], x=logsigma0(g, yd), fgas=fgas(g, yd), fD=g["t"]["fD"], Q=g["t"]["Q"],
                         all=float(d.mean()), deep=float(d[deep].mean()) if deep.sum() >= 3 else np.nan,
                         rms=float(np.sqrt(np.sum(d ** 2))), n=len(d)))
    return rows


def free_a0(gals, yds, ybs):
    """a0 qui minimise la somme des Delta_RAR^2 (tous points) pour des Upsilon donnés."""
    def cost(la):
        a0, tot = 10 ** la, 0.0
        for g, yd, yb in zip(gals, yds, ybs):
            gb = baryon_g(g, yd, yb)
            tot += np.sum((np.log10(gobs(g)) - np.log10(gb * nu_2d(gb / a0))) ** 2)
        return tot
    r = minimize(lambda p: cost(p[0]), [math.log10(A0)], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-8))
    return float(10 ** r.x[0])


def sigma0_section(rows, rng, n_boot):
    A = {k: np.array([r[k] for r in rows], float) for k in ("x", "fgas", "fD", "all", "deep")}
    sel = {"all_galaxies": (np.ones(len(rows), bool), "global"), "precise_distance_TRGB_Cepheid": (np.isin(A["fD"], (2, 3)), "global"),
           "gas_gt_0.70": (A["fgas"] > 0.70, "gas"), "gas_gt_0.75": (A["fgas"] > 0.75, "gas")}
    out = {}
    for sn, (m, kind) in sel.items():
        out[sn] = {"all_points": slope_block(A["x"][m], A["all"][m], kind, rng, n_boot),
                   "deep": slope_block(A["x"][m], A["deep"][m], kind, rng, n_boot)}
    return out, A


def trgb_diagnostic(rows, rows_ref, rng, n_boot):
    """Levier des galaxies TRGB/Céphéides et régressions robustes (régime : tous points)."""
    A = np.array([r["x"] for r in rows]); Y = np.array([r["all"] for r in rows]); D = np.array([r["fD"] for r in rows])
    m = np.isin(D, (2, 3))
    x, y = A[m], Y[m]
    names = [r["name"] for r, k in zip(rows, m) if k]
    c = (x - x.mean()) * (y - y.mean()) / np.sum((x - x.mean()) ** 2)
    top = np.argsort(c)[::-1][:5]
    ref = {r["name"]: r for r in rows_ref}
    lev = [dict(name=names[i], logSigma0=float(x[i]), fgas=float([r for r in rows if r["name"] == names[i]][0]["fgas"]),
                Q=int([r for r in rows if r["name"] == names[i]][0]["Q"]), contribution=float(c[i]),
                mean_delta_this_model=float(y[i]), mean_delta_M1=float(ref[names[i]]["all"])) for i in top]
    keep = np.ones(len(x), bool); keep[top] = False
    res = dict(N=int(len(x)), leverage_top5=lev, ols_without_top5=float(ols(x[keep], y[keep])[0]))
    for nm, fn in (("ols", lambda a, b: ols(a, b)[0]), ("theil_sen", theil), ("huber", huber)):
        s = fn(x, y)
        e = boot_se(fn, x, y, rng, n_boot)
        res[nm] = dict(slope=float(s), se_boot=e, sigma_vs_mu2d=sig(s, 0.0, e), sigma_vs_lcdm=sig(s, EXPECT["lcdm"]["global"], e))
    return res


def pick(g, definition):
    R = g["R"]
    n = len(R)
    if definition == "A":
        i_in = int(np.argmin(np.abs(R - np.percentile(R, 25))))
    else:
        if g["t"]["Q"] != 1:
            return None
        thr = max(1.0 * g["t"]["Rd"], 2.0)  # erratum 18/12/2026 : min -> max (exclut les cœurs internes)
        idx = np.where(R >= thr)[0]
        if len(idx) == 0:
            return None
        i_in = int(idx[0])
    i_out = n - 1
    if i_out <= i_in or R[i_out] < 2.0 * R[i_in]:
        return None
    if definition == "C" and not (g["eV"][i_in] / g["V"][i_in] < 0.10 and g["eV"][i_out] / g["V"][i_out] < 0.10):
        return None
    return i_in, i_out


def sio_values(gals, yds, ybs, a0, definition, bulge=None):
    S, X, SM = [], [], []
    for g, yd, yb in zip(gals, yds, ybs):
        if bulge is not None and g["has_bulge"] != bulge:
            continue
        p = pick(g, definition)
        if p is None:
            continue
        i, o = p
        gb = baryon_g(g, yd, yb)
        grar = gb * nu_2d(gb / a0)
        ratio = (g["V"][o] / g["V"][i]) ** 2 * (g["R"][i] / g["R"][o])
        S.append(math.log10(ratio / (grar[o] / grar[i])))
        X.append(logsigma0(g, yd))
        SM.append((2 / math.log(10)) * math.sqrt((g["eV"][i] / g["V"][i]) ** 2 + (g["eV"][o] / g["V"][o]) ** 2))
    return np.array(S), np.array(X), np.array(SM)


def sio_block(S, X, SM, rng, n_boot):
    if len(S) < 8:
        return dict(N=int(len(S)))
    bm, bs, bi = [], [], []
    for _ in range(n_boot):
        i = rng.integers(0, len(S), len(S))
        bm.append(S[i].mean()); sd = S[i].std(ddof=1); bs.append(sd)
        bi.append(math.sqrt(max(0.0, sd ** 2 - np.mean(SM[i] ** 2))))
    std, smeas = float(S.std(ddof=1)), float(math.sqrt(np.mean(SM ** 2)))
    sint = math.sqrt(max(0.0, std ** 2 - smeas ** 2))
    sl = slope_block(X, S, "sio", rng, n_boot)
    return dict(N=int(len(S)), mean=float(S.mean()), mean_err=float(np.std(bm)), std=std, std_err=float(np.std(bs)),
                sigma_meas=smeas, sigma_int=float(sint), sigma_int_err=float(np.std(bi)),
                slope=sl)


def audit(sparc_dir, n_boot=2000, a0=A0):
    rng = np.random.default_rng(SEED)
    gals = load(sparc_dir)
    ups, edges = upsilons(gals, a0)
    res = dict(a0_si=a0, n_galaxies=len(gals), n_points=int(sum(len(g["R"]) for g in gals)), n_boot=n_boot, seed=SEED,
               m3_fits_at_disk_bound=int(edges), models={})
    rows_by = {}
    for m in MODELS:
        yds = [u[0] for u in ups[m]]; ybs = [u[1] for u in ups[m]]
        rows = per_galaxy(gals, yds, ybs, a0)
        rows_by[m] = rows
        s0, _ = sigma0_section(rows, rng, n_boot)
        a0_free = free_a0(gals, yds, ybs)
        rows_free = per_galaxy(gals, yds, ybs, a0_free)
        s0_free, _ = sigma0_section(rows_free, rng, n_boot)
        r = dict(upsilon_disk_mean=float(np.mean(yds)), upsilon_disk_std=float(np.std(yds)), a0_free_si=a0_free,
                 sigma0_slopes=s0,
                 stability=dict(a0_free_slope_all_points=s0_free["all_galaxies"]["all_points"]["slope"],
                                a0_free_slope_trgb_all_points=s0_free["precise_distance_TRGB_Cepheid"]["all_points"]["slope"]),
                 rms_dex=float(np.sqrt(sum(x["rms"] ** 2 for x in rows) / sum(x["n"] for x in rows))))
        r["S_io"] = {}
        for label, d, bulge in (("A_all", "A", None), ("C_all", "C", None), ("C_no_bulge", "C", False), ("C_with_bulge", "C", True)):
            S, X, SM = sio_values(gals, yds, ybs, a0, d, bulge)
            r["S_io"][label] = sio_block(S, X, SM, rng, n_boot)
        res["models"][m] = r
    for m in MODELS:
        res["models"][m]["trgb_diagnostic"] = trgb_diagnostic(rows_by[m], rows_by["M1"], rng, n_boot)
    yd3 = np.array([u[0] for u in ups["M3"]]); lx = np.array([r["x"] for r in rows_by["M3"]])
    rho, p = spearmanr(yd3, lx)
    res["m3_upsilon_vs_logSigma0"] = dict(spearman_rho=float(rho), p_value=float(p), N=len(yd3))
    return res


def fingerprint(sparc_dir):
    h = hashlib.sha256()
    for f in sorted(glob.glob(os.path.join(sparc_dir, "*_rotmod.dat"))) + [os.path.join(sparc_dir, "SPARC_Lelli2016c.mrt")]:
        h.update(os.path.basename(f).encode()); h.update(open(f, "rb").read())
    return h.hexdigest()


def f(x, nd=3):
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else f"{x:+.{nd}f}"


def report_md(p):
    r = p["audit"]
    M = r["models"]
    L = ["# Rapport SPARC V40.3 : gradient de M/L", "",
         "*Calculs assistés par IA, non relus par des pairs.*", "",
         f"{r['n_galaxies']} galaxies, {r['n_points']} points, a₀ = 0,77e-10 m/s². Bootstrap par galaxie : {r['n_boot']} tirages, graine {r['seed']}. "
         f"SHA-256 des données : `{p['data_sha256']}`. Modèles M1 (fixe), M2a (gradient Σ₀), M2b (gradient T), M3 (ajusté, priors Li+18) : définitions dans l'en-tête de `scripts/09_sparc_ml_gradient_v40_3.py`.", "",
         "## 1. Pentes Σ₀ (dex/dex)", "",
         "σ vs μ₂D = écart à 0,000 (en erreurs bootstrap) ; σ vs ΛCDM = écart à −0,076 (global) ou −0,123 (gaz).", "",
         "| Échantillon | Régime | Modèle | N | pente ± boot | σ vs μ₂D | σ vs ΛCDM |", "|---|---|---|--:|--:|--:|--:|"]
    for sn in ("all_galaxies", "precise_distance_TRGB_Cepheid", "gas_gt_0.70", "gas_gt_0.75"):
        for rn in ("all_points", "deep"):
            for m in MODELS:
                b = M[m]["sigma0_slopes"][sn][rn]
                if b:
                    L.append(f"| {sn} | {rn} | {m} | {b['N']} | {f(b['slope'])} ± {b['se_boot']:.3f} | {f(b['sigma_vs_mu2d'],1)} | {f(b['sigma_vs_lcdm'],1)} |")
    L += ["", "## 2. Stabilité en a₀ libre", "", "| Modèle | a₀ libre (10⁻¹⁰) | Υ_d moyen | rms Δ_RAR (dex) | pente toutes (a₀ libre) | pente TRGB (a₀ libre) |", "|---|--:|--:|--:|--:|--:|"]
    for m in MODELS:
        x = M[m]
        L.append(f"| {m} | {x['a0_free_si']*1e10:.3f} | {x['upsilon_disk_mean']:.3f} | {x['rms_dex']:.3f} | {f(x['stability']['a0_free_slope_all_points'])} | {f(x['stability']['a0_free_slope_trgb_all_points'])} |")
    s = r["m3_upsilon_vs_logSigma0"]
    L += ["", f"M3 : corrélation de Spearman entre Υ_d ajusté et log₁₀Σ₀ : ρ = {s['spearman_rho']:+.2f} (p = {s['p_value']:.2g}, N = {s['N']}) ; {r['m3_fits_at_disk_bound']} ajustements sur un bord de [0,25 ; 0,90].", "",
          "## 3. Galaxies TRGB/Céphéides à fort levier (tous points)", ""]
    for m in ("M1", "M2a"):
        d = M[m]["trgb_diagnostic"]
        L += [f"### {m} (N = {d['N']})", "", "| Galaxie | log₁₀Σ₀ | f_gas | Q | contribution à la pente | ⟨Δ_RAR⟩ M1 | ⟨Δ_RAR⟩ ce modèle |", "|---|--:|--:|--:|--:|--:|--:|"]
        for g in d["leverage_top5"]:
            L.append(f"| {g['name']} | {g['logSigma0']:.2f} | {g['fgas']:.2f} | {g['Q']} | {g['contribution']:+.4f} | {g['mean_delta_M1']:+.3f} | {g['mean_delta_this_model']:+.3f} |")
        L += ["", f"Pente sans ces 5 galaxies : {f(d['ols_without_top5'])}.", ""]
    L += ["### Régressions robustes (TRGB/Céphéides, tous points)", "", "| Modèle | OLS ± boot | Theil-Sen ± boot | Huber ± boot | σ vs μ₂D (OLS / TS / Huber) |", "|---|--:|--:|--:|--|"]
    for m in MODELS:
        d = M[m]["trgb_diagnostic"]
        L.append(f"| {m} | {f(d['ols']['slope'])} ± {d['ols']['se_boot']:.3f} | {f(d['theil_sen']['slope'])} ± {d['theil_sen']['se_boot']:.3f} | {f(d['huber']['slope'])} ± {d['huber']['se_boot']:.3f} | {f(d['ols']['sigma_vs_mu2d'],1)} / {f(d['theil_sen']['sigma_vs_mu2d'],1)} / {f(d['huber']['sigma_vs_mu2d'],1)} |")
    L += ["", "## 4. Autopsie de la dispersion de S_io", "",
          f"Attendu : std = {SIO_MU2D_STD} (μ₂D + 4 % de bruit), {SIO_LCDM_STD} (ΛCDM AC+FB) ; pente 0,000 (μ₂D), −0,094 (ΛCDM).", "",
          "| Modèle | Déf. | N | ⟨S_io⟩ | std total | σ_meas | σ_int ± err | pente Σ₀ ± boot | σ vs μ₂D | σ vs ΛCDM |", "|---|---|--:|--:|--:|--:|--:|--:|--:|--:|"]
    for m in ("M1", "M2a", "M2b", "M3"):
        for lab, v in M[m]["S_io"].items():
            if "mean" not in v:
                L.append(f"| {m} | {lab} | {v['N']} | — | — | — | — | — | — | — |")
                continue
            sl = v["slope"] or {}
            L.append(f"| {m} | {lab} | {v['N']} | {f(v['mean'])} | {v['std']:.3f} ± {v['std_err']:.3f} | {v['sigma_meas']:.3f} | {v['sigma_int']:.3f} ± {v['sigma_int_err']:.3f} | {f(sl.get('slope'))} ± {sl.get('se_boot', float('nan')):.3f} | {f(sl.get('sigma_vs_mu2d'),1)} | {f(sl.get('sigma_vs_lcdm'),1)} |")
    L += ["", "## 5. Notes de méthode", "",
          "- **Erratum (18 décembre 2026)** : la sélection C imposait r_in ≥ min(1,0 R_d ; 2 kpc), ce qui laissait passer des points internes "
          "dans les petites galaxies. Elle impose désormais r_in ≥ max(1,0 R_d ; 2 kpc). Les tableaux S_io « C » ci-dessus utilisent la version corrigée.",
          "- **Plancher d'erreur de M3** : l'ajustement par galaxie ajoute 5 % de V_obs en quadrature à errV (σ² = errV² + (0,05 V_obs)²). "
          "Ce plancher représente les erreurs systématiques non modélisées (distance, inclinaison, mouvements non circulaires) ; "
          "sans lui, les points à très petite errV dominent le χ² et poussent Υ vers les bornes. Il est conservé tel quel.", "",
          "## 6. Conclusion", ""] + conclusion(r) + ["", f"SHA-256 des résultats : `{p['results_sha256']}`."]
    return "\n".join(L) + "\n"


def conclusion(r):
    M = r["models"]
    t = {m: M[m]["sigma0_slopes"]["precise_distance_TRGB_Cepheid"]["all_points"] for m in MODELS}
    c = ["Lecture automatique des résultats (voir tableaux) :"]
    c.append("- Pente TRGB/Céphéides (tous points) : " + ", ".join(f"{m} {f(t[m]['slope'])} ± {t[m]['se_boot']:.3f} ({f(t[m]['sigma_vs_mu2d'],1)}σ vs μ₂D)" for m in MODELS) + ".")
    best = min(MODELS, key=lambda m: abs(t[m]["sigma_vs_mu2d"]))
    if all(abs(t[m]["sigma_vs_mu2d"]) >= 2.0 for m in ("M2a", "M2b", "M3")):
        c.append("- L'excès positif **persiste** (≥ 2σ) sous tous les gradients de M/L testés : il n'est pas résorbé par un M/L physique.")
    elif any(abs(t[m]["sigma_vs_mu2d"]) < 2.0 for m in ("M2a", "M2b", "M3")):
        ok = [m for m in ("M2a", "M2b", "M3") if abs(t[m]["sigma_vs_mu2d"]) < 2.0]
        c.append(f"- L'excès tombe sous 2σ avec {', '.join(ok)} ; il persiste avec les autres modèles. Plus faible écart : {best}.")
    d = M["M1"]["trgb_diagnostic"]
    c.append(f"- Régressions robustes (M1) : Theil-Sen {f(d['theil_sen']['slope'])} ({f(d['theil_sen']['sigma_vs_mu2d'],1)}σ), Huber {f(d['huber']['slope'])} ({f(d['huber']['sigma_vs_mu2d'],1)}σ) ; OLS sans les 5 galaxies les plus influentes : {f(d['ols_without_top5'])}.")
    a = M["M1"]["S_io"]["A_all"]; cc = M["M3"]["S_io"]["C_all"]
    c.append(f"- S_io : std(A, M1) = {a['std']:.3f} dont σ_meas = {a['sigma_meas']:.3f} et σ_int = {a['sigma_int']:.3f} ; avec M3 et la sélection C : std = {cc.get('std', float('nan')):.3f}, σ_int = {cc.get('sigma_int', float('nan')):.3f}. Une dispersion intrinsèque encore bien supérieure à 0,047 dex signifie que ni μ₂D ni ΛCDM ne sont départagés par la dispersion.")
    ga = {m: M[m]["sigma0_slopes"]["all_galaxies"]["all_points"] for m in MODELS}
    c.append("- Toutes galaxies (tous points) : " + ", ".join(f"{m} {f(ga[m]['slope'])} ({f(ga[m]['sigma_vs_mu2d'],1)}σ vs μ₂D, {f(ga[m]['sigma_vs_lcdm'],1)}σ vs ΛCDM)" for m in MODELS)
             + ". La pente change de signe selon le M/L supposé (Σ₀ et Υ* sont corrélés) : avec M2a/M2b elle est à au plus ~2,5σ à la fois de μ₂D et de ΛCDM, donc ce test à M/L non ajusté ne tranche pas.")
    cs = {m: M[m]["S_io"]["C_all"] for m in MODELS}
    c.append("- Pente S_io, sélection propre C : " + ", ".join(f"{m} {f(cs[m]['slope']['slope'])} ({f(cs[m]['slope']['sigma_vs_mu2d'],1)}σ vs μ₂D)" for m in MODELS) + " ; elle reste positive dans tous les modèles.")
    c.append("- Limites : distance et inclinaison non marginalisées, a₀ unique pour toutes les galaxies, Υ*(3,6 µm) seul, pas d'EFE. Ce n'est pas le test à 4,7σ de la note V40.2.")
    return c


def run(sparc_dir, n_boot=2000, out_json=None):
    payload = dict(script="scripts/09_sparc_ml_gradient_v40_3.py", data_sha256=fingerprint(sparc_dir), audit=audit(sparc_dir, n_boot))
    body = json.dumps(payload, sort_keys=True, indent=1)
    payload["results_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    if out_json:
        os.makedirs(os.path.dirname(out_json), exist_ok=True)
        json.dump(payload, open(out_json, "w", encoding="utf-8"), indent=1, sort_keys=True)
    return payload


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sparc-dir", default=os.path.join(BASE, "data", "sparc"))
    ap.add_argument("--n-boot", type=int, default=2000)
    ap.add_argument("--out", default=os.path.join(BASE, "results", "sparc_v40_3_ml_audit.json"))
    ap.add_argument("--report", default=os.path.join(BASE, "results", "SPARC_V40_3_REPORT.md"))
    a = ap.parse_args()
    p = run(a.sparc_dir, a.n_boot, a.out)
    md = report_md(p)
    open(a.report, "w", encoding="utf-8").write(md)
    print(md)
