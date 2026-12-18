"""
clean_v7_json_v1.1.py
---------------------
Cleans and normalizes rotation_curve_corpus_v7.json in place.
Produces rotation_curve_corpus_v7_clean.json in the Jsonl working directory
for review before replacing the Version 7 data master.

Fixes applied (10 schema fixes + 4 additional from audit):
  1.  Metadata description string v6.0 -> v7.0; add version_notes
  2.  Remove duplicate distance_Mpc (keep distance_mpc) - SPARC/THINGS/LT
  3.  Remove duplicate R_min_kpc/R_max_kpc (keep r_min_kpc/r_max_kpc) - SPARC/LT
  4.  Rename Vobs_max_kms -> vrot_max_kms - SPARC/LT; add quality note
  5.  Remove duplicate inclination_deg (keep inc_deg) - LITTLE_THINGS
  6.  Merge note -> notes with ' | ' separator; remove note - THINGS
  7.  Set n_points=0 for THINGS datacube stubs with null n_points
  8.  Rename rotation_curve -> data; normalize column names - WALLABY
  9.  Remove duplicate rmax_kpc (keep r_max_kpc) - WALLABY
  10. Remove duplicate n_rings (keep n_points) - WALLABY
  11. Add explicit null ra_deg/dec_deg/vsys_kms/pa_deg to SPARC entries
  12. Add beam_arcsec: null explicitly to SPARC/THINGS/LITTLE_THINGS
  13. Add corpus_version and corpus_source to every galaxy record
  14. Add WALLABY schema normalization note to quality_notes

Usage:
    python clean_v7_json_v1.0.py

Author: EPS Research / Flynn 2026
"""

import json
import os
from datetime import date

# ── CONFIGURE PATHS ──────────────────────────────────────────────────────────
VERSION7_DIR = r"D:\Documents\$P-RAG Project\SPARC RAG\Version 7 data"
OUTPUT_DIR   = r"D:\Documents\$P-RAG Project\SPARC RAG\Jsonl"

INPUT_JSON   = os.path.join(VERSION7_DIR, "rotation_curve_corpus_v7.json")
OUTPUT_JSON  = os.path.join(OUTPUT_DIR,   "rotation_curve_corpus_v7_clean.json")
# ─────────────────────────────────────────────────────────────────────────────

CORPUS_VERSION = "v7.0"
CORPUS_SOURCE  = "rotation_curve_corpus_v7"
CLEAN_DATE     = str(date.today())

# WALLABY columns dict after normalization
WALLABY_COLUMNS = {
    "Rad":   {"unit": "kpc",  "description": "Galactocentric radius"},
    "Vrot":  {"unit": "km/s", "description": "Rotation velocity (3DBarolo)"},
    "Vdisp": {"unit": "km/s", "description": "Velocity dispersion (3DBarolo)"},
}


def fix_metadata(metadata):
    """Fix 1: correct description string and add version_notes."""
    desc = metadata.get("description", "")
    desc = desc.replace("v6.0", "v7.0")
    metadata["description"] = desc
    metadata["version_notes"] = (
        "Updated to v7.0 unified 438-galaxy corpus. "
        "Schema normalized: duplicate fields removed, WALLABY rotation_curve "
        "renamed to data with standard column names, JSONL schema reference aligned. "
        f"Cleaned: {CLEAN_DATE}."
    )
    return metadata


def fix_sparc(g):
    """Apply all SPARC fixes."""
    # Fix 2: remove distance_Mpc
    g.pop("distance_Mpc", None)

    # Fix 3: remove R_min_kpc / R_max_kpc
    g.pop("R_min_kpc", None)
    g.pop("R_max_kpc", None)

    # Fix 4: rename Vobs_max_kms -> vrot_max_kms
    if "Vobs_max_kms" in g:
        g["vrot_max_kms"] = g.pop("Vobs_max_kms")

    # Fix 11: add explicit null coordinate fields if absent
    for field in ["ra_deg", "dec_deg", "vsys_kms", "pa_deg"]:
        if field not in g:
            g[field] = None

    # Fix 12: explicit null beam_arcsec
    if "beam_arcsec" not in g:
        g["beam_arcsec"] = None

    # Fix 13: corpus provenance
    g["corpus_version"] = CORPUS_VERSION
    g["corpus_source"]  = CORPUS_SOURCE

    # Fix 4 quality note — append to existing quality_notes or known_issues
    vrot_note = ("vrot_max_kms derived from observed Vobs_max_kms; "
                 "may not include asymmetric drift or pressure corrections.")
    if "quality_notes" not in g:
        g["quality_notes"] = vrot_note
    elif vrot_note not in g.get("quality_notes", ""):
        g["quality_notes"] = g["quality_notes"] + " " + vrot_note

    return g


def fix_things(g):
    """Apply all THINGS fixes."""
    # Fix 2: remove distance_Mpc
    g.pop("distance_Mpc", None)

    # Fix 6: merge note -> notes, remove note
    note  = g.pop("note", None)
    notes = g.get("notes", None)
    if note and notes:
        g["notes"] = notes + " | " + note
    elif note and not notes:
        g["notes"] = note

    # Fix 7: null n_points -> 0 for datacube stubs
    if g.get("n_points") is None:
        g["n_points"] = 0

    # Fix 12: explicit null beam_arcsec
    if "beam_arcsec" not in g:
        g["beam_arcsec"] = None

    # Fix 13: corpus provenance
    g["corpus_version"] = CORPUS_VERSION
    g["corpus_source"]  = CORPUS_SOURCE

    return g


def fix_little_things(g):
    """Apply all LITTLE_THINGS fixes."""
    # Fix 2: remove distance_Mpc
    g.pop("distance_Mpc", None)

    # Fix 3: remove R_min_kpc / R_max_kpc
    g.pop("R_min_kpc", None)
    g.pop("R_max_kpc", None)

    # Fix 4: rename Vobs_max_kms -> vrot_max_kms
    if "Vobs_max_kms" in g:
        g["vrot_max_kms"] = g.pop("Vobs_max_kms")

    # Fix 5: remove inclination_deg (keep inc_deg)
    g.pop("inclination_deg", None)

    # Fix 6 (LT): merge note -> notes, remove note
    note  = g.pop("note", None)
    notes = g.get("notes", None)
    if note and notes:
        g["notes"] = notes + " | " + note
    elif note and not notes:
        g["notes"] = note

    # Fix 12: explicit null beam_arcsec
    if "beam_arcsec" not in g:
        g["beam_arcsec"] = 6.0   # VLA beam for LITTLE_THINGS

    # Fix 13: corpus provenance
    g["corpus_version"] = CORPUS_VERSION
    g["corpus_source"]  = CORPUS_SOURCE

    # Fix 4 quality note
    vrot_note = ("vrot_max_kms derived from observed Vobs_max_kms; "
                 "may not include asymmetric drift or pressure corrections.")
    if "quality_notes" not in g:
        g["quality_notes"] = vrot_note
    elif vrot_note not in g.get("quality_notes", ""):
        g["quality_notes"] = g.get("quality_notes", "") + " " + vrot_note

    return g


def fix_wallaby(g):
    """Apply all WALLABY fixes."""
    # Fix 8: rename rotation_curve -> data, normalize column names
    if "rotation_curve" in g:
        raw_rc = g.pop("rotation_curve")
        norm_data = []
        for row in raw_rc:
            norm_row = {
                "Rad":   row.get("rad_kpc"),
                "Vrot":  row.get("vrot_kms"),
                "Vdisp": row.get("vdisp_kms"),
            }
            norm_data.append(norm_row)
        g["data"] = norm_data
        g["columns"] = WALLABY_COLUMNS

    # Fix 9: remove rmax_kpc
    g.pop("rmax_kpc", None)

    # Fix 10: remove n_rings
    g.pop("n_rings", None)

    # Fix 13: corpus provenance
    g["corpus_version"] = CORPUS_VERSION
    g["corpus_source"]  = CORPUS_SOURCE

    # Fix 14: add normalization note to quality_notes
    norm_note = "WALLABY rotation_curve normalized to standard data/Rad/Vrot/Vdisp schema."
    if "quality_notes" not in g:
        g["quality_notes"] = norm_note
    elif norm_note not in g.get("quality_notes", ""):
        g["quality_notes"] = g["quality_notes"] + " " + norm_note

    return g


# ── DISPATCH ─────────────────────────────────────────────────────────────────

HANDLERS = {
    "SPARC":         fix_sparc,
    "THINGS":        fix_things,
    "LITTLE_THINGS": fix_little_things,
    "WALLABY":       fix_wallaby,
}


# ── VALIDATION ───────────────────────────────────────────────────────────────

def validate(galaxies):
    """Post-fix validation checks."""
    errors = []
    for g in galaxies:
        name   = g.get("galaxy", "UNKNOWN")
        survey = g.get("survey", "UNKNOWN")

        # No duplicate distance fields
        if "distance_Mpc" in g:
            errors.append(f"{name}: distance_Mpc still present")

        # No duplicate radius fields
        if "R_min_kpc" in g or "R_max_kpc" in g:
            errors.append(f"{name}: R_min/R_max_kpc still present")

        # No Vobs_max_kms
        if "Vobs_max_kms" in g:
            errors.append(f"{name}: Vobs_max_kms still present")

        # No inclination_deg
        if "inclination_deg" in g:
            errors.append(f"{name}: inclination_deg still present")

        # No note field
        if "note" in g:
            errors.append(f"{name}: note field still present")

        # n_points not null
        if g.get("n_points") is None:
            errors.append(f"{name}: n_points is null")

        # No rotation_curve field
        if "rotation_curve" in g:
            errors.append(f"{name}: rotation_curve still present")

        # No rmax_kpc
        if "rmax_kpc" in g:
            errors.append(f"{name}: rmax_kpc still present")

        # No n_rings
        if "n_rings" in g:
            errors.append(f"{name}: n_rings still present")

        # corpus_version present
        if "corpus_version" not in g:
            errors.append(f"{name}: missing corpus_version")

        # data field present
        if "data" not in g:
            errors.append(f"{name}: missing data field")

        # WALLABY columns normalized
        if survey == "WALLABY":
            for row in g.get("data", []):
                if "rad_kpc" in row or "vrot_kms" in row:
                    errors.append(f"{name}: WALLABY column names not normalized")
                    break

        # SPARC coordinate fields explicit null
        if survey == "SPARC":
            for field in ["ra_deg", "dec_deg", "vsys_kms", "pa_deg"]:
                if field not in g:
                    errors.append(f"{name}: SPARC missing explicit {field}")

    return errors


# ── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    print(f"Reading: {INPUT_JSON}")
    with open(INPUT_JSON, encoding="utf-8") as f:
        source = json.load(f)

    # Fix metadata
    source["metadata"] = fix_metadata(source["metadata"])
    print("Metadata fixed.")

    # Fix galaxies
    galaxies = source["galaxies"]
    print(f"Processing {len(galaxies)} galaxies...")

    counts = {"SPARC": 0, "THINGS": 0, "LITTLE_THINGS": 0, "WALLABY": 0}
    errors = []

    fixed_galaxies = []
    for g in galaxies:
        survey = g.get("survey", "UNKNOWN")
        handler = HANDLERS.get(survey)
        if handler is None:
            errors.append(f"Unknown survey '{survey}' for {g.get('galaxy')}")
            fixed_galaxies.append(g)
            continue
        try:
            fixed_galaxies.append(handler(g))
            counts[survey] += 1
        except Exception as e:
            errors.append(f"Error on {g.get('galaxy')} ({survey}): {e}")
            fixed_galaxies.append(g)

    source["galaxies"] = fixed_galaxies

    # Write output
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(source, f, indent=2, ensure_ascii=False)

    print(f"\nWritten: {OUTPUT_JSON}")
    print(f"  SPARC:         {counts['SPARC']}")
    print(f"  THINGS:        {counts['THINGS']}")
    print(f"  LITTLE_THINGS: {counts['LITTLE_THINGS']}")
    print(f"  WALLABY:       {counts['WALLABY']}")

    if errors:
        print(f"\nProcessing errors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")

    # Validation pass
    print("\nValidation pass...")
    val_errors = validate(fixed_galaxies)
    if val_errors:
        print(f"Validation errors ({len(val_errors)}):")
        for e in val_errors[:30]:
            print(f"  {e}")
    else:
        print(f"All {len(fixed_galaxies)} records pass validation.")

    print("\nDone. Review rotation_curve_corpus_v7_clean.json before")
    print("replacing the master in Version 7 data.")


if __name__ == "__main__":
    main()
