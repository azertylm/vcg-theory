#!/usr/bin/env python3
"""Note V99, tour 49, volet A : les escaliers du tour 48 dans un Univers à une dimension avec de vraies structures.

    python scripts/134_tour49_nappes_v99.py checks    # cas connus, environ 1 min
    python scripts/134_tour49_nappes_v99.py           # environ 50 min
Sorties : results/tour49_nappes_controles_v99.json et results/tour49_nappes_v99.json

Nappes de poussière et de baryons, grille périodique, unités Mpc (comobile), km/s, S = c^2 s en (km/s)^2.
Densité conservée de la poussière : rho_tau = rho_K(s) - div[(1 - mu) grad S] / 4 pi G ; force : -grad Phi - grad S.
"""
import ctypes
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour49_nappes_v99.json")
OUT_C = os.path.join(BASE, "results", "tour49_nappes_controles_v99.json")
_s = importlib.util.spec_from_file_location("t131", os.path.join(BASE, "scripts", "131_tour48_escalier_v98.py"))
E = importlib.util.module_from_spec(_s)
sys.modules["t131"] = E
_s.loader.exec_module(E)
M = E.M
Q = M.LIT["round49"]
SIM, EARLY = Q["sim"], Q["early"]
X_MAX = 2 + math.sqrt(3)                                             # mu_2D is stable below this acceleration (note V42)
F_MAX = X_MAX * (1 - float(M.mu2d(X_MAX)))
H = lambda a: M.H0 * np.sqrt(M.OM / a**3 + M.OR / a**4 + M.OL)      # noqa: E731


def flux(x):
    """x (1 - mu) and its derivative, mu_2D kept stable beyond X_MAX (constant flux, slope 1e-3)."""
    u = np.sqrt(2 * np.maximum(x, 1e-30))
    e = np.exp(-u)
    inner = x < X_MAX
    f = np.where(inner, x * (1 + u) * e, F_MAX + 1e-3 * (x - X_MAX))
    return f, np.where(inner, (1 + u - u * u / 2) * e, 1e-3)


class Medium:
    """S as a function of the density n of a staircase, on a fine grid of ln n."""

    def __init__(self, x, d, w, z_top, base=None):
        base = E.ST["base"] if base is None else base
        self.arg, self.it, self.le = (x, d, w, z_top, base), 0, np.log(np.array(E.edges(x, z_top)))
        y = np.linspace(-12, 36, 960001)
        s = base * np.exp(y / 3)
        for q in E.edges(x, z_top) if d else []:
            u = 1 / (1 + np.exp(np.clip(-(4 / w) * (y - math.log(q)), -700, 700)))
            s = s + d * u
        self.y0, self.h = y[0], y[1] - y[0]
        n = np.exp(y)
        self.n, self.s = n, s * M.CL**2

    def at(self, n):
        """S and dS/dn ; below the table, a steep linear continuation keeps n positive."""
        m = np.maximum(n, self.n[0])
        i = np.clip(((np.log(m) - self.y0) / self.h).astype(int), 0, len(self.n) - 2)
        t = (m - self.n[i]) / (self.n[i + 1] - self.n[i])
        sl = (self.s[i + 1] - self.s[i]) / (self.n[i + 1] - self.n[i])
        s = self.s[i] + t * (self.s[i + 1] - self.s[i])
        low, k = np.minimum(n - self.n[0], 0), 1e8
        return s + k * low, np.where(low < 0, k, sl)


def library():
    """The solver, compiled once in a temporary folder."""
    global _LIB
    if _LIB is None:
        src = os.path.join(BASE, "scripts", "nappes_v99.c")
        so = os.path.join(tempfile.gettempdir(), f"nappes_v99_{os.getpid()}.so")
        subprocess.run(["gcc", "-Ofast", "-march=native", "-shared", "-fPIC", "-o", so, src, "-lm"], check=True)
        _LIB = ctypes.CDLL(so)
        os.remove(so)
        _LIB.prepare()
    return _LIB


_LIB = None
_DP = ctypes.POINTER(ctypes.c_double)


def solve_s(med, q, n_in, a, dx, scale, tol=1e-3):
    """Flux q of (1 - mu) grad S at the faces, div q = C a^2 (n - n_in). Returns q, grad S, n and the error on the force over `scale`."""
    x, d, w, z, base = med.arg
    q, n_in = np.array(q, float), np.array(n_in, float)
    gs, nn, err = np.empty(len(q)), np.empty(len(q)), ctypes.c_double()
    ptr = lambda v: v.ctypes.data_as(_DP)  # noqa: E731
    f = ctypes.c_double
    med.it += library().solve_s(len(q), ptr(q), ptr(gs), ptr(nn), ptr(n_in), f(1.5 * M.H0**2 * M.OD * a**2), f(a * M.A0), f(dx), f(scale), f(tol),
                                f(base), f(d), f(w), len(med.le), ptr(med.le), f(M.CL**2), ctypes.byref(err))
    return q, gs, nn, err.value


def deposit(x, m_cells, n, box):
    """Mass density contrast + 1 on n cells, each segment between neighbouring sheets being uniform."""
    dx = box / n
    x2 = np.r_[x[1:], x[0] + box]
    lo, hi = np.minimum(x, x2), np.maximum(x, x2)
    w = hi - lo
    small = w < 1e-3 * dx
    mid = 0.5 * (lo + hi)
    lo, hi = np.where(small, mid - 5e-4 * dx, lo), np.where(small, mid + 5e-4 * dx, hi)
    w = (hi - lo) / dx
    sh = np.floor(lo.min() / box) * box
    lo, hi = (lo - sh) / dx, (hi - sh) / dx                          # cell units, all >= 0
    nb = int(math.ceil(hi.max())) + 2
    edge = np.arange(nb + 1)
    cum = np.zeros(nb + 1)
    for q, sg in ((lo, 1.0), (hi, -1.0)):
        i = np.floor(q).astype(int) + 1                              # first edge above q
        sl = np.bincount(i, sg / w, nb + 1)
        of = np.bincount(i, sg / w * (i - q), nb + 1)                # value of the ramp at that first edge
        c1 = np.cumsum(sl)
        cum += np.cumsum(of + np.r_[0, c1[:-1]])
    cell = np.diff(cum)
    out = np.zeros(n)
    np.add.at(out, edge[:-1] % n, cell)
    return out * n / len(x)


def interp_force(x, f_face, n, box):
    """Force at the sheets: average of the two faces at cell centres, then linear interpolation."""
    fc = 0.5 * (f_face + np.roll(f_face, 1))
    u = x / (box / n) - 0.5
    i = np.floor(u).astype(int)
    t = u - i
    return fc[i % n] * (1 - t) + fc[(i + 1) % n] * t


def gravity(delta, a, dx):
    """d Phi / dx on the right face of each cell."""
    g = np.cumsum(delta - delta.mean()) * dx * 1.5 * M.H0**2 * M.OM / a
    return g - g.mean()


def field(seed, n_sheet, box, k_max, amp=1.0, single=None):
    """Displacement today of linear theory at the unperturbed sheets, same variance per ln k as in three dimensions."""
    q = (np.arange(n_sheet) + 0.5) * box / n_sheet
    if single is not None:
        k, sig = single
        return q, amp * sig / k * np.sin(k * q)
    rng = np.random.default_rng(4900 + seed)
    kn = 2 * math.pi / box * np.arange(1, int(k_max * box / (2 * math.pi)) + 1)
    var = delta2(kn) * (kn[0] / kn)
    r, ph = np.sqrt(var) * np.sqrt(rng.chisquare(2, len(kn))), rng.uniform(0, 2 * math.pi, len(kn))
    psi = np.zeros(n_sheet)
    for k, u, f in zip(kn, r, ph):
        psi += u / k * np.sin(k * q + f)
    return q, amp * psi


def delta2(k_mpc):
    """Linear variance of the matter contrast per ln k today (BBKS, sigma8), k in 1/Mpc."""
    h = M.H0 / 100

    def raw(k):
        q = k / (M.OM * h * math.exp(-M.OB * (1 + math.sqrt(2 * h) / M.OM)))
        t = np.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -0.25
        return k ** M.GR["n_s"] * t**2
    k = np.geomspace(1e-4, 50, 4000)
    x = 8 * k
    w = 3 * (np.sin(x) - x * np.cos(x)) / x**3
    s8 = np.trapezoid(k**2 * raw(k) * w**2, k) / (2 * math.pi**2)
    kk = np.asarray(k_mpc) / h
    return kk**3 * raw(kk) / (2 * math.pi**2) * M.GR["sigma8"] ** 2 / s8


def linear_growth(z):
    """D(z) / D(0) and f = dlnD/dlna of cold matter after recombination, radiation in the expansion only."""
    la = np.linspace(math.log(1e-3), 0, 8001)
    a = np.exp(la)
    e2 = M.OM / a**3 + M.OR / a**4 + M.OL
    dh = np.gradient(0.5 * np.log(e2), la)
    d, v, out = 1.0, 1.0, []
    h = la[1] - la[0]
    om = 1.5 * M.OM / a**3 / e2
    for i in range(len(la) - 1):
        out.append((d, v))
        g = lambda dd, vv, j: (vv, -(2 + dh[j]) * vv + om[j] * dd)  # noqa: E731
        k1 = g(d, v, i)
        k2 = g(d + h * k1[0], v + h * k1[1], i + 1)
        d, v = d + h / 2 * (k1[0] + k2[0]), v + h / 2 * (k1[1] + k2[1])
    out.append((d, v))
    o = np.array(out)
    i = -math.log(1 + z)
    return float(np.interp(i, la, o[:, 0]) / o[-1, 0]), float(np.interp(i, la, o[:, 1] / o[:, 0]))


def run(med, seed=0, n=None, steps=None, amp=1.0, single=None, box=None, keep=False):
    n, steps, box = n or SIM["cells"], steps or SIM["steps"], box or SIM["box_mpc"]
    ns = SIM["sheets_per_cell"] * n
    dx = box / n
    q, psi = field(seed, ns, box, SIM["k_max"], amp, single)
    d0, f0 = linear_growth(SIM["z_start"])
    a = 1 / (1 + SIM["z_start"])
    x = {k: q + d0 * psi for k in ("d", "b")}
    v = {k: a**2 * H(a) * f0 * d0 * psi for k in ("d", "b")}
    la = np.linspace(math.log(a), 0, steps + 1)
    p, worst, bad = None, 0.0, 0

    def forces(a, p):
        nonlocal worst, bad
        nd, nb = deposit(x["d"], 0, n, box), deposit(x["b"], 0, n, box)
        g = gravity((M.OD * nd + M.OB * nb) / M.OM, a, dx)
        if med is None:
            return -interp_force(x["d"], g, n, box), -interp_force(x["b"], g, n, box), None, nd, nb, None
        ni = nd / a**3
        p = np.zeros(n) if p is None else p
        p, gs, s, err = solve_s(med, p, ni, a, dx, float(np.sqrt(np.mean(g**2))))
        if err > 1e-2:
            bad += 1
        worst = max(worst, err)
        return -interp_force(x["d"], g + gs, n, box), -interp_force(x["b"], g, n, box), p, nd, nb, s

    fd, fb, p, nd, nb, s = forces(a, p)
    for i in range(steps):
        h = la[i + 1] - la[i]
        a0, am, a1 = math.exp(la[i]), math.exp(la[i] + h / 2), math.exp(la[i + 1])
        v["d"] = v["d"] + fd * h / 2 / H(a0)
        v["b"] = v["b"] + fb * h / 2 / H(a0)
        dt = h / H(am) / am**2
        x["d"], x["b"] = x["d"] + v["d"] * dt, x["b"] + v["b"] * dt
        fd, fb, p, nd, nb, s = forces(a1, p)
        v["d"] = v["d"] + fd * h / 2 / H(a1)
        v["b"] = v["b"] + fb * h / 2 / H(a1)
    dm = (M.OD * nd + M.OB * nb) / M.OM - 1
    out = {"pk": np.abs(np.fft.rfft(dm)) ** 2, "pk_b": np.abs(np.fft.rfft(nb - 1)) ** 2, "k": 2 * math.pi / box * np.arange(n // 2 + 1), "worst": worst, "bad": bad}
    if keep:
        out.update(dm=dm, nd=nd, nb=nb, s=s)
    return out


def ratio(a, b, band, key="pk"):
    """T_nl in a band of k, summed over the seeds, with a leave-one-out error."""
    k = a[0]["k"]
    m = (k >= band[0]) & (k <= band[1])
    u, w = np.array([q[key][m].sum() for q in a]), np.array([q[key][m].sum() for q in b])
    t = math.sqrt(u.sum() / w.sum())
    if len(u) < 2:
        return t, None
    j = np.sqrt((u.sum() - u) / (w.sum() - w))
    return t, float(math.sqrt((len(u) - 1) / len(u) * np.sum((j - j.mean()) ** 2)))


def checks():
    r = {}
    n, box = 1024, 200.0
    dx = box / n
    # 1. solver: choose a density on several steps, build the source that produces it, recover the force
    med = Medium(2.0, 3e-5, 0.01, 2.0)
    a = 0.6
    xg = (np.arange(n) + 0.5) * dx
    nn = np.exp(1.2 + 0.9 * np.sin(2 * math.pi * xg / box) + 0.3 * np.sin(10 * math.pi * xg / box))
    s = med.at(nn)[0]
    s = np.real(np.fft.ifft(np.fft.fft(s) * np.exp(-0.5 * (np.fft.fftfreq(n, dx) * 2 * math.pi * 4) ** 2)))
    nn = np.interp(s, med.s, med.n)                                  # smooth S, so the density sits on the steps
    g = (np.roll(s, -1) - s) / dx
    q = np.sign(g) * flux(np.abs(g) / (a * M.A0))[0] * a * M.A0
    ni = nn - (q - np.roll(q, 1)) / dx / (1.5 * M.H0**2 * M.OD * a**2)
    q2, g2, _, err = solve_s(med, np.zeros(n), ni, a, dx, float(np.sqrt(np.mean(g**2))), tol=1e-8)
    r["manufactured_error"], r["manufactured_residual"] = float(np.max(np.abs(g2 - g)) / np.sqrt(np.mean(g**2))), err
    # 2. deposit: uniform sheets, then a known stretch
    q = (np.arange(3 * n) + 0.5) * box / (3 * n)
    k = 2 * math.pi / box * 3
    u = deposit(q + 0.3 / k * np.sin(k * q), 0, n, box)
    qf = np.linspace(0, box, 400001)
    xf = qf + 0.3 / k * np.sin(k * qf)
    exact = np.diff(np.interp(np.arange(n + 1) * dx, xf, qf)) / dx
    r["deposit_error"] = float(np.max(np.abs(u - exact)))
    # 3. one wave without pressure: Zel'dovich is exact before crossing
    d0, _ = linear_growth(SIM["z_start"])
    k = 2 * math.pi / box * 8
    o = run(None, single=(k, 0.6), box=box, n=n, steps=600, keep=True)
    qf = np.linspace(0, box, 400001)
    xf = qf + 0.6 / k * np.sin(k * qf)
    ex = np.diff(np.interp(np.arange(n + 1) * dx, xf, qf)) / dx - 1
    r["zeldovich_error"] = float(np.max(np.abs(o["dm"] - ex)) / np.max(np.abs(ex)))
    # 4. staircase of zero height
    k1 = [run(Medium(2.0, 0.0, 0.01, 2.0, base=1e-13), seed=0, steps=800)]
    r["zero_height"] = ratio(k1, [run(None, seed=0, steps=800)], SIM["band"])[0]
    # 5. tiny contrasts: the linear growth of script 131, J_Y = -1
    lin = []
    for arg in ((2.0, 3e-5, 0.03, 2.0), (1.5, 1e-5, 0.1, 2.0)):
        kf = E.stairs(*arg)
        E.set_grid(arg[2], 3.0)
        for kn in (0.2, 0.05):
            k = 2 * math.pi / box * round(kn * box / (2 * math.pi))
            t = float(E.transfer(kf, [k], "mond")[0])
            c = run(Medium(*arg), single=(k, 1e-4), box=box, n=512, steps=8000)
            z = run(None, single=(k, 1e-4), box=box, n=512, steps=2000)
            i = int(np.argmax(z["pk"]))
            lin.append({"stairs": arg[:3], "k": k, "script131": t, "sheets": float(math.sqrt(c["pk"][i] / z["pk"][i])), "worst": c["worst"]})
    r["linear"] = lin
    r["ok"] = bool(r["manufactured_error"] < 1e-3 and r["deposit_error"] < 5e-3 and r["zeldovich_error"] < 0.02 and abs(r["zero_height"] - 1) < 5e-3 and all(abs(q["sheets"] / q["script131"] - 1) < 0.02 for q in lin))
    return r


# --- dust already inside small haloes when the steps begin ----------------------------------------------------------------------------------------

def sigma_m(m):
    h = M.H0 / 100
    rho = M.OM * 3 * M.H0**2 / (8 * math.pi * M.G)
    rr = (3 * np.atleast_1d(m) / (4 * math.pi * rho)) ** (1 / 3)
    k = np.geomspace(1e-4, 3e3, 12000)
    d = delta2(k)
    out = []
    for R in rr:
        x = k * R
        w = np.where(x < 1e-2, 1 - x * x / 10, 3 * (np.sin(x) - x * np.cos(x)) / np.maximum(x, 1e-9) ** 3)
        out.append(math.sqrt(np.trapezoid(d * w**2, np.log(k))))
    return np.array(out)


def early(z_top, x, m_min):
    """Median over the galaxies of (dust already in haloes above m_min when the last step is passed) / baryons."""
    e = E.edges(x, z_top)[-1]
    z = e ** (1 / 3) - 1                                             # epoch when the mean density crosses the densest step
    d = linear_growth(z)[0]
    o = M.objects()["galaxies"]
    m0 = np.array(o["supply"]) * M.OM / M.OD
    s0, s1 = sigma_m(m0), sigma_m(m_min)[0]
    from scipy.special import erfc
    f = erfc(EARLY["delta_c"] * (1 / d - 1) / np.sqrt(2 * (s1**2 - s0**2)))
    mb = np.array([np.max(g * r**2) for g, r in zip(o["gb"], o["r"])]) / M.G
    q = f * np.array(o["supply"]) / mb
    return {"z": z, "fraction": float(np.median(f)), "over_baryons": float(np.median(q)), "share_below": float(np.mean(q < EARLY["share_max"]))}


# --- main ---------------------------------------------------------------------------------------------------------------------------------------------

def _job(a):
    arg, seed = a
    o = run(None if arg is None else Medium(*arg), seed=seed)
    return arg, seed, {k: o[k] for k in ("pk", "pk_b", "k", "worst", "bad")}


def main():
    z = json.load(open(os.path.join(BASE, "results", "tour48_escalier_v98.json"), encoding="utf-8"))
    good = [(q["spacing"], q["height"], q["width"], zt, q["t_cosmic"][0]) for key, zt in (("rows", E.ST["z_top"]), ("rows_z10", E.ST["z_top_control"])) for q in z[key] if all(q["pass"].values())]
    seeds = range(SIM["seeds"])
    with Pool(max(1, os.cpu_count() or 2)) as p:
        res = p.map(_job, [(None, s) for s in seeds] + [(g[:4], s) for g in good for s in seeds], chunksize=1)
    ref = [o for a, s, o in res if a is None]
    M.objects()
    rows = []
    for g in good:
        v = [o for a, s, o in res if a == g[:4]]
        q = {"spacing": g[0], "height": g[1], "width": g[2], "z_top": g[3], "t_linear": g[4], "worst_residual": max(o["worst"] for o in v), "bad_steps": sum(o["bad"] for o in v)}
        for name, band in (("t", SIM["band"]), ("t_large", SIM["band_large"]), ("t_small", SIM["band_small"])):
            q[name], q[name + "_err"] = ratio(v, ref, band)
        q["t_baryons"] = ratio(v, ref, SIM["band"], "pk_b")[0]
        q["early"] = early(g[3], g[0], EARLY["m_min"])
        q["early_1e10"] = early(g[3], g[0], EARLY["m_min_control"])
        q["pass_growth"], q["pass_early"] = q["t"] >= SIM["t_min"], q["early"]["over_baryons"] <= EARLY["share_max"]
        rows.append(q)
    g1, g2 = sum(q["pass_growth"] for q in rows), sum(q["pass_growth"] and q["pass_early"] for q in rows)
    verdict = "survives" if g2 else "weaker" if g1 else "out"
    return {"n": len(rows), "n_growth": g1, "n_both": g2, "verdict": verdict, "odds": Q["odds"][verdict], "best_t": max(q["t"] for q in rows), "worst_t": min(q["t"] for q in rows),
            "best_t_large": max(q["t_large"] for q in rows), "rows": rows}


if __name__ == "__main__":
    if sys.argv[1:] == ["checks"]:
        res, out = M.rnd(checks()), OUT_C
    else:
        res, out = M.rnd(main()), OUT
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1, ensure_ascii=False))
    for q in res.get("rows", []):
        print(q["spacing"], q["height"], q["width"], q["z_top"], "lin %.3f" % q["t_linear"], "T %.3f +- %.3f" % (q["t"], q["t_err"]), "grand %.3f petit %.3f" % (q["t_large"], q["t_small"]), "bar %.3f" % q["t_baryons"],
              "| tombee/baryons %.2f (z=%.1f), >1e10 %.2f" % (q["early"]["over_baryons"], q["early"]["z"], q["early_1e10"]["over_baryons"]), "| res %.1e bad %d" % (q["worst_residual"], q["bad_steps"]))
