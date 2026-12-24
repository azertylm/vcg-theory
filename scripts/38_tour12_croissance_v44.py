#!/usr/bin/env python3
"""Note V44, tour 12 : validation de la vraisemblance ShapeFit contre les chaînes publiques de ses auteurs (section 24).

Hors audit (environ 5 min). Les chaînes de l'arXiv:2602.18761 (Zenodo 18629072, paper_data.tar.gz) donnent leur chi2 DESI
pour chaque cosmologie : on le recalcule ici et on regarde l'écart-type du résidu.
Sortie : results/tour12_croissance_v44.json
"""
import glob
import importlib.util
import json
import os
from multiprocessing import Pool

import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t12train", os.path.join(BASE, "scripts", "37_tour12_entrainement_v44.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)
import tour12_likelihoods as G  # noqa: E402

OUT = os.path.join(BASE, "results", "tour12_croissance_v44.json")
CHAINS = {"ShapeFit seul (w0wa)": ("wowacdm", "desi_sf_schoneberg_ns10"), "tout DESI (LCDM)": ("lcdm", "desi_all_schoneberg_ns10"),
          "tout DESI (w0wa)": ("wowacdm", "desi_all_schoneberg_ns10")}
F = T.fiducial()
RD = float(F["rd"])


def slope(p, h, rd):
    om, s, e = p["omega_b"] + p["omega_cdm"] + 0.06 / 93.14, rd / RD, 1e-3
    k = np.pi / RD / s * np.exp(np.array([-e, e]))
    return float(np.diff(np.log(T.nowiggle(k, om, p["omega_b"], h, p["n_s"])))[0] / (2 * e))


M0 = slope(T.FID, T.FID["h"], RD)


def one(p):
    from classy import Class
    c = Class()
    c.set(dict(p, output="mPk", **{"P_k_max_1/Mpc": 3.0, "z_max_pk": 3.0}))
    c.compute()
    g = T.growth(c, p, RD)
    g["dm"] = slope(p, c.h(), c.rs_drag()) - M0
    b = T.L.BAO()
    g["bao"] = b.theory(lambda z: (1 + z) * c.angular_distance(z), lambda z: 1 / c.Hubble(z), c.rs_drag())
    c.struct_cleanup()
    return g


def main(n=120):
    like, bao = G.ShapeFit(F, keep=(0, 1, 2, 3)), T.L.BAO()
    lya = np.arange(13) >= 11
    out = {"script": "scripts/38_tour12_croissance_v44.py", "n_per_chain": n, "fiducial_fsigma8_sdss_z": F["fs8_sdss"].tolist(), "chains": {}}
    for name, (model, run) in CHAINS.items():
        f = [x for x in glob.glob(os.path.join(T.L.ROOT, "fsbao", "x", "**", model, "offdiag_mock", run, "chain.1.txt"), recursive=True)][0]
        h = open(f, encoding="utf-8").readline().replace("#", "").split()
        d = dict(zip(h, np.loadtxt(f).T))
        m = len(d["h"])
        idx = np.random.default_rng(1).choice(np.arange(m // 4, m), n, replace=False)
        ps = []
        for i in idx:
            p = dict(T.FID, omega_b=d["omega_b"][i], omega_cdm=d["omega_cdm"][i], h=d["h"][i], A_s=d["As"][i], n_s=d["n_s"][i])
            if model == "wowacdm":
                p.update(Omega_Lambda=0, w0_fld=d["w"][i], wa_fld=d["wa"][i])
            ps.append(p)
        with Pool(2) as pool:
            g = pool.map(one, ps)
        sf = np.array([(lambda r: r @ like.prec @ r)(like.y - like.theory(x["fap"], x["geo_sf"], x["geo_bao"], x["dm"])) for x in g])
        # the conditional chi2 needs the BAO block of the same matrices to rebuild the joint chi2 of the authors
        jb, jl = np.zeros(n), np.zeros(n)
        for j, x in enumerate(g):
            r = bao.y - x["bao"]
            cov = np.linalg.inv(bao.prec)
            jb[j] = r[~lya] @ np.linalg.solve(cov[np.ix_(~lya, ~lya)], r[~lya])
            jl[j] = r[lya] @ np.linalg.solve(cov[np.ix_(lya, lya)], r[lya])
        ref, alone = d["chi2__DESI"][idx], None
        if "sf_" in run:  # ShapeFit alone: unconditional 4x4 blocks
            y = G.load_yaml()["shapefit_dr1"]
            alone = np.zeros(n)
            for i, (b, fn) in enumerate(G.BINS):
                C = G.covariance(fn)[:4, :4]
                o = np.array(y[b], float)
                o[2] *= np.exp(-G.M_CORR * o[3])
                v = np.array([[x["geo_sf"][2 * i] / F["geo_sf"][2 * i], x["geo_sf"][2 * i + 1] / F["geo_sf"][2 * i + 1], x["fap"][i] / F["fap"][i], x["dm"]] for x in g])
                alone += np.einsum("ij,jk,ik->i", o - v, np.linalg.inv(C), o - v)
            res = {"residual_std": float((alone - ref).std()), "correlation": float(np.corrcoef(alone, ref)[0, 1])}
        else:
            res = {"residual_std_without_lya": float((sf + jb - ref).std()), "residual_std_with_lya": float((sf + jb + jl - ref).std()),
                   "correlation_without_lya": float(np.corrcoef(sf + jb, ref)[0, 1])}
        res["spread_of_their_chi2"] = float(ref.std())
        out["chains"][name] = res
        print(name, res, flush=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
