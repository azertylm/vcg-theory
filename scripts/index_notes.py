#!/usr/bin/env python3
"""Régénère docs/README.md : toutes les notes rangées par thème, à partir du tableau de docs/NOTE_V44_PARIS_CHIFFRES.md.

    python scripts/index_notes.py            # écrit docs/README.md
    python scripts/index_notes.py check      # échoue si le fichier n'est pas à jour

À chaque nouveau tour : ajouter la ligne dans la note V44, le numéro du tour dans THEMES, puis relancer.
"""
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "docs", "NOTE_V44_PARIS_CHIFFRES.md")
OUT = os.path.join(BASE, "docs", "README.md")

THEMES = [
    ("La VCG : son action, sa règle de phase", "Ce que la théorie dit vraiment, et là où elle bloque.", [62, 61, 60, 58, 57, 56, 55, 54, 53, 52, 51, 50, 49, 48, 47, 36, 30, 27, 26, 25, 16, 15]),
    ("La rotation des galaxies", "La loi de la VCG contre la matière noire, sur 145 galaxies.", list(range(1, 11))),
    ("L'énergie noire et l'expansion", "La limite sur le champ de temps cosmique, et les autres pistes.", [59, 11, 12, 13, 20, 37]),
    ("Les petites galaxies", "Satellites de la Voie lactée et d'Andromède.", [14, 17]),
    ("Le lentillage : la lumière déviée par les galaxies", "MOND, la VCG et la matière noire à grande distance.", [58, 19, 21, 22, 31, 32, 33, 34, 35]),
    ("Les étoiles doubles", "Un test de la gravité faible près de nous.", [18]),
    ("Les idées de Valentin", "Masse inversée, paires de galaxies, élan du Big Bang, inertie, trous noirs, énergie noire.", [59, 20, 27, 28, 29, 37, 38, 39]),
    ("Les trous noirs nés du Big Bang", "Peuvent-ils être la matière noire ? Comment le savoir ?", [39, 40, 41, 42, 43, 44, 45, 46]),
    ("Les particules", "Lesquelles restent possibles, et qui pourra trancher.", [23, 24, 44, 45]),
]


def rows():
    out = {}
    for line in open(SRC, encoding="utf-8"):
        m = re.match(r"\| \[(V\d+)\]\(([^)]+)\) \| (\d+) \| (.+?) \| (.+?) \| [^|]+ \|\s*$", line)
        if m:
            out[int(m.group(3))] = m.group(1, 2, 4, 5)
    return out


def build():
    r = rows()
    seen = {n for t in THEMES for n in t[2]}
    assert seen == set(r), f"tours sans thème ou sans ligne : {sorted(seen ^ set(r))}"
    L = ["# Toutes les notes, rangées par thème", "",
         "[← Accueil](../README.md) · [La VCG en cours](VCG_EN_COURS.md) · [Le bilan](BILAN.md) · [15 images](GALERIE.md) · [Les mêmes notes dans l'ordre des tours](NOTE_V44_PARIS_CHIFFRES.md) · [English](TOURS_EN.md)", "",
         f"Un tour est une question, avec des prédictions écrites avant le calcul. Il y en a eu {len(r)}. Certaines notes apparaissent dans deux thèmes.", "",
         "*Travail exploratoire assisté par IA, non relu par des pairs.*", ""]
    L += ["- [" + t[0] + "](#" + re.sub(r"[^\w\- ]", "", t[0].lower()).replace(" ", "-") + ")" for t in THEMES]
    L += ["- [Les textes de base](#les-textes-de-base)", ""]
    for title, sub, ns in THEMES:
        L += [f"## {title}", "", sub, "", "| Tour | Question | Réponse en une phrase |", "| --: | :--- | :--- |"]
        L += [f"| {n} | [{r[n][2]}]({r[n][1]}) | {r[n][3]} |" for n in ns] + [""]
    L += ["## Les textes de base", "", "| Document | Contenu |", "| :--- | :--- |",
          "| [Synthèse V38.3](SYNTHESE_V38.3_FR.md) | La VCG à deux phases, ses paramètres, ses résultats et ses points ouverts |",
          "| [Note V42](NOTE_V42_ACTION_SELLE1.md) | L'action de la phase « galaxies » et sa stabilité |",
          "| [Note V43](NOTE_V43_MATIERE_ENERGIE_NOIRES.md) | Matière noire et énergie noire fin 2026 |",
          "| [Note V45](NOTE_V45_CASSINI_Q2.md) | Le test de la sonde Cassini |",
          "| [Recueil V46 à V50](recueils/RECUEIL_NOTES_V46_V50_STATUT.md) | Notes de travail de Valentin, et leurs corrections |",
          "| [Protocole V41](PROTOCOL_INDEPENDENT_V41.md) et [amendement B](PROTOCOL_V41_AMENDMENT_B.md) | Le test sur des galaxies nouvelles, écrit d'avance ; [où il en est](REGISTRE_AMENDEMENT_B.md) |",
          "| [Ébauche de préprint](PREPRINT_VCG_SYNTHESIS.md) | Version de travail d'un article |",
          "| [Erreurs corrigées](REGISTRE_CORRECTIONS_V30_V38.3.md) | Ce qui a été retiré entre la V30 et la V38.3 |",
          "| [Détails techniques](DETAILS_TECHNIQUES.md) | Mesures, commandes et fichiers de la V40.2 |",
          "| [Notes V36.1 à V38.2](notes/README.md) | Liste des anciennes notes et leur statut |", ""]
    return "\n".join(L)


if __name__ == "__main__":
    t = build()
    if sys.argv[1:] == ["check"]:
        sys.exit(0 if open(OUT, encoding="utf-8").read() == t else "docs/README.md n'est pas à jour : python scripts/index_notes.py")
    open(OUT, "w", encoding="utf-8").write(t)
    print("docs/README.md :", len(rows()), "tours,", len(THEMES), "thèmes")
