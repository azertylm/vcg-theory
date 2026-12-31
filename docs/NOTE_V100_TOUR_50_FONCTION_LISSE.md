# Note V100 — Tour 50 : une fonction lisse peut-elle tout réussir ?

[← V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V101 →](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md)

*Travail de Claude (IA), exploratoire et non relu. Les formes testées viennent de Gemini. L'équation est celle de L. Blanchet et C. Skordis.*

## 1. Protocole et engagements avant le calcul

*Écrit le 31 décembre 2026, avant tout code du tour 50.*

**La question.** Au tour 49, aucune fonction ne gardait à la fois les galaxies propres depuis 8 milliards d'années et la croissance des structures. Gemini propose des fonctions lisses à deux étages : une rampe douce, puis un mur haut placé. Il estime la croissance entre 89 et 91 %, à la main. Est-ce que l'une d'elles réussit tout ?

**Ce que je sais déjà.** Mes programmes du tour 49 existent. Je n'ai lancé aucune de ces formes. Les galaxies de SPARC, Planck, son lentillage et DESI ont déjà servi. La mesure de la forêt Lyman-α de DESI (ci-dessous) n'a jamais servi ici ; je viens d'en lire les deux nombres dans le résumé de l'article.

### Volet A. Les formes de Gemini

s(n) est l'écart de l'horloge du khronon en fonction de la densité n de poussière (1 = moyenne d'aujourd'hui).

- **Formes 1, 2 et variante :** s = s₁ n/(n + n₁) + s₂ (n/n₂)^p / [1 + (n/n₂)^p].
  - Forme 1 : s₁ = 1,5 × 10⁻⁶, n₁ = 1,5, s₂ = 6,5 × 10⁻⁶, n₂ = 120, p = 12.
  - Forme 2 : s₁ = 1,4 × 10⁻⁶, n₁ = 1,5, s₂ = 6,5 × 10⁻⁶, n₂ = 500, p = 8.
  - Variante : comme la forme 2, avec n₂ = 800 et p = 10.
- **Forme 3 (témoin) :** s = 1,6 × 10⁻⁶ ln(1 + n/2). Gemini prédit un échec net.

**Les cinq épreuves.** Une forme « réussit tout » si elle passe les cinq.

1. **Croissance :** simulation à nappes du tour 49, six tirages, au moins 90 % entre k = 0,15 et 0,25 par Mpc.
2. **Galaxies :** au moins 90 % des galaxies de SPARC propres à z = 0, 0,5, 1 et 2, comme au tour 48.
3. **Abords :** vitesse relevée de 10 % au plus à 400 kpc, à z = 0 et 0,25, comme au tour 48.
4. **Fond cosmologique :** Δχ² sous 4 face à une matière noire froide, paramètres réajustés, comme dans le complément du tour 49.
5. **Forêt Lyman-α, épreuve nouvelle :** DESI DR1 (Chaves-Montero et al. 2026, arXiv:2601.21432) mesure la matière à z = 3 et k = 0,009 s/km, soit environ 1 par Mpc : Δ² = 0,379 ± 0,032 et pente −2,309 ± 0,019. Δχ² sous 4 face à la matière noire froide, aux paramètres réajustés de l'épreuve 4. Je traite les deux nombres comme indépendants, faute de corrélation publiée dans la partie que j'ai lue. Cette mesure suppose un gaz simulé avec une gravité normale : c'est une réserve.

**Mesuré aussi, sans compter :** la vitesse entre 50 et 400 kpc, car Gemini craint une couronne plus près ; la taille des petites structures.

**Les deux meilleurs réglages du tour 49** (DBI, 1/μ = 16,9 et 5,4 Mpc) passent aussi l'épreuve 5.

### Volet B. Je cherche moi-même

Je parcours 432 réglages de la même famille : s₁ = 1,0, 1,3, 1,6 ou 2,0 × 10⁻⁶ ; n₁ = 1, 1,5 ou 3 ; s₂ = 5, 6,5 ou 8,5 × 10⁻⁶ ; n₂ = 60, 250, 1 000 ou 4 000 ; p = 4, 8 ou 12. Je garde ceux qui passent les épreuves 2 et 3. Je simule les douze meilleurs selon l'équation linéaire (deux tirages), puis les deux premiers avec six autres tirages. Ces deux-là passent les épreuves 4 et 5.

### Volet C. Le repère privilégié

Le Système solaire bouge par rapport à l'horloge du khronon. Deux nombres, α₁ et α₂, mesurent l'effet ; ils valent zéro chez Einstein. Je vérifie les formules de Gemini contre celles de Bonetti et Barausse (2015, arXiv:1502.05554), puis je calcule les valeurs avec le filtre de 0,7 à 6,5 parsecs. Limites : 10⁻⁴ pour α₁, 10⁻⁷ pour α₂ (Soleil), 1,6 × 10⁻⁹ pour les pulsars. **Il faut cent fois de marge** pour dire « respecté », car le calcul complet, avec le champ de la Galaxie, n'est pas fait.

### Contrôles prévus

- La nouvelle table dans CLASS doit redonner le χ² de la fonction DBI du tour 49, à 0,1 près.
- Deux fois plus de cellules pour la meilleure forme.
- La bosse sphérique isolée du tour 49 pour la meilleure forme.
- La croissance simulée arrêtée à z = 3, contre l'équation linéaire, à k = 1 par Mpc.

### Règle pour les parts, écrite d'avance

| Résultat | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Une forme réussit les cinq épreuves | 89,0 | 5,0 | 3,0 | 2,5 | 0,5 |
| Une forme réussit les trois premières, aucune les cinq | 89,5 | 4,5 | 3,0 | 2,5 | 0,5 |
| Aucune ne réussit les trois premières | 90,0 | 4,0 | 3,0 | 2,5 | 0,5 |

Même un succès complet ne donnerait qu'un demi-point : la courbe serait taillée sur mesure, et la règle de la profondeur se trompe toujours sur les groupes.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | La forme 1 garde au moins 90 % de la croissance | 50 % |
| S2 | Au moins une des trois formes à deux étages passe les épreuves 1, 2 et 3 | 35 % |
| S3 | La forme 3 reste sous 80 % de croissance | 80 % |
| S4 | Ma recherche trouve au moins un réglage qui passe les épreuves 1, 2 et 3 | 60 % |
| S5 | La meilleure forme passe l'épreuve du fond cosmologique | 60 % |
| S6 | Aucune forme à deux étages ne passe la forêt Lyman-α | 70 % |
| S7 | Pour la meilleure forme, la vitesse est relevée de plus de 10 % quelque part entre 50 et 400 kpc | 65 % |
| S8 | α₁ et α₂ sont respectés avec cent fois de marge | 90 % |

**Paris de Gemini (tour 50).** Une fonction lisse passe tous les critères de la question A (croissance, galaxies, 400 kpc) : 35 %. α₁ et α₂ respectent les limites : 85 %. Parts : particules 86,5, mixte 5,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 31 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Pour la première fois, une fonction lisse passe mes trois premières épreuves.** Les structures grandissent (dans ma simulation), les galaxies restent propres depuis 10 milliards d'années, et rien ne s'entasse autour.
- **Elle échoue à la dernière, la forêt Lyman-α.** Ces nuages de gaz très anciens montrent la matière il y a plus de 11 milliards d'années. L'écart est de 8,7, pour un maximum de 4. **Aucune forme ne réussit les cinq épreuves.** Règle gelée : les parts ne bougent pas.
- **Une réserve sérieuse, trouvée après coup \*.** Ma simulation n'a qu'une dimension, et elle cache une partie du retard. En trois dimensions, la première épreuve pourrait échouer aussi. Cela affaiblit également une bonne nouvelle du tour 49.
- **Le repère privilégié ne pose pas de problème.** Les formules de Gemini sont justes, et la marge est d'au moins 579 fois.

### Volets A et B. Les cinq épreuves

![Cinq épreuves, deux fonctions](img/galerie/09_epreuves_fr.png)

| | 1. Croissance (≥ 90 %) | 2. Galaxies propres, pire époque (≥ 90 %) | 3. Vitesse à 400 kpc (≤ + 10 %) | 4. Fond cosmologique (< 4) | 5. Forêt Lyman-α (< 4) |
| :--- | --: | --: | --: | --: | --: |
| Forme 1 de Gemini | 96 % ✓ | 94 % ✓ | + 122 % ✗ | 3,4 ✓ | 6,2 ✗ |
| Forme 2 de Gemini | 96 % ✓ | 92 % ✓ | + 191 % ✗ | 3,5 ✓ | 57,7 ✗ |
| Variante de Gemini | 96 % ✓ | 90 % ✓ | + 203 % ✗ | 3,0 ✓ | 50,1 ✗ |
| Forme 3 (témoin) | 88 % ✗ | 94 % ✓ | + 4 % ✓ | non calculé | non calculé |
| **Ma meilleure forme** | 95 % ✓ | 90 % ✓ | + 9 % ✓ | 3,0 ✓ | 8,7 ✗ |
| Ma deuxième | 94 % ✓ | 90 % ✓ | + 9 % ✓ | 3,4 ✓ | 10,5 ✗ |
| Fonction DBI du tour 49 (5,4 Mpc) | 92 % ✓ | 44 % ✗ | + 3 % ✓ | 1,2 ✓ | 1,3 ✓ |

**Les formes de Gemini** laissent bien grandir les structures : 96 %, mieux que les 89 à 91 % qu'il estimait à la main. Mais elles entassent la poussière autour des galaxies. À 400 kpc, la vitesse est doublée ou triplée.

**La forme 3**, que Gemini et moi donnions perdante, rate la croissance de peu dans ma simulation : 87,9 ± 1,7 %. Gemini annonçait 55 à 65 %, et l'équation simple donne 65 %. Il écrivait aussi qu'aucune fonction à une seule échelle ne peut réussir. Dans ma simulation, 7 logarithmes sur 42 passent pourtant les trois premières épreuves \*. Je n'en conclus pas qu'il a tort : la réserve plus bas dit pourquoi.

**Ma recherche.** Sur 432 réglages, 153 gardent les galaxies propres, et 9 gardent aussi leurs abords propres. La meilleure forme : s₁ = 2 × 10⁻⁶, n₁ = 3, s₂ = 5 × 10⁻⁶, n₂ = 60, p = 12. Avec six nouveaux tirages, la croissance est de 94,9 ± 1,1 %. Entre 50 et 400 kpc, la vitesse n'est jamais relevée de plus de 6 % : la couronne que craignait Gemini n'apparaît pas.

**Le fond cosmologique** laisse passer toutes les formes à deux étages, mais de justesse : entre 3,0 et 3,5, pour un maximum de 4.

**Pourquoi la forêt Lyman-α la rejette.** Avec ma forme, les petites vagues ont trop de retard à cette époque. La pente vaut −2,362, contre −2,309 ± 0,019 mesurés.

**Une recherche plus large n'aide pas \*.** Mes meilleures formes étaient au bord de ma grille. J'ai donc essayé 480 autres réglages. 106 gardent les galaxies et leurs abords propres. **Aucun ne passe la forêt Lyman-α** : le meilleur est à 8,0, paramètres cosmologiques réajustés. Les neuf de la première recherche échouent aussi. En tout, cela fait 911 réglages différents. Déplacer le second étage ne change presque rien. C'est le premier, la rampe douce, qui coûte : il garde les abords des galaxies propres, mais il freine les petites vagues.

**Les logarithmes échouent sans discussion \*.** Le meilleur est à 5 564 sur la forêt Lyman-α : il lui manque les trois quarts de la puissance mesurée. Il échoue aussi au fond cosmologique (6,2).

### La réserve principale \*

J'ai vérifié pourquoi ma simulation est plus clémente que l'équation simple. Témoin : une matière noire froide ordinaire, dont j'ai réduit les vagues de départ juste assez pour reproduire le retard de l'équation simple. Si le témoin finit aussi haut que la vraie simulation, le « gain » ne vient pas de la physique du khronon.

| Taille des structures (k de 0,15 à 0,25 par Mpc) | Équation simple | Simulation | Témoin | Sphère isolée, bord et mi-rayon |
| :--- | --: | --: | --: | --: |
| Ma meilleure forme | 87 % | 96 % | 95 % | 86 % et 76 % |
| Forme 1 de Gemini | 89 % | 96 % | 95 % | 88 % et 80 % |
| DBI, 5,4 Mpc | 86 % | 93 % | 94 % | 85 % et 76 % |
| DBI, 16,9 Mpc | 87 % | 92 % | 94 % | 87 % et 79 % |
| Meilleur logarithme | 73 % | 92 % | 90 % | 71 % et 54 % |

**Le témoin finit presque aussi haut, ou plus haut.** En une dimension, la matière s'effondre en feuilles, puis ces feuilles cessent de grandir. Un Univers en retard finit donc par rattraper les autres, et le retard ne se voit plus. Une sphère, elle, garde la trace du retard, et l'amplifie.

**Ce que cela change :**

- *(Mesuré au [tour 51](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md) : 91,5 % en trois dimensions pour ma meilleure forme.)*
- L'épreuve 1 est trop facile dans ma simulation. En trois dimensions, je m'attends à un résultat entre l'équation simple et ma simulation. Je ne sais pas de quel côté des 90 % elle tombe.
- **Correction du tour 49.** J'avais écrit que l'équation simple « exagérait le frein », et que 11 réglages passaient au lieu de 3. Ce gain vient sans doute surtout de la dimension unique : pour les deux réglages testés ici, le témoin finit plus haut que la vraie simulation. Le nombre 11 ne vaut que pour ma simulation.
- L'escalier reste écarté dans ma simulation, avec la même réserve qu'au tour 49.

### Volet C. Le repère privilégié

Les formules de Gemini redonnent celles de Bonetti et Barausse. Avec un filtre de 0,7 à 6,5 parsecs, le pire cas est l'orbite de Neptune avec le filtre le plus court : α₁ = −1,7 × 10⁻⁷ et α₂ = −2,2 × 10⁻⁸. La marge est de 579 fois. Verdict : **respecté**, au sens de ma règle.

Deux réserves. Si l'on compare α₂ à l'échelle de Neptune avec la limite tirée du Soleil, bien plus stricte, la marge tombe à 4,6. Et le calcul complet, avec le champ de la Galaxie, reste à faire ; Gemini le dit aussi.

### Contrôles

| | Résultat |
| :--- | :--- |
| Vague minuscule contre l'équation 4.31 (prévu) | 0,8945 contre 0,8944 |
| Table dans CLASS contre la formule DBI du tour 49 (prévu) | Écart de χ² : 0,0003 |
| Forêt Lyman-α avec la cosmologie de Planck | Δ² = 0,352 ; mesure : 0,379 ± 0,032 |
| Deux fois plus de cellules (prévu) | 0,9673 dans les deux cas |
| Bosse sphérique isolée, meilleure forme (prévu) | Il reste 86 % du contraste au bord et 76 % à mi-rayon : **moins que les 90 % visés** |
| Simulation arrêtée à z = 3 contre l'équation simple (prévu) | 0,987 contre 0,975 pour la meilleure forme ; 0,947 contre 0,945 pour la forme 1 |

**À dire avec ces chiffres.** L'épreuve 5 utilise la croissance linéaire, et la mesure de DESI suppose un gaz simulé avec une gravité normale. Je ne tiens pas compte d'une corrélation entre les deux nombres de DESI. Les formes sont dessinées à la main : aucune raison physique ne les fixe. Et la règle de la profondeur se trompe toujours sur les groupes de galaxies (tour 48).

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| S1 | La forme 1 garde au moins 90 % de la croissance | 50 % | ✓ (96 %) |
| S2 | Au moins une forme de Gemini à deux étages passe les épreuves 1, 2 et 3 | 35 % | ✗ |
| S3 | La forme 3 reste sous 80 % de croissance | 80 % | ✗ (88 %) |
| S4 | Ma recherche trouve un réglage qui passe les épreuves 1, 2 et 3 | 60 % | ✓ |
| S5 | La meilleure forme passe l'épreuve du fond cosmologique | 60 % | ✓ (3,0) |
| S6 | Aucune forme à deux étages ne passe la forêt Lyman-α | 70 % | ✓ |
| S7 | Pour la meilleure forme, la vitesse est relevée de plus de 10 % entre 50 et 400 kpc | 65 % | ✗ (6 % au plus) |
| S8 | α₁ et α₂ sont respectés avec cent fois de marge | 90 % | ✓ |

**5 sur 8.** Mon erreur sur S3 vient sans doute de la dimension unique : l'équation simple donnait bien moins de 80 %.

**Gemini : 1 sur 2.** Son pari sur les fonctions lisses (35 %) échoue : ses formes ne passent pas l'épreuve des abords. Son pari sur α₁ et α₂ (85 %) réussit.

### Ce que ça change

**Parts, règle écrite d'avance :** « une forme réussit les trois premières épreuves, aucune les cinq ». Particules 89,5 ; hybride, dont la VCG, 4,5 ; MOND 3,0 ; trous noirs du Big Bang 2,5 ; autre 0,5. **Inchangées.**

**Pour la VCG.** Les deux exigences du tour 49 ne s'excluent plus à coup sûr. Une fonction peut réussir les deux dans une simulation simple. Le conflit s'est déplacé : ce qui garde propres les abords des galaxies freine trop les petites vagues, il y a plus de 11 milliards d'années.

**La suite la plus utile :** une vraie simulation à trois dimensions, ou au moins un calcul sphérique complet. Tant qu'il manque, l'épreuve de la croissance reste ouverte.
