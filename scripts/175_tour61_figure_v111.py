#!/usr/bin/env python3
"""Note V111, tour 61 : l'image « éteindre la répulsion par le froid », tirée des résultats (rien n'est tapé à la main).

    python scripts/175_tour61_figure_v111.py
Sortie : docs/img/tour61_entropie_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
res = lambda n: json.load(open(os.path.join(BASE, "results", f"tour61_{n}_v111.json"), encoding="utf-8"))  # noqa: E731
V, Y = res("verdict"), res("jeune")
p = sorted(float(k) for k in V if k[0].isdigit())
share = [100 * V[str(q)]["best_share_sparc"] for q in p]
lim = Y["p_limit"]

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.935, "Éteindre la répulsion par le froid : la loi publiée échoue", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.85, "Une répulsion qui s'éteint dans le froid retire du désordre. Dans un superfluide, il n'y en a presque pas :\nle désordre total deviendrait négatif, ce qui est impossible à l'équilibre.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.09, 0.17, 0.87, 0.58), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
ax.set(xlim=(0.2, 1.27), ylim=(0, 108))
ax.axvspan(0.2, lim, color=ORANGE, alpha=0.20, lw=0)
ax.text((0.2 + lim) / 2, 99, "impossible dans l'Univers jeune", color=INK, fontsize=18, ha="center", va="center")
ax.text((lim + 1.27) / 2, 103, "pas de verdict ferme : cela dépend du seuil choisi", color=INK2, fontsize=17, ha="center", va="center")
ax.axhline(90, color=INK2, lw=2, ls=(0, (6, 5)), xmin=(lim - 0.2) / 1.07)
ax.text(1.265, 93, "il faudrait au moins 90 % des galaxies", color=INK2, fontsize=16, ha="right", va="bottom")
ax.plot(p, share, color=BLUE, lw=4, marker="o", ms=11, mec=BG, mew=1.5, zorder=3)
ax.annotate("galaxies où le désordre reste\nstrictement positif, au mieux", (p[6], share[6]), xytext=(0.90, 62), color=BLUE, fontsize=17, ha="left", va="center", arrowprops={"arrowstyle": "-", "color": BLUE, "lw": 1.5})
ax.plot([0.25], [share[0]], marker="o", ms=17, color=INK, mec=BG, mew=1.5, zorder=4)
ax.text(0.27, share[0] + 6.5, "loi publiée", color=INK, fontsize=17, ha="left", va="center")
ax.set_xticks([0.25, 0.5, 0.75, 1.0, 1.25], ["0,25", "0,5", "0,75", "1", "1,25"])
ax.set_yticks([0, 20, 40, 60, 80, 100], ["0", "20 %", "40 %", "60 %", "80 %", "100 %"])
ax.grid(axis="y", color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=17)
ax.set_xlabel("vitesse à laquelle la répulsion s'éteint dans le froid (exposant p)", color=INK2, fontsize=17, labelpad=12)
f.text(0.06, 0.035, "VCG · note V111 · 171 galaxies SPARC, masse des particules libre, répulsion supposée présente aussi hors du condensat · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour61_entropie_fr.png"), facecolor=BG)
