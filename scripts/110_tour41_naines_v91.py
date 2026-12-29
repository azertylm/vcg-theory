#!/usr/bin/env python3
"""Round 41 (note V91), parts C and D: does Triangulum II hold the dark matter the limit needs, and do the other dwarfs agree?

Usage: python3 scripts/110_tour41_naines_v91.py checks | python3 scripts/110_tour41_naines_v91.py
"""
import csv, json, os, sys
import numpy as np, yaml
from scipy.interpolate import interp1d
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round41"]
GEV = 37.96                                                                  # GeV/cm3 per Msun/pc3
GP = 4.30092e-3                                                              # pc (km/s)^2 / Msun
T = D["triangulum"]
NU = lambda M: D["capture"]["nu_fit"]["a"] * M**D["capture"]["nu_fit"]["b"] + D["capture"]["nu_fit"]["c"]


def merit(sig, rproj, stars=0.0):
    """merit factor of Esser et al. from the line-of-sight dispersion and the projected half-light radius (Wolf et al. 2010)"""
    m = 930 * sig**2 * rproj - 0.5 * stars
    rho = np.maximum(m, 0) / (4 / 3 * np.pi * (4 / 3 * rproj)**3) * GEV
    return rho, rho / 100 * (7 / (np.sqrt(6) * sig))**3


def catalogue():
    rows = [l for l in open(os.path.join(ROOT, "data/literature/lvdb_mw_satellites_v1.1.3.csv")) if not l.startswith("#")]
    return {r["key"]: r for r in csv.DictReader(rows)}


# ---- phase-space density of a halo, by Eddington inversion ---------------------------------------------------------------
def shape(kind):
    """density, enclosed mass / 4 pi, central potential minus potential / (4 pi G), in units of the scale radius and density"""
    lg = np.log1p
    if kind == "cusp":                                                       # NFW
        return (lambda x: 1 / (x * (1 + x)**2), lambda x: np.where(x < 1e-3, x**2 / 2 - 2 * x**3 / 3 + 0.75 * x**4, lg(x) - x / (1 + x)),
                lambda x: np.where(x < 1e-3, x / 2 - x**2 / 3 + x**3 / 4, 1 - lg(x) / x))
    if kind == "core":
        m = lambda x: np.where(x < 1e-2, x**3 / 3 - 0.75 * x**4 + 1.2 * x**5, lg(x) - x * (3 * x + 2) / (2 * (1 + x)**2))
        return (lambda x: 1 / (1 + x)**3, m, lambda x: 0.5 - m(x) / x - (1 + 2 * x) / (2 * (1 + x)**2))
    m = lambda x: x**3 / (3 * (1 + x**2)**1.5)                               # Plummer, for the check
    return lambda x: (1 + x**2)**-2.5, m, lambda x: np.where(x < 1e-3, x**2 / 6 - x**4 / 8, (1 - (1 + x**2)**-0.5) / 3)


def eddington(kind, xe, n=800):
    """isotropic distribution function at the energy of a body at rest at xe ; units: scale density, scale radius, 4 pi G = 1"""
    rho, m, dpot = shape(kind)
    drdp = lambda x: -((rho(x * 1.0001) - rho(x * 0.9999)) / (0.0002 * x)) * x**2 / m(x)       # d rho / d psi
    u, w = np.polynomial.legendre.leggauss(n); u, w = 0.5 * (u + 1), 0.5 * w
    f = []
    for x0 in np.atleast_1d(xe):
        S = np.log(1e5 * max(1.0, x0) / x0)
        x = x0 * np.exp(S * u**2)
        h = -(drdp(x * 1.001) - drdp(x * 0.999)) / (0.002 * x)
        f.append(np.sum(w * h * x * 2 * S * u / np.sqrt(np.maximum(dpot(x) - dpot(x0), 1e-300))))
    return np.array(f) / (np.sqrt(8) * np.pi**2)


def halo_merit(sig, rproj, rs, kind="cusp", n=40000):
    """merit factor of a halo of scale rs holding the same mass inside the half-light radius, averaged over the moving stars"""
    rho, m, dpot = shape(kind)
    A = 930 * sig**2 * rproj / (4 * np.pi * rs**3 * float(m(np.array(4 / 3 * rproj / rs))))          # Msun / pc3
    unit = 4 * np.pi * GP * A * rs**2                                                                # (km/s)^2
    xe = np.geomspace(1e-4 * rproj / rs, 1e3, 160)
    lf, le = np.log(np.maximum(eddington(kind, xe), 1e-300)), np.log(dpot(xe))
    rng = np.random.default_rng(7)
    r = rproj / np.sqrt(rng.uniform(0, 1, n)**(-2 / 3) - 1)                                          # Plummer sphere of stars
    v2 = np.sum(rng.normal(0, sig, (n, 3))**2, axis=1)
    e = dpot(r / rs) + 0.5 * v2 / unit
    top = float(dpot(np.array(1e12)))
    f = np.where(e < top, np.exp(np.interp(np.log(e), le, lf)), 0.0) * A / unit**1.5
    return float(np.mean(f) / (100 / GEV * (3 / (2 * np.pi * 49.0))**1.5))


# ---- part C -----------------------------------------------------------------------------------------------------------
def bayes(prior, slope, stars=None, ul=None, shift=1.0):
    stars = T["stars_msun"] if stars is None else stars
    ul = T["sigma_ul95_km_s"] if ul is None else ul
    lo, hi = np.log(T["prior_log_km_s"][0]), np.log(T["prior_log_km_s"][1])
    s = np.exp(np.linspace(lo, hi, 40001)); dl = (hi - lo) / 40000
    p = np.ones_like(s) if prior is None else np.exp(-0.5 * ((np.log(s) - prior[0]) / prior[1])**2)
    w = p * np.exp(-0.5 * (s * 1.959964 / ul)**2); w /= w.sum() * dl
    rho, eta = merit(s, 0.75 * T["rhalf_pc"], stars)
    L1 = float(np.sum(w * np.exp(-0.5 * (slope * shift * eta)**2)) * dl)
    return {"bayes_factor_against_f1": 1 / L1, "median_sigma": float(np.interp(0.5, np.cumsum(w) * dl, s)), "probability_no_dark_matter": float(np.sum(w * (rho <= 0)) * dl),
            "median_merit": float(np.interp(0.5, np.cumsum(w[np.argsort(eta)]) * dl, np.sort(eta))), "share_of_likelihood_above_4_km_s": float(np.sum((w * np.exp(-0.5 * (slope * shift * eta)**2))[s > 4]) * dl / L1)}


# ---- part D -----------------------------------------------------------------------------------------------------------
MG = {}
def shift_table(rng_m):
    """change of the best single power law when a fraction exp(-x nu(M)) of the stars survives, x = f eta"""
    M = np.geomspace(*rng_m, 400); lM = np.log(M); w = np.gradient(lM)
    X = np.concatenate([[0], np.geomspace(1e-3, 20, 60)]); A0 = np.linspace(-3.5, 1.0, 19)
    out = np.zeros((len(A0), len(X)))
    for i, a in enumerate(A0):
        for j, x in enumerate(X):
            q = M**(a + 1) * np.exp(-x * NU(M)) * w; mean = np.sum(q * lM) / q.sum()
            lo, hi = -40.0, 10.0
            for _ in range(60):
                mid = 0.5 * (lo + hi); z = np.exp((mid + 1) * (lM - lM[0])) * w
                lo, hi = (mid, hi) if np.sum(z * lM) / z.sum() < mean else (lo, mid)
            out[i, j] = 0.5 * (lo + hi)
    return A0, X, out


def slopes_data(with_ultra):
    c = catalogue(); S = D["slopes"]; out = []
    for name in ("gennaro2018", "filion2024"):
        for k, v in S[name].items():
            if k in ("range_msun", "source"):
                continue
            r = c[k]; sg = float(r["vlos_sigma"]); es = 0.5 * (float(r["vlos_sigma_em"]) + float(r["vlos_sigma_ep"]))
            out.append({"name": k, "set": name, "slope": v[0], "em": v[0] - v[1], "ep": v[2] - v[0], "eta": float(merit(sg, float(r["rhalf_sph_physical"]))[1]), "elog": es / sg})
    if with_ultra:
        ex = {"triangulum_2": (T["published"]["sigma_los_km_s"], 0.75 * T["rhalf_pc"], 0.0), "segue_1": (3.97, 19.52, 0.915 / 3.97)}
        for k, (sg, r, e) in ex.items():
            a, b = S["filion2024_ranges"][k]
            out.append({"name": k, "set": "filion2024", "slope": 0.5 * (a + b), "em": (b - a) / 4, "ep": (b - a) / 4, "eta": float(merit(sg, r)[1]), "elog": e})
    return out


def fit(data, F, seed=3, boost=1.0):
    """marginal likelihood of f: birth slope of each data set (flat, -3.5 to 1), natural scatter (flat, 0 to 1)"""
    for s in ("gennaro2018", "filion2024"):
        if s not in MG:
            MG[s] = shift_table(D["slopes"][s]["range_msun"])
    sc = np.linspace(0.0, 1.0, 21); out = np.zeros(len(F))
    zq = np.array([-1.645, -1.036, -0.674, -0.385, -0.126, 0.126, 0.385, 0.674, 1.036, 1.645])        # ten equal-probability nodes for eta
    for k, f in enumerate(F):
        tot = np.ones(len(sc))
        for s in ("gennaro2018", "filion2024"):
            A0, X, tab = MG[s]; ag = np.linspace(-3.5, 1.0, 181)
            L = np.ones((len(sc), len(ag)))
            for d in (d for d in data if d["set"] == s):
                acc = np.zeros_like(L)
                for z in zq:
                    x = f * boost * d["eta"] * np.exp(z * d["elog"])
                    mod = np.interp(ag, A0, [np.interp(x, X, row) for row in tab])
                    e = np.where(mod > d["slope"], d["ep"], d["em"])
                    S2 = np.sqrt(e[None, :]**2 + sc[:, None]**2)
                    acc += np.exp(-0.5 * ((mod[None, :] - d["slope"]) / S2)**2) / S2 / len(zq)
                L *= acc
            tot *= np.mean(L, axis=1)
        out[k] = np.mean(tot)
    return out


def summary(data, boost=1.0):
    F = np.concatenate([np.linspace(0, 2, 21), np.linspace(2.5, 20, 36)])
    L = fit(data, F, boost=boost); c = -2 * np.log(L / L.max())
    i1 = int(np.argmin(np.abs(F - 1)))
    j = int(np.argmax(L)); above = [f for f, x in zip(F[j:], c[j:]) if x > 2.71]
    return {"n": len(data), "best_f": float(F[j]), "chi2_f1": float(c[i1]), "chi2_f0": float(c[0]), "limit_95": float(above[0]) if above else None, "bayes_f0_over_f1": float(L[0] / L[i1])}


def checks():
    out = {}
    rho, eta = merit(T["published"]["sigma_los_km_s"], 0.75 * T["rhalf_pc"])
    out["published_triangulum"] = {"density": float(rho), "expected_density": T["published"]["density_gev_cm3"], "merit": float(eta), "expected_merit": T["published"]["merit"]}
    xe = np.geomspace(0.05, 20, 60); psi = (1 + xe**2)**-0.5 / 3
    # Plummer: f = 24 sqrt(2) / (7 pi^3) E^3.5 for G = M = a = 1, i.e. density 3 / 4 pi and potential unit 1/3 here
    exact = 24 * np.sqrt(2) / (7 * np.pi**3) * (3 * psi)**3.5 / (3 / (4 * np.pi)) * 3**1.5
    out["eddington_plummer_worst_error"] = float(np.max(np.abs(eddington("plummer", xe) / exact - 1)))
    x = np.array([1e-4, 1e-3]); fc = eddington("cusp", x)
    out["cusp_slope_in_energy"] = {"measured": float(np.log(fc[1] / fc[0]) / np.log(shape("cusp")[2](x[1]) / shape("cusp")[2](x[0]))), "expected": -2.5}
    out["cusp_converges_for_large_halo"] = {str(rs): halo_merit(3.4, 16.0, rs) for rs in (3e3, 1e4, 3e4)}
    A0, X, tab = shift_table([0.2, 0.8])
    out["power_law_recovered"] = float(np.max(np.abs(tab[:, 0] - A0)))
    rng = np.random.default_rng(5); C = []
    for f_true in (0.0, 1.0):
        d = [{"name": str(i), "set": "filion2024", "em": 0.15, "ep": 0.15, "eta": e, "elog": 0.0} for i, e in enumerate(np.geomspace(0.01, 1.5, 12))]
        for x in d:
            MG.setdefault("filion2024", shift_table([0.2, 0.8])); a, b, t = MG["filion2024"]
            x["slope"] = float(np.interp(-1.8, a, [np.interp(f_true * x["eta"], b, row) for row in t]) + rng.normal(0, 0.15))
        C.append({"true_f": f_true, **summary(d)})
    out["simulated_dwarfs"] = C
    return out


def main():
    out = {"part_c": {}, "part_d": {}}
    c = catalogue()
    s = np.array([float(r["vlos_sigma"]) for r in c.values() if r["vlos_sigma"] and float(r["M_V"]) > -7.7])
    P1 = (float(np.mean(np.log(s))), float(np.std(np.log(s), ddof=1)))
    out["part_c"]["prior_dwarfs"] = {"n": len(s), "median_km_s": float(np.exp(P1[0])), "scatter_ln": P1[1]}
    out["part_c"]["P1"], out["part_c"]["P2"] = bayes(P1, T["slope_per_f_eta"]), bayes(None, T["slope_per_f_eta"])
    out["part_c"]["merit_by_sigma"] = {str(x): {"density": float(merit(x, 16.0, T["stars_msun"])[0]), "merit": float(merit(x, 16.0, T["stars_msun"])[1])} for x in (0.13, 0.15, 0.2, 0.5, 1.0, 2.0, 3.4, 5.0)}
    out["part_c"]["halo"] = {f"cusp_rs_{rs}": halo_merit(3.4, 16.0, rs) for rs in (50, 100, 300, 1000)}
    out["part_c"]["halo"].update({f"core_rs_{rs}": halo_merit(3.4, 16.0, rs, "core") for rs in (100, 300)})
    out["part_c"]["halo"]["published"] = float(merit(3.4, 16.0)[1])
    d8, d10 = slopes_data(False), slopes_data(True)
    out["part_d"]["galaxies"] = d10
    out["part_d"]["eight"], out["part_d"]["ten"] = summary(d8), summary(d10)
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour41_naines_checks_v91.json" if ck else "tour41_naines_v91.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
