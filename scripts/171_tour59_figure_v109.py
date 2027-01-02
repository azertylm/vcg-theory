#!/usr/bin/env python3
"""Note V109, tour 59 : l'image « le même catalogue, deux étalonnages », tirée des résultats (rien n'est tapé à la main).

    python scripts/171_tour59_figure_v109.py
Sortie : docs/img/tour59_etalonnage_fr.png.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import yaml  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
res = lambda n: json.load(open(os.path.join(BASE, "results", f"tour59_{n}_v109.json"), encoding="utf-8"))  # noqa: E731
a, m = res("apres_coup"), res("marche")
y = [q[0] for q in a["by_redshift_mmag"].values()]
n = [q[1] for q in a["by_redshift_mmag"].values()]
e = a["by_redshift_error_mmag"]
lab = ["z < 0,1\nles plus proches", "0,1 à 0,3", "0,3 à 0,5", "0,5 à 0,7", "z > 0,7\nles plus lointaines"]
s = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round59"]["published"]["with_supernovae_sigmas"]
fr = lambda v, k=1: f"{v:.{k}f}".replace(".", ",")  # noqa: E731

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "Les mêmes supernovas, deux étalonnages", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.855, f"Entre l'ancien et le nouveau catalogue du relevé DES, l'écart entre les plus proches et les plus lointaines a changé de {y[-1] - y[0]:.0f} millièmes.\nAvec DESI et le fond cosmologique, l'indice publié d'une énergie noire variable est passé de {fr(s['DESY5'])} à {fr(s['DES-Dovekie'])} sigmas.", color=INK2, fontsize=17, va="center", linespacing=1.4)
ax = f.add_axes((0.11, 0.19, 0.85, 0.57), facecolor=BG)
for q in ax.spines.values():
    q.set_visible(False)
ax.set(xlim=(-0.6, 4.6), ylim=(-16, 16))
ax.set_xticks(range(5), lab)
ax.set_yticks([-15, -10, -5, 0, 5, 10, 15], ["−15", "−10", "−5", "0", "+5", "+10", "+15"])
ax.grid(axis="y", color=LINE, lw=1)
ax.set_axisbelow(True)
ax.tick_params(colors=INK2, length=0, labelsize=16)
ax.axhspan(-5, 5, color=INK, alpha=0.06, lw=0)
ax.text(-0.55, 2.4, "bande grise : précision visée par Rubin la première année", color=INK2, fontsize=15, ha="left", va="center")
ax.axhline(0, color=INK2, lw=2)
for i, (v, err, k) in enumerate(zip(y, e, n)):
    c = BLUE if v > 0 else ORANGE
    ax.errorbar([i], [v], yerr=[err], fmt="o", ms=17, color=c, mec=BG, mew=1.5, ecolor=c, elinewidth=3.5, capsize=7, capthick=3, zorder=3)
    side = -1 if i == 4 else 1
    ax.text(i + 0.13 * side, v, f"{k} supernovas", color=INK2, fontsize=14, ha="left" if side > 0 else "right", va="center")
ax.set_ylabel("changement de distance (millièmes de magnitude)", color=INK2, fontsize=16, labelpad=10)
f.text(0.06, 0.035, f"VCG · note V109 · {m['n']} supernovas communes à DES-SN5YR et DES-Dovekie, zéro = moyenne au-delà de z = 0,1 · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour59_etalonnage_fr.png"), facecolor=BG)
