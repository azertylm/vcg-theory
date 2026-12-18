"""
update_v7_csv_v1.3.py
---------------------
Updates rotation_curve_corpus_v7_flat.csv to align with the
clean JSON/JSONL schema. Also generates rotation_curve_corpus_v7_flat.xlsx.

Changes applied:
  ADD: kinematic_model, ingest_mode, corpus_version, corpus_source,
       omega_ready, has_vgas_profile, has_stellar_mass,
       stellar_mass_method, distance_method
  FIX: n_points null -> 0 (THINGS stubs)
       hubble_type numeric float -> RC3 string
       has_bulge -> strict boolean
  ORDER: Copilot-recommended FAIR2-aligned column order
  CLEAN: strip whitespace from string fields, normalize nulls

Input:  rotation_curve_corpus_v7_flat.csv  (from Version 7 data)
Output: rotation_curve_corpus_v7_flat.csv  (updated, in Zenodo2)
        rotation_curve_corpus_v7_flat.xlsx (generated, in Zenodo2)

Usage:
    python update_v7_csv_v1.0.py

Author: EPS Research / Flynn 2026
"""

import json
import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# ── CONFIGURE PATHS ──────────────────────────────────────────────────────────
VERSION7_DIR = r"D:\Documents\$P-RAG Project\SPARC RAG\Version 7 data"
ZENODO2_DIR  = r"D:\Documents\$P-RAG Project\SPARC RAG\Zenodo2"

INPUT_CSV    = os.path.join(VERSION7_DIR, "rotation_curve_corpus_v7_flat.csv")
INPUT_JSON   = os.path.join(ZENODO2_DIR,  "rotation_curve_corpus_v7_clean.json")
OUTPUT_CSV   = os.path.join(ZENODO2_DIR,  "rotation_curve_corpus_v7_flat.csv")
OUTPUT_XLSX  = os.path.join(ZENODO2_DIR,  "rotation_curve_corpus_v7_flat.xlsx")
# ─────────────────────────────────────────────────────────────────────────────

# RC3 T-type -> morphology string lookup
HUBBLE_T = {
    -5: "E",   -4: "E+",  -3: "S0-", -2: "S0",  -1: "S0+",
     0: "S0/a", 1: "Sa",   2: "Sab",  3: "Sb",    4: "Sbc",
     5: "Sc",   6: "Scd",  7: "Sd",   8: "Sdm",   9: "Sm",
    10: "Im",  11: "BCD",
}

# Survey-level constant fields
KINEMATIC_MODEL = {
    "SPARC":         "observed_rc",
    "THINGS":        "tilted_ring_3DFIT",
    "LITTLE_THINGS": "tilted_ring_2DBAT",
    "WALLABY":       "3DBarolo",
}

INGEST_MODE = {
    "SPARC":         "sparc_v7_transfer",
    "THINGS":        "things_datacube_stub",
    "LITTLE_THINGS": "little_things_v7_transfer",
    "WALLABY":       "wallaby_v7_transfer",
}

DISTANCE_METHOD = {
    "SPARC":         None,
    "THINGS":        None,
    "LITTLE_THINGS": "TRGB",
    "WALLABY":       "Hubble",
}

HAS_VGAS_PROFILE = {
    "SPARC": True, "THINGS": False, "LITTLE_THINGS": False, "WALLABY": False,
}

HAS_STELLAR_MASS = {
    "SPARC": True, "THINGS": False, "LITTLE_THINGS": False, "WALLABY": False,
}

STELLAR_MASS_METHOD = {
    "SPARC": "SPARC_Upsilon1_normalized",
    "THINGS": None, "LITTLE_THINGS": None, "WALLABY": None,
}

# Final column order (Copilot FAIR2-aligned)
FINAL_COLUMNS = [
    "galaxy", "survey", "telescope", "quality_tier",
    "ra_deg", "dec_deg", "distance_mpc", "e_distance_mpc", "distance_method",
    "vsys_kms", "inc_deg", "e_inc_deg", "pa_deg",
    "hubble_type", "m2l_disk", "has_bulge",
    "has_vgas_profile", "has_stellar_mass", "stellar_mass_method",
    "kinematic_model", "ingest_mode", "corpus_version", "corpus_source",
    "omega_ready",
    "n_points", "r_min_kpc", "r_max_kpc",
    "vrot_min_kms", "vrot_mean_kms", "vrot_max_kms", "vdisp_mean_kms",
    "vgas_negative_rows", "r0p3_kpc", "v0p3_kms",
    "beam_arcsec", "qflag_model",
    "reference", "notes",
]


def load_omega_ready_from_json(json_path):
    """Build galaxy -> omega_ready lookup from clean JSON."""
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    lookup = {}
    for g in data["galaxies"]:
        name   = g["galaxy"]
        survey = g["survey"]
        if survey == "SPARC":
            lookup[name] = (g.get("vgas_negative_rows", 1) == 0)
        elif survey == "LITTLE_THINGS":
            lookup[name] = True
        else:
            lookup[name] = False
    return lookup


def convert_hubble_type(val):
    """Convert numeric T-type float to RC3 string."""
    if pd.isna(val):
        return None
    try:
        t = int(round(float(val)))
        return HUBBLE_T.get(t, str(val))
    except (ValueError, TypeError):
        return str(val).strip() if val else None


def normalize_has_bulge(val):
    """Normalize has_bulge to strict boolean."""
    if pd.isna(val) or val == "" or val is None:
        return None
    if isinstance(val, bool):
        return val
    s = str(val).strip().lower()
    if s in ("true", "1", "yes"):
        return True
    if s in ("false", "0", "no"):
        return False
    return None


def strip_strings(df):
    """Strip whitespace from all string columns."""
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )
    return df


def write_xlsx(df, path):
    """Write a clean, formatted xlsx from the dataframe."""
    wb = Workbook()
    ws = wb.active
    ws.title = "rotation_curve_corpus_v7"

    header_font    = Font(name="Arial", bold=True, size=10)
    header_fill    = PatternFill("solid", start_color="1F4E79", end_color="1F4E79")
    header_align   = Alignment(horizontal="center", vertical="center", wrap_text=True)
    header_font_wh = Font(name="Arial", bold=True, size=10, color="FFFFFF")
    data_font      = Font(name="Arial", size=9)
    data_align     = Alignment(horizontal="left", vertical="top")

    # Write headers
    for col_idx, col_name in enumerate(df.columns, start=1):
        cell = ws.cell(row=1, column=col_idx, value=col_name)
        cell.font    = header_font_wh
        cell.fill    = header_fill
        cell.alignment = header_align

    # Write data rows
    for row_idx, row in enumerate(df.itertuples(index=False), start=2):
        for col_idx, value in enumerate(row, start=1):
            cell = ws.cell(row=row_idx, column=col_idx)
            # Convert pandas NA/NaN to None for clean xlsx output
            if pd.isna(value) if not isinstance(value, (str, bool)) else False:
                cell.value = None
            else:
                cell.value = value
            cell.font      = data_font
            cell.alignment = data_align

    # Freeze header row
    ws.freeze_panes = "A2"

    # Auto-width columns (capped at 40)
    for col_idx, col_name in enumerate(df.columns, start=1):
        max_len = max(
            len(str(col_name)),
            df[col_name].astype(str).str.len().max() if len(df) > 0 else 0
        )
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 2, 40)

    wb.save(path)


def main():
    print(f"Reading CSV: {INPUT_CSV}")
    df = pd.read_csv(INPUT_CSV, dtype={"hubble_type": float})

    print(f"Reading JSON: {INPUT_JSON}")
    omega_lookup = load_omega_ready_from_json(INPUT_JSON)

    print(f"Input shape: {df.shape}")

    # ── FIX 1: n_points null -> 0 ────────────────────────────────────────────
    null_n = df["n_points"].isna().sum()
    df["n_points"] = df["n_points"].fillna(0).astype(int)
    print(f"Fixed n_points: {null_n} nulls -> 0")

    # ── FIX 2: hubble_type numeric -> RC3 string ──────────────────────────────
    df["hubble_type"] = df["hubble_type"].apply(convert_hubble_type)
    print("Fixed hubble_type: numeric -> RC3 string")

    # ── FIX 3: has_bulge -> boolean ───────────────────────────────────────────
    df["has_bulge"] = df["has_bulge"].apply(normalize_has_bulge)
    print("Fixed has_bulge: normalized to boolean")

    # ── ADD: survey-level constant fields ─────────────────────────────────────
    df["kinematic_model"]    = df["survey"].map(KINEMATIC_MODEL)
    df["ingest_mode"]        = df["survey"].map(INGEST_MODE)
    df["corpus_version"]     = "v7.0"
    df["corpus_source"]      = "rotation_curve_corpus_v7"
    df["distance_method"]    = df["survey"].map(DISTANCE_METHOD)
    df["has_vgas_profile"]   = df["survey"].map(HAS_VGAS_PROFILE)
    df["has_stellar_mass"]   = df["survey"].map(HAS_STELLAR_MASS)
    df["stellar_mass_method"] = df["survey"].map(STELLAR_MASS_METHOD)
    print("Added: kinematic_model, ingest_mode, corpus_version, corpus_source,")
    print("       distance_method, has_vgas_profile, has_stellar_mass, stellar_mass_method")

    # ── ADD: omega_ready from JSON lookup ─────────────────────────────────────
    df["omega_ready"] = df["galaxy"].map(omega_lookup)
    missing_omega = df["omega_ready"].isna().sum()
    if missing_omega > 0:
        print(f"WARNING: {missing_omega} galaxies not found in omega_lookup")
    print("Added: omega_ready")

    # ── CLEAN: strip whitespace ───────────────────────────────────────────────
    df = strip_strings(df)

    # ── REORDER columns ───────────────────────────────────────────────────────
    # Add any columns not in FINAL_COLUMNS at the end (safety net)
    extra = [c for c in df.columns if c not in FINAL_COLUMNS]
    if extra:
        print(f"Extra columns not in final order (appended): {extra}")
    final_order = [c for c in FINAL_COLUMNS if c in df.columns] + extra
    df = df[final_order]

    print(f"\nOutput shape: {df.shape}")

    # Force float columns to preserve decimal notation (65.0 not 65)
    # Pandas default strips .0 from whole-number floats — convert to string explicitly
    float_cols = [
        "ra_deg", "dec_deg", "distance_mpc", "e_distance_mpc", "vsys_kms",
        "inc_deg", "e_inc_deg", "pa_deg", "m2l_disk", "r_min_kpc", "r_max_kpc",
        "vrot_min_kms", "vrot_mean_kms", "vrot_max_kms", "vdisp_mean_kms",
        "vgas_negative_rows", "r0p3_kpc", "v0p3_kms", "beam_arcsec", "qflag_model",
    ]
    for col in float_cols:
        if col in df.columns:
            df[col] = df[col].apply(
                lambda x: f"{x:.1f}" if pd.notna(x) and float(x) == int(float(x))
                else (f"{x}" if pd.notna(x) else "")
            )
    os.makedirs(ZENODO2_DIR, exist_ok=True)
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Written CSV: {OUTPUT_CSV}")

    # ── WRITE XLSX ────────────────────────────────────────────────────────────
    write_xlsx(df, OUTPUT_XLSX)
    print(f"Written XLSX: {OUTPUT_XLSX}")

    # ── VALIDATION ────────────────────────────────────────────────────────────
    print("\nValidation pass...")
    errors = []

    if len(df) != 438:
        errors.append(f"Row count: expected 438, got {len(df)}")

    for col in FINAL_COLUMNS:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")

    if df["n_points"].isna().any():
        errors.append("n_points still has nulls")

    if df["corpus_version"].nunique() != 1:
        errors.append("corpus_version not uniform")

    if df["omega_ready"].isna().any():
        n = df["omega_ready"].isna().sum()
        errors.append(f"omega_ready has {n} nulls")

    # Check survey counts
    counts = df["survey"].value_counts()
    expected = {"SPARC": 175, "THINGS": 34, "LITTLE_THINGS": 26, "WALLABY": 203}
    for s, n in expected.items():
        if counts.get(s, 0) != n:
            errors.append(f"{s}: expected {n}, got {counts.get(s,0)}")

    if errors:
        print(f"Validation errors ({len(errors)}):")
        for e in errors:
            print(f"  {e}")
    else:
        print(f"All {len(df)} rows pass validation.")
        print(f"Columns: {len(df.columns)} (was 29, now {len(df.columns)})")

    # Survey breakdown
    print("\nSurvey counts:")
    for s, n in df["survey"].value_counts().items():
        print(f"  {s}: {n}")

    # omega_ready summary
    print("\nomega_ready summary:")
    print(df.groupby("survey")["omega_ready"].value_counts().to_string())


if __name__ == "__main__":
    main()
