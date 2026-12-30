#!/usr/bin/env python3
"""Note V98, tour 48, volets A et C : la preuve d'impossibilité de Gemini face à un escalier, et le puits des grandes structures.

    python scripts/131_tour48_escalier_v98.py checks    # cas connus, sans galaxie
    python scripts/131_tour48_escalier_v98.py           # environ 5 min
Sorties : results/tour48_controles_v98.json et results/tour48_escalier_v98.json

Unités du script 129 : Mpc, km/s, Msun ; s = Q - 1 ; f = dK/dQ, proportionnel à la densité de poussière.
"""
import importlib.util
import json
import math
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour48_escalier_v98.json")
OUT_C = os.path.join(BASE, "results", "tour48_controles_v98.json")
_s = importlib.util.spec_from_file_location("t129", os.path.join(BASE, "scripts", "129_tour47_un_champ_v97.py"))
M = importlib.util.module_from_spec(_s)
sys.modules["t129"] = M
_s.loader.exec_module(M)
P = M.LIT["round48"]
ST, CR = P["stairs"], P["stairs_criteria"]
GE = M.P["external_field"]["value"] * M.P["external_field"]["unit_si"] * M.MPC_M / 1e6


# --- staircase ---------------------------------------------------------------------------------------------------------------------------------

def edges(x, z_top):
    """Densities (over today's mean) of the steps: X^(j + 1/2), up to the first one above (1 + z_top)^3."""
    out = [math.sqrt(x)]
    while out[-1] < (1 + z_top) ** 3:
        out.append(out[-1] * x)
    return out


def stairs(x, d, w, z_top=ST["z_top"], n=200001):
    e = edges(x, z_top)
    p = 4 / w

    def s(f):
        y = np.log(f / M.I0)
        v = ST["base"] * np.exp(y / 3)
        for q in e:
            v = v + d / (1 + np.exp(np.clip(-p * (y - math.log(q)), -700, 700)))
        return v
    return M.Table(s, n=n)


# --- growth on a grid that follows the steps ----------------------------------------------------------------------------------------------------

def set_grid(w=None, z_fine=2.5):
    """Uniform grid of the script 129, refined below z_fine when the steps are narrow (6 half steps per step width)."""
    a0, fine = math.log(M.GR["a_start"]), -math.log(1 + z_fine)
    n1 = 1300
    dx = 0.0032 if w is None else min(0.0032, w / 3 / 6)
    n2 = int(math.ceil(-fine / (2 * dx)))
    full = np.r_[np.linspace(a0, fine, n1 + 1), np.linspace(fine, 0, n2 + 1)[1:]]
    half = np.empty(2 * len(full) - 1)
    half[::2], half[1::2] = full, 0.5 * (full[1:] + full[:-1])
    M.LNA, M.AA, M.N_A = half, np.exp(half), len(full) - 1
    M.cdm_growth.cache_clear()


def grow(kf, ks, regime="cosmic"):
    """Same two-fluid equations as script 129, with a variable step. Returns the total matter contrast today and its history."""
    f, rd, e2, dlnh = M.background(kf)
    od, ob = rd * M.CL**2 / (3 * M.H0**2) / e2, M.OB / M.AA**3 / e2
    ks = np.atleast_1d(np.asarray(ks, float))
    if kf is None:
        r = np.zeros((len(ks), len(M.AA)))
    else:
        jy = {"mond": np.ones(len(M.AA)), "newton": np.zeros(len(M.AA))}.get(regime)
        if jy is None:
            jy = 1 - M.mu2d(M.g_rms(M.AA, cdm()) / M.A0_SI)
        r = np.minimum(np.array([M.pressure_ratio(kf, k, jy) for k in ks]), 1e4)
    free = (M.AA >= M.GR["a_drag"]).astype(float)

    def rhs(i, y):
        dd, vd, db, vb = y
        sb = ob[i] * db
        fr = 2 + dlnh[i]
        return np.array([vd, -fr * vd + 1.5 * (od[i] * dd * (1 - r[:, i]) + sb), vb * free[i], (-fr * vb + 1.5 * (od[i] * dd + sb)) * free[i]])

    y = np.zeros((4, len(ks)))
    y[0], y[1] = 1.0, 0.3
    keep = np.empty((M.N_A, len(ks)))
    for n in range(M.N_A):
        i = 2 * n
        h = M.LNA[i + 2] - M.LNA[i]
        k1 = rhs(i, y)
        k2 = rhs(i + 1, y + h / 2 * k1)
        k3 = rhs(i + 1, y + h / 2 * k2)
        k4 = rhs(i + 2, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        keep[n] = (M.OD * y[0] + M.OB * y[2]) / M.OM
    return keep


_CDM = {}


def cdm():
    key = (len(M.LNA), M.LNA[-2])
    if key not in _CDM:
        d = grow(None, [1.0])[:, 0]
        _CDM[key] = (np.interp(M.LNA, M.LNA[2::2], d / d[-1]), d[-1])
    return _CDM[key][0]


def transfer(kf, ks, regime="cosmic"):
    cdm()
    return np.abs(grow(kf, ks, regime)[-1]) / _CDM[(len(M.LNA), M.LNA[-2])][1]


# --- atmosphere at redshift z -----------------------------------------------------------------------------------------------------------------------

def settle(kf, z, r, gb, supply, gext, n_bis=44):
    """Script 129's atmosphere, joined to the mean density of redshift z ; mass counted in excess of that density."""
    fb = M.I0 * (1 + z) ** 3
    s0 = float(kf.s(fb))
    c0 = M.CL**2 / (8 * math.pi * M.G)
    gne = gext * M.mu2d(gext / M.A0)
    n, nr = r.shape
    top = min(kf.wall, s0 + 1e-2)

    def rho(si, live):
        return np.where(live, c0 * np.maximum(kf.f(np.minimum(si, kf.wall * (1 - 1e-12))) - fb, 0), 0)

    def field(ri, gbi, mi):
        gn = gbi + M.G * mi / ri**2
        return gn * M.nu(np.sqrt(gn**2 + gne**2) / M.A0)

    def run(sc):
        s, alive = np.array(sc, float), np.ones(n, bool)
        ms = np.zeros((n, nr))
        m = 4 / 3 * math.pi * r[:, 0] ** 3 * rho(s, alive)
        ms[:, 0] = m
        for j in range(nr - 1):
            dr = r[:, j + 1] - r[:, j]
            rm = np.sqrt(r[:, j] * r[:, j + 1])
            sm = s - field(r[:, j], gb[:, j], m) / M.CL**2 * (rm - r[:, j])
            mm = m + 4 / 3 * math.pi * (rm**3 - r[:, j] ** 3) * rho(0.5 * (s + sm), alive)
            sn = s - field(rm, np.sqrt(gb[:, j] * gb[:, j + 1]), mm) / M.CL**2 * dr
            m = m + 4 / 3 * math.pi * (r[:, j + 1] ** 3 - r[:, j] ** 3) * rho(sm, alive)
            s = sn
            alive &= s > s0
            ms[:, j + 1] = m
        return ms, ~alive

    lo, hi = np.full(n, s0), np.full(n, top)
    for _ in range(n_bis):
        mid = np.where(lo - s0 > 0, np.sqrt((lo - s0) * (hi - s0)), (hi - s0) * 1e-6) + s0
        ms, edge = run(mid)
        ok = edge & (ms[:, -1] <= supply)
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    ms, _ = run(lo)
    return {"m": ms, "wall": (top - lo) < 1e-6 * (top - s0), "full": ms[:, -1] > 0.98 * supply}


def grid_z(z):
    """The 175 galaxies of script 129 on radii out to 5 r200 / (1 + z)."""
    o = M.objects()["galaxies"]
    r = np.array([np.geomspace(x[0], x[-1] / (1 + z), len(x)) for x in o["r"]])
    gb = np.exp(np.array([np.interp(np.log(a), np.log(b), np.log(c)) for a, b, c in zip(r, o["r"], o["gb"])]))
    return o, r, gb


def galaxies(kf, z):
    o, r, gb = grid_z(z)
    q = settle(kf, z, r, gb, o["supply"], GE)
    b, d = M.at(r, gb, o["rtest"]), M.at(r, q["m"], o["rtest"])
    gn = b + M.G * d / o["rtest"] ** 2
    eff = gn * M.nu(gn / M.A0) / (b * M.nu(b / M.A0)) - 1
    return float(np.mean((eff <= CR["effect"]) & ~q["wall"]))


def far(kf, z):
    """Median velocity ratio at 400 kpc, dust in excess of the mean plus baryons, over baryons alone."""
    o, r, gb = grid_z(z)
    m = np.array([CR["mstar"][0] <= q["mstar"] <= CR["mstar"][1] for q in o["obj"]])
    q = settle(kf, z, r[m], gb[m], o["supply"][m], GE)
    x = np.full(m.sum(), CR["far_kpc"] / 1e3)
    b, d = M.at(r[m], gb[m], x), M.at(r[m], q["m"], x)
    gn, gne = b + M.G * d / x**2, GE * M.mu2d(GE / M.A0)
    return float(np.median(np.sqrt(gn * M.nu(np.sqrt(gn**2 + gne**2) / M.A0) / (b * M.nu(np.sqrt(b**2 + gne**2) / M.A0)))))


# --- wells of the large structures (part C) -----------------------------------------------------------------------------------------------------------

def filaments(kf):
    """rms of r(k) |Phi(k)| / c^2 today, over the scales of the protocol, and rms of Phi itself."""
    h = M.H0 / 100
    k = np.geomspace(1e-4, 50, 6000)                                 # h/Mpc
    q = k / (M.OM * h * math.exp(-M.OB * (1 + math.sqrt(2 * h) / M.OM)))
    t = np.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -0.25
    pk = k ** M.GR["n_s"] * t**2
    x = 8 * k
    w = 3 * (np.sin(x) - x * np.cos(x)) / x**3
    pk *= M.GR["sigma8"] ** 2 / (np.trapezoid(k**2 * pk * w**2, k) / (2 * math.pi**2))
    d2 = k**3 * pk / (2 * math.pi**2)                                # variance per ln k
    kk = k * h
    phi2 = d2 * (1.5 * M.OM * (M.H0 / M.CL) ** 2 / kk**2) ** 2
    lo, hi = P["filaments"]["k_range"]
    m = (kk >= lo) & (kk <= hi)
    jy = 1 - M.mu2d(M.g_rms(np.array([1.0]), 1.0) / M.A0_SI)[0]
    r = np.array([M.pressure_ratio(kf, x, np.full(len(M.AA), jy))[-1] for x in kk[m][::20]])
    r = np.interp(np.log(kk[m]), np.log(kk[m][::20]), r)
    return {"phi_rms": float(math.sqrt(np.trapezoid(phi2[m], np.log(kk[m])))), "shift_rms": float(math.sqrt(np.trapezoid(phi2[m] * r**2, np.log(kk[m])))),
            "r_at": {str(x): float(np.interp(math.log(x), np.log(kk[m]), r)) for x in (0.01, 0.05, 0.1, 0.2)}}


# --- runs ----------------------------------------------------------------------------------------------------------------------------------------------

def checks():
    r = {}
    set_grid()
    kf = M.DBI(30.0, 1.77828e-5)
    r["transfer_dbi"] = [float(v) for v in transfer(kf, [0.2, 1.0])]                                                     # round 47: 0.9408 and 0.82
    g = json.load(open(os.path.join(BASE, "results", "tour47_controles_apres_coup_v97.json"), encoding="utf-8"))["window"][2]["t_large"]
    r["transfer_dbi_round47"] = g
    flat = M.Table(lambda f: ST["base"] * (f / M.I0) ** (1 / 3), n=200001)
    r["transfer_without_steps"] = float(transfer(flat, [0.2])[0])
    kf = stairs(2.0, 1e-5, 0.1)
    e = edges(2.0, 2.0)
    r["n_steps"], r["last_step"] = len(e), e[-1]
    r["height_ratio"] = float((kf.s(M.I0 * e[-1] * 1.4) - kf.s(M.I0)) / (len(e) * 1e-5))
    y = np.linspace(0, math.log(e[-1]), 400001)
    r["width_share"] = float(np.mean(np.gradient(kf.s(M.I0 * np.exp(y)), y) > 0.5 * 1e-5 / 0.1) / (0.1 / math.log(2)))      # share of ln(density) spent on a step, over w / ln X
    # growth indices of Gemini in the matter era: self-gravity of the dust cancelled (0.61), dust that does not cluster (0.30)
    fb = 0.16
    lam = (fb + math.sqrt(fb**2 + 4 * fb * (1 - fb))) / 2
    r["index_no_self_gravity"], r["index_smooth_dust"] = -0.25 + math.sqrt(0.0625 + 1.5 * lam), -0.25 + math.sqrt(0.0625 + 1.5 * fb)
    # a plateau: density constant between two steps, whatever the depth (toy object, point mass)
    s = np.array([kf.s0 + 0.5e-5, kf.s0 + 0.9e-5])
    r["plateau"] = [float(v) for v in kf.f(s) / M.I0]
    # g_rms today and epoch where it crosses a0
    set_grid()
    z = np.geomspace(1, 3000, 4000)
    gr = M.g_rms(1 / (1 + z), np.interp(-np.log(1 + z), M.LNA, cdm())) / M.A0_SI
    r["g_rms_today_over_a0"], r["z_g_rms_is_a0"] = float(M.g_rms(1.0, 1.0) / M.A0_SI), float(np.interp(0, np.log(gr), z))
    # potential: shift for r = 1 equals the potential, by construction ; amplitude against 1.5 Om H0^2 sigma_k
    big = M.Table(lambda f: 1e-2 * (f / M.I0), n=20001)                                                                      # enormous pressure
    q = filaments(big)
    r["filaments_strong_pressure"] = q["shift_rms"] / q["phi_rms"]
    r["phi_rms"] = q["phi_rms"]
    r["ok"] = bool(abs(r["transfer_dbi"][0] / g - 1) < 2e-3 and abs(r["transfer_without_steps"] - 1) < 5e-3 and abs(r["height_ratio"] - 1) < 0.01 and abs(r["index_no_self_gravity"] - 0.61) < 0.01
                   and abs(r["index_smooth_dust"] - 0.30) < 0.01 and all(abs(v / math.sqrt(2) - 1) < 0.08 for v in r["plateau"]) and 0.9 < r["filaments_strong_pressure"] < 1.05)
    return r


def score(a, z_top=ST["z_top"], regimes=("cosmic",), objects=True):
    x, d, w = a
    kf = stairs(x, d, w, z_top)
    set_grid(w, max(2.5, z_top + 1))
    out = {"spacing": x, "height": d, "width": w, "n_steps": len(edges(x, z_top)), "drift": M.drift(kf)}
    for g in regimes:
        t = transfer(kf, [0.2, 1.0], g)
        out["t_" + g] = [float(t[0]), float(t[1])]
    if objects:
        out["galaxies"] = {str(z): galaxies(kf, z) for z in CR["redshifts"]}
        out["far"] = {str(z): far(kf, z) for z in CR["far_redshifts"]}
        out["pass"] = {"growth": out["t_cosmic"][0] >= CR["t_large"] and out["t_cosmic"][1] >= CR["t_small"] and out["drift"] <= CR["drift"],
                       "galaxies": all(v >= CR["share"] for v in out["galaxies"].values()), "far": all(v <= CR["far_ratio"] for v in out["far"].values())}
        out["filaments"] = filaments(kf)
    return out


def _main(a):
    return score(a, regimes=("cosmic", "mond", "newton"))


def _deep(a):
    return score(a, z_top=ST["z_top_control"])


def main():
    pts = [(x, d, w) for x in ST["spacing"] for d in ST["height"] for w in ST["width"]]
    M.objects(), M.displacement()
    with Pool(max(1, os.cpu_count() or 2)) as p:
        rows = p.map(_main, pts, chunksize=1)
        deep = p.map(_deep, pts, chunksize=1)
    set_grid()
    win = json.load(open(os.path.join(BASE, "results", "tour47_controles_apres_coup_v97.json"), encoding="utf-8"))["window"]
    dbi = []
    for q in win:
        kf = M.DBI(q["inverse_mu_mpc"], q["s_max"])
        dbi.append({"inverse_mu_mpc": q["inverse_mu_mpc"], "s_max": q["s_max"], "t_large": q["t_large"], "hold": q["hold"]["0.0"], "k_eff": {str(z): float(math.sqrt(kf.fp_of_f(M.I0 * (1 + z) ** 3) / 2) / (1 + z)) for z in (0.0, 0.5, 1.0, 2.0)}, **filaments(kf)})
    ok = [q for q in rows if all(q["pass"].values())]
    return {"n": len(rows), "n_ok": len(ok), "n_growth": sum(q["pass"]["growth"] for q in rows), "n_galaxies": sum(q["pass"]["galaxies"] for q in rows), "n_far": sum(q["pass"]["far"] for q in rows),
            "best": max(ok, key=lambda q: q["t_cosmic"][0]) if ok else None, "n_ok_newton": sum(q["t_newton"][0] >= CR["t_large"] for q in ok), "best_newton": max((q["t_newton"][0] for q in rows), default=None),
            "n_ok_mond": sum(q["t_mond"][0] >= CR["t_large"] for q in ok), "n_ok_steps_to_z10": sum(all(q["pass"].values()) for q in deep),
            "best_steps_to_z10": max((q for q in deep if q["pass"]["galaxies"] and q["pass"]["far"]), key=lambda q: q["t_cosmic"][0], default=None), "dbi": dbi, "rows": rows, "rows_z10": deep}


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        res = M.rnd(checks())
        json.dump(res, open(OUT_C, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(json.dumps(res, indent=1, ensure_ascii=False))
    else:
        res = M.rnd(main())
        json.dump(res, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(json.dumps({k: v for k, v in res.items() if not k.startswith("rows")}, indent=1, ensure_ascii=False))
