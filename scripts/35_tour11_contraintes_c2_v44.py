#!/usr/bin/env python3
"""Note V44, tour 11 : contraintes sur c2 (CMB, lentillage, BAO) avec un émulateur de CLASS (section 22).

Hors audit. Demande la sortie du script 34 et les données décrites dans scripts/tour11_likelihoods.py.
    python scripts/35_tour11_contraintes_c2_v44.py
Sortie : results/tour11_contraintes_c2_v44.json

1. Émulateur : polynôme de degré 3 en sept paramètres, ajusté sur les calculs exacts, contrôlé sur des points mis de côté.
2. Chaînes (emcee) pour chaque combinaison, c2 libre de signe, puis c2 = 0.
3. Repondération par des calculs exacts pour P et S.
4. Effet de Y_p, réponses de sigma8 et de C_L^phiphi à c2.
"""
import importlib.util
import itertools
import json
import os
import sys

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
import tour11_likelihoods as L  # noqa: E402

_spec = importlib.util.spec_from_file_location("t11train", os.path.join(BASE, "scripts", "34_tour11_entrainement_c2_v44.py"))
T = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(T)
OUT = os.path.join(BASE, "results", "tour11_contraintes_c2_v44.json")
CACHE = os.path.join(os.path.dirname(BASE), "tour11_exact_v44")
VEC = ("cs", "act", "spt", "plik", "joint", "pr4", "pr3", "ltt", "lee", "bao", "der")
AMP = {"cs": 1, "act": 1, "spt": 1, "plik": 1, "ltt": 1, "lee": 2, "joint": 2, "pr4": 2, "pr3": 2, "bao": 0, "der": 0}
EXPO = [e for d in range(4) for e in itertools.combinations_with_replacement(range(7), d)]
SEED = 20261224
COMBOS = {
    "P": ("pr4cmb", "low", "pr4", "bao"),
    "P-L": ("pr4cmb", "low", "bao"),
    "P-B": ("pr4cmb", "low", "pr4"),
    "S": ("pr4cut", "act", "spt", "low", "joint", "bao"),
    "S-L": ("pr4cut", "act", "spt", "low", "bao"),
    "A-L": ("plik", "low", "bao"),
}
# hors plan : ajoutées après coup, signalées comme telles
EXTRA = {"PR4 seul": ("pr4cmb", "low"), "SPA seul": ("pr4cut", "act", "spt", "low"), "A": ("plik", "low", "pr3", "bao"),
         "S-B": ("pr4cut", "act", "spt", "low", "joint")}


def feats(u):
    u = np.atleast_2d(u)
    out = np.ones((len(u), len(EXPO)))
    for j, e in enumerate(EXPO):
        for i in e:
            out[:, j] *= u[:, i]
    return out


def amp(u, kind):
    p = T.CEN + T.HALF * u
    a = np.exp(p[..., 3] - T.CEN[3])
    return np.ones_like(a) if kind == 0 else a * np.exp(-2 * (p[..., 5] - T.CEN[5])) if kind == 1 else a


def load():
    fs = sorted(f for f in os.listdir(T.OUT) if f.endswith(".npz") and ".tmp" not in f)
    U, V = [], {k: [] for k in VEC}
    for f in fs:
        z = np.load(os.path.join(T.OUT, f), allow_pickle=False)
        u = z["u"].copy()
        u[2] = (z["der"][4] - T.CEN[2]) / T.HALF[2]  # 100*theta_s actually computed (shooting tolerance)
        U.append(u)
        for k in VEC:
            V[k].append(z[k])
    return np.array(U), {k: np.array(v) for k, v in V.items()}


class Emu:
    def __init__(self, U, V):
        # points of the inner half box weigh more: this is where the posteriors live
        w = np.where(np.max(np.abs(U), 1) <= 0.5, 1.0, 0.5)[:, None]
        F = feats(U)
        self.n = len(U)
        self.W = {}
        for k in VEC:
            Y = V[k] / amp(U, AMP[k])[:, None]
            if k == "lee":  # low-l EE grows like tau^2: its square root is smooth
                Y = np.sqrt(Y)
            sc = np.std(Y, 0) + 1e-300
            self.W[k] = np.linalg.lstsq(F * w, Y / sc * w, rcond=None)[0] * sc

    def vec(self, k, u, F=None):
        u = np.atleast_2d(u)
        F = feats(u) if F is None else F
        y = F @ self.W[k]
        return (y**2 if k == "lee" else y) * amp(u, AMP[k])[:, None]


class Quad:
    """Gaussian likelihood compressed on the emulator basis: chi2 = v^T M v, v = [1, amp*F/cal_b for each block b]."""

    def __init__(self, like, W, nblock):
        sp = like.sp if nblock > 1 else np.zeros(len(like.y), int)
        R = np.vstack([like.y[None]] + [-np.where(sp == b, W, 0.0) for b in range(nblock)])
        self.M, self.nb = R @ like.prec @ R.T, nblock

    def __call__(self, F, a, cals):
        v = np.hstack([np.ones((len(F), 1))] + [F * (a / c)[:, None] for c in cals])
        return np.einsum("ij,ij->i", v @ self.M, v)


class Like:
    """Vectorised log posterior. Parameters: 7 cosmological (unit box) then the calibrations used by the combination."""
    CAL = {"Apl": (1, 0.0025), "cTE": (1, 0.01), "cEE": (1, 0.01), "Aact": (1, 0.003), "Pact": None, "Tcal": (1, 0.0036), "Ecal": None}

    def __init__(self, emu, parts, bank, fixed_c2=None):
        self.emu, self.parts, self.b, self.fix = emu, parts, bank, fixed_c2
        self.cal = ["Apl"] + (["cTE", "cEE"] if "pr4cmb" in parts or "pr4cut" in parts else [])
        self.cal += (["Aact", "Pact"] if "act" in parts else []) + (["Tcal", "Ecal"] if "spt" in parts else [])
        self.ncos = 7 if fixed_c2 is None else 6
        self.dim = self.ncos + len(self.cal)

    def split(self, x):
        x = np.atleast_2d(x)
        u = x[:, :7] if self.fix is None else np.hstack([x[:, :6], np.full((len(x), 1), (self.fix - T.CEN[6]) / T.HALF[6])])
        return u, {c: x[:, self.ncos + i] for i, c in enumerate(self.cal)}

    def chi2_parts(self, x):
        u, c = self.split(x)
        F, one, b = feats(u), np.ones(len(u)), self.b
        a1, a2, out = amp(u, 1), amp(u, 2), {}
        for p in self.parts:
            if p in ("pr4cmb", "pr4cut"):
                out[p] = b[p](F, a1, [c["Apl"] ** 2, c["cTE"] * c["Apl"] ** 2, c["cEE"] * c["Apl"] ** 2])
            elif p == "plik":
                out[p] = b[p](F, a1, [c["Apl"] ** 2])
            elif p == "act":
                out[p] = b[p](F, a1, [c["Aact"] ** 2 * c["Pact"] ** i for i in range(3)])
            elif p == "spt":
                out[p] = b[p](F, a1, [c["Tcal"] ** 2 * c["Ecal"] ** i for i in range(3)])
            elif p == "low":
                out[p] = -2 * (b["ltt"].loglike(self.emu.vec("ltt", u, F), c["Apl"]) + b["lee"].loglike(self.emu.vec("lee", u, F), c["Apl"]))
            else:
                out[p] = b[p](F, one if p == "bao" else a2, [one])
        return out

    def prior(self, x):
        u, c = self.split(x)
        ok = np.all(np.abs(u) < 1, 1)
        lp = np.zeros(len(u))
        for n in self.cal:
            if self.CAL[n]:
                lp -= 0.5 * ((c[n] - self.CAL[n][0]) / self.CAL[n][1]) ** 2
            else:
                ok &= np.abs(c[n] - 1) < 0.1
        return np.where(ok, lp, -np.inf)

    def __call__(self, x):
        x = np.atleast_2d(x)
        lp = self.prior(x)
        g = np.isfinite(lp)
        if g.any():
            lp[g] -= 0.5 * sum(self.chi2_parts(x[g]).values())
        return np.where(np.isfinite(lp), lp, -np.inf)


def exact_loglike(like, x, v):
    """Same posterior with exact theory vectors v instead of the emulator."""
    u, c = like.split(x)
    c, tot, g = {k: float(z[0]) for k, z in c.items()}, 0.0, like.b["gauss"]
    for p in like.parts:
        if p == "low":
            tot -= 2 * float(like.b["ltt"].loglike(v["ltt"][None], np.array([c["Apl"]]))[0] + like.b["lee"].loglike(v["lee"][None], np.array([c["Apl"]]))[0])
            continue
        k = g[p]
        t = v["cs"][k.keep] if p in ("pr4cmb", "pr4cut") else v[p]
        cal = {"pr4cmb": lambda: k.cal(c["Apl"], c["cTE"], c["cEE"]), "pr4cut": lambda: k.cal(c["Apl"], c["cTE"], c["cEE"]),
               "plik": lambda: k.cal(c["Apl"]), "act": lambda: k.cal(c["Aact"], c["Pact"]), "spt": lambda: k.cal(c["Tcal"], c["Ecal"])}.get(p, lambda: 1.0)()
        tot += L.chi2(k, t, cal)
    return float(like.prior(x)[0]) - 0.5 * tot


def bank(emu):
    g = {"pr4cmb": L.CamSpec(), "act": L.ACT(), "spt": L.SPT(), "plik": L.PlikLite(), "joint": L.JointLensing(), "bao": L.BAO(),
         "pr4": T.likes()["pr4"], "pr3": T.likes()["pr3"]}
    cut = L.CamSpec(cuts=(1000, 600, 600))
    b = {"pr4cmb": Quad(g["pr4cmb"], emu.W["cs"], 3)}
    b["pr4cut"] = Quad(cut, emu.W["cs"][:, cut.keep], 3)
    g["pr4cut"] = cut
    for k in ("act", "spt"):
        b[k] = Quad(g[k], emu.W[k], 3)
    b["plik"] = Quad(type("P", (), {"y": g["plik"].y, "prec": g["plik"].prec})(), emu.W["plik"], 1)
    for k in ("joint", "bao", "pr4", "pr3"):
        b[k] = Quad(g[k], emu.W[k], 1)
    b["ltt"], b["lee"], b["gauss"] = L.LowTT(), L.LowEE(), g
    return b


def best(like, x0s):
    from scipy.optimize import minimize
    s = np.array([0.15] * like.ncos + [0.003] * len(like.cal))
    r = []
    for x0 in x0s:
        z = np.asarray(x0) / s
        for _ in range(3):
            q = minimize(lambda y: -float(like(y * s)[0]) if np.isfinite(like(y * s)[0]) else 1e10, z, method="Powell",
                         options={"xtol": 1e-6, "ftol": 1e-9, "maxiter": 20000})
            z = q.x
        r.append((q.fun, z * s))
    r.sort(key=lambda t: t[0])
    return 2 * r[0][0], r[0][1]


def run(like, nwalk=96, nstep=6000, burn=1500, seed=SEED):
    import emcee
    rng = np.random.default_rng(seed)
    x0 = np.r_[np.zeros(like.ncos), np.ones(len(like.cal))]
    c0, xb = best(like, [x0])
    p0 = xb + rng.normal(size=(nwalk, like.dim)) * np.array([0.02] * like.ncos + [0.001] * len(like.cal))
    s = emcee.EnsembleSampler(nwalk, like.dim, like, vectorize=True,
                              moves=[(emcee.moves.DEMove(), 0.8), (emcee.moves.DESnookerMove(), 0.1), (emcee.moves.StretchMove(), 0.1)])
    s.random_state = np.random.RandomState(seed).get_state()
    s.run_mcmc(p0, nstep)
    tau = s.get_autocorr_time(discard=burn, quiet=True)
    ch = s.get_chain(discard=burn, flat=False)
    c1, xb = best(like, [xb, s.get_chain(flat=True)[np.argmax(s.get_log_prob(flat=True))]])
    m = ch.shape[0] // 2
    split = np.abs(ch[:m].mean((0, 1)) - ch[m:].mean((0, 1))) / ch.std((0, 1))
    return {"x": ch.reshape(-1, like.dim), "lp": s.get_log_prob(discard=burn, flat=True), "best": min(c0, c1), "xbest": xb,
            "tau": float(np.max(tau)), "neff": float(ch.shape[0] * nwalk / np.max(tau)), "split": float(split.max()),
            "edge": float(np.mean(np.any(np.abs(like.split(ch.reshape(-1, like.dim))[0][:, :6]) > 0.97, 1)))}


def stats(a, w=None):
    w = np.ones(len(a)) if w is None else w
    m = np.sum(w * a) / w.sum()
    return float(m), float(np.sqrt(np.sum(w * (a - m) ** 2) / w.sum()))


def quant(a, q, w=None):
    o = np.argsort(a)
    c = np.cumsum((np.ones(len(a)) if w is None else w)[o])
    return float(np.interp(q, (c - 0.5 * c[0]) / c[-1], a[o]))


def summary(like, r, emu, w=None):
    u, c = like.split(r["x"])
    p = T.CEN + T.HALF * u
    d = emu.vec("der", u)
    out = {n.replace("^{10}", "10"): stats(p[:, i], w) for i, n in enumerate(T.NAMES)}
    for i, n in ((0, "h"), (1, "sigma8"), (2, "Omega_m"), (3, "r_drag"), (5, "S8"), (6, "Omega_m_eff")):
        out[n] = stats(d[:, i], w)
    out.update({k: stats(v, w) for k, v in c.items()})
    return out


def c2_summary(c2, w=None):
    m, s = stats(c2, w)
    pos = c2 >= 0
    wp = None if w is None else w[pos]
    return {"mean": m, "sigma": s, "mean_over_sigma": m / s, "upper95_c2_positive": quant(c2[pos], 0.95, wp),
            "upper68_c2_positive": quant(c2[pos], 0.68, wp), "q2.5": quant(c2, 0.025, w), "q97.5": quant(c2, 0.975, w),
            "fraction_below_0": float(np.mean(~pos) if w is None else w[~pos].sum() / w.sum()),
            "fraction_above_2e-3": float(np.mean(c2 > 2e-3) if w is None else w[c2 > 2e-3].sum() / w.sum())}


def exact_vectors(xs, tag, like):
    """Exact CLASS vectors at a list of points, cached on disk, two processes."""
    from multiprocessing import Process
    d = os.path.join(CACHE, tag)
    os.makedirs(d, exist_ok=True)
    u, _ = like.split(xs)

    def job(js):
        for j in js:
            f = os.path.join(d, f"{j:04d}.npz")
            if os.path.exists(f) and np.allclose(np.load(f)["u"], u[j]):
                continue
            np.savez(f, u=u[j], **T.vectors(T.CEN + T.HALF * u[j]))
    ps = [Process(target=job, args=(range(k, len(xs), 2),)) for k in range(2)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    return [dict(np.load(os.path.join(d, f"{j:04d}.npz"))) for j in range(len(xs))]


def emulator_check(U, V, ntest=60):
    """Errors on held-out points, in chi2 units, for points of the inner half box."""
    rng = np.random.default_rng(1)
    inner = np.flatnonzero(np.max(np.abs(U), 1) <= 0.5)
    te = rng.choice(inner, min(ntest, len(inner) // 3), replace=False)
    tr = np.setdiff1d(np.arange(len(U)), te)
    e = Emu(U[tr], {k: v[tr] for k, v in V.items()})
    k, out = {"act": L.ACT(), "spt": L.SPT(), "plik": L.PlikLite(), "cs": L.CamSpec(), "joint": L.JointLensing(), "pr4": T.likes()["pr4"],
              "bao": L.BAO()}, {"n_train": int(len(tr)), "n_test": int(len(te))}
    for n, q in k.items():
        d = e.vec(n, U[te]) - V[n][te]
        x = np.einsum("ij,jk,ik->i", d, q.prec, d)
        out[n] = {"median_chi2_of_error": float(np.median(x)), "max": float(np.max(x))}
    out["sigma8_rms_relative"] = float(np.std(e.vec("der", U[te])[:, 1] / V["der"][te][:, 1] - 1))
    out["lowl_ee_rms_relative"] = float(np.std(e.vec("lee", U[te]) / V["lee"][te] - 1))
    return out


def reweight(name, like, r, n):
    rng = np.random.default_rng(SEED)
    xs = r["x"][rng.choice(len(r["x"]), n, replace=False)]
    v = exact_vectors(xs, name, like)
    d = np.array([exact_loglike(like, x, z) for x, z in zip(xs, v)]) - like(xs)
    w = np.exp(d - d.max())
    c2 = T.CEN[6] + T.HALF[6] * like.split(xs)[0][:, 6]
    m0, m1 = stats(c2)[0], stats(c2, w)[0]
    # shift of the mean by reweighting: covariance estimate over the full chain is less noisy than the small sample
    b = np.cov(c2, d)[0, 1]
    return {"n": n, "delta_lnL_mean": float(d.mean()), "delta_lnL_std": float(d.std()), "ess": float(w.sum() ** 2 / (w**2).sum()),
            "c2_mean_sample": m0, "c2_mean_reweighted": m1, "c2_shift_first_order": float(b), "c2_sigma_reweighted": stats(c2, w)[1]}


def responses(par):
    """Exact responses to c2 at fixed other parameters (h fixed), plus Y_p with G_cos or G_N."""
    h = float(T.vectors(par)["der"][0])
    base = {k: v for k, v in zip(T.NAMES, par)}

    def go(c2, **kw):
        from classy import Class  # noqa: F401
        s, c = T.spectra(np.r_[par[:6], c2], **kw)
        l = np.arange(100, 401)
        o = {"sigma8": c.sigma8(), "pp": s["pp"][l], "Yp": float(c.get_current_derived_parameters(["YHe"])["YHe"]), "h": c.h()}
        c.struct_cleanup()
        return o
    out, d = {"at": {k: float(v) for k, v in base.items()}, "h_fixed": h}, 0.003
    save = T.NAMES
    T.NAMES = tuple("h" if n == "100*theta_s" else n for n in save)
    p0 = np.array(par, float)
    p0[2] = h
    try:
        old = par.copy()
        par[:] = p0
        a, b, m = go(0.0), go(d), go(-d)
        n = go(d, khronon_bbn="no")
        par[:] = old
    finally:
        T.NAMES = save
    out["dlnsigma8_dc2_fixed_h"] = float(np.log(b["sigma8"] / m["sigma8"]) / (2 * d))
    r = np.log(b["pp"] / m["pp"]) / (2 * d)
    out["dlnCphiphi_dc2_fixed_h_L100_400"] = {"mean": float(r.mean()), "min": float(r.min()), "max": float(r.max())}
    out["Yp"] = {"c2_0": a["Yp"], "c2_0.003_G_cos": b["Yp"], "c2_0.003_G_N": n["Yp"]}
    x, y = go(d), go(-d)
    out["dlnsigma8_dc2_fixed_theta_s"] = float(np.log(x["sigma8"] / y["sigma8"]) / (2 * d))
    r = np.log(x["pp"] / y["pp"]) / (2 * d)
    out["dlnCphiphi_dc2_fixed_theta_s_L100_400"] = {"mean": float(r.mean()), "min": float(r.min()), "max": float(r.max())}
    return out


def yp_effect(like, r, emu, U, n=40):
    """Shift of c2 when Y_p is computed with G_N instead of G_cos: first order, from exact differences of vectors."""
    rng = np.random.default_rng(SEED + 1)
    xs = r["x"][rng.choice(len(r["x"]), n, replace=False)]
    v1 = exact_vectors(xs, "yp_gcos", like)
    save = dict(T.PREC)
    T.PREC["khronon_bbn"] = "no"
    try:
        v0 = exact_vectors(xs, "yp_gn", like)
    finally:
        T.PREC.clear()
        T.PREC.update(save)
    d = np.array([exact_loglike(like, x, b) - exact_loglike(like, x, a) for x, a, b in zip(xs, v1, v0)])
    c2 = T.CEN[6] + T.HALF[6] * like.split(xs)[0][:, 6]
    w = np.exp(d - d.max())
    return {"n": n, "delta_lnL_std": float(d.std()), "c2_shift": float(stats(c2, w)[0] - stats(c2)[0]),
            "c2_shift_in_sigma": float((stats(c2, w)[0] - stats(c2)[0]) / stats(c2)[1])}


def main(quick=False):
    U, V = load()
    print("modèles exacts :", len(U), flush=True)
    out = {"script": "scripts/35_tour11_contraintes_c2_v44.py", "n_models": len(U), "emulator_check": emulator_check(U, V)}
    print(json.dumps(out["emulator_check"], indent=1), flush=True)
    emu = Emu(U, V)
    b = bank(emu)
    out["combos"], runs = {}, {}
    todo = dict(COMBOS, **({} if quick else EXTRA))
    for name, parts in todo.items():
        res = {"parts": parts, "planned": name in COMBOS}
        lk = Like(emu, parts, b)
        r = run(lk, nstep=2500 if quick else 8000, burn=800 if quick else 2000)
        l0 = Like(emu, parts, b, fixed_c2=0.0)
        r0 = run(l0, nstep=1500 if quick else 4000, burn=500 if quick else 1000)
        runs[name] = (lk, r)
        c2 = T.CEN[6] + T.HALF[6] * lk.split(r["x"])[0][:, 6]
        res["c2"] = c2_summary(c2)
        res["c2"]["delta_chi2_best"] = float(r0["best"] - r["best"])
        res["c2"]["best_fit"] = float(T.CEN[6] + T.HALF[6] * lk.split(r["xbest"])[0][0, 6])
        res["chain"] = {k: r[k] for k in ("tau", "neff", "split", "edge")}
        res["free_c2"], res["lcdm"] = summary(lk, r, emu), summary(l0, r0, emu)
        p1, p0 = lk.chi2_parts(r["xbest"]), l0.chi2_parts(r0["xbest"])
        res["chi2_best_free_c2"], res["chi2_best_lcdm"] = {k: float(v[0]) for k, v in p1.items()}, {k: float(v[0]) for k, v in p0.items()}
        out["combos"][name] = res
        f, z = res["free_c2"], res["lcdm"]
        print(name, {k: round(v, 5) for k, v in res["c2"].items()}, "| H0", [round(100 * x, 2) for x in f["h"] + z["h"]],
              "| S8", [round(x, 4) for x in f["S8"] + z["S8"]], res["chain"], flush=True)
    if not quick:
        out["exact_reweighting"] = {n: reweight(n, *runs[n], 120) for n in ("P", "S")}
        print(json.dumps(out["exact_reweighting"], indent=1), flush=True)
        out["Yp"] = yp_effect(*runs["P"], emu, U)
        print(json.dumps(out["Yp"]), flush=True)
        lk, r = runs["P"]
        par = T.CEN + T.HALF * lk.split(r["xbest"])[0][0]
        par[6] = 0.0
        out["responses"] = responses(par)
        print(json.dumps(out["responses"], indent=1), flush=True)
    with open(OUT if not quick else "/tmp/tour11_quick.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main("--quick" in sys.argv)
