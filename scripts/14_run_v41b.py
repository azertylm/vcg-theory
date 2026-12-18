"""
14_run_v41b.py
--------------
Amendement B du protocole V41 (`docs/PROTOCOL_V41_AMENDMENT_B.md`) : hypothèse H_B, la loi « McGaugh stabilisée
stricte » de la Note V42, gelée avant toute donnée indépendante.

Ce script réutilise, sans le modifier, le moteur gelé `scripts/11_run_v41_independent.py` (résidus, sigma_int,
métriques, bootstrap). Il n'écrit jamais dans les fichiers gelés V41. Ne pas utiliser python -I.

Loi H_B (y = g_bar / a0, a0 = 1,071e-10 m/s^2) :
  nu_B(y) = 1 / (1 - exp(-sqrt(y)))                     si y <= y*
  nu_B(y) = 1 + (D_max + eps ln(y / y*)) / y            si y >  y*
  t* : 1 - t/2 = exp(-t) ; y* = t*^2 ; D_max = y* (nu_McGaugh(y*) - 1) ; eps = 0,01.
  Propriété : d(g_obs)/d(g_bar) >= 1 partout (stabilité du plongement khronométrique, Note V42).

Format standard d'un jeu indépendant (écrit par un convertisseur versionné, qui ne calcule aucun résidu) :
  <dir>/MANIFEST.json   {"source": ..., "band": "3.6um" | "W1", "helium_included": true | false, "kind": "dwarfs" | "spirals"}
  <dir>/galaxies.csv    name, inc_deg, L36_1e9Lsun, Rd_kpc, MHI_1e9Msun   (champs vides si non publiés)
  <dir>/<name>_rotmod.dat   R[kpc] Vobs eV Vgas Vdisk Vbul [km/s], Vdisk et Vbul pour Upsilon = 1 (convention SPARC)

Usage :
  python scripts/14_run_v41b.py --control          contrôle SPARC de H_B -> results/v41b_control.json (n'écrase jamais)
  python scripts/14_run_v41b.py --status           état des jeux indépendants (lecture seule)
  python scripts/14_run_v41b.py --independent DIR --label NOM    score d'un jeu au format standard -> results/v41b_independent_NOM.json
"""
import argparse
import csv
import glob
import hashlib
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(BASE, "results")
CONTROL_JSON = os.path.join(RESULTS, "v41b_control.json")
CONTROL_MD = os.path.join(RESULTS, "V41B_CONTROL_REPORT.md")
V41_RESULTS = os.path.join(RESULTS, "v41_independent_results.json")

# ------------------------------------------------------------------ constantes gelées (amendement B, §1)
NAME_B = "H_B_McGaugh_stable_1.071"
A0_B = 1.071e-10
EPS_B = 0.01
T_STAR_FROZEN, Y_STAR_FROZEN, D_MAX_FROZEN = 1.59362, 2.53964, 0.64761
T_STAR = brentq(lambda t: 1 - t / 2 - math.exp(-t), 0.5, 1.99)
Y_STAR = T_STAR**2
D_MAX = Y_STAR * (1 / (1 - math.exp(-T_STAR)) - 1)
assert abs(T_STAR - T_STAR_FROZEN) < 1e-5 and abs(Y_STAR - Y_STAR_FROZEN) < 1e-5 and abs(D_MAX - D_MAX_FROZEN) < 1e-5
N_MIN = {"dwarfs": 6, "spirals": 10}
N_MIN_S1 = 10
MIN_GALAXIES = 8
DECISION_MARGIN = 10.0


def nu_B(y):
    y = np.asarray(y, float)
    tail = 1 + (D_MAX + EPS_B * np.log(np.maximum(y, Y_STAR) / Y_STAR)) / np.maximum(y, 1e-300)
    return np.where(y <= Y_STAR, 1 / (1 - np.exp(-np.sqrt(np.maximum(y, 1e-300)))), tail)


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace(".py", ""), os.path.join(BASE, "scripts", name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def engine():
    """Moteur gelé V41 (script 11), avec H_B placé en tête de MODELS (flux aléatoire propre à H_B)."""
    m = _load("11_run_v41_independent.py")
    original = dict(m.MODELS)
    models = {NAME_B: (nu_B, A0_B)}
    models.update(original)
    m.MODELS = models
    return m, original


def _sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def _point(r):
    return {k: r[k] for k in ("n_gal", "n_pts", "bias", "rms", "sigma_int", "chi2_red", "m2lnL")}


# ------------------------------------------------------------------ contrôle SPARC (étape 2 de l'amendement)
def control(n_boot=2000):
    m, original = engine()
    rng = np.random.default_rng(m.SEED)
    gals = m.sparc_control()
    frozen = json.load(open(V41_RESULTS, encoding="utf-8"))["control"]
    out = dict(n_gal=len(gals), n_pts=int(sum(len(g["R"]) for g in gals)), sigma_int={}, control_reference_rms_H_B={},
               consistency_with_v41_1_max_abs_diff={})
    for rule in ("M1", "M2a"):
        si = {k: m.calibrate_sigma_int(gals, rule, k) for k in m.MODELS}
        res, _ = m.evaluate(gals, rule, si, rng, n_boot)
        hb = dict(res[NAME_B])
        hb["delta_m2lnL_vs_mu2D_0.77"] = hb["m2lnL"] - res["mu2D_0.77"]["m2lnL"]
        out[rule] = {"H_B": hb, "reference_point_metrics": {k: _point(res[k]) for k in original}}
        out["sigma_int"][rule] = si[NAME_B]
        out["control_reference_rms_H_B"][rule] = hb["rms"]
        diffs = [abs(res[k][f] - frozen[rule][k][f]) for k in original for f in ("bias", "rms", "m2lnL", "sigma_int")]
        out["consistency_with_v41_1_max_abs_diff"][rule] = max(diffs)
        d_b, d_m = [], []
        for g in gals:
            db, _, gb = m.residuals(g, rule, NAME_B)
            dm, _, _ = m.residuals(g, rule, "McGaugh_1.062")
            sel = gb > Y_STAR * A0_B
            d_b += list(db[sel])
            d_m += list(dm[sel])
        out[rule]["T1_tail_points"] = len(d_b)
        out[rule]["T1_mean_residual_H_B_and_McGaugh"] = [float(np.mean(d_b)), float(np.mean(d_m))] if d_b else None
    gb = np.array([1e-11, 1e-10, 3e-10, 1e-9, 3e-9])
    out["expected_log10_gpred_H_B_over_McGaugh"] = dict(zip([f"{x:g}" for x in gb], np.log10(
        nu_B(gb / A0_B) / m.mcgaugh_nu(gb / 1.062e-10)).tolist()))
    out["frozen"] = {"a0": A0_B, "eps": EPS_B, "t_star": T_STAR, "y_star": Y_STAR, "D_max": D_MAX,
                     "y_star_a0_m_s2": Y_STAR * A0_B}
    out["script"], out["n_boot"], out["seed"] = "scripts/14_run_v41b.py", n_boot, m.SEED
    out["results_sha256"] = _sha(out)
    return out


def control_report(p):
    L = ["# Amendement B (V41) — contrôle SPARC de H_B", "", "*Calculs assistés par IA, non relus par des pairs.*", "",
         "Protocole : [`docs/PROTOCOL_V41_AMENDMENT_B.md`](../docs/PROTOCOL_V41_AMENDMENT_B.md). Moteur : `scripts/11_run_v41_independent.py` "
         "(gelé, non modifié). Le contrôle SPARC n'est pas un test : il fixe σ_int et le RMS de référence de H_B.", "",
         f"{p['n_gal']} galaxies, {p['n_pts']} points (mêmes sélections que V41.1). Bootstrap : {p['n_boot']} tirages, graine {p['seed']}.", "",
         "| Règle | biais H_B (dex) | RMS | σ_int (gelé) | Δ(−2 ln L) vs McGaugh | vs MOND simple | vs μ₂D(0,77) | pente Σ₀ |",
         "|---|--:|--:|--:|--:|--:|--:|--:|"]
    for rule in ("M1", "M2a"):
        h = p[rule]["H_B"]
        s = h["slope_sigma0_all"]
        L.append(f"| {rule} | {h['bias']:+.3f} ± {h['bias_err']:.3f} | {h['rms']:.3f} | {h['sigma_int']:.3f} | "
                 f"{h['delta_m2lnL_vs_McGaugh_1.062']:+.1f} | {h['delta_m2lnL_vs_MOND_simple_1.20']:+.1f} | "
                 f"{-h['delta_m2lnL_vs_mu2D_0.77']:+.1f} (μ₂D − H_B) | {s['slope']:+.3f} ± {s['se_boot']:.3f} |")
    L += ["", "Cohérence avec V41.1 (mêmes quatre modèles d'origine, métriques ponctuelles) : écart maximal "
          f"{max(p['consistency_with_v41_1_max_abs_diff'].values()):.1e}.", "",
          f"Sous-test descriptif T1 (g_bar > y* a₀ = {p['frozen']['y_star_a0_m_s2']:.3g} m/s²) : "
          + " ; ".join(f"{r} : {p[r]['T1_tail_points']} points, résidus moyens H_B {p[r]['T1_mean_residual_H_B_and_McGaugh'][0]:+.3f} / McGaugh "
                       f"{p[r]['T1_mean_residual_H_B_and_McGaugh'][1]:+.3f} dex" for r in ("M1", "M2a")) + ".", "",
          "Écart attendu log₁₀(g_pred H_B / g_pred McGaugh) : "
          + ", ".join(f"{v:+.4f} à g_bar = {k} m/s²" for k, v in p["expected_log10_gpred_H_B_over_McGaugh"].items())
          + " : un jeu indépendant ne pourra pas départager H_B et McGaugh.", "",
          f"SHA-256 des résultats : `{p['results_sha256']}`."]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ jeux indépendants au format standard
def sparc_keys(m10):
    keys = set()
    for f in glob.glob(os.path.join(BASE, "data", "sparc", "*_rotmod.dat")):
        keys |= m10.keys(os.path.basename(f)[: -len("_rotmod.dat")])
    return keys


def _num(s):
    try:
        return float(s) if str(s).strip() != "" else None
    except ValueError:
        return None


def read_standard(path):
    man = json.load(open(os.path.join(path, "MANIFEST.json"), encoding="utf-8"))
    he = 1.0 if man.get("helium_included") else math.sqrt(1.33)
    gals = []
    for row in csv.DictReader(open(os.path.join(path, "galaxies.csv"), encoding="utf-8")):
        f = os.path.join(path, f"{row['name']}_rotmod.dat")
        if not os.path.isfile(f):
            continue
        d = np.loadtxt(f, comments="#", ndmin=2)
        mhi = _num(row.get("MHI_1e9Msun"))
        # Sans M_HI publiée, ni Sigma_0 ni f_gas ne sont calculables : L est alors ignorée (galaxie hors pente Sigma_0 et hors M2a).
        lum = _num(row.get("L36_1e9Lsun")) if mhi is not None else None
        gals.append(dict(name=row["name"], inc=_num(row.get("inc_deg")), L=lum,
                         Rd=_num(row.get("Rd_kpc")), MHI=mhi if mhi is not None else 0.0,
                         R=d[:, 0], V=d[:, 1], eV=d[:, 2], Vg=d[:, 3] * he, Vd=d[:, 4], Vb=d[:, 5]))
    return man, gals


def select(m, m10, gals, n_min, allow_sparc_overlap=False):
    """Critères neutres du protocole (§2) et de l'amendement B (§6) ; aucune information de résidu n'est utilisée."""
    sk = set() if allow_sparc_overlap else sparc_keys(m10)
    kept, excluded = [], []
    for g in gals:
        if m10.keys(g["name"]) & sk:
            excluded.append((g["name"], "sparc_overlap"))
            continue
        if g["inc"] is not None and not 30 <= g["inc"] <= 85:
            excluded.append((g["name"], "inclination"))
            continue
        k = (g["R"] > 0) & (g["V"] > 0) & (g["eV"] < 0.15 * g["V"])
        yd, yb = m.upsilon(dict(g, L=g["L"] or 0), "M1")
        vb2 = g["Vg"] * np.abs(g["Vg"]) + yd * g["Vd"] ** 2 + yb * g["Vb"] ** 2
        k &= vb2 > 0
        if k.sum() < n_min:
            excluded.append((g["name"], f"n_pts<{n_min}"))
            continue
        kept.append(dict(g, R=g["R"][k], V=g["V"][k], eV=g["eV"][k], Vg=g["Vg"][k], Vd=g["Vd"][k], Vb=g["Vb"][k]))
    return kept, excluded


def verdict_model(res, name, control_rms):
    """Critères du §4 du protocole, appliqués au modèle `name`."""
    r = res[name]
    if r["n_gal"] < MIN_GALAXIES:
        return "non concluant (moins de 8 galaxies)"
    gr = r["gas_rich_fgas_gt_0.5"]
    if (gr.get("bias") is not None and abs(gr["bias"]) > 0.10 and abs(gr["bias"]) > 3 * gr["bias_err"]) or \
            r["delta_m2lnL_vs_McGaugh_1.062"] > 10:
        return "échec clair"
    sl = r["slope_sigma0_all"]
    if abs(r["bias"]) < 0.05 and r["rms"] <= 1.25 * control_rms and (sl is None or abs(sl["n_sigma_from_zero"]) < 2):
        return "cohérent"
    return "non concluant"


def score(path, n_boot=2000, allow_sparc_overlap=False):
    m, original = engine()
    m10 = _load("10_inspect_zenodo_v41.py")
    man, gals = read_standard(path)
    kind = man.get("kind", "spirals")
    v41 = json.load(open(V41_RESULTS, encoding="utf-8"))
    ctl = json.load(open(CONTROL_JSON, encoding="utf-8"))
    out = dict(source=man.get("source"), band=man.get("band"), helium_included=bool(man.get("helium_included")), kind=kind)
    for variant, n_min in (("principal", N_MIN[kind]), ("S1", N_MIN_S1)):
        kept, excluded = select(m, m10, gals, n_min, allow_sparc_overlap)
        block = dict(n_retained=len(kept), excluded=excluded)
        for rule in ("M1", "M2a"):
            sub = kept if rule == "M1" else [g for g in kept if math.isfinite(m.log_sigma0(g, 0.50))]
            if len(sub) < MIN_GALAXIES:
                block[rule] = dict(n_gal=len(sub), verdict_mu2D="non concluant (moins de 8 galaxies)",
                                   verdict_H_B="non concluant (moins de 8 galaxies)")
                continue
            si = dict(v41["control"]["sigma_int"][rule])
            si[NAME_B] = ctl["sigma_int"][rule]
            res, per_gal = m.evaluate(sub, rule, si, np.random.default_rng(m.SEED), n_boot)
            res[NAME_B]["delta_m2lnL_vs_mu2D_0.77"] = res[NAME_B]["m2lnL"] - res["mu2D_0.77"]["m2lnL"]
            block[rule] = dict(results=res, per_galaxy=per_gal,
                               verdict_mu2D=verdict_model(res, "mu2D_0.77", v41["control_reference_rms"][rule]),
                               verdict_H_B=verdict_model(res, NAME_B, ctl["control_reference_rms_H_B"][rule]))
        out[variant] = block
    p = out["principal"]
    for who in ("verdict_mu2D", "verdict_H_B"):
        a, b = p["M1"][who], p["M2a"][who]
        out[f"S4_{who}"] = a if a == b else "non concluant (M1 et M2a diffèrent)"
    out["results_sha256"] = _sha(out)
    return out


def decide_law(sets, rule="M1"):
    """Règle de décision du §5 de l'amendement B (règle M1, analyse principale) ; rule="M2a" pour la règle secondaire 9.3."""
    clean = [s for s in sets if "results" in s["principal"][rule]]
    if not clean:
        return "non concluant (aucun jeu indépendant exploitable)"
    verdicts = [s["principal"][rule]["verdict_H_B"] for s in clean]
    delta = sum(s["principal"][rule]["results"]["mu2D_0.77"]["m2lnL"] - s["principal"][rule]["results"][NAME_B]["m2lnL"]
                for s in clean)   # positif : mu_2D moins bonne que H_B
    if "échec clair" in verdicts:
        return "H_B rejetée (échec clair sur un jeu indépendant)"
    if delta < -DECISION_MARGIN:
        return "mu_2D nettement meilleure : plongement khronométrique de la Note V42 en difficulté"
    if all(v == "cohérent" for v in verdicts) and delta >= 0:
        return "H_B adoptée comme loi de travail du Selle 1"
    return "non concluant"


def decide_law_robust(sets):
    """Règle secondaire 9.3 (ajoutée après le contrôle) : l'issue n'est « robuste » que si M1 et M2a la donnent toutes deux."""
    a, b = decide_law(sets, "M1"), decide_law(sets, "M2a")
    return a if a == b else "non concluant (M1 et M2a diffèrent)"


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--control", action="store_true")
    g.add_argument("--status", action="store_true")
    g.add_argument("--independent", metavar="DIR")
    ap.add_argument("--label")
    ap.add_argument("--n-boot", type=int, default=2000)
    a = ap.parse_args()
    if a.control:
        p = control(a.n_boot)
        if os.path.exists(CONTROL_JSON):
            old = json.load(open(CONTROL_JSON, encoding="utf-8"))
            same = old.get("results_sha256") == p["results_sha256"]
            print(f"Contrôle déjà gelé ; recalcul {'identique' if same else 'DIFFÉRENT'} (rien n'est écrit).")
            return 0 if same else 1
        json.dump(p, open(CONTROL_JSON, "w", encoding="utf-8"), indent=1, sort_keys=True, ensure_ascii=False)
        open(CONTROL_MD, "w", encoding="utf-8").write(control_report(p))
        print(control_report(p))
        return 0
    if a.status:
        m, _ = engine()
        st = m.independent_status()
        st["format_standard"] = sorted(os.path.relpath(d, BASE) for d in glob.glob(os.path.join(BASE, "data", "external", "*", "standard"))
                                       if os.path.isfile(os.path.join(d, "MANIFEST.json")))
        print(json.dumps(st, indent=1, ensure_ascii=False))
        return 0
    if not a.label:
        ap.error("--label est requis avec --independent")
    out_path = os.path.join(RESULTS, f"v41b_independent_{a.label}.json")
    if os.path.exists(out_path):
        print(f"{out_path} existe déjà : rien n'est écrit (un jeu n'est scoré qu'une fois).")
        return 1
    p = score(a.independent, a.n_boot)
    json.dump(p, open(out_path, "w", encoding="utf-8"), indent=1, sort_keys=True, ensure_ascii=False)
    print(json.dumps({k: p[k] for k in p if k.startswith("S4_")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
