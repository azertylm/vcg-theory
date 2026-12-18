"""
12_fetch_vizier_v41.py
----------------------
Étape « tables baryoniques » du protocole V41 : récupère sur VizieR (miroir vizier.idia.ac.za, le site principal
cdsarc.cds.unistra.fr redirigeant vers lui) la description et les tables d'Oh et al. 2015 (J/AJ/149/180) et vérifie
l'existence de de Blok et al. 2008 (J/AJ/136/2648). Aucun calcul de modèle.

Sorties :
  data/external/oh2015_little_things/   catalogue.json, galaxies.tsv (tables 1 et 2), rotdmbar.tsv, rotdm.tsv, AUDIT.json,
                                        SOURCE.md, CHECKSUMS.sha256
  data/external/deblok2008_things/      catalogue_search.json, AUDIT.json, SOURCE.md, CHECKSUMS.sha256
AUDIT.json dit si des profils baryoniques Vgas(r) et V*(r) sont publiés (condition du protocole) ; le script 11 le lit.

Usage : python scripts/12_fetch_vizier_v41.py
"""
import hashlib
import json
import os
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRROR = "https://vizier.idia.ac.za"
OH = os.path.join(BASE, "data", "external", "oh2015_little_things")
DB = os.path.join(BASE, "data", "external", "deblok2008_things")


def get(url, timeout=120):
    with urllib.request.urlopen(url, timeout=timeout) as r:
        return r.read()


def catalogue(cat_id):
    return json.loads(get(f"{MIRROR}/viz-bin/cat2?q=_id:{cat_id.replace('/', '_')}&size=1"))


def table(cat_id, name):
    return get(f"{MIRROR}/viz-bin/asu-tsv?-source={cat_id}/{name}&-out.max=unlimited&-out.all")


def checksums(d):
    with open(os.path.join(d, "CHECKSUMS.sha256"), "w", encoding="utf-8") as f:
        for n in sorted(os.listdir(d)):
            if n != "CHECKSUMS.sha256":
                f.write(f"{hashlib.sha256(open(os.path.join(d, n), 'rb').read()).hexdigest()}  {n}\n")


def column_names(cat):
    hits = cat["hits"]["hits"]
    return {t["name"]: [c["name"] for c in t.get("columns", [])] for h in hits for t in h["_source"].get("tables", [])}


def has_baryon_profiles(cols):
    wanted = ("vgas", "vstar", "v*", "vdisk", "vbul", "vbar")
    return [t for t, cs in cols.items() if any(c.lower().replace("_", "") in wanted for c in cs)]


def types_in(tsv):
    rows = [l.split("\t") for l in tsv.decode("utf-8", "replace").splitlines() if l and not l.startswith("#")]
    hdr = rows[0]
    j = hdr.index("Type") if "Type" in hdr else None
    return sorted({r[j].strip() for r in rows[3:] if j is not None and len(r) > j and r[j].strip()})


def main():
    os.makedirs(OH, exist_ok=True)
    os.makedirs(DB, exist_ok=True)
    # ---------------- Oh et al. 2015
    cat = catalogue("J/AJ/149/180")
    json.dump(cat, open(os.path.join(OH, "catalogue.json"), "w", encoding="utf-8"), indent=1)
    cols = column_names(cat)
    for t in ("galaxies", "rotdmbar", "rotdm"):
        open(os.path.join(OH, f"{t}.tsv"), "wb").write(table("J/AJ/149/180", t))
    prof = has_baryon_profiles(cols)
    audit_oh = dict(catalogue="J/AJ/149/180", tables=cols, baryon_profile_tables=prof,
                    types={t: types_in(open(os.path.join(OH, f"{t}.tsv"), "rb").read()) for t in ("rotdmbar", "rotdm")},
                    available=bool(prof),
                    reason=("profils Vgas(r)/V*(r) publiés" if prof else
                            "aucun profil Vgas(r) ni V*(r) publié dans J/AJ/149/180 : seulement les courbes totales (rotdmbar) et "
                            "« matière noire seule » (rotdm) en unités normalisées R/R0.3, V/V0.3, et les masses intégrées Mgas, "
                            "MstarK (galaxies = tables 1 et 2). Reconstruire V_bar^2 = V_tot^2 - V_DM^2 imposerait le M/L propre à Oh+2015 (non "
                            "séparable gaz/étoiles, donc incompatible avec la règle M1/M2a gelée) : exclu par le protocole."))
    json.dump(audit_oh, open(os.path.join(OH, "AUDIT.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(os.path.join(OH, "SOURCE.md"), "w", encoding="utf-8").write(
        "# Source\n\nOh S.-H. et al. 2015, AJ 149, 180, « High-resolution mass models of dwarf galaxies from LITTLE THINGS ». "
        "VizieR J/AJ/149/180 (doi:10.26093/cds/vizier/be-4n-5m), récupéré le 18/12/2026 via le miroir vizier.idia.ac.za. "
        "Tables non modifiées (format TSV de VizieR) ; usage soumis aux conditions du CDS (citer l'article et VizieR).\n")
    checksums(OH)
    # ---------------- de Blok et al. 2008
    s1, s2 = catalogue("J/AJ/136/2648"), catalogue("J/AJ/136/2563")
    json.dump(dict(J_AJ_136_2648=s1, J_AJ_136_2563=s2), open(os.path.join(DB, "catalogue_search.json"), "w", encoding="utf-8"), indent=1)
    found = s1["hits"]["total"]["value"] > 0
    audit_db = dict(catalogue="J/AJ/136/2648", found_on_vizier=found, walter2008_tables=column_names(s2), available=False,
                    reason=("de Blok et al. 2008 (J/AJ/136/2648) absent de VizieR ; seul Walter et al. 2008 (J/AJ/136/2563 : "
                            "propriétés, spectres HI) y figure, sans courbe de rotation ni profil baryonique. Aucune décomposition "
                            "baryonique publiée et lisible par machine : exclu par le protocole.") if not found else
                    "catalogue trouvé : lire son ReadMe avant tout calcul")
    json.dump(audit_db, open(os.path.join(DB, "AUDIT.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    open(os.path.join(DB, "SOURCE.md"), "w", encoding="utf-8").write(
        "# Source\n\nRecherche de de Blok W.J.G. et al. 2008, AJ 136, 2648 (THINGS, courbes de rotation et modèles de masse) dans "
        "l'index VizieR (miroir vizier.idia.ac.za), le 18/12/2026 : catalogue absent. Fiche de Walter et al. 2008 (J/AJ/136/2563) "
        "conservée pour mémoire.\n")
    checksums(DB)
    return dict(oh2015=dict(available=audit_oh["available"], tables=list(cols)), deblok2008=dict(found=found))


if __name__ == "__main__":
    print(json.dumps(main(), indent=1, ensure_ascii=False))
