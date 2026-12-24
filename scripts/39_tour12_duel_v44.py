#!/usr/bin/env python3
"""Note V44, tour 12 : neutrinos libres, contrôle A_L, duel c2 contre w0wa (section 24).

Hors audit. Demande la sortie du script 37.
    python scripts/39_tour12_duel_v44.py
Sortie : results/tour12_duel_v44.json

A. Contrôle des émulateurs.  B. Meilleurs ajustements (modèles x données x neutrinos).  C. Chaînes.
D. Recalcul exact des ajustements décisifs.  E. Affirmations de Gemini.  F. Biais d'une phase phi = 1 (alpha moyen).
"""
import importlib.util
import itertools
import json
import os
import sys
import time

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C11 = _load("t11c2", "35_tour11_contraintes_c2_v44.py")
T = _load("t12train", "37_tour12_entrainement_v44.py")
import tour12_likelihoods as G  # noqa: E402

L = T.L
OUT = os.path.join(BASE, "results", "tour12_duel_v44.json")
CHAINDIR = os.path.join(os.path.dirname(BASE), "tour12_chaines_v44")
VEC = ("cs", "act", "spt", "joint", "joint0", "pr4", "pr40", "ltt", "lee", "bao", "der", "fap", "geo_sf", "geo_bao", "fs8_sdss", "fs8_grid")
AMP = {"cs": 1, "act": 1, "spt": 1, "ltt": 1, "lee": 2, "joint": 2, "joint0": 2, "pr4": 2, "pr40": 2}
SEED = 20261225
CAL = {"Apl": (1, 0.0025), "cTE": (1, 0.01), "cEE": (1, 0.01), "Aact": (1, 0.003), "Pact": None, "Tcal": (1, 0.0036), "Ecal": None}
# model : family, free extra parameters, fixed extra parameters, variant of A_L
MODELS = {
    "LCDM": ("c2", (), {"c2_khronon": 0.0, "A_L": 1.0}, ""), "c2": ("c2", ("c2_khronon",), {"A_L": 1.0}, ""),
    "AL_a": ("c2", ("A_L",), {"c2_khronon": 0.0}, "a"), "AL_b": ("c2", ("A_L",), {"c2_khronon": 0.0}, "b"),
    "c2+AL_a": ("c2", ("c2_khronon", "A_L"), {}, "a"), "c2+AL_b": ("c2", ("c2_khronon", "A_L"), {}, "b"),
    "w0wa": ("w", ("w_p", "wa_fld"), {}, ""),
}
BASEDATA = {"P": ("pr4cmb", "low", "pr4", "bao"), "S": ("pr4cut", "act", "spt", "low", "joint", "bao")}
MNU = {"fixe": (0.06, 0.06), "libre": (0.0, 0.36), "oscillations": (0.06, 0.36)}


class Emu:
    def __init__(self, fam, sel=None):
        d = os.path.join(T.OUT, fam)
        fs = sorted(f for f in os.listdir(d) if f.endswith(".npz") and ".tmp" not in f)
        U, V = [], {k: [] for k in VEC}
        for f in fs:
            z = np.load(os.path.join(d, f), allow_pickle=False)
            u = z["u"].copy()
            u[2] = (z["der"][4] - T.CEN[fam][2]) / T.HALF[fam][2]
            U.append(u)
            for k in VEC:
                V[k].append(z[k])
        self.fam, self.U, self.V = fam, np.array(U), {k: np.array(v) for k, v in V.items()}
        self.expo = [e for n in range(4) for e in itertools.combinations_with_replacement(range(9), n)]
        if fam == "w":  # the dark energy pair needs higher powers
            self.expo += [e for n in (4, 5) for e in itertools.combinations_with_replacement((6, 7), n)]
        self.fit(np.arange(len(U)) if sel is None else sel)

    def feats(self, u):
        u = np.atleast_2d(u)
        out = np.ones((len(u), len(self.expo)))
        for j, e in enumerate(self.expo):
            for i in e:
                out[:, j] *= u[:, i]
        return out

    def amp(self, u, kind):
        p = T.CEN[self.fam] + T.HALF[self.fam] * u
        a = np.exp(p[..., 3] - T.CEN[self.fam][3])
        return np.ones_like(a) if kind == 0 else a * np.exp(-2 * (p[..., 5] - T.CEN[self.fam][5])) if kind == 1 else a

    def fit(self, sel):
        U = self.U[sel]
        inner = (np.max(np.abs(U[:, :8]), 1) <= 0.5) & (U[:, 8] <= 0)
        w, F, self.W = np.where(inner, 1.0, 0.5)[:, None], self.feats(U), {}
        for k in VEC:
            Y = self.V[k][sel] / self.amp(U, AMP.get(k, 0))[:, None]
            Y = np.sqrt(Y) if k == "lee" else Y
            sc = np.std(Y, 0) + 1e-300
            self.W[k] = np.linalg.lstsq(F * w, Y / sc * w, rcond=None)[0] * sc

    def vec(self, k, u, F=None):
        u = np.atleast_2d(u)
        y = (self.feats(u) if F is None else F) @ self.W[k]
        return (y**2 if k == "lee" else y) * self.amp(u, AMP.get(k, 0))[:, None]

    def check(self, n=50):
        inner = np.flatnonzero((np.max(np.abs(self.U[:, :8]), 1) <= 0.5) & (self.U[:, 8] <= 0))
        te = np.random.default_rng(1).choice(inner, min(n, len(inner) // 4), replace=False)
        self.fit(np.setdiff1d(np.arange(len(self.U)), te))
        k = {"cs": BANK["pr4cmb"], "act": BANK["act"], "spt": BANK["spt"], "joint": BANK["joint"], "pr4": BANK["pr4"], "bao": BANK["bao"]}
        out = {"n_models": len(self.U), "n_test": int(len(te)), "n_terms": len(self.expo)}
        for m, q in k.items():
            d = self.vec(m, self.U[te]) - self.V[m][te]
            x = np.einsum("ij,ij->i", d @ q.prec, d)
            out[m] = {"median_chi2_of_error": float(np.median(x)), "max": float(x.max())}
        for m in ("fap", "fs8_grid", "lee"):
            out[m + "_rms_relative"] = float(np.std(self.vec(m, self.U[te]) / self.V[m][te] - 1))
        self.fit(np.arange(len(self.U)))
        return out


class Quad:
    """chi2 = |A v|^2 with v = [1, amp F / cal_b per block]; A is compressed by a singular value decomposition."""

    def __init__(self, y, prec, sp, W, nb):
        self.nb = nb
        R = np.vstack([y[None]] + [-np.where(sp == b, W, 0.0) for b in range(nb)])
        Lc = np.linalg.cholesky((prec + prec.T) / 2)
        u, s, vt = np.linalg.svd(np.linalg.qr((R @ Lc).T, mode="r"), full_matrices=False)
        k = s > 1e-5
        self.A = (s[k, None] * vt[k]).T

    def __call__(self, F, a, cals):
        v = np.hstack([np.ones((len(F), 1))] + [F * (a / c)[:, None] for c in cals])
        r = v @ self.A
        return np.einsum("ij,ij->i", r, r)


BANK, QUADS, EMU = {}, {}, {}


def setup():
    fid = dict(np.load(os.path.join(T.OUT, "fiducial.npz"), allow_pickle=False))
    BANK.update(pr4cmb=L.CamSpec(), pr4cut=L.CamSpec(cuts=(1000, 600, 600)), act=L.ACT(), spt=L.SPT(), joint=T.T11.likes()["joint"],
                pr4=T.T11.likes()["pr4"], bao=L.BAO(), gd=G.ShapeFit(fid), gs=G.SDSS(), sn=G.Supernovae(), ltt=L.LowTT(), lee=L.LowEE())
    BANK["s8"] = G.load_yaml()["s8_weak_lensing"]
    for fam in ("c2", "w"):
        e = EMU[fam] = Emu(fam)
        q = QUADS[fam] = {}
        z = lambda n: np.zeros(n, int)  # noqa: E731
        q["pr4cmb"] = Quad(BANK["pr4cmb"].y, BANK["pr4cmb"].prec, BANK["pr4cmb"].sp, e.W["cs"], 3)
        c = BANK["pr4cut"]
        q["pr4cut"] = Quad(c.y, c.prec, c.sp, e.W["cs"][:, c.keep], 3)
        for k in ("act", "spt"):
            q[k] = Quad(BANK[k].y, BANK[k].prec, BANK[k].sp, e.W[k], 3)
        for k, b in (("joint", "joint"), ("joint0", "joint"), ("pr4", "pr4"), ("pr40", "pr4"), ("bao", "bao")):
            q[k] = Quad(BANK[b].y, BANK[b].prec, z(len(BANK[b].y)), e.W[k], 1)
        q["gs"] = Quad(BANK["gs"].y, BANK["gs"].prec, z(4), e.W["fs8_sdss"], 1)


class Like:
    """Vectorised -2 ln P. Free parameters: 6 cosmological, extras of the model, neutrino mass (unless fixed), calibrations."""

    def __init__(self, model, data, mnu):
        self.model, self.data, self.mnu = model, data, mnu
        self.fam, self.ext, self.fixed, self.var = MODELS[model]
        self.names = list(T.NAMES[self.fam])
        self.free = [i for i, n in enumerate(self.names) if i < 6 or n in self.ext or (n == "sum_mnu" and mnu != "fixe")]
        self.u0 = np.zeros(9)
        for n, v in dict(self.fixed, sum_mnu=0.06).items():
            if n in self.names:
                i = self.names.index(n)
                self.u0[i] = (v - T.CEN[self.fam][i]) / T.HALF[self.fam][i]
        self.cal = ["Apl", "cTE", "cEE"] + (["Aact", "Pact"] if "act" in data else []) + (["Tcal", "Ecal"] if "spt" in data else [])
        self.n, self.dim = len(self.free), len(self.free) + len(self.cal)
        self.lo, self.hi = -np.ones(9), np.ones(9)
        i = self.names.index("sum_mnu")
        self.lo[i], self.hi[i] = ((np.array(MNU[mnu]) - T.CEN[self.fam][i]) / T.HALF[self.fam][i]) if mnu != "fixe" else (-1, 1)
        if self.fam == "w":
            self.lo[7] = (-3.0 - T.CEN["w"][7]) / T.HALF["w"][7]

    def split(self, x):
        x = np.atleast_2d(x)
        u = np.tile(self.u0, (len(x), 1))
        u[:, self.free] = x[:, :self.n]
        return u, {c: x[:, self.n + i] for i, c in enumerate(self.cal)}

    def par(self, u):
        return dict(zip(self.names, (T.CEN[self.fam] + T.HALF[self.fam] * np.atleast_2d(u)).T))

    def extra(self, k, der, p, obs):
        """Terms that are not compressed: growth from DESI, weak lensing S8, supernovae. obs(name) returns a theory vector."""
        if k == "gd":
            r = BANK["gd"].y - BANK["gd"].theory(obs("fap"), obs("geo_sf"), obs("geo_bao"))
            return np.einsum("ij,jk,ik->i", r, BANK["gd"].prec, r)
        if k in ("wl", "wl6"):
            m, s = BANK["s8"]["kids_legacy_des_y3" if k == "wl" else "des_y6_3x2pt"]
            return ((der[:, 5] - m) / s) ** 2
        w0, wa = (p["w_p"] - T.WP * p["wa_fld"], p["wa_fld"]) if self.fam == "w" else (np.full(len(der), -1.0), np.zeros(len(der)))
        return np.array([BANK["sn"].chi2(o, a, b) for o, a, b in zip(der[:, 6], w0, wa)])

    def parts(self, x):
        u, c = self.split(x)
        e, q = EMU[self.fam], QUADS[self.fam]
        F, one, out = e.feats(u), np.ones(len(u)), {}
        a1, a2 = e.amp(u, 1), e.amp(u, 2)
        for k in self.data:
            if k in ("pr4cmb", "pr4cut"):
                out[k] = q[k](F, a1, [c["Apl"] ** 2, c["cTE"] * c["Apl"] ** 2, c["cEE"] * c["Apl"] ** 2])
            elif k == "act":
                out[k] = q[k](F, a1, [c["Aact"] ** 2 * c["Pact"] ** i for i in range(3)])
            elif k == "spt":
                out[k] = q[k](F, a1, [c["Tcal"] ** 2 * c["Ecal"] ** i for i in range(3)])
            elif k == "low":
                out[k] = -2 * (BANK["ltt"].loglike(e.vec("ltt", u, F), c["Apl"]) + BANK["lee"].loglike(e.vec("lee", u, F), c["Apl"]))
            elif k in ("joint", "pr4"):
                out[k] = q[k + ("0" if self.var == "b" else "")](F, a2, [one])
            elif k in ("bao", "gs"):
                out[k] = q[k](F, one, [one])
            else:
                out[k] = self.extra(k, e.vec("der", u, F), self.par(u), lambda n: e.vec(n, u, F))
        return out

    def prior(self, x):
        u, c = self.split(x)
        ok, lp = np.all((u[:, self.free] >= self.lo[self.free]) & (u[:, self.free] <= self.hi[self.free]), 1), np.zeros(len(u))
        for n in self.cal:
            if CAL[n]:
                lp -= 0.5 * ((c[n] - CAL[n][0]) / CAL[n][1]) ** 2
            else:
                ok &= np.abs(c[n] - 1) < 0.1
        return np.where(ok, lp, -np.inf)

    def __call__(self, x):
        x = np.atleast_2d(x)
        lp = self.prior(x)
        g = np.isfinite(lp)
        if g.any():
            lp[g] -= 0.5 * sum(self.parts(x[g]).values())
        return np.where(np.isfinite(lp), lp, -np.inf)

    def exact(self, x):
        """-2 ln P with exact CLASS vectors."""
        u, c = self.split(x)
        c, p = {k: float(v[0]) for k, v in c.items()}, T.CEN[self.fam] + T.HALF[self.fam] * u[0]
        v, tot = T.vectors(self.fam, p, float(np.load(os.path.join(T.OUT, "fiducial.npz"))["rd"])), -2 * float(self.prior(x)[0])
        for k in self.data:
            if k in ("pr4cmb", "pr4cut"):
                tot += L.chi2(BANK[k], v["cs"][BANK[k].keep], BANK[k].cal(c["Apl"], c["cTE"], c["cEE"]))
            elif k == "act":
                tot += L.chi2(BANK[k], v[k], BANK[k].cal(c["Aact"], c["Pact"]))
            elif k == "spt":
                tot += L.chi2(BANK[k], v[k], BANK[k].cal(c["Tcal"], c["Ecal"]))
            elif k == "low":
                A = np.array([c["Apl"]])
                tot -= 2 * float(BANK["ltt"].loglike(v["ltt"][None], A)[0] + BANK["lee"].loglike(v["lee"][None], A)[0])
            elif k in ("joint", "pr4"):
                tot += L.chi2(BANK[k], v[k + ("0" if self.var == "b" else "")])
            elif k == "bao":
                tot += L.chi2(BANK[k], v[k])
            elif k == "gs":
                tot += L.chi2(BANK[k], v["fs8_sdss"])
            else:
                tot += float(self.extra(k, v["der"][None], self.par(u), lambda n: v[n][None])[0])
        return tot


def optimise(like, starts):
    """Bounded quasi-Newton in scaled variables, restarted, then polished by Powell."""
    from scipy.optimize import minimize
    s = np.array([0.1] * like.n + [0.003] * len(like.cal))
    lo, hi = np.r_[like.lo[like.free], np.full(len(like.cal), 0.92)] / s, np.r_[like.hi[like.free], np.full(len(like.cal), 1.08)] / s

    def f(y):
        v = -2 * float(like(np.clip(y, lo, hi) * s)[0])
        return v if np.isfinite(v) else 1e10

    def grad(y):
        h = 1e-3
        P = np.clip(np.vstack([y + h * np.eye(len(y)), y - h * np.eye(len(y))]), lo, hi)
        v = -2 * like(P * s)
        d = P[:len(y)].diagonal() - P[len(y):].diagonal()
        return (v[:len(y)] - v[len(y):]) / d
    best = (np.inf, None)
    for x0 in starts:
        y = np.clip(np.asarray(x0) / s, lo, hi)
        for _ in range(4):
            r = minimize(f, y, jac=grad, method="L-BFGS-B", bounds=list(zip(lo, hi)), options={"maxiter": 500, "ftol": 1e-13, "gtol": 1e-6})
            y = r.x
        r = minimize(f, y, method="Powell", bounds=list(zip(lo, hi)), options={"xtol": 1e-5, "ftol": 1e-10, "maxiter": 3000})
        y = r.x if r.fun < f(y) else y
        if f(y) < best[0]:
            best = (f(y), y * s)
    return best


def start(like, x=None, other=None):
    """Default start, or the best fit of another model with the same data."""
    out = np.r_[np.zeros(like.n), np.ones(len(like.cal))]
    if x is not None:
        u, c = other.split(x)
        full = np.zeros(9)
        p = dict(zip(other.names, T.CEN[other.fam] + T.HALF[other.fam] * u[0]))
        p.setdefault("c2_khronon", 0.0), p.setdefault("A_L", 1.0), p.setdefault("w_p", -1.0), p.setdefault("wa_fld", 0.0)
        full = (np.array([p[n] for n in like.names]) - T.CEN[like.fam]) / T.HALF[like.fam]
        out[:like.n] = np.clip(full, like.lo, like.hi)[like.free]
        for i, n in enumerate(like.cal):
            out[like.n + i] = c[n][0] if n in c else 1.0
    return out


def describe(like, x):
    u, _ = like.split(x)
    e = EMU[like.fam]
    d, p = e.vec("der", u)[0], {k: float(v[0]) for k, v in like.par(u).items()}
    r = {k: p[k] for k in ("c2_khronon", "A_L", "sum_mnu", "tau_reio") if k in p}
    if like.fam == "w":
        r.update(w0=p["w_p"] - T.WP * p["wa_fld"], wa=p["wa_fld"])
    return {**r, "H0": 100 * d[0], "sigma8": d[1], "Omega_m": d[2], "S8": d[5], "chi2": {k: float(v[0]) for k, v in like.parts(x).items()}}


def chain(like, x0, nwalk=100, nstep=12000, burn=3000):
    import emcee
    rng = np.random.default_rng(SEED)
    w = np.array([0.03] * like.n + [0.001] * len(like.cal))
    p0 = x0 + np.abs(rng.normal(size=(nwalk, like.dim))) * w * np.where(x0 < np.r_[like.hi[like.free], np.full(len(like.cal), 9)] - 0.2, 1, -1)
    s = emcee.EnsembleSampler(nwalk, like.dim, like, vectorize=True,
                              moves=[(emcee.moves.DEMove(), 0.8), (emcee.moves.DESnookerMove(), 0.1), (emcee.moves.StretchMove(), 0.1)])
    s.random_state = np.random.RandomState(SEED).get_state()
    s.run_mcmc(p0, nstep)
    tau = float(np.max(s.get_autocorr_time(discard=burn, quiet=True)))
    x = s.get_chain(discard=burn, thin=5, flat=True)
    return x, s.get_log_prob(discard=burn, thin=5, flat=True), {"tau": tau, "neff": nwalk * (nstep - burn) / tau}


def chain_summary(like, x, info):
    u, _ = like.split(x)
    p, d = like.par(u), EMU[like.fam].vec("der", u)
    st, q = C11.stats, C11.quant
    out = {"chain": info, "S8": st(d[:, 5]), "sigma8": st(d[:, 1]), "Omega_m": st(d[:, 2]), "H0": st(100 * d[:, 0])}
    if "c2_khronon" in like.ext:
        out["c2"] = C11.c2_summary(p["c2_khronon"])
    if "A_L" in like.ext:
        m, s = st(p["A_L"])
        out["A_L"] = {"mean": m, "sigma": s, "n_sigma_from_1": (m - 1) / s}
    if like.fam == "w":
        out["w0"], out["wa"] = st(p["w_p"] - T.WP * p["wa_fld"]), st(p["wa_fld"])
    if like.mnu != "fixe":
        m = p["sum_mnu"]
        out["mnu_95"] = q(m, 0.95)
        if "c2_khronon" in like.ext:
            pos = p["c2_khronon"] >= 0
            out["mnu_95_c2_positive"] = q(m[pos], 0.95)
            o = m >= 0.06
            out["oscillations"] = dict(C11.c2_summary(p["c2_khronon"][o]), fraction=float(o.mean()), mnu_95_c2_positive=q(m[pos & o], 0.95))
    edge = np.abs(u[:, like.free]) > 0.97
    if like.mnu != "fixe":
        edge = edge[:, :-1]
    out["edge_fraction"] = float(edge.any(1).mean())
    return out


GROWTH = {"P+G": BASEDATA["P"] + ("gd",), "P+Gs": BASEDATA["P"] + ("gs",)}
DATA = dict(BASEDATA, **GROWTH, **{
    "P+G+W": GROWTH["P+G"] + ("wl",), "P+Gs+W": GROWTH["P+Gs"] + ("wl",), "P+G+W6": GROWTH["P+G"] + ("wl6",),
    "P+Gs+W6": GROWTH["P+Gs"] + ("wl6",), "P+G+SN": GROWTH["P+G"] + ("sn",), "S+G": BASEDATA["S"] + ("gd",)})
PLAN = {"P": list(MODELS), "S": list(MODELS)}
PLAN.update({k: ["LCDM", "c2", "w0wa"] for k in DATA if k not in PLAN})
EXACT = [("P", "fixe", m) for m in ("LCDM", "c2", "AL_a", "AL_b")] + [("S", "fixe", m) for m in ("LCDM", "c2", "AL_a", "AL_b")]
EXACT += [(d, "libre", m) for d in ("P", "P+G", "P+Gs", "P+G+W") for m in ("LCDM", "c2", "w0wa")]
CHAINS = [("P", "fixe", "c2"), ("P", "libre", "LCDM"), ("P", "libre", "c2"), ("P", "libre", "w0wa"), ("P", "fixe", "AL_a"), ("P", "fixe", "AL_b"),
          ("P", "fixe", "c2+AL_a"), ("P", "fixe", "c2+AL_b"), ("P+G", "libre", "c2"), ("P+G", "libre", "w0wa"), ("P+Gs", "libre", "c2"),
          ("S", "libre", "LCDM"), ("S", "libre", "c2"), ("S", "fixe", "AL_a"), ("S", "fixe", "AL_b"), ("S", "fixe", "c2+AL_a"), ("S", "fixe", "c2+AL_b")]


def fits(out):
    best = {}
    for d, models in PLAN.items():
        for nu in MNU:
            if d in ("P+Gs+W", "P+Gs+W6", "P+G+W6", "P+G+SN", "S+G") and nu == "oscillations":
                continue
            r = {}
            for m in models:
                lk = Like(m, DATA[d], nu)
                st = [start(lk)]
                for (dd, nn, mm), (x, _) in list(best.items())[-40:]:  # nearby best fits: same model elsewhere, or a nested model here
                    if (mm == m and dd in ("P", "S", d)) or (dd == d and nn == nu):
                        st.append(start(lk, x, Like(mm, DATA[dd], nn)))
                v, x = optimise(lk, st[:1] + st[-3:])
                best[(d, nu, m)] = (x, v)
                r[m] = {"minus2lnP": v, **describe(lk, x)}
            ref = r["LCDM"]["minus2lnP"]
            for m in r:
                r[m]["gain_over_lcdm"] = ref - r[m]["minus2lnP"]
            if "w0wa" in r:
                r["delta_c2_minus_w0wa"] = r["c2"]["minus2lnP"] - r["w0wa"]["minus2lnP"]
            out.setdefault(d, {})[nu] = r
            print(d, nu, {m: round(r[m]["gain_over_lcdm"], 2) for m in models}, "c2 - w0wa", round(r.get("delta_c2_minus_w0wa", np.nan), 2), flush=True)
    return best


def claims(best):
    """Gemini's statements, at the best fits of c2 and w0wa on P with free neutrino masses (and on P + G)."""
    out = {}
    for d in ("P", "P+G"):
        o, e = {}, {}
        for m in ("c2", "w0wa"):
            lk = Like(m, DATA[d], "libre")
            u, _ = lk.split(best[(d, "libre", m)][0])
            e[m] = EMU[lk.fam]
            o[m] = {"fs8": e[m].vec("fs8_grid", u)[0], "der": e[m].vec("der", u)[0], "p": {k: float(v[0]) for k, v in lk.par(u).items()}}
        ratio = o["c2"]["fs8"] / o["w0wa"]["fs8"] - 1
        sn, z = BANK["sn"], np.array([0.05, 0.4, 0.6, 0.8, 1.0])
        p = o["w0wa"]["p"]
        mu = {"c2": 5 * np.log10(sn.dm(z, o["c2"]["der"][6])), "w0wa": 5 * np.log10(sn.dm(z, o["w0wa"]["der"][6], p["w_p"] - T.WP * p["wa_fld"], p["wa_fld"]))}
        dmu = (mu["c2"] - mu["w0wa"]) - (mu["c2"] - mu["w0wa"])[0]
        out[d] = {"z": T.ZGRID.tolist(), "fs8_c2_over_w0wa_minus_1": ratio.tolist(), "fs8_ratio_1.2_over_0.3": {m: float(o[m]["fs8"][9] / o[m]["fs8"][3]) for m in o},
                  "S8": {m: float(o[m]["der"][5]) for m in o}, "Omega_m": {m: float(o[m]["der"][2]) for m in o},
                  "delta_mu_z": z[1:].tolist(), "delta_mu_anchored_at_0.05": dmu[1:].tolist()}
    return out


def alpha_bias(sigma_c2, slope=7.5, om=0.30, alpha1=2.0, zon=3.0):
    """Upper bound (Voigt) on the effect of phi = 1 patches filling a volume fraction f1: G_eff = G_N/(1 - f1 alpha1/2) at z < zon."""
    from scipy.integrate import solve_ivp

    def growth(f1):
        def rhs(x, y):
            a = np.exp(x)
            E2 = om * a**-3 + 1 - om
            omz = om * a**-3 / E2
            g = 1 / (1 - f1 * alpha1 / 2) if 1 / a - 1 < zon else 1.0
            return [y[1], -(2 - 1.5 * omz) * y[1] + 1.5 * omz * g * y[0]]
        a0 = 1e-2
        s = solve_ivp(rhs, (np.log(a0), 0), [a0, a0], rtol=1e-9, atol=1e-12, max_step=0.02)
        return s.y[0, -1]
    f = np.array([1e-4, 2e-3, 3e-3, 1e-2, 3e-2, 1e-1])
    d0 = growth(0.0)
    d = np.array([np.log(growth(x) / d0) for x in f])
    c2 = d / slope
    return {"alpha1": alpha1, "z_on": zon, "f1": f.tolist(), "dlnsigma8": d.tolist(), "equivalent_c2": c2.tolist(), "in_sigma_of_c2": (c2 / sigma_c2).tolist(),
            "f1_for_half_sigma": float(np.interp(0.5 * sigma_c2, c2, f))}


def main():
    t0 = time.time()
    setup()
    out = {"script": "scripts/39_tour12_duel_v44.py", "A_emulators": {f: EMU[f].check() for f in EMU}}
    print(json.dumps(out["A_emulators"], indent=1), round(time.time() - t0), "s", flush=True)
    out["B_best_fits"] = {}
    best = fits(out["B_best_fits"])
    print("ajustements faits", round(time.time() - t0), "s", flush=True)
    out["E_claims"] = claims(best)
    print(json.dumps(out["E_claims"], indent=1), flush=True)
    out["C_chains"] = {}
    os.makedirs(CHAINDIR, exist_ok=True)
    for d, nu, m in CHAINS:
        lk = Like(m, DATA[d], nu)
        x, lp, info = chain(lk, best[(d, nu, m)][0])
        np.savez(os.path.join(CHAINDIR, f"{d}_{nu}_{m}.npz"), x=x, lp=lp)
        r = out["C_chains"].setdefault(d, {}).setdefault(nu, {})[m] = chain_summary(lk, x, info)
        print(d, nu, m, json.dumps({k: v for k, v in r.items() if k not in ("H0", "sigma8")}), round(time.time() - t0), "s", flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
    out["D_exact"] = {}
    for d, nu, m in EXACT:
        lk = Like(m, DATA[d], nu)
        x, v = best[(d, nu, m)]
        out["D_exact"].setdefault(d, {}).setdefault(nu, {})[m] = {"emulator": v, "exact": lk.exact(x)}
    for d, a in out["D_exact"].items():
        for nu, r in a.items():
            r["exact_gain_over_lcdm"] = {m: r["LCDM"]["exact"] - r[m]["exact"] for m in list(r) if m != "LCDM"}
            if "w0wa" in r:
                r["exact_delta_c2_minus_w0wa"] = r["c2"]["exact"] - r["w0wa"]["exact"]
            print("exact", d, nu, r, flush=True)
    out["F_alpha"] = alpha_bias(out["C_chains"]["P"]["fixe"]["c2"]["c2"]["sigma"])
    print(json.dumps(out["F_alpha"]), flush=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print("fini", round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
