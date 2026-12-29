#!/usr/bin/env python3
"""Round 44 (note V94), parts C and D: the NICER riddle of round 43, and hot subdwarf stars of the Small Magellanic Cloud.

Usage: python3 scripts/120_tour44_nicer_sdb_v94.py checks | python3 scripts/120_tour44_nicer_sdb_v94.py   (about 2 min)
"""
import importlib.util, json, math, os, sys
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round44"]
_s = importlib.util.spec_from_file_location("t116", os.path.join(ROOT, "scripts", "116_tour43_rayons_x_v93.py"))
X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
RSUN, SB = 6.957e10, 5.670374e-5
N, S = D["nicer"], D["subdwarfs"]


# ---- part C --------------------------------------------------------------------------------------------------------------
def printed_formula(M, DS, l, b, halo, yT, tmin, tmax=1e6, nt=400):
    """events per second from equation 9 of the article as printed, integrated over the crossing time"""
    x, rho = X.sight(DS, l, b, halo, 200); rE = X.einstein(M, x, DS); v0 = halo["v0_km_s"] * 1e5
    t = np.geomspace(tmin, tmax, nt); th = (np.arange(60) + 0.5) * math.pi / 2 / 60                       # y = yT sin(theta) removes the square root
    y = yT(x, rE) if callable(yT) else np.full_like(x, yT)
    vE = 2 * rE[:, None, None] * y[:, None, None] * np.cos(th)[None, None, :] / t[None, :, None]
    f = np.sum(vE**4 * np.exp(-(vE / v0) ** 2), axis=2) * (math.pi / 2 / 60)
    g = 2 * DS * X.KPC / (M * v0**2) * np.sum(rho[:, None] * f, axis=0) / len(x)
    return float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(t)))


def nicer():
    s, e = X.X["source_star"], X.X["einasto"]; M = N["mass_msun"] * X.MSUN; days = N["days"] * 86400
    w = X.band(M); yt = X.threshold(N["threshold"], w, 0.0)
    lim = lambda r, ps: N["events"] / (r * days * ps)
    out = {"impact_geometric": 0.4268, "impact_wave_optics": yt}
    a = (s["distance_kpc"], s["l"], s["b"])
    r43 = X.flashes(M, *a, e, 0.4268, 0.3)[0] / X.YR
    out["round_43"] = lim(r43, N["pass"])
    for name, h in (("einasto", e), ("nfw", N["nfw"])):
        for yn, y in (("geometric", 0.4268), ("wave", yt)):
            out[f"article_definitions_{name}_{yn}"] = lim(printed_formula(M, *a, h, y, N["t_min_s"]), N["pass"])
        out[f"threshold_forgotten_{name}"] = lim(printed_formula(M, *a, h, 1.0, N["t_min_s"]), N["pass"])
    best = min(out[k] for k in out if k.startswith("article"))
    out["published"] = N["published_limit"]; out["gap_left"] = best / N["published_limit"]
    out["gap_left_if_threshold_forgotten"] = min(out["threshold_forgotten_einasto"], out["threshold_forgotten_nfw"]) / N["published_limit"]
    return out


# ---- part D --------------------------------------------------------------------------------------------------------------
def ab_magnitude():
    """black body seen from the Earth in the g band, extinction included"""
    nu = X.C / (S["wavelength_um"] * 1e-4); h, k = 6.62607e-27, 1.380649e-16
    B = 2 * h * nu**3 / X.C**2 / (math.exp(h * nu / (k * S["temperature_k"])) - 1)
    F = math.pi * B * (S["radius_rsun"] * RSUN / (S["distance_kpc"] * X.KPC)) ** 2
    return -2.5 * math.log10(F) - 48.6 + S["extinction_g"]


def electrons(mag):
    return 10 ** (-0.4 * (mag + 48.6)) / 6.62607e-27 * S["width_um"] / S["wavelength_um"] * S["area_m2"] * 1e4 * S["exposure_s"]


def events(M, floor=0.0, halo=None, sigma=None, stars=None, nx=48, nu=36, noise=None, frames=0):
    """events above the threshold during the campaign, with the exact magnification of a finite source in wave optics.
    The first committed run read the brightness at the middle of each exposure ; a black hole can cross the star in less than 30 s, so the
    brightness is now averaged over the 28 s of the exposure, at two positions of the peak (middle of a frame, and between two frames)."""
    halo = halo or X.X["halo"]; sigma = sigma or S["threshold_sigma"]
    m = ab_magnitude(); F = electrons(m); B = (electrons(S["sky"]) + electrons(S["cloud"])) * S["aperture_arcsec2"]
    if noise:                                                                                               # sky noise set by an official depth
        F, B = noise
    w = X.wave_parameter(M, S["wavelength_um"] * 1e-4); band = [w * z for z in np.linspace(0.87, 1.15, 5)]
    x, rho = X.sight(S["distance_kpc"], S["l"], S["b"], halo, nx); rE = X.einstein(M, x, S["distance_kpc"])
    v = math.sqrt(math.pi) / 2 * halo["v0_km_s"] * 1e5; ud = np.zeros(nx); best, dA = 0.0, 0.0
    R = S["radius_rsun"] * RSUN
    for i in range(nx):
        r = R * x[i] / rE[i]; tE = rE[i] / v; um = max(1.5, 1.5 * r)
        n = int(math.ceil((um + r) * tE / S["cadence_s"])) + 2
        tt = np.arange(-n, n + 1) * S["cadence_s"]
        ug = np.linspace(0, 2 * (um + r), 900); ag = finite(band, r, ug)
        sub = (np.arange(40) + 0.5) / 40 * S["exposure_s"] - S["exposure_s"] / 2
        for u0 in np.linspace(0, um, nu):
            both = []
            for phase in (0.0, 0.5):
                u = np.sqrt(u0**2 + ((tt[:, None] + phase * S["cadence_s"] + sub) / tE) ** 2)
                A = np.where(u < ug[-1], np.interp(u, ug, ag), 1.0).mean(axis=1)
                each = F * (A - 1) / np.sqrt(F * np.maximum(A, 0) + B + (floor * F) ** 2)
                both.append(math.sqrt(float(np.sum(each**2))) if not frames or np.sum(each >= 3) >= frames else 0.0)
            sn = 0.5 * sum(both)
            if u0 == 0 and sn > best:
                best, dA = sn, float(A.max() - 1)
            if sn >= sigma:
                ud[i] = u0 + um / nu / 2
    g = float(np.sum(2 * S["distance_kpc"] * X.KPC * rho / M * rE * ud / nx * v))
    return {"events": g * (stars or S["stars"]) * S["hours"] * 3600, "best_signal_to_noise": best, "peak_excess": dA, "wave_parameter": w}


def finite(band, r, u):
    """disc average with enough points for a large source"""
    tab = np.mean([X.wave_table(round(math.log(z), 2)) for z in band], axis=0)
    t, g = np.polynomial.legendre.leggauss(60); t, g = 0.5 * (t + 1), 0.5 * g * 2 * 0.5 * (t + 1)          # radius and weight 2 t dt
    q = r * t; ph = (np.arange(48) + 0.5) * math.pi / 48
    d = np.sqrt(np.maximum(u[:, None, None] ** 2 + q[:, None] ** 2 + 2 * u[:, None, None] * q[:, None] * np.cos(ph), 0))
    a = np.interp(d, X.UU, tab); far = d > X.UU[-1]
    return (np.where(far, X.geometric(np.maximum(d, 1e-6)), a).mean(axis=2) * g).sum(axis=1)


def checks():
    out = {"magnitude": {"mine": ab_magnitude(), "gemini": 22.9}, "electrons": {"mine_at_22.9": electrons(22.9), "gemini": 5190.0}}
    a = finite(list(np.linspace(10, 14, 9)), 3.0, np.array([0.0]))[0]             # large disc : close to the geometric value, fringes washed out
    out["large_disc_geometric"] = {"value": float(a), "expected": math.sqrt(1 + 4 / 9)}
    M, s, h = 1e21, X.X["source_star"], X.X["halo"]
    out["printed_formula_equals_round_43"] = {"printed": printed_formula(M, s["distance_kpc"], s["l"], s["b"], h, 1.0, 1e-3) * X.YR, "round_43": X.flashes(M, s["distance_kpc"], s["l"], s["b"], h, 1.0)[0]}
    out["pass_is_a_cube"] = {"value": 0.841345**3, "article": N["pass"]}
    return out


def main():
    c = S["counts"]
    out = {"nicer": nicer(), "subdwarfs": {"magnitude": ab_magnitude(), "electrons_star": electrons(ab_magnitude()), "electrons_background": (electrons(S["sky"]) + electrons(S["cloud"])) * S["aperture_arcsec2"],
           "expected_number_in_cloud": c["local_density_pc3"] / c["local_stellar_msun_pc3"] * c["cloud_stellar_msun"], "masses": {}, "controls": {}}}
    for M in S["masses_g"]:
        out["subdwarfs"]["masses"][f"{M:g}"] = events(M)
    for name, k in (("noise_floor_1_percent", {"floor": 0.01}), ("noise_floor_3_percent", {"floor": 0.03}), ("threshold_5_sigma", {"sigma": 5.0}), ("stars_1000", {"stars": 1000}), ("einasto_halo", {"halo": X.X["einasto"]})):
        out["subdwarfs"]["controls"][name] = {f"{M:g}": events(M, **k)["events"] for M in S["masses_g"]}
    return out


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour44_nicer_sdb_checks_v94.json" if ck else "tour44_nicer_sdb_v94.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
