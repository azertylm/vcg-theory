"""
08_sparc_sigma0_sio_v40_2.py
----------------------------
Mesure réelle sur data/sparc/ (SPARC, Lelli+2016) des estimateurs de la note V40.2 :

  * pente Sigma_0 (immunisée aux distances, D^0) : d(Delta_RAR)/d(log10 Sigma_0)
  * estimateur intra-galaxie S_io (D^0 et (sin i)^0), définitions A et B
  * contrôle de la pente naïve en R_d (piège des distances, Résultat 355)

Données lues : *_rotmod.dat (Rad, Vobs, errV, Vgas, Vdisk, Vbul, SBdisk, SBbul) et SPARC_Lelli2016c.mrt
(D, f_D = méthode de distance, Inc, L[3.6], Rdisk, MHI, Q). Sélection identique à mu2d_sparc.py / 06_sparc_fit.py :
Q < 3, Inc >= 30 deg, errV/V <= 10 %, >= 2 points. Rapports de masse/luminosité FIXES (disque 0,5, bulbe 0,7) : ce
sont des estimateurs grossiers, pas le test à 4,7 sigma de la note V40.2.

Definitions
  Delta_RAR   = log10 g_obs - log10 g_RAR(g_bar),  g_RAR = g_bar nu_2D(g_bar / a0)
  Sigma_0     = (Upsilon_d L[3.6] + 1,33 M_HI) / (2 pi R_d^2)   (Upsilon_d = 0,5)
  f_gas       = 1,33 M_HI / (Upsilon_d L[3.6] + 1,33 M_HI)
  S_io        = log10[ (g_obs(r_out)/g_obs(r_in)) / (g_RAR(r_out)/g_RAR(r_in)) ]
                avec g_obs(r_out)/g_obs(r_in) = (V_out/V_in)^2 (r_in/r_out) : ni D ni sin i n'interviennent.
  Def. A      : r_in = point au 1er quartile radial, r_out = dernier point retenu, r_out >= 2 r_in.
  Def. A'     : r_in = point le plus proche de 1,5 R_d, r_out = point le plus proche de 6 R_d, r_out >= 2 r_in.
  Def. B      : comme A avec r_out >= 3 r_in et errV/V < 0,10 aux deux points.
Une pente par galaxie : moyenne de Delta_RAR sur ses points (tous les points, ou régime profond g_bar < 3e-11).
Incertitudes : OLS analytique et bootstrap par galaxie (2000 tirages, graine 20261218).

Usage : python scripts/08_sparc_sigma0_sio_v40_2.py [--sparc-dir data/sparc] [--out results/sparc_v40_2_real_audit.json]
"""
import argparse
import glob
import hashlib
import json
import math
import os

import numpy as np
import yaml

KPC = 3.0856775814913673e19
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UD, UB = 0.5, 0.7
G_DEEP = 3e-11
SEED = 20261218
N_BOOT = 2000
# pentes attendues (note V40.2), en dex/dex
EXPECT = {
    "mu2d": {"global": 0.003, "hi": 0.002, "sio": 0.003, "sio_std": 0.047},
    "lcdm": {"global": -0.076, "hi": -0.123, "sio": -0.094, "sio_std": 0.107},
}
DIST_PRECISE = (2, 3)  # TRGB, Céphéides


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
            out[c[0]] = dict(D=float(c[2]), fD=int(c[4]), inc=float(c[5]), L=float(c[7]),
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
        vb2 = Vg * np.abs(Vg) + UD * Vd ** 2 + UB * Vb ** 2
        m = (V > 0) & (eV <= 0.1 * V) & (vb2 > 0)
        if m.sum() < 2:
            continue
        mb = UD * t["L"] * 1e9 + 1.33 * t["MHI"] * 1e9
        gals.append(dict(name=name, R=R[m], V=V[m], eV=eV[m], vb2=vb2[m], t=t,
                         gbar=vb2[m] * 1e6 / (R[m] * KPC), gobs=V[m] ** 2 * 1e6 / (R[m] * KPC),
                         logS0=math.log10(mb / (2 * math.pi * (t["Rd"] * 1e3) ** 2)) if t["Rd"] > 0 and mb > 0 else np.nan,
                         fgas=1.33 * t["MHI"] * 1e9 / mb if mb > 0 else np.nan))
    return gals


def ols(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    sxx = np.sum((x - x.mean()) ** 2)
    b = np.sum((x - x.mean()) * (y - y.mean())) / sxx
    res = y - y.mean() - b * (x - x.mean())
    se = math.sqrt(np.sum(res ** 2) / (n - 2) / sxx) if n > 2 else float("nan")
    return float(b), float(se)


def slope_block(x, y, rng):
    """Pente OLS, erreur analytique, erreur bootstrap par galaxie (une ligne = une galaxie)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) < 5:
        return None
    b, se = ols(x, y)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(x), len(x))
        if np.ptp(x[i]) == 0:
            continue
        bs.append(ols(x[i], y[i])[0])
    return dict(N=int(len(x)), slope=b, se_ols=se, se_boot=float(np.std(bs)))


def nsig(val, ref, err):
    return float((val - ref) / err) if err and err > 0 else None


def add_sigmas(blk, kind):
    """kind = 'global' ou 'hi' : écart (en sigma bootstrap) à mu_2D et à LCDM AC+FB."""
    if blk is None:
        return None
    for tag, ex in (("mu2d", EXPECT["mu2d"][kind]), ("lcdm", EXPECT["lcdm"][kind])):
        blk[f"expected_{tag}"] = ex
        blk[f"sigma_vs_{tag}"] = nsig(blk["slope"], ex, blk["se_boot"])
    return blk


def delta_rar(g, a0):
    return np.log10(g["gobs"]) - np.log10(g["gbar"] * nu_2d(g["gbar"] / a0))


def sigma0_section(gals, a0, rng):
    rows = []
    for g in gals:
        d = delta_rar(g, a0)
        deep = g["gbar"] < G_DEEP
        rows.append(dict(logS0=g["logS0"], fgas=g["fgas"], fD=g["t"]["fD"], logRd=math.log10(g["t"]["Rd"]) if g["t"]["Rd"] > 0 else np.nan,
                         all=float(d.mean()), deep=float(d[deep].mean()) if deep.sum() >= 3 else np.nan))
    A = {k: np.array([r[k] for r in rows], float) for k in rows[0]}
    out = {}
    sel = {"all_galaxies": np.ones(len(rows), bool),
           "gas_gt_0.70": A["fgas"] > 0.70, "gas_gt_0.75": A["fgas"] > 0.75,
           "precise_distance_TRGB_Cepheid": np.isin(A["fD"], DIST_PRECISE)}
    for sname, m in sel.items():
        kind = "hi" if sname.startswith("gas") else "global"
        out[sname] = {reg: add_sigmas(slope_block(A["logS0"][m], A[reg][m], rng), kind) for reg in ("all", "deep")}
        out[sname] = {("all_points" if k == "all" else "deep_gbar_lt_3e-11"): v for k, v in out[sname].items()}
    # piège R_d (Résultat 355) : pente naïve en log R_d, régime profond
    rd = {}
    for sname, m in (("all_galaxies", sel["all_galaxies"]), ("precise_distance_TRGB_Cepheid", sel["precise_distance_TRGB_Cepheid"])):
        rd[sname] = slope_block(A["logRd"][m], A["deep"][m], rng)
    return out, rd, A


def pick(g, definition):
    """Renvoie (i_in, i_out) ou None."""
    R = g["R"]
    n = len(R)
    if definition == "Aprime":
        if not g["t"]["Rd"] > 0:
            return None
        i_in = int(np.argmin(np.abs(R - 1.5 * g["t"]["Rd"])))
        i_out = int(np.argmin(np.abs(R - 6.0 * g["t"]["Rd"])))
    else:
        i_in = int(np.argmin(np.abs(R - np.percentile(R, 25))))
        i_out = n - 1
    if i_out <= i_in:
        return None
    fac = 3.0 if definition == "B" else 2.0
    if R[i_out] < fac * R[i_in]:
        return None
    if definition == "B" and not (g["eV"][i_in] / g["V"][i_in] < 0.10 and g["eV"][i_out] / g["V"][i_out] < 0.10):
        return None
    return i_in, i_out


def s_io(g, i_in, i_out, a0):
    gobs_ratio = (g["V"][i_out] / g["V"][i_in]) ** 2 * (g["R"][i_in] / g["R"][i_out])
    grar = g["gbar"] * nu_2d(g["gbar"] / a0)
    return math.log10(gobs_ratio / (grar[i_out] / grar[i_in]))


def sio_section(gals, a0, rng):
    out = {}
    for definition in ("A", "Aprime", "B"):
        S, L, F = [], [], []
        for g in gals:
            p = pick(g, definition)
            if p is None:
                continue
            S.append(s_io(g, p[0], p[1], a0)); L.append(g["logS0"]); F.append(g["fgas"])
        S, L, F = np.array(S), np.array(L), np.array(F)
        out[definition] = {}
        for sname, m, kind in (("all_galaxies", np.ones(len(S), bool), "global"), ("gas_gt_0.70", F > 0.70, "hi")):
            s, l = S[m], L[m]
            if len(s) < 5:
                out[definition][sname] = {"N": int(len(s))}
                continue
            boot_mean, boot_std = [], []
            for _ in range(N_BOOT):
                i = rng.integers(0, len(s), len(s))
                boot_mean.append(s[i].mean()); boot_std.append(s[i].std(ddof=1))
            sl = slope_block(l, s, rng)
            r = dict(N=int(len(s)), mean=float(s.mean()), mean_err=float(np.std(boot_mean)),
                     std=float(s.std(ddof=1)), std_err=float(np.std(boot_std)), slope=sl)
            r["std_sigma_vs_mu2d_0.047"] = nsig(r["std"], EXPECT["mu2d"]["sio_std"], r["std_err"])
            r["std_sigma_vs_lcdm_0.107"] = nsig(r["std"], EXPECT["lcdm"]["sio_std"], r["std_err"])
            if sl:
                sl["expected_mu2d"], sl["expected_lcdm"] = EXPECT["mu2d"]["sio"], EXPECT["lcdm"]["sio"]
                sl["sigma_vs_mu2d"] = nsig(sl["slope"], EXPECT["mu2d"]["sio"], sl["se_boot"])
                sl["sigma_vs_lcdm"] = nsig(sl["slope"], EXPECT["lcdm"]["sio"], sl["se_boot"])
            out[definition][sname] = r
    return out


def fingerprint(sparc_dir):
    h = hashlib.sha256()
    for f in sorted(glob.glob(os.path.join(sparc_dir, "*_rotmod.dat"))) + [os.path.join(sparc_dir, "SPARC_Lelli2016c.mrt")]:
        h.update(os.path.basename(f).encode()); h.update(open(f, "rb").read())
    return h.hexdigest()


def audit(sparc_dir, a0, with_extras=True):
    rng = np.random.default_rng(SEED)
    gals = load(sparc_dir)
    s0, rd, _ = sigma0_section(gals, a0, rng)
    res = dict(a0_si=a0, n_galaxies=len(gals), n_points=int(sum(len(g["R"]) for g in gals)),
               seed=SEED, n_boot=N_BOOT, sigma0_slopes=s0, rd_control=rd, S_io=sio_section(gals, a0, rng))
    return res


def run(sparc_dir, out_json=None, out_md=None):
    with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as f:
        a0_yaml = yaml.safe_load(f)["fundamental_constants"]["a0_2d_si"]
    payload = dict(script="scripts/08_sparc_sigma0_sio_v40_2.py", data_sha256=fingerprint(sparc_dir),
                   a0_main=audit(sparc_dir, 0.77e-10), a0_best_fit=audit(sparc_dir, 0.7675e-10),
                   note="Upsilon fixes (0,5 / 0,7) : estimateurs grossiers, non comparables au test a 4,7 sigma (V40.2).")
    body = json.dumps(payload, sort_keys=True, indent=1)
    payload["results_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    if out_json:
        os.makedirs(os.path.dirname(out_json), exist_ok=True)
        json.dump(payload, open(out_json, "w", encoding="utf-8"), indent=1, sort_keys=True)
    return payload


def f(x, nd=3):
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else f"{x:+.{nd}f}"


def report_md(p):
    r, rb = p["a0_main"], p["a0_best_fit"]
    L = ["# Rapport SPARC V40.2 (mesure réelle)", "",
         "*Calculs assistés par IA, non relus par des pairs. Rapports M/L fixes : estimateurs grossiers.*", "",
         f"Données : {r['n_galaxies']} galaxies, {r['n_points']} points (`data/sparc/`). Empreinte SHA-256 des données : `{p['data_sha256']}`.",
         f"Bootstrap par galaxie : {r['n_boot']} tirages, graine {r['seed']}. a₀ = 0,77e-10 m/s² (stabilité testée à 0,7675e-10).", "",
         "## Pente Σ₀ : dΔ_RAR / dlog₁₀Σ₀ (a₀ = 0,77)", "",
         "| Échantillon | Régime | N | pente | err OLS | err boot | σ vs μ₂D | σ vs ΛCDM | pente (a₀=0,7675) |", "|---|---|--:|--:|--:|--:|--:|--:|--:|"]
    for sn, regs in r["sigma0_slopes"].items():
        for rn, b in regs.items():
            if b is None:
                continue
            b2 = rb["sigma0_slopes"][sn][rn]
            L.append(f"| {sn} | {rn} | {b['N']} | {f(b['slope'])} | {b['se_ols']:.3f} | {b['se_boot']:.3f} | {f(b['sigma_vs_mu2d'],1)} | {f(b['sigma_vs_lcdm'],1)} | {f(b2['slope']) if b2 else '—'} |")
    L += ["", "Attendu : μ₂D +0,003 (global) / +0,002 (HI pur) ; ΛCDM AC+FB −0,076 (global) / −0,123 (HI pur).", "",
          "## S_io (double-immunisé)", "", "| Déf. | Échantillon | N | ⟨S_io⟩ ± err | std ± err | σ(std) vs 0,047 | σ(std) vs 0,107 | pente Σ₀ ± boot | σ vs μ₂D | σ vs ΛCDM |", "|---|---|--:|--:|--:|--:|--:|--:|--:|--:|"]
    for d, subs in r["S_io"].items():
        for sn, v in subs.items():
            if "mean" not in v:
                L.append(f"| {d} | {sn} | {v['N']} | — | — | — | — | — | — | — |")
                continue
            s = v["slope"] or {}
            L.append(f"| {d} | {sn} | {v['N']} | {f(v['mean'])} ± {v['mean_err']:.3f} | {v['std']:.3f} ± {v['std_err']:.3f} | {f(v['std_sigma_vs_mu2d_0.047'],1)} | {f(v['std_sigma_vs_lcdm_0.107'],1)} | {f(s.get('slope'))} ± {s.get('se_boot', float('nan')):.3f} | {f(s.get('sigma_vs_mu2d'),1)} | {f(s.get('sigma_vs_lcdm'),1)} |")
    L += ["", "Attendu pour la pente S_io : μ₂D +0,003 ; ΛCDM AC+FB −0,094. Définitions : voir l'en-tête du script.", "",
          "## Contrôle R_d (piège des distances, Résultat 355)", "", "| Échantillon | N | pente dΔ_RAR/dlog₁₀R_d (profond) | err boot |", "|---|--:|--:|--:|"]
    for sn, b in r["rd_control"].items():
        if b:
            L.append(f"| {sn} | {b['N']} | {f(b['slope'])} | {b['se_boot']:.3f} |")
    L += ["", f"Empreinte SHA-256 des résultats : `{p['results_sha256']}`."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sparc-dir", default=os.path.join(BASE, "data", "sparc"))
    ap.add_argument("--out", default=os.path.join(BASE, "results", "sparc_v40_2_real_audit.json"))
    ap.add_argument("--report", default=os.path.join(BASE, "results", "SPARC_V40_2_REPORT.md"))
    a = ap.parse_args()
    p = run(a.sparc_dir, a.out)
    md = report_md(p)
    open(a.report, "w", encoding="utf-8").write(md)
    print(md)
