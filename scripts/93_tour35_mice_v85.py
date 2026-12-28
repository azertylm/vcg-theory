#!/usr/bin/env python3
"""Note V85, tour 35 : l'analyse de KiDS appliquée à l'univers simulé MICE2 (LCDM, sans matière ordinaire).

    python scripts/93_tour35_mice_v85.py convert d.zip    # copie compacte des profils de R. Monjo (licence MIT), sans rien afficher
    python scripts/93_tour35_mice_v85.py checks           # contrôles : données fictives et effet de la résolution, sans lire MICE ni KiDS
    python scripts/93_tour35_mice_v85.py                  # les trois tests du protocole, environ 10 min
Sorties : results/tour35_controles_v85.json et results/tour35_mice_v85.json

Reprend les scripts 85 (halos), 89 et 90 (fuite, voisinage). Pour MICE : ni étoiles centrales, ni gaz expulsé, erreurs de KiDS.
"""
import importlib.util
import json
import math
import multiprocessing as mp
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.stats import chi2 as CHI2

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour35_mice_v85.json")
OUT_C = os.path.join(BASE, "results", "tour35_controles_v85.json")
_s = importlib.util.spec_from_file_location("co90", os.path.join(BASE, "scripts", "90_tour33_controles_v83.py"))
D = importlib.util.module_from_spec(_s)
sys.modules["co90"] = D
_s.loader.exec_module(D)
C, P, S, R, AUX, WIDE = D.C, D.C.P, D.C.S, D.C.R, D.AUX, D.C.WIDE
Q = S.LIT["round35"]
FM = os.path.join(BASE, Q["mice"]["file"])
ESD = 4 * 6.6743e-11 * 1.98841e30 / 3.0857e16**2                     # m/s^2 per Msun/pc^2
RANGES = {"official": Q["range_kpc"], "outer": Q["control_range_kpc"], "round31": R["range_kpc"]}


def convert(path):
    import zipfile
    z = zipfile.ZipFile(path)
    n = next(x for x in z.namelist() if x.endswith("MICE_n-body/data/rar_stacked_b21_ztrue_bin1.txt")).rsplit("/", 1)[0]
    np.savez_compressed(FM, **{f"{k}{b}": np.loadtxt(z.open(f"{n}/rar_stacked_b21_{f}_bin{b}.txt")) for k, f in (("true", "ztrue"), ("noisy", "photoz")) for b in (1, 2, 3, 4)})


def native(kind):
    """R (kpc), Delta Sigma (Msun/pc^2) and baryonic mass of the four mass bins."""
    return [{"R": 1e3 * a[:, 0], "y": 10 ** a[:, 2] / ESD, "lmb": float(np.median(np.log10(10 ** a[:, 1] / S.ACC * (1e3 * a[:, 0]) ** 2 / S.G)))} for b in (1, 2, 3, 4) for a in [np.load(FM)[f"{kind}{b}"]]]


def roughness(c, lo=75.0, hi=1200.0):
    """Relative scatter of a stack around a parabola in ln y - ln R (no error is published)."""
    m = (c["R"] > lo) & (c["R"] < hi)
    x, y = np.log(c["R"][m]), np.log(c["y"][m])
    r = y - np.polyval(np.polyfit(x, y, 2), x)
    return float(math.sqrt(r @ r / (m.sum() - 3)))


def on_kids(kind, rng):
    """MICE read at the radii of KiDS, with the covariance of KiDS plus the roughness of the stack."""
    k = P.kids(*rng)
    q, y, e, cc = native(kind), [], [], []
    for c, m in zip(k["curves"], q):
        v = np.exp(np.interp(np.log(c["R"]), np.log(m["R"]), np.log(m["y"])))
        y.append(v)
        e.append(roughness(m) * v)
        cc.append({"R": c["R"], "lmb": m["lmb"], "lms": float(S.lms_of_mgal(m["lmb"])), "fsat": 0.0})
    return {**k, "curves": cc, "y": np.concatenate(y), "C": k["C"] + np.diag(np.concatenate(e) ** 2)}


class DarkOnly(C.Fit):
    """LCDM halo without the central baryons: MICE2 is a dark-matter-only simulation."""

    def curve(self, i, o, dm=0.0):
        y, lr = super().curve(i, o, dm), self.g[i]["lr"]
        lb = self.d["curves"][i]["lmb"] + o["mass"] + dm
        return y - S.central(lb, np.broadcast_to(lr, (len(lb), len(lr))))


def model(lab, rng, conc, y=None):
    kind, corr = lab.split("|")
    leak = AUX["leak"]["add"] if corr == "corrected" else None
    if kind == "kids":
        ex = corr == "corrected"
        d = P.kids(*RANGES[rng])
        return C.Fit("LCDM", d if y is None else {**d, "y": y}, leak=leak, env_prior=AUX["env"][f"LCDM|True|{conc}"]["env"] if ex else None, conc=conc, expelled=ex)
    d = P.kids(*RANGES[rng]) if kind == "fake" else on_kids(kind, RANGES[rng])
    return DarkOnly("LCDM", d if y is None else {**d, "y": y}, leak=leak, env_prior=AUX["env"][f"LCDM|False|{conc}"]["env"] if leak else None, conc=conc)


def job(a):
    lab, rng, conc = a
    f = model(lab, rng, conc)
    r = f.fit(n=8000, polish=5)
    return a, {k: r[k] for k in ("lnZ", "ess", "chi2_per_n", "p_value")} | {"conc": r["posterior"]["conc"], "env": r["posterior"]["env"], "norm": r["posterior"]["norm"]}


# --- direct tests ------------------------------------------------------------------------------------------------------------------------------

def direct_leak():
    t, n = native("true"), native("noisy")
    lo, hi = Q["leak_range_kpc"]
    a, b = Q["ratio_range_kpc"]
    o = []
    for i, (x, y) in enumerate(zip(t, n)):
        v = np.exp(np.interp(np.log(x["R"]), np.log(y["R"]), np.log(y["y"])))
        m, k = (x["R"] >= lo) & (x["R"] <= hi), (x["R"] >= a) & (x["R"] <= b)
        s = math.hypot(roughness(x), roughness(y))
        o.append({"lmb": x["lmb"], "lmb_noisy": y["lmb"], "difference": float(np.mean(v[m] - x["y"][m])), "true": float(np.mean(x["y"][m])), "n_radii": int(m.sum()), "radii_kpc": x["R"][m].tolist(),
                  "err": float(s * np.mean(x["y"][m]) / math.sqrt(m.sum())), "ratio_outer": float(np.mean(v[k] / x["y"][k])), "ratio_by_radius": {f"{r:.0f}": float(u) for r, u in zip(x["R"], v / x["y"]) if 30 < r < 1500}, "roughness": [roughness(x), roughness(y)]})
    X, Y, E = (np.array([q[k] for q in o]) for k in ("lmb", "difference", "err"))
    if np.all(Y > 0):
        A = np.vstack([np.ones(4), X - 10.6]).T * (Y / E)[:, None]
        V = np.linalg.inv(A.T @ A)
        p = V @ A.T @ (np.log10(Y) * Y / E * 1.0)
        r = (np.log10(Y) - p[0] - p[1] * (X - 10.6)) * Y / E * math.log(10)
        k = {"k": float(p[1]), "err": float(math.sqrt(V[1, 1]) / math.log(10) * max(1.0, math.sqrt(r @ r / 2)))}
    else:
        k = {"k": None, "err": None}
    return {"bins": o, **k, "mean_ratio_outer": float(np.mean([q["ratio_outer"] for q in o]))}


def kids_against(kind, rng, free=False, bins=(0, 1, 2, 3)):
    """Direct comparison of KiDS with a MICE stack: chi2, amplitude, and radial slope of the ratio."""
    k, m = P.kids(*RANGES[rng]), on_kids(kind, RANGES[rng])
    n = [len(c["R"]) for c in k["curves"]]
    ib = np.repeat(np.arange(4), n)
    j = np.flatnonzero(np.isin(ib, bins))
    W = np.linalg.inv(m["C"][np.ix_(j, j)])
    y, t = k["y"][j], m["y"][j]
    lr = np.log(np.concatenate([c["R"] for c in k["curves"]])[j] / 300.0)
    A = float(t @ W @ y / (t @ W @ t))
    r = y - (A if free else 1.0) * t
    c, dof = float(r @ W @ r), len(j) - int(free)
    X = np.vstack([t, t * lr]).T
    V = np.linalg.inv(X.T @ W @ X)
    b = V @ X.T @ W @ y
    s, e = float(b[1] / b[0]), float(math.sqrt(V[1, 1]) / abs(b[0]))
    return {"chi2": c, "n": len(j), "chi2_per_n": c / len(j), "p": float(CHI2.sf(c, dof)), "amplitude": A, "amplitude_err": float((t @ W @ t) ** -0.5), "mean_ratio": float(np.mean(y / t)), "slope_of_ratio": s, "slope_err": e}


def verdict(o):
    m, k = o["concentration"]["noisy|corrected"]["official"]["narrow"][0], o["concentration"]["kids|corrected"]["official"]["narrow"][0]
    p, b = o["direct"]["official"]["p"], m <= Q["bias_dex"]
    if b:
        g = "1" if p >= 0.05 else "2"
    else:
        g = "3" if p >= 0.05 else "5" if k >= m else "4b" if p < 0.01 else "4a"
    q = o["direct"]["outer_free"]
    return {"mice_biased": bool(b), "gemini_case": g, "mine": "dissolved" if q["p"] >= 0.05 else "flatter" if q["p"] < 0.01 and q["slope_of_ratio"] > 0 else "unchanged"}


# --- resolution of the simulation, on synthetic haloes ----------------------------------------------------------------------------------------------

def smoothed_ratio(lm, soft, pixel, z=0.25):
    """Delta Sigma(softened, pixelised) / Delta Sigma for an NFW halo; soft: physical kpc, pixel: arcmin."""
    r2 = (3 * 10**lm / (800 * math.pi * 135.99)) ** (1 / 3)
    rs = r2 / 10 ** (0.905 - 0.101 * (lm - 12.15))
    dx, N = 6.0, 1501
    x = (np.arange(N) - N // 2) * dx
    X = np.maximum(np.hypot(*np.meshgrid(x, x)), 0.3 * dx)
    b, l = np.geomspace(1, 7e3, 500), np.geomspace(0.1, 2e4, 1500)

    def sig():
        q = np.sqrt(b[:, None] ** 2 + l[None] ** 2)
        u = q / rs
        f = 1 / (u * (1 + u) ** 2) / (1 + (q / (3 * r2)) ** 2) ** 2
        return np.sum(0.5 * (f[:, 1:] + f[:, :-1]) * np.diff(l), 1)

    def esd(M):
        e = np.geomspace(30, 2000, 26)
        i = np.digitize(X, np.r_[0, e])
        s, n = np.bincount(i.ravel(), M.ravel(), len(e) + 2)[1:], np.bincount(i.ravel(), minlength=len(e) + 2)[1:]
        inside = np.cumsum(s)[:len(e) - 1] / np.cumsum(n)[:len(e) - 1]
        ring = s[1:len(e)] / n[1:len(e)]
        mid = np.sqrt(e[1:] * e[:-1])
        mean = np.exp(np.interp(np.log(mid), np.log(e[:-1]), np.log(inside)))
        return mid, mean - ring
    from scipy.ndimage import gaussian_filter
    from scipy.signal import fftconvolve
    M0 = np.interp(np.log(X), np.log(b), sig())
    M1 = M0
    if soft:                                                           # projected Plummer kernel: the mass is spread, not lost
        k = soft**2 / (math.pi * (soft**2 + X**2) ** 2) * dx**2
        M1 = fftconvolve(M0, k / k.sum(), mode="same")
    da = 2.998e5 / 70 * sum(0.01 / math.sqrt(0.25 * (1 + q) ** 3 + 0.75) for q in np.arange(0.005, z, 0.01)) / (1 + z) * 1e3
    w = pixel / 60 * math.pi / 180 * da
    M1 = gaussian_filter(M1, w / math.sqrt(12) / dx) if pixel else M1
    m, a = esd(M0)
    return m, esd(M1)[1] / a, w


def fake(a):
    """Apparent concentration of normal haloes (synthetic signal, no central baryons) blurred like MICE."""
    lab, soft, pixel, rng, conc = a
    G = model("fake|raw", rng, None)
    y = G.predict(np.zeros((1, len(G.p))))[0][0]
    if pixel or soft:
        k = 0
        for c, m in zip(G.d["curves"], (11.6, 12.0, 12.2, 12.6)):
            r, q, _ = smoothed_ratio(m, soft, pixel)
            y[k:k + len(c["R"])] *= np.interp(np.log(c["R"]), np.log(r), q)
            k += len(c["R"])
    return a, model("fake|raw", rng, conc, y).fit(n=6000, polish=4)["posterior"]["conc"]


def checks():
    P.halo_grid()
    js = [(l, s, p, r, None) for r in ("official", "outer") for l, s, p in (("sharp", 0.0, 0.0), ("softening", 57.0, 0.0), ("softening+0.43arcmin", 57.0, 0.43), ("softening+0.85arcmin", 57.0, 0.85))]
    js += [(l, s, p, r, WIDE) for l, s, p, r, _ in js]
    with mp.get_context("fork").Pool(2) as pool:
        q = dict(pool.map(fake, js, chunksize=1))
    o = {"script": "scripts/93_tour35_mice_v85.py", "apparent_concentration_of_blurred_normal_haloes": {f"{l}|{r}|{'wide' if c else 'narrow'}": v for (l, s, p, r, c), v in q.items()}}
    o["blur"] = {}
    for p in (0.43, 0.85):
        r, f, w = smoothed_ratio(12.0, 57.0, p)
        o["blur"][str(p)] = {"pixel_kpc": w, "ratio": {f"{x:.0f}": float(np.interp(math.log(x), np.log(r), f)) for x in (50, 100, 150, 200, 300, 500, 800)}}
    return o


def main():
    P.halo_grid()
    labs = ("true|raw", "noisy|raw", "noisy|corrected", "kids|raw", "kids|corrected")
    js = [(l, r, c) for l in labs for r in ("official", "outer") for c in (None, WIDE)]
    with mp.get_context("fork").Pool(2) as pool:
        f = dict(pool.imap_unordered(job, js, chunksize=1))
    o = {"script": "scripts/93_tour35_mice_v85.py"}
    o["concentration"] = {l: {r: {("wide" if c else "narrow"): f[(l, r, c)]["conc"] for c in (None, WIDE)} for r in ("official", "outer")} for l in labs}
    o["direct_leak"] = direct_leak()
    o["direct"] = {"official": kids_against("noisy", "official"), "official_free": kids_against("noisy", "official", True), "outer": kids_against("noisy", "outer"), "outer_free": kids_against("noisy", "outer", True),
                   "true_official": kids_against("true", "official"), "true_outer_free": kids_against("true", "outer", True)}
    o["direct_by_bin"] = {str(b + 1): kids_against("noisy", "official", bins=(b,)) for b in range(4)}
    o["masses"] = {"kids": [c["lmb"] for c in P.kids(*Q["range_kpc"])["curves"]], "mice": [c["lmb"] for c in native("noisy")]}
    o["verdict"] = verdict(o)
    o["fits"] = {"|".join(map(str, k)): v for k, v in f.items()}
    return o


if __name__ == "__main__":
    if sys.argv[1:2] == ["convert"]:
        convert(sys.argv[2])
        sys.exit()
    res, fn = (checks(), OUT_C) if sys.argv[1:] == ["checks"] else (main(), OUT)
    with open(fn, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "fits"}, indent=1))
