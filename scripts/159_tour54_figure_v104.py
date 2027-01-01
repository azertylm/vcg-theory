#!/usr/bin/env python3
"""Note V104, tour 54 : l'image « trop tôt ou trop tard », tirée des résultats (rien n'est tapé à la main).

    python scripts/159_tour54_figure_v104.py
Sortie : docs/img/tour54_dates_fr.png.
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import yaml  # noqa: E402
from scipy.integrate import quad  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
R = lambda n: json.load(open(os.path.join(BASE, "results", n), encoding="utf-8"))  # noqa: E731
LIT = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))
OL = LIT["round37"]["omega_lambda"]
H0 = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))["v40_2"]["h0_km_s_mpc"]
ago = lambda z: 977.792 / H0 * quad(lambda a: 1 / (a * math.sqrt((1 - OL) / a**3 + OL)), 1 / (1 + z), 1)[0]  # noqa: E731

g, l, c = R("tour54_galaxies_v104.json"), R("tour54_lentillage_v104.json"), R("tour54_lentillage_apres_coup_v104.json")
old = R("tour53_collisions_apres_coup_v103.json")["even_rate_local_flow"]["3_gyr_after_2.4"]
rows = [(2.4, old, R("tour53_lentillage_v103.json")["official"]["delta"], "gemini_51")] + [(z, g[f"date_{z}"], l[f"date_{z}"]["delta"], f"date_{z}") for z in LIT["round54"]["dates"]]
x = [ago(z) for z, *_ in rows]
f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "Trop tôt pour le ciel, trop tard pour les galaxies", color=INK, fontsize=32, fontweight="bold", va="center")
f.text(0.06, 0.845, "Si la poussière part tôt, les galaxies ont la bonne gravité, mais les cartes du ciel disent non.\nSi elle part tard, c'est l'inverse. Aucune des six dates ne passe les deux épreuves.", color=INK2, fontsize=18, va="center", linespacing=1.4)
pan = []
for i, (t, col) in enumerate((("Gravité des galaxies, en % de la bonne valeur", BLUE), ("Écart avec les cartes du ciel (Δχ²)", ORANGE))):
    ax = f.add_axes((0.07 + 0.475 * i, 0.155, 0.40, 0.52), facecolor=BG)
    for q in ax.spines.values():
        q.set_visible(False)
    ax.grid(True, axis="y", color=LINE, lw=0.9)
    ax.set_axisbelow(True)
    ax.tick_params(colors=INK2, length=0, labelsize=15.5)
    ax.set_title(t, color=INK, fontsize=18.5, loc="left", pad=16)
    ax.set_xlabel("Départ de la poussière, en milliards d'années avant aujourd'hui", color=INK2, fontsize=15, labelpad=10)
    ax.set(xlim=(12, 2.6), xticks=[12, 10, 8, 6, 4])
    pan.append(ax)
a, b = pan
lo, md, hi = (np.array([100 * 10 ** v for v in u]) for u in ([r[1]["p16_p84"][0] for r in rows], [r[1]["median"] for r in rows], [r[1]["p16_p84"][1] for r in rows]))
a.axhspan(100 * 10**-0.05, 112, color=INK, alpha=0.08, lw=0)
a.text(2.75, 110.5, "zone demandée", color=INK2, fontsize=14.5, ha="right", va="top")
a.vlines(x, lo, hi, color=BLUE, lw=9, alpha=0.35)
a.plot(x, md, color=BLUE, lw=2.4)
a.scatter(x, md, s=150, color=BLUE, edgecolor=BG, lw=2, zorder=3)
for u, v in zip(x, md):
    a.text(u - 0.18, v + 1.6, f"{v:.0f} %", color=INK, fontsize=15.5, ha="left", va="bottom")
a.set(ylim=(50, 112), yticks=[60, 80, 100])
a.set_yticklabels(["60 %", "80 %", "100 %"])
dl = [r[2] for r in rows]
cl = [[c[f"{r[3]}_{k}"]["delta"] for k in ("capped_at_1", "frozen_beyond_1", "frozen_beyond_0.5")] for r in rows]
b.axhspan(-4, LIT["round54"]["limits"]["fail"], color=INK, alpha=0.08, lw=0)
b.text(11.9, 1.0, "zone demandée", color=INK2, fontsize=14.5, ha="left", va="center")
b.vlines(x, [min(q) for q in cl], [max(q) for q in cl], color=ORANGE, lw=9, alpha=0.35)
b.plot(x, dl, color=ORANGE, lw=2.4)
b.scatter(x, dl, s=150, color=ORANGE, edgecolor=BG, lw=2, zorder=3)
for i, (u, v) in enumerate(zip(x, dl)):
    b.text(u - 0.25, v + 2.0, f"{v:.0f}", color=INK, fontsize=15.5, ha="left", va="bottom")
b.set(ylim=(-4, 70), yticks=[0, 20, 40, 60])
f.text(0.06, 0.035, "VCG · note V104 · barre bleue : 68 % des galaxies ; barre orange : sans l'excès créé par la grille de calcul · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour54_dates_fr.png"), facecolor=BG)
print(np.round(x, 2), np.round(md), np.round(dl, 1))
