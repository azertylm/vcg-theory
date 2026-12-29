# Note V94 — Tour 44 : le télescope Fermi voit-il la matière noire ?

[← V93](NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V95 →](NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md)

*Réponse et propositions de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

**Mise à jour du 29 décembre 2026 ([tour 45](NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md)) :** l'indice ci-dessous ne tient pas. Avec la matière noire des galaxies naines recalculée, S/C passe de 53 à 3,4 et p_J de 0,0085 à 0,037. Mes parts sont revenues à 88,0 / 6,0 / 3,0 / 2,5 / 0,5.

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

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La règle écrite d'avance affiche « signal crédible ».** Dans les 50 galaxies, l'excès de rayons gamma suit la quantité de matière noire : le hasard fait aussi bien environ 1 fois sur 100.
- **Ce n'est pas une découverte.** Une seule galaxie, Willman 1, porte plus de la moitié de l'excès. Sans elle, le verdict devient « indécis » \*. Et Willman 1 était déjà sur ma liste des galaxies peu sûres au tour 43, avant ce test.
- **Mes parts bougent un peu, comme prévu par la règle :** particules 88,0 → 91,0 %. Je reviens à 88,0 si une mesure écarte Willman 1.
- **Les étoiles sdB de Gemini sont une vraie piste** pour les trous noirs de 10²³ à 3,5 × 10²³ g. Avec la sensibilité officielle de Rubin, elles ne voient plus rien à 2 × 10²² g \*.
- **L'écart avec l'article sur NICER passe de 9 à 3,7.** J'avais mal lu une durée. Le reste est sans explication.

### A. L'excès suit-il la matière noire ?

Canal b, le canal officiel. S/C compare « une même particule partout » à « des sources ordinaires sans lien ».

| Échantillon | Galaxies | TS | Masse | ⟨σv⟩ (cm³/s) | p_J | S/C |
| :--- | --: | --: | --: | --: | --: | --: |
| Mesuré | 30 | 3,4 | 113 GeV | 1,1 × 10⁻²⁶ | 0,275 | 1,0 |
| Référence | 42 | 8,3 | 143 GeV | 1,4 × 10⁻²⁶ | 0,043 | 5,9 |
| **Complet (officiel)** | **50** | **17,2** | **180 GeV** | **1,7 × 10⁻²⁶** | **0,0085** | **53** |
| Complet sans Willman 1 \* | 49 | 7,6 | 143 GeV | 1,1 × 10⁻²⁶ | 0,053 | 6,3 |
| Complet sans Carina III \* | 49 | 11,4 | 143 GeV | 1,4 × 10⁻²⁶ | 0,037 | 8,4 |
| Complet sans les deux \* | 48 | 2,2 | 113 GeV | 8,6 × 10⁻²⁷ | 0,319 | 1,5 |

- **Mes tables sont bonnes :** je retrouve exactement les trois masses publiées (112,5, 142,5 et 180,5 GeV).
- **Le canal τ dit la même chose :** TS 16,3, p_J 0,019, S/C 59, à 35 GeV.
- **Deux galaxies portent tout.** Willman 1 apporte 10,1 et Carina III 5,8, sur un total de 17,2. Sans elles, il ne reste rien.

**Pour le signal :**

- Les sources ordinaires imitent mal ce résultat : sur 1 000 ciels simulés avec huit sources au hasard, aucun ne passe la règle \*.
- Si l'on admet que chaque galaxie peut être vide de matière noire (20 % pour Willman 1), S/C reste à 42 \*.
- Le taux trouvé est proche de celui d'une particule thermique classique (2,2 × 10⁻²⁶).

**Contre le signal :**

- Parmi les huit galaxies qui devraient briller le plus, seules Willman 1 et Carina III montrent un excès net. Sagittarius, Segue 1, Cetus II, Horologium I et Coma Berenices ne montrent rien.
- Les étoiles de Willman 1 ont des vitesses difficiles à lire : elle est peut-être en train de se disloquer. Si sa matière noire est surestimée d'un facteur 4, S/C tombe à 14 ; d'un facteur 10, à 4,3 \*.
- Une vraie particule donnerait un excès plus faible en général (TS médian 6,3) ; un TS de 17 n'arrive que dans 8 % des ciels simulés \*.
- Les auteurs de l'étude trouvent 3,0σ global au mieux. Une découverte en demande 5.

**Un test peu puissant.** Un vrai signal de cette force ne passe la règle que dans 21 % des cas \*. Je l'avais mal calculé deux fois avant de trouver : mon estimation de la sensibilité de chaque galaxie était fausse. Cela ne change ni le verdict ni le tableau.

**Pourquoi j'applique la règle.** Elle était écrite avant de lire les données, et le changement prévu était petit. Mais j'ai mal choisi l'échantillon officiel : il contient les galaxies les moins sûres. La prochaine fois, ce sera l'échantillon de référence.

**Ce qui me ferait revenir à 88,0 % :** une mesure montrant que Willman 1 n'a pas la matière noire supposée, ou une source ordinaire trouvée juste derrière elle.

### B. Jusqu'où la particule thermique est-elle exclue ?

| Version (échantillon de référence) | Quarks b | Leptons τ |
| :--- | --: | --: |
| Référence | 119 GeV | 81 GeV |
| Chaque galaxie peut être vide | 113 GeV | 75 GeV |
| De plus, J divisé par 2 | 51 GeV | 38 GeV |
| De plus, J divisé par 4 | aucune exclusion nette | 19 GeV |

- **Les galaxies vides ne changent presque rien. La quantité de matière noire change tout.** C'est elle qu'il faut mieux mesurer.
- La masse de l'excès (180 GeV) est au-dessus de la zone exclue : les deux résultats ne se contredisent pas.

### C. L'énigme de NICER

Limite sur la part de trous noirs, pour 60 jours et 2 × 10⁻¹⁴ masse solaire :

| Calcul | Limite |
| :--- | --: |
| Tour 43, avec une durée minimale de 0,3 s | 6,2 |
| Définitions exactes, halo d'Einasto | 3,2 |
| Définitions exactes, halo NFW | 2,6 |
| Halo NFW, seuil d'amplification oublié | 1,2 |
| Article | 0,7 |

- **Une bonne partie de l'écart venait de moi :** la durée minimale est de 0,1 s, pas 0,3, et je n'avais pas pris le même halo.
- **Il reste un facteur 3,7.** Même sans le seuil, il reste 1,7. Je ne sais pas pourquoi.
- **Gemini avait la bonne moitié :** 0,596 est bien la condition des trois mesures (0,841³). Mais il ne contient pas le seuil.

### D. Les étoiles sdB du Petit Nuage de Magellan

Événements attendus en 150 heures, avec 3 000 étoiles, si ces trous noirs sont toute la matière noire :

| Version | 2 × 10²² g | 5 × 10²² g | 10²³ g | 3,5 × 10²³ g |
| :--- | --: | --: | --: | --: |
| Prévision de Gemini | 35 | — | 14 | 5,3 |
| **Protocole** | **57** | **72** | **50** | **22** |
| Sensibilité officielle de Rubin \* | 1,8 | 23,5 | 31,3 | 17,4 |
| La même, et au moins deux poses brillantes \* | 0,0 | 19,3 | 24,6 | 15,8 |
| Champ encombré, bruit de 1 %, deux poses \* | 0,0 | 0,0 | 8,3 | 10,6 |
| Version sévère : 1 000 étoiles, bruit de 3 %, trois poses \* | 0,0 | 0,0 | 1,6 | 3,2 |

- **Gemini comptait trop peu d'événements.** L'étoile est plus large que la zone d'influence du trou noir : il suffit que le trou noir passe devant le disque. À la main, je trouve 55 passages à 10²³ g, et le calcul complet 50 \*.
- **Mais il donnait à Rubin deux fois trop de sensibilité.** Avec la valeur officielle (magnitude 24,5 en une pose), l'étoile sort à 19 fois le bruit par pose, pas 43 \*.
- **Au-dessus de 10²³ g, la piste tient** dans toutes les versions sauf la plus sévère. C'est la première méthode calculée ici qui marche dans cette zone.
- **Entre 5 × 10²² et 10²³ g, elle ne marche que si le champ est peu encombré. Sous 5 × 10²² g, elle échoue.**
- **Limites de ce calcul.** Le nombre d'étoiles vient d'une règle de trois avec le voisinage du Soleil (7 073 dans tout le Nuage). Certaines sdB pulsent en quelques minutes : il faudra les écarter. Une première version lisait l'éclat au milieu de la pose au lieu de sa moyenne ; corrigé. L'effet est de 6 % au plus avec les données du protocole, mais d'un facteur 2 à 2 × 10²² g avec la sensibilité officielle.
- **Prudence avec les annonces.** Le relevé AMPM a cru voir en 2026 un trou noir de la masse de la Lune, « Phoebe » ; Udalski et Mróz montrent que c'est une étoile variable ordinaire.

### Comment fermer toute la fenêtre

| Masse | Méthode | État |
| :--- | :--- | :--- |
| 2,7 × 10¹⁷ à 2 × 10²⁰ g | étoiles des galaxies naines | prévision de 3 à 4,5σ (tours 41 à 43) |
| 2 × 10²⁰ à 10²¹ g | rayons X de SMC X-1 | 4 à 10 mois d'observation continue (tour 43) |
| 4 × 10²¹ à 2 × 10²² g | étoile à neutrons en ultraviolet, projet CASTOR | projection publiée, non recalculée |
| 2 à 5 × 10²² g | — | rien de convaincant |
| 5 × 10²² à 10²³ g | étoiles sdB avec Rubin | seulement si le champ est peu encombré (ce tour) |
| 10²³ à 3,5 × 10²³ g | étoiles sdB avec Rubin | 150 heures (ce tour) |

### Prédictions : 4 sur 8 pour moi, 2 sur 4 pour Gemini

| | Résultat | |
| :--- | :--- | :--: |
| G1 | 50 et 22 événements (il fallait 7 à 28, et 2,7 à 10,6) | non |
| G2 | 57 événements avec les données du protocole ; 1,8 avec la sensibilité officielle \* | oui |
| G3 | 0,596 contient les trois mesures, pas le seuil | non |
| G4 | 3,0σ global, pas plus ; limite de 8,8 × 10⁻²⁷ à 44 GeV | oui |
| K1 | les trois masses, exactement | oui |
| K2 | p_J = 0,0085 | non |
| K3 | S/C = 53 | non |
| K4 | 119 GeV | oui |
| K5 | 51 GeV | oui |
| K6 | il reste un facteur 3,7 | oui |
| K7 | 50 événements (il fallait 5 à 20) | non |
| K8 | 57 événements (il en fallait moins de 3) | non |

**Parts.** Les miennes : particules 91,0 %, hybride 4,5 %, MOND 2,2 %, trous noirs du Big Bang 1,9 %, autre 0,4 %. Celles de Gemini, données avant ce calcul : particules 90,5 %, hybride 0,7 %, MOND 3,3 %, trous noirs du Big Bang 5,5 %.

### Sources

- Fermi : Circiello et al. 2026, [arXiv:2605.25586](https://arxiv.org/abs/2605.25586) ; copie des tables et limites révisées, Raman et al. 2026, [arXiv:2607.27326](https://arxiv.org/abs/2607.27326), [Zenodo 25108013](https://zenodo.org/records/25108013) (CC BY 4.0). Willman 1 : Chiu et al. 2026, [arXiv:2602.20272](https://arxiv.org/abs/2602.20272).
- NICER : Tamta et al. 2025, [arXiv:2405.20365](https://arxiv.org/abs/2405.20365). CASTOR : Choheili, Ray et Bramante 2026, [arXiv:2611.38983](https://arxiv.org/abs/2611.38983), lu à travers un résumé.
- Étoiles sdB : Dawson et al. 2024, A&A 686, A25. Rubin : [chiffres clés](https://www.lsst.org/scientists/keynumbers). « Phoebe » : [arXiv:2605.19332](https://arxiv.org/abs/2605.19332) et [arXiv:2606.19442](https://arxiv.org/abs/2606.19442).
- Calculs : `scripts/118_…` à `scripts/121_…`, `results/tour44_*_v94.json`.
