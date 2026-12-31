#!/usr/bin/env python3
"""Les 15 images qui racontent le projet, en français et en anglais, et les deux pages qui les présentent.

    python scripts/galerie.py            # environ 25 s

Écrit docs/img/galerie/NN_nom_fr.png et _en.png (1600 x 900), docs/GALERIE.md et docs/GALLERY_EN.md.
Aucun nombre n'est tapé ici : ils viennent de results/*.json, de constants.yaml, de data/ et du tableau de la note V44.
Les images 2, 10 et 14 sont des dessins ou des tableaux, sans données.
"""
import importlib.util
import json
import math
import os
import re
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(BASE, "docs", "img", "galerie")
BG, CARD, INK, INK2, LINE = "#11151d", "#1a202b", "#f2f4f7", "#a9b2c0", "#2c3543"
BLUE, ORANGE, AQUA = "#338ced", "#e76624", "#00a888"
GOOD, WARN, BAD = "#0aac23", "#d28e05", "#eb6263"
KPC_M, KLY = 3.0856775814913673e19, 3.26156
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 17, "axes.unicode_minus": True})


def res(name):
    return json.load(open(os.path.join(BASE, "results", name), encoding="utf-8"))


CONST = yaml.safe_load(open(os.path.join(BASE, "constants.yaml"), encoding="utf-8"))
LIT = yaml.safe_load(open(os.path.join(BASE, "data", "literature", "paris_v44.yaml"), encoding="utf-8"))
A0 = CONST["fundamental_constants"]["a0_2d_si"]
V44 = open(os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md"), encoding="utf-8").read()


def num(x, n, lang):
    s = f"{x:.{n}f}"
    return s.replace(".", ",") if lang == "fr" else s


def pct(x, n, lang):
    return num(100 * x, n, lang) + ("\u202f%" if lang == "fr" else "%")


# --- texts: file name, title, subtitle, sentence for the page, note(s) --------------------------------------------------------------------------------

CARDS = [
    ("probleme", {
        "fr": ("Les galaxies tournent trop vite", "Au bord de cette galaxie, les étoiles et le gaz vont bien plus vite que ne le permet la matière visible. Quelque chose manque : une matière invisible, ou une autre loi de la gravité.",
               "Tout part de là. La galaxie {gal} est un exemple connu depuis longtemps. La courbe orange est la loi de la VCG, sans aucun réglage pour cette galaxie."),
        "en": ("Galaxies spin too fast", "At the edge of this galaxy, stars and gas move much faster than visible matter allows. Something is missing: invisible matter, or another law of gravity.",
               "This is where it all starts. Galaxy {gal} is a long-known example. The orange curve is the VCG law, with no tuning for this galaxy.")},
     ["SYNTHESE_V38.3_FR.md"]),
    ("idee", {
        "fr": ("L'idée de la VCG : un seul champ, deux comportements", "Un champ lié au temps, le khronon, ferait les deux métiers à la fois.",
               "Là où il s'écoule, le champ pèse comme une matière noire. Là où il est au repos, il renforce la gravité des étoiles et du gaz. L'équation du champ unique vient de L. Blanchet et C. Skordis."),
        "en": ("The idea behind VCG: one field, two behaviours", "A field tied to time, the khronon, would do both jobs at once.",
               "Where it flows, the field weighs like dark matter. Where it is at rest, it strengthens the gravity of stars and gas. The one-field equation comes from L. Blanchet and C. Skordis.")},
     ["VCG_EN_COURS.md"]),
    ("loi", {
        "fr": ("Une seule loi pour {ng} galaxies", "Chaque point est une mesure réelle. La loi de la VCG suit la tendance avec un seul nombre réglé.",
               "La loi décrit ces galaxies presque aussi bien que la meilleure loi connue, celle de McGaugh. Mais certains halos de matière noire, façonnés par les étoiles, font encore mieux."),
        "en": ("One law for {ng} galaxies", "Each point is a real measurement. The VCG law follows the trend with a single fitted number.",
               "The law describes these galaxies almost as well as the best known one, McGaugh's. But some dark-matter haloes, shaped by stars, do even better.")},
     ["SYNTHESE_V38.3_FR.md", "NOTE_V60_TOUR_10_CLOTURE_SPARC.md"]),
    ("systeme_solaire", {
        "fr": ("Près de nous, la loi a besoin d'un filtre", "La sonde Cassini a suivi Saturne de très près. Sans filtre, la loi prévoit un effet que Cassini ne voit pas. Avec un filtre de 40 parsecs, il devient invisible.",
               "Sans filtre, la loi est exclue. D'autres lois du même type ont le même problème. La version à un seul champ devra retrouver un filtre."),
        "en": ("Close to home, the law needs a filter", "The Cassini probe tracked Saturn very closely. Without a filter, the law predicts an effect that Cassini does not see. With a 40-parsec filter, it becomes invisible.",
               "Without a filter, the law is ruled out. Other laws of this kind have the same problem. The one-field version will need a filter again.")},
     ["NOTE_V45_CASSINI_Q2.md"]),
    ("petites_galaxies", {
        "fr": ("Là où la matière noire fait mieux", "Dans {ns} petites galaxies autour de la nôtre, la loi de la VCG prévoit des étoiles trop lentes dans {nu} cas. La matière noire tombe plus près de la mesure dans {nb} cas sur {ns}.",
               "Aucune des deux n'est parfaite. C'est quand même l'un des points les plus durs pour la VCG, et pour toutes les lois du même type."),
        "en": ("Where dark matter does better", "In {ns} small galaxies around ours, the VCG law predicts stars that are too slow in {nu} cases. Dark matter lands closer to the measurement in {nb} of the {ns}.",
               "Neither is perfect. Still, this is one of the hardest points for VCG, and for every law of this kind.")},
     ["NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md"]),
    ("univers_jeune", {
        "fr": ("Dans l'Univers jeune, ce champ doit rester discret", "Son effet sur l'expansion, noté c₂, doit rester sous {lim} × 10⁻³. Un petit effet est légèrement préféré, mais deux fois moins sans les données de DESI.",
               "Cette limite vaut pour toute une famille de théories, pas seulement pour la VCG. L'énergie noire, elle, n'est pas expliquée : elle est ajoutée à la main."),
        "en": ("In the young Universe, this field must stay quiet", "Its effect on the expansion, called c₂, must stay below {lim} × 10⁻³. A small effect is slightly preferred, but half as much without the DESI data.",
               "This limit holds for a whole family of theories, not only for VCG. Dark energy is not explained: it is put in by hand.")},
     ["NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md"]),
    ("blocage", {
        "fr": ("Pourquoi l'ancienne VCG ne pouvait pas marcher", "Elle devait chasser la poussière hors des galaxies. La poussée disponible atteint au mieux {mx} de ce qu'il faut.",
               "Nous l'avons montré nous-mêmes au tour 36. Il a fallu changer l'équation."),
        "en": ("Why the old VCG could not work", "It had to push the dust out of galaxies. The available push reaches at most {mx} of what is needed.",
               "We showed this ourselves in round 36. The equation had to change.")},
     ["NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md"]),
    ("profondeur", {
        "fr": ("La règle de la profondeur, mise à l'épreuve", "Avec un seul champ, un puits de gravité profond devrait cacher de la masse, et un puits peu profond non. Sur {nd} mesures nettes, {nr} suivent la règle.",
               "Répondre toujours « masse cachée » ferait mieux : la règle a échoué. Ses réponses étaient publiées avant que nous lisions les masses. C'est l'obstacle principal aujourd'hui."),
        "en": ("The depth rule, put to the test", "With a single field, a deep gravity well should hide mass, and a shallow one should not. Of {nd} clear measurements, {nr} follow the rule.",
               "Always answering \"hidden mass\" would do better: the rule failed. Its answers were published before we read the masses. This is the main obstacle today.")},
     ["NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md", "NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md"]),
    ("epreuves", {
        "fr": ("Six épreuves, deux fonctions", "La fonction trouvée par Gemini réussit les cinq premières épreuves : c'est une première. La sixième montre ce qui manque encore.",
               "Avant z = 2,4, la poussière tombe dans les petits halos comme une matière noire ordinaire. Ensuite, elle n'en sort qu'à moitié. La sixième épreuve a été ajoutée après coup."),
        "en": ("Six tests, two functions", "The function found by Gemini passes the first five tests, which none had done before. The sixth shows what is still missing.",
               "Before z = 2.4, the dust falls into small haloes like ordinary dark matter. Afterwards, only about half of it leaves. The sixth test was added after the fact.")},
     ["NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md", "NOTE_V100_TOUR_50_FONCTION_LISSE.md"]),
    ("conditions", {
        "fr": ("Six conditions pour une théorie qui tienne", "L'ancienne version en remplit deux. La nouvelle en remplit une, et quatre à moitié.",
               "Ces conditions sont écrites noir sur blanc. La page « La VCG en cours » est mise à jour à chaque tour."),
        "en": ("Six conditions for a theory that holds", "The old version meets two of them. The new one meets one, and four only partly.",
               "These conditions are written down for everyone to see. The page on the current state of VCG is updated after each round.")},
     ["VCG_EN_COURS.md"]),
    ("un_et_un", {
        "fr": ("Un et un ne font pas toujours deux", "Deux galaxies voisines pèsent-elles autant que leur somme ? Cela dépend de la théorie. Une idée de Valentin, transformée en test.",
               "C'est une prévision, pas une mesure. Le test sera difficile, même avec le télescope Rubin."),
        "en": ("One and one do not always make two", "Do two neighbouring galaxies weigh as much as their sum? It depends on the theory. An idea of Valentin's, turned into a test.",
               "This is a forecast, not a measurement. The test will be hard, even with the Rubin telescope.")},
     ["NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md", "NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md"]),
    ("trous_noirs", {
        "fr": ("Des trous noirs nés du Big Bang ?", "Ils pourraient encore former toute la matière noire. Voici où chaque test pourrait répondre.",
               "Chacun aurait la masse d'un astéroïde. Permis ne veut pas dire probable. Un test du télescope Hubble les défavorise déjà en partie, sans trancher."),
        "en": ("Black holes born in the Big Bang?", "They could still make up all the dark matter. Here is where each test could answer.",
               "Each would have the mass of an asteroid. Allowed does not mean likely. A Hubble telescope test already disfavours part of the range, without settling it.")},
     ["NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md", "NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md", "NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md"]),
    ("indice", {
        "fr": ("Un indice qui n'a pas tenu", "Des rayons gamma semblaient suivre la matière noire de petites galaxies. Un tour plus tard, avec de meilleures données, l'indice s'est effondré.",
               "Nous l'avions annoncé, puis nous l'avons retiré. Les deux notes restent en ligne."),
        "en": ("A hint that did not hold", "Gamma rays seemed to follow the dark matter of small galaxies. One round later, with better data, the hint collapsed.",
               "We reported it, then we withdrew it. Both notes remain online.")},
     ["NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md", "NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md"]),
    ("methode", {
        "fr": ("La méthode : prédire d'abord, calculer ensuite", "Deux intelligences artificielles se contredisent, un humain pose les questions, et tout est publié.",
               "Une prédiction publiée ne peut plus être changée discrètement. Les erreurs restent visibles."),
        "en": ("The method: predict first, calculate later", "Two artificial intelligences challenge each other, a human asks the questions, and everything is published.",
               "Once published, a prediction cannot be quietly changed. Mistakes stay visible.")},
     ["NOTE_V44_PARIS_CHIFFRES.md"]),
    ("paris", {
        "fr": ("Ce que les deux IA parient aujourd'hui", "Qu'est-ce que la matière noire ? Une opinion chiffrée, pas une mesure. La VCG fait partie des théories mixtes.",
               "Même Claude, qui fait les calculs, juge la VCG peu probable. Ce pari ne monte que si un test écrit d'avance réussit."),
        "en": ("What the two AIs bet today", "What is dark matter? An opinion in numbers, not a measurement. VCG is one of the hybrid theories.",
               "Even Claude, which does the calculations, considers VCG unlikely. The bet only rises if a test written in advance succeeds.")},
     ["NOTE_V44_PARIS_CHIFFRES.md", "BILAN.md"]),
]


# --- drawing helpers ---------------------------------------------------------------------------------------------------------------------------------------

def frame(i, lang, sub):
    f = plt.figure(figsize=(16, 9), dpi=100, facecolor=BG)
    f.text(0.06, 0.925, sub["title"], color=INK, fontsize=33, fontweight="bold", va="center")
    f.text(0.06, 0.875, "\n".join(textwrap.wrap(sub["subtitle"], 118)), color=INK2, fontsize=18.5, va="top", linespacing=1.35)
    foot = {"fr": "VCG · recherche amateur assistée par IA, non relue par des pairs", "en": "VCG · AI-assisted amateur research, not peer-reviewed"}[lang]
    f.text(0.06, 0.035, foot, color=INK2, fontsize=13.5, va="center")
    f.text(0.94, 0.035, f"github.com/azertylm/vcg-theory  ·  {i}/{len(CARDS)}", color=INK2, fontsize=13.5, va="center", ha="right")
    return f


def axes(f, rect=(0.1, 0.155, 0.84, 0.59), grid="both"):
    ax = f.add_axes(rect, facecolor=BG)
    for q in ax.spines.values():
        q.set_visible(False)
    ax.tick_params(colors=INK2, which="both", length=0, labelsize=16)
    if grid:
        ax.grid(True, axis=grid, which="major", color=LINE, lw=0.9)
    ax.set_axisbelow(True)
    return ax


def label(ax, x=None, y=None):
    if x:
        ax.set_xlabel(x, color=INK2, fontsize=17, labelpad=10)
    if y:
        ax.set_ylabel(y, color=INK2, fontsize=17, labelpad=10)


def legend(ax, **k):
    return ax.legend(frameon=False, labelcolor=INK, fontsize=17, **k)


def hbar(ax, y, w, col, h=0.5, x0=0.0):
    ax.barh(y, w, left=x0, height=h, color=col, lw=0)


def rows(ax, names, size=18):
    ax.set_yticks(range(len(names)), names)
    ax.tick_params(axis="y", labelsize=size, labelcolor=INK, pad=14)
    ax.set_ylim(len(names) - 0.4, -0.6)


def spiral(ax, cx, cy, r, rng, col=ORANGE, n=230):
    for w, a in ((1, 0.08), (0.62, 0.12)):
        ax.add_patch(Ellipse((cx, cy), 2 * r * w, 0.8 * r * w, color=col, alpha=a, lw=0))
    for arm in (0, math.pi):
        t = np.linspace(0.22, 1, n)
        q = r * t**1.1
        s = r * 0.055 * (1.15 - t) ** 0.5
        x, y = q * np.cos(5.6 * t + arm) + rng.normal(0, s), q * np.sin(5.6 * t + arm) + rng.normal(0, s)
        ax.scatter(cx + x, cy + 0.4 * y, s=rng.uniform(3, 26, n) * (r / 1.5) ** 1.2, color=col, alpha=0.75, lw=0)
    ax.add_patch(Ellipse((cx, cy), 0.26 * r, 0.15 * r, color="#ffd9c4", lw=0))


def blank(f, w=16.0, h=5.6, rect=(0.06, 0.09, 0.88, 0.68)):
    ax = f.add_axes(rect, facecolor=BG)
    ax.set(xlim=(0, w), ylim=(0, h))
    ax.axis("off")
    return ax


def nu():
    s = importlib.util.spec_from_file_location("sf06g", os.path.join(BASE, "scripts", "06_sparc_fit.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m, m.tabulated_nu(lambda x: 1 - (1 + np.sqrt(2 * x)) * np.exp(-np.sqrt(2 * x)))


# --- the fifteen images: each returns the values its texts need, and a function that draws ----------------------------------------------------------------------

def probleme():
    gal = LIT["gallery"]["example_galaxy"]
    d = np.loadtxt(os.path.join(BASE, "data", "sparc", gal + "_rotmod.dat"), comments="#")
    r, v, e = d[:, 0], d[:, 1], d[:, 2]
    vb2 = d[:, 3] * np.abs(d[:, 3]) + 0.5 * d[:, 4] ** 2 + 0.7 * d[:, 5] ** 2
    _, n = nu()
    g = vb2 * 1e6 / (r * KPC_M)
    law = np.sqrt(vb2 * n(g / A0))

    def draw(f, lang):
        ax = axes(f)
        t = {"fr": ("Distance au centre (milliers d'années-lumière)", "Vitesse (km/s)", "mesures", "matière visible seule, loi de Newton", "matière visible, loi de la VCG", "ce qui manque"),
             "en": ("Distance from the centre (thousand light-years)", "Speed (km/s)", "measurements", "visible matter only, Newton's law", "visible matter, VCG law", "what is missing")}[lang]
        x, m = r * KLY, r > 1.5
        ax.fill_between(x[m], np.sqrt(vb2)[m], v[m], color=BLUE, alpha=0.12, lw=0)
        ax.plot(x[m], np.sqrt(vb2)[m], color=INK2, lw=2.6, ls=(0, (5, 3)), label=t[3])
        ax.plot(x[m], law[m], color=ORANGE, lw=3.4, label=t[4])
        ax.errorbar(x[m], v[m], e[m], fmt="o", ms=9, color=BLUE, elinewidth=1.6, label=t[2])
        ax.text(x[-1] * 0.80, 0.52 * (np.sqrt(vb2)[-1] + v[-1]), t[5], color=INK, fontsize=19, ha="center", va="center")
        ax.set(xlim=(0, x[-1] * 1.03), ylim=(0, 185))
        label(ax, t[0], t[1])
        h, l = ax.get_legend_handles_labels()
        ax.legend([h[2], h[1], h[0]], [l[2], l[1], l[0]], frameon=False, labelcolor=INK, fontsize=17, loc="lower right", bbox_to_anchor=(0.72, 0.02))
    return {"gal": re.sub(r"([A-Z]+)(\d)", r"\1 \2", gal)}, draw


def idee():
    def draw(f, lang):
        ax = blank(f)
        t = {"fr": (("Il s'écoule", "comme une poussière froide :", "il joue la matière noire", "Univers jeune, amas de galaxies"), ("Il est au repos", "et renforce la gravité", "des étoiles et du gaz", "Galaxies tranquilles")),
             "en": (("It flows", "like cold dust:", "it plays the role of dark matter", "Young Universe, galaxy clusters"), ("It is at rest", "and strengthens the gravity", "of stars and gas", "Quiet galaxies"))}[lang]
        for x0, w, col in ((0.1, t[0], BLUE), (8.3, t[1], ORANGE)):
            ax.add_patch(FancyBboxPatch((x0, 0.15), 7.6, 5.3, boxstyle="round,pad=0,rounding_size=0.25", fc=CARD, ec=LINE, lw=1.4))
            ax.text(x0 + 3.8, 2.1, w[0], color=INK, fontsize=29, fontweight="bold", ha="center", va="center")
            ax.text(x0 + 3.8, 1.5, w[1], color=INK2, fontsize=19, ha="center", va="center")
            ax.text(x0 + 3.8, 1.1, w[2], color=INK2, fontsize=19, ha="center", va="center")
            ax.text(x0 + 3.8, 0.55, w[3], color=INK, fontsize=19, fontweight="bold", ha="center", va="center")
        rng = np.random.default_rng(47)
        p = np.c_[rng.uniform(0.6, 7.2, 60), rng.uniform(2.75, 5.15, 60)]
        p[:5] = [[3.9, 4.0], [1.5, 4.6], [6.3, 4.5], [2.3, 3.1], [5.7, 3.2]]
        for a in p:
            d = np.hypot(*(p - a).T)
            for j in np.argsort(d)[1:4]:
                if d[j] < 1.4:
                    ax.plot([a[0], p[j, 0]], [a[1], p[j, 1]], color=BLUE, lw=1.2, alpha=0.5 * (1 - d[j] / 1.6))
        ax.scatter(*p[5:].T, s=rng.uniform(10, 60, 55), color=BLUE, alpha=0.75, lw=0)
        ax.scatter(*p[:5].T, s=1900, color=BLUE, alpha=0.18, lw=0)
        ax.scatter(*p[:5].T, s=330, color=BLUE, lw=0)
        spiral(ax, 12.1, 3.95, 2.3, rng)
    return {}, draw


def loi():
    m, n = nu()
    _, rr, _ = m.load_sample()
    A = np.vstack(rr)
    k = 1e6 / (A[:, 0] * KPC_M)
    gb, go = (A[:, 3] * np.abs(A[:, 3]) + 0.5 * A[:, 4] ** 2 + 0.7 * A[:, 5] ** 2) * k, A[:, 1] ** 2 * k

    def draw(f, lang):
        ax = axes(f)
        nm = f"{len(A):,}"
        t = {"fr": ("Gravité calculée avec les étoiles et le gaz (m/s²)", "Gravité mesurée (m/s²)", nm.replace(",", "\u202f") + " mesures", "loi de la VCG", "Newton seul"),
             "en": ("Gravity expected from stars and gas (m/s²)", "Measured gravity (m/s²)", nm + " measurements", "VCG law", "Newton alone")}[lang]
        x = np.geomspace(5e-13, 1.2e-8, 400)
        ax.scatter(gb, go, s=17, color=BLUE, alpha=0.4, lw=0, label=t[2])
        ax.plot(x, x * n(x / A0), color=ORANGE, lw=3.6, label=t[3])
        ax.plot(x, x, color=INK2, lw=2, ls=(0, (5, 4)), label=t[4])
        ax.set(xscale="log", yscale="log", xlim=(6e-13, 1e-8), ylim=(4e-12, 1e-8))
        label(ax, t[0], t[1])
        legend(ax, loc="upper left", markerscale=2).legend_handles[0].set_alpha(1)
    return {"ng": len(rr)}, draw


def systeme_solaire():
    c = res("cassini_q2_v45.json")["D"]["points"]["a0=7.7e-11|g_ext=2.32e-10"]["Q2"] * 1e27
    w = res("summary_v38.3.json")["07_audit_v38"]["R297_Q2_at_40pc"] * 1e27
    s = CONST["reference_systems"]["saturn"]
    q, e = s["cassini_q2_2026_s2"] * 1e27, s["cassini_q2_2026_sigma_s2"] * 1e27

    def draw(f, lang):
        ax = axes(f, (0.27, 0.2, 0.65, 0.5), "x")
        t = {"fr": ("Mesure de Cassini\n(marge à 95\u202f%)", "Loi de la VCG, sans filtre", "Loi de la VCG, avec filtre", "Effet sur l'orbite de Saturne (Q₂, en 10⁻²⁷ s⁻²)", "exclu", "quasi nul"),
             "en": ("Cassini measurement\n(95% margin)", "VCG law, no filter", "VCG law, with filter", "Effect on Saturn's orbit (Q₂, in 10⁻²⁷ s⁻²)", "ruled out", "almost zero")}[lang]
        ax.axvspan(q - 2 * e, q + 2 * e, color=BLUE, alpha=0.16, lw=0)
        ax.errorbar([q], [0], xerr=[2 * e], fmt="o", ms=17, color=BLUE, elinewidth=4)
        ax.plot([c], [1], "o", ms=17, color=ORANGE)
        ax.plot([w], [2], "o", ms=17, color=ORANGE)
        ax.text(c, 0.72, t[4], color=INK, fontsize=19, ha="center", fontweight="bold")
        ax.text(q + 2 * e + 1, 2, t[5], color=INK, fontsize=19, va="center")
        rows(ax, t[:3])
        ax.set_xlim(-4, 42)
        label(ax, t[3])
    return {}, draw


def petites_galaxies():
    d = res("tour17_duel_v44.json")
    sat = sorted(d["satellites"].items(), key=lambda q: -q[1]["sigma_obs"])

    def draw(f, lang):
        ax = axes(f, (0.23, 0.155, 0.71, 0.575), "x")
        t = {"fr": ("Agitation des étoiles (km/s)", "mesure", "loi de la VCG", "matière noire"), "en": ("Stellar motions (km/s)", "measurement", "VCG law", "dark matter")}[lang]
        for i, (_, q) in enumerate(sat):
            ax.plot([min(q["mu2D_0.77"]["sigma"], q["sigma_obs"], q["A"]["sigma"]), max(q["mu2D_0.77"]["sigma"], q["sigma_obs"], q["A"]["sigma"])], [i, i], color=LINE, lw=3, zorder=1)
        y = np.arange(len(sat))
        ax.scatter([q["A"]["sigma"] for _, q in sat], y, s=190, marker="s", color=BLUE, label=t[3], zorder=2, ec=BG, lw=2)
        ax.scatter([q["mu2D_0.77"]["sigma"] for _, q in sat], y, s=230, marker="D", color=ORANGE, label=t[2], zorder=3, ec=BG, lw=2)
        ax.errorbar([q["sigma_obs"] for _, q in sat], y, xerr=np.array([q["err"] for _, q in sat]).T, fmt="o", ms=13, color=INK, elinewidth=2.4, label=t[1], zorder=4)
        rows(ax, [k for k, _ in sat], 17)
        ax.set_xlim(0, None)
        label(ax, t[0])
        h, l = ax.get_legend_handles_labels()
        o = [l.index(x) for x in (t[1], t[2], t[3])]
        ax.legend([h[i] for i in o], [l[i] for i in o], frameon=False, labelcolor=INK, fontsize=18, loc="lower right")
    return {"ns": d["n"], "nu": d["models"]["mu2D_0.77"]["n_underestimated"],
            "nb": sum(abs(q["A"]["sigma"] - q["sigma_obs"]) < abs(q["mu2D_0.77"]["sigma"] - q["sigma_obs"]) for _, q in sat)}, draw


def univers_jeune():
    c = res("tour11_contraintes_c2_v44.json")["combos"]
    lim = c["P"]["c2"]["upper95_c2_positive"] * 1e3

    def draw(f, lang):
        ax = axes(f, (0.33, 0.2, 0.6, 0.5), "x")
        t = {"fr": ("Planck, lentillage et DESI", "Planck, ACT, SPT, lentillage et DESI", "Planck et lentillage, sans DESI", "Effet du champ sur l'expansion (c₂, en millièmes)", "modèle standard", "limite à 95\u202f%"),
             "en": ("Planck, lensing and DESI", "Planck, ACT, SPT, lensing and DESI", "Planck and lensing, without DESI", "Effect of the field on the expansion (c₂, in thousandths)", "standard model", "95% limit")}[lang]
        ax.axvline(0, color=INK2, lw=2.2, ls=(0, (5, 4)))
        ax.text(0.08, -0.47, t[4], color=INK2, fontsize=17, va="center")
        for i, k in enumerate(("P", "S", "P-B")):
            q = c[k]["c2"]
            ax.errorbar([q["mean"] * 1e3], [i], xerr=[q["sigma"] * 1e3], fmt="o", ms=17, color=BLUE, elinewidth=4)
            ax.plot([q["upper95_c2_positive"] * 1e3] * 2, [i - 0.2, i + 0.2], color=ORANGE, lw=5)
        ax.text(lim + 0.12, 0, t[5], color=INK, fontsize=17, va="center")
        rows(ax, t[:3])
        ax.set_xlim(-0.6, 8)
        label(ax, t[3])
    return {"lim": lim}, draw


def blocage():
    m = res("tour36_controles_apres_coup_v86.json")["max_push_over_pressure"]
    v = [m[k + "|10"] for k in ("3.0e+08", "5.0e+09", "5.0e+10", "1.5e+11")]

    def draw(f, lang):
        ax = axes(f, (0.29, 0.2, 0.64, 0.5), "x")
        t = {"fr": ("Naine riche en gaz", "Petite spirale", "Type Voie lactée", "Spirale géante", "Poussée disponible, rapportée à la poussée nécessaire", "nécessaire"),
             "en": ("Gas-rich dwarf", "Small spiral", "Milky Way type", "Giant spiral", "Available push, relative to the push needed", "needed")}[lang]
        for i, x in enumerate(v):
            hbar(ax, i, 1, CARD, 0.56)
            hbar(ax, i, x, ORANGE, 0.56)
            ax.text(x + 0.015, i, pct(x, 0, lang), color=INK, fontsize=21, fontweight="bold", va="center")
        ax.axvline(1, color=INK, lw=3)
        ax.text(1.012, -0.47, t[5], color=INK, fontsize=18, va="center")
        rows(ax, t[:4])
        ax.set_xlim(0, 1.14)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1], [pct(q, 0, lang) for q in (0, 0.25, 0.5, 0.75, 1)])
        label(ax, t[4])
    return {"mx": max(v)}, draw


def profondeur():
    d = res("tour48_profondeur_v98.json")
    q = [v for v in d["rows"].values() if v["score"]]
    hold = LIT["round48"]["hold"]
    border = LIT["round48"]["wells"]["border"]

    def draw(f, lang):
        ax = axes(f, (0.1, 0.17, 0.84, 0.55))
        t = {"fr": ("Profondeur du puits de gravité (en unités de c²)", "Masse nécessaire / masse visible", "groupes de galaxies", "elliptiques et lenticulaires", "mesure peu nette", "la règle prévoit :\npas de masse cachée", "la règle prévoit :\nmasse cachée", "il manque de la masse", "la matière visible suffit"),
             "en": ("Depth of the gravity well (in units of c²)", "Mass needed / visible mass", "galaxy groups", "ellipticals and lenticulars", "unclear measurement", "the rule predicts:\nno hidden mass", "the rule predicts:\nhidden mass", "mass is missing", "visible matter is enough")}[lang]
        ax.axvline(hold, color=INK2, lw=2, ls=(0, (5, 4)))
        ax.axhline(border, color=INK2, lw=2, ls=(0, (5, 4)))
        for s, col, name in ((("group",), ORANGE, t[2]), (("xray", "gc"), BLUE, t[3])):
            for dec in (True, False):
                v = [x for x in q if x["set"] in s and x["decided"] == dec]
                ax.scatter([x["depth"] for x in v], [x["ratio"] for x in v], s=190, color=col if dec else "none", edgecolor=col, lw=2.2, label=name if dec else None, zorder=3)
        ax.scatter([], [], s=190, color="none", edgecolor=INK2, lw=2.2, label=t[4])
        ax.set(xscale="log", yscale="log", xlim=(1.1e-6, 4e-5), ylim=(0.33, 11))
        ax.set_yticks([0.5, 1, 2, 5, 10], [num(x, 1 if x < 1 else 0, lang) for x in (0.5, 1, 2, 5, 10)])
        ax.set_xticks([2e-6, 5e-6, 1e-5, 2e-5], [f"{num(x, 0, lang)} × 10{e}" for x, e in ((2, "⁻⁶"), (5, "⁻⁶"), (1, "⁻⁵"), (2, "⁻⁵"))])
        ax.minorticks_off()
        ax.text(hold / 1.06, 9.6, t[5], color=INK, fontsize=16, ha="right", va="top", linespacing=1.3)
        ax.text(hold * 1.06, 9.6, t[6], color=INK, fontsize=16, ha="left", va="top", linespacing=1.3)
        ax.text(1.14e-6, border * 1.06, t[7], color=INK2, fontsize=15, va="bottom")
        ax.text(1.14e-6, border / 1.07, t[8], color=INK2, fontsize=15, va="top")
        label(ax, t[0], t[1])
        legend(ax, loc="lower left")
    o = d["official"]
    return {"nd": o["n"], "nr": o["right"]}, draw


def lookback(z):
    """Billions of years ago, flat universe with the parameters of note V97."""
    r = LIT["round37"]
    h, om = CONST["v40_2"]["h0_km_s_mpc"], 1 - r["omega_lambda"]
    x = np.linspace(0, z, 4001)
    return float(np.trapezoid(1 / ((1 + x) * np.sqrt(om * (1 + x) ** 3 + r["omega_lambda"])), x) * 977.8 / h)


def epreuves():
    simple, f = res("tour49_dbi_v99.json")["best_tidy"], res("tour51_fond_v101.json")["gemini_51"]
    g, w = res("tour51_recherche_v101.json")["gemini"], res("tour51_croissance_v101.json")
    a = res("tour50_cosmologie_v100.json")["dbi"]["5.4 Mpc, lambda 3.2e10"]
    left = [res(n)[k]["0.0"]["dust_over_cosmic"][1] for n, k in (("tour51_boite_dbi_v101.json", "dbi_5.4"), ("tour51_boite_v101.json", "gemini_51"))]
    goal = LIT["round49"]["sim"]["t_min"]
    val = [[w[k]["cube"]["0.15-0.25"]["t"] for k in ("dbi_5.4", "gemini_51")], (min(simple["galaxies"].values()), min(g["galaxies"].values())), (max(simple["far"].values()) - 1, max(g["far"].values()) - 1),
           (a["delta_chi2_background"], f["delta_chi2_background"]), (a["delta_chi2_lyman"], max(0, f["delta_5"])), left]
    good = [[v >= goal for v in val[0]], [v >= goal for v in val[1]], [v <= 0.10 for v in val[2]], [a["ok_background"], f["ok_4"]], [a["ok_lyman"], f["ok_5"] and f["ok_5b"]], [v < 0.10 for v in val[5]]]

    def draw(f, lang):
        ax = blank(f, 16, 7.4)
        t = {"fr": (["Les structures grandissent", "Galaxies propres depuis 10 milliards d'années", "Rien ne s'entasse autour des galaxies", "Première lumière de l'Univers", "Nuages de gaz il y a plus de 11 milliards d'années", "La poussière déjà piégée s'en va"],
                    ["but : 90 % de leur taille (simulation à trois dimensions)", "but : 90 % des galaxies, si la poussière est au repos", "vitesse à 400 kpc : + 10 % au plus", "écart avec les mesures : 4 au plus", "écart avec les mesures : 4 au plus", "ce qu'il en reste dans une petite simulation ; il faudrait presque 0"], "Fonction simple", "Fonction de Gemini"),
             "en": (["Structures grow", "Galaxies clean for 10 billion years", "Nothing piles up around galaxies", "First light of the Universe", "Gas clouds over 11 billion years ago", "Dust trapped earlier leaves"],
                    ["goal: 90% of their size (three-dimensional simulation)", "goal: 90% of galaxies, if the dust is at rest", "speed at 400 kpc: +10% at most", "gap with measurements: 4 at most", "gap with measurements: 4 at most", "what is left in a small simulation; it should be close to 0"], "Simple function", "Gemini's function")}[lang]
        ax.text(10.6, 7.1, t[2], color=INK, fontsize=18, fontweight="bold", ha="center", va="center")
        ax.text(13.95, 7.1, t[3], color=INK, fontsize=18, fontweight="bold", ha="center", va="center")
        for i, (n, g) in enumerate(zip(t[0], t[1])):
            y = 6.2 - 1.12 * i
            ax.add_patch(FancyBboxPatch((0.05, y - 0.49), 15.9, 0.98, boxstyle="round,pad=0,rounding_size=0.14", fc=CARD, ec="none"))
            ax.text(0.45, y + 0.18, n, color=INK, fontsize=18, va="center")
            ax.text(0.45, y - 0.23, g, color=INK2, fontsize=14.5, va="center")
            for x, v, ok in zip((9.8, 13.15), val[i], good[i]):
                ax.scatter([x], [y], s=640, color=GOOD if ok else BAD, lw=0)
                ax.text(x, y, "✓" if ok else "×", color="#ffffff", fontsize=20, fontweight="bold", ha="center", va="center")
                ax.text(x + 0.5, y, pct(v, 0, lang) if i in (0, 1, 5) else ("+ " if lang == "fr" else "+") + pct(v, 0, lang) if i == 2 else num(v, 1, lang), color=INK, fontsize=18.5, va="center")
    return {}, draw


def conditions():
    page = open(os.path.join(BASE, "docs", "VCG_EN_COURS.md"), encoding="utf-8").read()
    st = re.findall(r"^\| [1-6] \| [^|]+ \| (\S+) \| (\S+) \|", page, re.M)
    assert len(st) == 6

    def draw(f, lang):
        ax = blank(f, 16, 7.4)
        t = {"fr": (["Bonne gravité dans toutes les galaxies", "Assez de matière noire dans les amas", "Pas d'emballement dans les vides", "Bilan d'énergie positif", "Savoir où est la poussière", "Respecter le Système solaire"],
                    "Ancienne version", "Un seul champ", {"✅": "oui", "🟡": "à moitié", "❌": "non"}),
             "en": (["Right gravity in every galaxy", "Enough dark matter in clusters", "No runaway in cosmic voids", "Positive energy balance", "Knowing where the dust is", "Respecting the Solar System"],
                    "Old version", "One field", {"✅": "yes", "🟡": "partly", "❌": "no"})}[lang]
        col = {"✅": GOOD, "🟡": WARN, "❌": BAD}
        mark = {"✅": "✓", "🟡": "~", "❌": "×"}
        ax.text(10.35, 6.95, t[1], color=INK2, fontsize=18, ha="center", va="center")
        ax.text(13.9, 6.95, t[2], color=INK, fontsize=19, fontweight="bold", ha="center", va="center")
        for i, (n, s) in enumerate(zip(t[0], st)):
            y = 5.95 - 1.08 * i
            ax.add_patch(FancyBboxPatch((0.05, y - 0.45), 15.9, 0.9, boxstyle="round,pad=0,rounding_size=0.14", fc=CARD, ec="none"))
            ax.text(0.45, y, f"{i + 1}", color=INK2, fontsize=20, va="center")
            ax.text(1.1, y, n, color=INK, fontsize=20, va="center")
            for x, q in zip((9.4, 12.95), s):
                ax.scatter([x], [y], s=720, color=col[q], lw=0)
                ax.text(x, y, mark[q], color="#ffffff", fontsize=21, fontweight="bold", ha="center", va="center")
                ax.text(x + 0.5, y, t[3][q], color=INK, fontsize=19, va="center")
    return {}, draw


def un_et_un():
    q = res("tour28_paires_v78.json")["q"]["200"]
    v = [q[k]["at"]["300"] for k in ("MOND", "VCG", "LCDM")]

    def draw(f, lang):
        t = {"fr": ("MOND", "VCG (deux phases)", "Matière noire", "Poids de la paire, rapporté à la somme des deux galaxies", "simple somme"),
             "en": ("MOND", "VCG (two phases)", "Dark matter", "Weight of the pair, relative to the sum of the two galaxies", "plain sum")}[lang]
        a = blank(f, 5, 5, (0.05, 0.2, 0.3, 0.52))
        a.set_aspect("equal", adjustable="box")
        rng = np.random.default_rng(3)
        spiral(a, 1.45, 3.4, 1.35, rng, ORANGE, 130)
        spiral(a, 3.55, 1.7, 1.35, rng, BLUE, 130)
        a.text(2.5, 2.55, "+", color=INK, fontsize=36, ha="center", va="center", fontweight="bold")
        ax = axes(f, (0.52, 0.2, 0.41, 0.5), "x")
        for i, x in enumerate(v):
            hbar(ax, i, 1, CARD, 0.56)
            hbar(ax, i, x, (AQUA, ORANGE, BLUE)[i], 0.56)
            ax.text(x - 0.02, i, pct(x, 0, lang), color="#ffffff", fontsize=22, fontweight="bold", va="center", ha="right")
        ax.axvline(1, color=INK, lw=3)
        ax.text(0.985, -0.47, t[4], color=INK, fontsize=17, va="center", ha="right")
        rows(ax, t[:3])
        ax.set_xlim(0, 1.05)
        ax.set_xticks([0, 0.5, 1], [pct(q, 0, lang) for q in (0, 0.5, 1)])
        label(ax, t[3])
    return {}, draw


def trous_noirs():
    b = res("tour40_bords_v90.json")
    lo, hi = b["hawking"]["spins"]["0.0"]["m_min_g"], b["subaru"]["official"]["m_max_g"]
    te = LIT["gallery"]["black_hole_tests_g"]

    def draw(f, lang):
        ax = axes(f, (0.36, 0.2, 0.58, 0.5), "x")
        t = {"fr": ("Étoiles des galaxies naines\n(Hubble, James Webb)", "Éclairs de rayons X\n(étoile à neutrons SMC X-1)", "Sursauts gamma vus\npar des sondes lointaines", "Étoiles chaudes du Petit Nuage\nde Magellan (Rubin)", "Masse d'un trou noir (grammes)", "exclu", "encore permis"),
             "en": ("Stars in dwarf galaxies\n(Hubble, James Webb)", "X-ray flashes\n(neutron star SMC X-1)", "Gamma-ray bursts seen\nby distant probes", "Hot stars of the Small\nMagellanic Cloud (Rubin)", "Mass of one black hole (grams)", "ruled out", "still allowed")}[lang]
        ax.set_xscale("log")
        ax.axvspan(1e16, lo, color=BAD, alpha=0.22, lw=0)
        ax.axvspan(hi, 1e25, color=BAD, alpha=0.22, lw=0)
        for i, k in enumerate(("dwarf_galaxies", "x_rays", "distant_probes", "hot_stars")):
            a, z = te[k]["range"]
            ax.barh(i, z - a, left=a, height=0.46, color=BLUE, lw=0)
        rows(ax, t[:4], 17)
        ax.set_ylim(3.6, -1.05)
        ax.set_xlim(1e16, 1e25)
        for x, s, c in ((math.sqrt(1e16 * lo), t[5], INK), (math.sqrt(lo * hi), t[6], INK), (math.sqrt(hi * 1e25), t[5], INK)):
            ax.text(x, -0.76, s, color=c, fontsize=18, ha="center", va="center", fontweight="bold")
        label(ax, t[4])
    return {}, draw


def indice():
    a = res("tour44_fermi_v94.json")["samples"]["bb"]["inclusive"]["duel"]["S_over_C"]
    b = res("tour45_facteurs_j_v95.json")["official"]["S_over_C"]
    th = float(re.search(r"S/C ≥ (\d+)", open(os.path.join(BASE, "docs", "NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md"), encoding="utf-8").read()).group(1))

    def draw(f, lang):
        ax = axes(f, (0.31, 0.2, 0.62, 0.48), "x")
        t = {"fr": ("Tour 44 : premier calcul", "Tour 45 : meilleures données", "Préférence pour la matière noire face à des sources ordinaires (fois)", "seuil fixé d'avance", "contre 1"),
             "en": ("Round 44: first calculation", "Round 45: better data", "Preference for dark matter over ordinary sources (times)", "threshold set in advance", "to 1")}[lang]
        for i, x in enumerate((a, b)):
            hbar(ax, i, x, (INK2, BLUE)[i], 0.5)
            ax.text(x + 0.7, i, num(x, 0 if x > 10 else 1, lang) + " " + t[4], color=INK, fontsize=24, fontweight="bold", va="center")
        ax.axvline(th, color=ORANGE, lw=3.5)
        ax.text(th + 0.6, 1.47, t[3], color=INK, fontsize=18, va="center")
        rows(ax, t[:2])
        ax.set_ylim(1.65, -0.5)
        ax.set_xlim(0, 66)
        label(ax, t[2])
    return {}, draw


def methode():
    s = re.search(r"(\d+) sur (\d+) pour Claude, (\d+) sur (\d+) pour Gemini", V44)
    c, cn, g, gn = map(int, s.groups())

    def draw(f, lang):
        ax = blank(f, 16, 6.2)
        t = {"fr": ([("Prédire", "chaque prédiction reçoit\nun degré de confiance"), ("Publier", "elle part sur GitHub\navant tout calcul"), ("Calculer", "avec un script que\nchacun peut relancer"), ("Corriger", "le résultat est publié,\nmême s'il nous contredit")],
                    "Prédictions justes jusqu'ici", "{a} sur {b}"),
             "en": ([("Predict", "each prediction gets\na level of confidence"), ("Publish", "it goes to GitHub\nbefore any calculation"), ("Calculate", "with a script that\nanyone can run again"), ("Correct", "the result is published,\neven if we were wrong")],
                    "Predictions right so far", "{a} of {b}")}[lang]
        for i, (a, b) in enumerate(t[0]):
            x = 0.05 + 4.07 * i
            ax.add_patch(FancyBboxPatch((x, 3.25), 3.55, 2.65, boxstyle="round,pad=0,rounding_size=0.2", fc=CARD, ec=LINE, lw=1.4))
            ax.text(x + 0.3, 5.38, f"{i + 1}", color=INK2, fontsize=20, va="center")
            ax.text(x + 0.72, 5.38, a, color=INK, fontsize=25, fontweight="bold", va="center")
            ax.text(x + 0.3, 4.2, b, color=INK2, fontsize=16.5, va="center", linespacing=1.45)
            if i < 3:
                ax.add_patch(FancyArrowPatch((x + 3.62, 4.57), (x + 4.02, 4.57), arrowstyle="-|>", mutation_scale=22, color=INK2, lw=2))
        ax.text(0.05, 2.62, t[1], color=INK, fontsize=21, fontweight="bold", va="center")
        for y, n, a, b in ((1.72, "Claude", c, cn), (0.72, "Gemini", g, gn)):
            ax.text(0.05, y, n, color=INK, fontsize=20, va="center")
            ax.add_patch(Rectangle((1.9, y - 0.29), 9.6, 0.58, color=CARD, lw=0))
            ax.add_patch(Rectangle((1.9, y - 0.29), 9.6 * a / b, 0.58, color=BLUE, lw=0))
            ax.text(11.8, y, pct(a / b, 0, lang), color=INK, fontsize=23, fontweight="bold", va="center")
            ax.text(13.25, y, t[2].format(a=a, b=b), color=INK2, fontsize=18, va="center")
    return {}, draw


def paris():
    def cell(s):
        s = s.strip()
        return None if s == "—" else float(s.replace("%", "").replace(",", ".").strip())
    tab = {m[0].strip(): (cell(m[1]), cell(m[2])) for m in re.findall(r"^\| ([^|]+) \| ([\d,]+ %) \| ([\d,]+ %|—) \|$", V44, re.M)}
    ks = ["Une ou plusieurs particules", "Hybride, dont la VCG", "MOND seul", "Trous noirs nés du Big Bang", "Autre"]
    assert set(ks) == set(tab)

    def draw(f, lang):
        ax = axes(f, (0.31, 0.17, 0.62, 0.56), "x")
        n = {"fr": ["Une ou plusieurs particules", "Théories mixtes, dont la VCG", "Une autre gravité (MOND)", "Trous noirs du Big Bang", "Autre chose"],
             "en": ["One or several particles", "Hybrid theories, incl. VCG", "Different gravity (MOND)", "Big Bang black holes", "Something else"]}[lang]
        for i, k in enumerate(ks):
            for j, (x, col) in enumerate(zip(tab[k], (BLUE, AQUA))):
                if x is not None:
                    y = i + (-0.19 if j == 0 else 0.19)
                    ax.barh(y, x, height=0.33, color=col, lw=0, label=("Claude", "Gemini")[j] if i == 0 else None)
                    ax.text(x + 0.8, y, pct(x / 100, 1, lang), color=INK, fontsize=17, va="center")
        rows(ax, n)
        ax.set_xlim(0, 102)
        ax.set_xticks([0, 25, 50, 75, 100], [pct(q / 100, 0, lang) for q in (0, 25, 50, 75, 100)])
        legend(ax, loc="lower right")
    return {}, draw


# --- pages ------------------------------------------------------------------------------------------------------------------------------------------------------------

def build():
    os.makedirs(IMG, exist_ok=True)
    pages = {"fr": ["# Le projet en 15 images", "", "[← Accueil](../README.md) · [English](GALLERY_EN.md) · [La VCG en cours](VCG_EN_COURS.md) · [Le bilan](BILAN.md) · [Toutes les notes](README.md)", "",
                    "*Chaque image est dessinée à partir des résultats du dépôt par [`scripts/galerie.py`](../scripts/galerie.py). Vous pouvez les réutiliser librement (licence MIT). Recherche amateur assistée par IA, non relue par des pairs.*", ""],
             "en": ["# The project in 15 images", "", "[← Home](../README_EN.md) · [Français](GALERIE.md) · [Round-by-round summary](TOURS_EN.md) · [Technical details](DETAILS_TECHNIQUES.md)", "",
                    "*Each image is drawn from the results in this repository by [`scripts/galerie.py`](../scripts/galerie.py). You may reuse them freely (MIT licence). AI-assisted amateur research, not peer-reviewed. The notes are in French.*", ""]}
    for i, (key, txt, notes) in enumerate(CARDS, 1):
        val, draw = globals()[key]()
        for lang in ("fr", "en"):
            v = {}
            for k, x in val.items():
                v[k] = x if isinstance(x, (str, int)) else pct(x, 0, lang) if k in ("mx", "p1") else num(x, 0 if k == "t1" else 1, lang)
            title, sub, more = (s.format(**v) for s in txt[lang])
            f = frame(i, lang, {"title": title, "subtitle": sub})
            draw(f, lang)
            name = f"{i:02d}_{key}_{lang}.png"
            f.savefig(os.path.join(IMG, name), facecolor=BG)
            plt.close(f)
            links = " · ".join(f"[{(re.match(r'NOTE_(V[0-9]+)', n) or [None, None])[1] or {'SYNTHESE_V38.3_FR.md': 'V38.3', 'VCG_EN_COURS.md': {'fr': 'La VCG en cours', 'en': 'VCG today'}[lang], 'BILAN.md': {'fr': 'Le bilan', 'en': 'Review'}[lang]}[n]}]({n})" for n in notes)
            pages[lang] += [f"## {i}. {title}", "", f"![{title}](img/galerie/{name})", "", sub + " " + more, "", {"fr": "En savoir plus : ", "en": "Read more (in French): "}[lang] + links, ""]
    for lang, p in (("fr", "GALERIE.md"), ("en", "GALLERY_EN.md")):
        open(os.path.join(BASE, "docs", p), "w", encoding="utf-8").write("\n".join(pages[lang]))


if __name__ == "__main__":
    build()
    print("docs/img/galerie :", len(os.listdir(IMG)), "images")
