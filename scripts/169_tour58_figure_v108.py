#!/usr/bin/env python3
"""Note V108, tour 58 : l'image « pas de verdict », tirée des résultats (rien n'est tapé à la main).

    python scripts/169_tour58_figure_v108.py
Sortie : docs/img/tour58_lumiere_gaz_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
res = lambda n: json.load(open(os.path.join(BASE, "results", f"tour58_{n}_v108.json"), encoding="utf-8"))  # noqa: E731
d, a, p = res("loupes"), res("apres_coup"), res("puissance")
pw = 100 * min(p["real_radii_and_errors"]["lambda_0"]["same"], p["real_radii_and_errors"]["lambda_1"]["different"])

rows = [(n, d["one_by_one"][n]["lambda"], d["one_by_one"][n]["interval_95"], INK2) for n in d["one_by_one"] if n != "J0841"]
rows += [("les cinq ensemble", d["main"]["lambda"], d["main"]["interval_95"], BLUE)]
q = a["projection_free"]["0.1"]
rows += [("les cinq, angle de la fente libre", q["lambda"], q["interval_95"], ORANGE)]

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "La lumière et le gaz : les données penchent, sans trancher", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.855, f"Cinq spirales pesées deux fois. À 0, lumière et gaz sentent la même gravité. À 1, une force en plus tire le gaz.\nLe test n'aurait vu la réponse que dans {pw:.0f} % des cas : il en fallait 50 %. Pas de verdict.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.31, 0.15, 0.64, 0.62), facecolor=BG)
for s in ax.spines.values():
    s.set_visible(False)
ax.set(xlim=(-3.1, 3.1), ylim=(-0.6, len(rows) - 0.4))
ax.invert_yaxis()
ax.set_yticks(range(len(rows)), [r[0] for r in rows])
ax.set_xticks([-3, -2, -1, 0, 1, 2, 3], ["−3", "−2", "−1", "0", "1", "2", "3"])
ax.grid(axis="x", color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=17)
for x, c, t in ((0, INK, "même gravité"), (1, ORANGE, "phonons")):
    ax.axvline(x, color=c, lw=2, ls="--", zorder=1)
    ax.text(x, -0.72, t, color=c, fontsize=16, ha="center", va="bottom")
for i, (n, m, (lo, hi), c) in enumerate(rows):
    ax.plot([max(lo, -3.0), min(hi, 3.0)], [i, i], color=c, lw=5, solid_capstyle="round", zorder=2)
    ax.scatter([min(max(m, -3.0), 3.0)], [i], s=150, color=c, edgecolor=BG, lw=1.5, zorder=3)
for t in ax.get_yticklabels():
    t.set_color(INK)
ax.set_xlabel("force en plus sentie par le gaz (λ), intervalle à 95 %", color=INK2, fontsize=16, labelpad=10)
f.text(0.06, 0.035, "VCG · note V108 · données du relevé SWELLS (Dutton, Brewer et al.) · théorie de Berezhiani et Khoury (2015) · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour58_lumiere_gaz_fr.png"), facecolor=BG)
