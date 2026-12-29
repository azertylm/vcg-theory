#!/usr/bin/env python3
"""Note V90, tour 40, volets E et F : trous noirs nés de bulles du Big Bang, et reliques de Planck.

    python scripts/107_tour40_bulles_reliques_v90.py checks
    python scripts/107_tour40_bulles_reliques_v90.py            # environ 3 min
Sorties : results/tour40_bulles_checks_v90.json et results/tour40_bulles_v90.json

E. Ancienne méthode (Gouttenoire et Volansky 2023) : une zone d'un horizon où aucune bulle ne naît avant t_i garde son énergie de vide pendant
   que le reste se dilue ; trou noir si l'excès de densité atteint 0,45. ATTENTION : Franciolini, Gouttenoire et Jinno (PRL 2026) trouvent que ce
   compte surestime beaucoup le nombre de trous noirs.
F. Trous noirs de masse M_i qui s'évaporent dans un Univers de rayonnement, reste d'une masse de Planck.
"""
import importlib.util
import json
import math
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour40_bulles_v90.json")
OUT_C = os.path.join(BASE, "results", "tour40_bulles_checks_v90.json")
_s = importlib.util.spec_from_file_location("t103", os.path.join(BASE, "scripts", "103_tour39_trous_noirs_v89.py"))
B = importlib.util.module_from_spec(_s)
_s.loader.exec_module(B)
import yaml  # noqa: E402
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    Q = yaml.safe_load(fh)["round40"]
U, R = Q["bubbles"], Q["relics"]
GEV_KG, SEC = 1.78266192e-27, 6.582119569e-25                                # 1 GeV in kg ; hbar in GeV s
MPL = math.sqrt(B.HBAR * B.C / B.G)                                          # Planck mass, kg


# --- E : delayed regions ----------------------------------------------------------------------------------------------------------------------

def history(alpha, bh, ti=None, n=6000, before=None):
    """Densities against time, unit = Hubble rate from vacuum energy alone. Gamma = H_n^4 exp(beta (t - t_n)), alpha = vacuum / radiation at t_n.
    ti : no bubble before that time."""
    Hn = math.sqrt(1 + 1 / alpha)
    beta = bh * Hn
    t0 = max(-(before or 12.0) / beta, -0.97 * math.asinh(math.sqrt(alpha)) / 2)     # a = 0 at -asinh(sqrt(alpha)) / 2 : stay after it
    t = np.linspace(t0, 14 / beta + 6.0 / Hn, n)
    dt = t[1] - t[0]
    a = np.empty(n)
    rr = np.empty(n)
    eta = np.empty(n)
    F = np.ones(n)
    # start : exact solution backwards with vacuum + radiation, a = 1 at t_n
    back = solve_ivp(lambda x, y: [y[0] * math.sqrt(1 + (1 / alpha) / y[0] ** 4)], (0, t0), [1.0], rtol=1e-10, atol=1e-14)
    a[0], eta[0] = back.y[0, -1], 0.0
    rr[0] = (1 / alpha) / a[0] ** 4
    G = np.where(t >= (ti if ti is not None else -1e9), Hn**4 * np.exp(beta * t), 0.0)
    # I(t) = 4 pi / 3 int Gamma a^3 (eta - eta')^3 dt' : expanded in powers of eta, four running sums
    s = np.zeros(4)
    for i in range(1, n):
        f0, H0 = F[i - 1], math.sqrt(max(F[i - 1] + rr[i - 1], 1e-300))
        a[i] = a[i - 1] * math.exp(H0 * dt)
        eta[i] = eta[i - 1] + dt * 0.5 * (1 / a[i - 1] + 1 / a[i])
        w = 0.5 * dt * np.array([G[i - 1] * a[i - 1] ** 3 * eta[i - 1] ** k + G[i] * a[i] ** 3 * eta[i] ** k for k in range(4)])
        s += w
        e = eta[i]
        x = 4 * math.pi / 3 * (e**3 * s[0] - 3 * e * e * s[1] + 3 * e * s[2] - s[3])
        F[i] = math.exp(-min(max(x, 0), 700))
        rr[i] = rr[i - 1] * (a[i - 1] / a[i]) ** 4 + (f0 - F[i]) * (0.5 * (1 + (a[i - 1] / a[i]) ** 4))
    return {"t": t, "a": a, "rho": F + rr, "F": F, "G": G, "Hn": Hn, "beta": beta, "eta": eta}


def share(alpha, bh, dc=None, same="time"):
    """ln of the probability that one horizon volume is late enough to reach the threshold, and the delay needed.
    same = "time" : densities compared at the same time (old method) ; "size" : at the same expansion factor. The gap shows the ambiguity."""
    dc = dc or U["threshold"]
    b = history(alpha, bh)

    def excess(ti):
        x = history(alpha, bh, ti)
        return x, x["rho"] / (b["rho"] if same == "time" else np.interp(np.log(x["a"]), np.log(b["a"]), b["rho"])) - 1
    lo, hi = 0.0, 12 / b["beta"]
    if excess(hi)[1].max() < dc:
        return None
    for _ in range(26):
        c = 0.5 * (lo + hi)
        lo, hi = (lo, c) if excess(c)[1].max() >= dc else (c, hi)
    x, d = excess(hi)
    i = int(np.argmax(d >= 0.999 * dc))                                      # first moment at the threshold
    rh = 1 / (x["a"][i] * math.sqrt(x["rho"][i]))                            # horizon then, plus what a bubble can cross : past light cone (their eq. 13)
    vol = 4 * math.pi / 3 * (rh + np.maximum(x["eta"][i] - x["eta"], 0)) ** 3
    k = x["t"] <= hi
    ex = np.trapezoid(b["G"][k] * b["a"][k] ** 3 * vol[k], b["t"][k])
    return -float(ex), hi * b["Hn"], float(np.sqrt(x["rho"][i]))


def published_fit(bh, dc):
    """ln P of Gouttenoire and Volansky 2023, eq. 15, strong transitions."""
    return -1.024 * bh**0.6921 * (1 + dc) ** (0.8831 * bh)


def needed(alpha, target, same="time"):
    lo, hi = 2.0, 16.0
    f = lambda b: (share(alpha, b, same=same) or (-1e9,))[0]                 # noqa: E731
    while f(lo) < math.log(target) and lo < 6:
        lo += 0.5
    if f(lo) < math.log(target):
        return None
    for _ in range(16):
        c = 0.5 * (lo + hi)
        lo, hi = (c, hi) if f(c) > math.log(target) else (lo, c)
    return 0.5 * (lo + hi)


def waves(alpha, bh, T):
    """Spectra today (h^2 Omega) : sound waves (Caprini et al. 2016, with the finite lifetime) and bubble walls (Huber and Konstandin 2008)."""
    g, f = 106.75, np.geomspace(1e-5, 10, 4000)
    c = (100 / g) ** (1 / 3)
    ks = alpha / (0.73 + 0.083 * math.sqrt(alpha) + alpha)                   # fast walls
    K = ks * alpha / (1 + alpha)
    HR = (8 * math.pi) ** (1 / 3) / bh
    life = min(1.0, HR / math.sqrt(0.75 * K))
    fs = 1.9e-5 * bh * (T / 100) * (g / 100) ** (1 / 6)
    x = f / fs
    sw = 2.65e-6 / bh * K**2 * c * x**3 * (7 / (4 + 3 * x * x)) ** 3.5 * life
    fb = 1.65e-5 * 0.62 / 2.7 * bh * (T / 100) * (g / 100) ** (1 / 6)
    x = f / fb
    bw = 1.67e-5 / bh**2 * (alpha / (1 + alpha)) ** 2 * c * 0.11 / 1.42 * 3.8 * x**2.8 / (1 + 2.8 * x**3.8)
    fh = 2.6e-8 * T * (g / 100) ** (1 / 6)                                    # horizon size at that time : steeper slope below
    bw = np.where(f < fh, bw * (f / fh) ** 0.2, bw)
    ok = f < 0.5                                                             # band of LISA
    snr = lambda y: float(math.sqrt(B.B["lisa"]["years"] * B.YR * np.trapezoid((y[ok] / B.lisa(f[ok])) ** 2, f[ok])))    # noqa: E731
    return {"sound": {"peak_hz": fs, "omega_h2": float(sw.max()), "snr_lisa": snr(sw), "lifetime_factor": life}, "bubbles": {"peak_hz": fb, "omega_h2": float(bw.max()), "snr_lisa": snr(bw)}}


def bubbles():
    b = B.birth(U["mass_g"])
    o = {"mass_g": U["mass_g"], "temperature_gev": b["temperature_gev"], "energy_share": b["energy_share"], "horizon_frequency_hz": b["frequency_hz"], "alpha": {}}
    for al in U["alphas"]:
        x = needed(al, b["energy_share"])
        if x is None:
            o["alpha"][str(al)] = None
            continue
        s1, s2 = share(al, x * 0.9), share(al, x * 1.1)
        same = share(al, x, same="size")
        o["alpha"][str(al)] = {"beta_over_h": x, "duration_in_hubble_times": 1 / x, "beta_over_h_compared_at_same_size": needed(al, b["energy_share"], "size"), "dark_matter_times_if_10_percent_slower": math.exp(min(s1[0] - math.log(b["energy_share"]), 700)), "dark_matter_times_if_10_percent_faster": math.exp(s2[0] - math.log(b["energy_share"])) if s2 else 0.0, "ln_share_change_if_compared_at_same_size": (same[0] - math.log(b["energy_share"])) if same else None, **waves(al, x, b["temperature_gev"])}
    return o


# --- F : Planck relics -----------------------------------------------------------------------------------------------------------------------

SM = [(172.7, 12, 1), (125.2, 1, 0), (91.19, 3, 0), (80.38, 6, 0), (4.18, 12, 1), (1.777, 4, 1), (1.27, 12, 1), (0.1057, 4, 1), (0.093, 12, 1), (0.0, 24, 1), (0.0, 4, 1), (0.0, 6, 1), (0.0, 16, 0), (0.0, 2, 0)]


def _gtab():
    """Ideal gas of the Standard Model above the QCD scale : g for the energy and for the entropy."""
    x, w = np.polynomial.laguerre.laggauss(48)
    T = np.geomspace(0.5, 1e6, 260)
    g = np.zeros((2, len(T)))
    for m, d, f in SM:
        for i, t in enumerate(T):
            z = m / t
            E = np.sqrt(x * x + z * z)
            n = np.exp(x) / (np.exp(np.minimum(E, 700)) + (1 if f else -1))
            r = d / (2 * math.pi**2) * np.sum(w * n * x * x * E)
            p = d / (6 * math.pi**2) * np.sum(w * n * x**4 / E)
            g[0, i] += r * 30 / math.pi**2
            g[1, i] += (r + p) * 45 / (2 * math.pi**2)
    return np.log(T), g


_GT = _gtab()


def gstar(T, k=0):
    return float(np.interp(math.log(T), _GT[0], _GT[1][k]))


def temperature(rho):
    """Temperature (GeV) of radiation of density rho (GeV^4)."""
    T = (rho * 30 / math.pi**2 / 100) ** 0.25
    for _ in range(12):
        T = (rho * 30 / math.pi**2 / gstar(max(T, 0.6))) ** 0.25
    return T


def relic(Mi_g, beta, pagef=None):
    """Relic density over entropy today (GeV) for holes of mass Mi_g holding the share beta of the energy at birth."""
    k = pagef or R["page_total"]
    G4 = 1 / 1.220890e19**2                                                  # G in GeV^-2
    M0 = Mi_g * 1e-3 / GEV_KG
    H0 = B.B["collapse_share"] / (2 * G4 * M0)                               # M_i = gamma / (2 G H)
    rho0 = 3 * H0 * H0 / (8 * math.pi * G4)
    c = k / G4**2                                                            # dM/dt = -c / M^2 (GeV)
    tev = M0**3 / (3 * c)
    # variables against ln t : ln a, r = rho_r a^4 / rho0, holes' mass share follows M(t)
    n0 = beta / M0                                                           # number x rho0, per comoving volume

    def f(x, y):
        t = math.exp(x)
        M = M0 * max(1 - t / tev, 0.0) ** (1 / 3)
        a = math.exp(y[0])
        rho = rho0 * (n0 * M / a**3 + y[1] / a**4)
        H = math.sqrt(8 * math.pi * G4 / 3 * rho)
        return [t * H, t * n0 * (c / max(M, 1e-3 * M0) ** 2) * a if t < tev else 0.0]
    t0 = 1 / (2 * H0)
    e = 1e-9
    q1 = solve_ivp(f, (math.log(t0), math.log(tev * (1 - e))), [0.0, 1 - beta], method="LSODA", rtol=1e-9, atol=1e-13)
    lna, r = q1.y[0, -1], q1.y[1, -1]
    r += n0 * M0 * e ** (1 / 3) * math.exp(lna)                              # the last bit of mass, released at once
    a = math.exp(lna)
    T = temperature(rho0 * r / a**4)
    s = 2 * math.pi**2 / 45 * gstar(T, 1) * T**3
    mpl = 1.220890e19
    dom = float(np.max(n0 * M0 * np.maximum(1 - np.exp(q1.t) / tev, 0) ** (1 / 3) * np.exp(q1.y[0]) / q1.y[1]))
    return {"y": rho0 * n0 * mpl / a**3 / s, "temperature_after_gev": T, "largest_holes_over_radiation": dom, "evaporation_s": tev * SEC}


def relics():
    tgt = R["dm_over_entropy_gev"]
    top = brentq(lambda x: math.log(relic(math.exp(x), 0.05)["y"] / tgt), math.log(1e5), math.log(1e7), xtol=1e-4)
    Mm = math.exp(top)
    o = {"largest_starting_mass_g": Mm, "after_evaporation": relic(Mm, 0.05), "g_star_there": gstar(relic(Mm, 0.05)["temperature_after_gev"])}
    lim = R["gravitational_wave_limit"]
    o["window"] = []
    for M in np.geomspace(R["inflation_min_g"], Mm * 0.98, 9):
        g = lambda x, M=M: math.log(relic(M, math.exp(x))["y"] / tgt)        # noqa: E731
        be = math.exp(brentq(g, math.log(1e-24), math.log(0.05), xtol=1e-3))
        gw = lim["beta"] * (M / lim["at_g"]) ** lim["power"]
        o["window"].append({"mass_g": float(M), "share_for_all_dark_matter": be, "gravitational_wave_limit": gw, "gemini_limit": 1e-4 * M**-0.7083333, "allowed": bool(be < gw), "holes_over_radiation": relic(M, be)["largest_holes_over_radiation"], "rate_of_change_with_share": (math.log(relic(M, be * 1.01)["y"]) - math.log(relic(M, be * 0.99)["y"])) / (math.log(1.01) - math.log(0.99))})
    n = Q["local_halo"]["density_gev_cm3"] / 1.220890e19                       # relics per cm^3
    fl = n * 3.0e7 / (4 * math.pi) * 1e4 * B.YR
    o["neighbours"] = {"per_km3": n * 1e15, "flux_per_m2_yr_sr": fl, "crossings_of_a_person_per_year": n * 3.0e7 * 1.0e4 * B.YR}
    o["all_allowed"] = all(x["allowed"] for x in o["window"])
    return o


def checks():
    o = {"script": "scripts/107_tour40_bulles_reliques_v90.py"}
    h = history(1e4, 7.0)
    # vacuum only and constant H : F = exp(-I) with the known integral 8 pi / ((b+1)(b+2)(b+3) b) e^{b t}, b = beta / H
    i = int(np.argmin(abs(h["F"] - 0.99)))
    b = 7.0
    o["false_vacuum_share"] = {"value": float(-math.log(h["F"][i])), "expected": 8 * math.pi / (b * (b + 1) * (b + 2) * (b + 3)) * math.exp(b * h["t"][i])}
    o["old_method_against_published_fit"] = [{"beta_over_h": x, "ln_share": share(1e3, x)[0], "published": published_fit(x, U["threshold"])} for x in (4.0, 5.0, 6.0, 7.0, 8.0)]
    j = -1
    o["energy_after"] = {"radiation_only_slope": float(np.log(h["rho"][j] / h["rho"][-400]) / np.log(h["a"][j] / h["a"][-400])), "expected": -4.0}
    o["g_star"] = {"1e4_gev": gstar(1e4), "expected": 106.75, "10_gev": gstar(10.0), "expected_10_gev": 86.25}
    r = relic(1e3, 1e-12)
    M0 = 1.0 / GEV_KG
    t = (1.220890e19 ** -2) ** 2 * M0**3 / (3 * R["page_total"]) * SEC
    o["evaporation_time_1_kg_s"] = {"value": r["evaporation_s"], "expected": t}
    G4 = 1.220890e19 ** -2
    H0 = B.B["collapse_share"] / (2 * G4 * M0)
    T0 = temperature(3 * H0 * H0 / (8 * math.pi * G4))
    y = 1e-12 * (math.pi**2 / 30 * gstar(T0) * T0**4) / (2 * math.pi**2 / 45 * gstar(T0, 1) * T0**3) * 1.220890e19 / M0
    o["few_holes_entropy_kept"] = {"value": r["y"], "expected": y}
    return o


def main():
    return {"script": "scripts/107_tour40_bulles_reliques_v90.py", "bubbles": bubbles(), "relics": relics()}


if __name__ == "__main__":
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res, indent=1))
