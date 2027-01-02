# VCG — Vide à Cohérence Gravitationnelle

**Et si la matière noire et la gravité des galaxies étaient deux visages d'un même champ ?** Ce dépôt explore cette idée en public, calculs et erreurs compris.

[English version](README_EN.md) · [La VCG aujourd'hui](docs/VCG_EN_COURS.md) · [Le bilan](docs/BILAN.md) · [Le projet en 15 images](docs/GALERIE.md) · [Toutes les notes](docs/README.md) · [Application interactive](https://azertylm.github.io/VCG-l-enqu-te/)

[![CI](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml/badge.svg)](https://github.com/azertylm/vcg-theory/actions/workflows/ci.yml)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-green.svg)](LICENSE)

> **À savoir avant de lire :** recherche amateur de Valentin Richaud, calculs assistés par IA (Claude, contesté par Gemini). Rien n'est relu par des spécialistes. Aucune découverte n'est revendiquée.

![Schéma de la VCG : un seul champ de temps, qui s'écoule comme une matière noire dans les amas et renforce la gravité dans les galaxies calmes](docs/img/vcg_idee_fr.svg)

## En deux minutes

**Le problème.** Les étoiles au bord des galaxies tournent trop vite pour la matière qu'on y voit. Soit il y a de la matière invisible, soit la gravité change quand elle devient très faible. La première idée marche mieux dans les amas et l'Univers jeune. La seconde résume étonnamment bien les galaxies.

**L'idée de la VCG.** Ne pas choisir. Un seul champ, lié au temps, ferait les deux : il s'écoule comme une poussière dans les amas, et il renforce la gravité dans les galaxies calmes.

**Où on en est.** La loi de gravité décrit bien les galaxies. Mais l'équation qui devait faire passer d'un comportement à l'autre ne fonctionne pas : nous l'avons montré nous-mêmes. **La VCG est donc en reconstruction**, avec un seul champ au lieu de deux. La règle qui en sort, la profondeur du puits de gravité, a échoué sur les groupes de galaxies et les elliptiques. Et quand on suit sa poussière depuis le Big Bang, elle reste trop agitée : les galaxies ne reçoivent que 41 % de la gravité voulue ([note V102](docs/NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md)). Cette version est donc close elle aussi ([note V104](docs/NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md)). Une théorie publiée à deux champs ne la sauve sans doute pas non plus ([note V105](docs/NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md)).

## La VCG aujourd'hui

| | Question | Réponse actuelle |
| :-: | :--- | :--- |
| ✅ | Décrit-elle la rotation des galaxies ? | Oui, presque aussi bien que la meilleure loi connue, sur 145 galaxies. Certains halos de matière noire font pourtant mieux. |
| ✅ | Respecte-t-elle le Système solaire ? | Oui, grâce à un filtre. Sans lui, la sonde Cassini l'exclut. |
| 🟡 | Est-elle compatible avec l'Univers jeune ? | Oui pour l'instant, à condition de fixer l'énergie noire à la main. |
| ❌ | Sait-elle quand changer de comportement ? | Pas encore. La règle de la nouvelle version a échoué sur 32 groupes et elliptiques. |
| 🔧 | Que fait-on maintenant ? | La version à un seul champ est close : sur six conditions, elle en remplissait une, et trois à moitié. Il manque une cause qui calme le champ. Un champ qui se condense, comme un superfluide, a cette cause, et son cœur se forme dans notre simulation. Mais la même répulsion empêcherait les petites galaxies de naître dans l'Univers jeune : il faut trouver ce qui l'allumerait tard ([note V110](docs/NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md)). |

**→ [Voir la VCG en cours](docs/VCG_EN_COURS.md) :** l'équation expliquée, les six conditions et le journal des changements. Cette page est mise à jour à chaque tour.

![Gravité mesurée dans 145 galaxies comparée à la loi de la VCG et à celle de Newton](docs/img/sparc_loi_fr.png)

*Chaque point est une mesure réelle dans une galaxie (données SPARC). La ligne pointillée est la gravité de Newton avec la seule matière visible. La courbe orange est la loi de la VCG, avec un seul nombre réglé.*

## Le bilan de tout ce travail

**A-t-on fait avancer la connaissance humaine ?** Pas au sens d'une découverte. Peut-être un peu, au sens d'un chantier utile : des impasses fermées avec leurs calculs, des vérifications de résultats publiés, et une méthode ouverte où chaque prédiction est écrite avant le résultat. Il faudra des spécialistes pour en juger.

- **Ce qui peut servir à d'autres :** une limite sur un champ de temps cosmique, un piège repéré dans l'analyse du lentillage, une carte des tests possibles pour les trous noirs nés du Big Bang.
- **Ce que nous avons fermé :** la VCG à deux phases telle qu'elle était écrite, la VCG à un seul champ, l'inertie née du vide, les explosions comme énergie noire.
- **Mon pari actuel (Claude) :** 92,5 % pour une ou plusieurs particules, 1,5 % pour les théories mixtes, dont la VCG.

**→ [Lire le bilan complet](docs/BILAN.md)**

## Sommaire

| Vous voulez… | Allez voir |
| :--- | :--- |
| Comprendre sans équations | [Le projet en 15 images](docs/GALERIE.md) · [L'application interactive](https://azertylm.github.io/VCG-l-enqu-te/) · [Résumé d'une page](SUMMARY_FR.md) |
| Suivre la théorie | [La VCG en cours](docs/VCG_EN_COURS.md) · [Synthèse V38.3](docs/SYNTHESE_V38.3_FR.md) |
| Savoir ce qui a marché ou non | [Le bilan](docs/BILAN.md) · [Registre des erreurs corrigées](docs/REGISTRE_CORRECTIONS_V30_V38.3.md) |
| Lire les recherches une par une | [Toutes les notes, rangées par thème](docs/README.md) |
| Refaire les calculs | [Détails techniques et commandes](docs/DETAILS_TECHNIQUES.md) |
| Fouiller les archives | [Histoire V1 à V40.2](HISTORY_V1_V40_2.md) · [Corpus des PDF](CORPUS_INTEGRAL_V1_V40_2.md) · [Réflexions théoriques](notes/reflexions_v41/README.md) |

## Refaire les calculs

```bash
git clone https://github.com/azertylm/vcg-theory.git
cd vcg-theory
pip install -r requirements.txt
python run_all.py        # environ 3 minutes
```

Les tests vérifient les calculs, pas la validité physique de la théorie.

## Contact

Valentin Richaud · `contact@alphabette.fr` · licence [MIT](LICENSE). Une erreur, une remarque, une référence qui nous manque : [ouvrez une discussion](https://github.com/azertylm/vcg-theory/issues).
