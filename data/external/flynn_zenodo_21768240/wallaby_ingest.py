"""
WALLABY DR2 — RAG Corpus Ingestion Script
Ingests published 3DBarolo rotation curves from WALLABY DR2 kinematic catalog
into the EPS Research unified galaxy rotation curve corpus schema.

NOTE (v7.0): This script produces entries using the original WALLABY field names
('rotation_curve', 'rad_kpc', 'vrot_kms', 'vdisp_kms'). The v7.0 schema
normalization (renaming to 'data', 'Rad', 'Vrot', 'Vdisp') was applied
downstream by clean_v7_json_v1.1.py. This script is retained as-is for
historical provenance and reproducibility.

Sources:
  - Kinematic catalog: Deg et al. 2022, PASA 39, e059 (DOI: 10.25919/7w8n-9h19)
  - Pilot survey DR2: Westmeier et al. 2022, PASA 39, e058
  - Published Barolo models: CADC WALLABY collection

Quality tier: 2 (automated pipeline, peer-reviewed, 30 arcsec resolution)
Limitations: No per-ring uncertainties, Vrot unreliable below 50 km/s,
             distance from Hubble flow (H0=75 km/s/Mpc) for most sources

Author: Flynn, D.C. (EPS Research, 2026)
"""

import json
import re
import numpy as np
import pandas as pd
from pathlib import Path
from datetime import datetime


# ── Schema constants ──────────────────────────────────────────────────────────

SURVEY = "WALLABY"
TELESCOPE = "ASKAP"
QUALITY_TIER = 2
BEAM_ARCSEC = 30.0
H0 = 75.0  # km/s/Mpc used for Hubble distances

CITATION = (
    "Deg et al. 2022, PASA 39, e059; "
    "Westmeier et al. 2022, PASA 39, e058; "
    "Murugeshan et al. 2024"
)

QUALITY_NOTES = (
    "Automated WKAPP pipeline (3DBarolo+FAT), 30 arcsec ASKAP resolution. "
    "Vrot unreliable below 50 km/s. No per-ring uncertainties. "
    "Distances from Hubble flow (H0=75) unless Cosmicflows-4 available. "
    "Inc and PA fixed from moment-map pre-fit in published pipeline."
)


# ── Barolo model parser ───────────────────────────────────────────────────────

def parse_barolo_model(filepath: Path) -> dict:
    """
    Parse a WALLABY _BaroloMod.txt file.

    Expected columns (from WALLABY DR2 format):
    RAD(Kpc) RAD(arcs) VROT(km/s) DISP(km/s) INC(deg) P.A.(deg)
    Z0(pc) Z0(arcs) SIG(E20) XPOS(pix) YPOS(pix) VSYS(km/s) VRAD(km/s)
    """
    rings = []
    inc_vals, pa_vals, vsys_vals = [], [], []

    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            if len(parts) < 12:
                continue
            try:
                rad_kpc  = float(parts[0])
                vrot     = float(parts[2])
                vdisp    = float(parts[3])
                inc      = float(parts[4])
                pa       = float(parts[5])
                vsys     = float(parts[11])

                rings.append({
                    'rad_kpc':   round(rad_kpc, 4),
                    'vrot_kms':  round(vrot, 3),
                    'vdisp_kms': round(vdisp, 3),
                    'inc_deg':   round(inc, 2),
                    'pa_deg':    round(pa, 2),
                })
                inc_vals.append(inc)
                pa_vals.append(pa)
                vsys_vals.append(vsys)
            except (ValueError, IndexError):
                continue

    if not rings:
        return None

    return {
        'rings':       rings,
        'n_rings':     len(rings),
        'inc_deg':     round(float(np.mean(inc_vals)), 2),
        'pa_deg':      round(float(np.mean(pa_vals)), 2),
        'vsys_kms':    round(float(np.mean(vsys_vals)), 2),
        'vrot_mean':   round(float(np.mean([r['vrot_kms'] for r in rings])), 2),
        'vrot_max':    round(float(np.max([r['vrot_kms'] for r in rings])), 2),
        'rmax_kpc':    round(rings[-1]['rad_kpc'], 3),
    }


# ── Main ingestion ────────────────────────────────────────────────────────────

def ingest_wallaby(
    kinematic_catalog_csv: str,
    barolo_models_dir: str,
    existing_corpus_json: str,
    output_json: str,
):
    """
    Ingest WALLABY DR2 galaxies into the unified corpus.

    Args:
        kinematic_catalog_csv:  wallaby_dr2_kinematic.csv (from CADC TAP)
        barolo_models_dir:      directory of *_barolo.txt files
        existing_corpus_json:   current corpus JSON to append to
        output_json:            output path for updated corpus
    """

    print(f"[WALLABY Ingest] Loading kinematic catalog...")
    catalog = pd.read_csv(kinematic_catalog_csv)
    print(f"  {len(catalog)} sources in catalog")

    barolo_dir = Path(barolo_models_dir)
    model_files = {f.stem.replace('_barolo', ''): f
                   for f in barolo_dir.glob('*_barolo.txt')}
    print(f"  {len(model_files)} Barolo model files found")

    # Load existing corpus
    print(f"[WALLABY Ingest] Loading existing corpus...")
    with open(existing_corpus_json) as f:
        corpus = json.load(f)

    existing_names = {g.get('galaxy', g.get('name','')) for g in corpus.get('galaxies', [])}
    print(f"  {len(existing_names)} galaxies already in corpus")

    # Build lookup from catalog
    cat_lookup = {}
    for _, row in catalog.iterrows():
        obsid = row['name'].replace(' ', '_')
        cat_lookup[obsid] = row

    added, skipped, failed = 0, 0, 0
    new_galaxies = []

    for obsid, model_path in sorted(model_files.items()):

        # Skip if already in corpus
        if obsid in existing_names:
            skipped += 1
            continue

        # Get catalog metadata
        row = cat_lookup.get(obsid)
        if row is None:
            failed += 1
            continue

        # Parse rotation curve
        rc = parse_barolo_model(model_path)
        if rc is None or rc['n_rings'] < 3:
            failed += 1
            continue

        # Quality filter: skip unreliable fits
        qflag = float(row.get('qflag_model', 99))
        if qflag > 1:
            failed += 1
            continue

        # Distance from Vsys / H0
        vsys = rc['vsys_kms']
        dist_mpc = round(vsys / H0, 2) if vsys > 0 else None

        # Build galaxy entry matching corpus schema
        galaxy = {
            # Identity
            'name':           obsid,
            'survey':         SURVEY,
            'telescope':      TELESCOPE,
            'ra_deg':         round(float(row['ra']), 6),
            'dec_deg':        round(float(row['dec']), 6),

            # Kinematics
            'vsys_kms':       rc['vsys_kms'],
            'inc_deg':        rc['inc_deg'],
            'pa_deg':         rc['pa_deg'],
            'distance_mpc':   dist_mpc,

            # Rotation curve
            'n_rings':        rc['n_rings'],
            'rmax_kpc':       rc['rmax_kpc'],
            'vrot_mean_kms':  rc['vrot_mean'],
            'vrot_max_kms':   rc['vrot_max'],
            'rotation_curve': rc['rings'],

            # Quality
            'quality_tier':   QUALITY_TIER,
            'qflag_model':    int(qflag),
            'beam_arcsec':    BEAM_ARCSEC,
            'quality_notes':  QUALITY_NOTES,

            # Provenance
            'citation':       CITATION,
            'ingested_date':  datetime.now().strftime('%Y-%m-%d'),
        }

        new_galaxies.append(galaxy)
        added += 1

    print(f"\n[WALLABY Ingest] Results:")
    print(f"  Added:   {added}")
    print(f"  Skipped: {skipped} (already in corpus)")
    print(f"  Failed:  {failed} (missing data or poor quality)")

    # Append to corpus
    if 'galaxies' not in corpus:
        corpus['galaxies'] = []
    corpus['galaxies'].extend(new_galaxies)

    # Update metadata
    surveys = {}
    for g in corpus['galaxies']:
        s = g.get('survey', 'UNKNOWN')
        surveys[s] = surveys.get(s, 0) + 1

    corpus['metadata'] = {
        'version':         'v4.0',
        'total_galaxies':  len(corpus['galaxies']),
        'surveys':         surveys,
        'last_updated':    datetime.now().strftime('%Y-%m-%d'),
        'description': (
            'Unified Galaxy HI Rotation Curve Corpus. '
            'Surveys: SPARC (Lelli et al. 2016), THINGS (Walter et al. 2008), '
            'LITTLE THINGS (Hunter et al. 2012), '
            'WALLABY DR2 (Deg et al. 2022, Murugeshan et al. 2024). '
            'Quality tier 1 = hand-curated; tier 2 = automated pipeline.'
        ),
        'quality_tiers': {
            '1': 'Hand-curated, published rotation curves with uncertainties',
            '2': 'Automated pipeline, peer-reviewed, limited uncertainties',
        },
        'citation': (
            'Flynn, D.C. (2026). Unified Galaxy Rotation Curve Corpus v4.0. '
            'Zenodo. https://doi.org/10.5281/zenodo.19425428'
        ),
    }

    # Save
    out = Path(output_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, 'w') as f:
        json.dump(corpus, f, indent=2)

    print(f"\n[WALLABY Ingest] Corpus saved: {out}")
    print(f"  Total galaxies: {corpus['metadata']['total_galaxies']}")
    print(f"  Survey breakdown: {surveys}")

    # Also save a flat CSV summary
    csv_path = out.with_suffix('.csv')
    rows = []
    for g in corpus['galaxies']:
        rows.append({
            'galaxy':        g.get('galaxy', g.get('name','')),
            'survey':        g['survey'],
            'ra_deg':        g.get('ra_deg', ''),
            'dec_deg':       g.get('dec_deg', ''),
            'distance_mpc':  g.get('distance_mpc', ''),
            'vsys_kms':      g.get('vsys_kms', ''),
            'inc_deg':       g.get('inc_deg', ''),
            'pa_deg':        g.get('pa_deg', ''),
            'n_rings':       g.get('n_rings', ''),
            'rmax_kpc':      g.get('rmax_kpc', ''),
            'vrot_mean_kms': g.get('vrot_mean_kms', ''),
            'vrot_max_kms':  g.get('vrot_max_kms', ''),
            'quality_tier':  g.get('quality_tier', ''),
        })
    pd.DataFrame(rows).to_csv(csv_path, index=False)
    print(f"  Flat CSV: {csv_path}")

    return corpus


# ── CLI ───────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(
        description='Ingest WALLABY DR2 into unified rotation curve corpus')
    p.add_argument('--catalog',
                   default='/home/david/wallaby_dr2_kinematic.csv')
    p.add_argument('--models',
                   default='/home/david/wallaby_barolo_published')
    p.add_argument('--corpus',
                   default='/home/david/Documents/SPARC/llm_corpus/'
                           'rotation_curve_corpus_v3.json')
    p.add_argument('--output',
                   default='/home/david/Documents/SPARC/llm_corpus/'
                           'rotation_curve_corpus_v4.json')
    args = p.parse_args()

    ingest_wallaby(
        kinematic_catalog_csv=args.catalog,
        barolo_models_dir=args.models,
        existing_corpus_json=args.corpus,
        output_json=args.output,
    )
