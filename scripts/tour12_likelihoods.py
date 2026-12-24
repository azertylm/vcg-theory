#!/usr/bin/env python3
"""Note V44, tour 12 : croissance (ShapeFit de DESI DR1, fsigma8 de SDSS) et supernovas DES-Dovekie, en numpy (section 24).

Données publiques, non copiées dans le dépôt (data/literature/paris_v44.yaml, bloc round12) : TOUR11_DATA/fsbao (Zenodo
18629072), et le dépôt CobayaSampler/bao_data entier dans TOUR12_BAO.
"""
import os
import sys

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
import tour11_likelihoods as L  # noqa: E402

BAO = os.environ.get("TOUR12_BAO", "/home/claude/cosmo/bao_data")
BINS = (("LRG1", "LRG_w_rotated_shapefit_dr1_LRG_GCcomb_z0.4-0.6"), ("LRG2", "LRG_w_rotated_shapefit_dr1_LRG_GCcomb_z0.6-0.8"),
        ("LRG3", "LRG+ELG_LOPnotqso_w_rotated_shapefit_dr1_LRG_GCcomb_z0.8-1.1"),
        ("ELG2", "ELG_LOP_w_rotated_shapefit_dr1_ELG_LOP_GCcomb_z1.1-1.6"), ("QSO", "QSO_w_rotated_shapefit_dr1_QSO_GCcomb_z0.8-2.1"))
ZBAO = (0.510, 0.706, 0.934, 1.321, 1.484)
M_CORR = 0.756  # tanh(a ln(r_d/8)) / (2a), a = 0.6: table 9 quotes f sigma_s8, the covariance is that of f sqrt(A_p)


def load_yaml():
    with open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8") as f:
        return yaml.safe_load(f)["round12"]


def covariance(name):
    """Option C of arXiv:2602.18761: diagonal blocks of the chains, cross blocks of the mocks (exact for LRG1, LRG2, QSO)."""
    def get(kind):
        c = np.load(os.path.join(L.ROOT, "fsbao", f"covariance_{kind}_bao_dr2_{name}.npy"), allow_pickle=False)
        return (c + c.T) / 2
    a, m = get("block_diag_chains"), get("mocks_scaledby_chains")
    sa, sm = np.sqrt(np.diag(a)), np.sqrt(np.diag(m))
    x = m / np.outer(sm, sm) * np.outer(sa, sa)
    a[:4, 4:], a[4:, :4] = x[:4, 4:], x[4:, :4]
    return a


class ShapeFit:
    """DR1 ShapeFit given the DR2 BAO (the BAO themselves stay in L.BAO). m is marginalised (keep = q_iso, q_ap, df)."""

    def __init__(self, fid, keep=(0, 1, 2)):
        y, b = load_yaml()["shapefit_dr1"], L.BAO()
        d = {(round(z, 3), q): v for z, q, v in zip(b.z, b.q, b.y)}
        self.fid, self.keep, self.K, ys, cs = fid, list(keep), [], [], []
        gb = fid["geo_bao"].reshape(5, 2)
        for i, (n, f) in enumerate(BINS):
            C = covariance(f)
            o = np.array(y[n], float)
            o[2] *= np.exp(-M_CORR * o[3])
            dm, dh = d[(ZBAO[i], "DM_over_rs")], d[(ZBAO[i], "DH_over_rs")]
            ob = np.array([(ZBAO[i] * dm**2 * dh) ** (1 / 3) / gb[i, 0], dh / dm / gb[i, 1]])
            K = np.linalg.solve(C[4:, 4:], C[4:, self.keep]).T
            self.K.append(K)
            ys.append(o[self.keep] - K @ ob)
            cs.append(np.linalg.inv(C[np.ix_(self.keep, self.keep)] - K @ C[4:, self.keep]))
        self.y, k = np.concatenate(ys), len(self.keep)
        self.prec = np.zeros((5 * k, 5 * k))
        for i, c in enumerate(cs):
            self.prec[i * k:(i + 1) * k, i * k:(i + 1) * k] = c

    def theory(self, fap, geo_sf, geo_bao, dm=0.0):
        """Vectorised over a leading axis: fap (..., 5), geo_* (..., 10)."""
        s, b = geo_sf / self.fid["geo_sf"], geo_bao / self.fid["geo_bao"]
        out = []
        for i in range(5):
            v = np.stack([s[..., 2 * i], s[..., 2 * i + 1], fap[..., i] / self.fid["fap"][i], np.broadcast_to(dm, fap[..., i].shape)], -1)
            out.append(v[..., self.keep] - b[..., 2 * i:2 * i + 2] @ self.K[i].T)
        return np.concatenate(out, -1)


class SDSS:
    """f sigma_8 of BOSS DR12 and eBOSS DR16 (LRG, QSO), marginalised over the distances."""

    def __init__(self):
        y, c = [], np.zeros((4, 4))
        r = [x.split() for x in open(os.path.join(BAO, "sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8.dat"), encoding="utf-8") if x.strip()]
        C = np.loadtxt(os.path.join(BAO, "sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8_covtot.txt"))
        i = [j for j, x in enumerate(r) if x[2] == "f_sigma8"]
        y += [float(r[j][1]) for j in i]
        c[:3, :3] = C[np.ix_(i, i)]
        r = [x.split() for x in open(os.path.join(BAO, "sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8.dat"), encoding="utf-8") if x.strip()]
        y.append(float(r[2][1]))
        c[3, 3] = np.loadtxt(os.path.join(BAO, "sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8_covtot.txt"))[2, 2]
        self.y, self.prec, self.err = np.array(y), np.linalg.inv(c), np.sqrt(np.diag(c))


class Supernovae:
    """DES-Dovekie, absolute magnitude marginalised, flat universe with (Omega_m, w0, wa)."""

    def __init__(self, folder=os.environ.get("TOUR11_SN", "/home/claude/cosmo/sn_data/DES-Dovekie")):
        d = np.genfromtxt(os.path.join(folder, "DES-Dovekie_HD.csv"), delimiter=",", names=True)
        z = np.load(os.path.join(folder, "covtot_inv_000.npz"), allow_pickle=False)
        n = len(d)
        P = np.zeros((n, n))
        P[np.triu_indices(n)] = z["cov"]
        P = P + P.T - np.diag(np.diag(P))
        one = P.sum(1)
        self.P = P - np.outer(one, one) / one.sum()
        self.zc, self.zh, self.mu = d["zHD"], d["zHEL"], d["MU"]
        self.g = np.linspace(0, self.zc.max() * 1.001, 1501)

    def dm(self, z, om, w0=-1.0, wa=0.0):
        a = 1 / (1 + self.g)
        e = 1 / np.sqrt(om * a**-3 + (1 - om) * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a)))
        chi = np.r_[0, np.cumsum(0.5 * (e[1:] + e[:-1]) * np.diff(self.g))]
        return np.interp(z, self.g, chi)

    def chi2(self, om, w0=-1.0, wa=0.0):
        r = self.mu - 5 * np.log10((1 + self.zh) * self.dm(self.zc, om, w0, wa))
        return float(r @ self.P @ r)
