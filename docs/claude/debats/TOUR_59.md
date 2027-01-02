# Débat du tour 59 (note V109)

*Comme au tour 58, les deux agents étaient des agents généraux avec les consignes de `vcg-chercheur.md` et de `vcg-sceptique.md`. C'est le même modèle d'IA que moi : **relu par un second agent, pas vérifié de façon indépendante.***

## Débat 1, échange 1 : le Chercheur (mot pour mot)

**1. Question.** Si l'énergie noire change vraiment, le signal de DESI doit grossir avec ses cinq ans de données ; si c'est un hasard, il doit fondre. DESI suffira-t-il seul, ou faut-il des supernovas mieux étalonnées ?

**2. Publié (ouvert).** [DESI DR2](https://arxiv.org/abs/2503.14738) : 3,1σ avec le CMB. [Karim et al.](https://arxiv.org/pdf/2609.04334) : le signal tient surtout à une tranche, z = 0,706. [Kim et al.](https://arxiv.org/abs/2607.28918), résumé seul : signal fragile, règles à fixer avant chaque publication ; la « forme complète » n'y figure pas. Non lus : audit Zenodo (limite de débit), prévisions concurrentes.

**3. Test (15 min, univers simulés).** Supposé : information DESI × 1,67 (5 ans sur 3) ; w₀ = −0,80, wₐ = −0,72 (publié avec DES-Dovekie). Chercher combien de supernovas donnent 5σ dans 80 % des univers, puis libérer la marche proches/lointaines. Cas connu : Δχ² = −8,0 (DESI DR2 + CMB compressé) ; j'obtiens −8,09.

Déjà calculé, donc non aveugle :
- Δχ² de DR1, puis DR2 : 6,0, puis 8,1. Attendu 3,8 [2,0 ; 6,8] si constante, 12,1 [6,2 ; 19,4] si variable : indécis.
- Cinq ans + CMB, sans supernovas : 5σ dans 0,3 % des univers variables, au réglage favorable à DESI (6 % au plus avec CMB complet approché et information × 2). σ(w₀) = 0,19 ; les 0,05 à 0,08 de Gemini exigent des supernovas.

**4. J'ai tort si** la marche libre laisse 5σ dans 50 % des univers ou plus : le nombre compterait plus que l'étalonnage.

**5. Prédiction.** Moins de 25 % (confiance 70 %). Marche tolérée : 5 à 10 millimagnitudes (50 %).

**Pari à figer pour 2027 (DESI + CMB compressé).** 3,5σ ou plus : il grandit (0,4 % par hasard). Moins de 1,5σ : il fond. Entre les deux : indécis, environ 80 % de chances.

**Pour Valentin.** DESI seul ne tranchera sans doute pas en 2027. Rubin le pourrait en 2028-2029, si ses supernovas proches et lointaines partagent le même étalonnage. Roman : rien de chiffré. Prévision, pas mesure ; la VCG n'est pas testée.

Scripts : /tmp/t59_chercheur

## Débat 1, échange 1 : le Sceptique (mot pour mot)

**1. Test décidé d'avance.** 200 univers tirés (w₀ = −0,80, wₐ = −0,72 ; 3,9 × DES-Dovekie) : 5σ dans 79 % sans marche, 47 % avec 5 millimagnitudes, 2 % avec marche libre (1 à 6 %, approché, dans les quatre univers publiés). Le seuil de 50 % est hors d'atteinte ; avec 1 000 × DES, il est toujours dépassé. Levée : tableau nombre × marche, jugé à 5 millimagnitudes (31 à 72 % selon l'univers). Ces chiffres ne sont plus aveugles.

**2. Pari 2027 presque muet.** « Grandit » : 19 % si elle varie (3 % dans l'univers de la section 3). « Fond » : 18 % si elle est constante. DESI annoncera un chiffre avec CMB complet : [3,1σ, contre 2,4σ compressé](https://arxiv.org/pdf/2503.14738) ; 3,5σ vaut environ 4,1σ chez eux. Levée : grandit si Δχ² ≥ 9,9, fond si ≤ 6,3 (10 % d'erreur, un cas sur deux tranché dans l'univers DESI + CMB) ; sans distances publiques : 3,4σ et 2,8σ.

**3. L'univers choisi fixe le nombre.** 80 % demandent 0,9 × DES (Union3), 2,0 (DESY5), 3,9 (Dovekie), 6,9 (Pantheon+). Levée : donner les quatre ; dire si les erreurs communes baissent avec le nombre.

**4. Troisième cas oublié.** Le signal peut grossir sans énergie noire variable : c₂ fait jeu égal sans supernovas (+1,5), perd avec DES-Dovekie (+7,1) (fiche du tour 12). Levée : l'écrire.

**5. 1,67 est un plafond.** Galaxies proches : 12 355 degrés carrés déjà couverts sur [14 000](https://newscenter.lbl.gov/2026/04/15/desi-completes-planned-3d-map-of-the-universe-and-continues-exploring/), soit × 1,13. Objets : 47 millions contre 30, × 1,57 ; 34 était le plan. « Grandit » tombe à 11 %. Levée : un facteur par tranche.

**6. Question.** Aucune prévision publiée lue pour Rubin ni Roman : en ouvrir une, ou retirer Roman du titre.

**D'accord.** Δχ² = −7,9 (mon code) ; conversion à deux paramètres, règle de DESI (3,8 % au-dessus de 2σ, 4,6 attendus) ; DESI + CMB : 0 univers sur 500 à 5σ.

Non refait : DR1 puis DR2. Karim et Kim non ouverts.

**Verdict : BLOQUANT** (points 1 et 2), vite corrigeable. Scripts : /tmp/t59_sceptique

## Débat 1, échange 2 : le Chercheur (mot pour mot)

**1. Accepté.** Mon seuil était gagné d'avance. Tableau nombre × marche : déclaré non aveugle, lu à 5 millimagnitudes.
**2. Accepté.** Tes seuils tiennent avec mon code.
**3. Accepté.** Quatre univers ; erreurs communes divisées, puis gardées.
**4. Accepté.** « Grandit » ne voudra pas dire « variable » : c₂ reste possible.
**5. Accepté.** × 1,13 pour les galaxies proches, × 1,57 ailleurs.
**6. Accepté.** [Rubin (DESC)](https://arxiv.org/pdf/1809.01669) : par filtre, 5 millimagnitudes visées la première année, 1 exigée à dix ans (égalité avec une marche : supposée) ; nombre de supernovas non lu. [Roman](https://arxiv.org/pdf/2111.03081) : environ 12 300, plus 800 proches (z < 0,1) observées par d'autres ; aucun plancher lu. Roman sort du titre.

**Test final, aveugle (5 min, une mesure).** De combien la marche à z = 0,1 a-t-elle bougé entre DES-SN5YR et DES-Dovekie, sur les mêmes 1 659 supernovas (186 proches) ? Moyennes pondérées par 1/MUERR², erreur par rééchantillonnage. Je n'ai lu que l'appariement ; peut-être déjà publié, non vérifié.
- J'ai tort si l'écart est sous 5 millimagnitudes. Prédiction : 10 à 40 (70 %).
- Puis énergie constante + cette marche cachée (pire des deux signes), 3,9 × DES. J'ai tort si 10 % des univers ou plus donnent un faux 5σ (60 %).

**Pari 2027 à geler : Δχ² de DESI + CMB compressé, même code, une seule lecture (aujourd'hui 8,1)**

| Univers | ≥ 9,9 : grandit | entre | ≤ 6,3 : fond |
|---|---|---|---|
| constante | 10 % | 41 % | 49 % |
| variable (DESI + CMB) | 62 % | 28 % | 10 % |
| variable (−0,80 ; −0,72) | 29 % | 52 % | 19 % |

Sans distances publiques : 3,4σ et 2,8σ chez DESI (approché). Aucun univers n'atteint 5σ. Même gagné, simple indice : chances multipliées par 2 à 6.

Scripts : /tmp/t59_chercheur

## Débat 1, échange 2 : le Sceptique (mot pour mot)

**Points 1 et 2 : levés.** Le nouveau test peut échouer. Écart entre catalogues : ni lu ni calculé.

À ajouter avant le gel :
1. **Poids ambigus.** Chaque catalogue a son MUERR : en fixer un seul pour les deux. Écrire zHD ou zHEL pour « proche ». Nommer les cas 5 à 10 et plus de 40.
2. **Le second critère répète le premier.** Faux 5σ : 0,5 % à 20 millimagnitudes, 11 % à 30, 54 % à 40 (mon calcul). Il revient à « écart ≥ 30 » : compter une seule prédiction.
3. **Antécédent.** Ouvrir 2511.07517 après le calcul, avant de conclure.
4. **Pari.** Mon code : « grandit » si variable, 54 % (pas 62) ; « fond » si constante, 55 % (pas 49). Écrire les deux.

**Verdict : À CORRIGER**, puis geler sans me consulter.

## Débat 1 : la décision

- **Accord, avec ses quatre corrections :** un seul poids pour les deux catalogues, « proche » défini par zHD, tous les cas nommés, les deux calculs du pari affichés. Le faux signal à 5 sigmas est montré mais ne compte pas comme une prédiction de plus, puisqu'il découle de la marche.
- **J'ajoute deux questions aveugles :** la part de la baisse du signal due à cette seule marche (B3), et le cas de 30 fois DES avec une marche inconnue (C1).
- L'article de DES (arXiv:2511.07517) sera ouvert après le calcul et avant la conclusion.
