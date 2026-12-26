#!/usr/bin/env python3
"""Note V44, tour 18 : échantillon de contrôle DR3, tiré du catalogue d'El-Badry et al. (2021) avec les coupes de Gemini (section 36).

    python scripts/57_tour18_catalogue_dr3_v44.py CHEMIN/all_columns_catalog.fits      # environ 1 min
Le catalogue (Zenodo 4435257, CC-BY-4.0, 1,4 Go) n'est pas dans le dépôt. Sorties :
data/literature/elbadry2021_dr3_pairs.npz (couples retenus) et results/tour18_catalogue_dr3_v44.json (décompte, sans statistique de vitesse).

Vitesse relative : mouvement d'ensemble projeté exactement à la position de chaque étoile (effet de perspective) ; la vitesse radiale
vient de DR2 quand elle existe, sinon elle vaut 0 et une incertitude de 35 km/s x angle est ajoutée.
"""
import json
import math
import os
import sys

import numpy as np
import yaml
from astropy.io import fits

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    R18 = yaml.safe_load(fh)["round18"]
CUT, MD = R18["dr3_catalogue"]["cuts"], R18["model"]
K = 4.740470446
VUNIT = 0.941874903
RV_RMS, PM_INFLATION = 35.0, 1.2


def mass_law():
    """m(M_G) of the DR4 list, recovered from its total masses (polynomial of degree 7, same scale for both samples)."""
    z = np.load(os.path.join(BASE, R18["dr4_pairs"]["file"]))
    g = [z[f"phot_g_mean_mag{i}"].astype(float) - 5 * np.log10(z["d_pc"].astype(float) / 10) for i in (1, 2)]
    P = lambda x: np.stack([(x / 10) ** k for k in range(8)], 1)  # noqa: E731
    A = P(g[0]) + P(g[1])
    c, *_ = np.linalg.lstsq(A, z["M_tot"].astype(float), rcond=None)
    lo, hi = min(g[0].min(), g[1].min()), max(np.percentile(g[0], 99.9), np.percentile(g[1], 99.9))
    return (lambda x: P(x) @ c), float((A @ c - z["M_tot"]).std()), (float(lo), float(hi))


def basis(ra, dec):
    sa, ca, sd, cd = np.sin(ra), np.cos(ra), np.sin(dec), np.cos(dec)
    return np.stack([ca * cd, sa * cd, sd], 1), np.stack([-sa, ca, 0 * ra], 1), np.stack([-ca * sd, -sa * sd, cd], 1)


def excess_ok(c, x, g):
    f = np.where(x < 0.5, 1.154360 + 0.033772 * x + 0.032277 * x**2, np.where(x < 4, 1.162004 + 0.011464 * x + 0.049255 * x**2 - 0.005879 * x**3, 1.057572 + 0.140537 * x))
    return np.abs(c - f) < 3 * (0.0059898 + 8.817481e-12 * g**7.618399)      # Riello et al. 2021


def main(path):
    t = fits.open(path, memmap=True)[1].data
    flow = {"catalogue": len(t)}
    plx = np.asarray(t["parallax1"], float)
    k = np.where((plx > 1000 / CUT["distance_pc"] * 0.95) & (np.asarray(t["sep_AU"], float) > 300) & (np.asarray(t["sep_AU"], float) < 45000) & (np.asarray(t["binary_type"]) == "MSMS"))[0]
    c = {n: np.asarray(t[n][k], float) for n in [f"{x}{i}" for i in (1, 2) for x in ("ra", "dec", "parallax", "parallax_error", "pmra", "pmdec", "pmra_error", "pmdec_error", "pmra_pmdec_corr", "ruwe", "ipd_frac_multi_peak",
         "ipd_gof_harmonic_amplitude", "phot_g_mean_mag", "bp_rp", "phot_bp_rp_excess_factor", "dr2_radial_velocity", "dr2_radial_velocity_error")] + ["R_chance_align", "pairdistance"]}
    w1, w2 = c["parallax_error1"] ** -2, c["parallax_error2"] ** -2
    d = 1000 / ((c["parallax1"] * w1 + c["parallax2"] * w2) / (w1 + w2))
    s = c["pairdistance"] * 3600 * d / 1000
    law, rms, (glo, ghi) = mass_law()
    mg = [c[f"phot_g_mean_mag{i}"] - 5 * np.log10(d / 10) for i in (1, 2)]
    ok = (d < CUT["distance_pc"]) & (s >= MD["full_kau"][0]) & (s < MD["full_kau"][1])
    flow["msms_near_in_range"] = int(ok.sum())
    for i in (1, 2):
        ok &= c[f"ruwe{i}"] < CUT["ruwe"]
    flow["ruwe"] = int(ok.sum())
    for i in (1, 2):
        ok &= (c[f"ipd_frac_multi_peak{i}"] <= CUT["ipd_frac_multi_peak"]) & (c[f"ipd_gof_harmonic_amplitude{i}"] < CUT["ipd_gof_harmonic_amplitude"])
    flow["image_shape"] = int(ok.sum())
    ok &= c["R_chance_align"] < CUT["r_chance_align"]
    flow["chance_alignment"] = int(ok.sum())
    for i in (1, 2):
        ok &= excess_ok(c[f"phot_bp_rp_excess_factor{i}"], c[f"bp_rp{i}"], c[f"phot_g_mean_mag{i}"])
    flow["colour_excess"] = int(ok.sum())
    x, y = np.concatenate([c["bp_rp1"][ok], c["bp_rp2"][ok]]), np.concatenate([mg[0][ok], mg[1][ok]])
    e = np.arange(0.5, 3.6, 0.1)
    ridge = np.array([np.median(y[(x >= a) & (x < a + 0.1)]) if ((x >= a) & (x < a + 0.1)).sum() > 30 else np.nan for a in e])
    g = np.isfinite(ridge)
    for i in (1, 2):
        dm = mg[i - 1] - np.interp(c[f"bp_rp{i}"], e[g] + 0.05, ridge[g], left=np.nan, right=np.nan)
        ok &= (dm > -CUT["main_sequence_excess_mag"]) & (dm < 1.0) & (mg[i - 1] > glo) & (mg[i - 1] < ghi)
    flow["main_sequence"] = int(ok.sum())
    rv = [c[f"dr2_radial_velocity{i}"] for i in (1, 2)]
    er = [c[f"dr2_radial_velocity_error{i}"] for i in (1, 2)]
    has = [np.isfinite(rv[i]) & np.isfinite(er[i]) & (er[i] < 5) for i in (0, 1)]
    both = has[0] & has[1]
    with np.errstate(invalid="ignore"):
        ok &= ~(both & (np.abs(rv[0] - rv[1]) > 3 * np.sqrt(er[0] ** 2 + er[1] ** 2 + 0.5) + 3))
    flow["radial_velocities"] = int(ok.sum())
    vr = np.where(has[0] & (~has[1] | (er[0] <= er[1])), rv[0], np.where(has[1], rv[1], 0.0))
    known = has[0] | has[1]
    M = law(mg[0]) + law(mg[1])
    vc = VUNIT * np.sqrt(M / s)
    # common space velocity from the inverse-variance mean proper motion at star 1, projected at both stars
    B = [basis(np.radians(c[f"ra{i}"]), np.radians(c[f"dec{i}"])) for i in (1, 2)]
    e1, e2 = (c["pmra_error1"] ** 2 + c["pmdec_error1"] ** 2), (c["pmra_error2"] ** 2 + c["pmdec_error2"] ** 2)
    f = (1 / e1 / (1 / e1 + 1 / e2))[:, None]
    v3 = [K * d[:, None] / 1000 * (c[f"pmra{i}"][:, None] * B[i - 1][1] + c[f"pmdec{i}"][:, None] * B[i - 1][2]) + vr[:, None] * B[i - 1][0] for i in (1, 2)]
    V = f * v3[0] + (1 - f) * v3[1]
    dv = [K * d / 1000 * (c[f"{q}2"] - c[f"{q}1"]) - ((V * B[1][j]).sum(1) - (V * B[0][j]).sum(1)) for q, j in (("pmra", 1), ("pmdec", 2))]
    th = np.radians(c["pairdistance"])
    sig2 = 0.5 * (K * d / 1000 * PM_INFLATION) ** 2 * (e1 + e2) + np.where(known, 0, 0.5 * (RV_RMS * th) ** 2)
    v, sig = np.hypot(*dv) / vc, np.sqrt(sig2) / vc
    ok &= sig < CUT["sigma_vtilde"]
    flow["velocity_error"] = int(ok.sum())
    out = os.path.join(BASE, "data", "literature", "elbadry2021_dr3_pairs.npz")
    np.savez_compressed(out, **{n: a[ok].astype(np.float32) for n, a in {"s_kAU": s, "M_tot": M, "d_pc": d, "v_tilde": v, "sig_v_tilde": sig, "g1": c["phot_g_mean_mag1"], "g2": c["phot_g_mean_mag2"], "rv_known": known.astype(float)}.items()})
    # wider set for the comparison with the DR4 list: no quality cut
    al = (s >= 0.3) & (s < 45) & np.isfinite(M)
    np.savez_compressed(os.path.join(os.environ.get("WB_CACHE", "."), "elbadry_match.npz"), **{n: a[al] for n, a in {"theta": c["pairdistance"] * 3600, "g1": c["phot_g_mean_mag1"], "g2": c["phot_g_mean_mag2"], "d": d, "v_kms": np.hypot(*dv),
                        "v_kms_raw": np.hypot(*[K * d / 1000 * (c[f"{q}2"] - c[f"{q}1"]) for q in ("pmra", "pmdec")]), "sig_kms": np.sqrt(sig2), "ruwe1": c["ruwe1"], "ruwe2": c["ruwe2"], "rcha": c["R_chance_align"], "known": known}.items()})
    res = {"script": "scripts/57_tour18_catalogue_dr3_v44.py", "cut_flow": flow, "mass_law_rms_msun": rms, "n_calibration": int((ok & (s < 2)).sum()), "n_5_20": int((ok & (s >= 5) & (s < 20)).sum()),
           "fraction_with_radial_velocity": float(known[ok].mean()), "median_sigma_vtilde_5_20": float(np.median(sig[ok & (s >= 5) & (s < 20)]))}
    with open(os.path.join(BASE, "results", "tour18_catalogue_dr3_v44.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=0))


if __name__ == "__main__":
    main(sys.argv[1])
