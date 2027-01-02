#!/usr/bin/env python3
"""Note V107, tour 57 : l'image « le cœur se forme », tirée des résultats (rien n'est tapé à la main).

    python scripts/167_tour57_figure_v107.py
Sortie : docs/img/tour57_coeur_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
d = json.load(open(os.path.join(BASE, "results", "tour57_complet_v107.json"), encoding="utf-8"))["settings"]
d = next(q for q in d if q["setting"][0] == 0.5 and q["setting"][3] == 1.3)

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "Sans gagner ni perdre d'énergie, le cœur superfluide se forme", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.855, f"{d['loose']['n']} galaxies suivies pendant 10 milliards d'années. Au-dessus de la ligne, le cœur va plus loin que la dernière mesure :\n{100 * d['loose']['covers']:.0f} % des galaxies si les particules chaudes circulent, {100 * d['glued']['covers']:.0f} % si elles restent sur place. Il en fallait 90 %.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.095, 0.14, 0.87, 0.61), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
ax.set(xscale="log", yscale="log", xlim=(0.9, 130), ylim=(6, 150))
ax.set_xticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
ax.set_yticks([10, 20, 50, 100], ["10", "20", "50", "100"])
ax.minorticks_off()
ax.grid(color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=15)
ax.set_xlabel("dernier rayon mesuré, en milliers de parsecs", color=INK2, fontsize=16, labelpad=8)
ax.set_ylabel("taille du cœur, en milliers de parsecs", color=INK2, fontsize=16, labelpad=10)
ax.plot([6, 150], [6, 150], color=INK2, lw=2)
ax.fill_between([6, 150], [6, 150], 6, color=INK, alpha=0.06, lw=0)
for k, c, n in (("glued", ORANGE, "les particules chaudes restent sur place"), ("loose", BLUE, "les particules chaudes circulent")):
    y = np.array([q["core_kpc"] for q in d[k]["rows"]])
    x = y / np.maximum([q["over_last"] for q in d[k]["rows"]], 1e-9)
    ok = y > 6
    ax.scatter(x[ok], y[ok], s=70, color=c, edgecolor=BG, lw=1.2, label=n, zorder=3)
ax.text(75, 24, "cœur trop petit", color=INK, fontsize=16, ha="center", va="center")
ax.text(1.05, 125, "le cœur dépasse la dernière mesure", color=INK, fontsize=16, ha="left", va="center")
g = ax.legend(loc="lower left", frameon=False, fontsize=15.5, handletextpad=0.4, borderaxespad=0.6)
for t in g.get_texts():
    t.set_color(INK)
f.text(0.06, 0.035, "VCG · note V107 · un seul réglage pour toutes les galaxies · théorie de Berezhiani et Khoury (2015) · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour57_coeur_fr.png"), facecolor=BG)
