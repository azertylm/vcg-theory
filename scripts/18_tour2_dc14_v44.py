"""
18_tour2_dc14_v44.py
--------------------
Note V52, round 2 (answer to Gemini's objections). Protocol and predictions R1-R5 committed before this
script was written (docs/NOTE_V52_TOUR_02_HALOS_DC14.md, section 4, commit 6731ea4).

AI-assisted calculations, not peer-reviewed. Do not use python -I.

A  The 62 galaxies of the frozen amendment-B control, with nuisance parameters for every theory:
   Y scaling (log-normal prior, 0.11 dex around the M/L rule, Y_bulge = 1.4 Y_disk), distance and inclination
   (Gaussian priors with the SPARC errors). Haloes add log M and log c with LambdaCDM priors:
     NFW   M200c from Moster et al. (2013), c200 from Dutton and Maccio (2014), 0.11 dex;
     DC14  M_vir (Moster M200c converted with NFW), c_vir from Dutton and Maccio (2014) times the DC14 factor,
           profile of Di Cintio et al. (2014) with X = log10(M*/M_vir), NFW below X = -4.1, clamped above -1.3.
   MOND-type laws: McGaugh (a0 = 1.062e-10) and mu_2D (a0 = 0.77e-10), a0 fixed.
   Criteria: -2 ln P at the maximum (data + priors), sigma_int fitted by maximum likelihood for each model,
   Laplace evidence per galaxy (-2 ln Z), bootstrap over galaxies, share of galaxies beyond 3 sigma of a prior.
B  Weinberg's anthropic Lambda with Q varying in the Tegmark and Rees (1998) window.

Usage: python scripts/18_tour2_dc14_v44.py   (a few minutes; writes results/tour2_dc14_v44.json)
"""
import importlib.util
import json
import math
import os

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.special import erfc, hyp2f1

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "results", "tour2_dc14_v44.json")


def _module(name, filename):
    spec = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", filename))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


E11 = _module("run_v41", "11_run_v41_independent.py")          # frozen V41 engine, imported only
H16 = _module("halos_v44", "16_lcdm_halos_sparc_v44.py")       # Moster, Dutton-Maccio, NFW (round 1)
A17 = _module("lambda_v44", "17_lambda_anthropique_v44.py")    # growth, sigma(M) (round 1)

with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as _f:
    LIT = yaml.safe_load(_f)
PRI, DC, DMV, TR = LIT["round2_priors"], LIT["dc14"], LIT["duttonmaccio2014_vir"], LIT["tegmark_rees1998"]
G_KPC, RHO_C, H = H16.G_KPC, H16.RHO_C, H16.H
OM = A17.OMEGA_M
X_BN = OM - 1.0
DELTA_VIR = 18 * math.pi ** 2 + 82 * X_BN - 39 * X_BN ** 2          # Bryan and Norman (1998), z = 0, flat
r6 = H16.r6


# ======================================================================= SPARC extra columns
def read_errors():
    out, started = {}, 0
    for line in open(os.path.join(E11.SPARC, "SPARC_Lelli2016c.mrt"), encoding="utf-8"):
        if line.startswith("---"):
            started += 1
            continue
        c = line.split()
        if started >= 4 and len(c) >= 19:
            out[c[0]] = dict(D=float(c[2]), eD=float(c[3]), inc=float(c[5]), einc=float(c[6]))
    return out


# ======================================================================= halo profiles
def dc14_shape(x):
    if x < DC["x_min"]:
        return 1.0, 3.0, 1.0
    x = min(x, DC["x_max"])
    u, v = 10 ** (x + 2.33), 10 ** (x + 2.56)
    a = 2.94 - math.log10(u ** -1.08 + u ** 2.29)
    b = 4.23 + 1.34 * x + 0.26 * x * x
    g = -0.06 + math.log10(v ** -0.68 + v)
    return a, b, g


def enclosed(y, a, b, g):
    """Integral of x^(2-g) (1 + x^a)^(-(b-g)/a) from 0 to y (closed form)."""
    p = (3 - g) / a
    return y ** (3 - g) / (3 - g) * hyp2f1((b - g) / a, p, 1 + p, -y ** a)


def r_vir(m):
    return (3 * m / (4 * math.pi * DELTA_VIR * RHO_C)) ** (1 / 3)


def v2_dc14(r, log_m, log_c, mstar):
    m = 10 ** log_m
    rv = r_vir(m)
    x = math.log10(mstar / m)
    a, b, g = dc14_shape(x)
    rs = rv / 10 ** log_c / ((2 - g) / (b - 2)) ** (1 / a)
    return G_KPC * m * enclosed(np.asarray(r) / rs, a, b, g) / enclosed(rv / rs, a, b, g) / np.asarray(r)


def v2_nfw200(r, log_m, log_c):
    m = 10 ** log_m
    r200 = (3 * m / (4 * math.pi * 200 * RHO_C)) ** (1 / 3)
    c = 10 ** log_c
    mu = lambda s: np.log1p(s) - s / (1 + s)
    return G_KPC * m * mu(np.asarray(r) * c / r200) / mu(c) / np.asarray(r)


def m200_to_mvir(log_m200):
    """Virial mass of the NFW halo of mass M200c with the Dutton-Maccio c200 (dark-matter-only halo)."""
    m, c = 10 ** log_m200, H16.c200(log_m200)
    r200 = (3 * m / (4 * math.pi * 200 * RHO_C)) ** (1 / 3)
    rs = r200 / c
    mu = lambda s: math.log1p(s) - s / (1 + s)
    menc = lambda r: m * mu(r / rs) / mu(c)
    rv = brentq(lambda r: menc(r) / (4 / 3 * math.pi * r ** 3) - DELTA_VIR * RHO_C, 0.3 * r200, 5 * r200)
    return math.log10(menc(rv))


def cvir_dmo(log_mvir):
    return 10 ** (DMV["a"] + DMV["b"] * (log_mvir + math.log10(H) - 12.0))


# ======================================================================= per-galaxy model
class Galaxy:
    def __init__(self, g, err, rule):
        self.g, self.name = g, g["name"]
        self.yd0, self.yb0 = E11.upsilon(g, rule)
        k = (g["Vg"] * np.abs(g["Vg"]) + self.yd0 * g["Vd"] ** 2 + self.yb0 * g["Vb"] ** 2) > 0
        self.r, self.v, self.vg, self.vd, self.vb = g["R"][k], g["V"][k], g["Vg"][k], g["Vd"][k], g["Vb"][k]
        self.sm = 2 * g["eV"][k] / (g["V"][k] * E11.LN10)
        self.D, self.sD = err["D"], max(err["eD"], 0.01 * err["D"])
        self.inc, self.sinc = err["inc"], max(err["einc"], 0.5)
        self.lb = min(H16.l_bulge(g), g["L"])
        self.ld = g["L"] - self.lb

    def upsilons(self, lyd):
        yd = 10 ** lyd
        return yd, PRI["bulge_over_disk"] * yd

    def mstar(self, lyd, fd):
        yd, yb = self.upsilons(lyd)
        return (yd * self.ld + yb * self.lb) * 1e9 * fd ** 2

    def gbar(self, lyd):
        yd, yb = self.upsilons(lyd)
        vb2 = self.vg * np.abs(self.vg) + yd * self.vd ** 2 + yb * self.vb ** 2
        vb2 = np.maximum(vb2, 1e-6 * np.max(np.abs(vb2)))
        return vb2 * 1e6 / (self.r * E11.KPC)

    def m2lnp(self, th, model, sig):
        lyd, fd, inc = th[0], th[1], th[2]
        gb = self.gbar(lyd)
        gobs = self.v ** 2 * 1e6 / (self.r * E11.KPC) * (math.sin(math.radians(self.inc)) / math.sin(math.radians(inc))) ** 2 / fd
        pulls = [(lyd - math.log10(self.yd0)) / PRI["log_upsilon_dex"], (fd - 1) / (self.sD / self.D), (inc - self.inc) / self.sinc]
        widths = [PRI["log_upsilon_dex"], self.sD / self.D, self.sinc]
        if model in ("McGaugh_1.062", "mu2D_0.77"):
            nu, a0 = E11.MODELS[model]
            gmod = gb * nu(gb / a0)
        else:
            lm, lc = th[3], th[4]
            ms = self.mstar(lyd, fd)
            rr = self.r * fd
            if model == "NFW":
                lm0 = H16.log_m200_from_mstar(ms)
                sm_ = H16.sigma_log_m(lm0) if hasattr(H16, "sigma_log_m") else 0.15
                lc0 = math.log10(H16.c200(lm))
                v2 = v2_nfw200(rr, lm, lc)
            else:
                lm200 = H16.log_m200_from_mstar(ms)
                lm0 = m200_to_mvir(lm200)
                sm_ = H16.sigma_log_m(lm200) if hasattr(H16, "sigma_log_m") else 0.15
                x = math.log10(ms / 10 ** lm)
                xc = min(max(x, DC["x_min"]), DC["x_max"])
                lc0 = math.log10(cvir_dmo(lm) * (1 + DC["conc_amp"] * math.exp(DC["conc_slope"] * (xc + DC["conc_shift"]))))
                v2 = v2_dc14(rr, lm, lc, ms)
            gmod = gb + v2 * 1e6 / (rr * E11.KPC)
            pulls += [(lm - lm0) / sm_, (lc - lc0) / DMV["scatter_dex"]]
            widths += [sm_, DMV["scatter_dex"]]
        d = np.log10(gobs) - np.log10(gmod)
        s2 = self.sm ** 2 + sig ** 2
        data = float(np.sum(d ** 2 / s2 + np.log(2 * math.pi * s2)))
        prior = float(sum(p * p + math.log(2 * math.pi * w * w) for p, w in zip(pulls, widths)))
        return data + prior, pulls, d

    def bounds(self, model):
        b = [(-1.5, 0.7), (max(0.3, 1 - 5 * self.sD / self.D), 1 + 5 * self.sD / self.D),
             (max(10.0, self.inc - 5 * self.sinc), min(89.9, self.inc + 5 * self.sinc))]
        if model in ("NFW", "DC14"):
            b += [(8.0, 15.0), (0.0, 2.2)]
        return b

    def start(self, model):
        th0 = [math.log10(self.yd0), 1.0, self.inc]
        if model == "NFW":
            lm = H16.log_m200_from_mstar(self.mstar(th0[0], 1.0))
            return [th0 + [lm + dl, math.log10(H16.c200(lm))] for dl in (0.0, -0.7, 0.7)]
        if model == "DC14":
            lm = m200_to_mvir(H16.log_m200_from_mstar(self.mstar(th0[0], 1.0)))
            return [th0 + [lm + dl, math.log10(cvir_dmo(lm))] for dl in (0.0, -0.7, 0.7)]
        return [th0]

    def fit(self, model, sig):
        best = None
        for th0 in self.start(model):
            r = minimize(lambda t: self.m2lnp(t, model, sig)[0], th0, method="L-BFGS-B", bounds=self.bounds(model))
            if best is None or r.fun < best.fun:
                best = r
        return np.array(best.x)

    def laplace(self, th, model, sig):
        """-2 ln Z = -2 ln P(max) - k ln(2 pi) + ln det H, H = Hessian of -ln P."""
        f = lambda t: 0.5 * self.m2lnp(t, model, sig)[0]
        steps = np.array([1e-3, 1e-3 * max(self.sD / self.D, 0.01) * 10, 0.02, 1e-3, 1e-3])[: len(th)]
        k = len(th)
        hess = np.zeros((k, k))
        for i in range(k):
            for j in range(i, k):
                ei, ej = np.zeros(k), np.zeros(k)
                ei[i], ej[j] = steps[i], steps[j]
                hess[i, j] = hess[j, i] = (f(th + ei + ej) - f(th + ei - ej) - f(th - ei + ej) + f(th - ei - ej)) / (4 * steps[i] * steps[j])
        ev = np.linalg.eigvalsh(hess)
        ok = bool(np.all(ev > 0))
        logdet = float(np.sum(np.log(np.abs(ev))))
        b = self.bounds(model)
        at_bound = any(abs(t - lo) < 1e-6 or abs(t - hi) < 1e-6 for t, (lo, hi) in zip(th, b))
        return 2 * f(th) - k * math.log(2 * math.pi) + logdet, ok, at_bound


def run_model(gals, model):
    sig = 0.08
    for _ in range(3):
        th = {gx.name: gx.fit(model, sig) for gx in gals}
        tot = lambda s: sum(gx.m2lnp(th[gx.name], model, s)[0] for gx in gals)
        sig = float(minimize_scalar(tot, bounds=(1e-3, 0.5), method="bounded", options={"xatol": 1e-5}).x)
    th = {gx.name: gx.fit(model, sig) for gx in gals}
    per, n_bad, n_ok_h, n_bound, beyond = {}, 0, 0, 0, {}
    for gx in gals:
        val, pulls, d = gx.m2lnp(th[gx.name], model, sig)
        z, ok, at_b = gx.laplace(th[gx.name], model, sig)
        per[gx.name] = {"m2lnP": val, "m2lnZ": z, "rms": float(np.sqrt(np.mean(d ** 2))), "pulls": pulls}
        names = ["Y", "D", "i", "M", "c"][: len(pulls)]
        far = [n for n, p in zip(names, pulls) if abs(p) > 3]
        if far:
            n_bad += 1
            for n in far:
                beyond[n] = beyond.get(n, 0) + 1
        n_ok_h += ok
        n_bound += at_b
    d_all = np.concatenate([gx.m2lnp(th[gx.name], model, sig)[2] for gx in gals])
    return {"sigma_int": sig, "m2lnP": sum(v["m2lnP"] for v in per.values()), "m2lnZ": sum(v["m2lnZ"] for v in per.values()),
            "rms": float(np.sqrt(np.mean(d_all ** 2))), "n_params_per_galaxy": len(th[gals[0].name]),
            "n_gal_beyond_3sigma_of_a_prior": n_bad, "beyond_by_parameter": beyond,
            "hessian_positive_definite": n_ok_h, "fits_at_a_bound": n_bound, "_per_galaxy": per}


def compare(res, a, b, rng):
    """Sum over galaxies of -2 ln Z(a) - (-2 ln Z(b)); positive = b preferred. Bootstrap over galaxies."""
    names = sorted(res[a]["_per_galaxy"])
    dz = np.array([res[a]["_per_galaxy"][n]["m2lnZ"] - res[b]["_per_galaxy"][n]["m2lnZ"] for n in names])
    dp = np.array([res[a]["_per_galaxy"][n]["m2lnP"] - res[b]["_per_galaxy"][n]["m2lnP"] for n in names])
    boot = np.array([dz[rng.integers(0, len(dz), len(dz))].sum() for _ in range(PRI["n_boot"])])
    return {"delta_m2lnZ": float(dz.sum()), "boot_95": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
            "delta_m2lnP": float(dp.sum()), "n_gal_prefer_second": int((dz > 0).sum()), "share_prefer_second": float((dz > 0).mean()),
            "median_per_galaxy": float(np.median(dz)), "largest_single_galaxy": float(dz[np.argmax(np.abs(dz))])}


def sensitivity_common_sigma(rule, sigmas=(0.033, 0.016)):
    """Exploratory, added after the first run: same sigma_int for every model (no per-model fit)."""
    err = read_errors()
    gals = [Galaxy(g, err[g["name"]], rule) for g in E11.sparc_control()]
    out = {}
    for sig in sigmas:
        res = {}
        for m in ("McGaugh_1.062", "mu2D_0.77", "NFW", "DC14"):
            per = {}
            for gx in gals:
                th = gx.fit(m, sig)
                per[gx.name] = {"m2lnZ": gx.laplace(th, m, sig)[0], "m2lnP": gx.m2lnp(th, m, sig)[0]}
            res[m] = {"_per_galaxy": per}
        rng = np.random.default_rng(PRI["seed"])
        out[f"sigma_{sig}"] = {"DC14_vs_mu2D": compare(res, "DC14", "mu2D_0.77", rng),
                               "NFW_vs_McGaugh": compare(res, "NFW", "McGaugh_1.062", rng)}
    return out


def section_a():
    err = read_errors()
    base = E11.sparc_control()
    out = {}
    for rule in ("M1", "M2a"):
        gals = [Galaxy(g, err[g["name"]], rule) for g in base]
        res = {m: run_model(gals, m) for m in ("McGaugh_1.062", "mu2D_0.77", "NFW", "DC14")}
        rng = np.random.default_rng(PRI["seed"])
        cmp_ = {"DC14_vs_mu2D": compare(res, "DC14", "mu2D_0.77", rng), "DC14_vs_McGaugh": compare(res, "DC14", "McGaugh_1.062", rng),
                "NFW_vs_McGaugh": compare(res, "NFW", "McGaugh_1.062", rng), "NFW_vs_DC14": compare(res, "NFW", "DC14", rng),
                "mu2D_vs_McGaugh": compare(res, "mu2D_0.77", "McGaugh_1.062", rng)}
        for m in res:
            res[m].pop("_per_galaxy")
        out[rule] = {"models": res, "comparisons": cmp_, "n_gal": len(gals), "delta_vir": DELTA_VIR}
    return out


# ======================================================================= B. anthropic Lambda with Q varying
def section_b():
    d0, dinf = A17.growth(1.0), A17.growth_inf()
    sig, _ = A17.sigma_today((1.0e+11, 1.0e+12, 1.0e+13))
    qlo, qhi = TR["q_min"] / TR["q_obs"], TR["q_max"] / TR["q_obs"]
    priors = {"Q_fixed": None, "log_uniform": lambda q: 1 / q, "uniform": lambda q: 1.0, "power_minus_4": lambda q: q ** -4}
    out = {"q_window_over_q_obs": [qlo, qhi]}
    for m, s0 in sig.items():
        k = LIT["collapse"]["delta_c"] / (math.sqrt(2) * s0 * dinf / d0)
        num = lambda q: quad(lambda x: erfc(k * x ** (1 / 3) / q), 0, 1, limit=400, points=[min(1.0, (2 * q / k) ** 3)])[0] if (2 * q / k) ** 3 < 1 else quad(lambda x: erfc(k * x ** (1 / 3) / q), 0, 1, limit=400)[0]
        den = lambda q: q ** 3 / (k ** 3 * math.sqrt(math.pi))
        row = {}
        for name, p in priors.items():
            if p is None:
                row[name] = {"p_rho_le_obs": num(1.0) / den(1.0)}
                continue
            qs = np.geomspace(qlo, qhi, 400)
            w = np.array([p(q) for q in qs])
            ns, ds = np.array([num(q) for q in qs]), np.array([den(q) for q in qs])
            lq = np.log(qs)
            integ = lambda f: float(np.trapezoid(f * qs, lq))       # dq = q d(ln q)
            row[name] = {"p_rho_le_obs": integ(w * ns) / integ(w * ds),
                         "p_q_le_obs": integ(np.where(qs <= 1, w * ds, 0)) / integ(w * ds)}
        out[f"{m:.0e}"] = row
    return out


def run():
    a = section_a()
    a["sensitivity_common_sigma_M1_exploratory"] = sensitivity_common_sigma("M1")
    b = section_b()
    m1 = a["M1"]
    c = m1["comparisons"]
    pb = b["1e+12"]["log_uniform"]["p_rho_le_obs"]
    dz, ci = c["DC14_vs_mu2D"]["delta_m2lnZ"], c["DC14_vs_mu2D"]["boot_95"]
    if abs(dz) < 10 or ci[0] <= 0 <= ci[1]:
        rule_q2 = "gap closed: hybrid 15 -> 12 %, particle 75 -> 78 %"
    elif dz >= 100 and ci[0] > 0 and c["DC14_vs_mu2D"]["share_prefer_second"] >= 0.6:
        rule_q2 = "mu2D clearly ahead: hybrid 15 -> 20 %"
    else:
        rule_q2 = "in between: no change"
    verdicts = {
        "R1_DC14_beats_NFW_by_200_m2lnP_M1": m1["models"]["NFW"]["m2lnP"] - m1["models"]["DC14"]["m2lnP"] > 200,
        "R2_mu2D_beats_DC14_by_10_m2lnZ_M1": dz > 10,
        "R3_share_prefer_mu2D_40_70_M1": 0.4 <= c["DC14_vs_mu2D"]["share_prefer_second"] <= 0.7,
        "R4_NFW_behind_McGaugh_by_100_ci_above_0_M1": c["NFW_vs_McGaugh"]["delta_m2lnZ"] > 100 and c["NFW_vs_McGaugh"]["boot_95"][0] > 0,
        "R5_p_below_2pct_logQ_1e12": pb < 0.02,
        "rule_q2": rule_q2,
        "rule_r5_p_below_1pct": pb < 0.01,
    }
    return r6({"script": "scripts/18_tour2_dc14_v44.py", "predictions_commit": "6731ea4", "A_sparc": a, "B_lambda_Q": b,
               "verdicts": verdicts})


def main():
    out = run()
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")
    for rule in ("M1", "M2a"):
        a = out["A_sparc"][rule]
        print(f"[{rule}]")
        for m, r in a["models"].items():
            print(f"  {m:14s} -2lnP {r['m2lnP']:9.1f}  -2lnZ {r['m2lnZ']:9.1f}  sigma_int {r['sigma_int']:.4f}  rms {r['rms']:.4f}  "
                  f"hors 3sig {r['n_gal_beyond_3sigma_of_a_prior']}  bornes {r['fits_at_a_bound']}  H>0 {r['hessian_positive_definite']}")
        for k, v in a["comparisons"].items():
            print(f"  {k:18s} d(-2lnZ) {v['delta_m2lnZ']:+8.1f}  IC95 [{v['boot_95'][0]:+.1f}, {v['boot_95'][1]:+.1f}]  "
                  f"d(-2lnP) {v['delta_m2lnP']:+8.1f}  galaxies pour le 2e : {v['n_gal_prefer_second']}")
    for k, v in out["A_sparc"]["sensitivity_common_sigma_M1_exploratory"].items():
        print("  sensibilite", k, {c: (round(x["delta_m2lnZ"], 1), [round(y, 1) for y in x["boot_95"]], x["n_gal_prefer_second"]) for c, x in v.items()})
    for m, r in out["B_lambda_Q"].items():
        if m.startswith("1e"):
            print(m, {k: round(v["p_rho_le_obs"], 4) for k, v in r.items()})
    print("verdicts :", out["verdicts"])


if __name__ == "__main__":
    main()
