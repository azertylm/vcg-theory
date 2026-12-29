"""Régénère CORPUS_INTEGRAL_V1_V40_2.md et le bloc de résultats réels de docs/DETAILS_TECHNIQUES.md (l'ancien README) à partir de notes/ et de
results/sparc_v40_2_real_audit.json. Usage : python scripts/make_docs_v40_2.py"""
import json
import os
import re
import urllib.parse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
R = json.load(open("results/sparc_v40_2_real_audit.json", encoding="utf-8"))
M, B = R["a0_main"], R["a0_best_fit"]


def f(x, nd=3):
    return "—" if x is None else f"{x:+.{nd}f}"


def sigma_table():
    L = ["| Pente Σ₀ (dex/dex), a₀ = 0,77 | N | pente ± err boot | σ vs μ₂D | σ vs ΛCDM AC+FB | a₀ = 0,7675 |", "|---|--:|--:|--:|--:|--:|"]
    names = {"all_galaxies": "Toutes galaxies", "gas_gt_0.70": "Gaz f_gas > 0,70", "gas_gt_0.75": "Gaz f_gas > 0,75",
             "precise_distance_TRGB_Cepheid": "Distances TRGB / Céphéides"}
    regs = {"all_points": "tous points", "deep_gbar_lt_3e-11": "profond g_bar < 3e-11"}
    for sn, rs in M["sigma0_slopes"].items():
        for rn, b in rs.items():
            if b:
                b2 = B["sigma0_slopes"][sn][rn]
                L.append(f"| {names[sn]}, {regs[rn]} | {b['N']} | {f(b['slope'])} ± {b['se_boot']:.3f} | {f(b['sigma_vs_mu2d'],1)} | {f(b['sigma_vs_lcdm'],1)} | {f(b2['slope'])} |")
    return L


def sio_table():
    L = ["| S_io | Échantillon | N | ⟨S_io⟩ | std(S_io) | pente Σ₀ ± boot | σ vs μ₂D (+0,003) | σ vs ΛCDM (−0,094) |", "|---|---|--:|--:|--:|--:|--:|--:|"]
    for d in ("A", "B"):
        for sn, v in M["S_io"][d].items():
            if "mean" not in v:
                continue
            s = v["slope"]
            L.append(f"| Déf. {d} | {sn} | {v['N']} | {f(v['mean'])} ± {v['mean_err']:.3f} | {v['std']:.3f} ± {v['std_err']:.3f} | {f(s['slope'])} ± {s['se_boot']:.3f} | {f(s['sigma_vs_mu2d'],1)} | {f(s['sigma_vs_lcdm'],1)} |")
    return L


def rd_lines():
    r = M["rd_control"]
    return [f"- Pente naïve dΔ_RAR/dlog R_d (régime profond) : {f(r['all_galaxies']['slope'])} ± {r['all_galaxies']['se_boot']:.3f} (toutes, N={r['all_galaxies']['N']}) ; "
            f"{f(r['precise_distance_TRGB_Cepheid']['slope'])} ± {r['precise_distance_TRGB_Cepheid']['se_boot']:.3f} (distances TRGB/Céphéides, N={r['precise_distance_TRGB_Cepheid']['N']})."]


READING = [
    "Lecture honnête :",
    "- Les pentes Σ₀ sont positives (+0,03 global, +0,10 en HI pur, +0,09 à +0,11 avec distances précises) : elles excluent la pente ΛCDM AC+FB à 3,7–4,5σ, mais celles à distances précises sont aussi à 2,3–2,5σ **au-dessus** de μ₂D (+0,003).",
    "- La dispersion de S_io (0,13–0,21 dex) dépasse nettement les 0,047 dex attendus pour μ₂D et les 0,107 dex de ΛCDM : avec des rapports M/L fixes et sans ajustement des nuisances, cette dispersion ne départage pas les modèles.",
    "- Les pentes S_io (+0,04 à +0,06) sont compatibles avec μ₂D à 1,1–1,4σ et écartées de ΛCDM à 2,8–5,2σ (échantillon complet).",
    "- Estimateurs grossiers (Υ\\* fixes 0,5/0,7, distances et inclinaisons non ajustées) : ce n'est pas le test à 4,7σ de la note V40.2.",
]


def inventory():
    dirs = [("archive/notes_historiques/v01_v11", "V1 → V11"), ("archive/notes_historiques/v12_v29", "V12 → V29"), ("archive/notes_historiques/v30_v37", "V30 → V37"), ("archive/notes_historiques/v38_v40", "V38 → V40.2"), ("archive/notes_historiques/autres", "Sans numéro de version")]
    out, tot = [], 0
    for d, t in dirs:
        fs = sorted((p for p in os.listdir(d) if p.endswith(".pdf")), key=str.lower)
        tot += len(fs)
        out.append(f"### `{d}/` — {t} ({len(fs)} PDF)\n")
        out += [f"- [{p}]({d}/{urllib.parse.quote(p)})" for p in fs]
        out.append("")
    return out, tot


def history_section(n):
    t = open("HISTORY_V1_V40_2.md", encoding="utf-8").read()
    m = re.search(rf"(## {n}\. .*?)(?=\n## \d+\. |\Z)", t, re.S)
    return m.group(1).strip()


def corpus():
    inv, tot = inventory()
    L = ["# Corpus intégral VCG, V1 → V40.2", "",
         "*Calculs assistés par IA, non relus par des pairs. Programme exploratoire.*", "",
         "Auteur : Valentin Richaud · Dernière note : V40.2 (17 décembre 2026), 362 résultats documentés au total.", "",
         f"## 1. Inventaire des PDF ({tot} fichiers uniques)", "",
         "Classement par numéro de version lu dans le nom. Doublons binaires (SHA-256) supprimés : voir [`archive/notes_historiques/DEDUPLICATION_LOG.md`](archive/notes_historiques/DEDUPLICATION_LOG.md). Les PDF sans numéro sont dans `archive/notes_historiques/autres/`.", ""] + inv
    L += ["## 2. Chronologie, errata, 10 classes closes, socle et tests", "",
          "Détail complet dans [`HISTORY_V1_V40_2.md`](HISTORY_V1_V40_2.md). Registres : [V30 → V38.3](docs/REGISTRE_CORRECTIONS_V30_V38.3.md), [V1 → V11.1](archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md).", "",
          history_section(1), "", history_section(2), "", history_section(3), "", history_section(4), ""]
    L += ["## 3. Mesures réelles SPARC (v40.2)", "",
          f"Source : `scripts/08_sparc_sigma0_sio_v40_2.py` → [`results/sparc_v40_2_real_audit.json`](results/sparc_v40_2_real_audit.json) et [`results/SPARC_V40_2_REPORT.md`](results/SPARC_V40_2_REPORT.md). "
          f"{M['n_galaxies']} galaxies, {M['n_points']} points ; bootstrap par galaxie, {M['n_boot']} tirages, graine {M['seed']}. Empreinte SHA-256 des données : `{R['data_sha256']}`.", ""]
    L += sigma_table() + [""] + sio_table() + [""] + rd_lines() + [""] + READING + [""]
    open("CORPUS_INTEGRAL_V1_V40_2.md", "w", encoding="utf-8").write("\n".join(L) + "\n")


def readme():
    t = open("docs/DETAILS_TECHNIQUES.md", encoding="utf-8").read()
    blk = ["<!-- SPARC-REAL:BEGIN (généré par scripts/make_docs_v40_2.py) -->", "",
           f"Mesure réelle sur `data/sparc/` ({M['n_galaxies']} galaxies, {M['n_points']} points). Ajustement μ₂D : a₀ = 0,7675 × 10⁻¹⁰ m/s², dispersion 0,057 dex, Δ(−2 ln L) = +4,2 face à McGaugh (`scripts/07_audit_v38.py`).", ""]
    blk += sigma_table() + [""] + sio_table() + [""] + rd_lines() + [""] + READING + ["", "Rapport complet : [`results/SPARC_V40_2_REPORT.md`](../results/SPARC_V40_2_REPORT.md). Méthodes et définitions : en-tête de `scripts/08_sparc_sigma0_sio_v40_2.py`.", "", "<!-- SPARC-REAL:END -->"]
    t = re.sub(r"<!-- SPARC-REAL:BEGIN.*?<!-- SPARC-REAL:END -->", "\n".join(blk), t, flags=re.S)
    open("docs/DETAILS_TECHNIQUES.md", "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    corpus()
    if "SPARC-REAL:BEGIN" in open("docs/DETAILS_TECHNIQUES.md", encoding="utf-8").read():
        readme()
