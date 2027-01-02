#!/usr/bin/env python3
"""Note V109, tour 59 (idée de Valentin) : l'énergie noire est-elle vraiment constante ? Qui tranchera, et à quelle condition ?

    python scripts/170_tour59_energie_noire_v109.py checks    # environ 10 s : chiffres publiés à retrouver
    python scripts/170_tour59_energie_noire_v109.py pari      # environ 3 min, volet A : cinq ans de DESI, univers simulés
    python scripts/170_tour59_energie_noire_v109.py marche    # environ 1 min, volet B : la marche entre supernovas proches et lointaines, deux versions du même catalogue
    python scripts/170_tour59_energie_noire_v109.py tableau   # environ 5 min, volet C : nombre de supernovas contre étalonnage
    python scripts/170_tour59_energie_noire_v109.py apres_coup  # environ 2 min : contrôles ajoutés après le résultat
    python scripts/170_tour59_energie_noire_v109.py relecture   # environ 2 min : points demandés par le second agent au débat 2 (après apres_coup et marche)
    python scripts/170_tour59_energie_noire_v109.py sachant     # environ 5 min : 5 sigmas en 2027 avec les supernovas déjà publiées, point du premier agent au débat 2
Sorties : results/tour59_{controles,pari,marche,tableau,apres_coup,relecture,sachant}_v109.json. Hors audit.
Données hors dépôt, à cloner dans TOUR59_DATA (par défaut /tmp/t59/dl) : github.com/CobayaSampler/bao_data (bb0c1c9) et sn_data (61d9643).

Distances en Mpc ; horizon sonore : ajustement du tour 20. CMB compressé : annexe A de DESI DR2 (theta_*, omega_b, omega_bc).
"""
import csv
import json
import math
import os
import sys
from multiprocessing import Pool

import numpy as np
import yaml
from scipy.optimize import least_squares
from scipy.stats import chi2 as chi2_law, ncx2, norm

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.environ.get("TOUR59_DATA", "/tmp/t59/dl")
RES = lambda n: os.path.join(BASE, "results", f"tour59_{n}_v109.json")  # noqa: E731
with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as fh:
    _L = yaml.safe_load(fh)
P, R20 = _L["round59"], _L["round20"]["compressed_cmb"]
CO = np.array(json.load(open(os.path.join(BASE, "results", "tour20_trous_noirs_v44.json"), encoding="utf-8"))["sound_horizon_fit"]["coefficients"])
C, KB, T_NU = 299792.458, 8.617333e-5, 1.95176                          # km/s ; eV/K ; K
OG = 2.4728e-5                                                          # photons, h^2 (2.7255 K)
OUR = OG * 7 / 8 * (4 / 11) ** (4 / 3) * 2.0308                         # two massless neutrinos ; the third weighs 0.06 eV
Z = np.r_[np.linspace(0, 3, 601), np.geomspace(3.01, 3000, 900)]
_q = np.linspace(1e-3, 20, 2000)
_f = 1 / (np.exp(_q) + 1)
_r = np.array([np.trapezoid(_q**2 * np.sqrt(_q**2 + a * a) * _f, _q) for a in 0.06 / (KB * T_NU * (1 + Z))]) / np.trapezoid(_q**3 * _f, _q)
RAD = (OG + OUR) * (1 + Z) ** 4 + 7 / 8 * (T_NU / 2.7255) ** 4 * OG * (1 + Z) ** 4 * _r
CMB, CMB_W = np.array(R20["mean"]), np.linalg.cholesky(np.linalg.inv(np.array(R20["cov_1e-9"]) * 1e-9)).T
SC, X0 = np.array([2e-4, 1e-3, 1e-2, 0.15, 0.5]), np.array([0.02223, 0.14208, 0.31, -0.7, -0.9])


def rnd(x, n=5):
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rnd(v, n) for v in x]
    return float(f"{x:.{n}g}") if isinstance(x, float) else x


def save(r, what):
    json.dump(rnd(json.loads(json.dumps(r, default=float))), open(RES(what), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def sigmas(d):
    """Improvement of chi2 for two more parameters -> sigmas, as DESI does."""
    return float(norm.isf(0.5 * chi2_law.sf(max(d, 0), 2)))


FIVE = float(chi2_law.isf(2 * norm.sf(5), 2))                           # 28.74


class Universe:
    """p = (omega_b, omega_bc, omega_de, w0, wa), h^2 units."""
    def __init__(s, p):
        ob, bc, od, w0, wa = p
        h = 100 * np.sqrt(RAD + bc * (1 + Z) ** 3 + od * (1 + Z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * Z / (1 + Z)))
        s.dh = C / h
        s.dm = np.r_[0, np.cumsum(0.5 * (s.dh[1:] + s.dh[:-1]) * np.diff(Z))]
        x, y = math.log(ob / 0.0223), math.log(bc / 0.142)
        rs, zs, s.rd = np.exp(np.array([1, x, y, x * x, y * y, x * y]) @ CO)
        s.cmb = np.array([rs / np.interp(zs, Z, s.dm), ob, bc])


class Bao:
    def __init__(s, base):
        r = [x.split() for x in open(base + "_mean.txt") if x.strip() and x[0] != "#"]
        s.z, s.y, s.q = np.array([float(x[0]) for x in r]), np.array([float(x[1]) for x in r]), [x[2][:2] for x in r]
        s.P = np.linalg.inv(np.loadtxt(base + "_cov.txt"))

    def theory(s, u):
        dm, dh = np.interp(s.z, Z, u.dm), np.interp(s.z, Z, u.dh)
        return np.array([(z * a * a * b) ** (1 / 3) if q == "DV" else a if q == "DM" else b for z, a, b, q in zip(s.z, dm, dh, s.q)]) / u.rd


class Sne:
    """Supernovae ; the absolute magnitude is marginalised, and, if asked, a step below z = 0.1 with a Gaussian prior (mag, None = no step, inf = free)."""
    def __init__(s, zhd, zhel, mu, prec, err):
        s.zhd, s.zhel, s.mu, s.P0, s.err = zhd, zhel, mu, prec, err
        s.near = (zhd < P["step"]["z"]).astype(float)
        s.grid = np.geomspace(0.01, zhd.max() * 1.01, 200)
        s.weight()

    def weight(s, step=None, number=1.0):
        m = np.ones((len(s.mu), 1)) if step is None else np.c_[np.ones(len(s.mu)), s.near]
        pr = np.zeros((m.shape[1],) * 2)
        if step and np.isfinite(step):
            pr[1, 1] = 1 / step**2
        q = number * s.P0
        pm = q @ m
        q = q - pm @ np.linalg.inv(m.T @ pm + pr) @ pm.T
        w, v = np.linalg.eigh(q)
        ok = w > 1e-9 * w.max()
        s.W = (v[:, ok] * np.sqrt(w[ok])).T
        return s

    def theory(s, u):
        d = np.exp(np.interp(np.log(s.zhd), np.log(s.grid), np.log(np.interp(s.grid, Z, u.dm))))
        return 5 * np.log10((1 + s.zhel) * d) + 25


def bao(name="desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb"):
    return Bao(os.path.join(DATA, "bao_data", name))


def supernovae(name):
    d = os.path.join(DATA, "sn_data", name)
    if name == "DES-Dovekie":
        t = np.genfromtxt(os.path.join(d, "DES-Dovekie_HD.csv"), delimiter=",", names=True)
        n = len(t)
        prec = np.zeros((n, n))
        prec[np.triu_indices(n)] = np.load(os.path.join(d, "covtot_inv_000.npz"), allow_pickle=False)["cov"]
        return Sne(t["zHD"], t["zHEL"], t["MU"], prec + prec.T - np.diag(np.diag(prec)), t["MUERR"])
    if name == "DESY5":
        q = list(csv.DictReader(open(os.path.join(d, "DES-SN5YR_HD.csv"), encoding="utf-8")))
        t = {k: np.array([float(x[k]) for x in q]) for k in ("zHD", "zHEL", "MU", "MUERR_FINAL")}
        a = np.loadtxt(os.path.join(d, "covsys_000.txt"))
        n = int(a[0])
        return Sne(t["zHD"], t["zHEL"], t["MU"], np.linalg.inv(a[1:].reshape(n, n) + np.diag(t["MUERR_FINAL"] ** 2)), t["MUERR_FINAL"])
    raise ValueError(name)


def fit(varying, parts, cmb=CMB, start=None, w=None):
    """parts: list of (object, data vector, whitening matrix). Returns the parameters and chi2. w: dark energy held fixed at (w0, wa)."""
    k = 5 if varying else 3
    full = lambda x: np.r_[x, (-1.0, 0.0) if w is None else w] if not varying else x  # noqa: E731

    def f(x):
        p = full(x * SC[:k])
        if p[3] + p[4] > 0.5 or p[2] <= 0:
            return np.full(size, 1e3)
        u = Universe(p)
        return np.concatenate([CMB_W @ (u.cmb - cmb)] + [W @ (y - o.theory(u)) for o, y, W in parts])
    size = 3 + sum(W.shape[0] for _, _, W in parts)
    s = least_squares(f, (X0 if start is None else np.asarray(start))[:k] / SC[:k], method="trf", xtol=1e-10, ftol=1e-10)
    return full(s.x * SC[:k]), 2 * s.cost, np.linalg.inv(s.jac.T @ s.jac) * np.outer(SC[:k], SC[:k])


def gain(parts, cmb=CMB):
    a, b = fit(False, parts, cmb), fit(True, parts, cmb)
    return a[1] - b[1], a, b


chol = lambda p: np.linalg.cholesky(p).T  # noqa: E731


def checks():
    b2 = bao()
    b1 = bao("desi_2024_gaussian_bao_ALL_GCcomb")
    d2, l2, v2 = gain([(b2, b2.y, chol(b2.P))])
    d1, _, _ = gain([(b1, b1.y, chol(b1.P))])
    dov = supernovae("DES-Dovekie")
    dd, _, vd = gain([(b2, b2.y, chol(b2.P)), (dov, dov.mu, dov.W)])
    out = {"desi_dr2_cmb": {"gain": d2, "sigmas": sigmas(d2), "w0wa": v2[0][3:].tolist(), "errors": np.sqrt(np.diag(v2[2]))[3:].tolist()}, "desi_dr1_cmb": {"gain": d1, "sigmas": sigmas(d1)},
           "with_dovekie": {"gain": dd, "sigmas": sigmas(dd), "w0wa": vd[0][3:].tolist(), "errors": np.sqrt(np.diag(vd[2]))[3:].tolist()}, "published": P["published"], "five_sigma_gain": FIVE}
    save(out, "controles")
    print(json.dumps(rnd(out), indent=1))


# --- part A: what five years of DESI will say ---------------------------------------------------------------------------------------------------------------------

def _five_years(a):
    """DR2 as observed, plus the new data drawn in the universe th."""
    th, seed, factor = a
    b, g = bao(), np.random.default_rng(seed)
    d = np.sqrt(np.where(b.z < 0.3, factor[0], factor[1]) - 1)
    new = b.P * np.outer(d, d)
    y = g.multivariate_normal(b.theory(Universe(th)), np.linalg.inv(new))
    tot = b.P + new
    return gain([(b, np.linalg.solve(tot, b.P @ b.y + new @ y), chol(tot))])[0]


def draws(varying, parts, n, seed):
    """Universes allowed today: Gaussian around the best fit, kept if w0 + wa < 0."""
    x, _, cov = fit(varying, parts)
    g, out = np.random.default_rng(seed), []
    while len(out) < n:
        p = g.multivariate_normal(x[: len(cov)], cov)
        p = p if varying else np.r_[p, -1.0, 0.0]
        if p[3] + p[4] < 0 and p[3] > -3:
            out.append(p)
    return out


def bet():
    b, Q = bao(), P["bet"]
    here = [(b, b.y, chol(b.P))]
    w = P["universes"]["DES-Dovekie"]
    fixed = np.r_[fit(False, here, w=w)[0][:3], w]
    worlds = {"constant": draws(False, here, Q["draws"], 59), "varying_desi_cmb": draws(True, here, Q["draws"], 60), "varying_dovekie": [fixed] * Q["draws"]}
    out = {"today": gain(here)[0], "thresholds": [Q["melts"], Q["grows"]], "sigmas": [sigmas(Q["melts"]), sigmas(Q["grows"])]}
    with Pool(os.cpu_count()) as p:
        for name, f in (("per_tracer", Q["information"]), ("ceiling", Q["ceiling"])):
            out[name] = {}
            for k, th in worlds.items():
                r = np.array(p.map(_five_years, [(t, 5900 + i, f) for i, t in enumerate(th)], chunksize=20))
                out[name][k] = {"gain": np.percentile(r, (10, 50, 90)).tolist(), "grows": float(np.mean(r >= Q["grows"])), "melts": float(np.mean(r <= Q["melts"])), "five_sigma": float(np.mean(r >= FIVE)), "three_sigma": float(np.mean([sigmas(x) >= 3 for x in r]))}
                print(name, k, {a: round(v, 3) if isinstance(v, float) else np.round(v, 1).tolist() for a, v in out[name][k].items()}, flush=True)
            save(out, "pari")
    tot = b.P * np.outer(*[np.sqrt(np.where(b.z < 0.3, *Q["information"]))] * 2)
    u = Universe(fixed)
    out["errors_w0_wa_five_years"] = np.sqrt(np.diag(fit(True, [(b, b.theory(u), chol(tot))], u.cmb, start=fixed)[2]))[3:].tolist()
    save(out, "pari")
    return out


# --- part B: how far the calibration step moved between two versions of the same catalogue ---------------------------------------------------------------------------

def matched():
    """Supernovae present once in each catalogue, recognised by survey and heliocentric redshift."""
    rows = []
    for f in ("DESY5/DES-SN5YR_HD.csv", "DES-Dovekie/DES-Dovekie_HD.csv"):
        t, seen = {}, {}
        for q in csv.DictReader(open(os.path.join(DATA, "sn_data", f), encoding="utf-8")):
            k = (int(float(q["IDSURVEY"])), round(float(q["zHEL"]), P["step"]["decimals"]))
            seen[k] = seen.get(k, 0) + 1
            t[k] = q
        rows.append({k: q for k, q in t.items() if seen[k] == 1})
    keys = sorted(set(rows[0]) & set(rows[1]))
    old, new = ([r[k] for k in keys] for r in rows)
    col = lambda t, c: np.array([float(q[c]) for q in t])  # noqa: E731
    return col(new, "zHD"), col(old, "MU"), col(new, "MU"), col(new, "MUERR")


def step():
    z, old, new, err = matched()
    w, near, d = 1 / err**2, z < P["step"]["z"], new - old
    s = lambda i: np.average(d[i][near[i]], weights=w[i][near[i]]) - np.average(d[i][~near[i]], weights=w[i][~near[i]])  # noqa: E731
    g, n = np.random.default_rng(59), len(z)
    a = np.arange(n)
    boot = [s(g.integers(0, n, n)) for _ in range(P["step"]["bootstrap"])]
    out = {"n": n, "near": int(near.sum()), "step_mmag": 1e3 * float(s(a)), "error_mmag": 1e3 * float(np.std(boot)), "unweighted_mmag": 1e3 * float(d[near].mean() - d[~near].mean()), "median_mmag": 1e3 * float(np.median(d[near]) - np.median(d[~near]))}
    print(out, flush=True)
    # what the step alone does to the signal
    b = bao()
    base = [(b, b.y, chol(b.P))]
    o, v = supernovae("DESY5"), supernovae("DES-Dovekie")
    d0, d1 = gain(base + [(o, o.mu, o.W)]), gain(base + [(v, v.mu, v.W)])
    d2 = gain(base + [(o, o.mu + out["step_mmag"] / 1e3 * o.near, o.W)])
    out["gain"] = {"DES-SN5YR": d0[0], "DES-Dovekie": d1[0], "DES-SN5YR_with_the_step": d2[0], "share_explained": (d0[0] - d2[0]) / (d0[0] - d1[0]), "sigmas": [sigmas(x[0]) for x in (d0, d1, d2)], "w0wa": {k: x[2][0][3:].tolist() for k, x in (("DES-SN5YR", d0), ("DES-Dovekie", d1), ("with_the_step", d2))}}
    free = {k: gain(base + [(c, c.mu, c.weight(np.inf).W)])[0] for k, c in (("DES-SN5YR", o), ("DES-Dovekie", v))}
    out["gain_step_free"] = free
    save(out, "marche")
    # a constant dark energy, the same hidden step, 3.9 times the supernovae
    v.weight(None, P["step"]["number"])
    th = fit(False, base)[0]
    u = Universe(th)
    tot = b.P * np.outer(*[np.sqrt(np.where(b.z < 0.3, *P["bet"]["information"]))] * 2)
    out["false_alarm"] = {}
    for m in (abs(out["step_mmag"]), *P["step"]["scan_mmag"]):
        lam = [gain([(b, b.theory(u), chol(tot)), (v, v.theory(u) + sg * m / 1e3 * v.near, v.W)], cmb=u.cmb)[0] for sg in (1, -1)]
        out["false_alarm"][f"{m:.1f}"] = {"gain": lam, "five_sigma": float(max(ncx2.sf(FIVE, 2, max(x, 1e-9)) for x in lam))}
        print(f"{m:.1f} mmag", out["false_alarm"][f"{m:.1f}"], flush=True)
    save(out, "marche")
    return out


# --- part C: number of supernovas against calibration ------------------------------------------------------------------------------------------------------------------

def table():
    b, v, T = bao(), supernovae("DES-Dovekie"), P["table"]
    tot = b.P * np.outer(*[np.sqrt(np.where(b.z < 0.3, *P["bet"]["information"]))] * 2)
    here = [(b, b.y, chol(b.P))]
    stat = np.diag(1 / v.err**2)
    out = {}
    worlds = {k: Universe(np.r_[fit(False, here, w=w)[0][:3], w]) for k, w in P["universes"].items()}
    for cov, prec in (("all_errors_shrink", v.P0), ("systematics_stay", None)):
        out[cov] = {}
        for n in T["number"]:
            if prec is None:                                              # the part of the covariance that is not the noise of each supernova does not shrink
                full = np.linalg.inv(v.P0)
                v.P0, keep = np.linalg.inv(full - np.diag(v.err**2) + np.diag(v.err**2) / n), v.P0
            for st in T["step_mmag"]:
                v.weight(None if st == 0 else np.inf if st < 0 else st / 1e3, n if prec is not None else 1.0)
                for k, u in worlds.items():
                    lam = gain([(b, b.theory(u), chol(tot)), (v, v.theory(u), v.W)], cmb=u.cmb)[0]
                    out[cov].setdefault(k, {}).setdefault(str(n), {})["free" if st < 0 else str(st)] = {"gain": lam, "five_sigma": float(ncx2.sf(FIVE, 2, max(lam, 1e-9)))}
            if prec is None:
                v.P0 = keep
            save(out, "tableau")
            print(cov, n, {k: {s: round(x["five_sigma"], 2) for s, x in q[str(n)].items()} for k, q in out[cov].items()}, flush=True)
    del stat
    return out


def after():
    """Added after the result: where the step sits, other choices for it, and what remains without the near supernovae."""
    z, old, new, err = matched()
    d, w, out = new - old, 1 / err**2, {}
    g = np.random.default_rng(590)

    def s(near, far, i):
        a, c = near[i], far[i]
        return np.average(d[i][a], weights=w[i][a]) - np.average(d[i][c], weights=w[i][c])
    n = len(z)
    for cut in (0.05, 0.08, 0.1, 0.15, 0.2):
        near, far = z < cut, z >= cut
        out[f"cut_{cut}"] = {"near": int(near.sum()), "step_mmag": 1e3 * float(s(near, far, np.arange(n))), "error_mmag": 1e3 * float(np.std([s(near, far, g.integers(0, n, n)) for _ in range(500)]))}
    edges = [0.0, 0.1, 0.3, 0.5, 0.7, 2.0]
    ref = np.average(d[z >= 0.1], weights=w[z >= 0.1])
    out["by_redshift_mmag"] = {f"{a}-{b}": [1e3 * float(np.average(d[(z >= a) & (z < b)], weights=w[(z >= a) & (z < b)]) - ref), int(((z >= a) & (z < b)).sum())] for a, b in zip(edges[:-1], edges[1:])}
    def bins(i):
        r_ = np.average(d[i][z[i] >= 0.1], weights=w[i][z[i] >= 0.1])
        return [np.average(d[i][(z[i] >= a) & (z[i] < q)], weights=w[i][(z[i] >= a) & (z[i] < q)]) - r_ for a, q in zip(edges[:-1], edges[1:])]
    out["by_redshift_error_mmag"] = (1e3 * np.std([bins(g.integers(0, n, n)) for _ in range(500)], axis=0)).tolist()
    b = bao()
    base = [(b, b.y, chol(b.P))]
    out["without_the_near_ones"] = {"desi_cmb": gain(base)[0]}
    for k in ("DESY5", "DES-Dovekie"):
        c = supernovae(k)
        c.weight(np.inf)
        q = gain(base + [(c, c.mu, c.W)])
        out["without_the_near_ones"][k] = {"gain": q[0], "sigmas": sigmas(q[0]), "w0wa": q[2][0][3:].tolist(), "errors": np.sqrt(np.diag(q[2][2]))[3:].tolist()}
    # the change is a slope more than a step: the same questions with its real shape (means by redshift, joined by straight lines in log z)
    mid = [float(np.average(z[(z >= a) & (z < q)], weights=w[(z >= a) & (z < q)])) for a, q in zip(edges[:-1], edges[1:])]
    val = [out["by_redshift_mmag"][k][0] / 1e3 for k in out["by_redshift_mmag"]]
    shape = lambda x: np.interp(np.log(x), np.log(mid), val)  # noqa: E731
    o, v = supernovae("DESY5"), supernovae("DES-Dovekie")
    g0, g1 = gain(base + [(o, o.mu, o.W)])[0], gain(base + [(v, v.mu, v.W)])[0]
    g2 = gain(base + [(o, o.mu + shape(o.zhd), o.W)])[0]
    out["real_shape"] = {"mean_z": mid, "gain_old_plus_shape": g2, "share_explained": (g0 - g2) / (g0 - g1), "false_alarm": {}}
    u = Universe(fit(False, base)[0])
    tot = b.P * np.outer(*[np.sqrt(np.where(b.z < 0.3, *P["bet"]["information"]))] * 2)
    for n_ in (P["step"]["number"], 10.0, 30.0):
        for m in (1.0, 2.0):
            for stp in (None, np.inf):
                v.weight(stp, n_)
                lam = max(gain([(b, b.theory(u), chol(tot)), (v, v.theory(u) + sg * m * shape(v.zhd), v.W)], cmb=u.cmb)[0] for sg in (1, -1))
                out["real_shape"]["false_alarm"][f"{n_:g}x_DES_shape_x{m:g}_{'free_step' if stp else 'no_step'}"] = {"gain": lam, "sigmas": sigmas(lam), "five_sigma": float(ncx2.sf(FIVE, 2, max(lam, 1e-9)))}
    save(out, "apres_coup")
    print(json.dumps(rnd(out), indent=1))


def review():
    """Asked by the second agent after the result: the error the old catalogue already announced, the share by other paths, the false alarm if common errors stay, a real cut."""
    z, old, new, err = matched()
    M, out = json.load(open(RES("marche"), encoding="utf-8")), {}
    s, e = M["step_mmag"] / 1e3, M["error_mmag"] / 1e3
    b = bao()
    base = [(b, b.y, chol(b.P))]
    o, v = supernovae("DESY5"), supernovae("DES-Dovekie")
    a = np.loadtxt(os.path.join(DATA, "sn_data", "DESY5", "covsys_000.txt"))
    sysc = a[1:].reshape(int(a[0]), int(a[0]))                              # the published common errors of the old catalogue
    # the same pairs, as rows of the old catalogue
    q = list(csv.DictReader(open(os.path.join(DATA, "sn_data", "DESY5", "DES-SN5YR_HD.csv"), encoding="utf-8")))
    k = [(int(float(x["IDSURVEY"])), round(float(x["zHEL"]), P["step"]["decimals"])) for x in q]
    r = list(csv.DictReader(open(os.path.join(DATA, "sn_data", "DES-Dovekie", "DES-Dovekie_HD.csv"), encoding="utf-8")))
    c = {}
    for x in r:
        y = (int(float(x["IDSURVEY"])), round(float(x["zHEL"]), P["step"]["decimals"]))
        c[y] = None if y in c else x
    ia = np.array([i for i, y in enumerate(k) if k.count(y) == 1 and c.get(y)])
    nz = np.array([float(c[k[i]]["zHD"]) for i in ia])
    w = np.array([1 / float(c[k[i]]["MUERR"]) ** 2 for i in ia])
    dmu = np.array([float(c[k[i]]["MU"]) for i in ia]) - o.mu[ia]
    near, far = nz < P["step"]["z"], nz >= 0.7
    con = lambda p, n: np.where(p, w, 0) / w[p].sum() - np.where(n, w, 0) / w[n].sum()  # noqa: E731
    u1, u2, S = con(near, ~near), con(far, near), sysc[np.ix_(ia, ia)]
    out["announced_common_error_mmag"] = {"pairs": len(ia), "step": 1e3 * float(u1 @ dmu), "on_the_step": 1e3 * float(np.sqrt(u1 @ S @ u1)), "end_to_end": 1e3 * float(u2 @ dmu), "on_end_to_end": 1e3 * float(np.sqrt(u2 @ S @ u2))}
    # the share of the drop, by other paths
    g0, g1 = gain(base + [(o, o.mu, o.W)])[0], gain(base + [(v, v.mu, v.W)])[0]
    g = lambda c_, y: gain(base + [(c_, y, c_.W)])[0]  # noqa: E731
    share = {"step": (g0 - g(o, o.mu + s * o.near)) / (g0 - g1), "step_minus_error": (g0 - g(o, o.mu + (s + e) * o.near)) / (g0 - g1), "step_plus_error": (g0 - g(o, o.mu + (s - e) * o.near)) / (g0 - g1), "reverse_path": (g(v, v.mu - s * v.near) - g1) / (g0 - g1)}
    full = sysc + np.diag(o.err**2)
    both = Sne(o.zhd[ia], o.zhel[ia], o.mu[ia], np.linalg.inv(full[np.ix_(ia, ia)]), o.err[ia])
    gc = [g(both, both.mu), g(both, both.mu + dmu), g(both, both.mu + s * both.near)]
    share["same_supernovae_all_new_distances"] = (gc[0] - gc[1]) / (g0 - g1)
    out["share_of_the_drop"], out["gains_same_supernovae"] = share, gc
    # the near supernovae really removed
    out["near_ones_removed"] = {}
    for name, x in (("DESY5", o), ("DES-Dovekie", v)):
        i = np.where(x.zhd >= P["step"]["z"])[0]
        y = Sne(x.zhd[i], x.zhel[i], x.mu[i], np.linalg.inv(np.linalg.inv(x.P0)[np.ix_(i, i)]), x.err[i])
        d = g(y, y.mu)
        out["near_ones_removed"][name] = {"gain": d, "sigmas": sigmas(d)}
    # constant dark energy, the real drift hidden, common errors that do not shrink with the number
    A = json.load(open(RES("apres_coup"), encoding="utf-8"))
    val = [x[0] / 1e3 for x in A["by_redshift_mmag"].values()]
    shape = lambda x: np.interp(np.log(x), np.log(A["real_shape"]["mean_z"]), val)  # noqa: E731
    u = Universe(fit(False, base)[0])
    tot = b.P * np.outer(*[np.sqrt(np.where(b.z < 0.3, *P["bet"]["information"]))] * 2)
    cv = np.linalg.inv(v.P0) - np.diag(v.err**2)
    ev, U = np.linalg.eigh(cv)
    cv = (U * np.maximum(ev, 0)) @ U.T                                      # the published errors leave a few slightly negative directions: set to zero
    out["false_alarm_common_errors_stay"] = {}
    for name, x, com in (("DES-Dovekie", v, cv), ("DES-SN5YR", o, sysc)):
        for n in (P["step"]["number"], 10.0, 30.0):
            y = Sne(x.zhd, x.zhel, x.mu, np.linalg.inv(com + np.diag(x.err**2) / n), x.err)
            lam = max(gain([(b, b.theory(u), chol(tot)), (y, y.theory(u) + sg * shape(y.zhd), y.W)], cmb=u.cmb)[0] for sg in (1, -1))
            out["false_alarm_common_errors_stay"][f"{name}_{n:g}x"] = {"gain": lam, "sigmas": sigmas(lam)}
            print(name, n, round(lam, 2), round(sigmas(lam), 2), flush=True)
    save(out, "relecture")
    print(json.dumps(rnd(out), indent=1))


class Small:
    """A catalogue of supernovae, summed up without loss on the 200 distances that the theory interpolates: same chi2 up to a constant."""
    def __init__(s, zhd, zhel, mu, prec):
        s.grid = np.geomspace(0.01, zhd.max() * 1.01, 200)
        x = np.log(s.grid)
        i = np.clip(np.searchsorted(x, np.log(zhd)) - 1, 0, 198)
        f = (np.log(zhd) - x[i]) / (x[i + 1] - x[i])
        A = np.zeros((len(mu), 200))
        A[np.arange(len(mu)), i], A[np.arange(len(mu)), i + 1] = 1 - f, f
        o = np.ones(len(mu))
        q = prec - np.outer(prec @ o, prec @ o) / (o @ prec @ o)               # absolute magnitude marginalised
        w, v = np.linalg.eigh(A.T @ q @ A)
        ok = w > 1e-10 * w.max()
        s.W = (v[:, ok] * np.sqrt(w[ok])).T
        s.y = np.linalg.lstsq(s.W, (v[:, ok] / np.sqrt(w[ok])).T @ (A.T @ q @ (mu - 5 * np.log10(1 + zhel) - 25)), rcond=None)[0]

    def theory(s, u):
        return 5 * np.log10(np.interp(s.grid, Z, u.dm))


def published(name):
    """The four catalogues that exist today, as Small objects."""
    d = os.path.join(DATA, "sn_data", name)
    if name in ("DES-Dovekie", "DESY5"):
        s = supernovae(name)
        return Small(s.zhd, s.zhel, s.mu, s.P0)
    if name == "Union3":                                                       # 22 binned distances, the inverse covariance is given by cobaya as a covariance
        q = [x.split() for x in open(os.path.join(d, "lcparam_full.txt"), encoding="utf-8")][1:]
        a = np.loadtxt(os.path.join(d, "mag_covmat.txt"))
        g = np.array([[float(x[1]), float(x[2]), float(x[4])] for x in q])
        return Small(g[:, 0], g[:, 1], g[:, 2], np.linalg.inv(a[1:].reshape(int(a[0]), int(a[0]))))
    q = [x.split() for x in open(os.path.join(d, "Pantheon+SH0ES.dat"), encoding="utf-8")]
    g = np.array([[float(x[q[0].index(k)]) for k in ("zHD", "zHEL", "m_b_corr")] for x in q[1:]])
    a = np.loadtxt(os.path.join(d, "Pantheon+SH0ES_STAT+SYS.cov"))
    k = np.where(g[:, 0] > 0.01)[0]
    return Small(g[k, 0], g[k, 1], g[k, 2], np.linalg.inv(a[1:].reshape(int(a[0]), int(a[0]))[np.ix_(k, k)]))


CATALOGUE = {}


def _given(a):
    """Published supernovae and DR2 as observed ; only the new DESI data are drawn, in the universe th."""
    name, th, seed = a
    b, c, g = bao(), CATALOGUE[name], np.random.default_rng(seed)
    d = np.sqrt(np.where(b.z < 0.3, *P["bet"]["information"]) - 1)
    new = b.P * np.outer(d, d)
    y = g.multivariate_normal(b.theory(Universe(th)), np.linalg.inv(new))
    tot = b.P + new
    return gain([(b, np.linalg.solve(tot, b.P @ b.y + new @ y), chol(tot)), (c, c.y, c.W)])[0]


def given():
    """Asked by the first agent after the result: five sigmas in 2027 with the supernovae already published (their distances are known, they cannot be drawn again)."""
    b, out, n = bao(), {}, P["bet"]["draws"]
    here = [(b, b.y, chol(b.P))]
    pub = P["published"]["with_supernovae_sigmas"]
    to_gain = lambda s: float(chi2_law.isf(2 * norm.sf(s), 2))  # noqa: E731
    for name in pub:
        CATALOGUE[name] = published(name)
    with Pool(os.cpu_count()) as p:
        for name, s in pub.items():
            c = CATALOGUE[name]
            parts = here + [(c, c.y, c.W)]
            g0 = gain(parts)
            shift = to_gain(s) - g0[0]                                          # the full cosmic background gives a little more than the three numbers used here
            r = {k: np.array(p.map(_given, [(name, th, 9590 + i) for i, th in enumerate(draws(v, parts, n, 61 + v))], chunksize=20)) for k, v in (("varying", True), ("constant", False))}
            out[name] = {"today": {"gain": g0[0], "sigmas": sigmas(g0[0]), "w0wa": g0[2][0][3:].tolist(), "published_sigmas": s, "shift_to_the_full_background": shift}}
            for k, x in r.items():
                out[name][k] = {"gain": np.percentile(x, (5, 50, 95)).tolist(), "median_sigmas": sigmas(np.median(x)), "median_sigmas_full": sigmas(np.median(x) + shift), "five_sigma": float(np.mean(x >= FIVE)), "five_sigma_full": float(np.mean(x + shift >= FIVE))}
            print(name, json.dumps(rnd(out[name], 3)), flush=True)
            save(out, "sachant")
    # where the slope sits: between telescopes, or inside the DES survey itself (survey number 10)
    rows = []
    for f in ("DESY5/DES-SN5YR_HD.csv", "DES-Dovekie/DES-Dovekie_HD.csv"):
        t, seen = {}, {}
        for q in csv.DictReader(open(os.path.join(DATA, "sn_data", f), encoding="utf-8")):
            k = (int(float(q["IDSURVEY"])), round(float(q["zHEL"]), P["step"]["decimals"]))
            seen[k] = seen.get(k, 0) + 1
            t[k] = q
        rows.append({k: q for k, q in t.items() if seen[k] == 1})
    keys = sorted(set(rows[0]) & set(rows[1]))
    des = np.array([k[0] == 10 for k in keys])
    z = np.array([float(rows[1][k]["zHD"]) for k in keys])
    w = np.array([1 / float(rows[1][k]["MUERR"]) ** 2 for k in keys])
    d = np.array([float(rows[1][k]["MU"]) - float(rows[0][k]["MU"]) for k in keys])
    g = np.random.default_rng(591)

    def diff(a_, c_):
        i, j = np.where(a_)[0], np.where(c_)[0]
        q = lambda i, j: np.average(d[i], weights=w[i]) - np.average(d[j], weights=w[j])  # noqa: E731
        return [1e3 * float(q(i, j)), 1e3 * float(np.std([q(g.choice(i, len(i)), g.choice(j, len(j))) for _ in range(1000)])), len(i), len(j)]
    out["where_the_slope_sits_mmag"] = {"other_telescopes_below_0.1_minus_DES_0.1_0.3": diff(~des & (z < 0.1), des & (z >= 0.1) & (z < 0.3)), "inside_DES_below_0.3_minus_above": diff(des & (z < 0.3), des & (z >= 0.3))}
    save(out, "sachant")
    print(json.dumps(rnd(out["where_the_slope_sits_mmag"]), indent=1))


if __name__ == "__main__":
    {"checks": checks, "pari": bet, "marche": step, "tableau": table, "apres_coup": after, "relecture": review, "sachant": given}[sys.argv[1]]()
