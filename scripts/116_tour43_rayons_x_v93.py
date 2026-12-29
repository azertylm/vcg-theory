#!/usr/bin/env python3
"""Round 43 (note V93), parts C and D: X-ray flashes of SMC X-1 and flashes of white dwarfs, if small black holes are all the dark matter.

Usage: python3 scripts/116_tour43_rayons_x_v93.py checks | python3 scripts/116_tour43_rayons_x_v93.py   (about 2 min)
Magnification with wave optics (exact point-lens amplitude) and finite source size.
"""
import functools, json, math, os, sys
import mpmath as mp
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round43"]
X, W = D["xray"], D["white_dwarfs"]
G, C, KPC, GEV, YR, MSUN = 6.6743e-8, 2.99792458e10, 3.0856776e21, 1.78266e-24, 3.15576e7, 1.98841e33
UU = np.concatenate([np.linspace(0, 3, 121), np.linspace(3.1, 8, 50)])


def geometric(u):
    u = np.maximum(u, 1e-9)
    return (u * u + 2) / (u * np.sqrt(u * u + 4))


@functools.lru_cache(maxsize=None)
def wave_table(lw):
    """point-source magnification on UU for w = exp(lw)"""
    w = math.exp(lw)
    if w > 60:                                                               # fringes unresolved in a broad band
        return np.minimum(geometric(UU), math.pi * w)
    pre = math.pi * w / (1 - math.exp(-math.pi * w))
    return np.array([float(pre * abs(mp.hyp1f1(0.5j * w, 1, 0.5j * w * u * u))**2) for u in UU])


def magnification(w, rho, u):
    """band- and disc-averaged magnification at impact u ; w: list of wave parameters over the band ; rho: source radius / Einstein radius"""
    tab = np.mean([wave_table(round(math.log(x), 2)) for x in np.atleast_1d(w)], axis=0)
    if rho < 0.02:
        return np.interp(u, UU, tab)
    r = rho * np.sqrt((np.arange(12) + 0.5) / 12); ph = (np.arange(16) + 0.5) * np.pi / 16
    d = np.sqrt(np.asarray(u)[..., None, None]**2 + r[:, None]**2 + 2 * np.asarray(u)[..., None, None] * r[:, None] * np.cos(ph))
    return np.interp(d, UU, tab).mean(axis=(-1, -2))


def wave_parameter(M, lam_cm):
    return 8 * math.pi * G * M / (C * C * lam_cm)


def galactic_radius(s, l, b, sun):
    l, b = math.radians(l), math.radians(b)
    return np.sqrt(sun**2 + s**2 - 2 * s * sun * math.cos(b) * math.cos(l))


def nfw(s, l, b, h):
    r = galactic_radius(s, l, b, h["sun_kpc"]); f = lambda q: 1 / (q / h["scale_kpc"] * (1 + q / h["scale_kpc"])**2)
    return h["rho_sun_gev"] * GEV * f(r) / f(h["sun_kpc"])


def einasto(s, l, b, h):
    r = galactic_radius(s, l, b, h["sun_kpc"]); f = lambda q: np.exp(-(q / h["scale_kpc"])**h["alpha"])
    return h["rho_sun_gev"] * GEV * f(r) / f(h["sun_kpc"])


def sight(DS, l, b, halo, n=400):
    x = (np.arange(n) + 0.5) / n
    return x, (einasto if "alpha" in halo else nfw)(x * DS, l, b, halo)


def einstein(M, x, DS):
    return np.sqrt(4 * G * M / C**2 * DS * KPC * x * (1 - x))


def depth(DS, l, b, halo):
    x, rho = sight(DS, l, b, halo)
    return float(np.sum(rho * 4 * math.pi * G / C**2 * (DS * KPC)**2 * x * (1 - x)) / len(x))


def flashes(M, DS, l, b, halo, uT=1.0, tmin=None):
    """events per year for one star, and the median Einstein time weighted by the rate"""
    x, rho = sight(DS, l, b, halo); rE = einstein(M, x, DS); v0 = halo["v0_km_s"] * 1e5
    ut = uT(x, rE) if callable(uT) else np.full_like(x, uT)
    dG = 2 * DS * KPC * rho / M * rE * ut / len(x) * (math.sqrt(math.pi) / 2 * v0)
    rng = np.random.default_rng(4); i = rng.choice(len(x), 200000, p=dG / dG.sum())
    v = v0 * np.sqrt(rng.gamma(1.5, 1.0, 200000))                             # v^2 exp(-v^2/v0^2) : speed weighted by the rate
    t = rE[i] / v
    share = 1.0 if tmin is None else float(np.mean(2 * ut[i] * np.sqrt(rng.uniform(0, 1, 200000)) * t > tmin))
    return float(dG.sum() * YR * share), float(np.median(t))


def threshold(A, w, rho):
    """largest impact parameter where the averaged magnification still reaches A"""
    u = np.linspace(0, 3, 301); a = magnification(w, rho, u); ok = np.where(a >= A)[0]
    return float(u[ok[-1]]) if len(ok) else 0.0


def band(M, n=120):
    """energies evenly spread in logarithm. The first run used 9 energies: too few, the fringes did not average out below 1e22 g."""
    E = np.geomspace(*X["energy_kev"], n)
    return [wave_parameter(M, 1.2398e-7 / e) for e in E]


def checks():
    out = {}
    out["geometric_at_1"] = {"value": float(geometric(1.0)), "expected": 3 / math.sqrt(5)}
    w = 3.0; out["wave_peak"] = {"value": float(wave_table(round(math.log(w), 2))[0]), "expected": math.pi * w / (1 - math.exp(-math.pi * w))}
    a = np.mean([wave_table(round(math.log(z), 2)) for z in np.geomspace(30, 58, 40)], axis=0); k = (UU > 0.5) & (UU < 1.5)
    out["wave_to_geometric"] = float(np.max(np.abs(a[k] / geometric(UU[k]) - 1)))
    out["wave_parameter_1_gram_scale"] = {"value": 1 / wave_parameter(1.0, 1.24e-8), "expected": 6.6e18}
    s, P = X["source_star"], X["published"]
    e = X["einasto"]
    out["optical_depth"] = {"mine_official": depth(P["optical_depth_distance_kpc"], s["l"], s["b"], X["halo"]), "mine_einasto": depth(P["optical_depth_distance_kpc"], s["l"], s["b"], e), "published": P["optical_depth"]}
    uT = 0.4268                                                              # geometric impact for a magnification of 2.5
    out["impact_for_2.5"] = {"value": float(np.interp(-2.5, -geometric(np.linspace(0.1, 2, 4000)), np.linspace(0.1, 2, 4000))), "used": uT}
    lim = {}
    for name, M, days in (("60_days", P["nicer_60_days_mass_msun"] * MSUN, 60.0), ("1.74_days", 5e-14 * MSUN, P["nicer_days"])):
        r, t = flashes(M, s["distance_kpc"], s["l"], s["b"], e, uT, 0.3)
        lim[name] = {"events_for_f1": r * days / 365.25 * P["nicer_pass"], "my_limit_90": 2.303 / (r * days / 365.25 * P["nicer_pass"]), "published": P["nicer_60_days_limit"] if name == "60_days" else P["nicer_limit"]}
    out["nicer"] = lim
    M = 1e21; r, t = flashes(M, 60.0, s["l"], s["b"], X["halo"]); tau = depth(60.0, s["l"], s["b"], X["halo"])
    x, rho = sight(60.0, s["l"], s["b"], X["halo"]); mean_t = tau / (r / YR) * 2 / math.pi
    out["rate_equals_2_tau_over_pi_t"] = {"mean_time_implied_s": mean_t, "median_time_s": t}
    return out


def white_dwarfs():
    out = {}
    lsun = 10 ** (-0.4 * (W["surface_brightness_v"] - W["distance_modulus"] - 4.83)) * 3600                # Lsun(V) per arcmin2
    wds = {k: W["birth_rate_per_lsun_per_year"] * lsun * W["bolometric_factor"] * c["cooling_years"] for k, c in W["classes"].items()}
    out["white_dwarfs_per_arcmin2"] = wds; out["luminosity_per_arcmin2"] = lsun
    dt = W["cadence_s"]; v = math.sqrt(math.pi) / 2 * X["halo"]["v0_km_s"] * 1e5
    for tn, T in W["telescopes"].items():
        out[tn] = {}
        ph = lambda mag: 10 ** (-0.4 * (mag + 48.6)) / 6.62607e-27 * T["width"] / T["wavelength"] * T["area"] * 1e4 * T["efficiency"]        # electrons per second
        noise2 = ph(T["sky"]) * T["aperture"] * dt + T["read"]**2
        for M in W["masses_g"]:
            w = wave_parameter(M, T["wavelength"] * 1e-4)
            x, rho = sight(W["distance_kpc"], W["l"], W["b"], X["halo"], 40); rE = einstein(M, x, W["distance_kpc"])
            row = {"wave_parameter": w}
            rate, best = 0.0, 0.0
            for cn, c in W["classes"].items():
                F = ph(c["absolute_mag"] + W["distance_modulus"]) * dt
                ud = np.zeros(len(x))
                for i in range(len(x)):
                    r = W["radius_km"] * 1e5 * x[i] / rE[i]; tE = rE[i] / v
                    tt = np.arange(-6 * tE, 6 * tE + dt, dt)
                    for u0 in np.linspace(0, 1.5, 16):
                        A = magnification([w], r, np.sqrt(u0**2 + (tt / tE)**2))
                        s = math.sqrt(float(np.sum((F * (A - 1))**2 / (F * np.maximum(A, 0) + noise2))))
                        if u0 == 0:
                            best = max(best, s)
                        if s >= W["snr"]:
                            ud[i] = u0 + 0.05
                g = float(np.sum(2 * W["distance_kpc"] * KPC * rho / M * rE * ud / len(x) * v)) * YR
                n = wds[cn] * T["field"] - (wds["hot"] * T["field"] if cn == "warm" else 0)
                row[cn] = {"electrons_per_frame": F, "stars_in_field": n, "events_per_star_per_year": g}
                rate += g * n
            row.update(noise_per_frame=math.sqrt(noise2), best_signal_to_noise=best, events_per_day=rate / 365.25, days_for_3_events=(3 / (rate / 365.25)) if rate > 0 else None)
            row["feasible"] = bool(best > W["snr"] and rate > 0 and row["days_for_3_events"] < W["max_days"])
            out[tn][f"{M:.0e}"] = row
    return out


def main():
    s, H = X["source_star"], X["halo"]
    out = {"optical_depth": depth(s["distance_kpc"], s["l"], s["b"], H), "smc_x1": {}}
    T = sum(X["archive_days"].values())
    for M in X["masses_g"]:
        w = band(M); uT = lambda x, rE: np.interp(np.log(rE), *_ut(M, w, rE))
        g, t = flashes(M, s["distance_kpc"], s["l"], s["b"], H, uT)
        e, te = flashes(M, s["distance_kpc"], s["l"], s["b"], X["einasto"], uT)
        out["smc_x1"][f"{M:.0e}"] = {"events_per_year": g, "median_time_s": t, "events_per_year_einasto": e, "events_in_archives": g * T / 365.25, "years_for_3_events": X["needed_events"] / g, "impact_threshold": threshold(X["threshold"], w, 0.0)}
    out["archives_exclude"] = [m for m, v in out["smc_x1"].items() if v["events_in_archives"] >= X["needed_events"]]
    out["white_dwarfs"] = white_dwarfs()
    return out


def _ut(M, w, rE):
    g = np.geomspace(rE.min() * 0.99, rE.max() * 1.01, 8); xs = X["source_star"]["radius_km"] * 1e5 * 0.5 / g
    return np.log(g), np.array([threshold(X["threshold"], w, r) for r in xs])


if __name__ == "__main__":
    ck = len(sys.argv) > 1 and sys.argv[1] == "checks"
    res = checks() if ck else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour43_rayons_x_checks_v93.json" if ck else "tour43_rayons_x_v93.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))
