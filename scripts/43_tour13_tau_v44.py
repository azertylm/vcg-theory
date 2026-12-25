#!/usr/bin/env python3
"""Note V44, tour 13, volet A : c2, A_L et w0wa sans la polarisation du CMB à grande échelle (section 26).

Hors audit. Demande la sortie du script 41.
    python scripts/43_tour13_tau_v44.py        # environ 30 min
Sortie : results/tour13_tau_v44.json

P' = P sans le bas multipôle EE (SRoll2). A. Émulateurs.  B. Meilleurs ajustements.  C. Chaînes.  D. Recalcul exact.
E. Données synthétiques sans bruit où c2 = 0 : valeur de référence de moyenne / écart-type.
"""
import importlib.util
import json
import os
import sys
import time

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))


def _load(name, file):
    s = importlib.util.spec_from_file_location(name, os.path.join(BASE, "scripts", file))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


C = _load("t12duel", "39_tour12_duel_v44.py")
T = _load("t13train", "41_tour13_entrainement_v44.py").T
C.T = T
L, BANK, QUADS, EMU = C.L, C.BANK, C.QUADS, C.EMU
OUT = os.path.join(BASE, "results", "tour13_tau_v44.json")
CHAINDIR = os.path.join(os.path.dirname(BASE), "tour13_chaines_v44")
NOTAU = [0, 1, 2, 3, 4, 6, 7]


class Emu(C.Emu):
    """Same emulator; the amplitude parameter is ln(10^10 A_s) - 2 tau and the inner box ignores tau."""

    def amp(self, u, kind):
        d = T.HALF[self.fam] * u
        return np.ones(d.shape[:-1]) if kind == 0 else np.exp(d[..., 3]) if kind == 1 else np.exp(d[..., 3] + 2 * d[..., 5])

    def inner(self, U):
        return (np.max(np.abs(U[:, NOTAU]), 1) <= 0.5) & (U[:, 8] <= 0)

    def fit(self, sel):
        U = self.U[sel]
        w, F, self.W = np.where(self.inner(U), 1.0, 0.5)[:, None], self.feats(U), {}
        for k in C.VEC:
            Y = self.V[k][sel] / self.amp(U, C.AMP.get(k, 0))[:, None]
            Y = np.sqrt(Y) if k == "lee" else Y
            sc = np.std(Y, 0) + 1e-300
            self.W[k] = np.linalg.lstsq(F * w, Y / sc * w, rcond=None)[0] * sc

    def check(self, n=45):
        te = np.random.default_rng(1).choice(np.flatnonzero(self.inner(self.U)), n, replace=False)
        self.fit(np.setdiff1d(np.arange(len(self.U)), te))
        out = {"n_models": len(self.U), "n_test": n, "n_terms": len(self.expo)}
        for m, q in (("cs", "pr4cmb"), ("pr4", "pr4"), ("bao", "bao")):
            d = self.vec(m, self.U[te]) - self.V[m][te]
            x = np.einsum("ij,ij->i", d @ BANK[q].prec, d)
            out[m] = {"median_chi2_of_error": float(np.median(x)), "max": float(x.max())}
        out["lee_rms_relative"] = float(np.std(self.vec("lee", self.U[te]) / self.V["lee"][te] - 1))
        self.fit(np.arange(len(self.U)))
        return out


C.Emu = Emu
TAU_FLOOR = 0.01


class Like(C.Like):
    """Adds the low-l TT likelihood alone ('lowtt') and a floor on tau."""

    def __init__(self, model, data, mnu, floor=TAU_FLOOR, positive=False):
        super().__init__(model, data, mnu)
        self.lo[5] = (floor - T.CEN[self.fam][5]) / T.HALF[self.fam][5]
        if positive:
            i = self.names.index("c2_khronon")
            self.lo[i] = (0 - T.CEN[self.fam][i]) / T.HALF[self.fam][i]

    def parts(self, x):
        full, self.data = self.data, tuple(k for k in self.data if k != "lowtt")
        try:
            out = super().parts(x)
        finally:
            self.data = full
        if "lowtt" in full:
            u, c = self.split(x)
            out["lowtt"] = -2 * BANK["ltt"].loglike(EMU[self.fam].vec("ltt", u), c["Apl"])
        return out

    def exact(self, x):
        full, self.data = self.data, tuple(k for k in self.data if k != "lowtt")
        try:
            tot = super().exact(x)
        finally:
            self.data = full
        if "lowtt" in full:
            u, c = self.split(x)
            v = T.vectors(self.fam, T.CEN[self.fam] + T.HALF[self.fam] * u[0], float(np.load(os.path.join(T.OUT, "fiducial.npz"))["rd"]))
            tot -= 2 * float(BANK["ltt"].loglike(v["ltt"][None], np.array([float(c["Apl"][0])]))[0])
        return tot


P1, S1 = ("pr4cmb", "lowtt", "pr4", "bao"), ("pr4cut", "act", "spt", "lowtt", "joint", "bao")
DATA = {"P": C.BASEDATA["P"], "P'": P1, "P'+SN": P1 + ("sn",), "P+SN": C.BASEDATA["P"] + ("sn",), "S'": S1,
        "P'J": ("pr4cmb", "lowtt", "joint", "bao")}  # P'J : PR4 + ACT + SPT lensing, to compare tau with the published values
PLAN = [("P", "libre", ("LCDM", "c2", "w0wa")), ("P'", "libre", ("LCDM", "c2", "AL_a", "w0wa")), ("P'", "fixe", ("LCDM", "c2", "AL_a", "w0wa")),
        ("P'+SN", "libre", ("LCDM", "c2", "w0wa")), ("P+SN", "libre", ("LCDM", "c2", "w0wa")), ("S'", "libre", ("LCDM", "c2", "AL_a")),
        ("P'J", "fixe", ("LCDM", "c2")), ("P'J", "libre", ("LCDM", "c2"))]


def fits(out, floor=TAU_FLOOR, plan=PLAN):
    best = {}
    for d, nu, models in plan:
        r = {}
        for m in models:
            lk = Like(m, DATA[d], nu, floor)
            st = [C.start(lk)]
            for (dd, nn, mm), (x, _) in list(best.items())[-12:]:
                if mm == m or (dd == d and nn == nu):
                    st.append(C.start(lk, x, Like(mm, DATA[dd], nn, floor)))
            v, x = C.optimise(lk, st[:1] + st[-3:])
            best[(d, nu, m)] = (x, v)
            r[m] = {"minus2lnP": v, **C.describe(lk, x)}
        ref = r["LCDM"]["minus2lnP"]
        for m in r:
            r[m]["gain_over_lcdm"] = ref - r[m]["minus2lnP"]
        r["c2"]["gain_c2_positive"] = r["c2"]["gain_over_lcdm"] if r["c2"]["c2_khronon"] >= 0 else 0.0
        if "w0wa" in r:
            r["delta_c2_minus_w0wa"] = r["c2"]["minus2lnP"] - r["w0wa"]["minus2lnP"]
        out.setdefault(d, {})[nu] = r
        print(d, nu, {m: (round(r[m]["gain_over_lcdm"], 2), round(r[m]["tau_reio"], 4)) for m in models}, "c2", r["c2"]["c2_khronon"], flush=True)
    return best


def tau_summary(lk, x):
    p = lk.par(lk.split(x)[0])
    out = {"tau": C.C11.stats(p["tau_reio"])}
    if "c2_khronon" in lk.ext:
        c, t = p["c2_khronon"], p["tau_reio"]
        q = c >= 0
        s = C.C11.stats(c[q])
        out.update(c2_positive={"mean": s[0], "sigma": s[1], "mean_over_sigma": s[0] / s[1], "q95": float(np.quantile(c[q], 0.95)), "fraction": float(q.mean())},
                   tau_c2_positive=C.C11.stats(t[q]), slope_dtau_dc2=float(np.polyfit(c[q], t[q], 1)[0]), corr_tau_c2=float(np.corrcoef(c[q], t[q])[0, 1]))
        o = q & (t >= 0.04)
        s = C.C11.stats(c[o])
        out["floor_0.04"] = {"c2": s, "mean_over_sigma": s[0] / s[1], "tau": C.C11.stats(t[o]), "fraction_of_positive": float(o.sum() / q.sum())}
    return out


def synthetic(best, fam="c2"):
    """Replaces PR4 CMB, PR4 lensing and BAO data by the LCDM best fit of P' (c2 = 0), without noise. Low-l TT keeps the real data."""
    lk = Like("LCDM", P1, "libre")
    x = best[("P'", "libre", "LCDM")][0]
    u, c = lk.split(x)
    e, q = EMU[fam], dict(QUADS[fam])
    cs = BANK["pr4cmb"]
    cal = cs.cal(1.0, 1.0, 1.0) * np.array([c["Apl"][0] ** 2, c["cTE"][0] * c["Apl"][0] ** 2, c["cEE"][0] * c["Apl"][0] ** 2])[cs.sp]
    q["pr4cmb"] = C.Quad(e.vec("cs", u)[0] / cal, cs.prec, cs.sp, e.W["cs"], 3)
    for k in ("pr4", "bao"):
        q[k] = C.Quad(e.vec(k, u)[0], BANK[k].prec, np.zeros(len(BANK[k].y), int), e.W[k], 1)
    keep, QUADS[fam] = QUADS[fam], q
    try:
        l2 = Like("c2", P1, "libre")
        x2, _, info = C.chain(l2, C.start(l2, x, lk))
        return {"truth": {k: float(v[0]) for k, v in lk.par(u).items()}, "chain": info, **tau_summary(l2, x2)}
    finally:
        QUADS[fam] = keep


CHAINS = [("P'", "libre", "LCDM"), ("P'", "libre", "c2"), ("P'", "libre", "w0wa"), ("P'", "libre", "AL_a"), ("P", "libre", "c2"), ("P", "libre", "LCDM"),
          ("P'", "fixe", "LCDM"), ("P'", "fixe", "c2"), ("P'J", "fixe", "LCDM"), ("P'J", "libre", "c2"), ("S'", "libre", "c2")]
EXACT = [("P'", "fixe", m) for m in ("LCDM", "c2")] + [("P'", "libre", m) for m in ("LCDM", "c2", "AL_a", "w0wa")] + [("P'+SN", "libre", m) for m in ("LCDM", "c2", "w0wa")]


def main():
    t0 = time.time()
    C.setup()
    out = {"script": "scripts/43_tour13_tau_v44.py", "A_emulators": {f: EMU[f].check() for f in EMU}}
    print(json.dumps(out["A_emulators"], indent=1), round(time.time() - t0), "s", flush=True)
    out["B_best_fits"] = {}
    best = fits(out["B_best_fits"])
    out["B_best_fits_tau_floor_0.04"] = {}
    fits(out["B_best_fits_tau_floor_0.04"], 0.04, [PLAN[1]])
    out["C_chains"] = {}
    os.makedirs(CHAINDIR, exist_ok=True)
    for d, nu, m in CHAINS:
        lk = Like(m, DATA[d], nu)
        x, lp, info = C.chain(lk, best[(d, nu, m)][0])
        np.savez(os.path.join(CHAINDIR, f"{d}_{nu}_{m}.npz".replace("'", "1")), x=x, lp=lp)
        r = out["C_chains"].setdefault(d, {}).setdefault(nu, {})[m] = {**C.chain_summary(lk, x, info), **tau_summary(lk, x)}
        print(d, nu, m, json.dumps({k: v for k, v in r.items() if k not in ("H0", "sigma8")}), round(time.time() - t0), "s", flush=True)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
    out["E_synthetic_c2_zero"] = synthetic(best)
    print("synthétique", json.dumps(out["E_synthetic_c2_zero"]), flush=True)
    out["D_exact"] = {}
    for d, nu, m in EXACT:
        x, v = best[(d, nu, m)]
        out["D_exact"].setdefault(d + " " + nu, {})[m] = {"emulator": v, "exact": Like(m, DATA[d], nu).exact(x)}
    for d, r in out["D_exact"].items():
        r["exact_gain_over_lcdm"] = {m: r["LCDM"]["exact"] - r[m]["exact"] for m in list(r) if m != "LCDM"}
        print("exact", d, r, flush=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print("fini", round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
