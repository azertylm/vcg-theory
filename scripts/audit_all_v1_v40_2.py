"""Audit global V1 -> V40.2 + statut V41 : lanceur unique (ne pas utiliser python -I).

Exécute séquentiellement les contrôles disponibles, capture codes de sortie, durées et
empreintes SHA-256 des sorties, puis écrit :
  - results/audit_global_v1_v40_2.json  (données brutes)
  - results/AUDIT_GLOBAL_V1_V40_2.md    (rapport en quatre sections)

Ne modifie jamais les fichiers gelés V41 (protocole, EXCLUSIONS_LOG_V41.csv, inspection Zenodo) :
ils sont seulement lus et hachés. Les scripts 10, 11 et 12 (V41) ne sont PAS relancés.

Usage : python scripts/audit_all_v1_v40_2.py [--skip-run-all] [--skip-pytest]
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results")
PY = sys.executable

FROZEN = [
    "docs/PROTOCOL_INDEPENDENT_V41.md",
    "results/EXCLUSIONS_LOG_V41.csv",
    "results/ZENODO_21768240_INSPECTION.md",
    "results/V41_INDEPENDENT_REPORT.md",
    "results/v41_independent_results.json",
]
REQUIRED = [
    "archive/v11.1", "archive/v11.1/TAG_LEGACY_COMMIT.md", "data/sparc", "CORPUS_INTEGRAL_V1_V40_2.md",
    "HISTORY_V1_V40_2.md", "constants.yaml", "vcg_suite_v40_2.py", "scripts/08_sparc_sigma0_sio_v40_2.py",
    "scripts/09_sparc_ml_gradient_v40_3.py", "run_all.py", "docs/PROTOCOL_INDEPENDENT_V41.md",
    "docs/REGISTRE_CORRECTIONS_V30_V38.3.md", "archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md",
    "notes/DEDUPLICATION_LOG.md",
]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sh(cmd):
    return subprocess.run(cmd, cwd=BASE, capture_output=True, text=True).stdout.strip()


def run(name, cmd, timeout=1800):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=BASE, capture_output=True, text=True, timeout=timeout)
    out = p.stdout + p.stderr
    return {"name": name, "cmd": " ".join(cmd[1:] if cmd[0] == PY else cmd), "returncode": p.returncode,
            "seconds": round(time.time() - t0, 1), "stdout_sha256": hashlib.sha256(out.encode()).hexdigest(),
            "tail": out.strip().splitlines()[-6:]}


def inventory():
    inv = {"git_head": sh(["git", "rev-parse", "HEAD"]), "git_branch": sh(["git", "branch", "--show-current"]),
           "git_dirty_before": sh(["git", "status", "--short"]).splitlines(), "required": {}}
    for r in REQUIRED:
        inv["required"][r] = os.path.exists(os.path.join(BASE, r))
    pdfs = sorted(glob.glob(os.path.join(BASE, "notes", "**", "*.pdf"), recursive=True))
    hashes = [sha(p) for p in pdfs]
    inv["pdf_count"] = len(pdfs)
    inv["pdf_unique_sha256"] = len(set(hashes))
    inv["pdf_duplicates"] = len(hashes) - len(set(hashes))
    inv["sparc_rotmod_files"] = len(glob.glob(os.path.join(BASE, "data", "sparc", "*_rotmod.dat")))
    inv["frozen_sha256_before"] = {f: sha(os.path.join(BASE, f)) for f in FROZEN if os.path.exists(os.path.join(BASE, f))}
    return inv


def load(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return json.load(f)


def parse_pytest(tail):
    txt = " ".join(tail)
    m = {k: int(v) for v, k in re.findall(r"(\d+) (passed|failed|error|errors|skipped)", txt)}
    return m


def fmt(x, nd=3):
    return f"{x:+.{nd}f}"


def numeric_section():
    out = []
    try:
        r = load("results/sparc_v40_2_real_audit.json")["a0_main"]
        out.append(f"- **SPARC V40.2 réel** : {r['n_galaxies']} galaxies, {r['n_points']} points (a₀ = 0,77e-10).")
        for k, reg_d in r["sigma0_slopes"].items():
            for reg, b in reg_d.items():
                if b:
                    out.append(f"  - Σ₀ `{k}` / `{reg}` : N = {b['N']}, pente {fmt(b['slope'])} ± {b['se_boot']:.3f} dex/dex "
                               f"({b['sigma_vs_mu2d']:+.1f}σ vs μ₂D, {b['sigma_vs_lcdm']:+.1f}σ vs ΛCDM).")
    except Exception as e:  # noqa
        out.append(f"- SPARC V40.2 : lecture impossible ({e!r}).")
    try:
        m = load("results/sparc_v40_3_ml_audit.json")["audit"]
        out.append(f"- **V40.3 (gradient M/L)** : {m['n_galaxies']} galaxies, {m['n_points']} points ; sélection C corrigée `max`.")
        for name, mod in m["models"].items():
            g = mod["sigma0_slopes"].get("all_galaxies", {}).get("all_points")
            t = mod["sigma0_slopes"].get("precise_distance_TRGB_Cepheid", {})
            t = next(iter(t.values()), None) if t else None
            line = f"  - {name} : RMS {mod['rms_dex']:.4f} dex"
            if g:
                line += f" ; pente Σ₀ globale {fmt(g['slope'])} ± {g['se_boot']:.3f}"
            if t:
                line += f" ; TRGB/Cépheides {fmt(t['slope'])} ± {t['se_boot']:.3f} (N = {t['N']})"
            out.append(line + ".")
    except Exception as e:  # noqa
        out.append(f"- V40.3 : lecture impossible ({e!r}).")
    try:
        c = load("results/v41_independent_results.json")["control"]
        for mname in ("M1", "M2a"):
            for mod, d in c.get(mname, {}).items():
                out.append(f"- Contrôle V41 {mname} / {mod} : {d['n_gal']} galaxies, {d['n_pts']} points, biais {fmt(d['bias'])} ± {d['bias_err']:.3f}, RMS {d['rms']:.3f}.")
    except Exception as e:  # noqa
        out.append(f"- Contrôle V41 : lecture impossible ({e!r}).")
    return out


def write_report(inv, steps, final):
    pt = next((s for s in steps if s["name"] == "pytest"), None)
    pstat = parse_pytest(pt["tail"]) if pt else {}
    ok = [s for s in steps if s["returncode"] == 0]
    ko = [s for s in steps if s["returncode"] != 0]
    L = []
    L += ["# Audit global V1 → V40.2 + statut V41", "",
          "Calculs assistés par IA, non relus par des pairs. Rapport généré par `scripts/audit_all_v1_v40_2.py` ; données brutes dans `results/audit_global_v1_v40_2.json`.", "",
          f"- Commit audité : `{inv['git_head']}` (branche `{inv['git_branch']}`).",
          f"- Étapes exécutées : {len(steps)} ; réussies : {len(ok)} ; en échec : {len(ko)}.",
          f"- `pytest` : {pstat if pstat else 'non exécuté'}.", ""]
    L += ["## 0. Inventaire vérifié", "", "| Élément | Présent |", "| :--- | :--- |"]
    for k, v in inv["required"].items():
        L.append(f"| `{k}` | {'oui' if v else '**NON**'} |")
    L += ["", f"- PDF dans `notes/` : {inv['pdf_count']}, empreintes SHA-256 distinctes : {inv['pdf_unique_sha256']}, doublons : {inv['pdf_duplicates']}.",
          f"- Fichiers `*_rotmod.dat` dans `data/sparc/` : {inv['sparc_rotmod_files']} (SPARC complet : 175 galaxies ; 145 retenues après coupes, 2 696 points).",
          "- Tag `v11.1-legacy` : **absent de GitHub** (proxy HTTP 403) ; hash cible conservé dans `archive/v11.1/TAG_LEGACY_COMMIT.md`. Non tenté ici.", ""]
    L += ["## (i) Contrôles numériques exécutés", "", "| Étape | Commande | Code | Durée (s) | SHA-256 de la sortie |", "| :--- | :--- | :-: | -: | :--- |"]
    for s in steps:
        L.append(f"| {s['name']} | `{s['cmd']}` | {s['returncode']} | {s['seconds']} | `{s['stdout_sha256'][:16]}…` |")
    L += ["", "Périmètre numérique (lu dans les JSON régénérés) :", ""] + numeric_section()
    L += ["", "Réserves :", "- La pente Σ₀ de `mu2d_sparc.py` est un estimateur grossier (Υ★ fixes) ; ce n'est pas le test à 4,7σ.",
          "- Le contrôle SPARC V41 (62 galaxies, 1 543 points) est lu depuis `results/v41_independent_results.json`, non relancé.", ""]
    L += ["## (ii) Rétractations et errata archivés", "",
          "Synthèse factuelle ; les fiches complètes restent dans `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `HISTORY_V1_V40_2.md` (non réécrits).", "",
          "| Élément | Correction | Statut de vérification |", "| :--- | :--- | :--- |",
          "| Q₂ en ξ⁻⁷ (V30.0) | Remplacé par ξ⁻³ | Recalculé (`vcg_checks.py`, bloc B2) |",
          "| Facteur 1/6 de Q₂ (V38.0) | Facteur 1/15 | Recalculé (B2, scripts 08/09) |",
          "| Branche B (3,1–4,1 kau) | Exclue (Cassini) | Recalculé (B2) ; Gaia DR4 : analyse préliminaire non relue |",
          "| a₀ = 0,875e-10 | a₀ = 0,77e-10 m/s² (SPARC) ; accord 1,4 % avec cH_Λ/(2π) retiré | Ajustement recalculé (B5) |",
          "| Quench en 9 Myr | Suspendu ; ≈ 2 Gyr | Non recalculé |",
          "| ln B de V35.2 | Retiré (aucune vraisemblance) | Sans objet |",
          "| Sélection C (V40.3) | `min` → `max` (erratum 18/12/2026) | Corrigé et testé (`tests/test_vcg_v40_3.py`) |",
          "| Notes V38.1 et V38.3 | Absentes du dépôt | Résultats 300–302 et 307–310 **non vérifiés** |", ""]
    L += ["## (iii) 10 no-go théoriques", "",
          "Catalogue d'obstructions (pas une preuve formelle). Seul le ratio du n° 10 est recalculé par le code ; les neuf autres sont rapportés par les notes V38.4 → V40.1, **non recalculés**.", "",
          "| N° | Classe | Obstruction rapportée | Vérification ici |", "| :-: | :--- | :--- | :--- |"]
    nogo = [("1", "VCG expulsion (V38.4)", "R_pol = 0,21"), ("2", "VCG-SF une métrique (V38.5)", "double comptage +0,43 à +0,55 dex"),
            ("3", "VCG-SF disforme (V38.7)", "GW170817 : |α₂| = 3,35e-6"), ("4", "VCG-Uni / AeST-K(Q) (V38.8)", "Ly-α : c_s² ≤ 3e-10"),
            ("5", "Dipolaire BLT/BH (V39.0)", "fantôme, instabilité UV"), ("6", "Verlinde / DEW (V39.1)", "Saturne 8,4e6 × la borne"),
            ("7", "Inertie modifiée (V39.2)", "déficit de lentillage 3,8× à 30 kpc"), ("8", "Couplage baryon–MN (V39.4)", "σ/m ≥ 0,126 cm²/g"),
            ("9", "Horndeski c_T = c, Palatini (V40.0)", "invariance conforme de Maxwell 4D"),
            ("10", "f(T), f(Q), bimétrique (V40.1)", "|Q_FLRW|/|Q_gal| = 217")]
    for n, c, o in nogo:
        L.append(f"| {n} | {c} | {o} | {'**recalculé** (bloc B4, 217,0)' if n == '10' else 'non recalculé'} |")
    L += ["", "Réserve Lyman-α : en φ = 0 la croissance est newtonienne, donc les bornes Ly-α dérivées en gravité newtonienne s'y appliquent. Points analytiques non recoupés : décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité, verrou A'.", ""]
    L += ["## (iv) Blocage externe V41", "",
          "Verdict mécanique du protocole gelé : **non concluant** pour LITTLE THINGS et THINGS, faute de profils baryoniques admissibles.", "",
          "- Oh+2015 (VizieR J/AJ/149/180) : pas de Vgas(r) ni V★(r) ; seulement courbes totales/DM en unités normalisées et masses intégrées.",
          "- de Blok+2008 (J/AJ/136/2648) : absent de VizieR (seul Walter+2008, sans courbes).",
          "- Zenodo 21768240 : Vgas/Vdisk/Vbul uniquement pour SPARC.",
          "- 24 galaxies exclues (18 LITTLE THINGS + 6 THINGS), motif `baryonic_tables_unavailable` (`results/EXCLUSIONS_LOG_V41.csv`).",
          "- Contrôle SPARC (62 galaxies) exécuté ; aucun score sur données indépendantes.",
          "- Test indépendant réel : nécessite une autre source et un amendement B écrit avant tout calcul.", ""]
    L += ["", "Intégrité des fichiers gelés (SHA-256 avant / après l'audit) :", "", "| Fichier | Inchangé |", "| :--- | :-: |"]
    for f, h in final["frozen_compare"].items():
        L.append(f"| `{f}` | {'oui' if h else '**NON**'} |")
    L += ["", "## Exclusions et limites", "",
          "- Scripts V41 10, 11, 12 non relancés (ils réécrivent des fichiers gelés).",
          "- Tag `v11.1-legacy` non poussé.",
          "- Les prévisions SNR/Euclid/Gaia et les nombres des 9 premiers no-go restent « non recalculés »."]
    if ko:
        L += ["", "### Étapes en échec", ""] + [f"- **{s['name']}** (code {s['returncode']}) : `{s['tail'][-1] if s['tail'] else ''}`" for s in ko]
    with open(os.path.join(RES, "AUDIT_GLOBAL_V1_V40_2.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-run-all", action="store_true")
    ap.add_argument("--skip-pytest", action="store_true")
    a = ap.parse_args()
    inv = inventory()
    steps = [run("vcg_suite_v40_2", [PY, "vcg_suite_v40_2.py"]),
             run("audit SPARC Σ₀/S_io (V40.2)", [PY, "scripts/08_sparc_sigma0_sio_v40_2.py"]),
             run("audit M/L (V40.3)", [PY, "scripts/09_sparc_ml_gradient_v40_3.py"]),
             run("vérif. V38.3", [PY, "scripts/08_verification_v38_3.py"]),
             run("vérif. V40.2", [PY, "scripts/09_verification_v40_2.py"])]
    if not a.skip_run_all:
        steps.append(run("run_all", [PY, "run_all.py"]))
    if not a.skip_pytest:
        steps.append(run("pytest", [PY, "-m", "pytest", "-v", "--tb=short", "-p", "no:cacheprovider"]))
    frozen_after = {f: sha(os.path.join(BASE, f)) for f in inv["frozen_sha256_before"]}
    final = {"frozen_compare": {f: frozen_after[f] == inv["frozen_sha256_before"][f] for f in frozen_after}}
    with open(os.path.join(RES, "audit_global_v1_v40_2.json"), "w", encoding="utf-8") as f:
        json.dump({"inventory": inv, "steps": steps, "frozen_unchanged": final["frozen_compare"]}, f, indent=2, ensure_ascii=False)
    write_report(inv, steps, final)
    bad = [s["name"] for s in steps if s["returncode"] != 0] + [f for f, ok in final["frozen_compare"].items() if not ok]
    missing = [k for k, v in inv["required"].items() if not v]
    print(f"étapes : {len(steps)}, échecs : {bad or 'aucun'}, manquants : {missing or 'aucun'}")
    sys.exit(1 if (bad or missing or inv["pdf_duplicates"]) else 0)


if __name__ == "__main__":
    main()
