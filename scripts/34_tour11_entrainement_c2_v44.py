#!/usr/bin/env python3
"""Note V44, tour 11 : calculs exacts de CLASS (avec c2) qui servent à construire l'émulateur (section 22).

Hors audit (environ 8 s par modèle sur deux coeurs). Reprend là où il s'est arrêté. Le tour 11 a utilisé 321 modèles sur les 600 prévus :
l'erreur de l'émulateur était déjà de l'ordre de 1e-4 en chi2 (script 35, emulator_check).
    python scripts/34_tour11_entrainement_c2_v44.py [N]
Sortie, hors dépôt : ../tour11_train_v44/*.npz, un fichier par modèle.
"""
import os
import sys
from multiprocessing import Process

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, "scripts"))
sys.path.insert(0, os.environ.get("CLASS_C2", "/home/claude/cosmo/py_c2"))
import tour11_likelihoods as L  # noqa: E402

OUT = os.environ.get("TOUR11_TRAIN", os.path.join(os.path.dirname(BASE), "tour11_train_v44"))
NAMES = ("omega_b", "omega_cdm", "100*theta_s", "ln10^{10}A_s", "n_s", "tau_reio", "c2_khronon")
CEN = np.array([0.0223, 0.1183, 1.0420, 3.050, 0.967, 0.058, 0.004])
HALF = np.array([0.0009, 0.0085, 0.0030, 0.110, 0.032, 0.038, 0.018])
LMAX, TCMB = 6200, 2.7255e6
PREC = {"non_linear": "hmcode", "l_linstep": 25, "l_logstep": 1.06, "perturbations_sampling_stepsize": 0.07, "delta_l_max": 800,
        "P_k_max_1/Mpc": 5.0}
_L = {}


def spectra(par, **extra):
    from classy import Class
    p = {"output": "tCl,pCl,lCl,mPk", "lensing": "yes", "modes": "s", "l_max_scalars": LMAX, "N_ur": 2.0308, "N_ncdm": 1, "m_ncdm": 0.06}
    p.update(PREC)
    p.update(dict(zip(NAMES, map(float, par))))
    p.update(extra)
    c = Class()
    c.set(p)
    c.compute()
    cl, raw = c.lensed_cl(), c.raw_cl()
    n = len(cl["tt"])
    l = np.arange(n, dtype=float)
    f = l * (l + 1) / (2 * np.pi) * TCMB**2
    s = {x: np.zeros(9000) for x in ("tt", "te", "ee", "bb", "pp")}
    for x in ("tt", "te", "ee", "bb"):
        s[x][:n] = cl[x] * f
    s["pp"][:len(raw["pp"])] = raw["pp"]
    return s, c


def likes():
    if not _L:
        _L.update(cs=L.CamSpec(prec=False), act=L.ACT(), spt=L.SPT(), plik=L.PlikLite(), joint=L.JointLensing(), bao=L.BAO(),
                  pr4=L.CMBLikesLensing("pr4lens", "pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1"),
                  pr3=L.CMBLikesLensing("pr3lens", "smicadx12_Dec5_ftl_mv2_ndclpp_p_teb_consext8"))
    return _L


def vectors(par, **extra):
    """Every theory vector needed by the likelihoods, computed exactly."""
    s, c = spectra(par, **extra)
    k = likes()
    out = {n: k[n].theory(s) for n in ("cs", "act", "spt", "plik", "joint", "pr4", "pr3")}
    out["ltt"], out["lee"] = s["tt"][2:30].copy(), s["ee"][2:30].copy()
    rd = c.rs_drag()
    out["bao"] = k["bao"].theory(lambda z: (1 + z) * c.angular_distance(z), lambda z: 1 / c.Hubble(z), rd)
    b = 1 + 1.5 * par[-1]
    om = c.Omega_m()
    out["der"] = np.array([c.h(), c.sigma8(), om, rd, c.theta_s_100(), c.sigma8() * np.sqrt(om / 0.3), om / b])
    out["pp"] = s["pp"][2:1001].copy()
    c.struct_cleanup()
    return out


def design(n):
    """Half of the points fill the box, the other half fill a box half as wide (scrambled Sobol sequence, fixed seed)."""
    from scipy.stats import qmc
    u = 2 * qmc.Sobol(7, seed=20261224).random(1024)[:n] - 1
    u[1::2] *= 0.5
    return u


def work(todo):
    for i, u in todo:
        f = os.path.join(OUT, f"{i:04d}.npz")
        if os.path.exists(f):
            continue
        try:
            v = vectors(CEN + HALF * u)
            np.savez(f + ".tmp.npz", u=u, **v)
            os.replace(f + ".tmp.npz", f)
        except Exception as e:  # noqa: BLE001
            print(i, u, str(e)[-300:], flush=True)
        if i % 20 < 2:
            print(i, flush=True)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    os.makedirs(OUT, exist_ok=True)
    pts = list(enumerate(design(N)))
    ps = [Process(target=work, args=(pts[j::2],)) for j in range(2)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    print("fini", len(os.listdir(OUT)))
