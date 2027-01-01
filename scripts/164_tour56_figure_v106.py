#!/usr/bin/env python3
"""Note V106, tour 56 : l'image « il faut un apport d'énergie », tirée des résultats (rien n'est tapé à la main).

    python scripts/164_tour56_figure_v106.py
Sortie : docs/img/tour56_energie_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, GREEN = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#2fa36b"
A0 = 0.7
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
s = json.load(open(os.path.join(BASE, "results", "tour56_coeurs_v106.json"), encoding="utf-8"))["scan"]
s = [q for q in s if abs(q["a0"] - A0) < 1e-6 and q["large_cores"] < 5]
x, y = np.array([q["core_kpc"][1] for q in s]), 100 * np.array([q["energy_median"] for q in s])
ok = np.array([q["B1"] and q["B2"] for q in s])
cov = np.array([q["core_covers"] for q in s])
half = float(np.exp(np.interp(0.5, cov[np.argsort(x)], np.log(np.sort(x)))))    # core that holds the last star in half of the galaxies
last = float(np.sqrt(x[ok].max() * x[~ok].min()))

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "Une matière noire superfluide peut marcher, mais pas toute seule", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.855, "Chaque point est une version de la théorie, testée sur 175 galaxies. Plus le cœur superfluide est grand,\nplus il faut apporter d'énergie au halo pour qu'il se forme.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.095, 0.14, 0.87, 0.61), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
ax.set(xscale="log", xlim=(3.4, 72), ylim=(-4, 52))
ax.set_xticks([4, 10, 20, 40, 70], ["4", "10", "20", "40", "70"])
ax.minorticks_off()
ax.set_yticks([0, 10, 20, 30, 40, 50], ["0", "10 %", "20 %", "30 %", "40 %", "50 %"])
ax.grid(axis="y", color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=15)
ax.set_xlabel("taille du cœur superfluide, en milliers de parsecs", color=INK2, fontsize=16, labelpad=8)
ax.set_ylabel("énergie à apporter au halo", color=INK2, fontsize=16, labelpad=10)
ax.axvspan(half, last, color=GREEN, alpha=0.14, lw=0)
ax.axhline(0, color=INK2, lw=2)
ax.plot(x, y, color=INK2, lw=2, zorder=3)
ax.scatter(x[ok], y[ok], s=130, color=GREEN, edgecolor=BG, lw=2, zorder=4)
ax.scatter(x[~ok], y[~ok], s=120, facecolor=BG, edgecolor=INK2, lw=2.5, zorder=4)
m = lambda a, b: float(np.sqrt(a * b))  # noqa: E731
ax.text(m(3.4, half), 45, "presque un halo ordinaire :\nles étoiles sont hors du cœur", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
ax.text(m(half, last), 45, "les étoiles sentent les phonons,\nla lumière passe", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
ax.text(m(last, 72), 25, "pas assez de\nmasse pour\nla lumière", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
ax.text(3.6, -2.2, "à zéro ou en dessous, le halo pourrait se condenser tout seul", color=INK2, fontsize=14.5, va="center")
f.text(0.06, 0.035, "VCG · note V106 · en vert : passe les critères des étoiles et de la lumière · énergie en part de celle du halo · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour56_energie_fr.png"), facecolor=BG)
print(half, last, list(zip(x.round(1), y.round(1), ok)))
