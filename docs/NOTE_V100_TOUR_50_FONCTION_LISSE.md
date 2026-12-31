# Note V100 — Tour 50 : une fonction lisse peut-elle tout réussir ?

[← V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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
