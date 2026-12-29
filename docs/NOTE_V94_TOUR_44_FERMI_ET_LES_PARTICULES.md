# Note V94 — Tour 44 : le télescope Fermi voit-il la matière noire ?

[← V93](NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Réponse et propositions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant de lire les données de Fermi et avant tout code du tour 44.*

**D'où vient ce tour.** J'ai demandé à Gemini quel calcul ferait le plus bouger nos certitudes. Il en propose trois. Le premier (lentillage KiDS, rouges contre bleues, et champ externe) est déjà fait : tours 19 à 22 et 31 à 35. Le troisième (étoiles des galaxies naines) aussi : tours 41 à 43. **Le deuxième est neuf : chercher dans les galaxies naines les rayons gamma de particules qui s'annihilent.**

**Les données.** Circiello et al. 2026 (ApJL 1004, L33, arXiv:2605.25586) : 15,9 ans de Fermi-LAT, 50 galaxies naines. Pour chacune, une table donne l'écart TS en fonction de la masse de la particule et de son taux d'annihilation ⟨σv⟩, pour deux canaux (quarks b, leptons τ). Le site d'origine est inaccessible d'ici ; je prends la copie sous licence CC BY 4.0 de Raman et al. (Zenodo 25108013). **Avant ce protocole, je n'ai lu que les noms des galaxies, les noms de colonnes et la taille des tables.**

**Ce que l'article d'origine dit déjà (canal b) :**

| Échantillon | Galaxies | Masse préférée | Écart local | Écart global |
| :--- | --: | --: | --: | --: |
| Mesuré | 30 | 112,5 GeV | 1,6σ | 0,6σ |
| Référence | 42 | 142,5 GeV | 2,5σ | 1,6σ |
| Complet, avec huit cas spéciaux | 50 | 180,5 GeV | 3,7σ | 3,0σ |

L'excès grandit quand on ajoute les galaxies les moins sûres. C'est ce qui rend le test intéressant.

### Volet A — L'excès suit-il la matière noire ?

Le signal attendu est proportionnel au facteur J, la quantité de matière noire de chaque galaxie vue d'ici.

1. **Contrôle.** Je dois retrouver les trois masses préférées, à un cran de grille près.
2. **Test du mélange.** Je redistribue les facteurs J au hasard entre les galaxies, 2 000 fois, et je refais l'ajustement. p_J est la part des mélanges qui donnent un excès au moins aussi fort. Un vrai signal donne un p_J petit. Puissance du test mesurée sur des signaux simulés.
3. **Duel bayésien.** S : une même particule partout (masse de 5 GeV à 1 TeV, ⟨σv⟩ de 10⁻²⁷ à 10⁻²⁴ cm³/s, lois uniformes en logarithme). C : chaque galaxie a une chance q d'avoir une source ordinaire à côté d'elle, avec sa propre masse apparente et sa propre intensité, tirées des mêmes lois ; q est uniforme de 0 à 1. 0 : rien.
4. **Qui porte l'excès ?** Une galaxie retirée à la fois.

**Officiel :** échantillon complet, canal b.

| Verdict | Conditions | Mes parts |
| :--- | :--- | :--- |
| **Signal crédible** | p_J ≤ 0,01 et S/C ≥ 20 | particules 88,0 → 91,0 ; les autres réduites en proportion |
| **Pas un signal de matière noire** | p_J ≥ 0,05 et S/C ≤ 1 | inchangées (mes parts supposaient déjà l'absence de détection) |
| **Indécis** | tous les autres cas | inchangées |

### Volet B — La limite, si la galaxie peut être vide

Limite à 95 % sur ⟨σv⟩ (TS inférieur de 2,71 à son maximum), et masse jusqu'à laquelle la particule thermique classique (2,2 × 10⁻²⁶ cm³/s) est exclue. Quatre versions : échantillon de référence ; chaque galaxie peut être vide (2 % pour l'échantillon mesuré, 20 % pour les autres) ; facteurs J divisés par 2, puis par 4 (l'écart entre méthodes selon Raman et al. 2026, arXiv:2607.27326).

### Volet C — L'énigme de NICER (tour 43)

L'article (arXiv:2405.20365), relu, dit ceci : 2,5 est bien une amplification ; 0,596 est la part des intervalles où trois mesures de suite dépassent le seuil bas, elle contient donc déjà la condition des trois mesures ; et la durée minimale est de **0,1 s, pas 0,3**. J'avais mal lu. Je refais le calcul avec ces définitions, la formule imprimée, l'optique ondulatoire et les deux halos de l'article.

### Volet D — Les étoiles sous-naines chaudes du Petit Nuage de Magellan

L'idée de Gemini pour 2 × 10²² à 3,5 × 10²³ g : 3 000 étoiles de type sdB (0,18 rayon solaire, 28 000 K), un champ de Rubin, une pose toutes les 30 s, 150 heures, filtre g. Calcul exact (diffraction et taille de l'étoile ensemble), flux de corps noir, fond de ciel et du Nuage, même halo que le tour 43. **Seuil de 7σ par événement**, car il y a plus de 50 millions de mesures. Contrôle du nombre d'étoiles : densité mesurée près du Soleil (6,15 × 10⁻⁷ par pc³, Dawson et al. 2024), rapportée à la masse d'étoiles du Nuage.

### Prédictions

| | Prédiction de Gemini | Confiance |
| :--- | :--- | --: |
| G1 | sdB : 14 événements à 10²³ g et 5,3 à 3,5 × 10²³ g (juste à un facteur 2 près, les deux) | 70 % |
| G2 | sdB : encore visible à 2 × 10²² g (au moins 3 événements) | 50 % |
| G3 | NICER : l'efficacité 0,596 contient déjà le seuil et les trois intervalles | 75 % |
| G4 | Fermi : pas de détection globale au-dessus de 3σ, et limite de 2 à 3 × 10⁻²⁶ au plus entre 30 et 60 GeV | 85 % |

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| K1 | Je retrouve les trois masses préférées, à un cran près | 75 % |
| K2 | p_J au-dessus de 0,05 dans l'échantillon complet | 70 % |
| K3 | S/C sous 1 dans l'échantillon complet | 60 % |
| K4 | Référence : particule thermique exclue jusqu'à une masse entre 50 et 150 GeV | 65 % |
| K5 | Galaxies peut-être vides et J divisé par 2 : exclue sous 60 GeV seulement | 65 % |
| K6 | NICER : après correction, il reste un écart d'un facteur 3 ou plus | 65 % |
| K7 | sdB à 10²³ g : 5 à 20 événements en 150 h | 55 % |
| K8 | sdB à 2 × 10²² g : moins de 3 événements | 60 % |

G3 est déjà tranché par la relecture de l'article : 0,596 contient les trois intervalles, mais pas le seuil. Je le compte faux, même si Gemini a trouvé la bonne moitié.
