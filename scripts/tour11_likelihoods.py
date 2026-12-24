#!/usr/bin/env python3
"""Note V44, tour 11 : vraisemblances du CMB, du lentillage et des BAO, en numpy (section 22).

Données publiques, non copiées dans le dépôt (sources et empreintes : data/literature/paris_v44.yaml, bloc round11).
TOUR11_DATA désigne un dossier qui contient :
    cmblite/   archive Zenodo 20837482 (CamSpec PR4, ACT DR6, SPT-3G D1, bas multipôles)
    lens/      archive Zenodo 20988430 (lentillage ACT + Planck + SPT-3G et ses corrections)
    pr4lens/   dépôt carronj/planck_PR4_lensing, sous-dossier planckpr4lensing/data_pr4
    pr3lens/   dépôt CobayaSampler/planck_supp_data_and_covmats, sous-dossier lensing/2018
    pliklite/  dépôt heatherprince/planck-lite-py, sous-dossier data/planck2018_plik_lite
    bao/       dépôt CobayaSampler/bao_data, sous-dossier desi_bao_dr2
Unités : D_l = l(l+1)C_l/2pi en muK^2 pour TT, TE, EE, BB ; C_L^phiphi sans dimension.
"""
import json
import os

import numpy as np

ROOT = os.environ.get("TOUR11_DATA", "/home/claude/cosmo/data")
TWOPI = 2 * np.pi


def _npy(*p):
    return np.load(os.path.join(ROOT, *p), allow_pickle=False)


class LowTT:
    """Planck 2018 low-l TT (Commander), Gaussianised spline likelihood."""

    def __init__(self):
        d = ("cmblite", "planck_2018_lowl_TT")
        self.g, self.x = _npy(*d, "spline_cl_grid_Dell.npy"), _npy(*d, "spline_x_grid.npy")
        self.mu, self.prec = _npy(*d, "gaussianized_mean_x.npy"), _npy(*d, "gaussianized_precision_x.npy")
        self.off, self.b = float(_npy(*d, "normalization_offset.npy")), _npy(*d, "prior_bounds_Dell.npy")
        from scipy.interpolate import CubicSpline
        self.s = [CubicSpline(self.g[:, i], self.x[:, i]) for i in range(28)]
        self.ds = [s.derivative() for s in self.s]

    def loglike(self, dl, cal=1.0):
        """dl : (..., 28), D_l for l = 2..29."""
        d = np.asarray(dl) / np.asarray(cal)[..., None] ** 2
        x = np.stack([self.s[i](d[..., i]) for i in range(28)], -1)
        j = np.stack([self.ds[i](d[..., i]) for i in range(28)], -1)
        ok = np.all((d > self.b[:, 0]) & (d < self.b[:, 1]), -1) & np.all(j > 0, -1)
        r = x - self.mu
        with np.errstate(all="ignore"):
            out = np.sum(np.log(j), -1) - 0.5 * np.einsum("...i,ij,...j", r, self.prec, r) - self.off
        return np.where(ok, out, -np.inf)


class LowEE:
    """Planck 2018 low-l EE, SRoll2 tables. The table is linearly interpolated in D_l (exact = floor of the index)."""

    def __init__(self):
        self.t = _npy("cmblite", "planck_2018_lowl_EE_sroll2", "prob_table.npy")

    def loglike(self, dl, cal=1.0, exact=False):
        u = np.asarray(dl) / np.asarray(cal)[..., None] ** 2 / 1e-4
        ok = np.all((u >= 0) & (u < 2998), -1)
        u = np.clip(u, 0, 2998)
        i = np.floor(u).astype(int)
        c = np.arange(28)
        out = self.t[i, c] if exact else (lambda w: (1 - w) * self.t[np.maximum(i0, 0), c] + w * self.t[i0 + 1, c])(np.clip(u - 0.5 - (i0 := np.maximum(np.floor(u - 0.5).astype(int), 0)), 0, 1))
        return np.where(ok, out.sum(-1), -np.inf)


class CamSpec:
    """Planck PR4 CamSpec NPIPE, foreground marginalised; optional l cuts (for the combination with ACT and SPT)."""

    def __init__(self, cuts=None, prec=True):
        d = ("cmblite", "camspec_npipe_lite")
        y, ell = _npy(*d, "data_vector.npy"), _npy(*d, "ell.npy").astype(int)
        sp = np.repeat([0, 1, 2], [2471, 1971, 1971])
        keep = np.ones(len(y), bool) if cuts is None else ell <= np.array(cuts)[sp]
        self.keep, self.y, self.sp, self.ell = keep, y[keep], sp[keep], ell[keep]
        if prec:
            self.prec = np.linalg.inv(_npy(*d, "covariance.npy")[np.ix_(keep, keep)])

    def theory(self, s):
        return np.where(self.sp == 0, s["tt"][self.ell], np.where(self.sp == 1, s["te"][self.ell], s["ee"][self.ell]))

    def cal(self, A=1.0, te=1.0, ee=1.0):
        return np.array([1.0, te, ee])[self.sp] * A**2


class ACT:
    """ACT DR6 CMB-only."""

    def __init__(self, lmax=8501):
        d = ("cmblite", "act_dr6_cmbonly")
        self.y, self.prec = _npy(*d, "data_vector.npy"), _npy(*d, "precision.npy")
        self.w = [_npy(*d, f"window_{n}.npy") for n in ("TT_0_45", "TE_45_90", "EE_90_135")]
        self.l = _npy(*d, "window_ell_TT_0_45.npy")
        m = self.l <= lmax
        self.lost = max(float(np.abs(w[:, ~m]).sum(1).max()) for w in self.w)
        self.w, self.l = [w[:, m] for w in self.w], self.l[m]
        self.sp = np.repeat([0, 1, 2], 45)

    def theory(self, s):
        return np.concatenate([w @ s[x][self.l] for w, x in zip(self.w, ("tt", "te", "ee"))])

    def cal(self, A=1.0, P=1.0):
        return A**2 * np.array([1.0, P, P**2])[self.sp]


class SPT:
    """SPT-3G D1 TT/TE/EE, foreground marginalised (candl data model : aberration, then calibration, then binning)."""

    def __init__(self):
        d = ("cmblite", "spt3g_d1_tne_lite")
        self.y, self.prec = _npy(*d, "data_vector.npy"), _npy(*d, "precision.npy")
        self.w = [_npy(*d, f"window_{n}_lxl.npy") for n in ("TT", "TE", "EE")]
        self.l = _npy(*d, "theory_ell.npy")
        self.sp = np.repeat([0, 1, 2], [52, 72, 72])

    def theory(self, s):
        l, out = self.l.astype(float), []
        for w, x in zip(self.w, ("tt", "te", "ee")):
            D = s[x][self.l]
            dC = np.gradient(D * TWOPI / (l * (l + 1)))
            out.append(w @ (D + 0.0004826 * l * dC * l * (l + 1) / TWOPI))
        return np.concatenate(out)

    def cal(self, T=1.0, E=1.0):
        return T**2 * np.array([1.0, E, E**2])[self.sp]


class PlikLite:
    """Planck 2018 plik-lite TT, TE, EE (613 bins)."""

    def __init__(self):
        d = os.path.join(ROOT, "pliklite")
        w = np.loadtxt(os.path.join(d, "bweight.dat"))
        lo, hi = (np.loadtxt(os.path.join(d, n)).astype(int) for n in ("blmin.dat", "blmax.dat"))
        dat = np.loadtxt(os.path.join(d, "cl_cmb_plik_v22.dat"))
        self.y = dat[:, 1]
        from scipy.io import FortranFile
        C = FortranFile(os.path.join(d, "c_matrix_plik_v22.dat"), "r").read_reals(dtype=float).reshape(613, 613)
        C = np.tril(C) + np.tril(C, -1).T
        self.prec = np.linalg.inv(C)
        self.sp = np.repeat([0, 1, 2], [215, 199, 199])
        self.B = np.zeros((613, 2509))
        nb = {0: 215, 1: 199, 2: 199}
        k = 0
        for s in range(3):
            for i in range(nb[s]):
                self.B[k, lo[i] + 30:hi[i] + 31] = w[lo[i]:hi[i] + 1]
                k += 1

    def theory(self, s):
        l = np.arange(2509.0)
        f = np.zeros(2509)
        f[2:] = TWOPI / (l[2:] * (l[2:] + 1))
        c = [s[x][:2509] * f for x in ("tt", "te", "ee")]
        return np.concatenate([self.B[self.sp == i] @ c[i] for i in range(3)])

    def cal(self, A=1.0):
        return np.full(613, A**2)


class CMBLikesLensing:
    """Planck lensing in the CMBlikes .dataset format (PR4 or PR3), with the linear correction for the primary CMB."""

    def __init__(self, folder, name, marged=False):
        d = os.path.join(ROOT, folder)
        ini = {}
        for line in open(os.path.join(d, name + ("_CMBmarged" if marged else "") + ".dataset"), encoding="utf-8"):
            if "=" in line:
                a, b = line.split("=", 1)
                ini[a.strip()] = b.strip()
        self.y = np.loadtxt(os.path.join(d, ini["cl_hat_file"]))[:, 4]
        self.prec = np.linalg.inv(np.loadtxt(os.path.join(d, ini["covmat_fiducial"])))
        self.fid = np.loadtxt(os.path.join(d, ini["linear_correction_fiducial_file"]))[:, 1]
        n = len(self.y)
        self.W, self.K = np.zeros((n, 2501)), np.zeros((4, n, 2501))
        cols = ini["linear_correction_bin_window_in_order"].split()
        for i in range(n):
            a = np.loadtxt(os.path.join(d, ini["bin_window_files"].replace("%u", str(i + 1))))
            self.W[i, a[:, 0].astype(int)] = a[:, 1]
            a = np.loadtxt(os.path.join(d, ini["linear_correction_bin_window_files"].replace("%u", str(i + 1))))
            l = a[:, 0].astype(int)
            m = l <= 2500
            for j, c in enumerate(cols):
                self.K[("TT", "EE", "TE", "PP").index(c), i, l[m]] = a[m, 1 + j]

    def theory(self, s):
        l = np.arange(2501.0)
        pp = (l * (l + 1)) ** 2 / TWOPI * s["pp"][:2501]
        out = self.W @ pp - self.fid
        for K, x in zip(self.K, (s["tt"][:2501], s["ee"][:2501], s["te"][:2501], pp)):
            out = out + K @ x
        return out


class JointLensing:
    """ACT DR6 + Planck PR4 + SPT-3G lensing (arXiv:2504.20038), with normalisation and N1 corrections."""

    def __init__(self):
        d = ("lens", "act_planck_spt3g_lensing", "actplanckspt3g_baseline")
        self.y, self.prec = _npy(*d, "data_binned_clkk.npy"), _npy(*d, "cinv.npy")
        A, P, self.S = (_npy(*d, f"binmat_{x}.npy") for x in ("act", "planck", "spt"))
        c, n = os.path.join(ROOT, "lens", "like_corrs"), 3000
        cache = os.path.join(ROOT, "lens", "tour11_corr_cache.npz")

        def std(ls, m, k):
            s = int(ls[0])
            o = np.zeros(m.shape[:m.ndim - k] + (n,) * k)
            o[(Ellipsis,) + (slice(s, None),) * k] = m[(Ellipsis,) + (slice(0, n - s),) * k]
            return o

        f = np.loadtxt(os.path.join(c, "cosmo2017_10K_acc3_lensedCls.dat"))
        k = TWOPI / (f[:, 0] * (f[:, 0] + 1))
        self.f = {x: std(f[:, 0], f[:, i] * k, 1) for i, x in ((1, "tt"), (2, "ee"), (3, "bb"), (4, "te"))}
        p = np.loadtxt(os.path.join(c, "cosmo2017_10K_acc3_lenspotentialCls.dat"), usecols=[0, 5])
        self.f["kk"] = std(p[:, 0], p[:, 1] * TWOPI / 4, 1)
        if not os.path.exists(cache):
            out = {}
            for tag, B, norm, fal, pre in (("act", A, "norm_correction_matrix_Lmin0_Lmax4000.npy", "n0mv_fiducial_lmin600_lmax3000_Lmin0_Lmax4000.txt", ("N1der", "lmin600_lmax3000_full")),
                                           ("planck", P, "P18_norm_correction_matrix_Lmin0_Lmax3000.npy", "PLANCK_n0mv_fiducial_lmin600_lmax3000_Lmin0_Lmax3000.txt", ("N1_planck_der", "lmin100_lmax2048"))):
                m = np.load(os.path.join(c, norm), mmap_mode="r", allow_pickle=False)
                ls, fa = np.loadtxt(os.path.join(c, fal))
                fa = std(ls, fa, 1)
                w = np.zeros((B.shape[0], n))
                w[:, 2:] = B[:, 2:] * self.f["kk"][2:] / fa[2:]
                w[:, :2] = B[:, :2] * self.f["kk"][:2]
                for i, s in enumerate(("tt", "ee", "bb", "te")):
                    N = std(ls, np.loadtxt(os.path.join(c, f"{pre[0]}_{s.upper()}_{pre[1]}.txt")), 2)
                    out[f"{tag}_{s}"] = -2 * w @ np.asarray(m[i, :n, :n]) + B @ N
                N = std(ls, np.loadtxt(os.path.join(c, f"{pre[0]}_KK_{pre[1]}.txt")), 2)
                out[f"{tag}_kk"] = B @ N
            np.savez(cache, **out)
        z = np.load(cache, allow_pickle=False)
        self.R = {s: np.vstack([z["act_" + s], z["planck_" + s]]) for s in ("tt", "ee", "bb", "te", "kk")}
        self.B = np.vstack([A, P])

    def theory(self, s):
        l = np.arange(self.S.shape[1], dtype=float)
        kk = (l * (l + 1)) ** 2 / 4 * s["pp"][:len(l)]
        n = 3000
        out = self.B @ kk[:n] + self.R["kk"] @ (kk[:n] - self.f["kk"])
        k = np.zeros(n)
        k[2:] = TWOPI / (l[2:n] * (l[2:n] + 1))
        for x in ("tt", "ee", "bb", "te"):
            out = out + self.R[x] @ (s[x][:n] * k - self.f[x])
        return np.concatenate([out, self.S @ kk])


class BAO:
    """DESI DR2 BAO, 13 distances."""

    def __init__(self):
        r = [x.split() for x in open(os.path.join(ROOT, "bao", "desi_gaussian_bao_ALL_GCcomb_mean.txt"), encoding="utf-8") if x[0] != "#"]
        self.z, self.y, self.q = np.array([float(x[0]) for x in r]), np.array([float(x[1]) for x in r]), [x[2] for x in r]
        self.prec = np.linalg.inv(np.loadtxt(os.path.join(ROOT, "bao", "desi_gaussian_bao_ALL_GCcomb_cov.txt")))

    def theory(self, dm, dh, rd):
        """dm, dh : callables of z in Mpc."""
        f = {"DM_over_rs": lambda z: dm(z), "DH_over_rs": lambda z: dh(z), "DV_over_rs": lambda z: (z * dm(z) ** 2 * dh(z)) ** (1 / 3)}
        return np.array([f[q](z) for z, q in zip(self.z, self.q)]) / rd


def chi2(like, t, cal=1.0):
    r = like.y - t / cal
    return float(r @ like.prec @ r)


def reference():
    """Checks against reference values and official codes. Writes results/tour11_vraisemblances_v44.json.

    The archive ships one spectrum (CAMB) and five log-likelihoods, without the calibrations its author used. They were
    recovered on a grid of round values: A_planck = 0.99, calTE = 0.995, calEE = 1.005, A_act = 0.985, P_act = 1.015.
    candl, camb and TOUR11_PLIKLITE_DATA (Dl_planck2015fit.dat) are optional; a missing one is reported as null.
    """
    sp = _npy("cmblite", "camb_test_spec.npy")
    s = {"tt": sp[:, 0], "te": sp[:, 1], "ee": sp[:, 2]}
    ref = json.load(open(os.path.join(ROOT, "cmblite", "camb_test_reference.json"), encoding="utf-8"))
    c, a, q, out = CamSpec(), ACT(), SPT(), {}
    A = np.array([0.99])
    out["camspec"] = {"lnL": -0.5 * chi2(c, c.theory(s), c.cal(0.99, 0.995, 1.005)), "reference": ref["logl_camspec"]}
    out["act"] = {"lnL": -0.5 * chi2(a, a.theory(s), a.cal(0.985, 1.015)), "reference": ref["logl_act"]}
    out["low_tt"] = {"lnL": float(LowTT().loglike(s["tt"][None, 2:30], A)[0]), "reference": ref["logl_lowtt"]}
    out["low_ee_sroll2"] = {"lnL": float(LowEE().loglike(s["ee"][None, 2:30], A, exact=True)[0]), "reference": ref["logl_sroll2"]}
    try:
        import jax
        jax.config.update("jax_enable_x64", True)
        import candl
        lk = candl.Like(os.environ["TOUR11_SPT_YAML"])
        n, d = lk.ell_max + 1, []
        for t, e in ((1.0, 1.0), (0.985, 1.015), (1.004, 0.99)):
            par = {"Dl": {"ell": np.arange(2, n), **{x.upper(): s[x][2:n] for x in ("tt", "te", "ee")}}, "tau": 0.051, "Tcal": t, "Ecal": e}
            d.append(abs(float(lk.chi_square(par)) / chi2(q, q.theory(s), q.cal(t, e)) - 1))
        out["spt_against_candl_max_relative"] = max(d)
    except (ImportError, KeyError):
        out["spt_against_candl_max_relative"] = None
    try:
        f = np.loadtxt(os.environ["TOUR11_PLIKLITE_DATA"], unpack=True)
        t = {x: np.r_[0, 0, f[i]] for i, x in ((1, "tt"), (2, "te"), (3, "ee"))}
        k = PlikLite()
        out["plik_lite"] = {"lnL": -0.5 * chi2(k, k.theory(t)), "reference": -291.33481235418026}
    except KeyError:
        out["plik_lite"] = None
    try:
        import camb
        r = camb.get_results(camb.set_params(ombh2=0.022274, omch2=0.11913, cosmomc_theta=0.01040867, As=0.2132755716e-8, ns=0.96597,
                                             tau=0.0639, lens_potential_accuracy=1, lmax=4500, halofit_version="mead"))
        t, l = r.get_total_cls(4500, CMB_unit="muK"), np.arange(4501.0)
        g = np.r_[0, TWOPI / (l[1:] * (l[1:] + 1)) ** 2]
        t = {"tt": t[:, 0], "ee": t[:, 1], "bb": t[:, 2], "te": t[:, 3], "pp": r.get_lens_potential_cls(4500)[:, 0] * g}
        k = CMBLikesLensing("pr4lens", "pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1")
        out["lensing_pr4"] = {"chi2": chi2(k, k.theory(t)), "reference": 8.705}
    except ImportError:
        out["lensing_pr4"] = None
    return out


if __name__ == "__main__":
    o = {"script": "scripts/tour11_likelihoods.py", **reference()}
    print(json.dumps(o, indent=1))
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "tour11_vraisemblances_v44.json"), "w", encoding="utf-8") as fh:
        json.dump(o, fh, indent=1)
