#!/usr/bin/env python3
"""Note V112, tour 62 : l'image « et si toute la matière noire se repousse ? », tirée des résultats (rien n'est tapé à la main).

    python scripts/177_tour62_figure_v112.py
Sortie : docs/img/tour62_tout_se_repousse_fr.png.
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
res = lambda n: json.load(open(os.path.join(BASE, "results", f"tour62_{n}_v112.json"), encoding="utf-8"))  # noqa: E731
P = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round62"]
A0, KEPT = P["kept"][1], P["kept"]
top = max(d["setting"][2] for d in res("amas")["scan"])
same = lambda d: abs(d["setting"][1] - A0) < 1e-6 and abs(d["setting"][2] / top - 1) < 1e-3  # noqa: E731
G = sorted((d for d in res("galaxies")["scan"] if d["when"] == "early" and same(d)), key=lambda d: d["strength"])
C = sorted((d for d in res("amas")["scan"] if same(d)), key=lambda d: d["strength"])
x = [d["strength"] for d in G]
share = [100 * d["covers"] for d in G]
lo, hi = [-100 * d["starts"][0]["loss"][0] for d in C], [-100 * d["starts"][1]["loss"][0] for d in C]
ok = [d["strength"] for d in G if d["covers"] >= P["share"]["limit"] and d["S2"] and d["S3"] and d["tolerated"]]
kept = next(d for d in G if abs(d["setting"][0] - KEPT[0]) < 1e-6)["strength"]

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.935, "Et si toute la matière noire se repousse ? À la limite", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.85, "Trop forte, la répulsion vide le centre des amas de galaxies. Trop faible, la matière noire s'y entasse.\nEntre les deux, il reste une fenêtre étroite (en bleu) où les galaxies passent aussi.", color=INK2, fontsize=18, va="center", linespacing=1.4)
axs = [f.add_axes((0.13, 0.475, 0.83, 0.27), facecolor=BG), f.add_axes((0.13, 0.155, 0.83, 0.27), facecolor=BG)]
for a in axs:
    for q in a.spines.values():
        q.set_visible(False)
    a.set_xscale("log")
    a.set_xlim(0.0036, 6)
    a.axvspan(min(ok) / 1.12, max(ok) * 1.12, color=BLUE, alpha=0.16, lw=0)
    a.grid(axis="y", color=LINE, lw=1)
    a.set_axisbelow(True)
    a.tick_params(colors=INK2, length=0, labelsize=16)
a, b = axs
a.set_ylim(50, 106)
a.axhline(100 * P["share"]["limit"], color=INK2, lw=1.8, ls=(0, (6, 5)))
a.text(0.0039, 100 * P["share"]["limit"] + 2, "minimum demandé", color=INK2, fontsize=15, va="bottom")
a.plot(x, share, color=BLUE, lw=4, marker="o", ms=10, mec=BG, mew=1.5, zorder=3)
a.set_yticks([60, 80, 100], ["60 %", "80 %", "100 %"])
a.set_xticks([])
a.minorticks_off()
a.text(0.0039, 102, "Galaxies entièrement dans leur cœur superfluide", color=INK, fontsize=17, va="center")
b.set_ylim(-78, 130)
b.axhline(-100 * P["clusters"]["largest_loss"], color=INK2, lw=1.8, ls=(0, (6, 5)))
b.text(0.0039, -100 * P["clusters"]["largest_loss"] - 6, "perte maximale tolérée", color=INK2, fontsize=15, va="top")
b.axhline(0, color=INK2, lw=1)
b.fill_between(x, lo, hi, color=ORANGE, alpha=0.35, lw=0, zorder=2)
b.plot(x, lo, color=ORANGE, lw=3, zorder=3)
b.plot(x, hi, color=ORANGE, lw=3, zorder=3)
b.set_yticks([-50, 0, 50, 100], ["−50 %", "0", "+50 %", "+100 %"])
b.text(0.95, 92, "Masse au centre des amas,\nface à la masse mesurée", color=INK, fontsize=17, va="center", ha="left", linespacing=1.3)
b.set_xticks([0.01, 0.1, 1], ["0,01", "0,1", "1"])
b.minorticks_off()
b.set_xlabel("force de la répulsion (1 = celle du tour 57)", color=INK2, fontsize=17, labelpad=10)
for ax_ in axs:
    ax_.axvline(kept, color=INK, lw=1.5, ls=":")
b.text(kept * 1.05, 62, "réglage\nretenu", color=INK, fontsize=15, ha="left", va="center", linespacing=1.2)
f.text(0.06, 0.035, "VCG · note V112 · loi de Sharma, Khoury et Lubensky, collisions rapides, 25 galaxies SPARC et 12 amas X-COP (deux états de départ) · amateur, assisté par IA, non relu", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour62_tout_se_repousse_fr.png"), facecolor=BG)
print("fenêtre", min(ok), max(ok), "retenu", kept)
