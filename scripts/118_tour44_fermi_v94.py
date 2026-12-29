#!/usr/bin/env python3
"""Round 44 (note V94), parts A and B: does the faint gamma-ray excess of 50 dwarf galaxies follow their dark matter?

Usage: python3 scripts/118_tour44_fermi_v94.py convert DIR   (once: folder data/fermi_legacy_update of the unpacked archive)
       python3 scripts/118_tour44_fermi_v94.py checks | python3 scripts/118_tour44_fermi_v94.py   (about 1 min)
Data: test-statistic tables of Circiello et al. 2026 (arXiv:2605.25586), CC BY 4.0. 'checks' uses invented galaxies only.
"""
import csv, json, math, os, sys
import numpy as np, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = yaml.safe_load(open(os.path.join(ROOT, "data/literature/paris_v44.yaml")))["round44"]["fermi"]
FILE = os.path.join(ROOT, D["file"])
LM, LS = np.linspace(*D["log10_mass_grid"][:2], D["log10_mass_grid"][2]), np.linspace(*D["log10_sigmav_grid"][:2], D["log10_sigmav_grid"][2])
STEP = LS[1] - LS[0]


def convert(folder):
    rows = list(csv.DictReader(open(os.path.join(folder, "dSphs.csv"))))
    t = {c: np.array([np.load(os.path.join(folder, "dSphs", "TS_profiles", f"{r['Name']}_{c}.npy"), allow_pickle=False) for r in rows]) for c in ("bb", "tau")}
    np.savez_compressed(FILE, names=np.array([r["Name"] for r in rows]), logj=np.array([float(r["log10_J"]) for r in rows]), sj=np.array([float(r["J_sigma"]) for r in rows]),
                        subsample=np.array([r["subsample"] for r in rows]), distance=np.array([float(r["Distance"]) for r in rows]), mv=np.array([float(r["Mv"]) for r in rows]),
                        **{k: np.round(np.maximum(v, -1e4), 3).astype(np.float32) for k, v in t.items()})
    print("converted", len(rows), t["bb"].shape, os.path.getsize(FILE))


def load():
    z = np.load(FILE)
    return {k: z[k] for k in z.files}


def shift(T, d):
    """tables read at a cross-section multiplied by 10^d, one d per galaxy (a galaxy given 10^d times more dark matter)"""
    k = np.arange(T.shape[-1])[None, :] + np.asarray(d)[:, None] / STEP
    k = np.clip(k, 0, T.shape[-1] - 1.000001); i = k.astype(int); f = (k - i)[:, None, :]
    g = np.arange(len(T))[:, None]
    return T[g, :, i].transpose(0, 2, 1) * (1 - f) + T[g, :, i + 1].transpose(0, 2, 1) * f


def peak(T):
    s = T.sum(0); m, k = np.unravel_index(np.argmax(s), s.shape)
    return float(s[m, k]), int(m), int(k)


def shuffled(T, logj, n, seed=44):
    rng = np.random.default_rng(seed); t0 = peak(T)[0]
    v = np.array([peak(shift(T, logj[rng.permutation(len(T))] - logj))[0] for _ in range(n)])
    return {"observed": t0, "p": float((1 + np.sum(v >= t0)) / (n + 1)), "median_shuffled": float(np.median(v)), "top_5_percent": float(np.quantile(v, 0.95))}


def box():
    a, b = np.log10(D["prior_mass_gev"]), np.log10(D["prior_sigmav"])
    return np.ix_((LM >= a[0] - 1e-9) & (LM <= a[1] + 1e-9), (LS >= b[0] - 1e-9) & (LS <= b[1] + 1e-9))


def lnmean(x):
    m = x.max(); return float(m + np.log(np.mean(np.exp(x - m))))


def duel(T, bx=None):
    bx = bx or box()
    s = lnmean(T.sum(0)[bx] / 2)
    A = np.array([lnmean(t[bx] / 2) for t in T])
    q = (np.arange(2000) + 0.5) / 2000
    c = np.array([np.sum(np.logaddexp(np.log1p(-x), math.log(x) + A)) for x in q])
    return {"ln_S_over_0": s, "ln_C_over_0": lnmean(c), "S_over_C": math.exp(min(s - lnmean(c), 700)), "best_q": float(q[np.argmax(c)])}


def limits(T):
    """95 percent upper limit at each mass: total test statistic 2.71 below its maximum"""
    s = T.sum(0); out = np.full(len(s), np.nan)
    for i, r in enumerate(s):
        j = int(np.argmax(r)); k = np.where(r[j:] < r[j] - 2.71)[0]
        if len(k):
            k = j + k[0]; f = (r[k - 1] - (r[j] - 2.71)) / (r[k - 1] - r[k]); out[i] = 10 ** (LS[k - 1] + f * STEP)
    return out


def excluded_up_to(ul):
    ok = [i for i in range(len(LM)) if 10 ** LM[i] >= 5]
    last = None
    for i in ok:
        if not ul[i] < D["thermal"]:
            break
        last = i
    if last is None:
        return 0.0
    if last == len(LM) - 1:
        return 10 ** LM[-1]
    a, b = math.log(ul[last] / D["thermal"]), math.log(ul[last + 1] / D["thermal"])
    return float(10 ** (LM[last] - a / (b - a) * (LM[1] - LM[0])))


def may_be_empty(T, p):
    return 2 * np.logaddexp(np.log1p(-p)[:, None, None] + T / 2, np.log(p)[:, None, None])


# ---- invented galaxies -------------------------------------------------------------------------------------------------
def invented(logj, sens, sv, rng, hot=0, scatter=0.0):
    """Gaussian fluxes: signal sv x J (sv = 0: none), 'hot' galaxies with an unrelated source ; sens: flux error of each galaxy"""
    J = 10 ** (logj - 18); f = sv * J * 10 ** (scatter * rng.normal(size=len(J))) + sens * rng.normal(size=len(J))
    if hot:
        k = rng.choice(len(J), hot, replace=False); f[k] += rng.uniform(2.5, 4.5, hot) * sens[k]
    s = 10 ** LS[None, :] * J[:, None]
    return ((2 * s * f[:, None] - s**2) / sens[:, None] ** 2)[:, None, :]


def checks():
    rng = np.random.default_rng(1); n = 50; logj = rng.normal(17.8, 0.7, n); sens = 3e-26 * 10 ** rng.normal(0, 0.15, n)
    out = {}
    T = invented(logj, sens, 0.0, rng)
    out["shift_undone"] = float(np.max(np.abs(shift(shift(T, np.full(n, 3 * STEP)), np.full(n, -3 * STEP))[:, :, 5:-5] - T[:, :, 5:-5])))
    bx = np.ix_([0], (LS >= -27) & (LS <= -24))
    for name, a in (("nothing", {"sv": 0.0}), ("signal", {"sv": 2.0e-26, "scatter": 0.2}), ("unrelated_sources", {"sv": 0.0, "hot": 8})):
        p, r = [], []
        for _ in range(40):
            T = invented(logj, sens, rng=rng, **a)
            p.append(shuffled(T, logj, 200, int(rng.integers(1e9)))["p"]); r.append(duel(T, bx)["ln_S_over_0"] - duel(T, bx)["ln_C_over_0"])
        out[name] = {"median_p": float(np.median(p)), "share_p_below_0.05": float(np.mean(np.array(p) <= 0.05)), "median_ln_S_over_C": float(np.median(r)), "share_S_over_C_above_20": float(np.mean(np.array(r) > math.log(20)))}
    q = invented(np.full(30, 18.0), np.full(30, 4e-26), 5e-26, np.random.default_rng(3)).repeat(40, 1)
    out["sensitivity_recovered"] = {"value": float(np.median(sensitivities(q, 5))), "expected": 4e-26}
    s = 10 ** LS; T = (-(s / 1e-26) ** 2)[None, None, :].repeat(40, 1)
    out["limit_of_a_null_galaxy"] = {"value": float(limits(T)[10]), "expected": 1e-26 * math.sqrt(2.71)}
    out["empty_galaxy_saturates"] = {"value": float(may_be_empty(np.full((1, 1, 1), -500.0), np.array([0.2]))[0, 0, 0]), "expected": 2 * math.log(0.2)}
    return out


def sensitivities(T, m):
    """error on sigma v from each real galaxy alone at mass index m : distance between the maximum of its table and a drop of 1.
    Two earlier versions fitted a parabola and were wrong (rounding, then the soft tail left by the uncertainty on J) ; they made every
    galaxy look nearly blind. The verdict never used this function."""
    w = []
    for t in T[:, m, :]:
        j = int(np.argmax(t)); k = np.where(t[j:] < t[j] - 1)[0]
        if not len(k):
            w.append(1e-22); continue
        k = j + k[0]; f = (t[k - 1] - (t[j] - 1)) / (t[k - 1] - t[k])
        top = 10 ** LS[j] if t[j] > 0.05 else 0.0
        w.append(max(10 ** (LS[k - 1] + f * STEP) - top, 1e-28))
    return np.array(w)


def power(T, logj, m, sv, n=200, seed=5):
    """share of simulated true signals that pass p <= 0.05 and <= 0.01, with the sensitivity of each real galaxy at the preferred mass"""
    rng = np.random.default_rng(seed); sens = sensitivities(T, m) * 10 ** (logj - 18)
    r = [invented(logj, sens, sv, rng, scatter=0.25) for _ in range(n)]
    p = np.array([shuffled(t, logj, 200, int(rng.integers(1e9)))["p"] for t in r])
    return {"p_below_0.05": float(np.mean(p <= 0.05)), "p_below_0.01": float(np.mean(p <= 0.01)), "median_p": float(np.median(p)), "median_TS": float(np.median([peak(t)[0] for t in r]))}


def main():
    d = load(); out = {"samples": {}, "limits": {}}
    sub = d["subsample"]; out["subsample_labels"] = {str(k): int(np.sum(sub == k)) for k in np.unique(sub)}
    N = {"measured": 30, "benchmark": 42, "inclusive": 50}
    for ch in ("bb", "tau"):
        out["samples"][ch] = {}
        for name, n in N.items():
            T, lj = d[ch][:n].astype(float), d["logj"][:n]
            t, m, k = peak(T)
            out["samples"][ch][name] = {"TS": t, "mass_gev": 10 ** LM[m], "sigmav": 10 ** LS[k], "shuffle": shuffled(T, lj, D["shuffles"]), "duel": duel(T)}
            if ch == "bb":
                out["samples"][ch][name]["power"] = power(T, lj, m, 10 ** LS[k])
    T, lj = d["bb"].astype(float), d["logj"]; t0, m0, k0 = peak(T)
    out["one_galaxy_removed"] = sorted(({"name": str(d["names"][i]), "TS_without": peak(np.delete(T, i, 0))[0], "own_TS_at_common_fit": float(T[i, m0, k0]), "own_best_TS": float(T[i].max()), "log10_J": float(lj[i]), "special": bool(i >= 42)} for i in range(len(T))), key=lambda r: r["TS_without"])
    p = np.where(np.arange(50) < 30, D["empty"]["measured"], D["empty"]["others"])
    for ch in ("bb", "tau"):
        T = d[ch][:42].astype(float); q = p[:42]
        ver = {"benchmark": T, "may_be_empty": may_be_empty(T, q)}
        for s in D["j_shifts_dex"]:
            ver[f"may_be_empty_J_over_{round(10**s)}"] = may_be_empty(shift(T, np.full(42, -s)), q)
        out["limits"][ch] = {k: {"thermal_excluded_up_to_gev": excluded_up_to(limits(v)), "limit": {str(round(10 ** LM[i], 1)): float(limits(v)[i]) for i in range(6, 31, 2)}} for k, v in ver.items()}
    a = out["samples"]["bb"]["inclusive"]; R = D["rules"]
    out["verdict"] = "credible signal" if a["shuffle"]["p"] <= R["p_signal"] and a["duel"]["S_over_C"] >= R["bayes_signal"] else ("not a dark matter signal" if a["shuffle"]["p"] >= R["p_none"] and a["duel"]["S_over_C"] <= R["bayes_none"] else "undecided")
    return out


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else ""
    if a == "convert":
        convert(sys.argv[2]); sys.exit()
    res = checks() if a == "checks" else main()
    json.dump(res, open(os.path.join(ROOT, "results", "tour44_fermi_checks_v94.json" if a == "checks" else "tour44_fermi_v94.json"), "w"), indent=1)
    print(json.dumps(res, indent=1)[:9000])
