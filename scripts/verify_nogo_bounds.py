"""Vérification des 10 no-go (catalogue d'obstructions V38.4 -> V40.1) : ce qui est chiffré, ce qui est documentaire.

Calculs assistés par IA, non relus par des pairs. Ne pas utiliser python -I.

Règle « zéro invention » : aucune valeur n'est introduite ici. Les nombres viennent de HISTORY_V1_V40_2.md (§3, table des 10
classes), de constants.yaml et de scripts/09_verification_v40_2.py. Chaque no-go reçoit un statut :

  numeric_check / kind = "recomputed"       : recalculé depuis constants.yaml (seul le n° 10 : ratio |Q_FLRW|/|Q_gal|).
  numeric_check / kind = "bound_in_repo"    : un seuil ou un ratio chiffré est versionné ; le script en vérifie la lecture
                                              et l'arithmétique (ratio > 1, borne implicite dérivée). Ce n'est PAS un recalcul
                                              de la physique : la valeur de la note n'est pas reproduite indépendamment.
  documentary_only                          : aucune borne chiffrée exploitable ; seule la présence de la fiche est vérifiée.

Les notes V38.4 à V40.1 ne sont pas dans le dépôt : leurs nombres restent « non recalculés » sauf le n° 10.

Usage : python scripts/verify_nogo_bounds.py        -> écrit results/nogo_bounds_check.json
"""
import hashlib
import importlib.util
import json
import os
import re
import sys

import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "nogo_bounds_check.json")
SOURCES = ["HISTORY_V1_V40_2.md", "CORPUS_INTEGRAL_V1_V40_2.md", "constants.yaml", "scripts/09_verification_v40_2.py"]


def _read(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return f.read()


def _sha(rel):
    with open(os.path.join(BASE, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _num(s):
    """'3,35e-6' -> 3.35e-6 ; '1 675' -> 1675 (espaces fines et normales retirées, virgule décimale)."""
    return float(re.sub(r"[\s\u202f\u00a0]", "", s).replace(",", "."))


def table_rows(text):
    """Lignes de la table §3 de HISTORY : {n: (classe, obstruction)}."""
    sec = text.split("## 3. Les 10 classes", 1)[1].split("\n## ", 1)[0].replace("\\|", "\u00a6")
    rows = {}
    for m in re.finditer(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$", sec, flags=re.M):
        rows[int(m.group(1))] = (m.group(2).replace("\u00a6", "|"), m.group(3).replace("\u00a6", "|"))
    return rows


def _v09():
    spec = importlib.util.spec_from_file_location("v09", os.path.join(BASE, "scripts", "09_verification_v40_2.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run():
    hist, corpus = _read("HISTORY_V1_V40_2.md"), _read("CORPUS_INTEGRAL_V1_V40_2.md")
    const = yaml.safe_load(_read("constants.yaml"))
    rows = table_rows(hist)
    corpus_rows = table_rows(corpus)
    items = []

    def base(n, status, kind=None, passed=True, **extra):
        cls, obs = rows.get(n, (None, None))
        d = {"n": n, "classe": cls, "obstruction_rapportee": obs, "status": status, "kind": kind,
             "in_history": n in rows, "in_corpus": n in corpus_rows and corpus_rows[n] == rows.get(n),
             "sources": ["HISTORY_V1_V40_2.md", "CORPUS_INTEGRAL_V1_V40_2.md"], "passed": passed}
        d.update(extra)
        d["passed"] = bool(d["passed"] and d["in_history"] and d["in_corpus"])
        items.append(d)

    # 1, 2, 4, 5, 7, 9 : documentaires. On vérifie seulement la présence des jetons de la fiche.
    doc_tokens = {1: ["R_pol = 0,21"], 2: ["+0,43", "+0,55"], 4: ["3e-10", "60 000"], 5: ["Fantôme"],
                  7: ["3,8", "30,3"], 9: ["Maxwell", "Palatini"]}
    for n, toks in doc_tokens.items():
        ok = n in rows and all(t in rows[n][1] for t in toks)
        base(n, "documentary_only", None, ok, tokens_checked=toks, note="non recalculé ; présence de la fiche seulement")

    # 3, 6, 8 : seuil/ratio chiffré versionné ; arithmétique sur les nombres rapportés.
    r3 = rows.get(3, ("", ""))[1]
    m = re.search(r"3,35e-6.*?1 ?675", r3.replace("\u202f", " ")) if r3 else None
    a2, f3 = (3.35e-6, 1675.0) if m else (None, None)
    base(3, "numeric_check", "bound_in_repo", bool(m and f3 > 1),
         reported={"alpha2_abs": a2, "factor_over_bound": f3},
         derived_not_independent={"implied_bound_alpha2": (a2 / f3) if m else None},
         note="borne implicite dérivée de deux nombres rapportés ; GW170817 non recalculé")

    sat = const["reference_systems"]["saturn"]["dark_density_max_g_cm3"]
    r6 = rows.get(6, ("", ""))[1]
    m6 = re.search(r"8,4e6", r6)
    f6 = 8.4e6 if m6 else None
    base(6, "numeric_check", "bound_in_repo", bool(m6 and sat > 0 and f6 > 1),
         reported={"factor_over_bound": f6}, bound_in_constants={"saturn_dark_density_max_g_cm3": sat,
                                                                  "file": "constants.yaml"},
         derived_not_independent={"implied_density_g_cm3": (f6 * sat) if m6 else None},
         note="le modèle Verlinde/DEW n'est pas recalculé ; z_eq = 545 non recalculé")

    r8 = rows.get(8, ("", ""))[1]
    m8 = re.search(r"0,126 cm²/g, 126 fois", r8)
    base(8, "numeric_check", "bound_in_repo", bool(m8),
         reported={"sigma_over_m_cm2_g": 0.126, "factor_over_limits": 126.0},
         derived_not_independent={"implied_limit_cm2_g": 0.126 / 126.0},
         note="limite implicite dérivée ; limites CMB/Ly-α non recalculées")

    # 10 : recalculé.
    v09 = _v09().run_and_return()
    ratio = v09["nogo10_Q_FLRW_over_Q_gal"]
    target = const["v40_2"]["nogo10_target_ratio"]
    tol = 1.0
    base(10, "numeric_check", "recomputed", abs(ratio - target) < tol and "217" in rows.get(10, ("", ""))[1],
         recomputed=ratio, target_constants_yaml=target, tolerance=tol,
         sources=["constants.yaml", "scripts/09_verification_v40_2.py"], note="|Q_FLRW(0)|/|Q_gal(a0)| avec a0 de constants.yaml")

    items.sort(key=lambda d: d["n"])
    counts = {"recomputed": sum(1 for d in items if d["kind"] == "recomputed"),
              "bound_in_repo": sum(1 for d in items if d["kind"] == "bound_in_repo"),
              "documentary_only": sum(1 for d in items if d["status"] == "documentary_only")}
    counts["numeric_check_total"] = counts["recomputed"] + counts["bound_in_repo"]
    payload = {"script": "scripts/verify_nogo_bounds.py", "n_nogo": len(items), "counts": counts,
               "all_passed": all(d["passed"] for d in items) and len(items) == 10,
               "source_sha256": {s: _sha(s) for s in SOURCES}, "items": items}
    payload["payload_sha256"] = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return payload


def main():
    p = run()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(p, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for d in p["items"]:
        print(f"no-go {d['n']:>2} : {d['status']:<17} {d['kind'] or '-':<14} {'OK' if d['passed'] else 'ECHEC'}  {d['classe']}")
    print(f"résumé : {p['counts']} ; tous OK : {p['all_passed']} ; sha256 {p['payload_sha256'][:16]}…")
    return 0 if p["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
