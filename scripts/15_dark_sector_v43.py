"""
15_dark_sector_v43.py
---------------------
Note V43: dark matter and dark energy in 2026, and where VCG stands.

AI-assisted calculations, not peer-reviewed. Do not use python -I.
VCG constants come from constants.yaml. Published values (not recomputed) come from
data/literature/dark_sector_2026.yaml, each with its source. G, c and M_sun are physical constants.

  A  c2 corridor. On the cosmic background phi = 0 (Note V42, §6), so alpha = 0. beta = 0 (speed of
     gravitational waves) and the local alpha vanishes (filter). Cosmological VCG is therefore the
     alpha = beta = 0 corner of the khronon, with lambda = c2, so G_cos/G_N = 1/(1 + 3 c2/2).
     Each published bound gives a maximum c2. N_eff equivalent of the change in G during BBN.
  B  Dark energy. The VCG background is the LambdaCDM one (Lambda added by hand), so w0 = -1 and wa = 0.
     Published preferences for a varying dark energy, compared with the synthesis failure criterion (5 sigma).
  C  Cosmic weight of the polarisation energy (action of Note V42). Saturation 30 a0^2/(8 pi G)
     compared with rho_Lambda c^2. Upper bounds on its cosmic mean (strong field: volume fraction;
     deep field: field energy). Every stable law ((x mu)' <= 1) has an unbounded H: no vacuum term.
  D  Coincidences a0 ~ c H/(2 pi): computed ratios, given as coincidences (rules 6 and 10).
  E  Wide binaries: re-reads the R306 and R303 numbers from results/summary_v38.3.json (script 07),
     without recomputing them.

Usage: python scripts/15_dark_sector_v43.py   (under 10 s; writes results/dark_sector_v43.json)
"""
import importlib.util
import json
import os

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "dark_sector_v43.json")
LIT_PATH = os.path.join(BASE, "data", "literature", "dark_sector_2026.yaml")
SUMMARY_V38 = os.path.join(BASE, "results", "summary_v38.3.json")

G, C = 6.67430e-11, 2.99792458e8
MSUN = 1.98847e30          # kg (GM_sun / G)
MPC = 3.0856775814913673e22
KPC = MPC / 1e3

with open(os.path.join(BASE, "constants.yaml"), encoding="utf-8") as _f:
    CONST = yaml.safe_load(_f)
with open(LIT_PATH, encoding="utf-8") as _f:
    LIT = yaml.safe_load(_f)

FUND, REF = CONST["fundamental_constants"], CONST["reference_systems"]
A0 = FUND["a0_2d_si"]
C2, C2_MIN, C2_MAX = FUND["c2_canonical"], FUND["c2_range"]["min"], FUND["c2_range"]["max"]
H_LAMBDA = REF["h_lambda_s1"]
H0 = CONST["v40_2"]["h0_km_s_mpc"] * 1e3 / MPC
K_NU = 7 / 8 * (4 / 11) ** (4 / 3)       # neutrino energy per species relative to photons


def r6(v):
    """Rounds floats to 6 significant digits, so the JSON stays deterministic and readable."""
    if isinstance(v, dict):
        return {str(k): r6(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [r6(x) for x in v]
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, (int, np.integer)):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return float(f"{float(v):.6g}")
    return v


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_v42():
    """Script 13 (Note V42): mu_2D, H_2D and the stable law H_B, reused without modification."""
    return _module("action_v42", "13_action_selle1_v42.py")


def a0_hb():
    """a0 of the stable law H_B, read from the frozen script 14 (amendment B); the file is only imported."""
    return _module("run_v41b", "14_run_v41b.py").A0_B


# ======================================================================= A. c2 corridor
def g_ratio(c2):
    """G_cos/G_N in the alpha = beta = 0 corner (alpha local nul, beta = 0, phi = 0 sur le fond)."""
    return 1.0 / (1.0 + 1.5 * c2)


def c2_max(kind, value):
    if kind == "abs_gcos_gn":            # 1 - G_cos/G_N < value
        return (1.0 / (1.0 - value) - 1.0) / 1.5
    if kind == "abs_gn_gcos":            # G_N/G_cos - 1 = 3 c2/2 < value
        return value / 1.5
    if kind == "ratio_min":              # G_cos/G_N >= value
        return (1.0 / value - 1.0) / 1.5
    if kind == "log10_lambda_minus_1":   # lambda_H - 1 = c2 (beta = 0)
        return 10.0 ** value
    raise ValueError(kind)


def delta_neff(c2, n_eff=None):
    """N_eff giving the same expansion rate in the radiation era as G_cos/G_N at fixed densities."""
    n_eff = LIT["cosmology"]["n_eff_standard"] if n_eff is None else n_eff
    return (g_ratio(c2) - 1.0) * (1.0 + K_NU * n_eff) / K_NU


def section_a():
    rows = []
    for b in LIT["g_cos_bounds"]:
        cm = c2_max(b["kind"], b["value"])
        rows.append({"id": b["id"], "probe": b["probe"], "kind": b["kind"], "value": b["value"], "level": b["level"],
                     "source": b["source"], "c2_max": cm, "canonical_c2_allowed": C2 <= cm,
                     "repo_c2_min_allowed": C2_MIN <= cm})
    bbn = [r for r in rows if r["id"].startswith("bbn")]
    cmb = [r for r in rows if not r["id"].startswith("bbn")]
    late = [r for r in cmb if r["id"].startswith("horava")]
    with_sn = [r for r in late if r["id"] not in ("horava_bkp", "horava_bkp_nu")]
    return {
        "hypothesis": "phi = 0 on the background (Note V42 §6), beta = 0, local alpha zero: alpha = beta = 0 corner, "
                      "lambda = c2, G_cos/G_N = 1/(1 + 3 c2/2)",
        "canonical_c2": C2, "repo_range": [C2_MIN, C2_MAX],
        "canonical_abs_delta_g": 1.0 - g_ratio(C2),
        "canonical_delta_neff_equivalent": delta_neff(C2),
        "repo_min_abs_delta_g": 1.0 - g_ratio(C2_MIN),
        "bounds": rows,
        "c2_max_bbn_most_severe": min(r["c2_max"] for r in bbn),
        "c2_max_bbn_most_lenient": max(r["c2_max"] for r in bbn),
        "c2_max_cmb_lss_range": [min(r["c2_max"] for r in late), max(r["c2_max"] for r in late)],
        "c2_max_cmb_audren_2013": next(r["c2_max"] for r in cmb if r["id"] == "cmb_audren_2013"),
        "post_gw170817_bounds_excluding_canonical": sum(not r["canonical_c2_allowed"] for r in late),
        "post_gw170817_bounds_total": len(late),
        "bounds_with_supernovae_excluding_canonical": sum(not r["canonical_c2_allowed"] for r in with_sn),
        "bounds_with_supernovae_total": len(with_sn),
        "repo_c2_min_allowed_by_all": all(r["repo_c2_min_allowed"] for r in rows),
        "consistency_with_v42_bbn_13pct": c2_max("abs_gcos_gn", 0.13),
        "caveats": ["published bounds transposed to the alpha = beta = 0 corner; no VCG-specific Boltzmann code",
                    "log priors on lambda_H - 1 and eta: the 95 % limits depend on the prior",
                    "Saddle 0 dust treated as CDM; Lorentz violation in the dark sector (Y) is not modelled",
                    "data before DESI; to redo with CLASS or EFTCAMB (chantier 6)"],
    }


# ======================================================================= B. Dark energy
def section_b():
    de = LIT["dark_energy"]
    top = max(de["preferences"], key=lambda p: p["sigma"])
    return {
        "vcg_w0": -1.0, "vcg_wa": 0.0,
        "basis": "background of phase phi = 0: Saddle 0 dust (pressureless) + Lambda added by hand (constants.yaml has no "
                 "dark-energy parameter); the khronon term lambda K^2 only rescales G_cos, it does not change w",
        "published_preferences": de["preferences"],
        "published_w0wa": de["w0wa"],
        "max_preference_sigma": top["sigma"], "max_preference_data": top["data"],
        "failure_threshold_sigma": de["vcg_failure_threshold_sigma"],
        "failure_criterion_met": top["sigma"] >= de["vcg_failure_threshold_sigma"],
        "same_status_as_lambda_cdm": True,
    }


# ======================================================================= C. Polarisation energy
def h_stable(m, x_max, eps):
    """H_B(x) = integral of (1 - mu) d(x^2), written in y = g_N/a0: 2 y (nu - 1) (nu + y nu')."""
    nu = lambda y: float(m.nu_mcgaugh_stab(y, eps))

    def dnu(y):
        h = 1e-6 * max(y, 1e-3)
        return (nu(y + h) - nu(max(y - h, 1e-12))) / (y + h - max(y - h, 1e-12))

    y_max = brentq(lambda y: y * nu(y) - x_max, 1e-9, x_max)
    f = lambda y: 2 * y * (nu(y) - 1) * (nu(y) + y * dnu(y))
    pts = [p for p in (m.Y_STAR,) if p < y_max]
    return quad(f, 1e-12, y_max, points=pts or None, limit=400)[0]


def section_c(m):
    rho_crit = 3 * H0**2 / (8 * np.pi * G)
    rho_l_c2 = 3 * H_LAMBDA**2 * C**2 / (8 * np.pi * G)
    eps_sat = 30 * A0**2 / (8 * np.pi * G)
    ratio = eps_sat / rho_l_c2
    lam_eff = -30 * A0**2 / C**4                      # m^-2, inside strong-field regions with phi = 1, H(0) = 0
    lam_obs = 3 * H_LAMBDA**2 / C**2
    mu1 = float(m.mu2d(1.0))                          # g_N/a0 where x = 1
    omega_b = LIT["cosmology"]["omega_b_h2"] / (H0 * MPC / 1e5) ** 2
    mmax = LIT["assumptions"]["m_baryon_max_msun"] * MSUN
    rmax = LIT["assumptions"]["r_field_max_mpc"] * MPC
    f_v = 4 * np.pi / 3 * (G / (mu1 * A0)) ** 1.5 * np.sqrt(mmax) * omega_b * rho_crit
    deep = omega_b * rho_crit * A0 * rmax / 2 / rho_l_c2
    h_b = {f"x={x:g}": {"H_B": h_stable(m, x, m.EPS_STRICT), "H_B_over_x": h_stable(m, x, m.EPS_STRICT) / x}
           for x in (10.0, 100.0, 1000.0, 10000.0)}
    x_sat = {f"x={x:g}": float(m.H_mu2d(x)) for x in (1.0, 10.0, 50.0, 1000.0)}
    return {
        "saturation_energy_J_m3": eps_sat, "rho_lambda_c2_J_m3": rho_l_c2, "saturation_over_rho_lambda": ratio,
        "same_as_10_a0sq_over_c_HLambda_sq": 10 * (A0 / (C * H_LAMBDA)) ** 2,
        "H_mu2d_values": x_sat,
        "sign_with_H0_zero": "negative: Lambda_eff = -30 a0^2/c^4 where phi = 1 and x >> 1; the constant in H is "
                             "degenerate with the bare Lambda",
        "lambda_eff_m2": lam_eff, "lambda_obs_m2": lam_obs, "lambda_eff_over_lambda_obs": lam_eff / lam_obs,
        "extra_acceleration_at_10_kpc_over_a0": abs(lam_eff) * C**2 * 10 * KPC / 3 / A0,
        "x_equals_1_at_gN_over_a0": mu1,
        "omega_b": omega_b,
        "strong_field_volume_fraction_max": f_v,
        "strong_field_mean_over_rho_lambda_max": f_v * ratio,
        "deep_field_energy_over_rho_lambda_max": deep,
        "total_over_rho_lambda_max": f_v * ratio + deep,
        "inputs": {"m_baryon_max_msun": LIT["assumptions"]["m_baryon_max_msun"],
                   "r_field_max_mpc": LIT["assumptions"]["r_field_max_mpc"]},
        "stable_law_H_B": h_b,
        "stable_law_note": "stable means d(g - g_N)/d(g_N) >= 0, so 1 - mu >= Delta_1/x beyond any x_1 and "
                           "H >= H(x_1) + 2 Delta_1 (x - x_1): no saturation, no vacuum-like term",
    }


# ======================================================================= D. Coincidences
def section_d(m):
    rows = {}
    for name, a0 in (("mu2d_a0_0.77", A0), ("H_B_a0_1.071", a0_hb())):
        rows[name] = {"a0_over_cH0_over_2pi": 2 * np.pi * a0 / (C * H0),
                      "a0_over_cHLambda_over_2pi": 2 * np.pi * a0 / (C * H_LAMBDA)}
    return {"ratios": rows, "H0_km_s_mpc": CONST["v40_2"]["h0_km_s_mpc"], "H_Lambda_s1": H_LAMBDA,
            "spread_between_laws": rows["H_B_a0_1.071"]["a0_over_cH0_over_2pi"] / rows["mu2d_a0_0.77"]["a0_over_cH0_over_2pi"],
            "status": "known MOND coincidence (Milgrom 1983); nothing in VCG derives it; the ratio moves by 40 % "
                      "between two laws that fit SPARC equally well, so it is not a prediction"}


# ======================================================================= E. Wide binaries (re-read)
def section_e():
    with open(SUMMARY_V38, encoding="utf-8") as f:
        s = json.load(f)["07_audit_v38"]
    return {"source": "results/summary_v38.3.json (script 07), not recomputed here",
            "dr4_xi_central_and_1sigma_kau": s["R306_DR4_xi_central_and_1sigma_kau"],
            "dr4_alpha_vs_xi_kau": s["R306_DR4_alpha_vs_xi"],
            "boost_1.45Msun_xi_8.3_kau": s["R303_boost_1.45Msun"]["xi 8.3 kau"],
            "dr4_input": "alpha = 0.138 +0.070 -0.060, early public Gaia DR4 analysis, not peer-reviewed "
                         "(hard-coded in script 07, Kupferberg 2026)"}


def run():
    m = load_v42()
    out = {"script": "scripts/15_dark_sector_v43.py", "literature": "data/literature/dark_sector_2026.yaml",
           "a0_m_s2": A0, "c2": C2,
           "A_couloir_c2": section_a(), "B_energie_noire": section_b(), "C_energie_de_polarisation": section_c(m),
           "D_coincidences": section_d(m), "E_binaires_larges": section_e()}
    return r6(out)


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    a, b, c = out["A_couloir_c2"], out["B_energie_noire"], out["C_energie_de_polarisation"]
    print(f"c2 canonique {a['canonical_c2']} : |dG/G| = {a['canonical_abs_delta_g']:.4f}, "
          f"dN_eff = {a['canonical_delta_neff_equivalent']:+.4f}")
    print(f"BBN : c2 <= {a['c2_max_bbn_most_severe']:.4f} .. {a['c2_max_bbn_most_lenient']:.4f} ; "
          f"CMB/LSS apres GW170817 : c2 <= {a['c2_max_cmb_lss_range'][0]:.2e} .. {a['c2_max_cmb_lss_range'][1]:.2e}")
    print(f"c2 canonique exclu par {a['post_gw170817_bounds_excluding_canonical']}/{a['post_gw170817_bounds_total']} "
          f"bornes, dont {a['bounds_with_supernovae_excluding_canonical']}/{a['bounds_with_supernovae_total']} avec supernovas")
    print(f"energie noire : VCG w0 = -1 ; preference maximale publiee {b['max_preference_sigma']} sigma "
          f"(seuil d'echec {b['failure_threshold_sigma']}) -> critere atteint : {b['failure_criterion_met']}")
    print(f"polarisation : saturation {c['saturation_over_rho_lambda']:.3f} rho_Lambda ; moyenne cosmique <= "
          f"{c['total_over_rho_lambda_max']:.1e} rho_Lambda")
    print(f"ecrit : {os.path.relpath(OUT, BASE)}")


if __name__ == "__main__":
    main()
