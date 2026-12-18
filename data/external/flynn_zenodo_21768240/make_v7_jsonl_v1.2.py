"""
make_v7_jsonl_v1.2.py
---------------------
Converts rotation_curve_corpus_v7_clean.json to rotation_curve_corpus_v7.jsonl
v1.2: input now points to clean JSON in Zenodo2\ folder.

Schema target: dwarf_irregular_corpus_v1.jsonl (equal or higher standard)
Schema decisions documented in EPS Research session 2026-06-14.

Output: one JSON object per line, one galaxy per record, 438 total.

Usage:
    python make_v7_jsonl_v1.2.py

Author: EPS Research / Flynn 2026
"""

import json
import os
from datetime import date

# ── CONFIGURE PATHS ──────────────────────────────────────────────────────────
ZENODO2_DIR  = r"D:\Documents\$P-RAG Project\SPARC RAG\Zenodo2"

INPUT_JSON   = os.path.join(ZENODO2_DIR, "rotation_curve_corpus_v7_clean.json")
OUTPUT_JSONL = os.path.join(ZENODO2_DIR, "rotation_curve_corpus_v7.jsonl")
# ─────────────────────────────────────────────────────────────────────────────

INGESTED_DATE  = str(date.today())   # 2026-06-14
CORPUS_VERSION = "v7.0"
CORPUS_SOURCE  = "rotation_curve_corpus_v7"

# SPARC Hubble T-type numeric → string lookup (RC3 convention)
HUBBLE_T = {
    -5: "E", -4: "E+", -3: "S0-", -2: "S0", -1: "S0+",
     0: "S0/a", 1: "Sa", 2: "Sab", 3: "Sb", 4: "Sbc",
     5: "Sc", 6: "Scd", 7: "Sd", 8: "Sdm", 9: "Sm",
    10: "Im", 11: "BCD",
}


# ── SURVEY HANDLERS ──────────────────────────────────────────────────────────

def process_sparc(g):
    """Convert a SPARC source record to the target schema."""

    hubble_t_num = g.get("hubble_type")
    hubble_str   = HUBBLE_T.get(int(hubble_t_num), str(hubble_t_num)) \
                   if hubble_t_num is not None else None

    known_issues = list(g.get("known_issues", []))
    # Flag missing coordinates explicitly
    known_issues.append("missing_coordinates: ra_deg/dec_deg/vsys_kms/pa_deg not available "
                        "in a unified published table.")

    quality_notes = (
        "Quality tier 1: hand-curated SPARC rotation curves (Lelli et al. 2016). "
        "Observed rotation curve; no asymmetric drift correction applied. "
        "SPARC kinematic parameters (ra_deg, dec_deg, vsys_kms, pa_deg) distributed "
        "across ~50 individual source papers; no unified published table available. "
        "Distance method unavailable; SPARC distances sourced from heterogeneous "
        "literature without unified metadata. "
        "Vdisk/Vbul normalized to Upsilon=1; apply m2l_disk before use. "
        "Vgas can be negative (thermal pressure support); use sign(Vgas)*Vgas^2 in quadrature."
    )

    # Normalize data columns — keep native SPARC column names (Vobs, Vgas, etc.)
    columns = {
        "Rad":    {"unit": "kpc",      "description": "Galactocentric radius"},
        "Vobs":   {"unit": "km/s",     "description": "Observed rotation velocity (not asymmetric-drift corrected)"},
        "errV":   {"unit": "km/s",     "description": "Uncertainty in Vobs"},
        "Vgas":   {"unit": "km/s",     "description": "Gas rotation velocity (HI+He). Negative = outward thermal pressure."},
        "Vdisk":  {"unit": "km/s",     "description": "Stellar disk rotation at Upsilon=1"},
        "Vbul":   {"unit": "km/s",     "description": "Bulge rotation at Upsilon=1. Zero for bulgeless galaxies."},
        "SBdisk": {"unit": "L/pc^2",   "description": "Disk surface brightness at 3.6 micron"},
        "SBbul":  {"unit": "L/pc^2",   "description": "Bulge surface brightness at 3.6 micron"},
    }

    n_points = len(g.get("data", []))

    record = {
        "galaxy":              g["galaxy"],
        "survey":              "SPARC",
        "telescope":           "Spitzer+VLA/WSRT",
        "ra_deg":              None,
        "dec_deg":             None,
        "hubble_type":         hubble_str,
        "morph_class":         hubble_str,
        "group_member":        None,
        "distance_mpc":        g.get("distance_mpc") or g.get("distance_Mpc"),
        "distance_method":     None,
        "vsys_kms":            None,
        "inc_deg":             g.get("inc_deg"),
        "e_inc_deg":           g.get("e_inc_deg"),
        "e_distance_mpc":      g.get("e_distance_mpc"),
        "pa_deg":              None,
        "kinematic_model":     "observed_rc",
        "stellar_mass_method": "SPARC_Upsilon1_normalized",
        "m2l_disk":            g.get("m2l_disk"),
        "has_bulge":           g.get("has_bulge", False),
        "vgas_negative_rows":  g.get("vgas_negative_rows", 0),
        "vrot_max_kms":        g.get("Vobs_max_kms"),
        "vrot_mean_kms":       g.get("vrot_mean_kms"),
        "n_points":            n_points,
        "r_min_kpc":           g.get("r_min_kpc") or g.get("R_min_kpc"),
        "r_max_kpc":           g.get("r_max_kpc") or g.get("R_max_kpc"),
        "columns":             columns,
        "data":                g.get("data", []),
        "omega_ready":         (g.get("vgas_negative_rows", 1) == 0),
        "has_vgas_profile":    True,
        "has_stellar_mass":    True,
        "quality_tier":        g.get("quality_tier", 1),
        "beam_arcsec":         None,
        "quality_notes":       quality_notes,
        "known_issues":        known_issues,
        "reference":           g.get("reference", "Lelli, McGaugh & Schombert (2016), AJ 152, 157"),
        "citation":            ("Lelli, F., McGaugh, S.S., Schombert, J.M. 2016, AJ 152, 157. "
                                "SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry "
                                "and Accurate Rotation Curves."),
        "ingested_date":       INGESTED_DATE,
        "ingest_mode":         "sparc_v7_transfer",
        "corpus_version":      CORPUS_VERSION,
        "corpus_source":       CORPUS_SOURCE,
    }
    return record


def process_things(g):
    """Convert a THINGS source record to the target schema (metadata stub)."""

    known_issues = [
        "things_datacube_stub: rotation curve data not available in tabular form.",
        "Per-ring RC requires VLA FITS datacubes: https://www2.mpia-hd.mpg.de/THINGS/Data.html",
    ]
    if g.get("data_source"):
        known_issues.append(f"RC reference: {g['data_source']}")
    if g.get("note"):
        known_issues.append(g["note"])

    quality_notes = (
        "Quality tier 2 stub: THINGS HI kinematic metadata included; "
        "no tabular rotation curve data available in this corpus entry. "
        "Full tilted-ring rotation curves require VLA FITS datacube extraction "
        "(de Blok et al. 2008, AJ 136, 2648). "
        "Metadata (inc, PA, Vsys, coordinates) verified against published tables."
    )

    record = {
        "galaxy":              g["galaxy"],
        "survey":              "THINGS",
        "telescope":           g.get("telescope", "VLA"),
        "ra_deg":              g.get("ra_deg"),
        "dec_deg":             g.get("dec_deg"),
        "hubble_type":         None,
        "morph_class":         None,
        "group_member":        None,
        "distance_mpc":        g.get("distance_mpc") or g.get("distance_Mpc"),
        "distance_method":     None,
        "vsys_kms":            g.get("vsys_kms"),
        "inc_deg":             g.get("inc_deg"),
        "pa_deg":              g.get("pa_deg"),
        "kinematic_model":     "tilted_ring_3DFIT",
        "stellar_mass_method": None,
        "m2l_disk":            None,
        "has_bulge":           None,
        "vgas_negative_rows":  None,
        "vrot_max_kms":        None,
        "vrot_mean_kms":       g.get("vrot_mean_kms"),
        "n_points":            0,
        "r_min_kpc":           g.get("r_min_kpc"),
        "r_max_kpc":           g.get("r_max_kpc"),
        "columns":             g.get("columns", {}),
        "data":                [],
        "omega_ready":         False,
        "has_vgas_profile":    False,
        "has_stellar_mass":    False,
        "quality_tier":        2,
        "beam_arcsec":         None,
        "quality_notes":       quality_notes,
        "known_issues":        known_issues,
        "reference":           g.get("reference", "Walter et al. (2008), AJ 136, 2563"),
        "citation":            ("Walter, F. et al. 2008, AJ 136, 2563 (THINGS survey). "
                                "de Blok, W.J.G. et al. 2008, AJ 136, 2648 (rotation curves)."),
        "ingested_date":       INGESTED_DATE,
        "ingest_mode":         "things_datacube_stub",
        "corpus_version":      CORPUS_VERSION,
        "corpus_source":       CORPUS_SOURCE,
    }
    return record


def process_little_things(g):
    """Convert a LITTLE_THINGS source record to the target schema."""

    known_issues = list(g.get("known_issues", []))
    known_issues.append(
        "Data array contains both approach and receding half rotation curves at each radius "
        "(duplicate Rad values). Use mean or handle explicitly in pipeline."
    )

    quality_notes = (
        "Quality tier 1: 2DBAT tilted-ring rotation curves from Oh et al. 2015, AJ 149, 180. "
        "26/41 LITTLE THINGS galaxies with regular rotation fields included; "
        "15 excluded by Oh et al. for irregular/chaotic velocity fields. "
        "Vrot = inclination-corrected observed velocity. "
        "No Vgas/Vdisk decomposition available."
    )

    columns = {
        "Rad":  {"unit": "kpc",  "description": "Galactocentric radius"},
        "Vrot": {"unit": "km/s", "description": "Rotation velocity (Oh et al. 2015 2DBAT, inclination corrected)"},
        "errV": {"unit": "km/s", "description": "Uncertainty in Vrot"},
    }

    # Normalize data: rename Vobs -> Vrot for consistency
    raw_data = g.get("data", [])
    norm_data = []
    for row in raw_data:
        norm_row = {}
        norm_row["Rad"]  = row.get("Rad")
        norm_row["Vrot"] = row.get("Vobs") or row.get("Vrot")
        if row.get("errV") is not None:
            norm_row["errV"] = row["errV"]
        norm_data.append(norm_row)

    n_points = len(norm_data)

    record = {
        "galaxy":              g["galaxy"],
        "survey":              "LITTLE_THINGS",
        "telescope":           g.get("telescope", "VLA"),
        "ra_deg":              g.get("ra_deg"),
        "dec_deg":             g.get("dec_deg"),
        "hubble_type":         "dIrr",
        "morph_class":         "dIrr",
        "group_member":        None,
        "distance_mpc":        g.get("distance_mpc") or g.get("distance_Mpc"),
        "distance_method":     "TRGB",
        "vsys_kms":            g.get("vsys_kms"),
        "inc_deg":             g.get("inc_deg") or g.get("inclination_deg"),
        "pa_deg":              g.get("pa_deg"),
        "kinematic_model":     "tilted_ring_2DBAT",
        "stellar_mass_method": None,
        "m2l_disk":            None,
        "has_bulge":           g.get("has_bulge", False),
        "vgas_negative_rows":  None,
        "vrot_max_kms":        g.get("Vobs_max_kms"),
        "vrot_mean_kms":       g.get("vrot_mean_kms"),
        "n_points":            n_points,
        "r_min_kpc":           g.get("r_min_kpc") or g.get("R_min_kpc"),
        "r_max_kpc":           g.get("r_max_kpc") or g.get("R_max_kpc"),
        "columns":             columns,
        "data":                norm_data,
        "omega_ready":         True,
        "has_vgas_profile":    False,
        "has_stellar_mass":    False,
        "quality_tier":        g.get("quality_tier", 1),
        "beam_arcsec":         6.0,
        "quality_notes":       quality_notes,
        "known_issues":        known_issues,
        "reference":           g.get("reference", "Hunter et al. 2012, AJ 144, 134; Oh et al. 2015, AJ 149, 180"),
        "citation":            ("Hunter, D.A. et al. 2012, AJ 144, 134 (LITTLE THINGS survey). "
                                "Oh, S.-H. et al. 2015, AJ 149, 180 (rotation curves, 2DBAT)."),
        "ingested_date":       INGESTED_DATE,
        "ingest_mode":         "little_things_v7_transfer",
        "corpus_version":      CORPUS_VERSION,
        "corpus_source":       CORPUS_SOURCE,
    }
    return record


def process_wallaby(g):
    """Convert a WALLABY source record to the target schema."""

    qflag = g.get("qflag_model", 0.0)
    known_issues = [
        "WALLABY DR2: 30 arcsec ASKAP beam; per-ring uncertainties not available.",
        "Vrot unreliable below 50 km/s (automated 3DBarolo+FAT pipeline limitation).",
        "Distance from Hubble flow (H0=75) unless Cosmicflows-4 available.",
        "Inc and PA fixed from moment-map pre-fit in published pipeline.",
        f"qflag_model: {int(qflag)} (0=good, 1=marginal).",
    ]

    quality_notes = (
        f"Quality tier 2: automated WKAPP pipeline (3DBarolo+FAT), 30 arcsec ASKAP resolution. "
        f"qflag_model={int(qflag)} (0=good, 1=marginal). "
        "Vrot unreliable below 50 km/s. No per-ring uncertainties. "
        "Distances from Hubble flow (H0=75) unless Cosmicflows-4 available. "
        "Morphological class not provided in WALLABY DR; left null."
    )

    # Normalize rotation_curve -> data, and column names
    raw_rc = g.get("rotation_curve", [])
    norm_data = []
    columns = {
        "Rad":   {"unit": "kpc",  "description": "Galactocentric radius"},
        "Vrot":  {"unit": "km/s", "description": "Rotation velocity (3DBarolo)"},
        "Vdisp": {"unit": "km/s", "description": "Velocity dispersion (3DBarolo)"},
    }
    for row in raw_rc:
        norm_row = {
            "Rad":   row.get("rad_kpc"),
            "Vrot":  row.get("vrot_kms"),
            "Vdisp": row.get("vdisp_kms"),
        }
        norm_data.append(norm_row)

    n_points = len(norm_data)

    record = {
        "galaxy":              g["galaxy"],
        "survey":              "WALLABY",
        "telescope":           "ASKAP",
        "ra_deg":              g.get("ra_deg"),
        "dec_deg":             g.get("dec_deg"),
        "hubble_type":         None,
        "morph_class":         None,
        "group_member":        None,
        "distance_mpc":        g.get("distance_mpc"),
        "distance_method":     "Hubble",
        "vsys_kms":            g.get("vsys_kms"),
        "inc_deg":             g.get("inc_deg"),
        "pa_deg":              g.get("pa_deg"),
        "kinematic_model":     "3DBarolo",
        "stellar_mass_method": None,
        "m2l_disk":            None,
        "has_bulge":           None,
        "vgas_negative_rows":  None,
        "vrot_max_kms":        g.get("vrot_max_kms"),
        "vrot_mean_kms":       g.get("vrot_mean_kms"),
        "n_points":            n_points,
        "r_min_kpc":           g.get("r_min_kpc"),
        "r_max_kpc":           g.get("r_max_kpc") or g.get("rmax_kpc"),
        "columns":             columns,
        "data":                norm_data,
        "omega_ready":         False,
        "has_vgas_profile":    False,
        "has_stellar_mass":    False,
        "quality_tier":        g.get("quality_tier", 2),
        "beam_arcsec":         g.get("beam_arcsec", 30.0),
        "quality_notes":       quality_notes,
        "known_issues":        known_issues,
        "reference":           g.get("reference", "Deg et al. 2022, PASA 39, e059"),
        "citation":            ("Deg et al. 2022, PASA 39, e059; "
                                "Westmeier et al. 2022, PASA 39, e058; "
                                "Murugeshan et al. 2024."),
        "ingested_date":       g.get("ingested_date", INGESTED_DATE),
        "ingest_mode":         "wallaby_v7_transfer",
        "corpus_version":      CORPUS_VERSION,
        "corpus_source":       CORPUS_SOURCE,
    }
    return record


# ── DISPATCH ─────────────────────────────────────────────────────────────────

HANDLERS = {
    "SPARC":         process_sparc,
    "THINGS":        process_things,
    "LITTLE_THINGS": process_little_things,
    "WALLABY":       process_wallaby,
}


# ── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    print(f"Reading: {INPUT_JSON}")
    with open(INPUT_JSON, encoding="utf-8") as f:
        source = json.load(f)

    galaxies = source["galaxies"]
    print(f"Source galaxies: {len(galaxies)}")

    os.makedirs(ZENODO2_DIR, exist_ok=True)

    counts  = {"SPARC": 0, "THINGS": 0, "LITTLE_THINGS": 0, "WALLABY": 0}
    errors  = []
    written = 0

    with open(OUTPUT_JSONL, "w", encoding="utf-8") as out:
        for g in galaxies:
            survey = g.get("survey", "UNKNOWN")
            handler = HANDLERS.get(survey)
            if handler is None:
                errors.append(f"Unknown survey '{survey}' for galaxy {g.get('galaxy')}")
                continue
            try:
                record = handler(g)
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
                counts[survey] += 1
                written += 1
            except Exception as e:
                errors.append(f"Error on {g.get('galaxy')} ({survey}): {e}")

    print(f"\nWritten: {OUTPUT_JSONL}")
    print(f"Total records: {written}")
    print(f"  SPARC:         {counts['SPARC']}")
    print(f"  THINGS:        {counts['THINGS']}")
    print(f"  LITTLE_THINGS: {counts['LITTLE_THINGS']}")
    print(f"  WALLABY:       {counts['WALLABY']}")

    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
    else:
        print("\nNo errors.")

    # Quick validation pass
    print("\nValidation pass...")
    with open(OUTPUT_JSONL, encoding="utf-8") as f:
        lines = f.readlines()

    required_fields = [
        "galaxy", "survey", "telescope", "distance_mpc", "inc_deg",
        "kinematic_model", "vrot_mean_kms", "n_points", "r_min_kpc",
        "r_max_kpc", "columns", "data", "quality_tier", "quality_notes",
        "known_issues", "reference", "citation", "ingested_date",
        "ingest_mode", "corpus_version", "corpus_source",
    ]
    val_errors = []
    for i, line in enumerate(lines):
        rec = json.loads(line)
        for field in required_fields:
            if field not in rec:
                val_errors.append(f"Line {i+1} ({rec.get('galaxy')}): missing '{field}'")

    if val_errors:
        print(f"Validation errors ({len(val_errors)}):")
        for e in val_errors[:20]:
            print(f"  {e}")
    else:
        print(f"All {len(lines)} records pass required-field validation.")


if __name__ == "__main__":
    main()
