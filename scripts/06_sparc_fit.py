"""
06_sparc_fit.py
---------------
Galaxy-by-galaxy fit of the Radial Acceleration Relation on the SPARC database
(Lelli, McGaugh & Schombert 2016, AJ 152, 157).

Selection : Q < 3, inclination >= 30 deg, errV/V <= 10 %, >= 2 points per galaxy.
Nuisances : per galaxy, M/L disk (0.5) and bulge (0.7) with log-normal priors,
            distance and inclination with Gaussian priors from SPARC Table 1.
Likelihood: Gaussian in log g_obs (velocity errors + intrinsic scatter), with the
            nuisances marginalised by the Laplace approximation.
Global    : a0 and sigma_int (plus k, p for the 1D ensemble).

The data are downloaded on first run (official site, else pinned public mirrors),
checked against SHA-256 fingerprints and cached in data/ (not versioned).
"""
import hashlib
import io
import os
import urllib.request
import zipfile

import numpy as np
from scipy.optimize import minimize
from scipy.special import gamma as gamma_fn

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
ROTMOD_URLS = [
    "https://astroweb.case.edu/SPARC/Rotmod_LTG.zip",
    "https://raw.githubusercontent.com/hzhangy/Amend/53491581fa24ac60268b08c7282c8b56c213ca49/Rotmod_LTG.zip",
]
TABLE_URLS = [
    "https://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt",
    "https://raw.githubusercontent.com/AdamSmithOrlik/sidm-rotation-curves-SPARC/85b4732d792ae1da0194b842dea517fd763486cd/data/SPARC_Lelli2016c.mrt",
]
ROTMOD_SHA = "ba6a10a4ca340fa19d9fe2bca8296d22106d5e5f9f3a2429452d66ce3b98fff6"
TABLE_SHA = "5aa0501f6b0d881fa579030e315e7b5b6ef561a5bd3a07472f9929c7e5728243"
KPC_M = 3.0856775814913673e19


def _rotmod_sha(blob):
    z = zipfile.ZipFile(io.BytesIO(blob))
    h = hashlib.sha256()
    for n in sorted(x for x in z.namelist() if x.endswith("_rotmod.dat")):
        h.update(n.split("/")[-1].encode())
        h.update(z.read(n).replace(b"\r", b""))
    return h.hexdigest()


def _text_sha(blob):
    return hashlib.sha256(blob.replace(b"\r", b"")).hexdigest()


def _fetch(name, urls, digest, expected):
    """Return (content, source). Only content matching the fingerprint is used."""
    path = os.path.join(DATA_DIR, name)
    if os.path.exists(path):
        with open(path, "rb") as f:
            blob = f.read()
        if digest(blob) == expected:
            return blob, "local cache"
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "vcg-theory"})
            blob = urllib.request.urlopen(req, timeout=60).read()
            if digest(blob) != expected:
                print(f"    [data] fingerprint mismatch, ignored: {url}")
                continue
        except Exception as exc:
            print(f"    [data] unavailable: {url} ({type(exc).__name__})")
            continue
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(path, "wb") as f:
            f.write(blob)
        return blob, url
    raise RuntimeError(f"No source provides a verified copy of {name}")


def load_sample():
    rot, src_rot = _fetch("Rotmod_LTG.zip", ROTMOD_URLS, _rotmod_sha, ROTMOD_SHA)
    tab, src_tab = _fetch("SPARC_Lelli2016c.mrt", TABLE_URLS, _text_sha, TABLE_SHA)
    z = zipfile.ZipFile(io.BytesIO(rot))
    files = {n.split("/")[-1][: -len("_rotmod.dat")]: n for n in z.namelist() if n.endswith("_rotmod.dat")}
    meta, rows = [], []
    for line in sorted(tab.decode().splitlines(), key=lambda s: s.split()[:1]):
        p = line.split()
        if len(p) < 19 or not p[1].isdigit() or p[0] not in files:
            continue
        D, eD, inc, einc, Q = float(p[2]), float(p[3]), float(p[5]), float(p[6]), int(p[17])
        if Q >= 3 or inc < 30:
            continue
        a = np.loadtxt(io.BytesIO(z.read(files[p[0]])), ndmin=2)[:, :6]
        a = a[(a[:, 1] > 0) & (a[:, 2] <= 0.1 * a[:, 1])]
        a = a[a[:, 3] * np.abs(a[:, 3]) + 0.5 * a[:, 4] ** 2 + 0.7 * a[:, 5] ** 2 > 0]
        if len(a) >= 2:
            meta.append((D, eD, np.radians(inc), np.radians(einc)))
            rows.append(a)
    return np.array(meta), rows, {"rotmod": src_rot, "table1": src_tab}


class Fit:
    def __init__(self, meta, rows, ml_prior_dex=0.1, laplace=True):
        self.ng = len(rows)
        self.gid = np.concatenate([[k] * len(a) for k, a in enumerate(rows)])
        self.start = np.r_[0, np.cumsum([len(a) for a in rows])[:-1]]
        A = np.vstack(rows)
        self.N = len(A)
        self.R, self.V, self.eV, self.Vg, self.Vd, self.Vb = A.T
        self.D, self.eD, self.I, self.eI = meta.T
        self.sy = ml_prior_dex * np.log(10)
        self.laplace = laplace
        self.var_v = (2 / np.log(10) * self.eV / self.V) ** 2

    def resid(self, P, nu, a0):
        g = self.gid
        Yd = 0.5 * np.exp(self.sy * P[:, 0])
        Yb = 0.7 * np.exp(self.sy * P[:, 1])
        d = np.clip(self.D + self.eD * P[:, 2], 0.2 * self.D, None) / self.D
        inc = np.clip(self.I + self.eI * P[:, 3], np.radians(15), np.radians(90))
        vb2 = self.Vg * np.abs(self.Vg) + Yd[g] * self.Vd**2 + Yb[g] * self.Vb**2
        gbar = np.maximum(vb2, 1e-3) * 1e6 / (self.R * KPC_M)
        gobs = (self.V * np.sin(self.I[g]) / np.sin(inc[g])) ** 2 * 1e6 / (self.R * KPC_M * d[g])
        return np.log10(gobs) - np.log10(gbar * nu(gbar / a0))

    def galaxies(self, nu, a0, sint, P0=None, iterations=25):
        """Vectorised Levenberg-Marquardt over the 4 nuisances of every galaxy."""
        P = np.zeros((self.ng, 4)) if P0 is None else P0.copy()
        var = self.var_v + sint**2
        w = 1 / np.sqrt(var)
        lam = np.full(self.ng, 1e-3)
        add = lambda v: np.add.reduceat(v, self.start)
        cost = lambda P, r: add((r * w) ** 2) + (P**2).sum(1)
        r = self.resid(P, nu, a0)
        c = cost(P, r)
        for _ in range(iterations):
            J = np.empty((self.N, 4))
            for j in range(4):
                Q = P.copy()
                Q[:, j] += 1e-4
                J[:, j] = (self.resid(Q, nu, a0) - r) / 1e-4 * w
            H = np.stack([[add(J[:, i] * J[:, j]) for j in range(4)] for i in range(4)]).transpose(2, 0, 1) + np.eye(4)
            grad = np.stack([add(J[:, j] * r * w) for j in range(4)], 1) + P
            step = np.linalg.solve(H + lam[:, None, None] * np.eye(4), -grad[..., None])[..., 0]
            rn = self.resid(P + step, nu, a0)
            cn = cost(P + step, rn)
            ok = cn < c
            P[ok] += step[ok]
            c[ok] = cn[ok]
            r = self.resid(P, nu, a0)
            lam = np.where(ok, lam / 5, lam * 10)
            if np.abs(step[ok]).max(initial=0) < 1e-5:
                break
        m2 = c.sum() + np.log(var).sum()
        if self.laplace:
            m2 += np.linalg.slogdet(H)[1].sum()
        return m2, P, r

    def best(self, make_nu, theta0):
        """Minimise -2 ln L over (log10 a0, log10 sigma_int, shape parameters)."""
        cache = {}

        def f(th):
            if not (-10.3 < th[0] < -9.6 and -3 < th[1] < -0.7):
                return 1e12
            nu = make_nu(th[2:])
            if nu is None:
                return 1e12
            m2, cache["P"], _ = self.galaxies(nu, 10 ** th[0], 10 ** th[1], cache.get("P"))
            return m2

        o = minimize(f, theta0, method="Nelder-Mead", options=dict(xatol=2e-3, fatol=0.05, maxiter=1500))
        m2, _, r = self.galaxies(make_nu(o.x[2:]), 10 ** o.x[0], 10 ** o.x[1], iterations=60)
        k = 2 + len(o.x[2:])
        return dict(m2=float(m2), k=k, a0=float(10 ** o.x[0]), sint=float(10 ** o.x[1]),
                    shape=[float(v) for v in o.x[2:]], rms=float(np.sqrt(np.mean(r**2))))


def nu_mcgaugh(y):
    return 1 / (1 - np.exp(-np.sqrt(y)))


def nu_simple(y):
    return 0.5 + np.sqrt(0.25 + 1 / y)


def tabulated_nu(mu):
    """Invert x mu(x) = y numerically."""
    x = np.logspace(-6, 4, 1500)
    m = mu(x)
    ly, lv = np.log(x * m), -np.log(m)

    def nu(y):
        l = np.log(y)
        out = np.exp(np.interp(l, ly, lv))
        return np.where(l < ly[0], out * np.exp(-0.5 * (l - ly[0])), out)

    return nu


def _band(arg):
    return np.where(arg < 1, 2 / np.pi * np.arcsin(np.minimum(arg, 1)), 1.0)


def mu_ensemble(x, k, p):
    """Gamma ensemble of 1D chains, normalised so that mu -> x in the deep regime."""
    lu = np.linspace(np.log(1e-4), np.log(60), 900)
    u = np.exp(lu)
    w = u**k * np.exp(-u) / gamma_fn(k)
    w /= w.sum()
    B = 2 / np.pi * np.sum(w * u ** (-p / 2))
    return (_band(x[:, None] / (B * u ** (p / 2))) * w).sum(1)


def make_ensemble(e):
    if not (0.3 < e[0] < 20 and 0.2 < e[1] < 12):
        return None
    return tabulated_nu(lambda x: mu_ensemble(x, e[0], e[1]))


def run_and_return():
    meta, rows, sources = load_sample()
    base = Fit(meta, rows)
    zero = np.zeros((base.ng, 4))
    out = {
        "n_galaxies": base.ng,
        "n_points": base.N,
        "data_sources": sources,
        "rms_dex_no_nuisance_mcgaugh": round(float(np.sqrt(np.mean(base.resid(zero, nu_mcgaugh, 1.2e-10) ** 2))), 4),
    }
    single = tabulated_nu(lambda x: _band(x))
    models = {
        "mcgaugh": (lambda e: nu_mcgaugh, [-9.95, -1.44]),
        "simple": (lambda e: nu_simple, [-9.95, -1.44]),
        "single_band": (lambda e: single, [-10.05, -1.27]),
        "ensemble": (make_ensemble, [-10.05, -1.44, 3.2, 4.2]),
    }
    res = {name: base.best(*m) for name, m in models.items()}
    ref, lnN = res["mcgaugh"], np.log(base.N)
    for name, b in res.items():
        d2, dk = b["m2"] - ref["m2"], b["k"] - ref["k"]
        out[name] = {
            "a0_1e-10": round(b["a0"] / 1e-10, 3),
            "sigma_int_dex": round(b["sint"], 4),
            "rms_dex": round(b["rms"], 4),
            "shape_k_p": [round(v, 2) for v in b["shape"]],
            "delta_m2lnL": round(d2, 1),
            "delta_AIC": round(d2 + 2 * dk, 1),
            "delta_BIC": round(float(d2 + lnN * dk), 1),
        }
    # Robustness of the ensemble-vs-McGaugh comparison
    for label, kwargs in [("ml_prior_0p2dex", dict(ml_prior_dex=0.2)), ("profile_likelihood", dict(laplace=False))]:
        fit = Fit(meta, rows, **kwargs)
        a, b = fit.best(*models["mcgaugh"]), fit.best(*models["ensemble"])
        out[f"delta_AIC_ensemble_{label}"] = round(b["m2"] - a["m2"] + 4, 1)
    return out


if __name__ == "__main__":
    for key, value in run_and_return().items():
        print(f"  {key:<42}: {value}")
