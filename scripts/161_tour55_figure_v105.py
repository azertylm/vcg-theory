#!/usr/bin/env python3
"""Note V105, tour 55 : l'image « la dernière porte et ses verrous », tirée des résultats (rien n'est tapé à la main).

    python scripts/161_tour55_figure_v105.py
Sortie : docs/img/tour55_porte_fr.png.
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import yaml  # noqa: E402

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, INK, INK2, LINE, BLUE, ORANGE, GREEN = "#11151d", "#f2f4f7", "#a9b2c0", "#2c3543", "#338ced", "#e76624", "#2fa36b"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17})
r = json.load(open(os.path.join(BASE, "results", "tour55_carte_v105.json"), encoding="utf-8"))
P = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))["round55"]
q, k = np.array(r["grid"]["Q0"]), np.array(r["grid"]["KB"])
bad = np.array(r["grid"]["log10_today"]) >= math.log10(P["growth"]["mild"])
lo, hi = r["galaxies"]["Q0_min_to_have_the_time"], r["galaxies"]["Q0_max_for_a_real_difference"]

f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
f.text(0.06, 0.94, "La dernière porte : il en reste un coin, et les pulsars le ferment", color=INK, fontsize=31, fontweight="bold", va="center")
f.text(0.06, 0.855, "Chaque point est une version de la théorie AeST. Seul le coin vert passe les trois conditions du protocole.\nLes pulsars demandent d'être sous la ligne bleue, près de vingt mille fois plus bas.", color=INK2, fontsize=18, va="center", linespacing=1.4)
ax = f.add_axes((0.095, 0.14, 0.87, 0.61), facecolor=BG)
for s in ax.spines.values():
    s.set_visible(False)
ax.set(xscale="log", yscale="log", xlim=(q[0], q[-1]), ylim=(k[0], 2))
ax.tick_params(colors=INK2, length=0, labelsize=15, which="both")
ax.set_xlabel("Q₀, par mégaparsec", color=INK2, fontsize=16, labelpad=8)
ax.set_ylabel("K_B, la force du second champ", color=INK2, fontsize=16, labelpad=10)
ax.contourf(q, k, bad.astype(float), levels=[0.5, 1.5], colors=[ORANGE], alpha=0.30)
edge = np.array([k[~bad[:, i]].min() if (~bad[:, i]).any() else np.nan for i in range(len(q))])
in_ = (q >= lo) & (q <= hi)
qe = np.r_[lo, q[in_], hi]
ax.fill_between(qe, np.interp(np.log(qe), np.log(q), edge), 2, color=GREEN, alpha=0.85, lw=0)
for a, b in ((q[0], lo), (hi, q[-1])):
    ax.axvspan(a, b, color=INK, alpha=0.09, lw=0)
ax.axhline(r["KB_max_pulsars"], color=BLUE, lw=3)
ax.text(q[-1] * 0.8, r["KB_max_pulsars"] * 0.78, "limite des pulsars : il faut être en dessous", color=INK, fontsize=15, ha="right", va="top")
ax.text(math.sqrt(q[0] * lo), 6e-4, "MOND n'a pas\nle temps de\ns'installer", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
ax.text(math.sqrt(lo * hi), 6e-4, "le second champ s'emballe\ndans l'Univers jeune", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
ax.text(math.sqrt(hi * q[-1]), 6e-4, "même théorie que la\nversion à un seul champ,\ndéjà close", color=INK, fontsize=16, ha="center", va="center", linespacing=1.35)
off = {"cosh": (12, -4, "left", "center"), "higgs": (14, 0, "left", "center"), "exp": (14, 0, "left", "center")}
for i, (n, e) in enumerate(P["examples"].items()):
    ax.scatter(e["Q0"], e["KB"], s=150, color=INK, edgecolor=BG, lw=2, zorder=5)
    dx, dy, ha, va = off[n]
    ax.annotate(f"exemple publié {i + 1}", (e["Q0"], e["KB"]), xytext=(dx, dy), textcoords="offset points", color=INK, fontsize=14.5, ha=ha, va=va, zorder=6)
f.text(0.06, 0.035, "VCG · note V105 · points blancs : figure 1 de Skordis et Złośnik 2021 · orange : amplification de plus de 100 000 · recherche amateur assistée par IA, non relue", color=INK2, fontsize=13, va="center")
f.savefig(os.path.join(BASE, "docs", "img", "tour55_porte_fr.png"), facecolor=BG)
print(lo, hi, r["KB_min_without_pulsars"], r["after_the_fact"]["factor_to_the_pulsars"])
