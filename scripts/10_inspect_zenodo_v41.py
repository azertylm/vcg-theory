"""
10_inspect_zenodo_v41.py
------------------------
Étape 2 du protocole pré-enregistré `docs/PROTOCOL_INDEPENDENT_V41.md` : inspection du corpus Zenodo
10.5281/zenodo.21768240 et recouvrement avec data/sparc/. AUCUN calcul de résidu, de mu_2D ou de McGaugh ici.

Ce que fait le script :
  1. interroge https://zenodo.org/api/records/21768240 (fichiers, tailles, sommes de contrôle, URLs) ;
  2. télécharge les fichiers dans un dossier temporaire (ou lit --local-dir : ZIP ou dossier téléchargé à la main) ;
  3. inventorie l'arborescence, les formats et les noms de colonnes de chaque fichier texte/CSV/FITS-table ;
     signale pour chaque relevé (SPARC, LITTLE THINGS, THINGS, WALLABY) la présence de Vobs, errV, Vgas, Vdisk,
     Vbul, SBdisk, Rdisk, D, i, Q ;
  4. audit neutre de data/sparc/ : galaxies Q == 1, N_pts >= 10, 30 <= i <= 85, points r > 0, V > 0, errV/V < 0,15 ;
  5. recouvrement nominal (noms normalisés + alias) entre chaque relevé et data/sparc/.
Sorties : data/external/zenodo_21768240_manifest.json, results/ZENODO_21768240_INSPECTION.md,
          results/EXCLUSIONS_LOG_V41_DRAFT.csv (doublons SPARC), results/zenodo_v41_inspection.json.

Usage : python scripts/10_inspect_zenodo_v41.py [--local-dir CHEMIN] [--no-network]
"""
import argparse
import csv
import glob
import hashlib
import io
import json
import os
import re
import shutil
import tarfile
import tempfile
import urllib.error
import urllib.request
import zipfile

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORD = "21768240"
STORE = os.path.join(BASE, "data", "external", "flynn_zenodo_21768240")  # copie versionnée (CC-BY 4.0, < 25 Mo)
REPORT = os.path.join(BASE, "results", "ZENODO_21768240_INSPECTION.md")
EXCL = os.path.join(BASE, "results", "EXCLUSIONS_LOG_V41.csv")
API = f"https://zenodo.org/api/records/{RECORD}"
SURVEYS = {"SPARC": ("sparc",), "LITTLE THINGS": ("little", "lt_", "littlethings", "oh2015", "oh15"),
           "THINGS": ("things", "deblok", "db08"), "WALLABY": ("wallaby",)}
WANTED = {"Vobs": ("vobs", "vrot", "v_obs", "vcirc", "vc"), "errV": ("errv", "e_v", "ev", "verr", "e_vrot", "err"),
          "Vgas": ("vgas", "v_gas"), "Vdisk": ("vdisk", "vstar", "v_disk", "vstars"), "Vbul": ("vbul", "v_bul", "vbulge"),
          "SBdisk": ("sbdisk", "sb_disk"), "Rdisk": ("rdisk", "rd", "r_d", "hr"), "D": ("dist", "distance", "d_mpc", "d"),
          "i": ("inc", "incl", "inclination", "i"), "Q": ("q", "quality", "qual")}


# ------------------------------------------------------------------ noms de galaxies
def norm(name):
    """NGC 2403 = NGC2403 = ngc02403 ; DDO 154 = DDO154 ; UGC 02885 = UGC2885."""
    s = re.sub(r"[\s_\-]+", "", str(name).strip().upper())
    s = s.replace("CVNIDWA", "CVNIDWA").replace("WLM", "WLM")
    m = re.match(r"^(NGC|UGC|DDO|IC|UGCA|ESO|KK|KKH|PGC|F)(\d+)(.*)$", s)
    if m:
        s = f"{m.group(1)}{int(m.group(2))}{m.group(3)}"
    return s


ALIAS_GROUPS = [  # désignations croisées usuelles (NED) des galaxies de LITTLE THINGS / THINGS
    {"WLM", "DDO221", "UGCA444"}, {"CVNIDWA", "UGCA292"}, {"IC10", "UGC192"}, {"NGC6822", "DDO209"},
    {"DDO210", "AQUARIUS"}, {"HARO29", "MRK209", "UGCA281"}, {"HARO36", "UGC7950"}, {"DDO87", "UGC5918"},
    {"DDO154", "UGC8024", "NGC4789A"}, {"DDO168", "UGC8320"}, {"DDO126", "UGC7559"}, {"DDO133", "UGC7698"},
    {"NGC2366", "DDO42", "UGC3851"}, {"DDO50", "UGC4305", "HOII", "HOLMBERGII"}, {"HOI", "UGC5139", "DDO63", "HOLMBERGI"},
    {"DDO43", "UGC3860"}, {"DDO46", "UGC3966"}, {"DDO47", "UGC3974"}, {"DDO52", "UGC4426"}, {"DDO53", "UGC4459"},
    {"DDO70", "UGC5373", "SEXTANSB"}, {"DDO75", "UGCA205", "SEXTANSA"}, {"DDO101", "UGC6900"}, {"DDO216", "UGC12613"},
    {"IC1613", "DDO8", "UGC668"}, {"NGC1569", "UGC3056"}, {"NGC3738", "UGC6565"}, {"NGC925", "UGC1913"},
    {"NGC3031", "UGC5318", "M81"}, {"NGC3627", "UGC6346"}, {"NGC4736", "UGC7996"}, {"NGC4826", "UGC8062"},
    {"NGC3077", "UGC5398"}, {"NGC4449", "UGC7592"}, {"NGC4214", "UGC7278"}, {"NGC628", "UGC1149"},
    {"NGC3184", "UGC5557"}, {"NGC3351", "UGC5850"}, {"NGC5194", "UGC8493"}, {"NGC5457", "UGC8981"},
    {"NGC2403", "UGC3918"}, {"NGC2841", "UGC4966"}, {"NGC2903", "UGC5079"}, {"NGC2976", "UGC5221"},
    {"NGC3198", "UGC5572"}, {"NGC3521", "UGC6150"}, {"NGC5055", "UGC8334"}, {"NGC6946", "UGC11597"},
    {"NGC7331", "UGC12113"}, {"IC2574", "UGC5666", "DDO81"}, {"UGC8508"}, {"F564V3"}]
ALIASES = {}
for _g in ALIAS_GROUPS:
    for _n in _g:
        ALIASES[_n] = set(_g) - {_n}


def keys(name):
    n = norm(name)
    return {n} | ALIASES.get(n, set())


# ------------------------------------------------------------------ SPARC local
def read_sparc_table(path):
    out, started = {}, 0
    for line in open(path, encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        c = line.split()
        if started >= 4 and len(c) >= 19:
            out[c[0]] = dict(inc=float(c[5]), Q=int(c[17]))
    return out


def sparc_audit(sparc_dir):
    t = read_sparc_table(os.path.join(sparc_dir, "SPARC_Lelli2016c.mrt"))
    names, hq, counts = [], [], dict(table=len(t), rotmod=0, Q1=0, Q1_raw_npts10=0, Q1_npts10=0, Q1_npts10_inc=0, Q1_inc_lt30=0, Q1_inc_gt85=0)
    for f in sorted(glob.glob(os.path.join(sparc_dir, "*_rotmod.dat"))):
        n = os.path.basename(f)[: -len("_rotmod.dat")]
        names.append(n)
        counts["rotmod"] += 1
        g = t.get(n)
        if g is None or g["Q"] != 1:
            continue
        counts["Q1"] += 1
        counts["Q1_inc_lt30"] += g["inc"] < 30
        counts["Q1_inc_gt85"] += g["inc"] > 85
        d = np.loadtxt(f, comments="#")
        counts["Q1_raw_npts10"] += len(d) >= 10
        R, V, eV = d[:, 0], d[:, 1], d[:, 2]
        k = (R > 0) & (V > 0) & (eV < 0.15 * V)
        if k.sum() >= 10:
            counts["Q1_npts10"] += 1
            if 30 <= g["inc"] <= 85:
                counts["Q1_npts10_inc"] += 1
                hq.append(n)
    return names, hq, counts


# ------------------------------------------------------------------ Zenodo
def fetch_json(url, timeout=60):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=timeout) as r:
        return json.load(r)


def download(url, dest, timeout=300):
    with urllib.request.urlopen(url, timeout=timeout) as r, open(dest, "wb") as f:
        shutil.copyfileobj(r, f)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def extract_all(path, dest):
    """Décompresse récursivement ZIP/TAR dans dest (fichiers non exécutés ; .docx/.xlsx laissés entiers)."""
    if path.lower().endswith((".docx", ".xlsx")):
        return
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            z.extractall(dest)
    elif tarfile.is_tarfile(path):
        with tarfile.open(path) as z:
            z.extractall(dest, filter="data")
    else:
        return
    for p in glob.glob(os.path.join(dest, "**", "*"), recursive=True):
        if os.path.isfile(p) and (p.lower().endswith((".zip", ".tar", ".tgz", ".tar.gz"))):
            extract_all(p, os.path.splitext(p)[0] + "_x")


def survey_of(path):
    p = path.lower()
    for s, tags in SURVEYS.items():
        if any(t in p for t in tags):
            return s
    return "autre"


def header_columns(path):
    """Noms de colonnes lus dans l'en-tête (CSV, texte à commentaire '#', MRT/CDS). Pas de lecture des valeurs."""
    try:
        txt = open(path, encoding="utf-8", errors="replace").read(20000)
    except OSError:
        return []
    lines = txt.splitlines()
    if path.lower().endswith((".csv", ".tsv")) and lines:
        return [c.strip() for c in re.split(r"[,\t;]", lines[0]) if c.strip()]
    if "Byte-by-byte" in txt:
        cols = []
        for ln in lines:
            m = re.match(r"^\s*\d+-\s*\d+\s+\S+\s+\S+\s+(\S+)", ln)
            if m:
                cols.append(m.group(1))
        return cols
    for ln in lines[:40]:
        if ln.startswith("#") and len(ln.split()) > 2 and not re.search(r"\d+\.\d+", ln):
            return ln.lstrip("#").split()
    return []


def flags(columns):
    low = [re.sub(r"[^a-z0-9_]", "", c.lower()) for c in columns]
    return {k: any(c in alias or c.startswith(alias) and len(alias) > 2 for c in low for alias in al) for k, al in WANTED.items()}


def galaxy_names_in(path, survey):
    """Noms de galaxies d'un fichier : nom de fichier (une galaxie par fichier) ou première colonne d'un catalogue."""
    b = os.path.basename(path)
    m = re.match(r"^([A-Za-z]+[ _-]?\d+[A-Za-z0-9\-]*|[A-Za-z]+)[_.]", b)
    names = set()
    if m and survey != "autre" and (re.search(r"\d", m.group(1)) or norm(m.group(1)) in ("WLM", "CVNIDWA")):
        names.add(m.group(1))  # une galaxie par fichier : le nom doit porter un numéro (sauf WLM, CVnIdwA)
    if path.lower().endswith((".csv", ".tsv", ".txt", ".dat", ".mrt")):
        try:
            rows = list(csv.reader(io.StringIO(open(path, encoding="utf-8", errors="replace").read(200000)), delimiter=","))
            hdr = [h.strip().lower() for h in rows[0]] if rows else []
            j = next((i for i, h in enumerate(hdr) if h in ("galaxy", "name", "galaxy_name", "id", "object")), None)
            if j is not None:
                names |= {r[j].strip() for r in rows[1:] if len(r) > j and r[j].strip()}
        except Exception:
            pass
    return names


SURVEY_NAMES = {"SPARC": "SPARC", "LITTLE_THINGS": "LITTLE THINGS", "LITTLE THINGS": "LITTLE THINGS",
                "THINGS": "THINGS", "WALLABY": "WALLABY"}
JSON_FLAGS = {"Vobs": ("Vobs", "Vrot"), "errV": ("errV", "e_Vrot"), "Vgas": ("Vgas",), "Vdisk": ("Vdisk",),
              "Vbul": ("Vbul",), "SBdisk": ("SBdisk",), "Rdisk": ("Rdisk", "rdisk_kpc", "Rd_kpc"),
              "D": ("distance_mpc",), "i": ("inc_deg",), "Q": ("Q", "sparc_Q", "quality_flag")}


def json_galaxies(root):
    """Galaxies du corpus (fichiers par galaxie, ou tableau 'galaxies' du JSON maître), dédoublonnées par (relevé, nom)."""
    out = {}
    for p in sorted(glob.glob(os.path.join(root, "**", "*.json"), recursive=True)):
        try:
            d = json.load(open(p, encoding="utf-8"))
        except (ValueError, OSError):
            continue
        items = [d["galaxy"]] if isinstance(d, dict) and isinstance(d.get("galaxy"), dict) else \
            (d.get("galaxies") if isinstance(d, dict) and isinstance(d.get("galaxies"), list) else [])
        for g in items:
            if not isinstance(g, dict) or "galaxy" not in g:
                continue
            s = SURVEY_NAMES.get(str(g.get("survey", "")).upper().replace("-", "_"), str(g.get("survey")))
            key = (s, str(g["galaxy"]))
            if key not in out or len(g.get("data") or []) > len(out[key].get("data") or []):
                out[key] = g
    return out


def survey_summary(gals):
    """Par relevé : colonnes par point, champs galaxie, drapeaux, et comptages neutres (sans aucun modèle)."""
    per = {}
    for (s, name), g in gals.items():
        d = per.setdefault(s, dict(files=0, point_columns=set(), galaxy_fields=set(), galaxies=[], with_data=[], neutral={}))
        d["files"] += 1
        d["galaxies"].append(name)
        rows = g.get("data") or []
        for r in rows[:1]:
            d["point_columns"] |= set(r)
        d["galaxy_fields"] |= {k for k, v in g.items() if v is not None and k not in ("data", "columns")}
        if rows:
            d["with_data"].append(name)
            vk = "Vobs" if "Vobs" in rows[0] else "Vrot"
            ek = "errV" if "errV" in rows[0] else ("e_Vrot" if "e_Vrot" in rows[0] else None)
            good = [r for r in rows if (r.get("Rad") or 0) > 0 and (r.get(vk) or 0) > 0
                    and (ek is None or (r.get(ek) is not None and r[ek] < 0.15 * r[vk]))]
            inc = g.get("inc_deg")
            d["neutral"][name] = dict(n_points=len(rows), n_good=len(good) if ek else None,
                                      inc=inc, inc_ok=(inc is not None and 30 <= inc <= 85))
    for s, d in per.items():
        allk = d["point_columns"] | d["galaxy_fields"]
        d["flags"] = {k: any(a in allk for a in al) for k, al in JSON_FLAGS.items()}
        d["columns"] = sorted(d["point_columns"])
        d["galaxy_fields"] = sorted(d["galaxy_fields"])
        d["point_columns"] = sorted(d["point_columns"])
        d["galaxies"] = sorted(d["galaxies"])
    return per


def inspect_tree(root):
    files, per_survey = [], {}
    for p in sorted(glob.glob(os.path.join(root, "**", "*"), recursive=True)):
        if not os.path.isfile(p):
            continue
        rel = os.path.relpath(p, root)
        s = survey_of(rel)
        cols = header_columns(p)
        files.append(dict(path=rel, survey=s, size=os.path.getsize(p), sha256=sha256(p), columns=cols))
        d = per_survey.setdefault(s, dict(files=0, columns=set(), galaxies=set()))
        d["files"] += 1
        d["columns"] |= set(cols)
        d["galaxies"] |= galaxy_names_in(p, s)
    gals = json_galaxies(root)
    if gals:  # corpus JSON (Flynn v7) : on lit les vrais champs, pas les noms de fichiers
        return files, survey_summary(gals)
    for s, d in per_survey.items():
        d["flags"] = flags(sorted(d["columns"]))
        d["columns"] = sorted(d["columns"])
        d["galaxies"] = sorted(d["galaxies"])
    return files, per_survey


def overlap(per_survey, sparc_names):
    sk = {}
    for n in sparc_names:
        for k in keys(n):
            sk[k] = n
    out = {}
    for s, d in per_survey.items():
        if s in ("SPARC", "autre"):
            continue
        dup = {g: sk[next(k for k in keys(g) if k in sk)] for g in d["galaxies"] if any(k in sk for k in keys(g))}
        indep = sorted(set(d["galaxies"]) - set(dup))
        neu = d.get("neutral", {})
        withdata = [g for g in indep if g in neu]
        def ok(g, nmin):
            x = neu[g]
            return x["inc_ok"] and (x["n_good"] if x["n_good"] is not None else x["n_points"]) >= nmin
        out[s] = dict(total=len(d["galaxies"]), in_sparc=sorted(dup.items()), independent=indep,
                      independent_with_rc=withdata, independent_no_rc=sorted(set(indep) - set(withdata)),
                      independent_neutral_npts6=[g for g in withdata if ok(g, 6)],
                      independent_neutral_npts10=[g for g in withdata if ok(g, 10)],
                      baryonic_columns_present=all(d["flags"][k] for k in ("Vgas", "Vdisk")))
    return out


# ------------------------------------------------------------------ rapport
def write_outputs(status, record, files, per_survey, ov, sparc, note=""):
    names, hq, counts = sparc
    os.makedirs(os.path.join(BASE, "data", "external"), exist_ok=True)
    manifest = dict(record=RECORD, doi="10.5281/zenodo.21768240", network_status=status,
                    record_files=[dict(key=f.get("key"), size=f.get("size"), checksum=f.get("checksum"),
                                       url=(f.get("links") or {}).get("self")) for f in (record or {}).get("files", [])],
                    extracted_files=[{k: v for k, v in f.items() if k != "columns"} for f in files])
    json.dump(manifest, open(os.path.join(BASE, "data", "external", "zenodo_21768240_manifest.json"), "w", encoding="utf-8"), indent=1)
    json.dump(dict(status=status, sparc_counts=counts, sparc_hq=hq,
                   surveys={s: {k: v for k, v in d.items()} for s, d in per_survey.items()}, overlap=ov),
              open(os.path.join(BASE, "results", "zenodo_v41_inspection.json"), "w", encoding="utf-8"), indent=1, sort_keys=True)
    with open(EXCL, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["galaxy", "survey", "reason", "detail"])
        for s, o in ov.items():
            for g, sp in o["in_sparc"]:
                w.writerow([g, s, "present_in_SPARC", f"SPARC name {sp}"])
            for g in o.get("independent_no_rc", []):
                w.writerow([g, s, "no_rotation_curve_in_corpus", "metadata only"])
            if not o["baryonic_columns_present"]:
                for g in o.get("independent_with_rc", []):
                    w.writerow([g, s, "pending_baryonic_decomposition", "no Vgas/Vdisk in Zenodo; VizieR/literature complement required, else excluded"])
    L = ["# Inspection du corpus Zenodo V41 (étape 2 du protocole)", "",
         "*Calculs assistés par IA, non relus par des pairs. Aucun résidu ni score μ₂D / McGaugh n'est calculé à cette étape.*", "",
         "Protocole gelé : [`docs/PROTOCOL_INDEPENDENT_V41.md`](../docs/PROTOCOL_INDEPENDENT_V41.md).", "",
         "## 1. Accès au corpus", "", f"- Enregistrement : `10.5281/zenodo.21768240` (API `{API}`)", f"- Statut : **{status}**"] + ([f"- {note}"] if note else []) + [""]
    if record:
        md = record.get("metadata", {})
        L += [f"- Titre : {md.get('title')} · version : {md.get('version')} · publié le {md.get('publication_date')}", "",
              "| Fichier | Taille (octets) | Somme de contrôle |", "|---|--:|---|"]
        L += [f"| `{f.get('key')}` | {f.get('size')} | `{f.get('checksum')}` |" for f in record.get("files", [])]
        L += ["", "Les scripts Python du corpus sont inventoriés mais jamais exécutés.", ""]
    if per_survey:
        L += ["## 2. Colonnes disponibles par relevé", "", "| Relevé | Galaxies | Colonnes par point | " + " | ".join(WANTED) + " |",
              "|---|--:|---|" + "---|" * len(WANTED)]
        for s, d in sorted(per_survey.items()):
            L.append(f"| {s} | {d['files']} | `{', '.join(d['columns'])}` | " + " | ".join("oui" if d["flags"][k] else "**non**" for k in WANTED) + " |")
        L += ["", "« oui » pour D et i : champs `distance_mpc` et `inc_deg` au niveau de la galaxie. Le champ `quality_tier` du corpus n'est pas le drapeau Q de SPARC.",
              "Champs complets : `results/zenodo_v41_inspection.json`.", "",
              "## 3. Recouvrement avec `data/sparc/` et éligibilité neutre", "",
              "Éligibilité neutre = critères du protocole qui ne dépendent d'aucun modèle (points r > 0, V > 0, errV/V < 0,15 ; 30° ≤ i ≤ 85°), avant la condition sur les baryons.", "",
              "| Relevé | Galaxies | Déjà dans SPARC | Hors SPARC | dont avec courbe | éligibles N ≥ 6 | éligibles N ≥ 10 | Vgas + Vdisk dans Zenodo |", "|---|--:|--:|--:|--:|--:|--:|---|"]
        for s, o in ov.items():
            L.append(f"| {s} | {o['total']} | {len(o['in_sparc'])} | {len(o['independent'])} | {len(o.get('independent_with_rc', []))} | "
                     f"{len(o.get('independent_neutral_npts6', []))} | {len(o.get('independent_neutral_npts10', []))} | "
                     f"{'oui' if o['baryonic_columns_present'] else '**non** : complément requis'} |")
        for s, o in ov.items():
            L += ["", f"**{s}**", "", "- Dans SPARC : " + (", ".join(f"{g} (= {sp})" for g, sp in o["in_sparc"]) or "aucune"),
                  "- Hors SPARC, éligibles (N ≥ 6) : " + (", ".join(o.get("independent_neutral_npts6", [])) or "aucune"),
                  "- Hors SPARC, sans courbe de rotation : " + (", ".join(o.get("independent_no_rc", [])) or "aucune")]
        L += ["", "## Conséquence pour le protocole", "",
              "Le protocole exclut toute galaxie sans décomposition baryonique publiée et vérifiable. Le corpus Zenodo ne fournit "
              "Vgas/Vdisk/Vbul que pour SPARC : les galaxies LITTLE THINGS et THINGS hors SPARC ne sont utilisables que si leurs "
              "modèles de masse publiés (Oh et al. 2015 pour LITTLE THINGS ; de Blok et al. 2008 pour THINGS) sont récupérés et "
              "versionnés. Sans ce complément, elles sont toutes exclues et la validation indépendante V41 n'a pas d'échantillon.", ""]
    else:
        L += ["## 2. Colonnes et recouvrement", "", "Non inspectés : le corpus n'a pas pu être obtenu. Relancer en local :", "",
              "```bash", "python scripts/10_inspect_zenodo_v41.py                      # avec accès réseau à zenodo.org",
              "python scripts/10_inspect_zenodo_v41.py --local-dir chemin/vers/archive.zip  # archive téléchargée à la main", "```", ""]
    L += ["", "## 4. Inventaire neutre de `data/sparc/`", "",
          "| Étape | Galaxies |", "|---|--:|",
          f"| Fichiers `*_rotmod.dat` | {counts['rotmod']} |", f"| Q == 1 (table 1) | {counts['Q1']} |",
          f"| Q == 1 et ≥ 10 points bruts (sans filtre errV) | {counts['Q1_raw_npts10']} |",
          f"| Q == 1 et ≥ 10 points retenus (r > 0, V > 0, errV/V < 0,15) | {counts['Q1_npts10']} |",
          f"| … et 30° ≤ i ≤ 85° (contrôle SPARC haute qualité du protocole) | **{counts['Q1_npts10_inc']}** |", "",
          f"Parmi les {counts['Q1']} galaxies Q = 1 : {counts['Q1_inc_lt30']} ont i < 30° et {counts['Q1_inc_gt85']} ont i > 85° (quasi par la tranche).", "",
          f"Comparaison : 99 galaxies Q = 1 annoncées pour SPARC ; 84 retenues par Flynn (avec ses exclusions propres à ω, non appliquées ici). "
          f"Écart avec Flynn : {counts['Q1_npts10_inc'] - 84:+d} galaxie(s).", "",
          "Liste du contrôle haute qualité : `results/zenodo_v41_inspection.json` (clé `sparc_hq`)."]
    open(REPORT, "w", encoding="utf-8").write("\n".join(L) + "\n")


def main(local_dir=None, network=True, note=""):
    sparc = sparc_audit(os.path.join(BASE, "data", "sparc"))
    record, files, per_survey, status = None, [], {}, ""
    tmp = tempfile.mkdtemp(prefix="zenodo_v41_")
    try:
        if local_dir:
            src = os.path.abspath(local_dir)
            if os.path.isdir(src):
                shutil.copytree(src, os.path.join(tmp, "x"))
            else:
                extract_all(src, os.path.join(tmp, "x"))
            status = f"archive locale inspectée ({os.path.basename(src)})"
        elif network:
            try:
                record = fetch_json(API)
                total = sum(f.get("size", 0) for f in record.get("files", []))
                keep = total < 25e6
                dl = STORE if keep else os.path.join(tmp, "dl")
                os.makedirs(dl, exist_ok=True)
                for f in record.get("files", []):
                    dest = os.path.join(dl, f["key"])
                    want = (f.get("checksum") or "").split(":")[-1]
                    if not (os.path.exists(dest) and hashlib.md5(open(dest, "rb").read()).hexdigest() == want):
                        download(f["links"]["self"], dest)
                    if want and hashlib.md5(open(dest, "rb").read()).hexdigest() != want:
                        raise OSError(f"somme MD5 incorrecte pour {f['key']}")
                    extract_all(dest, os.path.join(tmp, "x", os.path.splitext(f["key"])[0]))
                    if f["key"].lower().endswith((".docx", ".xlsx")) or (not zipfile.is_zipfile(dest) and not tarfile.is_tarfile(dest)):
                        os.makedirs(os.path.join(tmp, "x"), exist_ok=True)
                        shutil.copy(dest, os.path.join(tmp, "x", f["key"]))
                if keep:
                    with open(os.path.join(STORE, "CHECKSUMS.sha256"), "w", encoding="utf-8") as fh:
                        for f in sorted(record.get("files", []), key=lambda x: x["key"]):
                            fh.write(f"{sha256(os.path.join(STORE, f['key']))}  {f['key']}\n")
                    md = record.get("metadata", {})
                    open(os.path.join(STORE, "SOURCE.md"), "w", encoding="utf-8").write(
                        f"# Source\n\n{md.get('title')}\n\nAuteur : D. C. Flynn (EPS Research). DOI : 10.5281/zenodo.{RECORD}. "
                        f"Publié le {md.get('publication_date')}. Licence : {(md.get('license') or {}).get('id')}.\n\n"
                        "Copie non modifiée, versionnée pour la reproductibilité (empreintes : CHECKSUMS.sha256). "
                        "Les scripts Python du corpus ne sont jamais exécutés par ce dépôt.\n")
                status = "téléchargé depuis l'API Zenodo" + (" et versionné dans data/external/flynn_zenodo_21768240/" if keep else " (fichiers > 25 Mo non versionnés)")
            except urllib.error.HTTPError as e:
                status = f"bloqué : HTTP {e.code} ({e.reason})"
            except (urllib.error.URLError, OSError) as e:
                status = f"bloqué : {type(e).__name__} ({getattr(e, 'reason', e)})"
        else:
            status = "réseau désactivé (--no-network)"
        if os.path.isdir(os.path.join(tmp, "x")):
            files, per_survey = inspect_tree(os.path.join(tmp, "x"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    ov = overlap(per_survey, sparc[0]) if per_survey else {}
    write_outputs(status, record, files, per_survey, ov, sparc, note)
    return dict(status=status, sparc_counts=sparc[2], overlap={s: dict(total=o["total"], in_sparc=len(o["in_sparc"]),
                independent=len(o["independent"]), with_rc=len(o.get("independent_with_rc", [])),
                neutral_npts6=len(o.get("independent_neutral_npts6", [])), neutral_npts10=len(o.get("independent_neutral_npts10", [])),
                baryons=o["baryonic_columns_present"]) for s, o in ov.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--local-dir", help="ZIP/TAR ou dossier du corpus téléchargé à la main")
    ap.add_argument("--no-network", action="store_true")
    ap.add_argument("--note", default="", help="remarque ajoutée au rapport (ex. statut d'accès)")
    a = ap.parse_args()
    print(json.dumps(main(a.local_dir, not a.no_network, a.note), indent=1, ensure_ascii=False))
