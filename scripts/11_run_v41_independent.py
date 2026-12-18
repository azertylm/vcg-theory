"""
11_run_v41_independent.py
-------------------------
Exécution du protocole gelé V41 (`docs/PROTOCOL_INDEPENDENT_V41.md`, texte principal du commit 5ce2c44 ;
variantes secondaires S1-S4 de l'amendement A, commit 0201182). Aucun paramètre n'est ajusté.

Paramètres gelés
  mu_2D (VCG)            a0 = 0,77e-10 m/s^2
  McGaugh (RAR)          a0 = 1,062e-10 m/s^2,  nu(y) = 1 / (1 - exp(-sqrt(y)))
  MOND simple            a0 = 1,20e-10 m/s^2,   nu(y) = 1/2 + sqrt(1/4 + 1/y)
  MOND MLS (transparence) a0 = 1,20e-10 m/s^2,  même forme que McGaugh
  M1  Upsilon_disque 0,50 ; Upsilon_bulbe 0,70 (3,6 micron)
  M2a Upsilon_disque linéaire en log10 Sigma_0 (Sigma_0 calculé à Upsilon = 0,5) de 0,35 (<= 1,5) à 0,65 (>= 3,0) ; bulbe 0,75
Points retenus : r > 0, V > 0, errV/V < 0,15, g_bar > 0.
Jeu 0 (contrôle SPARC) : Q == 1, N_pts >= 10, 30 <= i <= 85.
Jeux 1 et 2 (LITTLE THINGS / THINGS hors SPARC) : nécessitent des profils baryoniques publiés et vérifiés dans
data/external/oh2015_little_things/ et data/external/deblok2008_things/ (avec CHECKSUMS.sha256). Absents -> exclus.

Métriques : biais (moyenne des moyennes par galaxie, bootstrap par galaxie), RMS sur les points, sigma_int calibré
sur le contrôle SPARC (chi2 réduit = 1) puis gelé, chi2 réduit, -2 ln L gaussien en log g_obs
(sigma_i^2 = (2 errV / (V ln 10))^2 + sigma_int^2), Delta(-2 ln L) face à McGaugh et à MOND simple, pente
d<Delta>/dlog10 Sigma_0 (tous points ; profond g_bar < 3e-11 en variante S2). Bootstrap : 2000 tirages, graine 20261218.

Usage : python scripts/11_run_v41_independent.py [--n-boot 2000]
"""
import argparse
import csv
import glob
import hashlib
import json
import math
import os

import numpy as np
from scipy.optimize import brentq, minimize_scalar

KPC = 3.0856775814913673e19
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPARC = os.path.join(BASE, "data", "sparc")
EXT = {"LITTLE THINGS": os.path.join(BASE, "data", "external", "oh2015_little_things"),
       "THINGS": os.path.join(BASE, "data", "external", "deblok2008_things")}
SEED, G_DEEP = 20261218, 3e-11
LN10 = math.log(10)


# ------------------------------------------------------------------ lois
def mu2d_nu(y):
    y = np.asarray(y, float)
    x = np.where(y < 0.2, np.sqrt(y), y + np.sqrt(y))
    for _ in range(60):
        s = np.sqrt(2 * x)
        f = x * (1 - (1 + s) * np.exp(-s)) - y
        df = (1 - (1 + s) * np.exp(-s)) + x * np.exp(-s)
        x = x - f / df
    return x / y


def mcgaugh_nu(y):
    return 1.0 / (1.0 - np.exp(-np.sqrt(y)))


def simple_nu(y):
    return 0.5 + np.sqrt(0.25 + 1.0 / y)


MODELS = {"mu2D_0.77": (mu2d_nu, 0.77e-10), "McGaugh_1.062": (mcgaugh_nu, 1.062e-10),
          "MOND_simple_1.20": (simple_nu, 1.20e-10), "MOND_MLS_1.20": (mcgaugh_nu, 1.20e-10)}
REF = ("McGaugh_1.062", "MOND_simple_1.20")


# ------------------------------------------------------------------ données SPARC
def read_table(path):
    out, started = {}, 0
    for line in open(path, encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        c = line.split()
        if started >= 4 and len(c) >= 19:
            out[c[0]] = dict(inc=float(c[5]), L=float(c[7]), Rd=float(c[11]), MHI=float(c[13]), Q=int(c[17]))
    return out


def sparc_control():
    t = read_table(os.path.join(SPARC, "SPARC_Lelli2016c.mrt"))
    gals = []
    for f in sorted(glob.glob(os.path.join(SPARC, "*_rotmod.dat"))):
        n = os.path.basename(f)[: -len("_rotmod.dat")]
        g = t[n]
        if g["Q"] != 1 or not 30 <= g["inc"] <= 85:
            continue
        d = np.loadtxt(f, comments="#")
        R, V, eV, Vg, Vd, Vb = (d[:, i] for i in range(6))
        k = (R > 0) & (V > 0) & (eV < 0.15 * V)
        if k.sum() < 10:
            continue
        gals.append(dict(name=n, R=R[k], V=V[k], eV=eV[k], Vg=Vg[k], Vd=Vd[k], Vb=Vb[k],
                         L=g["L"], Rd=g["Rd"], MHI=g["MHI"]))
    return gals


def upsilon(g, rule):
    if rule == "M1":
        return 0.50, 0.70
    ls = log_sigma0(g, 0.50)
    return 0.35 + 0.30 * float(np.clip((ls - 1.5) / 1.5, 0, 1)), 0.75


def log_sigma0(g, yd):
    if not (g.get("L") and g.get("Rd") and g["Rd"] > 0):
        return float("nan")
    return math.log10((yd * g["L"] * 1e9 + 1.33 * g["MHI"] * 1e9) / (2 * math.pi * (g["Rd"] * 1e3) ** 2))


def f_gas(g, yd):
    if not g.get("L"):
        return float("nan")
    return 1.33 * g["MHI"] / (yd * g["L"] + 1.33 * g["MHI"])


def residuals(g, rule, model):
    yd, yb = upsilon(g, rule)
    vb2 = g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2
    k = vb2 > 0
    gbar = vb2[k] * 1e6 / (g["R"][k] * KPC)
    gobs = g["V"][k] ** 2 * 1e6 / (g["R"][k] * KPC)
    nu, a0 = MODELS[model] if isinstance(model, str) else model
    d = np.log10(gobs) - np.log10(gbar * nu(gbar / a0))
    sm = 2 * g["eV"][k] / (g["V"][k] * LN10)
    return d, sm, gbar


# ------------------------------------------------------------------ métriques
def boot_mean(vals, rng, n):
    vals = np.asarray(vals)
    return float(np.std([vals[rng.integers(0, len(vals), len(vals))].mean() for _ in range(n)]))


def slope_boot(x, y, rng, n):
    x, y = np.asarray(x), np.asarray(y)
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    if len(x) < 8:
        return None
    b = np.polyfit(x, y, 1)[0]
    bs = []
    for _ in range(n):
        i = rng.integers(0, len(x), len(x))
        if np.ptp(x[i]) > 0:
            bs.append(np.polyfit(x[i], y[i], 1)[0])
    se = float(np.std(bs))
    return dict(N=int(len(x)), slope=float(b), se_boot=se, n_sigma_from_zero=float(b / se))


def calibrate_sigma_int(gals, rule, model):
    d = np.concatenate([residuals(g, rule, model)[0] for g in gals])
    sm = np.concatenate([residuals(g, rule, model)[1] for g in gals])
    f = lambda s: np.sum(d ** 2 / (sm ** 2 + s ** 2)) / (len(d) - 1) - 1.0
    return float(brentq(f, 1e-4, 1.0)) if f(1e-4) > 0 else 0.0


def evaluate(gals, rule, sig_int, rng, n_boot):
    out = {}
    per_gal = {}
    for m in MODELS:
        D, SM, means, deep_means, ls0, fg, rows = [], [], [], [], [], [], []
        for g in gals:
            d, sm, gbar = residuals(g, rule, m)
            yd, _ = upsilon(g, rule)
            D.append(d); SM.append(sm); means.append(d.mean())
            deep = gbar < G_DEEP
            deep_means.append(d[deep].mean() if deep.sum() >= 3 else np.nan)
            ls0.append(log_sigma0(g, yd)); fg.append(f_gas(g, yd))
            rows.append(dict(name=g["name"], n_pts=int(len(d)), f_gas=fg[-1], bias=float(d.mean()), rms=float(np.sqrt(np.mean(d ** 2)))))
        d, sm = np.concatenate(D), np.concatenate(SM)
        s2 = sm ** 2 + sig_int[m] ** 2
        means, fg = np.array(means), np.array(fg)
        r = dict(n_gal=len(gals), n_pts=int(len(d)), bias=float(means.mean()), bias_err=boot_mean(means, rng, n_boot),
                 rms=float(np.sqrt(np.mean(d ** 2))), sigma_int=sig_int[m], chi2_red=float(np.sum(d ** 2 / s2) / (len(d) - 1)),
                 m2lnL=float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2))),
                 f_gas_mean=float(np.nanmean(fg)) if np.isfinite(fg).any() else None,
                 slope_sigma0_all=slope_boot(ls0, means, rng, n_boot), slope_sigma0_deep_S2=slope_boot(ls0, deep_means, rng, n_boot))
        for thr, key in ((0.5, "gas_rich_fgas_gt_0.5"), (0.7, "gas_rich_fgas_gt_0.70_S3")):
            sel = fg > thr
            r[key] = dict(N=int(sel.sum()), bias=float(means[sel].mean()), bias_err=boot_mean(means[sel], rng, n_boot)) if sel.sum() >= 3 else dict(N=int(sel.sum()))
        out[m] = r
        per_gal[m] = rows
    for m in MODELS:
        for ref in REF:
            out[m][f"delta_m2lnL_vs_{ref}"] = out[m]["m2lnL"] - out[ref]["m2lnL"]
    return out, per_gal


def free_a0(gals, rule):
    cost = lambda la: np.sum(np.concatenate([residuals(g, rule, (mu2d_nu, 10 ** la))[0] for g in gals]) ** 2)
    return float(10 ** minimize_scalar(cost, bounds=(-10.6, -9.6), method="bounded").x)


def verdict(res, control_rms):
    """Critères écrits dans le protocole (§4), appliqués à mu_2D sous une règle M/L."""
    m = res["mu2D_0.77"]
    if m["n_gal"] < 8:
        return "non concluant (moins de 8 galaxies)"
    gr = m["gas_rich_fgas_gt_0.5"]
    if (gr.get("bias") is not None and abs(gr["bias"]) > 0.10 and abs(gr["bias"]) > 3 * gr["bias_err"]) or \
            m["delta_m2lnL_vs_McGaugh_1.062"] > 10:
        return "échec clair"
    sl = m["slope_sigma0_all"]
    if abs(m["bias"]) < 0.05 and m["rms"] <= 1.25 * control_rms and (sl is None or abs(sl["n_sigma_from_zero"]) < 2):
        return "cohérent"
    return "non concluant"


# ------------------------------------------------------------------ jeux indépendants
def independent_status():
    """Lit data/external/*/AUDIT.json (écrit par scripts/12_fetch_vizier_v41.py) ; sans audit, jeu non disponible."""
    st = {}
    for s, d in EXT.items():
        a = os.path.join(d, "AUDIT.json")
        if os.path.isfile(a):
            au = json.load(open(a, encoding="utf-8"))
            st[s] = dict(available=bool(au.get("available")), reason=au["reason"], source=os.path.relpath(a, BASE))
        else:
            st[s] = dict(available=False, reason="tables baryoniques non récupérées (lancer scripts/12_fetch_vizier_v41.py)")
        if st[s]["available"]:
            st[s]["reason"] += " ; lecteur des profils à écrire après lecture du ReadMe (M/L, hélium) : jeu non exécuté"
            st[s]["available"] = False
    return st


def update_exclusions(st):
    path = os.path.join(BASE, "results", "EXCLUSIONS_LOG_V41.csv")
    rows = list(csv.reader(open(path, encoding="utf-8")))
    out = [rows[0]]
    for r in rows[1:]:
        if r[2] in ("pending_baryonic_decomposition", "baryonic_tables_unavailable") and r[1] in st and not st[r[1]]["available"]:
            r = [r[0], r[1], "baryonic_tables_unavailable", st[r[1]]["reason"]]
        out.append(r)
    csv.writer(open(path, "w", newline="", encoding="utf-8")).writerows(out)


# ------------------------------------------------------------------ rapport
def fmt(x, nd=3, sign=True):
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else (f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}")


def report(p):
    L = ["# V41 — exécution du protocole gelé", "", "*Calculs assistés par IA, non relus par des pairs.*", "",
         "Protocole : [`docs/PROTOCOL_INDEPENDENT_V41.md`](../docs/PROTOCOL_INDEPENDENT_V41.md) (texte principal `5ce2c44`, amendement A `0201182`). "
         "Aucun paramètre ajusté. Bootstrap par galaxie : 2000 tirages, graine 20261218.", "",
         "## 1. Jeux indépendants", "", "| Jeu | Statut |", "|---|---|"]
    for s, v in p["independent"].items():
        L.append(f"| {s} hors SPARC | **non exécuté** : {v['reason']} |")
    L += ["", "Conséquence mécanique (protocole §4) : moins de 8 galaxies retenues par jeu, donc **non concluant** pour LITTLE THINGS et THINGS. "
          "Ce n'est pas un résultat sur μ₂D : c'est l'absence, dans les sources publiques, de profils baryoniques compatibles avec la règle M/L gelée.", "",
          "## 2. Jeu 0 — contrôle interne SPARC haute qualité", "",
          f"{p['control']['n_gal']} galaxies (Q = 1, ≥ 10 points avec errV/V < 0,15, 30° ≤ i ≤ 85°), {p['control']['n_pts']} points. "
          "σ_int est calibré ici (χ² réduit = 1 par construction) puis gelé pour les jeux indépendants.", ""]
    for rule in ("M1", "M2a"):
        R = p["control"][rule]
        L += [f"### Règle {rule}", "", "| Modèle | biais (dex) | RMS (dex) | σ_int | Δ(−2 ln L) vs McGaugh | vs MOND simple | pente Σ₀ (tous) | pente Σ₀ profond (S2) |",
              "|---|--:|--:|--:|--:|--:|--:|--:|"]
        for m, r in R.items():
            a, b = r["slope_sigma0_all"], r["slope_sigma0_deep_S2"]
            L.append(f"| {m} | {fmt(r['bias'])} ± {r['bias_err']:.3f} | {r['rms']:.3f} | {r['sigma_int']:.3f} | {fmt(r['delta_m2lnL_vs_McGaugh_1.062'],1)} | "
                     f"{fmt(r['delta_m2lnL_vs_MOND_simple_1.20'],1)} | {fmt(a['slope'])} ± {a['se_boot']:.3f} ({fmt(a['n_sigma_from_zero'],1)}σ) | "
                     f"{fmt(b['slope'])} ± {b['se_boot']:.3f} ({fmt(b['n_sigma_from_zero'],1)}σ) |")
        L.append("")
    L += [f"**Exploratoire (hors protocole)** : a₀ libre de μ₂D sur ces galaxies, M1 : {p['control']['a0_free_M1']*1e10:.3f} × 10⁻¹⁰ ; "
          f"M2a : {p['control']['a0_free_M2a']*1e10:.3f} × 10⁻¹⁰ m/s² (minimisation de la somme des Δ², sans nuisances).", "",
          "## 3. Lecture", ""] + p["reading"] + ["", f"SHA-256 des résultats : `{p['results_sha256']}`."]
    return "\n".join(L) + "\n"


def run(n_boot):
    rng = np.random.default_rng(SEED)
    gals = sparc_control()
    ctrl = dict(n_gal=len(gals), n_pts=int(sum(len(g["R"]) for g in gals)), galaxies=[g["name"] for g in gals], sigma_int={})
    for rule in ("M1", "M2a"):
        si = {m: calibrate_sigma_int(gals, rule, m) for m in MODELS}
        ctrl["sigma_int"][rule] = si
        ctrl[rule], ctrl[f"per_galaxy_{rule}"] = evaluate(gals, rule, si, rng, n_boot)
        ctrl[f"a0_free_{rule}"] = free_a0(gals, rule)
    st = independent_status()
    update_exclusions(st)
    m1 = ctrl["M1"]
    reading = [
        f"- Contrôle SPARC (M1) : μ₂D biais {fmt(m1['mu2D_0.77']['bias'])} dex, RMS {m1['mu2D_0.77']['rms']:.3f} ; McGaugh biais {fmt(m1['McGaugh_1.062']['bias'])}, RMS {m1['McGaugh_1.062']['rms']:.3f} ; "
        f"Δ(−2 ln L) μ₂D − McGaugh = {fmt(m1['mu2D_0.77']['delta_m2lnL_vs_McGaugh_1.062'],1)} (positif = μ₂D moins bon).",
        "- Meilleure vraisemblance sur le contrôle : " + ", ".join(f"{r} → {min(ctrl[r], key=lambda m: ctrl[r][m]['m2lnL'])}" for r in ("M1", "M2a"))
        + ". À M/L fixe et sans nuisances, μ₂D(0,77) n'est pas le meilleur modèle du contrôle : les a₀ gelés viennent d'ajustements avec nuisances (M/L, distance, inclinaison par galaxie).",
        f"- Pente Σ₀ (tous points) de μ₂D : M1 {fmt(m1['mu2D_0.77']['slope_sigma0_all']['slope'])} ({fmt(m1['mu2D_0.77']['slope_sigma0_all']['n_sigma_from_zero'],1)}σ), "
        f"M2a {fmt(ctrl['M2a']['mu2D_0.77']['slope_sigma0_all']['slope'])} ({fmt(ctrl['M2a']['mu2D_0.77']['slope_sigma0_all']['n_sigma_from_zero'],1)}σ) : la pente du contrôle dépend du M/L supposé, comme en V40.3.",
        "- Le contrôle SPARC n'est pas un test indépendant : a₀ = 0,77 et 1,062 ont été ajustés sur SPARC (avec nuisances). Il sert à calibrer σ_int et le RMS de référence.",
        "- **Verdict V41 : non concluant, faute de données indépendantes exploitables.** Oh+2015 ne publie pas de profils Vgas(r)/V*(r) (seulement courbes totales et matière noire seule, normalisées) ; de Blok+2008 n'est pas sur VizieR. Sous le protocole gelé, aucune galaxie LITTLE THINGS ou THINGS hors SPARC n'est admissible."]
    payload = dict(script="scripts/11_run_v41_independent.py", protocol_commits=["5ce2c44", "0201182"], n_boot=n_boot, seed=SEED,
                   frozen={m: a for m, (_, a) in MODELS.items()}, control=ctrl, independent=st,
                   verdict={"LITTLE THINGS": "non concluant (0 galaxie retenue : aucun profil Vgas(r)/V*(r) publié dans Oh+2015)",
                            "THINGS": "non concluant (0 galaxie retenue : de Blok+2008 absent de VizieR)"},
                   control_reference_rms={r: ctrl[r]["mu2D_0.77"]["rms"] for r in ("M1", "M2a")}, reading=reading)
    payload["results_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return payload


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-boot", type=int, default=2000)
    a = ap.parse_args()
    p = run(a.n_boot)
    json.dump(p, open(os.path.join(BASE, "results", "v41_independent_results.json"), "w", encoding="utf-8"), indent=1, sort_keys=True)
    md = report(p)
    open(os.path.join(BASE, "results", "V41_INDEPENDENT_REPORT.md"), "w", encoding="utf-8").write(md)
    print(md)
