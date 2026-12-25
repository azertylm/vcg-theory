#!/usr/bin/env python3
"""Note V44, tour 13, volet A : calculs exacts de CLASS sur une plage large de tau (section 26).

Hors audit (environ 9 s par modèle sur deux coeurs). Reprend là où il s'est arrêté.
    python scripts/41_tour13_entrainement_v44.py c2|w N
Même chose que le script 37, avec tau entre 0,01 et 0,15. Le quatrième paramètre est ln(10^10 A_s) - 2 tau, que le CMB
fixe bien : la dégénérescence entre A_s et tau est ainsi portée par le seul paramètre tau.
Sortie, hors dépôt : ../tour13_train_v44/<famille>/*.npz
"""
import importlib.util
import os
import sys
from multiprocessing import Process

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_s = importlib.util.spec_from_file_location("t12train13", os.path.join(BASE, "scripts", "37_tour12_entrainement_v44.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)

T.OUT = os.environ.get("TOUR13_TRAIN", os.path.join(os.path.dirname(BASE), "tour13_train_v44"))
AE, AE_HALF, TAU, TAU_HALF = 2.935, 0.06, 0.08, 0.07
for fam in ("c2", "w"):
    T.NAMES[fam] = T.NAMES[fam][:3] + ("lnAe",) + T.NAMES[fam][4:]
    for arr, a, t in ((T.CEN[fam], AE, TAU), (T.HALF[fam], AE_HALF, TAU_HALF)):
        arr[3], arr[5] = a, t
_class_args = T.class_args


def class_args(fam, par):
    q = np.array(par, float)
    q[3] = q[3] + 2 * q[5]
    names = T.NAMES[fam]
    T.NAMES[fam] = T.COSMO + names[6:]
    try:
        return _class_args(fam, q)
    finally:
        T.NAMES[fam] = names


def design(n):
    from scipy.stats import qmc
    u = 2 * qmc.Sobol(9, seed=20261226).random(1024)[:n] - 1
    u[1::2, [0, 1, 2, 3, 4, 6, 7]] *= 0.5  # tau keeps its full range in both halves
    u[1::2, 8] = 0.5 * u[1::2, 8] - 0.5
    return u


T.class_args = class_args

if __name__ == "__main__":
    fam, N = sys.argv[1], int(sys.argv[2])
    os.makedirs(os.path.join(T.OUT, fam), exist_ok=True)
    g = T.fiducial()
    np.savez(os.path.join(T.OUT, "fiducial.npz"), **g)
    pts = list(enumerate(design(N)))
    ps = [Process(target=T.work, args=(fam, pts[j::2], float(g["rd"]))) for j in range(2)]
    [p.start() for p in ps]
    [p.join() for p in ps]
    print("fini", fam, len(os.listdir(os.path.join(T.OUT, fam))))
