#!/usr/bin/env python3
"""Note V110, tour 60 : l'image « la répulsion ne s'éteint pas assez », tirée des résultats (rien n'est tapé à la main).

    python scripts/173_tour60_figure_v110.py
Sortie : docs/img/tour60_repulsion_fr.png.
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
J = json.load(open(os.path.join(BASE, "results", "tour60_jeune_v110.json"), encoding="utf-8"))
law = J["law"]["cube_round57"]["1.3"]
need = J["largest"]["cube"]
# the repulsion goes as 1 / Lambda^2
rows = [("La loi publiée,\nà sa valeur publiée", law["published"]["full"]["ratio"] ** 2, BLUE),
        ("La loi publiée,\nau mieux", law["largest_possible_ratio"] ** 2, BLUE),
        ("Ce qu'il faudrait au moins,\ncas le plus favorable", need["favourable_condensed"]["lambda_ratio_needed"] ** 2, ORANGE),
        ("Ce qu'il faudrait si la matière noire\nexiste depuis le début", need["full_condensed"]["lambda_ratio_needed"] ** 2, ORANGE)]


def words(x):
    e = int(math.floor(math.log10(x)))
    for p, w in ((18, "milliards de milliards"), (12, "mille milliards"), (9, "milliards"), (6, "millions"), (3, "mille")):
        if e >= p:
            v = x / 10**p
            v = f"{v:.0f}" if v >= 9.5 else f"{v:.1f}".replace(".", ",")
            return f"{v} {w} de fois" if w != "mille" else f"{v} 000 fois"
    return f"{x:.0f} fois"


f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.935, "La répulsion ne s'éteint pas assez dans l'Univers jeune", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.85, "Une matière noire superfluide tient grâce à la répulsion de ses particules. Dans l'Univers jeune, bien plus dense,\nelle doit être presque éteinte pour laisser naître les petites galaxies. De combien de fois faut-il l'affaiblir ?", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.33, 0.14, 0.62, 0.62), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
for i, (lab, v, c) in enumerate(rows):
    y = 3 - i
    ax.barh(y, math.log10(v), height=0.5, color=c, zorder=3)
    ax.text(math.log10(v) + 0.25, y, words(v), color=INK, fontsize=18, va="center", ha="left", zorder=4)
ax.set_yticks([3, 2, 1, 0], [q[0] for q in rows])
ax.set(xlim=(0, 30), ylim=(-0.55, 3.55))
ax.set_xticks(range(0, 21, 5), ["1", "10⁵", "10¹⁰", "10¹⁵", "10²⁰"])
ax.grid(axis="x", color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=17)
for t in ax.get_yticklabels():
    t.set_color(INK)
f.text(0.06, 0.045, "VCG · note V110 · échelle logarithmique · pression en densité³, réglage du tour 57, forêt Lyman-α de DESI à z = 3 · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour60_repulsion_fr.png"), facecolor=BG)
