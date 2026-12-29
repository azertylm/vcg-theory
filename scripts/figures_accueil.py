#!/usr/bin/env python3
"""Images de la page d'accueil et de la page vivante de la VCG.

    python scripts/figures_accueil.py        # environ 10 s

Écrit docs/img/vcg_idee_fr.svg et _en.svg (schéma dessiné, sans données) et docs/img/sparc_loi_fr.png et _en.png
(données réelles : data/sparc/, mêmes coupes que scripts/06_sparc_fit.py ; a0 lu dans constants.yaml ; rapports masse/lumière fixes 0,5 et 0,7).
docs/img/puits_fr.png et _en.png : profondeur des puits de gravité, lue dans results/tour47_controles_apres_coup_v97.json (note V97).
"""
import importlib.util
import json
import math
import os

import numpy as np
import yaml

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(BASE, "docs", "img")
BG, CARD, INK, INK2, LINE = "#11151d", "#1a202b", "#f2f4f7", "#a9b2c0", "#2c3543"
BLUE, ORANGE = "#338ced", "#e76624"

TXT = {
    "fr": {"title": "L'idée de la VCG : un seul champ, deux comportements",
           "sub": "Ce champ mesure l'écoulement du temps dans l'Univers. On l'appelle le khronon.",
           "l": ["Il s'écoule", "Il se comporte comme une poussière froide", "et joue le rôle de la matière noire.", "Univers jeune, amas de galaxies"],
           "r": ["Il est au repos", "Il renforce la gravité des étoiles et du gaz,", "sans matière noire dans la galaxie.", "Galaxies tranquilles"],
           "q": "La question ouverte : qu'est-ce qui décide entre les deux ?",
           "alt": "Schéma de la VCG : un seul champ de temps, qui s'écoule comme une matière noire dans les amas et renforce la gravité dans les galaxies calmes."},
    "en": {"title": "The idea behind VCG: one field, two behaviours",
           "sub": "The field tracks the flow of time across the Universe. It is called the khronon.",
           "l": ["It flows", "It behaves like cold dust", "and plays the role of dark matter.", "Young Universe, galaxy clusters"],
           "r": ["It is at rest", "It strengthens the gravity of stars and gas,", "with no dark matter inside the galaxy.", "Quiet galaxies"],
           "q": "The open question: what decides between the two?",
           "alt": "Diagram of VCG: one time field that flows like dark matter in clusters and strengthens gravity in quiet galaxies."},
}


def web(cx, cy, w, h, rng):
    """Toile cosmique stylisée : des noeuds reliés à leurs plus proches voisins."""
    p = np.c_[rng.uniform(-w / 2, w / 2, 46), rng.uniform(-h / 2, h / 2, 46)]
    big = np.array([[0, 6], [-150, -34], [140, -40], [-96, 52], [118, 50]])
    p = np.vstack([big, p])
    out = []
    for i, a in enumerate(p):
        d = np.hypot(*(p - a).T)
        for j in np.argsort(d)[1:4]:
            if d[j] < 95:
                out.append(f'<line x1="{cx+a[0]:.1f}" y1="{cy+a[1]:.1f}" x2="{cx+p[j][0]:.1f}" y2="{cy+p[j][1]:.1f}" stroke="{BLUE}" stroke-width="1" opacity="{0.5 * (1 - d[j] / 110):.2f}"/>')
    for k, a in enumerate(p):
        r = [11, 7, 8, 6.5, 7][k] if k < 5 else rng.uniform(1.4, 3.4)
        if k < 5:
            out.append(f'<circle cx="{cx+a[0]:.1f}" cy="{cy+a[1]:.1f}" r="{2.6*r:.1f}" fill="{BLUE}" opacity="0.18"/>')
        out.append(f'<circle cx="{cx+a[0]:.1f}" cy="{cy+a[1]:.1f}" r="{r:.1f}" fill="{BLUE}" opacity="{0.95 if k < 5 else 0.7}"/>')
    return "\n".join(out)


def spiral(cx, cy, rng):
    """Galaxie spirale stylisée, inclinée."""
    out = [f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="58" fill="{ORANGE}" opacity="0.07"/>', f'<ellipse cx="{cx}" cy="{cy}" rx="92" ry="36" fill="{ORANGE}" opacity="0.10"/>']
    for arm in range(2):
        for t in np.linspace(0.25, 1, 120):
            r = 150 * t**1.1
            th = 5.6 * t + math.pi * arm
            s = 1 + 9 * (1 - t) ** 0.5
            x, y = r * math.cos(th) + rng.normal(0, s), r * math.sin(th) + rng.normal(0, s)
            out.append(f'<circle cx="{cx+x:.1f}" cy="{cy+0.39*y:.1f}" r="{rng.uniform(0.9, 2.5):.1f}" fill="{ORANGE}" opacity="{rng.uniform(0.55, 1):.2f}"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="24" ry="14" fill="{ORANGE}" opacity="0.35"/><ellipse cx="{cx}" cy="{cy}" rx="13" ry="8" fill="#ffd9c4"/>')
    return "\n".join(out)


def schema(lang):
    t, rng = TXT[lang], np.random.default_rng(47)
    f = 'font-family="Inter, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"'

    def panel(x, words, col, art):
        cx = x + 270
        return f'''<rect x="{x}" y="130" width="540" height="372" rx="16" fill="{CARD}" stroke="{LINE}"/>
{art}
<text x="{cx}" y="366" text-anchor="middle" font-size="30" font-weight="700" fill="{INK}">{words[0]}</text>
<text x="{cx}" y="400" text-anchor="middle" font-size="19" fill="{INK2}">{words[1]}</text>
<text x="{cx}" y="426" text-anchor="middle" font-size="19" fill="{INK2}">{words[2]}</text>
<circle cx="{cx - 4.9*len(words[3]) - 16:.0f}" cy="463" r="6" fill="{col}"/>
<text x="{cx}" y="470" text-anchor="middle" font-size="19" font-weight="600" fill="{INK}">{words[3]}</text>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 610" role="img" aria-label="{t["alt"]}" {f}>
<rect width="1200" height="610" rx="22" fill="{BG}"/>
<text x="600" y="58" text-anchor="middle" font-size="34" font-weight="700" fill="{INK}">{t["title"]}</text>
<text x="600" y="94" text-anchor="middle" font-size="20" fill="{INK2}">{t["sub"]}</text>
{panel(48, t["l"], BLUE, web(318, 232, 430, 150, rng))}
{panel(612, t["r"], ORANGE, spiral(882, 234, rng))}
<text x="600" y="562" text-anchor="middle" font-size="23" font-weight="600" fill="{INK}">{t["q"]}</text>
</svg>
'''
    open(os.path.join(IMG, f"vcg_idee_{lang}.svg"), "w", encoding="utf-8").write(svg)


def sparc():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    s = importlib.util.spec_from_file_location("sf06", os.path.join(BASE, "scripts", "06_sparc_fit.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    a0 = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))["fundamental_constants"]["a0_2d_si"]
    _, rows, _ = m.load_sample()
    A = np.vstack(rows)
    k = 1e6 / (A[:, 0] * 3.0856775814913673e19)
    gb = (A[:, 3] * np.abs(A[:, 3]) + 0.5 * A[:, 4] ** 2 + 0.7 * A[:, 5] ** 2) * k
    go = A[:, 1] ** 2 * k
    nu = m.tabulated_nu(lambda x: 1 - (1 + np.sqrt(2 * x)) * np.exp(-np.sqrt(2 * x)))
    x = np.geomspace(5e-13, 1.2e-8, 400)
    plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 13})
    L = {"fr": ("Gravité calculée avec les étoiles et le gaz (m/s²)", "Gravité mesurée (m/s²)", f"{len(rows)} galaxies, " + f"{len(A):,} mesures".replace(",", "\u202f"), "loi de la VCG", "Newton seul"),
         "en": ("Gravity expected from stars and gas (m/s²)", "Measured gravity (m/s²)", f"{len(rows)} galaxies, {len(A):,} measurements", "VCG law", "Newton alone")}
    for lang, (xl, yl, pts, l1, l2) in L.items():
        f, ax = plt.subplots(figsize=(8.4, 5.4), dpi=170, facecolor=BG)
        ax.set_facecolor(BG)
        ax.scatter(gb, go, s=8, color=BLUE, alpha=0.38, lw=0, label=pts)
        ax.plot(x, x * nu(x / a0), color="#ffffff", lw=5, solid_capstyle="round", alpha=0.18)
        ax.plot(x, x * nu(x / a0), color=ORANGE, lw=2.6, label=l1)
        ax.plot(x, x, color=INK2, lw=1.4, ls=(0, (5, 4)), label=l2)
        ax.set(xscale="log", yscale="log", xlim=(6e-13, 1e-8), ylim=(4e-12, 1e-8))
        ax.set_xlabel(xl, color=INK2)
        ax.set_ylabel(yl, color=INK2)
        ax.tick_params(colors=INK2, which="both", length=0)
        ax.grid(True, which="major", color=LINE, lw=0.7)
        ax.set_axisbelow(True)
        for q in ax.spines.values():
            q.set_visible(False)
        g = ax.legend(loc="upper left", frameon=False, labelcolor=INK, fontsize=13, markerscale=2.4, handlelength=1.6)
        g.legend_handles[0].set_alpha(1)
        f.tight_layout()
        f.savefig(os.path.join(IMG, f"sparc_loi_{lang}.png"), facecolor=BG)
        plt.close(f)


def wells():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    w = json.load(open(os.path.join(BASE, "results", "tour47_controles_apres_coup_v97.json"), encoding="utf-8"))["wells"]
    g, c, rng = np.array(w["galaxies"]), np.array(w["clusters"]), np.random.default_rng(47)
    plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 13})
    L = {"fr": ("Profondeur du puits de gravité (en unités de c²)", f"{len(g)} galaxies", f"{len(c)} amas de galaxies", "aucun objet\nde nos listes"),
         "en": ("Depth of the gravity well (in units of c²)", f"{len(g)} galaxies", f"{len(c)} galaxy clusters", "none of our\nobjects here")}
    for lang, (xl, a, b, gap) in L.items():
        f, ax = plt.subplots(figsize=(8.4, 3.5), dpi=170, facecolor=BG)
        ax.set_facecolor(BG)
        ax.axvspan(g.max(), c.min(), color=CARD, lw=0)
        ax.scatter(g, rng.uniform(-0.55, 0.55, len(g)), s=26, color=BLUE, alpha=0.75, lw=0)
        ax.scatter(c, rng.uniform(-0.55, 0.55, len(c)), s=60, color=ORANGE, lw=0)
        ax.text(np.median(g), 0.86, a, color=INK, ha="center", fontsize=14, fontweight="bold")
        ax.text(np.median(c), 0.86, b, color=INK, ha="center", fontsize=14, fontweight="bold")
        ax.text(math.sqrt(g.max() * c.min()), 0, gap, color=INK2, ha="center", va="center", fontsize=12)
        ax.set(xscale="log", ylim=(-0.75, 1.15), xlim=(1.6e-8, 9e-4), yticks=[])
        ax.set_xlabel(xl, color=INK2)
        ax.tick_params(colors=INK2, which="both", length=0)
        ax.grid(True, axis="x", which="major", color=LINE, lw=0.7)
        ax.set_axisbelow(True)
        for q in ax.spines.values():
            q.set_visible(False)
        f.tight_layout()
        f.savefig(os.path.join(IMG, f"puits_{lang}.png"), facecolor=BG)
        plt.close(f)


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    for la in TXT:
        schema(la)
    sparc()
    wells()
    print("docs/img :", sorted(os.listdir(IMG)))
