#!/usr/bin/env python3
"""Note V103, tour 53 : l'image « tout ou rien », tirée des résultats (rien n'est tapé à la main).

    python scripts/156_tour53_figure_v103.py
Sortie : docs/img/tour53_tout_ou_rien_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543"
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
R = lambda n: json.load(open(os.path.join(BASE, "results", f"tour53_collisions{n}_v103.json"), encoding="utf-8"))  # noqa: E731

pt, late = R("")["points"], R("_apres_coup")
sets = [("Poussière sans collisions", pt["none"]["galaxies"]["rows"], ORANGE, "o"), ("Avec collisions, 30 cm²/g", pt["kappa_30"]["galaxies"]["rows"], BLUE, "D"), ("Freinée doucement, au même rythme partout", late["even_rate_local_flow"]["3_gyr_after_2.4"]["rows"], AQUA, "s")]
f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "Avec des collisions, c'est tout ou rien", color=INK, fontsize=32, fontweight="bold", va="center")
f.text(0.06, 0.845, "Les petites galaxies perdent leur poussière. Dans les grandes, elle tombe au centre en une boule trop lourde.\nIl faudrait qu'elle s'arrête entre les deux, sur la ligne.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.11, 0.15, 0.83, 0.60), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
ax.set(xscale="log", yscale="log", xlim=(1.8e10, 8e13), ylim=(10, 50000))
ax.grid(True, axis="y", which="major", color=LINE, lw=0.9)
ax.axhline(100, color=INK, lw=2.2, ls=(0, (5, 4)), zorder=1)
ax.text(7.6e13, 112, "la bonne gravité", color=INK, fontsize=16, ha="right", va="bottom")
for n, r, c, m in sets:
    ax.scatter([q["m_halo"] for q in r], [100 * 10 ** q["log_dyn_over_mond"] for q in r], s=150, color=c, marker=m, edgecolor=BG, lw=1.6, label=n, zorder=3)
ax.set_yticks([10, 100, 1000, 10000], ["10 %", "100 %", "1 000 %", "10 000 %"])
ax.set_xticks([1e11, 1e12, 1e13], ["100 milliards", "1 000 milliards", "10 000 milliards"])
ax.minorticks_off()
ax.tick_params(colors=INK2, length=0, labelsize=15.5)
ax.set_xlabel("Masse du halo, en masses solaires", color=INK2, fontsize=16.5, labelpad=10)
ax.set_ylabel("Gravité, en % de la loi MOND", color=INK2, fontsize=16.5, labelpad=10)
ax.legend(frameon=False, labelcolor=INK, fontsize=17, loc="upper left")
f.text(0.06, 0.035, "VCG · note V103 · 25 galaxies simulées · recherche amateur assistée par IA, non relue par des pairs", color=INK2, fontsize=13.5, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour53_tout_ou_rien_fr.png"), facecolor=BG)
print(np.round([10 ** np.median([q["log_dyn_over_mond"] for q in s[1]]) for s in sets], 2))
