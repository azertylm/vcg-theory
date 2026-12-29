# La VCG en cours

[← Accueil](../README.md) · [Le bilan](BILAN.md) · [Toutes les notes](README.md) · [Synthèse V38.3](SYNTHESE_V38.3_FR.md)

*Page vivante, mise à jour à chaque tour. Dernière mise à jour : 29 décembre 2026, avant le tour 47. Travail exploratoire, non relu par des pairs.*

![Schéma de la VCG : un seul champ de temps, deux comportements](img/vcg_idee_fr.svg)

## La théorie en trois phrases

1. L'Univers a un temps privilégié, porté par un champ : le **khronon**.
2. Quand ce champ s'écoule, il pèse et se comporte comme une **matière noire** froide.
3. Quand il est au repos autour d'une galaxie, il **renforce la gravité** des étoiles et du gaz.

## L'état de chaque pièce

| Pièce | État | Pourquoi |
| :--- | :--- | :--- |
| La loi de gravité des galaxies, μ₂D | ✅ tient | Dispersion de 0,057 dex sur 145 galaxies, contre 0,0568 pour la meilleure loi connue ([synthèse](SYNTHESE_V38.3_FR.md)). Elle est ajustée, pas démontrée. |
| Le filtre qui protège le Système solaire | ✅ tient | Il lisse la gravité sur 40 parsecs. Sans filtre, Cassini exclut la loi ([V45](NOTE_V45_CASSINI_Q2.md)). |
| La stabilité de cette loi | 🟡 à corriger | Elle devient instable là où la gravité dépasse 2,9 × 10⁻¹⁰ m/s². Une loi voisine, stable, décrit aussi bien les galaxies ([V42](NOTE_V42_ACTION_SELLE1.md)). |
| Le khronon dans l'Univers jeune | 🟡 permis | Son effet sur l'expansion doit rester petit : c₂ < 5,8 × 10⁻³ ([V61](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)). |
| L'énergie noire | ➖ pas expliquée | Elle est ajoutée à la main, comme dans le modèle standard ([V43](NOTE_V43_MATIERE_ENERGIE_NOIRES.md)). |
| Les deux phases, φ = 0 et φ = 1 | ❌ bloqué | La poussière devait être chassée des galaxies. La poussée disponible atteint au mieux 48 % de sa pression ([V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md)). |

## L'équation, pièce par pièce

La version V38.3, celle qui est bloquée :

```math
S=\int d^4x\,\sqrt{-g}\left\{\frac{M_{\rm Pl}^2}{2}\left[R-2\Lambda-c_2\,\tilde\theta^2\right]+\mathcal L_0(\varphi,\Phi_0)+\varphi\,\mathcal L_{\rm pol}[a_\mu]+\mathcal L_{\rm mat}\right\}
```

| Terme | Ce qu'il fait |
| :--- | :--- |
| R | La gravité d'Einstein |
| Λ | L'énergie noire, mise à la main |
| c₂ θ̃² | L'effet du champ de temps sur l'expansion |
| L₀ | La poussière, qui joue la matière noire (φ = 0) |
| φ L_pol | La gravité renforcée des galaxies (φ = 1) |
| L_mat | Les étoiles, le gaz, la lumière |

**Le défaut est dans φ.** Cet interrupteur est ajouté de l'extérieur, et rien dans l'équation ne sait l'actionner.

## La version en chantier : un seul champ

On supprime l'interrupteur. Le même khronon fait les deux métiers, selon son état. Des physiciens professionnels ont déjà écrit des équations de ce type : Skordis et Złośnik en 2021, Blanchet et Skordis en 2024. Nous partons de leur travail, nous ne l'avons pas inventé.

Cinq conditions, écrites avant le calcul, diront si cette version mérite de devenir la nouvelle VCG :

| | Condition | V38.3 | Un seul champ |
| :-: | :--- | :-: | :-: |
| 1 | Donner la bonne gravité sur toute la courbe des galaxies | ✅ | à tester |
| 2 | Donner assez de matière noire jusqu'au bord des amas | 🟡 | à tester |
| 3 | Ne pas s'emballer dans les vides de l'Univers | ❌ | à tester |
| 4 | Avoir un bilan d'énergie positif | ❌ | à tester |
| 5 | Dire où se trouve la poussière à chaque instant | ❌ | à tester |

## Ce qui réfuterait la VCG

- Un excès de gravité confirmé dans les étoiles doubles très écartées, si la borne de Saturne tient.
- Une matière noire détectée en laboratoire, qui rendrait le champ inutile.
- L'échec d'une version à un seul champ sur l'une des cinq conditions, sans correction possible.

Le tour 25 a fait le calcul pour les télescopes à venir : sans doute [pas avant 2035](NOTE_V75_TOUR_25_VCG_REFUTABLE.md).

## Journal de la VCG

| Date | Changement |
| :--- | :--- |
| 14 décembre 2026 | V11.1 : première construction, arrêtée par la croissance des structures ([archive](../archive/v11.1/)) |
| 16 décembre | V38.3 : deux phases, loi μ₂D, filtre de 40 parsecs |
| 18 décembre | V40.2 : dernière extension numérotée ; plusieurs anciennes affirmations retirées |
| 18 décembre | V42 : la loi μ₂D a une action, mais elle est instable aux fortes gravités |
| 24 décembre | Tour 11 : la limite sur c₂ est calculée avec les données de 2026 |
| 27 décembre | Tour 26 : le déclin de 18 % du lentillage est abandonné |
| 28 décembre | Tour 36 : la bascule entre les deux phases est impossible telle qu'écrite |
| 29 décembre | Reconstruction avec un seul champ |
