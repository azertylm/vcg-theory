#!/usr/bin/env python3
"""Note V44, tour 12 : calculs exacts de CLASS pour les deux émulateurs (section 24).

Hors audit (environ 9 s par modèle sur deux coeurs). Reprend là où il s'est arrêté.
    python scripts/37_tour12_entrainement_v44.py c2|w N
Famille "c2" : c2, A_L, somme des masses de neutrinos. Famille "w" : w_p = w0 + 0.37 wa, wa, somme des masses (PPF).
Sortie, hors dépôt : ../tour12_train_v44/<famille>/*.npz
"""
import importlib.util
import os
import sys
from multiprocessing import Process

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t11train", os.path.join(BASE, "scripts", "34_tour11_entrainement_c2_v44.py"))
T11 = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T11)
L = T11.L
OUT = os.environ.get("TOUR12_TRAIN", os.path.join(os.path.dirname(BASE), "tour12_train_v44"))
WP = 0.37
COSMO = ("omega_b", "omega_cdm", "100*theta_s", "ln10^{10}A_s", "n_s", "tau_reio")
NAMES = {"c2": COSMO + ("c2_khronon", "A_L", "sum_mnu"), "w": COSMO + ("w_p", "wa_fld", "sum_mnu")}
CEN = {"c2": np.r_[T11.CEN[:6], 0.004, 1.05, 0.18], "w": np.r_[T11.CEN[:6], -1.06, -1.35, 0.18]}
HALF = {"c2": np.r_[T11.HALF[:6], 0.018, 0.25, 0.18], "w": np.r_[T11.HALF[:6], 0.22, 2.25, 0.18]}
# DESI ShapeFit bins : name, z of the DR1 full shape, z of the DR2 BAO
FSBINS = (("LRG1", 0.510, 0.510), ("LRG2", 0.706, 0.706), ("LRG3", 0.919, 0.934), ("ELG2", 1.317, 1.321), ("QSO", 1.491, 1.484))
ZSDSS = (0.38, 0.51, 0.698, 1.48)
ZGRID = np.r_[0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5]
# DESI fiducial cosmology (Planck 2018), used only as the unit of the compressed parameters
FID = {"omega_b": 0.02237, "omega_cdm": 0.12, "h": 0.6736, "A_s": 2.0830e-9, "n_s": 0.9649, "N_ur": 2.0328, "N_ncdm": 1,
       "m_ncdm": 0.06, "tau_reio": 0.0544}


def nowiggle(k, om, ob, h, ns):
    """Eisenstein and Hu 1998 no-wiggle P(k), k in 1/Mpc, arbitrary amplitude."""
    s = 44.5 * np.log(9.83 / om) / np.sqrt(1 + 10 * ob**0.75)
    a = 1 - 0.328 * np.log(431 * om) * ob / om + 0.38 * np.log(22.3 * om) * (ob / om) ** 2
    q = k * (2.7255 / 2.7) ** 2 / (om * (a + (1 - a) / (1 + (0.43 * k * s) ** 4)))
    lo = np.log(2 * np.e + 1.8 * q)
    return k**ns * (lo / (lo + (14.2 + 731 / (1 + 62.5 * q)) * q * q)) ** 2


def growth(c, p, rdfid):
    """f sqrt(A_p) at the ShapeFit redshifts (A_p : smooth power at k = pi/r_d), D_V/r_d and D_H/D_M, and f sigma_8."""
    h, rd = c.h(), c.rs_drag()
    om, s = p["omega_b"] + p["omega_cdm"] + p.get("sum_mnu", 0.06) / 93.14, rd / rdfid
    kk = np.geomspace(1e-4, 20, 3000)
    x = kk * 8 / h
    w = 3 * (np.sin(x) - x * np.cos(x)) / x**3
    s2 = np.trapezoid(nowiggle(kk, om, p["omega_b"], h, p["n_s"]) * w * w * kk**3, np.log(kk)) / (2 * np.pi**2)
    amp = np.sqrt(nowiggle(np.pi / rdfid / s, om, p["omega_b"], h, p["n_s"]) / s**3 / s2)

    def sig(z):
        return c.sigma_cb(8 / h, z)

    def fs8(z, e=0.02):
        return -(1 + z) * (sig(z + e) - sig(z - e)) / (2 * e) if z >= e else -(1 + z) * (sig(z + e) - sig(z)) / e

    def geo(z):
        dm, dh = (1 + z) * c.angular_distance(z), 1 / c.Hubble(z)
        return (z * dm**2 * dh) ** (1 / 3) / rd, dh / dm
    return {"fap": np.array([fs8(b[1]) * amp for b in FSBINS]), "geo_sf": np.array([geo(b[1]) for b in FSBINS]).ravel(),
            "geo_bao": np.array([geo(b[2]) for b in FSBINS]).ravel(), "fs8_sdss": np.array([fs8(z) for z in ZSDSS]),
            "fs8_grid": np.array([fs8(z) for z in ZGRID])}


def fiducial():
    from classy import Class
    c = Class()
    c.set(dict(FID, output="mPk", **{"P_k_max_1/Mpc": 3.0, "z_max_pk": 3.0}))
    c.compute()
    g = growth(c, FID, c.rs_drag())
    g["rd"] = np.array(c.rs_drag())
    c.struct_cleanup()
    return g


def class_args(fam, par):
    d = dict(zip(NAMES[fam], map(float, par)))
    m = d["sum_mnu"]
    a = {"N_ur": 0.00441, "N_ncdm": 1, "deg_ncdm": 3, "m_ncdm": m / 3, "z_max_pk": 3.0}
    if fam == "c2":
        a["A_L"] = d["A_L"]
        t = np.r_[par[:6], d["c2_khronon"]]
    else:
        a.update(Omega_Lambda=0.0, w0_fld=d["w_p"] - WP * d["wa_fld"], wa_fld=d["wa_fld"], cs2_fld=1.0, use_ppf="yes")
        t = np.r_[par[:6], 0.0]
    return t, a, d


def vectors(fam, par, rdfid, **extra):
    t, a, d = class_args(fam, par)
    a.update(extra)
    s, c = T11.spectra(t, **a)
    k = T11.likes()
    out = {n: k[n].theory(s) for n in ("cs", "act", "spt", "joint", "pr4")}
    al = d.get("A_L", 1.0)
    if al != 1.0:  # variant (b) : A_L only smooths the peaks, the reconstructed lensing keeps the unscaled spectrum
        u = dict(s, pp=s["pp"] / al)
        out["joint0"], out["pr40"] = k["joint"].theory(u), k["pr4"].theory(u)
    else:
        out["joint0"], out["pr40"] = out["joint"].copy(), out["pr4"].copy()
    out["ltt"], out["lee"] = s["tt"][2:30].copy(), s["ee"][2:30].copy()
    rd = c.rs_drag()
    out["bao"] = k["bao"].theory(lambda z: (1 + z) * c.angular_distance(z), lambda z: 1 / c.Hubble(z), rd)
    om = c.Omega_m()
    out["der"] = np.array([c.h(), c.sigma8(), om, rd, c.theta_s_100(), c.sigma8() * np.sqrt(om / 0.3), om / (1 + 1.5 * t[-1])])
    out.update(growth(c, d, rdfid))
    c.struct_cleanup()
    return out


def design(n):
    """Half of the points fill the box, half a narrower box (half width; neutrino masses in the lower half)."""
    from scipy.stats import qmc
    u = 2 * qmc.Sobol(9, seed=20261225).random(1024)[:n] - 1
    u[1::2, :8] *= 0.5
    u[1::2, 8] = 0.5 * u[1::2, 8] - 0.5
    return u


def work(fam, todo, rdfid):
    d = os.path.join(OUT, fam)
    for i, u in todo:
        f = os.path.join(d, f"{i:04d}.npz")
        if os.path.exists(f):
            continue
        try:
            v = vectors(fam, CEN[fam] + HALF[fam] * u, rdfid)
            np.savez(f + ".tmp.npz", u=u, **v)
            os.replace(f + ".tmp.npz", f)
        except Exception as e:  # noqa: BLE001
            print(fam, i, u, str(e)[-300:], flush=True)


if __name__ == "__main__":
    fam, N = sys.argv[1], int(sys.argv[2])
    os.makedirs(os.path.join(OUT, fam), exist_ok=True)
    g = fiducial()
    np.savez(os.path.join(OUT, "fiducial.npz"), **g)
    pts = list(enumerate(design(N)))
    ps = [Process(target=work, args=(fam, pts[j::2], float(g["rd"]))) for j in range(2)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    print("fini", fam, len(os.listdir(os.path.join(OUT, fam))))
