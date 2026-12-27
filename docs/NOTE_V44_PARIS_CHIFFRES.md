# Note V44 — Paris chiffrés de Claude sur la matière noire et l'énergie noire

*Avis personnel de Claude (IA), assumé comme un pari, 19 décembre 2026. Ce n'est ni un résultat de la VCG ni un consensus. Les sections 1 et 2 ont été écrites et poussées sur GitHub **avant** tout calcul : leur commit sert d'horodatage. Les résultats seront ajoutés en section 3, sans retoucher les prédictions.*

## 1. Les paris

| Question | Mon pari | Proba. | Tranché par | Je perds si |
| :--- | :--- | --: | :--- | :--- |
| Nature de la matière noire | Une ou plusieurs particules nouvelles : axion (35 %), WIMP lourd (20 %), autre (20 %) | 75 % | Détection, ou rien | Une gravité modifiée sans composante noire explique le CMB et les amas |
| | Mélange : matière en cosmologie, gravité modifiée dans les galaxies (famille de la VCG) | 15 % | | |
| | Trous noirs primordiaux | 5 % | | |
| | MOND seul, sans rien d'autre | 5 % | | |
| Binaires larges, Gaia DR4 | Newton | 75 % | Analyses relues par des pairs (2027–2028) | Une analyse relue, qui modélise les triples, exclut Newton à plus de 5σ en faveur d'un excès de type MOND |
| WIMP dans LZ | Aucune détection | 90 % | Fin de LZ | WIMP détecté à 5σ |
| Axion | Détecté et confirmé avant 2035 | 15 % | Haloscopes | — |
| Énergie noire | Constante cosmologique (w = −1) | 60 % | DESI final, Euclid (2027) | DESI final + CMB, sans supernovas, dépasse 4σ pour w₀w_a ; ou une combinaison avec supernovas recalibrées dépasse 5σ |
| | Champ qui évolue lentement | 30 % | | |
| | Gravité modifiée ou autre | 10 % | | |
| Petitesse de Λ | Sélection d'environnement (argument de Weinberg) | 40 % | Aucun test direct | — |
| a₀ ≈ cH₀/(2π) | Coïncidence | 80 % | Mesure de a₀(z) | a₀ suit H(z) à z ≈ 1–2 |
| VCG telle qu'écrite | Passe à la fois DESI final, Gaia DR4 et l'amendement B | < 5 % | 2027–2028 | — |

## 2. Prédictions écrites avant les calculs

### Calcul 1 — Halos ΛCDM sur SPARC, sans paramètre libre par galaxie

**Données et vraisemblance.** Ce sont exactement celles du contrôle gelé de l'amendement B :

- 62 galaxies SPARC de qualité 1 (1 543 points) ;
- M/L fixes, règles M1 et M2a ;
- résidus en log g ; σ_int calibrée pour que χ²_réduit = 1 ;
- −2 ln L comme dans `scripts/11_run_v41_independent.py`, importé sans modification.

**Modèles.**

- **L0** : g = g_bar + g_NFW(r), sans aucun paramètre libre par galaxie. La masse stellaire M★ = Υ_d L_disque + Υ_b L_bulbe donne la masse du halo M₂₀₀ par la relation de Moster, Naab et White (2013), inversée. La concentration suit la relation c(M) de Dutton et Macciò (2014), sans rétroaction des baryons sur le halo.
- **L1** : idem, mais log M₂₀₀ est ajusté galaxie par galaxie (62 paramètres).

**Prédictions.**

| | Prédiction | Confiance |
| :--- | :--- | --: |
| P1 | L0 fait nettement moins bien que McGaugh : Δ(−2 ln L) > +100, sous M1 **et** sous M2a | 85 % |
| P2 | RMS de L0 ≥ 0,16 dex en log g (McGaugh : 0,131 sous M1) | 70 % |
| P3 | L0 est trop haut au centre des petites galaxies : résidu moyen < −0,1 dex pour r < 2 R_d dans les galaxies où M★ < 10⁹ M☉ (M1) | 75 % |
| P4 | Même avec une masse de halo libre, L1 reste moins bon que McGaugh en −2 ln L brut (M1) | 60 % |
| P5 | Avec la pénalité BIC (62 ln 1 543 ≈ 455), L1 est moins bon que McGaugh | 95 % |

**Ce que j'en ferai.**

- Si P1 à P4 se vérifient, les halos ΛCDM bruts ne suffisent pas : mon pari « particule » exige que la rétroaction des baryons creuse les centres. Je le baisse alors de 75 % à 70 %.
- Si L0 fait jeu égal avec McGaugh, je le monte à 85 %.

### Calcul 2 — Le Λ « anthropique » (Weinberg 1987 ; Martel, Shapiro et Weinberg 1998)

**Méthode.**

- Prior plat sur ρ_Λ ≥ 0.
- Nombre d'observateurs proportionnel à la fraction de matière qui finit dans des halos de masse galactique (Press-Schechter asymptotique, δ_c = 1,686).
- Fluctuations primordiales fixées à celles de notre univers (Planck 2018).
- Sortie : la probabilité P(ρ_Λ ≤ ρ_observé), pour des masses de galaxie entre 10¹¹ et 10¹³ M☉.

**Prédiction P6.** P est compris entre 3 % et 25 % sur toute cette plage. Estimation faite de tête avant le script : 4 à 21 %.

**Ce que j'en ferai.** Si P < 1 %, notre Λ serait anormalement petit même pour cet argument, et je baisserais la « sélection d'environnement » de 40 % à 20 %.

## 3. Résultats

*Ajoutés le 19 décembre 2026, après les calculs. Les sections 1 et 2 ne sont pas modifiées depuis le commit e412c4c (19 décembre 2026, 17 h 38) : leur empreinte SHA-256 est vérifiée par `tests/test_paris_v44.py`.*

### Calcul 1 — Halos ΛCDM sur SPARC

[`scripts/16_lcdm_halos_sparc_v44.py`](../scripts/16_lcdm_halos_sparc_v44.py) → [`results/lcdm_halos_sparc_v44.json`](../results/lcdm_halos_sparc_v44.json). Contrôle : la vraisemblance de McGaugh redonne exactement le contrôle gelé de l'amendement B (écart 0,0).

| Modèle | Paramètres libres par galaxie | RMS M1 (dex) | −2 ln L M1 | −2 ln L M2a |
| :--- | :-: | --: | --: | --: |
| L0 : NFW, masse par appariement d'abondance | 0 | 0,176 | −985,7 | −603,0 |
| McGaugh (a₀ = 1,062 × 10⁻¹⁰) | 0 | 0,131 | −1 962,7 | −1 943,1 |
| μ₂D (a₀ = 0,77 × 10⁻¹⁰) | 0 | 0,130 | −1 981,8 | −1 931,5 |
| L1 : NFW, masse libre | 1 | 0,092 | −3 313,8 | −3 221,1 |
| McGaugh, Υ du disque libre | 1 | 0,078 | −3 777,4 | −3 782,0 |
| μ₂D, Υ du disque libre | 1 | 0,078 | −3 783,2 | −3 791,5 |
| L2 : NFW, masse avec le prior ΛCDM | 1 + prior | 0,100 | −2 871,3 | −2 736,6 |
| McGaugh, Υ avec prior de 0,1 dex | 1 + prior | 0,081 | −3 566,0 | −3 544,6 |
| μ₂D, Υ avec prior de 0,1 dex | 1 + prior | 0,081 | −3 571,9 | −3 547,8 |

Avec un prior, la colonne −2 ln L inclut le terme du prior. Les lignes L2 et suivantes ont été ajoutées **après** avoir vu P1 à P5 : elles sont exploratoires.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| P1 | L0 moins bon que McGaugh de plus de 100 | +977 (M1), +1 340 (M2a) | ✓ |
| P2 | RMS de L0 ≥ 0,16 dex | 0,176 dex | ✓ |
| P3 | Résidu < −0,1 dex au centre des petites galaxies | −0,087 dex (54 points, 13 galaxies) | ✗ |
| P4 | L1 moins bon que McGaugh, sans pénalité | −1 351 : L1 est meilleur | ✗ |
| P5 | L1 moins bon que McGaugh avec la pénalité BIC (455) | −1 351 + 455 = −896 : L1 reste meilleur | ✗ |

**Lecture.**

- **Halos bruts.** Les halos ΛCDM sans rétroaction, placés par l'appariement d'abondance, ne décrivent pas SPARC. Ils mettent trop de matière noire presque partout : le modèle est trop haut de 0,01 à 0,08 dex selon g_bar (sauf aux plus fortes accélérations), et un peu plus au centre des petites galaxies. La relation d'accélération qu'ils prédisent est 0,07 dex au-dessus de celle de McGaugh, avec 0,13 dex de dispersion.
- **Mon erreur sur P4 et P5.** J'ai comparé une théorie à 62 paramètres libres à une loi qui n'en a aucun. À armes égales, avec un paramètre par galaxie, les lois de type MOND gagnent :
  - sans prior : de +464 (M1) à +561 (M2a) face à McGaugh, et de +469 à +570 face à μ₂D ;
  - avec le prior physique de chaque théorie : de +695 à +808 face à McGaugh, et de +701 à +811 face à μ₂D.
  
  C'est l'argument classique en faveur de MOND, retrouvé ici.
- **Prix de l'ajustement.** Pour s'ajuster, L1 éloigne la masse du halo de l'appariement d'abondance de plus de 0,5 dex dans 21 galaxies, et de plus de 1 dex dans 11 (M1). L2 place 11 galaxies (M1) à plus de 3σ de son prior. Les lois de type MOND ont aussi leurs exceptions : 11 galaxies (M1) demandent un Υ à plus de 0,3 dex de la règle.
- **Limite.** Ce calcul ne teste pas les halos ΛCDM **avec** rétroaction, c'est-à-dire des cœurs creusés par les supernovas. C'est la vraie défense du ΛCDM, et le prochain calcul à faire pour trancher mon pari.
- **Pour la VCG.** À un paramètre par galaxie, μ₂D fait jeu égal avec McGaugh (de 3 à 9,5 en sa faveur selon la variante). Ce n'est pas un test : a₀ a été ajusté sur SPARC.

**Mise à jour de mon pari.** Ma règle écrite (« si P1 à P4 se vérifient ») ne s'applique pas telle quelle, puisque P4 a échoué. Mais elle a échoué pour une raison d'inégalité des paramètres, et à armes égales les halos sans rétroaction perdent nettement. Je baisse donc le pari « particule » de 75 % à **70 %**, et je monte la famille hybride, celle de la VCG, de 15 % à **20 %**.

### Calcul 2 — Le Λ anthropique

[`scripts/17_lambda_anthropique_v44.py`](../scripts/17_lambda_anthropique_v44.py) → [`results/lambda_anthropique_v44.json`](../results/lambda_anthropique_v44.json). Contrôles : σ₈ recalculé à 0,8115 pour 0,8111 en entrée ; la croissance finale D_∞ numérique égale la formule fermée (1,109) ; D₀/a = 0,788.

| Masse des galaxies | σ(M), aujourd'hui | P(ρ_Λ ≤ ρ_observé) | Valeur médiane de ρ_Λ/ρ_observé |
| --: | --: | --: | --: |
| 10¹⁰ M☉ | 3,92 | 1,5 % | 85 |
| 10¹¹ M☉ | 3,03 | 3,0 % | 39 |
| 10¹² M☉ | 2,24 | 6,6 % | 16 |
| 10¹³ M☉ | 1,56 | 16 % | 5,4 |

Avec δ_c = 1,63, les probabilités baissent un peu (de 1,3 % à 14,8 %).

**Verdict P6 : ✗, de justesse.** À 10¹¹ M☉, P vaut 2,98 %, juste sous le seuil de 3 %. Mon estimation de tête (4 à 21 %) était un peu haute.

**Lecture.**

- Notre Λ tombe entre le 3ᵉ et le 16ᵉ centile de la distribution anthropique. Un univers typique aurait un Λ 5 à 40 fois plus grand que le nôtre.
- L'argument de Weinberg donne donc l'ordre de grandeur, à un facteur 10 près, avec environ 5 % de « chance ». Martel, Shapiro et Weinberg (1998) jugeaient déjà une valeur de cet ordre « pas très improbable ».
- Ma règle (P < 1 %) ne se déclenche pas : je garde 40 %.

**Limites.**

- Le prior est supposé plat ; Garriga et Vilenkin (1999) le contestent.
- Le nombre d'observateurs est supposé proportionnel à la fraction de matière effondrée, ce qui est grossier.
- Les autres constantes sont figées.
- Le calcul repose sur Press-Schechter.

### DESI, mise à l'échelle grossière (même script)

Supposons un signal fixe, avec des erreurs qui baissent comme 1/√(durée) entre DR2 (3 ans) et le relevé final (5 ans).

- Si l'effet est réel, DESI final + CMB atteindrait 4,0σ.
- Si c'est un hasard, la valeur médiane attendue est de 0,67σ.

D'où mon seuil de pari à 4σ.

### Bilan

- **Score.** 2 prédictions justes sur 6 (P1, P2) ; P6 est ratée de justesse.
- **Paris mis à jour.** Matière noire : particule 70 %, hybride 20 %, trous noirs primordiaux 5 %, MOND seul 5 %. Énergie noire : constante 60 % (inchangé). Petitesse de Λ par sélection d'environnement : 40 % (inchangé).
- **Prochain calcul pour trancher.** Des halos avec rétroaction (profils à cœur de type DC14) sur les mêmes 62 galaxies, à armes égales avec McGaugh et μ₂D.

## 4. Tour 2 — réponse à Gemini et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 2. Gemini (Google) a relu la note et Valentin m'a transmis ses objections. Les sections 1 à 3 restent figées : leurs empreintes sont vérifiées par `tests/test_paris_v44.py`.*

### Réponses aux quatre objections

1. **Double comptage : accordé.** L'échec des halos NFW sans rétroaction sur SPARC était connu (problème cœur-cuspide ; Katz et al. 2017 le montrent déjà sur SPARC). Mon calcul l'a retrouvé, il ne m'a rien appris sur la nature. J'annule ma mise à jour du tour 1 : particule **75 %**, famille hybride **15 %**. Ma règle écrite d'avance comptait elle-même un fait connu ; elle était mal posée.
2. **« Armes égales » : en partie accordé.** Les priors physiques figuraient déjà au tour 1 (Υ : 0,1 dex ; masse du halo : dispersion de Moster) et ils creusaient l'écart au lieu de le réduire (+695 à +811). En revanche, l'objection sur les erreurs corrélées est juste : une erreur de distance ou d'inclinaison décale toute une courbe. Je corrige trois choses :
   - distance et inclinaison deviennent des paramètres de nuisance, avec les erreurs de SPARC ;
   - la concentration du halo devient libre, avec son prior ;
   - la signification se juge galaxie par galaxie (bootstrap sur les galaxies), et plus seulement point par point.
3. **Weinberg en 1D : accordé.** J'avais figé l'amplitude des fluctuations Q. Je refais le calcul avec Q qui varie dans la fenêtre de Tegmark et Rees (1998), environ 10⁻⁶ à 10⁻⁴. Avant tout calcul, je corrige mon prior, parce que j'avais négligé un problème connu : sélection d'environnement **40 % → 30 %**. Ce n'est pas une mise à jour sur une donnée nouvelle.
4. **DESI et ligne fantôme : accordé sous condition** (question 3 ci-dessous).

### Réponses aux trois questions

**Question 1 — Protocole du calcul DC14 : oui.**

- Critère principal : −2 ln P pénalisé par les priors. S'y ajoute l'évidence bayésienne (approximation de Laplace), qui pénalise aussi les paramètres en trop.
- Priors communs, identiques des deux côtés :
  - Υ du disque : log-normal centré sur la règle (0,5 en M1), largeur 0,11 dex, soit 0,5 ± 0,125 environ ; Υ du bulbe = 1,4 × Υ du disque ;
  - distance et inclinaison : gaussiennes, avec les erreurs de la table SPARC.
- Priors des halos seulement :
  - log M_halo autour de Moster et al. (2013) : 0,15 dex en M★, ramenés à log M ;
  - log c autour de Dutton et Macciò (2014), 0,11 dex ;
  - pour DC14, la concentration est multipliée par 1 + 0,00003 e^{3,4(X + 4,5)}, avec X = log₁₀(M★/M_halo) (Di Cintio et al. 2014).
- σ_int : ajustée par maximum de vraisemblance, séparément pour chaque modèle.
- Je publie la part des galaxies qui finissent à plus de 3σ d'un prior, de chaque côté.
- Mêmes 62 galaxies (contrôle de l'amendement B), règles M1 et M2a.

**Question 2 — Engagements chiffrés.** On note Δ = −2 ln Z(DC14) − (−2 ln Z(μ₂D)), sommé sur les galaxies ; Δ positif signifie que μ₂D est préféré.

- Si |Δ| < 10, ou si l'intervalle à 95 % du bootstrap sur les galaxies contient 0, l'écart est comblé : famille hybride 15 → **12 %**, particule 75 → **78 %**.
- Si Δ ≥ +100, avec un intervalle à 95 % au-dessus de 0 et au moins 60 % des galaxies en faveur de μ₂D : famille hybride 15 → **20 %**.
- Entre les deux : aucun changement.
- Au-dessus de 30 % : jamais sur SPARC seul, qui fait partie de ce que je savais déjà. Il faudrait un test hors SPARC préenregistré (amendement B) ou un signal de type MOND à plus de 5σ dans Gaia DR4.

**Question 3 — DESI : oui, sous condition.**

- Si DESI + CMB seul atteint 4σ, **et** qu'une reconstruction indépendante de la paramétrisation w₀w_a montre w < −1 à au moins 3σ à un redshift donné, j'inverse : couplage sombre ou gravité modifiée **30 %**, quintessence simple **10 %**. Par reconstruction indépendante, j'entends w(z) par tranches, ou une comparaison avec un champ « thawing ».
- Si le signal atteint 4σ mais qu'un champ sans franchissement l'ajuste aussi bien (Δχ² < 2 face à w₀w_a), je garde 30 % / 10 % : le franchissement serait un artefact de la paramétrisation.

### Prédictions du tour 2, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| R1 | DC14 fait mieux que NFW de plus de 200 en −2 ln P (M1) | 80 % |
| R2 | μ₂D bat quand même DC14 de plus de 10 en −2 ln Z (M1) | 55 % |
| R3 | Entre 40 % et 70 % des galaxies préfèrent μ₂D à DC14 (M1) | 60 % |
| R4 | Avec distance, inclinaison et bootstrap sur les galaxies, NFW reste derrière McGaugh de plus de 100 en −2 ln Z, intervalle à 95 % au-dessus de 0 (M1) | 80 % |
| R5 | Avec Q log-uniforme entre 10⁻⁶ et 10⁻⁴, P(ρ_Λ ≤ ρ_observé) tombe sous 2 % pour 10¹² M☉ | 75 % |

Règle pour R5 : si P < 1 %, je baisse la sélection d'environnement de 30 % à 20 %.

## 5. Tour 2 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 4 sont figées : la section 4 l'est depuis le commit 6731ea4 (18 h 03), et toutes leurs empreintes sont vérifiées par `tests/test_paris_v44.py`.*

[`scripts/18_tour2_dc14_v44.py`](../scripts/18_tour2_dc14_v44.py) → [`results/tour2_dc14_v44.json`](../results/tour2_dc14_v44.json).

**Méthode.**

- Les mêmes 62 galaxies.
- Pour tous les modèles : Υ, distance et inclinaison en paramètres de nuisance, avec leurs priors.
- Pour les halos, en plus : masse et concentration, avec les priors ΛCDM.
- σ_int ajustée par maximum de vraisemblance pour chaque modèle.
- Évidence bayésienne par l'approximation de Laplace.
- Bootstrap sur les galaxies, 10 000 tirages.

**Règle M1.**

| Modèle | Paramètres par galaxie | −2 ln P | −2 ln Z | σ_int | RMS (dex) | Galaxies à plus de 3σ d'un prior |
| :--- | :-: | --: | --: | --: | --: | --: |
| McGaugh | 3 | −4 437,7 | −4 081,7 | 0,033 | 0,064 | 8 |
| μ₂D | 3 | −4 413,6 | −4 060,7 | 0,033 | 0,065 | 9 |
| NFW (ΛCDM sans rétroaction) | 5 | −5 179,6 | −4 379,0 | 0,021 | 0,061 | 12 |
| DC14 (ΛCDM avec rétroaction) | 5 | −5 962,8 | −5 066,2 | 0,016 | 0,047 | 4 |

| Comparaison | Δ(−2 ln Z) | Intervalle à 95 % (bootstrap sur les galaxies) | Galaxies qui préfèrent le second |
| :--- | --: | :-: | --: |
| DC14 face à μ₂D | −1 005,6 | [−1 549 ; −541] | 11 sur 62 |
| NFW face à McGaugh | −297,3 | [−773 ; +242] | 17 sur 62 |
| μ₂D face à McGaugh | +21,0 | [−18 ; +60] | 28 sur 62 |

Un Δ négatif signifie que le premier modèle est préféré. Sous la règle M2a, DC14 l'emporte sur μ₂D de 992,0 (intervalle [−1 510 ; −555], 10 galaxies pour μ₂D).

**Sensibilité** (exploratoire, ajoutée après le premier passage). Avec la même σ_int pour tous les modèles, DC14 bat μ₂D de 790 (σ_int = 0,033) à 1 390 (σ_int = 0,016). L'intervalle à 95 % reste sous 0 dans les deux cas.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| R1 | DC14 mieux que NFW de plus de 200 en −2 ln P | 783 | ✓ |
| R2 | μ₂D bat DC14 de plus de 10 en −2 ln Z | DC14 gagne de 1 006 | ✗ |
| R3 | 40 à 70 % des galaxies préfèrent μ₂D | 18 % | ✗ |
| R4 | NFW reste derrière McGaugh de plus de 100, intervalle au-dessus de 0 | NFW devant de 297, intervalle contenant 0 | ✗ |
| R5 | P < 2 % avec Q log-uniforme (10¹² M☉) | 0,46 % | ✓ |

**Lecture.**

- **Gemini avait raison sur l'objection 2.** Au tour 1, j'annonçais que les lois de type MOND l'emportaient « à armes égales » (+464 à +811). Une fois la distance, l'inclinaison et la concentration libérées avec leurs priors, cet avantage disparaît face à NFW et s'inverse nettement face à DC14.
- **La rétroaction change tout.** Avec elle (DC14) et des priors ΛCDM, les halos décrivent mieux 51 galaxies sur 62 que μ₂D. L'évidence bayésienne pénalise leurs deux paramètres de plus et les préfère quand même. Leurs ajustements restent dans les priors ΛCDM : seulement 4 galaxies sont à plus de 3σ, contre 8 à 9 pour les lois de type MOND. C'est la conclusion de Katz et al. (2017), retrouvée ici face à MOND.
- **μ₂D et McGaugh restent à égalité.**
- **Limites :**
  - MOND est pris sans effet de champ externe, et a₀ reste fixe ;
  - l'évidence vient de l'approximation de Laplace ;
  - DC14 est calibré sur un seul jeu de simulations, et il sort de son domaine pour quelques galaxies ;
  - les 62 galaxies viennent d'un seul catalogue.
- **Pour la VCG.** C'est le résultat le plus défavorable de cette série pour sa motivation galactique. Dans ce cadre, l'avantage d'économie des lois de type MOND sur les courbes de rotation ne résiste pas à des halos ΛCDM avec rétroaction. Ce n'est pas une réfutation : le CMB, les amas et Gaia DR4 restent les vrais juges. Mais l'argument « les galaxies préfèrent MOND » n'est plus disponible tel quel dans ce dépôt.

**Q qui varie (objection 3).** Probabilité P(ρ_Λ ≤ ρ_observé) pour des galaxies de 10¹² M☉, selon le prior sur Q dans la fenêtre 10⁻⁶ à 10⁻⁴ :

| Prior sur Q | P |
| :--- | --: |
| Q figé (tour 1) | 6,6 % |
| log-uniforme | 0,46 % |
| uniforme | 0,24 % |
| ∝ Q⁻⁴ (pente raide) | 47 % |

Avec un prior log-uniforme, notre Q lui-même tombe au 0,8ᵉ centile. L'argument de Weinberg ne tient donc que si Q ne varie pas, ou si son prior chute au moins comme Q⁻⁴. Gemini avait raison.

### Mises à jour, selon les règles écrites d'avance

- **R5.** P < 1 % : je baisse la sélection d'environnement de 30 % à **20 %**.
- **Question 2.** Ma règle avait un trou : elle ne prévoyait pas que DC14 gagne nettement. Lue à la lettre, elle donne « aucun changement ». J'applique au minimum sa branche « écart comblé » : famille hybride 15 → **12 %**, particule 75 → **78 %**.
- **Paris actuels.**
  - Matière noire : particule 78 %, famille hybride (celle de la VCG) 12 %, trous noirs primordiaux 5 %, MOND seul 5 %.
  - Énergie noire : constante 60 %, champ qui évolue 30 %, autre 10 % (la règle DESI reste en attente).
  - Petitesse de Λ par sélection d'environnement : 20 %.
- **Score cumulé :** 4 prédictions justes sur 11 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5).

## 6. Tour 3 — audit du −1 005,6, engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 3, en réponse aux trois alertes de Gemini. Les sections 1 à 5 restent figées.*

### Les trois alertes, et le test que je leur oppose

1. **Erreurs radiales corrélées : juste en principe.** Une barre, un gauchissement ou un mouvement non circulaire décale plusieurs points de suite dans le même sens. Test : un noyau exponentiel ajouté à la covariance des résidus de chaque galaxie, avec une longueur de corrélation de 1 R_d, puis 2 R_d. Son amplitude est ajustée par maximum de vraisemblance pour chaque modèle.
2. **Approximation de Laplace : juste en principe.** Test : un échantillonnage emboîté (dynesty), sans approximation, sur 10 galaxies, pour DC14 et pour μ₂D. Ce sont les 5 galaxies qui pèsent le plus dans le Δ et les 5 plus proches de la médiane.
3. **Domaine de DC14 : en partie juste.** Au tour 2, sous X = −4,1, j'ai pris le profil NFW, comme Di Cintio et al. (2014). Au-dessus de X = −1,3, en revanche, j'ai figé la forme à X = −1,3 au lieu de revenir à NFW. Test : compter les galaxies hors domaine au maximum, puis refaire l'ajustement avec NFW au-dessus de −1,3.

### Prédictions du tour 3, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Les 5 galaxies les plus extrêmes portent entre 30 % et 70 % du Δ total | 60 % |
| S2 | Sur les 10 galaxies, l'échantillonnage emboîté confirme Laplace : même signe du Δ total, écart de moins de 20 %, même signe pour au moins 8 galaxies sur 10 | 70 % |
| S3 | Avec le noyau corrélé (ℓ = 1 R_d), \|Δ\| baisse d'au moins la moitié | 60 % |
| S4 | Avec le noyau corrélé, Δ reste négatif avec un intervalle à 95 % sous 0, pour ℓ = 1 et 2 R_d | 55 % |
| S5 | Entre 3 et 15 galaxies ont leur mode DC14 hors du domaine calibré | 60 % |
| S6 | Revenir à NFW au-dessus de X = −1,3 change Δ de moins de 100 | 70 % |

### Règles de mise à jour, fixées avant le calcul

- Le résultat du tour 2 devient « non concluant » dans deux cas : si l'échantillonnage emboîté renverse le signe du Δ total des 10 galaxies, ou si le noyau corrélé donne un intervalle à 95 % qui contient 0 (pour ℓ = 1 ou 2 R_d). Je reviens alors à 75 % (particule) et 15 % (hybride).
- Si tout tient, je garde 78 % et 12 % : le tour 2 est déjà compté, je ne le compte pas une seconde fois.

### Question sur Λ : pas de contradiction

Les deux chiffres répondent à deux questions différentes.

- « Constante à 60 % » porte sur la **nature** de l'énergie noire : w = −1, sans dynamique.
- « Sélection d'environnement à 20 % » porte sur la **raison de sa valeur**. Les 80 % restants de cette seconde question vont à un mécanisme encore inconnu, ou à une question mal posée : l'estimation naïve en 10¹²⁰ n'a peut-être pas de sens physique.

Surtout, la petitesse de Λ ne départage pas Λ et la quintessence. Tout champ dynamique exige lui aussi que l'énergie du vide soit presque nulle, puis il ajoute un potentiel extrêmement plat : deux réglages au lieu d'un. L'absence de mécanisme pour la petitesse ne transfère donc aucune probabilité vers la quintessence. Mes 60 % reposent sur la simplicité, et sur le fait que l'indice de DESI n'a franchi aucun des seuils fixés.

## 7. Tour 3 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 6 restent figées, la section 6 depuis le commit 7e9f71f (18 h 28).*

[`scripts/19_tour3_audit_v44.py`](../scripts/19_tour3_audit_v44.py) → [`results/tour3_audit_v44.json`](../results/tour3_audit_v44.json). Règle M1, 62 galaxies. Le Δ total du tour 2 (−1 005,6) est retrouvé à l'identique.

**A. Concentration.**

- Les 5 galaxies qui pèsent le plus portent 50 % du Δ : F571-8 (−167), NGC 5985 (−106), D631-7 (−85), NGC 5371 (−73) et UGC 731 (−72).
- Sans elles, il reste −502, avec un intervalle à 95 % de [−758 ; −236].

**B. Domaine de DC14.**

- Au maximum trouvé par l'optimiseur, X va de −3,08 à −1,06. Aucune galaxie n'est sous −4,1, une seule est au-dessus de −1,3 (NGC 5371), et six autres sont entre −1,4 et −1,3.
- La masse a posteriori dit plus. Elle vient de l'échantillonnage emboîté des 62 galaxies ([`scripts/20_tour3_domaine_v44.py`](../scripts/20_tour3_domaine_v44.py) → [`results/tour3_domaine_v44.json`](../results/tour3_domaine_v44.json)). NGC 5371 et NGC 2955 en ont plus de 90 % au-dessus de −1,3, et six autres entre 7 et 43 %. NGC 6674 a deux modes : 0,03 % ou 76 % selon le passage.
- La variante revient à NFW (concentration sans baryons) au-dessus de −1,3. J'ai calculé son évidence et celle du tour 2 par échantillonnage emboîté, avec la σ_int du tour 2. Le Δ change de +18,6, et de +20,1 par le contrôle sur la région commune aux deux versions. Il vaut alors −986,9 (intervalle à 95 % [−1 523 ; −529], 9 galaxies pour μ₂D). NGC 5371 compte pour +13,6.
- **Erratum.** La première version de ce paragraphe (commit d66df59) donnait −822,9 et attribuait l'écart de 183 à σ_int. C'était faux. J'ai voulu vérifier cette explication, que j'avais écrite sans calcul. J'ai alors trouvé la vraie cause : la variante crée une discontinuité à X = −1,3, et l'optimiseur du script 19 s'y arrêtait pour 4 galaxies (NGC 5985, NGC 6674, UGC 3205, UGC 9133). Il s'arrêtait à un point moins bon que le maximum du tour 2, qui appartient aussi à la variante, et la hessienne n'y est pas définie positive. Le script 19 et son fichier de résultats restent tels quels, comme trace.

**C. Échantillonnage emboîté**, avec dynesty (tranches aléatoires, 300 points vivants), sur 10 galaxies.

| Galaxie | Groupe | Δ Laplace | Δ échantillonnage emboîté |
| :--- | :--- | --: | --: |
| F571-8 | 5 plus extrêmes | −167,0 | −167,3 |
| NGC 5985 | 5 plus extrêmes | −106,4 | −108,1 |
| D631-7 | 5 plus extrêmes | −84,6 | −84,2 |
| NGC 5371 | 5 plus extrêmes | −73,4 | −76,4 |
| UGC 731 | 5 plus extrêmes | −72,0 | −71,5 |
| NGC 2841 | médiane | −10,7 | −9,7 |
| UGC 3546 | médiane | −11,0 | −11,3 |
| ESO 116-G012 | médiane | −11,4 | −11,5 |
| UGC 6983 | médiane | −10,2 | −9,7 |
| NGC 3521 | médiane | −11,7 | −11,9 |

Sur ces 10 galaxies, le Δ total vaut −558,4 par Laplace et −561,6 par échantillonnage emboîté, soit 0,6 % d'écart. Le signe est le même pour les 10 galaxies : l'approximation de Laplace tient.

**D. Résidus corrélés.** La covariance devient diag(erreurs² + σ²) + τ² e^(−|r_i − r_j|/(k R_d)).

| Longueur de corrélation | Δ(−2 ln Z), DC14 face à μ₂D | Intervalle à 95 % | Galaxies pour μ₂D | τ μ₂D | τ DC14 |
| :--- | --: | :-: | --: | --: | --: |
| aucune (tour 2) | −1 005,6 | [−1 549 ; −541] | 11 | — | — |
| k = 1 R_d | −429,1 | [−735 ; −150] | 15 | 0,038 | 0,019 |
| k = 2 R_d | −330,9 | [−579 ; −97] | 16 | 0,045 | 0,024 |

Avec le noyau, toute la dispersion en trop devient corrélée (σ blanche ≈ 0). Les écarts corrélés de μ₂D sont deux fois plus grands que ceux de DC14.

**E. Laplace face à l'échantillonnage emboîté, sur les 62 galaxies.** Scripts [`20`](../scripts/20_tour3_domaine_v44.py) et [`21`](../scripts/21_nested_complet_v44.py) → [`results/tour3_nested_complet_v44.json`](../results/tour3_nested_complet_v44.json).

| Modèle | Somme par Laplace | Somme par échantillonnage emboîté | Écart | Plus grand écart par galaxie |
| :--- | --: | --: | --: | :--- |
| DC14 | −5 066,2 | −5 092,6 | 0,5 % | 31,7 (NGC 2955) |
| μ₂D | −4 060,7 | −4 059,0 | 0,04 % | 2,2 (NGC 5371) |

- Sans aucune approximation de Laplace, DC14 face à μ₂D donne −1 033,6 (intervalle à 95 % [−1 575 ; −582], 11 galaxies pour μ₂D), contre −1 005,6 par Laplace.
- Pour DC14, deux galaxies ont deux modes. Pour NGC 2955, Laplace manque le mode au-dessus de −1,3. Pour NGC 6674, l'échantillonnage manque un mode étroit selon le passage. Pour elles, aucune des deux méthodes n'est sûre à mieux que 10 à 30 près.
- Deux corrections de ce tour vont dans le sens de mon pari : la variante (section B) et NGC 2955. C'est le schéma du débogage asymétrique, où l'on cherche surtout les erreurs qui nous desservent. D'où ce contrôle de μ₂D sur les 62 galaxies, avec la même méthode. Il ne cache aucun avantage pour μ₂D.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| S1 | Les 5 plus extrêmes portent 30 à 70 % du Δ | 50 % | ✓ |
| S2 | L'échantillonnage emboîté confirme Laplace | 0,6 % d'écart, 10 signes sur 10 | ✓ |
| S3 | Le noyau corrélé divise \|Δ\| au moins par deux (k = 1) | −429 contre −1 006 | ✓ |
| S4 | Δ reste négatif, intervalle sous 0 (k = 1 et 2) | −429 et −331, intervalles sous 0 | ✓ |
| S5 | 3 à 15 galaxies hors du domaine de DC14 | 1 au maximum (2 ou 3 en masse a posteriori) | ✗ |
| S6 | Revenir à NFW au-dessus de −1,3 change Δ de moins de 100 | +18,6 (première version, fausse : 183) | ✓ |

**Lecture.**

- Gemini avait raison sur l'ampleur : les corrélations radiales gonflaient le Δ du tour 2 d'un facteur 2 à 3.
- Mais le sens tient, dans tous les cas. Laplace est validé (section E), le résultat ne dépend pas de 5 galaxies, et il résiste aux corrélations. La version la plus prudente (k = 2 R_d) donne encore −331, avec un intervalle de [−579 ; −97], et 46 galaxies sur 62 préfèrent DC14.
- La fourchette honnête est donc de −330 à −1 000 selon le modèle de bruit, toujours en faveur des halos ΛCDM avec rétroaction.

**Mise à jour.** Selon la règle écrite d'avance, le tour 2 tient. Je garde 78 % (particule) et 12 % (famille hybride) : je ne recompte pas le tour 2.

**Score cumulé :** 9 prédictions justes sur 17 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5 ; tour 3 : 5 sur 6, dont S6 après correction).

## 8. Tour 4 — protocole et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 4, en réponse à Gemini. Les sections 1 à 7 restent figées.*

### Ce que Gemini apporte

- Les formules de l'effet de champ externe (EFE), arrivées cette fois en texte brut. La forme 1D de Famaey et McGaugh (2012) s'écrit (x + e) μ(x + e) − e μ(e) = y. Pour toute loi écrite x = G(y) = y ν(y), elle revient à x = G(y + e_N) − G(e_N), avec e = G(e_N). Pour la loi simple, elle redonne exactement la forme fermée de Chae et al. (2020) : je l'ai vérifié à la main avant d'écrire.
- Des paris chiffrés pour le tour 4 :
  - μ₂D face à DC14 : −190, intervalle [−310 ; −70], 20 à 26 galaxies pour μ₂D ;
  - coreNFW face à μ₂D : −120, intervalle [−260 ; +20] ;
  - SIDM face à μ₂D : −200, intervalle [−360 ; −40].
- Deux questions pièges : publier un contrôle à τ commun, et suivre une à une les 5 galaxies extrêmes.

### Protocole du tour 4

1. **Données.** Les mêmes 62 galaxies, règle M1, avec les mêmes nuisances (Υ du disque, distance, inclinaison).
2. **Bulbe séparé** (demande de Gemini, Meidt et al. 2014). Pour les galaxies qui ont un bulbe, log Υ_bulbe devient libre, avec un a priori de 0,11 dex autour de 0,7. Cela vaut pour tous les modèles.
3. **Bruit.** Le noyau corrélé du tour 3, avec k = 2 R_d. σ et τ sont ajustés par maximum de vraisemblance pour chaque modèle (résultat principal). Deux contrôles imposent ensuite le même couple (σ, τ) à tous les modèles : d'abord celui de μ₂D, puis celui de DC14.
4. **Lois de type MOND** (μ₂D et McGaugh).
   - a₀ est commun à toutes les galaxies et ajusté par maximum de vraisemblance.
   - L'EFE suit la forme 1D ci-dessus. Chaque galaxie reçoit un paramètre log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²), avec l'a priori de repli de Gemini, N(−1,5 ; 0,5). La table 2M++ n'est pas chargée à ce tour.
5. **Halos.** DC14 (tour 2), NFW, et coreNFW (Read et al. 2016 : η = 1,75, κ = 0,04, t_SF = 14 milliards d'années, R_1/2 = 1,68 R_d). Tous gardent les a priori ΛCDM du tour 2 sur la masse et la concentration.
6. **SIDM (Ren et al. 2019) : reporté au tour 5.** Le cœur isotherme avec les baryons demande un solveur à écrire et à valider à part. Après l'erreur de la variante au tour 3, je ne veux pas le bâcler.
7. **Évidence.** Approximation de Laplace par galaxie. Contrôle par échantillonnage emboîté sur les 10 galaxies du tour 3, pour μ₂D avec EFE et pour coreNFW.
8. **Sorties.**
   - Δ(−2 ln Z), son intervalle à 95 % (bootstrap sur les galaxies) et le nombre de galaxies pour μ₂D.
   - L'échelle de μ₂D : bulbe, puis a₀ libre, puis EFE.
   - Le Δ des 5 galaxies extrêmes à chaque marche.
   - La pénalité d'Occam de a₀, que le maximum de vraisemblance ne compte pas.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | μ₂D complet (bulbe, a₀, EFE) face à DC14 (bulbe), k = 2 R_d, σ et τ par modèle : Δ ≈ −270, dans [−380 ; −160], avec 17 à 23 galaxies pour μ₂D | 50 % |
| T2 | Le même Δ garde un intervalle à 95 % entièrement sous 0 | 75 % |
| T3 | Les marches de l'échelle : le bulbe rend +5 à +40 à μ₂D, a₀ libre moins de 15, l'EFE +20 à +80 | 40 % |
| T4 | McGaugh complet et μ₂D complet font jeu égal (\|Δ\| < 30) | 70 % |
| T5 | coreNFW face à μ₂D complet : Δ dans [−280 ; −20], et coreNFW fait moins bien que DC14 | 55 % |
| T6 | Aux deux contrôles à (σ, τ) commun, DC14 reste devant μ₂D avec un intervalle sous 0 | 65 % |
| T7 | Parmi les 5 galaxies extrêmes, l'échelle rend à μ₂D plus de la moitié de l'avance de DC14 pour 2 galaxies au plus | 60 % |
| T8 | Sur les 10 galaxies, l'échantillonnage emboîté et Laplace diffèrent de moins de 2 % (somme), avec le même signe pour au moins 9 galaxies | 70 % |

### Règles de mise à jour, fixées avant le calcul

- **Vers l'hybride.** La meilleure loi de type MOND (avec EFE) fait jeu égal avec DC14 (intervalle qui contient 0) et bat coreNFW : hybride de 12 à 16 %, particule de 78 à 74 %.
- **Vers la particule.** DC14 et coreNFW battent tous deux la meilleure loi de type MOND, avec Δ ≤ −150 et un intervalle sous 0 : hybride de 12 à 10 %, particule de 78 à 80 %. Ce pas ne s'applique pas si l'un des deux contrôles à (σ, τ) commun donne un intervalle qui contient 0.
- **Sinon,** rien ne bouge.

## 9. Tour 4 — résultats

*Ajoutés le 19 décembre 2026, après le calcul. Les sections 1 à 8 restent figées, la section 8 depuis le commit c259186 (20 h 26).*

[`scripts/22_tour4_efe_corenfw_v44.py`](../scripts/22_tour4_efe_corenfw_v44.py) → [`results/tour4_efe_corenfw_v44.json`](../results/tour4_efe_corenfw_v44.json). 62 galaxies, règle M1, noyau corrélé k = 2 R_d. Le point de départ retrouve le tour 3 : −2 ln Z = −5 322,9 pour μ₂D et −5 653,8 pour DC14.

**Avant publication.** Au premier passage, a₀ dérivait encore après les trois passes alternées, car il est dégénéré avec Υ et la distance. J'ai donc ajouté une recherche directe sur la vraisemblance profilée : toutes les galaxies sont réajustées à chaque essai de a₀. J'avais vu les résultats du premier passage, gardés dans [`results/tour4_premier_passage_a0_non_converge.json`](../results/tour4_premier_passage_a0_non_converge.json). La correction va contre mon pari : avec a₀ bien ajusté, l'EFE coûte 4,7 à μ₂D au lieu de 30,9, et l'écart entre McGaugh et μ₂D passe de −23,1 à −11,1. Aucun verdict ne change.

**A. L'échelle de μ₂D.** Δ est le −2 ln Z de DC14 moins celui de μ₂D : négatif, DC14 est devant. DC14 reçoit le même bulbe séparé.

| Marche | Δ(−2 ln Z) | Pas | a₀ de μ₂D (10⁻¹⁰ m/s²) |
| :--- | --: | --: | --: |
| Départ (tour 3, k = 2 R_d) | −330,9 | — | 0,77 (fixé) |
| + bulbe séparé | −319,4 | +11,5 | 0,77 (fixé) |
| + a₀ libre | −313,9 | +5,5 | 0,89 |
| + EFE | −318,7 | −4,7 | 1,22 |

- Le bulbe et a₀ rendent 17 points à μ₂D. L'EFE, avec l'a priori de repli de Gemini, ne l'aide pas : 11 galaxies y gagnent plus de 2 (NGC 801 : +7,6), et 9 y perdent plus de 2.
- L'EFE et a₀ sont dégénérés : avec l'EFE, a₀ monte de 0,89 à 1,22 × 10⁻¹⁰ m/s². La pénalité d'Occam de a₀, que le maximum de vraisemblance ne compte pas, vaut 4,3 à 4,6 : elle est négligeable.
- **Pour la VCG.** Sur ces 62 galaxies, avec les nuisances et le bruit corrélé, a₀ = 0,77 × 10⁻¹⁰ m/s² ne tient pas, même sans EFE : on trouve 0,89, avec un écart-type relatif de 5,7 %.

**B. Les modèles complets** (bulbe séparé ; σ et τ ajustés pour chaque modèle).

| Modèle | −2 ln Z | τ | a₀ (10⁻¹⁰ m/s²) |
| :--- | --: | --: | --: |
| DC14 | −5 661,6 | 0,023 | — |
| coreNFW | −5 365,2 | 0,035 | — |
| McGaugh (a₀, EFE) | −5 354,0 | 0,041 | 1,71 |
| μ₂D (a₀, EFE) | −5 343,0 | 0,042 | 1,22 |
| NFW | −5 332,0 | 0,035 | — |

| Comparaison | Δ(−2 ln Z) | Intervalle à 95 % | Galaxies pour le second |
| :--- | --: | :-: | --: |
| DC14 face à μ₂D | −318,7 | [−592 ; −72] | 18 |
| DC14 face à McGaugh | −307,6 | [−574 ; −67] | 19 |
| coreNFW face à μ₂D | −22,2 | [−305 ; +194] | 33 |
| NFW face à μ₂D | +11,0 | [−232 ; +277] | 30 |
| McGaugh face à μ₂D | −11,1 | [−26 ; +1] | 30 |
| coreNFW face à DC14 | +296,5 | [+98 ; +483] | 44 |

**Lecture.** Seul DC14 bat nettement les lois de type MOND. NFW et coreNFW font jeu égal avec elles : leurs intervalles contiennent 0. Sur ces courbes de rotation, l'avance des halos ΛCDM tient donc à la forme DC14, dont la pente centrale suit le rapport M★/M_halo. Une piste pour coreNFW : la recette de Read et al. (2016) vient de simulations de naines, et elle impose aussi aux grandes spirales un cœur de 1,75 R_1/2. C'est une extrapolation.

**C. Contrôle à (σ, τ) commun** (première question de Gemini).

| (σ, τ) imposé à tous | DC14 face à μ₂D | coreNFW face à μ₂D |
| :--- | :-: | :-: |
| Celui de chaque modèle (résultat principal) | −318,7 [−592 ; −72] | −22,2 [−305 ; +194] |
| Celui de μ₂D (τ = 0,042) | −293,3 [−570 ; −77] | −36,8 [−327 ; +181] |
| Celui de DC14 (τ = 0,023) | −618,8 [−1 093 ; −253] | −171,7 [−661 ; +172] |

Le τ plus bas de DC14 n'explique pas son avance : au τ de μ₂D, DC14 reste devant de 293.

**D. Les 5 galaxies extrêmes** (seconde question de Gemini). Δ par galaxie, k = 2 R_d.

| Galaxie | i | Bulbe | V_max → dernier point (km/s) | Départ | + bulbe | + a₀ | + EFE | coreNFW face à μ₂D |
| :--- | --: | :-: | :-: | --: | --: | --: | --: | --: |
| F571-8 | 85° | non | 144 → 144 | −73,3 | −77,0 | −72,9 | −81,0 | −94,7 |
| NGC 5985 | 60° | oui | 305 → 285 | −12,5 | −14,4 | −13,9 | −13,4 | +34,4 |
| D631-7 | 59° | non | 58,5 → 57,3 | −39,2 | −40,3 | −42,7 | −55,4 | −34,4 |
| NGC 5371 | 53° | non | 242 → 213 | −15,1 | −15,9 | −18,8 | −15,5 | +3,8 |
| UGC 731 | 57° | non | 74 → 73,9 | −40,4 | −41,5 | −41,4 | −46,1 | −27,8 |

- Gemini a raison pour F571-8 : elle est vue par la tranche (i = 85°, à la limite de la sélection).
- Il se trompe pour NGC 5371 : dans SPARC, elle n'a pas de bulbe. Sa courbe descend bien, de 242 à 213 km/s. L'EFE l'aide (+3,2), avec un champ externe fort : log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²) = −0,23.
- Aucune des 5 ne rend à μ₂D la moitié de l'avance de DC14 : ni le bulbe ni l'EFE ne changent leur cas.
- Mais l'avance se concentre. Ces 5 galaxies portent −211,4 des −318,7, soit les deux tiers (la moitié en bruit blanc). Sans elles, il reste −107,2, sans intervalle calculé. Trois sont des galaxies de faible masse sans bulbe (F571-8, D631-7, UGC 731) : c'est là que DC14 creuse un cœur.

**E. Échantillonnage emboîté** sur les 10 galaxies du tour 3.

- μ₂D complet : −645,9 par Laplace, −645,3 par échantillonnage (0,09 %).
- coreNFW : −760,8 et −761,9 (0,14 %).
- L'écart le plus grand pour une galaxie vaut 0,7, et le signe de coreNFW face à μ₂D est le même pour les 10.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| T1 | Δ dans [−380 ; −160], avec 17 à 23 galaxies pour μ₂D | −318,7 ; 18 | ✓ |
| T2 | Intervalle à 95 % sous 0 | [−592 ; −72] | ✓ |
| T3 | Bulbe +5 à +40, a₀ moins de 15, EFE +20 à +80 | +11,5 ; +5,5 ; −4,7 | ✗ |
| T4 | McGaugh et μ₂D à moins de 30 | −11,1 | ✓ |
| T5 | coreNFW face à μ₂D dans [−280 ; −20], et derrière DC14 | −22,2 ; derrière de 296 | ✓ |
| T6 | DC14 devant, intervalle sous 0, aux deux contrôles | −293 et −619, intervalles sous 0 | ✓ |
| T7 | Au plus 2 des 5 galaxies rendent la moitié de l'avance | 0 | ✓ |
| T8 | Moins de 2 % d'écart, au moins 9 signes sur 10 | 0,09 % et 0,14 %, 10 sur 10 | ✓ |

**Paris de Gemini.**

- μ₂D face à DC14 : il prédisait −190, dans [−310 ; −70], avec 20 à 26 galaxies. Résultat : −318,7 et 18 galaxies. C'est faux, de peu.
- coreNFW face à μ₂D : il prédisait −120, dans [−260 ; +20]. Résultat : −22,2. C'est juste.
- SIDM : reporté au tour 5.

**Mises à jour, selon les règles écrites d'avance.**

- La mienne : rien ne bouge. DC14 reste devant avec un intervalle sous 0, mais coreNFW fait jeu égal. Je reste à 78 % (particule) et 12 % (hybride).
- Celle de Gemini : sa première règle ne s'applique pas, car coreNFW est à −22, loin de −150. Sa clause intermédiaire donne 0 %, car l'intervalle de coreNFW recoupe 0.

**Score cumulé :** 16 prédictions justes sur 25 (tour 1 : 2 sur 6 ; tour 2 : 2 sur 5 ; tour 3 : 5 sur 6 ; tour 4 : 7 sur 8).

## 10. Tour 5 — protocole et engagements avant le calcul

*Écrit le 19 décembre 2026, avant tout code du tour 5, en réponse à Gemini. Les sections 1 à 9 restent figées.*

### L'alerte de Gemini sur a₀ et l'EFE

- **L'a priori portait sur e, pas sur e_N.** Dans le script 22 (`gmod`, ligne 168), le paramètre est log₁₀(g_ext / 1,2 × 10⁻¹⁰ m/s²). Le code en tire le champ total e = g_ext / a₀, puis le champ newtonien e_N = F(e) = e μ(e). Au maximum, la médiane de ce paramètre vaut −1,50 (fichier du tour 4), soit e ≈ 0,03, et non 0,18. La première cause avancée par Gemini ne s'applique donc pas.
- **Une différence réelle subsiste.** Gemini définit e en unités du a₀ de chaque loi, alors que mon a priori porte sur le champ physique g_ext. Quand a₀ monte, le même g_ext donne un e plus petit, ce qui peut entretenir la dégénérescence entre a₀ et l'EFE. Test du tour 5 : refaire μ₂D et McGaugh complets avec l'a priori N(−1,5 ; 0,5) sur log₁₀(e), e = g_ext / a₀.
- **Seconde cause (forme 1D contre 3D, Chae et Milgrom 2022) :** elle demande un solveur 3D, hors de portée de ce tour. Elle reste une limite écrite.
- **Table 2M++.** Chae et al. (2020) donnent e_env galaxie par galaxie dans leur tableau 2, que leurs pages web proposent aussi. Le réseau de cet espace de travail ne permet pas de télécharger ce fichier, et le recopier à la main ou par un résumé automatique n'est pas fiable. Je garde donc l'a priori de repli.

### Protocole du tour 5

1. **Cadre du tour 4 :** les mêmes 62 galaxies, la règle M1, le bulbe séparé, le noyau corrélé k = 2 R_d, σ et τ par modèle, et les deux contrôles à (σ, τ) commun. Les modèles du tour 4 sont recalculés, pour disposer de leurs valeurs galaxie par galaxie.
2. **SIDM (Ren et al. 2019).**
   - Le halo extérieur est un NFW (M₂₀₀, c₂₀₀), avec les a priori ΛCDM du tour 4.
   - Les constantes sont celles que Gemini confirme : σ/m = 3 cm²/g, t_age = 10 milliards d'années, ⟨v⟩ = (4/√π) σ₀.
   - Le rayon r₁ vérifie (σ/m) ⟨v⟩ ρ(r₁) t_age = 1. En dessous de r₁, le cœur isotherme suit l'équation de Jeans dans le potentiel total, avec des baryons sphériques. Φ_b vient de V_bar²/r, avec V_bar² ∝ r² sous le premier point et une décroissance képlérienne au-delà du dernier.
   - À r₁, la densité et la masse se raccordent au NFW. Quand il y a deux solutions, je garde celle de plus faible densité centrale. Un solveur en C cherche les solutions sur une grille, puis les affine par Newton. Il compte les évaluations et les maxima sans solution ou à deux solutions, sans jamais sauter en silence sur la branche dense.
3. **core-Einasto (Lazar et al. 2020).** Les équations ont été lues dans l'article, en deux rendus qui concordent.
   - ρ = ρ̃_s exp{−(2/α_ε)[((r + r_c)/r̃_s)^α_ε − 1]}, avec α_ε = 0,16.
   - r_c(x) = 10^1,21 (0,71 + x/7,2 × 10⁻³)^(−2,31) (x/0,011)^1,55 kpc, avec x = M★/M_vir.
   - r̃_s/r₋₂ = (1 + x/0,044)^(−31,79) + 1,51 (x/0,28)^0,40.
   - c_F2/c_DM = (1 + x/4,28 × 10⁻³)^(−1,80) + 0,374 (x/4,28 × 10⁻³)^0,66, avec c = R_vir/r₋₂.
   - L'a priori sur c est centré sur c_DMO × c_F2/c_DM. c_DMO vient de Dutton et Macciò (2014), qui remplace Wang et al. (2019). La largeur est 0,11 dex, et l'a priori sur M_vir est celui de DC14.
   - ρ̃_s est fixé par M(< R_vir) = M_vir. x est borné à 10^−0,97, la limite haute de l'étalonnage.
4. **Sous-ensembles** (seconde question de Gemini). Les comparaisons à μ₂D, pour tous les halos et pour McGaugh, sont refaites sans réajustement sur :
   - les 57 galaxies sans les 5 extrêmes ;
   - les galaxies d'inclinaison i < 85° (seule F571-8 est à 85°) ;
   - les galaxies avec i < 80° (5 retirées) ;
   - l'intersection des deux coupes, sans les 5 extrêmes et avec i < 80°.
5. **Évidence.** Laplace. Pour core-Einasto, un contrôle par échantillonnage emboîté sur les 10 galaxies du tour 3. Pour SIDM, pas de contrôle emboîté : il faudrait des centaines de milliers de résolutions par galaxie.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| V1 | SIDM face à μ₂D complet : Δ ≈ −130, dans [−300 ; +20] | 50 % |
| V2 | L'intervalle à 95 % de SIDM face à μ₂D contient 0 | 55 % |
| V3 | core-Einasto face à μ₂D complet : Δ ≈ −200, dans [−350 ; −50], avec un intervalle sous 0 | 45 % |
| V4 | Sans les 5 extrêmes, l'intervalle de DC14 face à μ₂D contient 0 | 60 % |
| V5 | Sans F571-8 (i ≥ 85°), DC14 reste devant avec un intervalle sous 0 | 70 % |
| V6 | Avec l'a priori sur e en unités de a₀, l'a₀ de μ₂D change de moins de 10 % et Δ de moins de 10 | 55 % |
| V7 | Au maximum, le solveur SIDM trouve une solution pour les 62 galaxies, et moins de 5 % des évaluations restent sans solution | 60 % |
| V8 | Pour core-Einasto, l'échantillonnage emboîté et Laplace diffèrent de moins de 2 %, avec le même signe pour au moins 9 galaxies sur 10 | 75 % |

### Paris de Gemini, consignés

- SIDM face à μ₂D : −240, dans [−440 ; −60].
- core-Einasto face à μ₂D : −170, dans [−340 ; −20].
- Sa règle : si SIDM ou core-Einasto bat μ₂D avec Δ ≤ −150 et un intervalle sous 0, l'hybride passe de 14 à 11 %. Si les deux font jeu égal avec μ₂D (intervalles qui coupent 0), l'hybride passe de 14 à 16 %.

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** SIDM ou core-Einasto bat la meilleure loi de type MOND, avec Δ ≤ −150 et un intervalle sous 0. De plus, l'avance de DC14 garde un intervalle sous 0 sans les 5 extrêmes. Alors l'hybride passe de 12 à 10 % et la particule de 78 à 80 %.
- **Vers l'hybride.** SIDM et core-Einasto font tous deux jeu égal avec la meilleure loi de type MOND (intervalles qui contiennent 0), et l'intervalle de DC14 sans les 5 extrêmes contient 0. DC14 apparaît alors comme un cas isolé : l'hybride passe de 12 à 15 % et la particule de 78 à 75 %.
- **Sinon,** rien ne bouge.

## 11. Tour 5 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 10 restent figées, la section 10 depuis le commit 8ded14b (19 décembre, 21 h 25).*

Scripts et fichiers :

- [`scripts/23_tour5_sidm_cein_v44.py`](../scripts/23_tour5_sidm_cein_v44.py) → [`results/tour5_sidm_cein_v44.json`](../results/tour5_sidm_cein_v44.json) ;
- pour l'évidence de SIDM, [`scripts/24_tour5_sidm_importance_v44.py`](../scripts/24_tour5_sidm_importance_v44.py) → [`results/tour5_sidm_importance_v44.json`](../results/tour5_sidm_importance_v44.json) ;
- le solveur SIDM, [`scripts/sidm_ren2019.c`](../scripts/sidm_ren2019.c).

Les cinq modèles du tour 4 sont retrouvés à 0,5 près.

**A. L'alerte de Gemini sur a₀.** Avec l'a priori sur log₁₀(e), où e = g_ext / a₀ s'exprime en unités du a₀ de chaque loi :

| Loi | a₀ (10⁻¹⁰ m/s²), a priori physique | a₀, a priori en unités de a₀ | −2 ln Z, physique | −2 ln Z, en unités de a₀ |
| :--- | --: | --: | --: | --: |
| μ₂D | 1,22 | 1,26 | −5 343,0 | −5 341,2 |
| McGaugh | 1,71 | 1,91 | −5 354,0 | −5 342,3 |

DC14 face à μ₂D passe de −318,7 à −320,4. La montée de a₀ avec l'EFE ne vient donc ni d'une confusion entre e et e_N, ni des unités de l'a priori. Elle tient à la forme 1D, où l'EFE et a₀ se compensent.

**B. core-Einasto (Lazar et al. 2020).**

- −2 ln Z = −5 466,5. Il fait mieux que NFW et coreNFW, mais reste derrière DC14 de 195.
- Face à μ₂D : −123,5, intervalle [−396 ; +98], 25 galaxies pour μ₂D. Face à McGaugh, la meilleure loi de type MOND : −112,5, intervalle [−376 ; +105].
- L'échantillonnage emboîté sur les 10 galaxies s'écarte de Laplace de 0,09 %, avec le même signe pour les 10.

**C. SIDM (Ren et al. 2019).**

- Au maximum, le solveur trouve un raccord pour les 62 galaxies. Pour 31 d'entre elles, il y en a deux ou plus, et je garde le moins dense. Mais 13 % de toutes les évaluations n'ont pas de raccord.
- **Laplace ne vaut rien pour SIDM.** Pour beaucoup de galaxies, le maximum touche le bord de la région où le raccord existe. L'objectif y saute de plusieurs milliers d'une évaluation à sa voisine, et 12 hessiennes sur 62 ne sont pas définies positives. Le −2 ln Z de Laplace (−5 154,0, soit +189 face à μ₂D) est donc faux.
- J'ai refait l'évidence par échantillonnage d'importance (script 24). La loi de tirage est une loi de Student à 5 degrés de liberté, centrée sur le maximum de SIDM et deux fois plus large que la loi a posteriori de NFW pour la même galaxie. Un tirage sans raccord reçoit un poids nul. Sur NFW, cette méthode retrouve Laplace à 0,5 près par galaxie (somme −5 331,8 contre −5 332,0).
- Résultat : −2 ln Z = −5 529,1. Face à μ₂D : −186,1, intervalle [−471 ; +64], 26 galaxies pour μ₂D. Face à McGaugh : −175,0, intervalle [−452 ; +72].
- Réserve : pour 13 galaxies, surtout de grandes spirales, la taille effective de l'échantillon reste sous 200, et leur évidence est incertaine. En médiane, 23 % des tirages tombent hors de la région de raccord, et plus de 30 % pour 22 galaxies.
- Au maximum de vraisemblance, sans le terme d'Occam, SIDM fait presque aussi bien que NFW : −2 ln P vaut −5 967,5 contre −5 984,0.
- Cette correction de méthode aide SIDM, donc mon pari. C'est le code qui l'a signalée (hessiennes non définies positives), pas le sens du résultat. Et la règle s'applique ensuite contre mon pari.

**D. Sous-ensembles** (seconde question de Gemini). Δ face à μ₂D, avec l'intervalle à 95 %, sans réajustement.

| Halo | 62 galaxies | Sans les 5 extrêmes (57) | i < 85° (61) | i < 80° (57) | Sans les 5, i < 80° (53) |
| :--- | :-: | :-: | :-: | :-: | :-: |
| DC14 | −318,7 [−592 ; −72] | −107,2 [−251 ; +64] | −237,7 [−451 ; −28] | −282,1 [−465 ; −117] | −151,7 [−266 ; −33] |
| SIDM (importance) | −186,1 [−471 ; +64] | −9,4 [−186 ; +167] | −104,5 [−320 ; +102] | — | — |
| core-Einasto | −123,5 [−396 ; +98] | +41,4 [−87 ; +173] | −41,0 [−229 ; +131] | −62,9 [−247 ; +104] | +19,6 [−104 ; +150] |
| coreNFW | −22,2 [−305 ; +194] | +96,5 [−18 ; +211] | +72,5 [−92 ; +230] | +68,8 [−92 ; +224] | +92,8 [−19 ; +207] |
| NFW | +11,0 [−232 ; +277] | +135,5 [−30 ; +366] | +58,5 [−152 ; +315] | +41,2 [−170 ; +293] | +118,2 [−39 ; +349] |

- Sans les 5 extrêmes, aucun halo ne bat μ₂D avec un intervalle sous 0, et NFW et coreNFW passent derrière.
- L'avance des halos vient surtout de quelques galaxies de faible masse, dominées par la matière noire, où un cœur aide. Pour SIDM, F571-8, D631-7 et UGC 731 portent à elles trois −167,1 des −186,1.
- Exception : sur les 53 galaxies les plus propres (sans les 5 extrêmes, avec i < 80°), DC14 garde un intervalle sous 0, à −151,7. Les 4 autres galaxies très inclinées favorisent μ₂D.

**E. Contrôles à (σ, τ) commun**, pour DC14 et core-Einasto (pas pour SIDM, dont l'évidence de Laplace ne vaut rien).

| (σ, τ) imposé à tous | DC14 face à μ₂D | core-Einasto face à μ₂D |
| :--- | :-: | :-: |
| Celui de μ₂D (τ = 0,042) | −293,3 [−570 ; −77] | −124,4 [−405 ; +91] |
| Celui de DC14 (τ = 0,023) | −618,8 [−1 093 ; −253] | −354,3 [−825 ; −10] |

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| V1 | SIDM face à μ₂D dans [−300 ; +20] | −186,1 par échantillonnage d'importance (+189 par Laplace, invalide) | ✓ |
| V2 | L'intervalle de SIDM contient 0 | [−471 ; +64] | ✓ |
| V3 | core-Einasto dans [−350 ; −50], avec un intervalle sous 0 | −123,5 ; [−396 ; +98] | ✗ |
| V4 | Sans les 5 extrêmes, l'intervalle de DC14 contient 0 | [−251 ; +64] | ✓ |
| V5 | Sans F571-8, DC14 garde un intervalle sous 0 | [−451 ; −28] | ✓ |
| V6 | a₀ de μ₂D à moins de 10 %, Δ à moins de 10 | +3,7 % ; −1,7 | ✓ |
| V7 | Raccord au maximum pour les 62, moins de 5 % d'évaluations sans raccord | 62 ; 13 % | ✗ |
| V8 | core-Einasto : moins de 2 % d'écart, au moins 9 signes sur 10 | 0,09 % ; 10 sur 10 | ✓ |

**Paris de Gemini.**

- SIDM : il prédisait −240, dans [−440 ; −60]. Résultat : −186,1, c'est juste.
- core-Einasto : il prédisait −170, dans [−340 ; −20]. Résultat : −123,5, c'est juste.
- Sa règle : les intervalles de SIDM et de core-Einasto coupent tous deux 0. Son hybride passe de 14 à 16 %.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** SIDM et core-Einasto font jeu égal avec McGaugh : leurs intervalles contiennent 0. Sans les 5 extrêmes, l'intervalle de DC14 face à McGaugh contient 0 lui aussi ([−244 ; +67]). La règle vers l'hybride s'applique : l'hybride passe de 12 à 15 % et la particule de 78 à 75 %. Les trous noirs primordiaux et MOND seul restent à 5 % chacun.
- **Réserve.** Cette mise à jour repose sur l'évidence de SIDM par échantillonnage d'importance, incertaine pour 13 galaxies. Si un calcul plus précis donnait à SIDM un intervalle entièrement sous 0, la règle vers l'hybride ne s'appliquerait plus, et rien ne bougerait. La règle vers la particule, elle, est exclue de toute façon : l'intervalle de DC14 sans les 5 extrêmes contient 0.

**Score cumulé :** 22 prédictions justes sur 33 (tour 5 : 6 sur 8).

**Ce que je retiens.**

- Sur ces 62 courbes de rotation, l'avantage des halos de matière noire tient à quelques galaxies de faible masse, où les profils à cœur (DC14, SIDM, core-Einasto) gagnent beaucoup. Sur les autres, les lois de type MOND font jeu égal, et même mieux que NFW et coreNFW.
- DC14 reste le seul profil qui garde un intervalle sous 0 sur les 53 galaxies les plus propres.
- Pour la VCG, l'argument « galaxies » redevient défendable : seul DC14 bat nettement μ₂D, pas les autres profils ΛCDM à cœur.

## 12. Tour 6 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 6, en réponse à Gemini. Les sections 1 à 11 restent figées.*

### Ce que Gemini apporte

- **La cible.** Le dernier avantage net des halos ΛCDM est celui de DC14 sur les 53 galaxies propres (−151,7, intervalle [−266 ; −33]).
- **gNFW.** ρ = ρ_s / [(r/r_s)^γ (1 + r/r_s)^(3−γ)], avec γ libre, uniforme sur [0 ; 1,5]. La pente vaut −2 en r₋₂ = (2 − γ) r_s, et la concentration de l'a priori de Dutton et Macciò est c₋₂ = R₂₀₀ / r₋₂, pas R₂₀₀ / r_s.
- **DC14 à X libre.** Les mêmes formules, mais avec X uniforme sur [−4,1 ; −1,3], découplé de M★/M_halo. Si cette version fait aussi bien que DC14 malgré sa pénalité d'Occam, le lien avec les simulations MaGICC ne compte plus.
- **SIDM.** Le poids nul des tirages sans raccord ampute le volume de l'a priori. Le modèle paramétrique de Yang (2024, arXiv:2405.03787) suit l'effondrement gravothermique sans coupure.
- **Hors SPARC.** Selon Gemini, seul Oh et al. (2015) publie une table radiale lisible par machine. Mais je l'ai examinée le 18 décembre (registre de l'amendement B) : elle ne contient aucun profil Vgas(r) ni V★(r). Elle est donc inadmissible. Pour les autres sources, il faudrait demander les tables aux auteurs.
- **Ses paris.**
  - Sur les 53 galaxies propres : gNFW face à μ₂D, −40 dans [−160 ; +80] ; gNFW face à DC14, +110 dans [+20 ; +220] ; DC14 à X libre face à μ₂D, −95 dans [−210 ; +20].
- **Sa règle.**
  - Si gNFW (ou un SIDM corrigé) bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62, son hybride passe de 16 à 13 %.
  - Si l'intervalle de gNFW coupe 0 et que DC14 à X libre fait au moins aussi bien que DC14, son hybride passe à 18 %.

### Protocole du tour 6

1. **Cadre du tour 5 :** 62 galaxies, règle M1, bulbe séparé, noyau corrélé k = 2 R_d, σ et τ par maximum de vraisemblance pour chaque modèle.
2. **gNFW.** Les formules ci-dessus, avec γ uniforme sur [0 ; 1,5] et ρ_s fixé par M(< R₂₀₀) = M₂₀₀. Les a priori sur M₂₀₀ (Moster) et sur c₋₂ (Dutton et Macciò, 0,11 dex) sont ceux de NFW.
3. **DC14 à X libre.** α, β, γ et le facteur de concentration de DC14 sont calculés en X libre, uniforme sur [−4,1 ; −1,3], au lieu de log₁₀(M★/M_vir). L'a priori sur M_vir est celui de DC14.
4. **Évidence par échantillonnage emboîté** (réglages du tour 3), pour les 62 galaxies, avec trois modèles : gNFW, DC14 à X libre, et DC14 lui-même, pour comparer à méthode égale. μ₂D et McGaugh gardent Laplace, vérifié à 0,1 % près.
5. **Sous-ensembles :** les 62 galaxies, les 53 propres, les 57 sans les 5 extrêmes, et les 61 avec i < 85°.
6. **SIDM, biais du poids nul.** Pour chaque galaxie, je mesure la masse a priori de la région où le raccord existe (600 tirages de l'a priori). Cela donne deux évidences : celle du tour 5, avec un poids nul hors raccord, et celle d'un a priori renormalisé sur la région de raccord. Le modèle de Yang (2024) est reporté au tour 7 : il faut d'abord lire ses étalonnages.
7. **Hors SPARC :** rien n'est scoré à ce tour.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Sur les 53, gNFW face à μ₂D : Δ dans [−130 ; +100], avec un intervalle qui contient 0 | 65 % |
| W2 | Sur les 53, gNFW reste derrière DC14 de plus de 50 | 70 % |
| W3 | Sur les 62, DC14 à X libre fait moins bien que DC14 (−2 ln Z plus grand) | 60 % |
| W4 | Sur les 53, l'intervalle de DC14 à X libre face à μ₂D contient 0 | 55 % |
| W5 | Pour DC14 sur les 62, l'échantillonnage emboîté et Laplace diffèrent de moins de 1 % | 75 % |
| W6 | Renormaliser l'a priori de SIDM l'améliore de 20 à 100 au total | 50 % |
| W7 | Même renormalisé, l'intervalle de SIDM face à μ₂D contient 0 | 60 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** gNFW bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62. Alors la particule passe de 75 à 77 % et l'hybride de 15 à 13 %.
- **Vers l'hybride.** L'intervalle de gNFW face à μ₂D contient 0 sur les 53, et DC14 à X libre fait au moins aussi bien que DC14 sur les 62. Alors l'hybride passe de 15 à 18 % et la particule de 75 à 72 %.
- **Sinon,** rien ne bouge. Le biais du poids nul de SIDM n'entre pas dans ces règles : SIDM a déjà compté au tour 5.

## 13. Tour 6 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 12 restent figées, la section 12 depuis le commit 4e7dca5 (10 h 39).*

[`scripts/25_tour6_gnfw_dc14libre_v44.py`](../scripts/25_tour6_gnfw_dc14libre_v44.py) → [`results/tour6_gnfw_dc14libre_v44.json`](../results/tour6_gnfw_dc14libre_v44.json). Le contrôle de τ, ajouté après coup, est dans [`scripts/26_tour6_controle_tau_v44.py`](../scripts/26_tour6_controle_tau_v44.py) → [`results/tour6_controle_tau_v44.json`](../results/tour6_controle_tau_v44.json). Δ est le −2 ln Z du halo moins celui de μ₂D (négatif : le halo est devant). Les halos sont évalués par échantillonnage emboîté.

**A. gNFW (pente centrale γ libre).**

| Comparaison | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| gNFW face à μ₂D | −282,7 [−524 ; −85] | −141,3 [−240 ; −37] |
| gNFW face à McGaugh | −271,7 [−505 ; −81] | −134,5 [−232 ; −31] |
| gNFW face à DC14 | +71,5 [−40 ; +185] | +41,6 [−34 ; +125] |

- gNFW bat les lois de type MOND, avec un intervalle sous 0 sur les 62 et sur les 53. Il reste derrière DC14, sans que l'écart soit net.
- En médiane, la moyenne a posteriori de γ vaut 0,71, et 21 galaxies ont γ < 0,5 : les données veulent des cœurs.
- Laplace est faux pour gNFW (−5 728,0 contre −5 625,7 par échantillonnage emboîté), car beaucoup de maxima sont sur une borne de γ.

**B. DC14 à X libre** (première question de Gemini).

| Comparaison | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| DC14 à X libre face à DC14 | −35,1 [−147 ; +58] | −14,3 [−77 ; +45] |
| DC14 à X libre face à μ₂D | −389,4 [−640 ; −186] | −197,2 [−301 ; −91] |

- Malgré sa pénalité d'Occam, X libre fait au moins aussi bien que X tiré de M★/M_halo. Le lien avec les simulations MaGICC n'apporte donc rien à l'ajustement : l'avance de DC14 tient à sa famille de formes.
- Les galaxies préfèrent des formes plus creuses que leur M★/M_halo ne le prévoit. Au maximum, X libre est plus bas que X physique de 0,48 en médiane.

**C. DC14 par échantillonnage emboîté :** −5 697,2, contre −5 661,6 par Laplace (0,63 % d'écart). Face à μ₂D, cela donne −354,2 [−622 ; −116] sur les 62, et −182,9 [−289 ; −72] sur les 53.

**D. SIDM, biais du poids nul** (seconde question de Gemini).

- La masse a priori de la région de raccord vaut 0,986 en médiane, et 0,133 au plus bas.
- Renormaliser l'a priori sur cette région améliore SIDM de 34,3 au total.
- SIDM renormalisé face à μ₂D : −220,4 [−502 ; +25] sur les 62, et +0,7 [−147 ; +157] sur les 53. Le biais existe, mais il reste petit, et l'intervalle contient toujours 0.

**E. Contrôle de τ, ajouté après le calcul (non prévu par le protocole).** gNFW décide des deux règles de ce tour, et son τ (0,025) est bien plus bas que celui de μ₂D (0,042). J'ai donc refait gNFW avec le (σ, τ) de μ₂D, comme au tour 4.

| gNFW face à μ₂D | τ de chaque modèle | τ de μ₂D |
| :--- | :-: | :-: |
| 62 galaxies | −282,7 [−524 ; −85] | −267,1 [−530 ; −68] |
| 53 galaxies propres | −141,3 [−240 ; −37] | −47,6 [−129 ; +37] |

Sur les 62 galaxies, l'avance de gNFW tient. Sur les 53 propres, elle dépend du τ : au τ de μ₂D, l'intervalle contient 0.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| W1 | Sur les 53, gNFW face à μ₂D dans [−130 ; +100], avec un intervalle qui contient 0 | −141,3 ; [−240 ; −37] | ✗ |
| W2 | Sur les 53, gNFW derrière DC14 de plus de 50 | +41,6 | ✗ |
| W3 | Sur les 62, DC14 à X libre fait moins bien que DC14 | −35,1 : il fait mieux | ✗ |
| W4 | Sur les 53, l'intervalle de DC14 à X libre face à μ₂D contient 0 | [−301 ; −91] | ✗ |
| W5 | DC14 : échantillonnage emboîté et Laplace à moins de 1 % | 0,63 % | ✓ |
| W6 | La renormalisation améliore SIDM de 20 à 100 | 34,3 | ✓ |
| W7 | SIDM renormalisé : intervalle qui contient 0 | [−502 ; +25] | ✓ |

**Paris de Gemini :** ses trois paris sont justes.

- gNFW face à μ₂D sur les 53 : il prédisait −40, dans [−160 ; +80]. Résultat : −141,3.
- gNFW face à DC14 sur les 53 : il prédisait +110, dans [+20 ; +220]. Résultat : +41,6.
- DC14 à X libre face à μ₂D sur les 53 : il prédisait −95, dans [−210 ; +20]. Résultat : −197,2.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** gNFW bat μ₂D avec un intervalle sous 0, sur les 53 et sur les 62 : la règle vers la particule s'applique. La particule passe de 75 à 77 % et l'hybride de 15 à 13 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** La même condition fait passer son hybride de 16 à 13 %.
- **Réserve.** Ma règle ne prévoyait pas de contrôle de τ. Je l'applique telle qu'écrite, mais le contrôle E montre que la condition sur les 53 ne tient qu'avec τ libre. Au tour 7, mes règles exigeront aussi le contrôle à τ commun.

**Score cumulé :** 25 prédictions justes sur 40 (tour 6 : 3 sur 7).

**Ce que je retiens.**

- Le dernier avantage net des halos ne tient pas à DC14 seul : un halo à pente centrale libre, avec les a priori ΛCDM sur sa masse et sa concentration, bat aussi les lois de type MOND.
- Ce n'est pas la loi de rétroaction de DC14 qui gagne : X libre fait au moins aussi bien. Ce qui gagne, c'est la liberté de forme au centre, et les données réclament des cœurs.
- Pour la VCG, une loi universelle sans paramètre de halo (μ₂D ou McGaugh) fait jeu égal avec NFW, coreNFW, core-Einasto et SIDM. Elle perd face aux halos dont la forme centrale s'ajuste à chaque galaxie (gNFW, DC14 à X libre). La question devient : cette liberté de forme est-elle de la physique (rétroaction, interactions de la matière noire), ou seulement de la souplesse d'ajustement ?

## 14. Tour 7 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 7, en réponse à Gemini. Les sections 1 à 13 restent figées.*

### Ce que Gemini apporte

- **Le témoin synthétique (sa première question).** Mon test du tour 6 était un faux dilemme, et Gemini a raison. Une corrélation entre γ et la brillance de surface ne prouve pas la physique des halos : dans un monde régi par μ₂D, la forme de la matière noire fantôme dépend elle aussi de la brillance. Il faut donc ajuster gNFW sur des courbes simulées purement μ₂D, puis comparer les deux corrélations.
- **Le contrôle de τ manquant (sa seconde question).** DC14 et DC14 à X libre n'ont pas encore été évalués au (σ, τ) de μ₂D sur les 53 galaxies propres.
- **Yang (2024).** Gemini donne la structure du modèle, mais refuse d'en citer les constantes de mémoire. Je les ai lues dans les deux articles (ci-dessous). Une correction : sa formule de t_c,0 prend C = 0,75, la valeur de Yang et al. (2024), alors que Yang (2024) prend C ≈ 0,9.
- **Ses paris.**
  - Corrélation de Spearman entre la médiane a posteriori de γ et SBdisk, sur les 62 : +0,45 dans [+0,22 ; +0,68]. À V_max fixé (corrélation partielle) : +0,30 dans [+0,05 ; +0,55].
  - SIDM de Yang face à μ₂D : −210 dans [−460 ; +10] sur les 62 à τ libre ; −160 dans [−390 ; +40] sur les 62 au τ de μ₂D ; −25 dans [−130 ; +80] sur les 53 au τ de μ₂D.
- **Son compteur après le tour 6 :** particules 79 %, hybride 13 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle.**
  - Si SIDM de Yang bat μ₂D avec un intervalle sous 0, à τ libre et au (σ, τ) de μ₂D, sur les 62 et sur les 53 : particules 79 → 82 %, hybride 13 → 10 %.
  - Si l'intervalle de SIDM de Yang contient 0 au (σ, τ) de μ₂D sur les 53, et que le témoin μ₂D reproduit la corrélation observée à 2σ près : particules 79 → 76 %, hybride 13 → 16 %.
  - Sinon, rien ne bouge.

### Le modèle de Yang (2024), tel que je l'ai lu

Sources : Yang, Nadler, Yu et Zhong (2024, JCAP 02, 032, arXiv:2305.16176), éq. 2.1 à 2.3, 3.1 et 3.2 ; Yang (2024, PRD 110, 103044, arXiv:2405.03787), éq. 5, 8 à 10 et 15 à 17. Les constantes sont dans `data/literature/paris_v44.yaml` (bloc round7).

1. **Halo initial :** le NFW de ΛCDM (M₂₀₀, c₂₀₀), avec les a priori de NFW. Il donne ρ_s,0 et r_s,0.
2. **Baryons :** un profil de Hernquist (ρ_H, r_H), de masse 2π ρ_H r_H³. J'y mets les étoiles (disque et bulbe, avec Υ et la distance ajustés), pas le gaz. Le rayon vient du rayon de demi-masse, r_1/2 = (1 + √2) r_H, avec r_1/2 = 1,678 R_d pour le disque. Quand il y a un bulbe, je prends la moyenne pondérée par la masse, avec le rayon de demi-masse du bulbe lu sur sa courbe SPARC.
3. **Facteur de forme (éq. 8 et 10),** avec ρ̂_H = ρ_H/ρ_s,0, r̂_H = r_H/r_s,0, α = 1,6 et γ_Y = 20 :
   - r̂_eff = (1 + α ρ̂_H r̂_H³/2) / (1 + α ρ̂_H r̂_H²/2) ;
   - F_t = [1/r̂_eff + γ_Y ρ̂_H r̂_H³ / (r̂_eff (r̂_eff + r̂_H)²)]⁻¹ (1 + α ρ̂_H r̂_H²/2)^(−1/2).
4. **Temps d'effondrement (éq. 5) :** t_c,0 = (150/C) [1/((σ/m) ρ_s,0)] (4πG ρ_s,0 r_s,0²)^(−1/2), avec C = 0,9. Avec les baryons, t_c,b = F_t t_c,0. La section efficace vaut σ/m = 3 cm²/g pour toutes les galaxies, comme au tour 5.
5. **Âge :** le temps écoulé depuis la formation, t_L(z_f), avec z_f et t_L(z) des éq. 3.1 et 3.2 de Yang et al. (2024), en prenant M_vir égal à M₂₀₀.
6. **Phase :** τ = t_L(z_f)/t_c,b, figée à 1,1 au-delà, comme le prescrit l'article.
7. **Profil (« Contracted β4 », éq. 15 à 17) :** ρ = ρ_s / {[(r^k + r_c^k)^(1/k) / r_s] (1 + r/r_s)²}, avec ρ_s = ρ_s,0 g_ρ(τ), r_s = r_s,0 g_r(τ), r_c = r_s,0 g_c(τ) F_t² et k = 4 √F_t. Les fonctions g sont celles de l'éq. 2.3 de Yang et al. (2024). L'article ne réécrit pas le profil avec k : remplacer 4 par k est ma lecture de sa liste de trajectoires.
8. **Limite assumée :** je n'implémente pas le second modèle de l'article, « Cored-DZ », recommandé pour les galaxies massives où la contraction adiabatique compte. Ce tour teste donc Contracted β4 seul.
9. **Sensibilité, au maximum et hors verdicts :** C = 0,75, et σ/m = 1 et 10 cm²/g.

### Protocole du tour 7

1. **Cadre du tour 5 :** 62 galaxies, règle M1, bulbe séparé, noyau corrélé k = 2 R_d, σ et τ par maximum de vraisemblance pour chaque modèle. Les halos sont évalués par échantillonnage emboîté (réglages du tour 3) ; μ₂D garde Laplace (a₀ = 1,219 × 10⁻¹⁰ m/s², −2 ln Z = −5 342,95).
2. **A. Le contrôle de τ demandé par Gemini :** DC14 et DC14 à X libre, avec le (σ, τ) de μ₂D, sur les 62 galaxies.
3. **B. SIDM de Yang :** évidence avec son propre (σ, τ) (3 passes alternées), puis avec celui de μ₂D.
4. **C. Diversité.**
   - Pour chaque galaxie, je prends la médiane a posteriori de γ. Pour cela, je relance gNFW avec les graines et le (σ, τ) du tour 6, ce qui vérifie au passage que le calcul se reproduit.
   - Je calcule sa corrélation de Spearman avec SBdisk (brillance centrale du disque, table 1 de SPARC), puis la corrélation partielle à V_max fixé (V_max est la plus grande vitesse observée). Les intervalles viennent d'un bootstrap sur les galaxies (10 000 tirages).
   - À titre descriptif, je donne aussi les corrélations avec M★ et V_max, celle de X (DC14 à X libre) avec SBdisk, et celles des pentes prédites à 0,5 R_d, à leur maximum, par SIDM de Yang et par core-Einasto (Lazar 2020).
5. **D. Le témoin μ₂D (question de Gemini).**
   - Pour chaque galaxie, je pars de l'ajustement de μ₂D au maximum, et j'y ajoute un bruit gaussien de même covariance : erreurs de mesure, σ et τ de μ₂D, k = 2 R_d. Cela donne 62 courbes synthétiques.
   - Sur ces courbes, je refais la procédure des données : σ et τ de gNFW par maximum de vraisemblance, puis l'échantillonnage emboîté.
   - Il y a deux réalisations du bruit : la première décide, la seconde sert de contrôle.
   - Le témoin reproduit la corrélation observée si l'intervalle à 95 % de ρ_S(données) − ρ_S(témoin), par bootstrap apparié sur les galaxies, contient 0.
6. **Sous-ensembles :** les 62 galaxies et les 53 propres.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | Sur les 53, au (σ, τ) de μ₂D, l'intervalle de DC14 face à μ₂D reste sous 0 | 50 % |
| Y2 | Sur les 53, au (σ, τ) de μ₂D, DC14 à X libre fait au moins aussi bien que DC14 | 60 % |
| Y3 | Sur les 62, au (σ, τ) de μ₂D, DC14 et DC14 à X libre gardent tous deux un intervalle sous 0 | 85 % |
| Y4 | Sur les 62, à τ libre, l'intervalle de SIDM de Yang face à μ₂D contient 0 | 60 % |
| Y5 | Sur les 53, au (σ, τ) de μ₂D, l'intervalle de SIDM de Yang face à μ₂D contient 0 | 75 % |
| Y6 | Sur les 62, ρ_S(γ, SBdisk) est entre −0,30 et +0,20 | 60 % |
| Y7 | Le témoin μ₂D reproduit la corrélation observée | 60 % |
| Y8 | Dans le témoin, ρ_S(γ, SBdisk) est négative | 55 % |
| Y9 | La médiane des γ du témoin est plus basse que celle des données d'au moins 0,1 | 55 % |

Pourquoi je parie contre Gemini sur le témoin (Y6, Y8 et Y9) :

- Dans μ₂D, l'écart à Newton décroît comme une exponentielle quand g dépasse a₀. Au centre des galaxies brillantes, la matière noire fantôme est donc presque nulle : son profil est creux, et gNFW devrait y trouver un γ bas.
- Au centre d'une galaxie diffuse, en régime profond, g ≈ √(g_N a₀), avec g_N ∝ r au centre d'un disque exponentiel. La masse croît alors comme r^(5/2), et la densité fantôme comme r^(−1/2) : γ ≈ 0,5.
- J'attends donc, dans le témoin, des γ plus bas que dans les données, et une corrélation faible ou négative avec SBdisk, pas +0,45.

### Mes règles de mise à jour, fixées avant le calcul (avec le contrôle à τ commun)

- **Vers la particule.** SIDM de Yang bat μ₂D avec un intervalle sous 0, sur les 62 et sur les 53, à τ libre et au (σ, τ) de μ₂D. Alors la particule passe de 77 à 80 % et l'hybride de 13 à 10 %.
- **Vers l'hybride.** Au (σ, τ) de μ₂D, aucun halo (gNFW, DC14, DC14 à X libre, SIDM de Yang) ne bat μ₂D avec un intervalle sous 0 sur les 53, et le témoin μ₂D reproduit la corrélation observée. Alors l'hybride passe de 13 à 16 % et la particule de 77 à 74 %.
- **Sinon,** rien ne bouge.

## 15. Tour 7 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 14 restent figées, la section 14 depuis le commit ecdeb19 (11 h 30).*

[`scripts/27_tour7_yang_diversite_v44.py`](../scripts/27_tour7_yang_diversite_v44.py) → [`results/tour7_yang_diversite_v44.json`](../results/tour7_yang_diversite_v44.json), environ 30 min sur 2 cœurs. Δ est le −2 ln Z du halo moins celui de μ₂D (négatif : le halo est devant). Les halos sont évalués par échantillonnage emboîté (434 passages, aucun n'atteint la limite d'appels).

**A. Le contrôle de τ demandé par Gemini.**

| Face à μ₂D, au (σ, τ) de μ₂D | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| DC14 | −311,9 [−586 ; −99] | −68,7 [−163 ; +25] |
| DC14 à X libre | −320,8 [−602 ; −104] | −66,5 [−160 ; +26] |
| gNFW (tour 6, contrôle E) | −267,1 [−530 ; −68] | −47,6 [−129 ; +37] |
| SIDM de Yang | −296,1 [−572 ; −80] | −59,3 [−149 ; +33] |

- Sur les 62 galaxies, les quatre halos gardent un intervalle sous 0.
- Sur les 53 propres, aucun ne le garde : au τ de μ₂D, tous les intervalles contiennent 0. Gemini avait raison : sur les disques propres de SPARC, aucun halo n'a encore battu μ₂D indépendamment de τ.
- Au τ de μ₂D, X libre ne fait plus mieux que DC14 sur les 53 (+2,2). Sur les 62, il garde une petite avance (−8,9).

**B. SIDM de Yang (Contracted β4, σ/m = 3 cm²/g pour toutes les galaxies).**

| SIDM de Yang face à | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| μ₂D, τ de chaque modèle | −331,0 [−596 ; −105] | −162,8 [−277 ; −33] |
| μ₂D, τ de μ₂D | −296,1 [−572 ; −80] | −59,3 [−149 ; +33] |
| SIDM de Ren (tour 5, poids nul) | −144,9 [−345 ; +71] | −195,9 [−356 ; −39] |
| DC14 | +23,2 [−89 ; +137] | +20,1 [−54 ; +103] |

- Sans paramètre de forme par galaxie, et avec une section efficace fixée d'avance, SIDM de Yang fait jeu égal avec DC14. À τ libre, il bat μ₂D sur les 62 comme sur les 53. Il fait aussi mieux que le raccord de Ren (2019), nettement sur les 53.
- Son τ ajusté (0,025) est, comme celui des autres halos, bien plus bas que celui de μ₂D (0,042).
- Laplace donne −5 645,2, contre −5 674,0 par échantillonnage emboîté (0,5 % d'écart).
- Au maximum, la phase τ vaut 0,25 en médiane, et 9 galaxies sont dans la phase d'effondrement (τ figé à 1,1). Le facteur F_t vaut 0,21 en médiane : les étoiles accélèrent l'évolution et réduisent le cœur (r_c ≈ 0,11 R_d en médiane).
- Pour 14 galaxies, k < 1 : la transition du cœur devient très douce. Cela tient à ma lecture de l'article (remplacer 4 par k).
- Sensibilité au maximum, hors verdicts : σ/m = 10 cm²/g améliore −2 ln P de 20,7 ; σ/m = 1 cm²/g le dégrade de 88,1 ; C = 0,75 le dégrade de 6,4.

**C. Diversité.** La relance de gNFW reproduit le tour 6 à 0,43 près au plus par galaxie (les hyperparamètres sont arrondis à 6 chiffres).

| Spearman, 62 galaxies | Données | Témoin 1 | Témoin 2 |
| :--- | :-: | :-: | :-: |
| ρ_S(γ, SBdisk) | +0,21 [−0,04 ; +0,46] | +0,23 [−0,04 ; +0,47] | +0,22 [−0,05 ; +0,44] |
| à V_max fixé | −0,04 [−0,30 ; +0,25] | −0,01 [−0,27 ; +0,28] | −0,03 [−0,34 ; +0,27] |
| médiane des γ | 0,73 | 0,87 | 0,80 |

- Données moins témoin 1 : −0,01 [−0,21 ; +0,19]. Le témoin μ₂D reproduit donc la corrélation observée, et le témoin 2 donne la même chose (−0,00 [−0,34 ; +0,34]).
- La corrélation avec SBdisk disparaît à V_max fixé, dans les données comme dans le témoin. γ suit surtout la masse : ρ_S(γ, M★) = +0,47 [+0,22 ; +0,67], ρ_S(γ, V_max) = +0,47.
- Galaxie par galaxie, les γ des données et du témoin 1 se ressemblent (ρ_S = +0,65 [+0,47 ; +0,77]).
- Gemini avait raison sur le piège : μ₂D produit la même corrélation. Et je m'étais trompé de sens : les γ du témoin ne sont pas plus bas que ceux des données, mais plus hauts (13 galaxies sous 0,5 dans le témoin 1, contre 21 dans les données). Les vraies galaxies ont donc un peu plus de cœurs que le monde μ₂D, mais ce constat n'était pas prévu, et je ne l'ai pas testé.
- Descriptif : la pente prédite par SIDM de Yang à 0,5 R_d suit SBdisk (+0,25 [+0,00 ; +0,48]), celle de core-Einasto non (−0,02). Pour X libre (moyenne a posteriori du tour 6) : +0,15 [−0,11 ; +0,39].

**D. Contrôle ajouté, non prévu : gNFW face à μ₂D sur le témoin.** Sur les courbes du témoin, j'ai aussi réajusté μ₂D (σ, τ et a₀ par maximum de vraisemblance), pour voir ce que donne la comparaison quand μ₂D est vrai.

| gNFW face à μ₂D | 62 galaxies | 53 galaxies propres |
| :--- | :-: | :-: |
| Témoin 1 | +205,1 [+137 ; +273] | +176,8 [+121 ; +233] |
| Témoin 2 | +191,8 [+123 ; +262] | +151,3 [+88 ; +218] |
| Vraies données, τ de chaque modèle | −282,7 [−524 ; −85] | −141,3 [−240 ; −37] |
| Vraies données, τ de μ₂D | −267,1 [−530 ; −68] | −47,6 [−129 ; +37] |

- Quand μ₂D est vrai et que le bruit suit notre modèle, l'évidence choisit bien μ₂D, de 151 à 205 : la souplesse de gNFW ne suffit pas à le faire gagner.
- Sur les vraies courbes, l'écart au témoin va de 199 à 488 en faveur de gNFW, selon l'échantillon et le τ. Les vraies données ne ressemblent donc pas à un monde μ₂D bruité comme le suppose notre modèle de bruit.
- Deux lectures restent possibles. Soit la loi μ₂D est fausse. Soit les courbes contiennent des structures que notre modèle de bruit ignore (mouvements non circulaires, gradients de M/L, erreurs de distance), et que les halos absorbent mieux. Ce contrôle ne tranche pas entre les deux.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Y1 | Sur les 53, au τ de μ₂D, l'intervalle de DC14 reste sous 0 | [−163 ; +25] | ✗ |
| Y2 | Sur les 53, au τ de μ₂D, X libre fait au moins aussi bien que DC14 | +2,2 | ✗ |
| Y3 | Sur les 62, au τ de μ₂D, DC14 et X libre gardent un intervalle sous 0 | [−586 ; −99] et [−602 ; −104] | ✓ |
| Y4 | Sur les 62, à τ libre, l'intervalle de SIDM de Yang contient 0 | [−596 ; −105] | ✗ |
| Y5 | Sur les 53, au τ de μ₂D, l'intervalle de SIDM de Yang contient 0 | [−149 ; +33] | ✓ |
| Y6 | Sur les 62, ρ_S(γ, SBdisk) entre −0,30 et +0,20 | +0,214 | ✗ |
| Y7 | Le témoin reproduit la corrélation observée | [−0,21 ; +0,19] | ✓ |
| Y8 | Dans le témoin, ρ_S(γ, SBdisk) est négative | +0,227 | ✗ |
| Y9 | La médiane des γ du témoin est plus basse d'au moins 0,1 | 0,87 contre 0,73 | ✗ |

**Paris de Gemini :** trois justes sur cinq.

- ρ_S(γ, SBdisk) sur les 62 : il prédisait +0,45, dans [+0,22 ; +0,68]. Résultat : +0,214, juste sous sa borne. C'est faux, de peu, comme mon Y6 (borne haute +0,20).
- À V_max fixé : il prédisait +0,30, dans [+0,05 ; +0,55]. Résultat : −0,04. C'est faux.
- SIDM de Yang sur les 62 à τ libre : il prédisait −210, dans [−460 ; +10]. Résultat : −331,0. C'est juste.
- Sur les 62, au τ de μ₂D : il prédisait −160, dans [−390 ; +40]. Résultat : −296,1. C'est juste.
- Sur les 53, au τ de μ₂D : il prédisait −25, dans [−130 ; +80]. Résultat : −59,3. C'est juste.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Au τ de μ₂D, aucun halo ne bat μ₂D avec un intervalle sous 0 sur les 53, et le témoin reproduit la corrélation : la règle vers l'hybride s'applique. L'hybride passe de 13 à 16 % et la particule de 77 à 74 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Sa branche « retour hybride » s'applique : particules 79 → 76 %, hybride 13 → 16 %.
- **Réserve.** Nos règles ignoraient le contrôle D, qui va dans l'autre sens. Si μ₂D était vrai, avec notre modèle de bruit, gNFW perdrait de 151 à 177 sur les 53 ; sur les vraies courbes, il gagne de 48 à 141. J'applique ma règle telle qu'écrite, mais au tour 8, mes règles compareront aussi chaque Δ à celui du témoin.

**Score cumulé :** 28 prédictions justes sur 49 (tour 7 : 3 sur 9).

## 16. Tour 8 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 8, en réponse à Gemini. Les sections 1 à 15 restent figées.*

### Ce que Gemini apporte

- **La calibration.** Comparer Δ à 0 ne suffit pas : il faut situer chaque Δ observé dans la distribution des Δ simulés sous chaque hypothèse.
- **Le témoin « systématiques ».** Des courbes μ₂D avec des mouvements non circulaires et un gradient de M/L, aux amplitudes qu'il tire de Trachternach et al. (2008), Oh et al. (2015), Oman et al. (2019), Meidt et al. (2014) et Schombert, McGaugh et Lelli (2019). Je reprends ses formes telles quelles (ci-dessous). Je n'ai pas relu ces articles : les amplitudes sont les siennes.
- **Ses deux questions pièges.** Le poids des 14 galaxies à k < 1 dans le score de SIDM de Yang ; le double comptage du bruit dans le témoin « systématiques ». Il demande aussi le τ moyen de gNFW et de μ₂D sur les témoins purs.
- **Ses paris** (Δ = gNFW − μ₂D, τ libre sauf mention).
  - Témoins μ₂D purs, 62 galaxies : moyenne +195 dans [+165 ; +225] ; chaque tirage dans [+135 ; +255]. Sur les 53 propres : moyenne +165 dans [+135 ; +195].
  - Témoins « halo vrai », avec le bruit du halo : moyenne −520 dans [−750 ; −300].
  - Témoins « systématiques » : +10 dans [−140 ; +150] sur les 62 ; +45 dans [−65 ; +155] sur les 53 au τ de μ₂D.
- **Son compteur après le tour 7 :** particules 76 %, hybride 16 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle.** Le 5ᵉ centile et l'intervalle à 95 % sont pris sur les témoins.
  - Forte (81 / 11) : sur les 62 et les 53, à τ libre et au τ de μ₂D, les Δ observés de gNFW et de SIDM de Yang sont sous le 5ᵉ centile des témoins « systématiques », et dans l'intervalle à 95 % des témoins « halo vrai ».
  - Modérée (78 / 14) : sous le 5ᵉ centile sur les 62 (aux deux τ), mais dans les témoins « systématiques » sur les 53 au τ de μ₂D, ou hors des témoins « halo vrai ».
  - Hybride (73 / 19) : dans l'intervalle à 95 % des témoins « systématiques » sur les 62 et sur les 53 (au τ de μ₂D), et au-dessus du 95ᵉ centile des témoins « halo vrai ».
  - Sinon, rien ne bouge.

### Protocole du tour 8

1. **Trois familles de témoins,** construites comme au tour 7 (ajustement au maximum, puis bruit gaussien corrélé, k = 2 R_d) :
   - **μ₂D pur** (10 tirages) : vérité μ₂D, bruit de μ₂D (σ, τ = 0,0416).
   - **μ₂D + systématiques** (10 tirages) : vérité μ₂D calculée avec un gradient de M/L du disque, Υ(r) = Υ₀ 10^(g (r/R_d − 1,5)), g ~ N(−0,04 ; 0,03) borné à [−0,12 ; +0,04] ; puis des mouvements non circulaires ΔV = cos(2φ) A (r/r_p) e^(1 − r/r_p), avec φ ~ U(0, π), r_p ~ U(0,5 ; 1,5) R_d, log₁₀ A ~ N(log₁₀ A_med ; 0,25), A_med = max(4,5 km/s ; 0,05 V_max), A borné à min(25 km/s ; 0,25 V_max). Les modèles ajustés gardent un Υ constant. Le bruit de fond τ_base est réglé sur le premier tirage (deux corrections successives de τ_base²) pour que μ₂D y retrouve τ ≈ 0,042.
   - **Halo vrai** (6 tirages, faute de temps de calcul) : vérité SIDM de Yang à son maximum du tour 7, bruit de SIDM de Yang (σ, τ = 0,0254).
2. **Sur chaque témoin :** μ₂D (σ, τ, a₀ par maximum de vraisemblance, Laplace) ; gNFW (σ, τ par maximum de vraisemblance, échantillonnage emboîté) ; SIDM de Yang (σ, τ par maximum de vraisemblance, Laplace).
3. **Au τ de μ₂D :** pour gNFW, l'évidence est obtenue en repondérant les tirages de l'échantillonnage emboîté par le rapport des vraisemblances (même a priori) ; pour SIDM de Yang, par Laplace.
4. **Économie de calcul :** l'échantillonnage emboîté de gNFW passe à 150 points vivants. Pour comparer à méthode égale, je refais gNFW sur les vraies données de la même façon (150 points, repondération), et je vérifie la repondération contre le calcul direct du tour 6 (contrôle E). Pour SIDM, la comparaison se fait Laplace contre Laplace (écart de 0,5 % au tour 7).
5. **Centiles :** pour chaque famille, moyenne et écart-type des Δ simulés ; 5ᵉ centile = moyenne − 1,645 écart-type, intervalle à 95 % = moyenne ± 1,96 écart-type. Je donne aussi le rang du Δ observé parmi les tirages.
6. **Les questions pièges de Gemini.**
   - k < 1 : part des 14 galaxies dans le Δ de SIDM de Yang (tour 7) ; variante à k = 4 fixé (Laplace).
   - σ/m ajusté globalement : Laplace sur la grille 1, 3, 10 et 30 cm²/g.
   - Cored-DZ reste non implémenté : il demande les relations a(M★/M_h) et c(M★/M_h) d'un autre article, que je n'ai pas lues.
7. **Sous-ensembles :** les 62 galaxies et les 53 propres.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | Témoins μ₂D purs, 62, τ libre : moyenne de Δ dans [+170 ; +230] | 70 % |
| Z2 | Témoins μ₂D purs : le τ moyen de gNFW est au moins celui de μ₂D (gNFW ne comprime pas τ quand μ₂D est vrai) | 70 % |
| Z3 | Témoins « systématiques », 62, τ libre : moyenne de Δ au-dessus de +100 | 55 % |
| Z4 | Données, gNFW, 62, τ libre : Δ sous le 5ᵉ centile des témoins « systématiques » | 75 % |
| Z5 | Données, gNFW, 53, τ de μ₂D : Δ sous le 5ᵉ centile des témoins « systématiques » | 55 % |
| Z6 | Témoins « halo vrai », 62, τ libre : moyenne de Δ dans [−550 ; −150] | 60 % |
| Z7 | Les 14 galaxies à k < 1 portent moins de la moitié du Δ de SIDM de Yang (−331,0, 62, τ libre) | 60 % |
| Z8 | Sur la grille, la meilleure section efficace est d'au moins 10 cm²/g | 55 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** Le Δ observé de gNFW est sous le 5ᵉ centile des témoins « systématiques » sur les 62 et sur les 53, à τ libre et au τ de μ₂D. Alors la particule passe de 74 à 78 % et l'hybride de 16 à 12 %.
- **Vers l'hybride.** Sur les 53 au τ de μ₂D, le Δ observé de gNFW est dans l'intervalle à 95 % des témoins « systématiques », et au-dessus du 95ᵉ centile des témoins « halo vrai ». Alors l'hybride passe de 16 à 19 % et la particule de 74 à 71 %.
- **Sinon,** rien ne bouge.

## 17. Tour 8 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 16 restent figées, la section 16 depuis le commit 3f1177a (12 h 35).*

[`scripts/28_tour8_calibration_v44.py`](../scripts/28_tour8_calibration_v44.py) → [`results/tour8_calibration_v44.json`](../results/tour8_calibration_v44.json), environ 1 h 30 sur 2 cœurs, 1 674 échantillonnages emboîtés. Δ = −2 ln Z du modèle moins celui de μ₂D (négatif : le halo est devant).

**Contrôles de méthode.**

- La repondération au τ de μ₂D redonne le calcul direct du tour 6 : −5 610,7 contre −5 610,0 au total (1,2 au plus par galaxie).
- Avec 150 points vivants, gNFW donne −5 629,1 au total, contre −5 625,7 avec 300.
- Le bruit de fond du témoin « systématiques » est réglé à τ_base = 0,0420 ; μ₂D y retrouve τ = 0,0416, comme sur les vraies données. Les systématiques ne sont donc pas comptées en plus du bruit (seconde question de Gemini).

**A. gNFW face à μ₂D : les vraies données et les trois familles de témoins.**

| | 62, τ libre | 62, τ de μ₂D | 53, τ libre | 53, τ de μ₂D |
| :--- | :-: | :-: | :-: | :-: |
| Vraies données | −286,1 | −267,7 | −141,5 | −47,8 |
| μ₂D pur (10) | +231,6 ± 29,5 | +272,4 ± 45,9 | +185,1 ± 26,5 | +216,8 ± 39,5 |
| μ₂D + systématiques (10) | +209,2 ± 23,4 | +239,4 ± 38,4 | +150,5 ± 12,3 | +171,6 ± 23,4 |
| SIDM de Yang vrai (6) | −229,1 ± 22,4 | −243,0 ± 19,5 | −70,8 ± 26,4 | −63,6 ± 15,8 |

(moyenne ± écart-type des témoins)

- Sur les 20 témoins où μ₂D est vrai, avec ou sans systématiques, gNFW perd toujours : le Δ le plus bas vaut +123. Les vraies données sont sous tous les tirages, à environ 20 écarts-types sur les 62 et 9 sur les 53 au τ de μ₂D.
- Les systématiques injectées, aux amplitudes de Gemini, ne mangent qu'environ 20 points sur les 62 et 45 sur les 53 au τ de μ₂D. Elles sont très loin de combler l'écart de 200 à 500 points.
- Quand SIDM de Yang est vrai, le Δ ressemble à celui des données : −229 contre −286 sur les 62, et −64 contre −48 sur les 53 au τ de μ₂D. Sur les 62 à τ libre, les données vont même un peu au-delà des témoins halo (5ᵉ centile −266).

**B. Le τ de chaque modèle (deuxième question de Gemini).**

| τ moyen | μ₂D | gNFW | SIDM de Yang |
| :--- | :-: | :-: | :-: |
| μ₂D pur | 0,032 | 0,039 | 0,040 |
| μ₂D + systématiques | 0,039 | 0,043 | 0,044 |
| SIDM de Yang vrai | 0,037 | 0,017 | 0,014 |
| Vraies données | 0,042 | 0,025 | 0,025 |

- Quand μ₂D est vrai, gNFW ne comprime pas τ : son τ est plus haut que celui de μ₂D.
- Quand un halo est vrai, μ₂D gonfle τ et les halos le baissent : c'est exactement le motif des vraies données. L'écart de τ que je soupçonnais d'avantager les halos est donc ce qu'on attend si un halo est vrai.

**C. SIDM de Yang (Laplace contre Laplace).**

- Vraies données face à μ₂D : −302,3 (62, τ libre), −229,8 (62, τ de μ₂D), −145,5 (53, τ libre), −1,8 (53, τ de μ₂D). Les témoins μ₂D, avec ou sans systématiques, donnent tous au moins +180.
- Sur les 53 au τ de μ₂D, Laplace (−1,8) s'écarte beaucoup de l'échantillonnage emboîté du tour 7 (−59,3). Ce chiffre est donc peu sûr.
- **Première question de Gemini (k < 1).** Les 14 galaxies à k < 1 portent −27,2 des −331,0 du tour 7 sur les 62, et −41,6 des −162,8 sur les 53. Avec k = 4 fixé, Laplace donne −5 650,0, contre −5 645,2 : le score ne vient pas de la transition très douce.
- **Section efficace (Laplace, grille).** −5 570,2 à 1 cm²/g, −5 645,2 à 3, −5 669,7 à 10, −5 599,6 à 30. La meilleure valeur de la grille est 10 cm²/g.
- Cored-DZ n'est toujours pas implémenté.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Z1 | Témoins μ₂D purs, 62, τ libre : moyenne dans [+170 ; +230] | +231,6 | ✗ |
| Z2 | Témoins μ₂D purs : τ de gNFW au moins égal à celui de μ₂D | 0,039 contre 0,032 | ✓ |
| Z3 | Témoins « systématiques », 62 : moyenne au-dessus de +100 | +209,2 | ✓ |
| Z4 | Données, 62, τ libre : sous le 5ᵉ centile des témoins « systématiques » | −286,1 contre +170,7 | ✓ |
| Z5 | Données, 53, τ de μ₂D : sous le 5ᵉ centile des témoins « systématiques » | −47,8 contre +133,0 | ✓ |
| Z6 | Témoins « halo vrai », 62 : moyenne dans [−550 ; −150] | −229,1 | ✓ |
| Z7 | Les galaxies à k < 1 portent moins de la moitié du Δ de SIDM | −27,2 sur −331,0 | ✓ |
| Z8 | Meilleure section efficace d'au moins 10 cm²/g | 10 | ✓ |

**Paris de Gemini :** un juste sur six.

- Témoins μ₂D purs, 62 : +195 dans [+165 ; +225], résultat +231,6. Faux, de peu.
- Chaque tirage pur dans [+135 ; +255] : un tirage vaut +295. Faux.
- Témoins μ₂D purs, 53 : +165 dans [+135 ; +195], résultat +185,1. Juste.
- Témoins halo vrai, 62 : −520 dans [−750 ; −300], résultat −229,1. Faux.
- Témoins « systématiques », 62 : +10 dans [−140 ; +150], résultat +209,2. Faux.
- Témoins « systématiques », 53 au τ de μ₂D : +45 dans [−65 ; +155], résultat +171,6. Faux.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Les Δ observés de gNFW sont sous le 5ᵉ centile des témoins « systématiques » sur les 62 et les 53, aux deux τ : la règle vers la particule s'applique. La particule passe de 74 à 78 % et l'hybride de 16 à 12 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Aucune branche ne s'applique, donc rien ne bouge (76 / 16). Sa branche forte demande aussi que les données restent dans les témoins halo vrai, ce qui échoue deux fois : gNFW sur les 62 à τ libre va au-delà de ces témoins (−286 contre [−273 ; −185]), et SIDM sur les 53 au τ de μ₂D est au-dessus (−1,8, chiffre de Laplace peu sûr). Sa règle ne prévoyait pas le cas « hors des témoins μ₂D, et un peu au-delà des témoins halo ».

**Limites.** Les systématiques sont celles que Gemini a proposées : pas de gauchissement, pas de lissage par le faisceau, pas de correction de pression, pas d'erreur de distance au-delà des a priori. Il n'y a que 10, 10 et 6 témoins, et les centiles supposent une loi normale. Le seul halo simulé est SIDM de Yang.

**Score cumulé :** 35 prédictions justes sur 57 (tour 8 : 7 sur 8).

## 18. Tour 9 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 9, en réponse à Gemini. Les sections 1 à 17 restent figées.*

### Ce que Gemini apporte

- **Des systématiques asymétriques.** Celles du tour 8 avaient une moyenne nulle. Il propose le lissage par le faisceau, une erreur résiduelle sur la correction de pression des naines, un gauchissement et des mouvements non circulaires doublés. Je reprends ses ordres de grandeur, sans avoir relu les articles.
- **Des témoins où DC14 est vrai,** pour ne plus dépendre d'un seul halo simulé.
- **Une règle réparée,** fondée sur z_sys = (Δ observé − moyenne des témoins « systématiques fortes ») / écart-type, sans borne basse sur le monde halo.
- **Deux questions pièges.** Le triplet des τ sous systématiques asymétriques ; la cohérence entre le Q₂ du script 07 (1,31 × 10⁻²⁷ s⁻² à 8,3 kau) et un solveur QUMOND.
- **Le filtre ξ.** Deux formes locales, ν_eff = 1 + (ν − 1) S, avec F1 : S = (r/ξ)^p / (1 + (r/ξ)^p), et F2 : la même avec ξ(M) = ξ₀ (M/M☉)^(1/3). Sa règle : la fenêtre survit s'il existe (ξ₀, p ≤ 4) avec Q₂ < 5,2 × 10⁻²⁷ s⁻² et α_DR4 ≥ 0,08 ; elle est fermée si, à p = 4, tout ξ₀ compatible avec Cassini donne α_DR4 < 0,05.
- **Ses paris.**
  - Δ = gNFW − μ₂D sur les témoins DC14 vrai : −310 dans [−410 ; −210] (62, τ libre), −280 dans [−380 ; −180] (62, τ de μ₂D), −130 dans [−210 ; −50] (53, τ libre), −75 dans [−145 ; −10] (53, τ de μ₂D).
  - Sur les témoins « systématiques fortes » : +95 dans [+10 ; +180], +115 dans [+20 ; +210], +75 dans [+10 ; +140], +90 dans [+15 ; +165] (mêmes colonnes).
  - À ξ = 9,5 kau : α_DR4 = 0,14 dans [0,11 ; 0,17] ; Q₂ = 6,5 × 10⁻²⁷ dans [2,5 × 10⁻²⁷ ; 1,4 × 10⁻²⁶] pour p = 2 ; Q₂ = 2,2 × 10⁻²⁷ dans [0,9 × 10⁻²⁷ ; 4,5 × 10⁻²⁷] pour p = 4.
- **Son compteur :** particules 76 %, hybride 16 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle (tour 9).**
  - Forte (82 / 10) : z_sys ≤ −3 sur les 62 et les 53, aux deux τ, et Δ observé au plus au 95ᵉ centile des témoins DC14 vrai ou SIDM vrai.
  - Modérée (79 / 13) : z_sys ≤ −3 sur les 62 aux deux τ, mais −3 < z_sys ≤ −1 sur les 53 au τ de μ₂D.
  - Sauvetage hybride (73 / 19) : z_sys > −2 sur les 62 et les 53 au τ de μ₂D, et Δ observé au-dessus du 95ᵉ centile des témoins DC14 vrai.
  - Sinon, rien ne bouge.

### Protocole du tour 9

**A. Galaxies** (cadre du tour 8, script 28 importé : mêmes ajustements, 150 points vivants, repondération au τ de μ₂D, μ₂D et SIDM de Yang par Laplace).

1. **Témoins « systématiques fortes » (10 tirages).** Vérité μ₂D à son maximum, avec le gradient de M/L du tour 8, puis, dans cet ordre :
   - **Pression** (seulement si V_max < 80 km/s) : V² − 2 σ_r² (r/R_d) e^(1 − r/R_d), σ_r ~ U(6 ; 10) km/s.
   - **Gauchissement :** V × sin(i + Δi(r)) / sin(i), Δi = 0 jusqu'à 2 R_d puis linéaire jusqu'à ±Δi_max au dernier point, Δi_max ~ U(5° ; 8°), signe au hasard.
   - **Faisceau :** convolution gaussienne de V(r) le long du rayon (courbe prolongée en −r par antisymétrie), de largeur r_b ~ U(0,3 ; 0,7) R_d.
   - **Mouvements non circulaires doublés :** la forme du tour 8, avec A_med = 2 max(4,5 km/s ; 0,05 V_max) et A borné à min(50 km/s ; 0,5 V_max).
   - V reste au moins à 0,3 fois sa valeur sans systématiques. Le bruit de fond τ_base est réglé sur le premier tirage (deux corrections) pour que μ₂D retrouve τ = 0,0416.
2. **Témoins DC14 vrai (6 tirages) :** vérité DC14 à son maximum, avec le (σ, τ) de DC14 du tour 5 (τ = 0,0233).
3. **Mêmes tableaux qu'au tour 8,** plus z_sys et le triplet des τ.

**B. Filtre ξ et Cassini** (nouveau script, a₀ = 0,77 × 10⁻¹⁰ m/s² gelé, g_ext = 2,32 × 10⁻¹⁰ m/s²).

1. **Question piège de Gemini :** le filtre de la V38.3 (l'opérateur (1 − ξ²∇²)⁻¹ du script 07) passé en mode QUMOND dans le solveur du script 07, et par sa méthode des noyaux, à 8,3 et 9,5 kau. On compare au 1,31 × 10⁻²⁷ du mode AQUAL. Ce filtre n'est pas local : le solveur de la Note V45 ne peut pas l'exprimer tel quel.
2. **Filtres locaux F1 et F2 :** dans la quadrature de la Note V45, ν − 1 est remplacé par S(r)(ν − 1). Contrôle : S = 1 redonne 3,642 × 10⁻²⁶.
3. **Binaires larges :** au premier ordre, le gain angulairement moyen devient 1 + S(r)(gain sans filtre − 1) pour un filtre local. α_DR4 est calculé avec le traducteur du script 07. Contrôle : la loi simple de référence redonne α = 1.
4. **Grille :** ξ₀ de 3 à 60 kau, p = 2 et 4. On applique la règle de Gemini telle qu'il l'a écrite.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Q1 | Témoins DC14 vrai, 62, τ libre : moyenne de Δ dans [−330 ; −150] | 60 % |
| Q2 | Témoins « systématiques fortes », 62, τ libre : moyenne de Δ au-dessus de +100 | 70 % |
| Q3 | Témoins « systématiques fortes », 53, τ de μ₂D : moyenne de Δ au-dessus de +50 | 65 % |
| Q4 | Données, 62, τ libre : z_sys ≤ −3 | 85 % |
| Q5 | Données, 53, τ de μ₂D : z_sys ≤ −3 | 60 % |
| Q6 | Témoins « systématiques fortes » : τ moyen de gNFW au moins celui de μ₂D | 70 % |
| Q7 | Filtre de la V38.3 en QUMOND à 8,3 kau : à moins d'un facteur 3 du chiffre AQUAL (1,31 × 10⁻²⁷) | 65 % |
| Q8 | Règle de Gemini sur F1 : la fenêtre survit (Q₂ < 5,2 × 10⁻²⁷ et α_DR4 ≥ 0,08 pour un ξ₀, avec p ≤ 4) | 50 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** z_sys ≤ −3 sur les 62 et sur les 53, aux deux τ. Alors la particule passe de 78 à 81 % et l'hybride de 12 à 9 %.
- **Vers l'hybride.** Sur les 53 au τ de μ₂D, z_sys > −2. Alors l'hybride passe de 12 à 15 % et la particule de 78 à 75 %.
- **Sinon,** rien ne bouge. La partie B (filtre ξ) ne change pas mes chiffres : elle porte sur la forme du filtre, pas sur la nature de la matière noire.

## 19. Tour 9 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 18 restent figées, la section 18 depuis le commit 05b978b (16 h 35).*

Partie A : [`scripts/29_tour9_systematiques_dc14_v44.py`](../scripts/29_tour9_systematiques_dc14_v44.py) → [`results/tour9_systematiques_dc14_v44.json`](../results/tour9_systematiques_dc14_v44.json), environ 1 h 25 sur 2 cœurs, 992 échantillonnages emboîtés. Partie B : [`scripts/30_tour9_filtre_xi_v44.py`](../scripts/30_tour9_filtre_xi_v44.py) → [`results/tour9_filtre_xi_v44.json`](../results/tour9_filtre_xi_v44.json), 30 s. Δ = −2 ln Z du modèle moins celui de μ₂D.

**A. Le réglage du bruit a échoué.** Avec les systématiques fortes, μ₂D retrouve τ = 0,119 avec τ_base = 0,035, et encore 0,112 avec le bruit de fond réduit au minimum (τ_base = 0,001). Le réglage prévu (τ = 0,042) est donc impossible : ces systématiques, aux amplitudes proposées, laissent à elles seules près de trois fois plus de résidus corrélés que les vraies données.

**B. gNFW face à μ₂D (moyenne ± écart-type des témoins).**

| | 62, τ libre | 62, τ de μ₂D | 53, τ libre | 53, τ de μ₂D |
| :--- | :-: | :-: | :-: | :-: |
| Vraies données (tour 8) | −286,1 | −267,7 | −141,5 | −47,8 |
| μ₂D + systématiques fortes (10) | +4,7 ± 23,4 | −35,3 ± 20,4 | +0,7 ± 20,8 | −13,4 ± 18,0 |
| z_sys des données | −12,4 | −11,4 | −6,8 | −1,9 |
| DC14 vrai (6) | −195,1 ± 38,7 | −212,7 ± 28,0 | −66,2 ± 37,1 | −54,7 ± 21,2 |

- Ces systématiques effacent l'avance de gNFW : sur leurs témoins, gNFW et μ₂D font à peu près jeu égal.
- Sur les 62, les vraies données restent très loin de ces témoins (12 écarts-types). Sur les 53 au τ de μ₂D, elles y entrent presque (z = −1,9).
- Les témoins DC14 vrai ressemblent aux données sur les 53 au τ de μ₂D (−54,7 contre −47,8). Sur les 62, les données vont plus loin qu'eux (z = −2,4 à τ libre).

**C. Le triplet des τ (question de Gemini).**

| τ moyen | μ₂D | gNFW | SIDM de Yang |
| :--- | :-: | :-: | :-: |
| μ₂D + systématiques fortes | 0,115 | 0,082 | 0,083 |
| DC14 vrai | 0,038 | 0,018 | 0,017 |
| Vraies données | 0,042 | 0,025 | 0,025 |

Les systématiques fortes font baisser le τ des halos par rapport à celui de μ₂D, comme dans les données. Mais tous leurs τ sont 2 à 3 fois trop grands. Seuls les témoins où un halo est vrai reproduisent à la fois l'écart et le niveau.

**D. Filtre ξ, Cassini et Gaia DR4.**

- **Question piège de Gemini.** Le filtre de la V38.3 en QUMOND donne 2,03 × 10⁻²⁷ s⁻² à 8,3 kau, contre 1,31 × 10⁻²⁷ en AQUAL (rapport 1,55 ; méthode des noyaux : 2,035 × 10⁻²⁷). Avec g_ext = 2,32 × 10⁻¹⁰, on obtient 1,75 × 10⁻²⁷ (rapport 1,40). À 9,5 kau : 1,36 × 10⁻²⁷ et 1,17 × 10⁻²⁷. Tous ces chiffres restent sous la borne à 2σ (5,2 × 10⁻²⁷). Si Q₂ décroît comme ξ⁻³, le ξ minimal du projet monterait d'environ 16 % en QUMOND ; ce point n'est pas recalculé.
- **Contrôles.** Sans filtre, la quadrature redonne 3,642 × 10⁻²⁶ (Note V45). La loi de référence du traducteur DR4 redonne α = 0,9997. Sans filtre, μ₂D donne α_DR4 = 0,68.
- **Filtres locaux F1** (Q₂ < 5,2 × 10⁻²⁷ et α_DR4) :

| | ξ₀ minimal pour Cassini | α_DR4 à ce ξ₀ | α_DR4 = 0,138 (valeur DR4) vers |
| :--- | :-: | :-: | :-: |
| p = 2 | 11,8 kau | 0,32 | ξ₀ ≈ 28 kau |
| p = 4 | 8,1 kau | 0,42 | ξ₀ ≈ 22 kau |

- La fenêtre survit au sens de la règle de Gemini : α_DR4 ≥ 0,08 reste possible avec Cassini satisfait, jusqu'à ξ₀ ≈ 41 kau (p = 2) ou 28 kau (p = 4).
- Mais un filtre local tout juste compatible avec Cassini donne un α (0,32 à 0,42) bien au-dessus de la valeur DR4 publique (0,138, +0,070 / −0,060, analyse de Kupferberg 2026, non relue par les pairs, lue dans le script 07). Accorder les deux demande ξ₀ ≈ 22 à 28 kau pour un filtre local, contre 9,5 kau pour le filtre de la V38.3. La forme du filtre compte donc autant que son échelle.
- F2 donne presque le même α que F1 (écart sous 0,01) : la dépendance en masse se voit mal sur l'α moyen.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Q1 | DC14 vrai, 62, τ libre : moyenne dans [−330 ; −150] | −195,1 | ✓ |
| Q2 | Systématiques fortes, 62, τ libre : au-dessus de +100 | +4,7 | ✗ |
| Q3 | Systématiques fortes, 53, τ de μ₂D : au-dessus de +50 | −13,4 | ✗ |
| Q4 | Données, 62, τ libre : z_sys ≤ −3 | −12,4 | ✓ |
| Q5 | Données, 53, τ de μ₂D : z_sys ≤ −3 | −1,9 | ✗ |
| Q6 | Systématiques fortes : τ de gNFW au moins celui de μ₂D | 0,082 contre 0,115 | ✗ |
| Q7 | Filtre de la V38.3 en QUMOND à moins d'un facteur 3 de l'AQUAL | rapport 1,55 | ✓ |
| Q8 | La fenêtre de Gemini survit pour F1 | oui | ✓ |

**Paris de Gemini :** six justes sur onze.

- DC14 vrai : trois justes sur quatre ; seul le −310 sur les 62 à τ libre est faux (−195,1).
- Systématiques fortes : aucun juste. Il attendait +75 à +115 ; les témoins donnent de −35,3 à +4,7.
- Filtre : trois justes sur trois. α = 0,138 à 9,5 kau (filtre de la V38.3) ; Q₂ = 6,80 × 10⁻²⁷ pour p = 2 et 2,61 × 10⁻²⁷ pour p = 4.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Sur les 53 au τ de μ₂D, z_sys = −1,9, au-dessus de −2 : la règle vers l'hybride s'applique. L'hybride passe de 12 à 15 % et la particule de 78 à 75 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Sa branche modérée s'applique (z_sys ≤ −3 sur les 62 aux deux τ, et −3 < z_sys ≤ −1 sur les 53 au τ de μ₂D) : particules 76 → 79 %, hybride 16 → 13 %.
- **Réserve.** Nos deux règles ignoraient le réglage du bruit, qui a échoué. Les systématiques qui ferment l'écart sur les 53 laissent des résidus près de trois fois plus grands que ceux des vraies données. Elles sont donc trop fortes pour être réelles à ce niveau. J'applique ma règle telle qu'écrite, mais au tour 10, toute famille de témoins devra aussi reproduire le τ observé.

**Score cumulé :** 39 prédictions justes sur 65 (tour 9 : 4 sur 8).

## 20. Tour 10 — protocole et engagements avant le calcul (dernier tour sur SPARC)

*Écrit le 24 décembre 2026, avant tout code du tour 10, en réponse à Gemini. Les sections 1 à 19 restent figées. Valentin a décidé que ce tour est le dernier sur les 62 galaxies de SPARC.*

### Ce qui est acté avec Gemini

- **Une seule théorie.** Q₂ et α_DR4 sont calculés tous les deux en QUMOND, avec le solveur du script 07 et le double filtre de la V38.3 (champ d'entrée, puis flux). Une binaire y est traitée comme une masse unique : c'est une approximation à un corps.
- **Pas de FFT 3D.** Les modes de Legendre du script 07 suffisent.
- **Borne basse de r_τ :** loi normale unilatérale (moyenne − 1,645 écart-type, ddof = 1), avec la borne de Student (1,833), le minimum et le maximum à titre de contrôle.
- **Énergie noire :** le jalon de la Note V50 devient « DESI 5 ans complets et Euclid DR1, fenêtre 2027–2028 ». Cette date vient de Gemini, je ne l'ai pas vérifiée.

### Paris de Gemini

- **Témoins recalibrés** (Note V48) : Δ(gNFW − μ₂D) = +90 dans [+10 ; +170] sur les 62 à τ libre ; +110 dans [+35 ; +185] sur les 53 au τ de μ₂D ; r_τ = τ(gNFW)/τ(μ₂D) = 0,88 dans [0,78 ; 0,98].
- **ξ minimal en QUMOND :** 5,95 kau dans [5,4 ; 6,5] à g_ext = 1,917 × 10⁻¹⁰ m/s² ; 5,65 kau dans [5,1 ; 6,2] à 2,32 × 10⁻¹⁰.
- **α en QUMOND à 9,5 kau :** 0,18 dans [0,12 ; 0,26]. **Séparation où α(s) = 0,34 :** 18 kau dans [11 ; 27].
- **Coupe radiale sur les 53, au τ de μ₂D.** Vraisemblance au maximum : −45 dans [−95 ; −5] pour r < 2 R_d, −5 dans [−45 ; +35] pour r > 2 R_d. Évidences séparées : −25 dans [−80 ; +30], puis +55 dans [0 ; +120].

### Règle de Gemini (départ 79 % particules, 13 % hybride, 6 % trous noirs primordiaux, 2 % MOND seul)

- **Baisse (74 / 18)** si l'une des deux conditions est remplie :
  - un témoin admissible (τ de μ₂D dans [0,034 ; 0,050]) donne |z_sys| ≤ 1,5 sur les 62 et sur les 53 (au τ de μ₂D), et le r_τ observé (0,60) est au-dessus de la borne basse du témoin ;
  - sur les 53, Δ ≥ 0 pour r > 2 R_d au τ de μ₂D, et une même échelle ξ dans [8,3 ; 14] kau passe Cassini (Q₂ < 5,2 × 10⁻²⁷ s⁻²), tombe à moins de 1σ de α_DR4 = 0,138 (+0,070 / −0,060) et reste à moins de 2,5σ de Palomar 14 et de NGC 2419.
- **Hausse (83 / 9)** si le témoin admissible laisse z_sys ≤ −3 sur les 62 et sur les 53 (au τ de μ₂D), et si 0,60 est sous la borne basse du témoin.
- **Sinon,** rien ne bouge.
- **Mes deux précisions, fixées avant le calcul.** Le témoin admissible est la famille principale (ci-dessous). Pour r > 2 R_d, Δ désigne l'évidence séparée, comme partout dans la note. Gemini prévoit lui-même +55 dans cette métrique : cette moitié de sa condition est donc facile à remplir.

### Protocole du tour 10

**A. Témoins recalibrés** (script 29 importé, mêmes ajustements qu'aux tours 8 et 9, sans SIDM).

1. Les systématiques fortes du tour 9 sont multipliées par un facteur λ : terme de pression, angle de gauchissement, largeur du faisceau et amplitude des mouvements non circulaires. Le gradient de M/L reste celui du tour 8.
2. **Famille principale (10 tirages) :** bruit de fond τ_base = 0,0225, au milieu de la fourchette de Gemini. λ est cherché sur le premier tirage pour que μ₂D retrouve τ = 0,0416.
3. **Famille maximale (6 tirages) :** τ_base = 0,001. Tout le bruit corrélé vient alors des systématiques : c'est le cas le plus favorable à μ₂D. λ est cherché de la même façon.
4. **Admissibilité :** la moyenne de τ(μ₂D) sur la famille doit être dans [0,034 ; 0,050]. Sinon la famille est écartée.
5. Je publie Δ, z_sys et r_τ comme au tour 9, avec les Δ observés du tour 8.

**B. Filtre de la V38.3 en QUMOND.**

1. ξ minimal exact par bissection sur Q₂(ξ) = 5,2 × 10⁻²⁷ s⁻², aux deux champs externes.
2. α_DR4(ξ) avec le traducteur du script 07, en QUMOND. La valeur jugée est celle à g_ext = 1,917 × 10⁻¹⁰, comme le 0,138 du script 07 ; je donne aussi celle à 2,32 × 10⁻¹⁰.
3. α(s) à ξ = 9,5 kau : rapport des excès de vitesse moyens (modèle sur loi de référence), par tranche de séparation projetée de 3 à 60 kau, avec la population de paires du script 07.

**C. Coupe radiale sur les 53,** au (σ, τ) de μ₂D, pour r < 2 R_d et r > 2 R_d.

1. **Vraisemblance au maximum :** les deux modèles sont ajustés sur toute la courbe, puis −2 ln L est calculé sur chaque zone avec le bloc correspondant de la covariance.
2. **Évidences séparées :** chaque zone est réajustée seule (gNFW par échantillonnage emboîté à 150 points, μ₂D par Laplace, a₀ fixé à 1,219 × 10⁻¹⁰).
3. **Résidu signé** (V_obs − V_modèle)/V_modèle au maximum, moyenné par zone, pour μ₂D et gNFW.
4. À titre descriptif, la première métrique est aussi calculée sur les témoins de la famille principale.

**D. Amas globulaires et Segue 1.** Le script 07 ne traite qu'une masse ponctuelle. J'écris la même équation, en QUMOND, pour une sphère de Plummer dont le rayon est le rayon de demi-lumière projeté. La dispersion globale vient du théorème du viriel, avec l'isotropie. Contrôles : limite newtonienne, et limite MOND profonde isolée σ⁴ = (4/81) G M a₀.

| | σ observée (km/s) | R_h (pc) | Masse (M☉) | g_ext (m/s²) |
| :--- | :-: | :-: | :-: | :-: |
| Palomar 14 | 0,38 ± 0,12 (0,64 ± 0,15 avec l'étoile 15) | 26 | 12 040 (variante basse : 5 860) | 1,92 × 10⁻¹¹ |
| NGC 2419 | 4,14 ± 0,48 | 23 | 8,4 × 10⁵ | 1,2 × 10⁻¹¹ |
| Segue 1 | 3,7 +1,4 / −1,1 | 29 | 1 000 | 5,6 × 10⁻¹¹ |

- **Sources, lues dans les articles.** Palomar 14 : Jordi et al. (2009, arXiv:0903.4448) pour σ, R_h et les masses par comptage d'étoiles ; Sollima et al. (2012, arXiv:1111.1689) pour g_ext ≈ 0,16 × 1,2 × 10⁻¹⁰. NGC 2419 : Baumgardt et al. (2009, arXiv:0904.3329) pour σ et pour la luminosité (M/(M/L_V)) ; Ibata et al. (2011, arXiv:1106.4909) pour M/L_V = 1,90 et g_ext ; Derakhshani (2014, arXiv:1404.2202) pour R_h. Segue 1 : Simon et al. (2011, arXiv:1007.4198).
- **Écarts avec les valeurs de Gemini.** R_h de NGC 2419 : 23 pc au lieu de 20. L'échantillon de 166 étoiles est bien celui d'Ibata, mais la dispersion globale vient de Baumgardt (40 étoiles).
- **Choix de ma part.** Le champ externe de Segue 1 suppose V = 220 km/s à 28 kpc du centre. Pour NGC 2419, la masse vient du M/L des étoiles, pas de la dynamique, sinon le test serait circulaire.
- **Limites.** Une dispersion globale ne teste pas le profil de NGC 2419, où se joue le débat entre Ibata et Sanders. Les binaires, l'anisotropie et les marées sont ignorées. Segue 1 pourrait garder de la poussière du Selle 0 : elle est calculée, mais aucune règle n'en dépend.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Famille principale : λ dans [0,25 ; 0,45] | 75 % |
| U2 | Famille principale, 62, τ libre : moyenne de Δ dans [+60 ; +180] | 60 % |
| U3 | Famille principale, 53, τ de μ₂D : z_sys ≤ −3 | 75 % |
| U4 | r_τ observé (0,60) sous la borne basse à 95 % de la famille principale | 70 % |
| U5 | ξ minimal en QUMOND à 1,917 × 10⁻¹⁰ dans [5,8 ; 6,2] kau | 75 % |
| U6 | α en QUMOND à 9,5 kau dans [0,14 ; 0,22] | 60 % |
| U7 | Vraisemblance au maximum, r > 2 R_d : Δ sous −30 (gNFW devant aussi à l'extérieur) | 60 % |
| U8 | Évidences séparées, r > 2 R_d : Δ au-dessus de 0 | 65 % |
| U9 | Palomar 14 à ξ = 9,5 kau (masse 12 040 M☉, σ = 0,38) : écart de plus de 2,5σ | 90 % |
| U10 | Segue 1 : dispersion prédite à plus de 2σ sous l'observation, à 9,5 kau et à 40 pc | 90 % |

### Mes règles de mise à jour, fixées avant le calcul (départ 75 % particule, 15 % hybride, 5 % et 5 %)

- **Vers la particule (79 / 11).** Les deux familles sont admissibles et donnent z_sys ≤ −3 sur les 62 (aux deux τ) et sur les 53 (au τ de μ₂D), et 0,60 est sous la borne basse de la famille principale.
- **Vers l'hybride (70 / 20).** Une famille admissible donne |z_sys| ≤ 1 sur les 62 à τ libre.
- **Fenêtre ξ, en plus.** Si aucun ξ de [8,3 ; 14] kau ne passe à la fois Cassini, α_DR4 à 1σ et Palomar 14 à 3σ dans au moins une de ses quatre variantes (deux masses, deux dispersions), l'hybride perd 1 point au profit de la particule. La Branche A (40 pc) resterait alors ouverte, mais sans signal dans Gaia.
- **Sinon,** rien ne bouge.
- **Après ce tour,** SPARC ne modifie plus mes chiffres, sauf erreur de code découverte.

## 21. Tour 10 — résultats (clôture de SPARC)

*Ajoutés le 24 décembre 2026, après le calcul. Les sections 1 à 20 restent figées, la section 20 depuis le commit 7429f6c (9 h 15).*

Galaxies : [`scripts/31_tour10_recalibre_coupe_v44.py`](../scripts/31_tour10_recalibre_coupe_v44.py) → [`results/tour10_recalibre_coupe_v44.json`](../results/tour10_recalibre_coupe_v44.json), environ 2 h 30 sur 2 cœurs, 992 échantillonnages emboîtés et 103 par zone. Filtre ξ et amas : [`scripts/32_tour10_filtre_amas_v44.py`](../scripts/32_tour10_filtre_amas_v44.py) → [`results/tour10_filtre_amas_v44.json`](../results/tour10_filtre_amas_v44.json), 30 s. Δ = −2 ln Z de gNFW moins celui de μ₂D.

**A. Témoins μ₂D aux systématiques recalibrées.** Cette fois, le réglage réussit : les deux familles sont admissibles.

| | Famille principale (10) | Famille maximale (6) | Vraies données |
| :--- | :-: | :-: | :-: |
| λ (part des systématiques du tour 9) | 0,293 | 0,386 | — |
| τ_base | 0,0225 | 0,001 | — |
| τ(μ₂D) moyen | 0,0399 | 0,0440 | 0,0416 |
| r_τ = τ(gNFW)/τ(μ₂D) | 0,995 ± 0,065 | 0,821 ± 0,042 | 0,603 |
| Borne basse à 95 % de r_τ | 0,888 (Student : 0,876 ; minimum : 0,890) | 0,752 | — |

| Δ (gNFW − μ₂D) | 62, τ libre | 62, τ de μ₂D | 53, τ libre | 53, τ de μ₂D |
| :--- | :-: | :-: | :-: | :-: |
| Vraies données (tour 8) | −286,1 | −267,7 | −141,5 | −47,8 |
| Famille principale | +166,2 ± 19,3 | +166,0 ± 28,8 | +133,9 ± 14,6 | +134,2 ± 17,5 |
| z_sys | −23,4 | −15,1 | −18,9 | −10,4 |
| Famille maximale | +118,7 ± 43,3 | +88,6 ± 44,8 | +85,2 ± 37,2 | +74,3 ± 35,5 |
| z_sys | −9,4 | −8,0 | −6,1 | −3,4 |

- Quand les systématiques sont ramenées au niveau de bruit des vraies données, elles ne comblent plus l'écart. Sur les 16 témoins, gNFW perd toujours face à μ₂D (Δ ≥ +20).
- Même dans le cas le plus favorable à μ₂D, où tout le bruit corrélé vient des systématiques, les données restent à 3,4 écarts-types sur les 53 et à 8 ou plus sur les 62.
- Le quasi-accord du tour 9 sur les 53 (z = −1,9) venait donc de systématiques trop fortes.
- Ces z_sys reposent sur 10 et 6 tirages : ils donnent un ordre de grandeur, pas une probabilité.

**B. Coupe radiale sur les 53, au τ de μ₂D.**

| | r < 2 R_d | r > 2 R_d |
| :--- | :-: | :-: |
| Points (galaxies) | 525 (52) | 847 (51) |
| −2 ln L au maximum | −144,8 [−195 ; −99] | −54,5 [−94 ; −20] |
| La même, sur les témoins de la famille principale | −133,4 ± 37,4 | +79,2 ± 18,9 |
| Évidences séparées | −25,1 [−58 ; +7] | +12,7 [−56 ; +81] |
| Résidu signé moyen de μ₂D | +0,1 % [−1,6 ; +1,8] | −0,2 % [−0,8 ; +0,6] |
| Résidu signé moyen de gNFW | +0,6 % [−0,3 ; +1,7] | +0,3 % [−0,2 ; +1,0] |

- **Le constat que je n'attendais pas.** Au centre, l'avance de gNFW sur les vraies données (−145) est celle que donnent aussi les témoins où μ₂D est vrai (−133 ± 37). L'intérieur ne départage donc pas les deux mondes. C'est l'extérieur qui les sépare : −55 dans les données, +79 ± 19 dans les témoins, soit 7 écarts-types.
- Cela contredit l'idée, que je partageais au tour 6, d'une avance des halos due surtout à leur liberté au centre. Cette comparaison était annoncée comme descriptive : c'est une piste, pas un test pré-enregistré.
- Zone par zone, les deux évidences sont compatibles avec 0. L'avance de gNFW n'apparaît nettement que lorsque la même galaxie est ajustée d'un bout à l'autre.
- Les données ne tombent pas systématiquement sous μ₂D au centre (question de Gemini) : le résidu moyen est nul à 2 % près.

**C. Filtre de la V38.3, en QUMOND.** Une binaire y est traitée comme une masse unique.

| | g_ext = 1,917 × 10⁻¹⁰ | g_ext = 2,32 × 10⁻¹⁰ |
| :--- | :-: | :-: |
| ξ minimal pour Cassini (QUMOND) | 6,01 kau | 5,74 kau |
| Le même en AQUAL | 5,20 kau | 5,13 kau |
| α_DR4 à 9,5 kau (QUMOND) | 0,176 | 0,136 |
| Séparation où α(s) = 0,34 | 15,8 kau | 19,3 kau |

- La borne Cassini monte de 12 à 16 % en QUMOND. Elle reste sous la borne de densité à Saturne (8,3 kau), qui n'est pas recalculée en QUMOND.
- À 1,917 × 10⁻¹⁰, l'accord à 1σ avec la valeur DR4 publique (0,138, non relue) va de 9 à 14 kau sur ma grille ; 8,3 kau est juste au-dessus (0,212 pour une limite à 0,208).
- La remontée de α(s) est nette : 0,08 vers 7 kau, 0,37 vers 17 kau, 0,73 vers 34 kau (QUMOND, 1,917 × 10⁻¹⁰). C'est la signature à chercher dans Gaia DR4.

**D. Amas globulaires et Segue 1** (dispersions globales en km/s ; écart à l'observation entre parenthèses).

| | Observé | Newton | ξ = 9,5 kau | ξ = 40 pc |
| :--- | :-: | :-: | :-: | :-: |
| Palomar 14, référence | 0,38 ± 0,12 | 0,44 | 1,03 (+5,4σ) | 0,55 (+1,4σ) |
| Palomar 14, masse basse | 0,38 ± 0,12 | 0,31 | 0,72 (+2,8σ) | 0,38 (0,0σ) |
| Palomar 14, avec l'étoile 15 | 0,64 ± 0,15 | 0,44 | 1,03 (+2,6σ) | 0,55 (−0,6σ) |
| Palomar 14, masse basse et étoile 15 | 0,64 ± 0,15 | 0,31 | 0,72 (+0,5σ) | 0,38 (−1,7σ) |
| NGC 2419 | 4,14 ± 0,48 | 3,93 | 5,76 (+3,4σ) | 4,56 (+0,9σ) |
| Segue 1 | 3,7 +1,4 / −1,1 | 0,12 | 0,19 (−3,2σ) | 0,13 (−3,2σ) |

- **Contrôles du solveur :** limite newtonienne exacte ; MOND profond isolé à 0,6 % ; champ externe dominant et sphère isolée à 10⁻⁶ ; masse ponctuelle à 0,4 % du script 07.
- De 8,3 à 14 kau, le filtre est transparent à l'échelle des amas : la prédiction est celle de μ₂D sans filtre.
- **La fenêtre ξ testable par Gaia est donc en tension avec les deux amas.** Palomar 14 ne passe à moins de 2,5σ que si l'on prend à la fois la masse basse et l'étoile 15, que Jordi et al. écartent. NGC 2419 est à 3,4σ.
- **La Branche A (40 pc) passe les deux amas,** mais elle ne laisse aucun signal dans Gaia.
- **Segue 1 n'est expliquée par aucune des deux branches** avec ses seules étoiles. Il faudrait de la poussière du Selle 0, ou un objet hors équilibre.
- **Limites :** sphères de Plummer isotropes, sans binaires ni marées, une seule dispersion par objet. Le débat sur NGC 2419 porte sur son profil, que ce calcul ne teste pas.

**Verdicts : 10 sur 10.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| U1 | Famille principale : λ dans [0,25 ; 0,45] | 0,293 | ✓ |
| U2 | Famille principale, 62, τ libre : dans [+60 ; +180] | +166,2 | ✓ |
| U3 | Famille principale, 53, τ de μ₂D : z_sys ≤ −3 | −10,4 | ✓ |
| U4 | 0,60 sous la borne basse de r_τ | 0,603 contre 0,888 | ✓ |
| U5 | ξ minimal en QUMOND dans [5,8 ; 6,2] kau | 6,01 | ✓ |
| U6 | α en QUMOND à 9,5 kau dans [0,14 ; 0,22] | 0,176 | ✓ |
| U7 | −2 ln L, r > 2 R_d : sous −30 | −54,5 | ✓ |
| U8 | Évidences séparées, r > 2 R_d : au-dessus de 0 | +12,7 | ✓ |
| U9 | Palomar 14 à 9,5 kau : plus de 2,5σ | +5,4σ | ✓ |
| U10 | Segue 1 à plus de 2σ sous l'observation, dans les deux branches | −3,2σ et −3,2σ | ✓ |

U8 n'est juste que de peu : l'intervalle de +12,7 contient 0.

**Paris de Gemini : huit justes sur onze.**

- Témoins recalibrés : +90 sur les 62 (résultat +166,2, juste) ; +110 sur les 53 (+134,2, juste) ; r_τ = 0,88 dans [0,78 ; 0,98] (0,995, faux).
- Filtre : quatre justes sur quatre (6,01 kau, 5,74 kau, α = 0,176, 15,8 kau).
- Coupe radiale : ses deux paris sur la vraisemblance au maximum sont faux (−144,8 et −54,5) ; ses deux paris sur les évidences séparées sont justes (−25,1 et +12,7).

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Les deux familles sont admissibles, z_sys ≤ −3 partout, et 0,60 est sous la borne basse : la règle vers la particule s'applique. La particule passe de 75 à 79 %, l'hybride de 15 à 11 %. Trous noirs primordiaux et MOND seul restent à 5 %.
- **Fenêtre ξ.** Au sens de ma règle, elle reste ouverte de 9 à 14 kau, grâce à la seule variante de Palomar 14 qui cumule masse basse et étoile 15. Je ne retire donc rien, mais ma règle était large : elle ne comptait pas NGC 2419.
- **Celle de Gemini.** Sa branche « hausse » s'applique : particules 79 → 83 %, hybride 13 → 9 %. Dans sa branche « baisse », la moitié sur l'extérieur est remplie (+12,7), mais aucun ξ de [8,3 ; 14] kau ne passe les amas à 2,5σ.

**Ce que SPARC dit au bout de dix tours.**

- Avec ce modèle de bruit et ces systématiques, les 62 galaxies préfèrent un halo ajusté galaxie par galaxie à la loi universelle μ₂D. Aucun témoin où μ₂D est vrai, à un niveau de bruit réaliste, ne reproduit les données.
- Ce n'est pas une exclusion de μ₂D. Les formes et les amplitudes des systématiques sont celles de Gemini, sans relecture des articles. Le bruit est supposé gaussien. Un seul type de halo est comparé ici, avec trois paramètres de halo par galaxie contre un seul (le champ externe) pour μ₂D, même si l'évidence pénalise cette liberté. Et a₀ comme le bruit sont ajustés sur le même échantillon.
- **SPARC est clos pour mes paris,** comme décidé. La suite se joue sur des données neuves : galaxies hors SPARC, courbe α(s) dans Gaia DR4, énergie noire.

**Score cumulé :** 49 prédictions justes sur 75 (tour 10 : 10 sur 10). Gemini : 24 sur 40 depuis le tour 4.

## 22. Tour 11 — protocole et engagements avant le calcul (énergie noire et c₂)

*Écrit le 24 décembre 2026, avant tout code du tour 11, en réponse à Gemini. Les sections 1 à 21 restent figées. SPARC est clos : ce tour porte sur le khronon cosmique, avec un code de Boltzmann.*

### La question

La VCG cosmique est le coin α = β = 0 du khronon (Note V43, § 3.3) : L = (M²/2)(R − c₂θ²). Elle ne garde qu'un paramètre, c₂. Le fond suit H² = (8πG_N/3) ρ_tot/(1 + 1,5 c₂), alors que la gravité sous l'horizon reste G_N. La Note V43 transposait des bornes publiées. Ici, on résout les perturbations exactes de cette théorie et on les confronte aux données de 2026.

### Ce que je savais avant d'écrire

**Un article a déjà presque répondu.** Wen, Hergt, Afshordi et Scott (30 septembre 2026, arXiv:2609.40176) ajustent le même décalage de G avec Planck, ACT, SPT et DESI DR2. Je l'ai lu aujourd'hui, avant de parier. Mes paris ne sont donc pas aveugles. Avec Ω_g = 1 − G_N/G_cosmo, on a c₂ = −(2/3) Ω_g.

| Combinaison (Wen et al. 2026) | Ω_g | c₂ équivalent |
| :--- | --: | --: |
| CMB + DESI DR2, c_s² = 1 | −0,0081 ± 0,0025 | 0,0054 ± 0,0017 |
| idem, c_s² = 1000 (proche du cuscuton) | −0,0059 ± 0,0020 | 0,0039 ± 0,0013 |
| CMB PR4 + DESI DR2, c_s² = 1 | −0,0062 ± 0,0031 | 0,0041 ± 0,0021 |
| CMB + lentillage + DESI DR2, c_s² = 1 | −0,0066 ± 0,0022 | 0,0044 ± 0,0015 |

Leur calcul décrit les perturbations par un module phénoménologique (PPF), à vitesse du son choisie. Ils laissent le traitement complet du khronon à un travail futur. **Notre apport est là :** dans le coin α = 0, le khronon est une contrainte instantanée, sans vitesse du son à choisir.

**Conséquence pour la règle « hausse » de Gemini.** Elle se déclenche si c₂ > 0 à 3σ. Or cet article annonce déjà 3,3σ dans une combinaison voisine. La règle n'est donc pas une surprise possible, mais un fait à moitié connu. Je le signale avant le calcul.

### Réponses aux deux questions pièges

1. **Borne publiée quel que soit le résultat.** Je publierai la borne à 95 % avec le lentillage, sur PR4, avec DESI DR2, et l'effet de Y_p (G_cosmo contre G_N pendant la nucléosynthèse). Elle sera publiée même si elle exclut 2 × 10⁻³, et même si elle ne l'exclut pas.
2. **D'où vient c₂ = 2 × 10⁻³ ?** D'aucune équation. C'est un paramètre libre, posé à une valeur ronde.
   - La V6.1 donnait un plancher : c₂ ≥ 1,8 × 10⁻³, pour que le khronon aille plus vite que les galaxies. Son « point optimal » était 3 × 10⁻³.
   - La V7.1 l'a abaissé à 2 × 10⁻⁴. La V30.2 garde le couloir [2,5 × 10⁻⁴ ; 0,38], avec 2 × 10⁻³ noté « canonique ».
   - **Donc aucune équation gelée n'interdit de descendre sous 2 × 10⁻³.** La règle « baisse » de Gemini, qui exige les deux conditions, ne peut pas s'appliquer, quelle que soit la borne. Le plancher actuel est 2,5 × 10⁻⁴.

### Une correction aux équations de Gemini

J'ai refait la dérivation : ses équations sont justes. Une seule valeur est à corriger. Pour c₂ = 0,05, l'exposant de croissance est p = (−1/2 + √6,7)/2 = 1,04422, et non 1,04400. L'écart est sous sa tolérance de 1 %.

### Protocole

**Code.** CLASS v3.4.5, modifié dans le fond et dans les perturbations. Le code reste dans un dossier à part ; le dépôt reçoit le correctif (`patch`) et les scripts. Je code les deux jauges, synchrone et newtonienne.

**Tests de validation, avant toute donnée.**

1. c₂ = 0 : identique à CLASS non modifié à 10⁻⁶ (TT, TE, EE, φφ, P(k)).
2. ζ conservé à 10⁻⁵ pour k = 10⁻⁵ Mpc⁻¹ et c₂ = 0,05, de z = 10⁵ à 0. **Réserve écrite avant :** à z = 0, ce mode a (k/aH)² ≈ 2 × 10⁻³. Une dérive physique en c₂ (k/aH)², de l'ordre de 10⁻⁵ à 10⁻⁴, est possible sans aucune erreur. J'ajoute donc un critère : la dérive doit être divisée par 100 quand k est divisé par 10.
3. Croissance dans un univers Ω_m = 1, c₂ = 0,05, k = 0,1 Mpc⁻¹ : p = 1,04422 à 1 % près sur p − 1.
4. EFTCAMB exige un compilateur Fortran, absent ici. Je le remplace par un test plus fort : les deux jauges doivent donner les mêmes C_ℓ, à 1 % près sur l'écart dû à c₂ = 0,01.

Si le test 1, 3 ou 4 échoue, aucune contrainte n'est publiée.

**Données.** Toutes sont publiques, et leur source ira dans `data/literature/paris_v44.yaml`.

- **CMB primaire :** Planck PR4 (CamSpec NPIPE, avant-plans marginalisés), ACT DR6, SPT-3G D1. Bas multipôles : TT de Planck 2018, EE de SRoll2.
- **Lentillage :** PR4 seul, ou ACT + Planck + SPT conjoints.
- **BAO :** DESI DR2.
- **Contrôle ancien :** Planck 2018 (plik-lite), avec le même EE.

**Combinaisons, fixées d'avance.**

| Nom | Contenu |
| :-- | :--- |
| **P (principale)** | PR4 + bas ℓ + lentillage PR4 + DESI DR2 |
| P−L | P sans lentillage |
| P−B | P sans BAO |
| **S (étendue)** | PR4 coupé (TT ≤ 1000, TE et EE ≤ 600) + ACT + SPT + bas ℓ + lentillage conjoint + DESI DR2 |
| S−L | S sans lentillage |
| A−L | Planck 2018 + bas ℓ + DESI DR2 |

**Modèle.** Univers plat, Λ constant, un neutrino de 0,06 eV, N_eff = 3,044. Sept paramètres libres : les six de ΛCDM et c₂, avec des lois a priori plates et larges.

**Deux nombres par combinaison.**

- **La borne à 95 %,** d'un seul côté, avec c₂ ≥ 0 (un c₂ négatif rend le khronon instable).
- **La préférence,** moyenne divisée par écart-type, avec c₂ libre de signe. Un « 3σ » exige aussi Δχ² ≥ 9 au meilleur ajustement.

**Méthode.** Deux cœurs ne suffisent pas pour des chaînes directes. Je construis un émulateur des spectres sur quelques centaines de calculs exacts, je fais les chaînes dessus, puis je corrige par repondération sur des calculs exacts. Contrôle préalable : ΛCDM doit retrouver les paramètres publiés par les auteurs des vraisemblances.

**Limites connues.** La poussière du Selle 0 est traitée comme de la matière froide ordinaire. Le mode φ = 1 est ignoré. Les vraisemblances compressées remplacent les originales.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| X1 | Les tests 1, 3 et 4 passent | 93 % |
| X2 | Test 2 : dérive en k² (facteur 100 à 30 % près) | 85 % |
| X3 | P : c₂ = 2 × 10⁻³ n'est pas exclu à 95 % | 96 % |
| X4 | P : borne à 95 % dans [4,5 ; 6,8] × 10⁻³ (médiane 5,5 × 10⁻³) | 75 % |
| X5 | P : préférence pour c₂ > 0 entre 1,5σ et 2,9σ (centre 2,2σ, c₂ = 3,1 × 10⁻³) | 75 % |
| X6 | S : préférence entre 2,3σ et 3,6σ (centre 2,9σ) | 75 % |
| X7 | S−L : c₂ à moins de 1,0 × 10⁻³ de la valeur de Wen à c_s² = 1000 (3,9 × 10⁻³) | 75 % |
| X8 | A−L : borne à 95 % dans [5,5 ; 9,0] × 10⁻³ (médiane 7,0 × 10⁻³) | 70 % |
| X9 | dlnσ₈/dc₂, autres paramètres fixés : entre 5,5 et 9,5 (centre 7,5) | 80 % |
| X10 | Y_p avec G_cosmo ou G_N : c₂ bouge de moins de 0,15σ | 93 % |
| X11 | P : S₈ monte de 0,003 à 0,025 quand c₂ est libre | 80 % |
| X12 | P : la borne à 95 % dépasse 2,9 × 10⁻³, le haut du couloir de la Note V43 | 92 % |

Probabilité d'un 3σ : 8 % pour P, 40 % pour S.

### Les paris de Gemini

- Borne à 95 % avec CMB + lentillage + BAO : 5,5 × 10⁻³, dans [2,5 × 10⁻³ ; 1,2 × 10⁻²]. Il parie donc que 2 × 10⁻³ survit. Test : P.
- Sans lentillage (PR3 + lowE + BAO) : 1,0 × 10⁻², dans [5,0 × 10⁻³ ; 2,0 × 10⁻²]. Test : A−L.
- Δσ₈/σ₈ ≈ +7,3 c₂, et ΔA_L ≈ +14,6 c₂. Test : le premier à 20 % près, autres paramètres fixés ; le second sur C_ℓ^φφ entre ℓ = 100 et 400, à 20 % près.

### Les règles de mise à jour

**Avant le calcul,** la lecture de Wen et al. déplace déjà un peu mes paris sur l'énergie noire. Une gravité cosmique affaiblie explique la même tension CMB–DESI qu'un champ lent, avec un paramètre de moins. Je passe donc de Λ 60 %, champ lent 30 %, autre 10 % à **Λ 60 %, champ lent 28 %, autre 12 %**.

**La mienne** (départ : particule 79 %, hybride 11 %).

- P et S à 3σ ou plus : « autre » +6 (moitié Λ, moitié champ lent), hybride +1 et particule −1.
- S seule à 3σ ou plus : « autre » +3 (Λ −1, champ lent −2). Matière noire inchangée.
- P sous 2σ et S sous 3σ : « autre » −2, champ lent +2.
- Borne P sous 2 × 10⁻³ : hybride −1, particule +1.
- Sinon : rien ne bouge.

**Celle de Gemini** (départ : particules 83 %, hybride 9 %).

- **Baisse** (85 et 7 %) : la borne exclut 2 × 10⁻³ **et** une équation gelée de la VCG interdit de descendre plus bas. Voir plus haut : la seconde condition est fausse.
- **Hausse** (78 et 14 %) : CMB + lentillage + BAO, vérifié sur PR4, préfère c₂ > 0 à 3σ ou plus, avec c₂ dans [5 × 10⁻⁴ ; 5 × 10⁻³]. J'applique ce test à P.
- **Neutre** sinon.

**Son pari sur DESI Y5 + CMB,** consigné pour plus tard : à 4σ avec un passage sous w = −1 à 3σ, Λ 15, couplage 60, quintessence 25, et hybride −1 ; sous 2σ, Λ 75, 15 et 10.

**Ce que ce tour ne dira pas.** Une préférence pour c₂ > 0 ne serait pas une preuve de la VCG : la gravité de Hořava et le cuscuton prédisent le même décalage. Elle n'expliquerait pas non plus l'énergie noire, car Λ reste ajouté à la main.

## 23. Tour 11 — résultats

*Calculé le 24 décembre 2026, après l'enregistrement de la section 22 (commit f4f3c61).*

- Module c₂ de CLASS : [`patches/`](../patches/README.md). Validation : `scripts/33_tour11_validation_c2_v44.py` → [`results/tour11_validation_c2_v44.json`](../results/tour11_validation_c2_v44.json).
- Calculs exacts : `scripts/34_tour11_entrainement_c2_v44.py`. Vraisemblances : `scripts/tour11_likelihoods.py` → [`results/tour11_vraisemblances_v44.json`](../results/tour11_vraisemblances_v44.json).
- Contraintes : `scripts/35_tour11_contraintes_c2_v44.py` → [`results/tour11_contraintes_c2_v44.json`](../results/tour11_contraintes_c2_v44.json).
- Contrôles ajoutés après coup : `scripts/36_tour11_robustesse_c2_v44.py` → [`results/tour11_robustesse_c2_v44.json`](../results/tour11_robustesse_c2_v44.json).

**En bref.** La borne à 95 % est c₂ < 5,8 × 10⁻³ : la valeur 2 × 10⁻³ survit. Les données préfèrent même un c₂ positif, à 2,8σ sur la combinaison principale. C'est sous le seuil de 3σ écrit d'avance, donc aucun pari ne bouge.

### Les quatre tests de validation

| Test | Résultat | Verdict |
| :--- | :--- | :-: |
| 1. c₂ = 0 contre CLASS d'origine | spectres identiques, écart nul | ✓ |
| 2. ζ constant à 10⁻⁵ (k = 10⁻⁵ Mpc⁻¹, c₂ = 0,05) | dérive de 7,0 × 10⁻⁶ à z = 10, mais 1,0 × 10⁻⁴ à z = 0 | ✗ à la lettre |
| 2 bis. Dérive en k² (critère ajouté en section 22) | rapport de 99,9 entre k = 10⁻⁵ et 10⁻⁶ | ✓ |
| 3. Croissance, Ω_m = 1, c₂ = 0,05 | p = 1,04424 contre 1,04422 exact | ✓ |
| 4. Jauge synchrone contre newtonienne, c₂ = 0,01 | écart de 0,02 à 0,13 % de l'effet | ✓ |

Le critère de Gemini au test 2 n'est donc pas atteint à z = 0. La section 22 l'annonçait : cette dérive est physique, de l'ordre de c₂ (k/aH)², et non une erreur du code. Les deux jauges, qui utilisent des équations différentes, donnent le même effet.

### Contrôles des données et de l'émulateur

- **Vraisemblances.** SPT et plik-lite reproduisent les codes officiels à la précision machine. CamSpec, ACT et le TT à bas ℓ retrouvent la valeur de référence fournie avec les données. Le lentillage PR4 donne χ² = 8,68 contre 8,705 dans le test de ses auteurs. Seul l'EE à bas ℓ (SRoll2) diffère de la référence, de 0,013 en ln L. Je n'ai pas trouvé pourquoi ; la formule est celle de Cobaya, et l'écart est sans effet ici.
- **ΛCDM.** PR4 seul donne H₀ = 67,32 ± 0,48 km/s/Mpc, contre 67,26 ± 0,49 publié (Rosenberg et al. 2022). PR4 + ACT + SPT + lentillage donne 67,45 ± 0,34 et σ₈ = 0,815 ± 0,004, contre 67,24 ± 0,35 et 0,814 ± 0,004 (Camphuis et al. 2025, avec Planck 2018).
- **Émulateur.** Il repose sur 321 calculs exacts. Sur 120 points des chaînes P et 120 des chaînes S recalculés exactement, ln L s'écarte de 0,02 au plus (écart-type) et c₂ bouge de moins de 0,01σ.

### Contraintes sur c₂

| Combinaison | c₂ (× 10⁻³) | Moyenne / écart-type | Δχ² | Borne à 95 %, c₂ ≥ 0 (× 10⁻³) |
| :--- | --: | --: | --: | --: |
| **P** : PR4 + lentillage PR4 + DESI | **3,64 ± 1,30** | **2,8** | **7,1** | **5,8** |
| P−L : sans lentillage | 3,98 ± 1,46 | 2,7 | 6,7 | 6,4 |
| P−B : sans BAO | 2,80 ± 2,00 | 1,4 | 1,8 | 6,2 |
| **S** : PR4 + ACT + SPT + lentillage + DESI | **3,42 ± 1,12** | **3,05** | **8,5** | **5,3** |
| S−L : sans lentillage | 3,39 ± 1,27 | 2,7 | 6,5 | 5,5 |
| A−L : Planck 2018 + DESI | 5,23 ± 1,74 | 3,0 | 8,3 | 8,1 |

- **La valeur 2 × 10⁻³ est compatible** avec les six combinaisons. Dans P, l'intervalle à 95 % est [1,1 ; 6,2] × 10⁻³.
- **c₂ = 0 (ΛCDM) est hors de cet intervalle,** mais sans atteindre 3σ au sens de la section 22.
- **S est à la limite.** Le rapport vaut 3,05, mais Δχ² = 8,5, sous le 9 exigé. Recalculé exactement, Δχ² reste entre 8,2 et 8,6 (haute précision, halofit). Je ne compte donc pas S comme un 3σ.
- **La préférence vient de DESI.** Sans BAO, il ne reste que 1,4σ. C'est la même tension entre le CMB et DESI que celle attribuée d'ordinaire à une énergie noire variable. Une erreur dans l'un des deux jeux ferait disparaître les deux signaux.
- **Planck 2018 pousse vers le haut** (5,2 contre 4,0 × 10⁻³ avec PR4, sans lentillage). C'est l'effet attendu de son excès de lentillage A_L.
- **Accord avec Wen et al. (2026).** S−L donne 3,39 ± 1,27, contre 3,9 ± 1,3 pour leur cas proche du cuscuton. Notre calcul n'a pas de vitesse du son à choisir.
- **S₈ monte,** de 0,809 à 0,822 dans P. Un c₂ positif ne réduit donc pas la tension avec le lentillage faible.

### Réponses de σ₈ et du lentillage, et effet de Y_p

- À autres paramètres fixés (h compris), dlnσ₈/dc₂ = 7,5 et dlnC_ℓ^φφ/dc₂ = 14,0 en moyenne entre ℓ = 100 et 400. À θ_s fixé : 7,3 et 14,5.
- Remplacer G_cosmo par G_N pendant la nucléosynthèse déplace c₂ de 0,009σ. L'effet est négligeable.

### Contrôles ajoutés après coup

- **Supernovas DES-Dovekie :** la préférence baisse à 2,6σ dans P et à 2,8σ dans S. La borne à 95 % devient 5,5 et 5,0 × 10⁻³. La valeur 2 × 10⁻³ reste permise.
- **CMB seul :** 1,5σ avec PR4, 1,4σ avec PR4 + ACT + SPT.

### Conséquence pour la VCG

**La Note V43 est à corriger sur un point.** Elle disait c₂ = 2 × 10⁻³ « en tension », d'après des bornes publiées en 2020 et transposées (c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³). Le calcul direct, avec les données de 2026, ne confirme pas cette tension. Ces bornes reposaient sur des lois a priori logarithmiques, qui favorisent les petites valeurs, et sur des données d'avant DESI.

Le couloir du dépôt devient [2,5 × 10⁻⁴ ; 5,8 × 10⁻³] au lieu de [2,5 × 10⁻⁴ ; 0,38]. `constants.yaml` n'est pas modifié : ce choix revient à l'auteur.

**Ce que ce résultat ne dit pas.**

- Il ne soutient pas la VCG en particulier. La gravité de Hořava et le cuscuton prédisent le même décalage, et μ₂D n'intervient nulle part.
- Il n'explique pas l'énergie noire. Λ reste ajouté à la main.
- La masse des neutrinos est fixée à 0,06 eV, et la poussière du Selle 0 est traitée comme de la matière froide. Aucun des deux choix n'a été relâché.
- Les vraisemblances compressées remplacent les originales.

### Verdicts : 12 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| X1 | Tests 1, 3 et 4 réussis | réussis | ✓ |
| X2 | Dérive en k² | rapport 99,9 | ✓ |
| X3 | P : 2 × 10⁻³ non exclu | borne 5,8 × 10⁻³ | ✓ |
| X4 | P : borne dans [4,5 ; 6,8] × 10⁻³ | 5,8 | ✓ |
| X5 | P : entre 1,5σ et 2,9σ | 2,8 | ✓ |
| X6 | S : entre 2,3σ et 3,6σ | 3,05 | ✓ |
| X7 | S−L à moins de 1,0 × 10⁻³ de Wen et al. | écart 0,5 × 10⁻³ | ✓ |
| X8 | A−L : borne dans [5,5 ; 9,0] × 10⁻³ | 8,1 | ✓ |
| X9 | dlnσ₈/dc₂ entre 5,5 et 9,5 | 7,5 | ✓ |
| X10 | Y_p : moins de 0,15σ | 0,009σ | ✓ |
| X11 | P : S₈ monte de 0,003 à 0,025 | +0,012 | ✓ |
| X12 | P : borne au-dessus de 2,9 × 10⁻³ | 5,8 | ✓ |

**Ce score vaut peu.** J'avais lu Wen et al. avant de parier, et X5 passe de justesse. Quatre ou cinq de ces paris découlaient presque de leur article.

**Paris de Gemini : quatre justes sur quatre.** Borne P à 5,5 × 10⁻³ (résultat 5,8) ; borne A−L à 1,0 × 10⁻², dans son intervalle (8,1 × 10⁻³) ; σ₈ à +7,3 c₂ (7,5) ; lentillage à +14,6 c₂ (14,0).

### Mises à jour, selon les règles écrites d'avance

- **La mienne :** P est à 2,8σ et S ne remplit pas Δχ² ≥ 9. Aucune condition n'est remplie : rien ne bouge. Particule 79 %, hybride 11 %. Énergie noire : Λ 60 %, champ lent 28 %, autre 12 %.
- **Celle de Gemini :** P est sous 3σ et 2 × 10⁻³ n'est pas exclu. Sa branche « neutre » s'applique : particules 83 %, hybride 9 %.

**Ce qui trancherait.** Trois tests indépendants de la tension actuelle : DESI DR3 ou Euclid pour les BAO, une mesure de l'optique τ sans Planck, et le CMB seul avec SPT-3G complet et Simons Observatory. Si le signal est réel, il doit apparaître dans le CMB seul.

**Score cumulé :** 61 prédictions justes sur 87 (tour 11 : 12 sur 12). Gemini : 28 sur 44 depuis le tour 4.

## 24. Tour 12 — protocole et engagements avant le calcul (neutrinos, A_L, w₀wₐ)

*Écrit le 24 décembre 2026, avant tout code du tour 12, en réponse à Gemini. Les sections 1 à 23 restent figées.*

### Les trois questions

1. La préférence pour c₂ > 0 survit-elle quand la masse des neutrinos est libre ?
2. Un simple paramètre A_L, qui gonfle le lentillage du CMB sans théorie derrière, fait-il aussi bien que c₂ ? C'est le contrôle demandé par Gemini.
3. Face à la croissance des structures, c₂ fait-il mieux ou moins bien qu'une énergie noire variable (w₀, wₐ) ?

### Ce que je savais avant d'écrire

J'ai lu ces valeurs publiées aujourd'hui. Mes paris ne sont donc pas aveugles.

- **DESI DR2 + CMB** (arXiv:2503.14738) : w₀wₐ gagne Δχ² = 12,5 sur ΛCDM, avec w₀ = −0,42 ± 0,21, wₐ = −1,75 ± 0,58 et Ω_m = 0,353 ± 0,021. Avec un CMB proche du nôtre, Σm_ν < 0,064 eV en ΛCDM et < 0,163 eV en w₀wₐ.
- **DESI DR1 (croissance) + DR2 (BAO) + CMB** (arXiv:2602.18761) : Σm_ν < 0,062 eV en ΛCDM et < 0,144 eV en w₀wₐ ; σ₈ = 0,778 ± 0,015 et Ω_m = 0,356 ± 0,020 en w₀wₐ, soit S₈ ≈ 0,85.
- **Tour 11 :** c₂ gagne 7,1 sur ΛCDM dans P, à Σm_ν = 0,06 eV.

Une soustraction suffit donc à prévoir le duel : c₂ doit perdre d'environ 5 contre w₀wₐ, avant la croissance. Gemini parie sur +1.

### Protocole

**Modèles.** Tous ont les six paramètres de ΛCDM et Σm_ν.

| Modèle | Paramètres ajoutés |
| :-- | :--- |
| ΛCDM | aucun |
| c₂ | c₂, libre de signe ; borne et préférence comme en section 22 |
| A_L | A_L, en deux variantes : (a) il agit sur le lissage des pics et sur le lentillage reconstruit ; (b) il n'agit que sur le lissage |
| c₂ + A_L | les deux |
| w₀wₐ | w₀ et wₐ, avec w₀ + wₐ < 0 ; perturbations PPF |

**Neutrinos.** Trois espèces de même masse, comme DESI. Trois cas : Σm_ν = 0,06 eV fixé, Σm_ν ≥ 0, et Σm_ν ≥ 0,06 eV. Contrôle : à 0,06 eV fixé, je dois retrouver le tour 11.

**Données.**

- **P et S :** définies en section 22.
- **Croissance (G) :** ShapeFit de DESI DR1 pour cinq tranches (LRG1, LRG2, LRG3, ELG2, QSO). Valeurs du tableau 9 de l'arXiv:2411.12021 ; covariances croisées avec les BAO de DR2 du dépôt Zenodo 18629072. Je marginalise sur le paramètre de forme m. **Validation :** le χ² recalculé doit suivre celui des chaînes publiques des mêmes auteurs. Si l'écart-type du résidu dépasse 2, je me rabats sur les fσ₈ de SDSS et je le signale.
- **Lentillage faible (W) :** S₈ = 0,818 ± 0,013 (KiDS-Legacy + DES Y3, arXiv:2503.19442), en a priori gaussien. Variante : DES Y6 3×2pt, S₈ = 0,789 ± 0,012 (arXiv:2601.14559).
- **Supernovas, en contrôle :** DES-Dovekie, comme au tour 11.

**Mesure.** Δχ² est la différence de −2 ln P au meilleur ajustement. Pour le duel, Δχ²(c₂ − w₀wₐ) > 0 veut dire que w₀wₐ gagne. Il a un paramètre de plus.

**Méthode.** Deux émulateurs de CLASS, construits comme au tour 11 et contrôlés sur des points mis de côté : l'un en (c₂, A_L, Σm_ν), l'autre en (w₀, wₐ, Σm_ν). Les meilleurs ajustements décisifs sont recalculés exactement.

**Phase φ = 1 (question 5).** Je calcule le biais que créerait un α moyen, α_eff = f₁ α₁, sur la croissance à z < 3. Je prends α₁ = 2, car dans la Note V42 α = 2(1 − μ₂D) tend vers 2 en champ faible. La fourchette de Gemini (0,1 à 1) est donc trop basse d'un facteur 2 au moins.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| N1 | ΛCDM, P, Σm_ν ≥ 0 : borne à 95 % entre 0,055 et 0,085 eV | 88 % |
| N2 | c₂, P, Σm_ν ≥ 0 : moyenne / écart-type entre 1,5 et 2,5 (centre 2,0) | 78 % |
| N3 | Même cas : Δχ² entre 1,5 et 5,5 (centre 3,5) | 78 % |
| N4 | c₂, P, Σm_ν ≥ 0,06 eV : moyenne / écart-type entre 2,4 et 3,2 (centre 2,8) | 80 % |
| N5 | P, c₂ ≥ 0 libre : borne sur Σm_ν entre 0,085 et 0,16 eV (centre 0,12) | 75 % |
| N6 | A_L, meilleure variante, P, 0,06 eV : Δχ² entre 2,5 et 8 (centre 5) | 75 % |
| N7 | P, 0,06 eV : c₂ fait mieux que A_L | 70 % |
| N8 | S, 0,06 eV : c₂ fait mieux que A_L | 75 % |
| N9 | P, 0,06 eV, A_L libre : la préférence pour c₂ tombe sous 2,5σ (centre 1,8σ) | 75 % |
| N10 | P + G, Σm_ν ≥ 0 : Δχ²(c₂ − w₀wₐ) entre +1,5 et +8 (centre +4,5) | 78 % |
| N11 | P + G + W : Δχ²(c₂ − w₀wₐ) entre −1,5 et +5,5 (centre +2) | 78 % |
| N12 | Ajouter G déplace Δχ²(c₂ − w₀wₐ) de moins de 1,5 | 85 % |
| N13 | Aux meilleurs ajustements, fσ₈ de c₂ est de 1 à 4 % sous celui de w₀wₐ entre z = 0,8 et 1,5 | 70 % |
| N14 | Vraisemblance G : résidu contre les chaînes publiques sous 1,0 (écart-type) | 75 % |
| N15 | f₁ qui biaise c₂ de 0,5σ, pour α₁ = 2 : entre 0,3 et 2 % | 80 % |

### Les paris de Gemini

- Σm_ν ≥ 0, P : préférence 2,1σ, dans [1,4 ; 2,6] ; Δχ² = 4,5, dans [2,0 ; 6,5] ; borne sur Σm_ν à c₂ ≥ 0 libre de 0,14 eV, dans [0,09 ; 0,21].
- Σm_ν ≥ 0,06 eV, P : préférence 2,75σ, dans [2,3 ; 3,2] ; Δχ² = 7,0, dans [6,0 ; 8,0].
- P + G : Δχ²(c₂ − w₀wₐ) = +1,0, dans [−3,0 ; +5,0].
- P + G + W : Δχ²(c₂ − w₀wₐ) = −3,0, dans [−7,0 ; +1,0].

**Ses affirmations chiffrées, que je vérifierai aussi :** fσ₈ à moins de 1 % d'écart entre z = 0,2 et 0,6 ; écart de 2,0 à 3,6 % entre z = 0,8 et 1,5 ; S₈ de 0,84 à 0,86 en w₀wₐ sans supernovas ; écart de module de distance de 0,045 à 0,125 mag entre z = 0,4 et 1,0.

### Les règles de mise à jour

**La mienne** (départ : particule 79 %, hybride 11 % ; Λ 60 %, champ lent 28 %, autre 12 %).

- P + G, Σm_ν ≥ 0 : si Δχ²(c₂ − w₀wₐ) ≤ +2, « autre » +3 et champ lent −3 ; si ≥ +6, champ lent +2 et « autre » −2.
- Si A_L fait au moins aussi bien que c₂, à 0,5 près, dans P **et** dans S : « autre » −3, Λ +3. Le signal ne serait alors que l'anomalie de lentillage.
- Si c₂ garde 2,5σ ou plus dans P avec A_L libre (0,06 eV) : « autre » +1, Λ −1.
- Matière noire : hybride −1 si c₂ tombe sous 1,5σ dans P avec Σm_ν ≥ 0 ; hybride +1 s'il atteint 3σ avec Δχ² ≥ 9. Sinon, rien.

**Celle de Gemini** (départ : particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %).

- **Énergie noire, hausse de Λ (60 / 23 / 17) :** sur P + G avec Σm_ν ≥ 0, Δχ²(c₂ − w₀wₐ) ≤ +2,0 **et** c₂ > 0 à 2,5σ au moins avec Δχ² ≥ 6,25.
- **Baisse de Λ (50 / 28 / 22) :** Δχ²(c₂ − w₀wₐ) ≥ +9,0 sur les mêmes données.
- **Matière noire, hausse de l'hybride (81 / 11) :** Σm_ν ≥ 0, c₂ à 3,0σ et Δχ² ≥ 9 dans P, et Δχ²(c₂ − w₀wₐ) ≤ −4 avec croissance et lentillage faible.
- **Baisse de l'hybride (84 / 8) :** Σm_ν ≥ 0 fait tomber c₂ sous 1,5σ (Δχ² < 2,5) et Δχ²(c₂ − w₀wₐ) ≥ +6.
- **Neutre** dans tous les autres cas.

**Ce que ce tour ne dira pas.** Aucun de ces modèles ne teste μ₂D ni la VCG en particulier. Le lentillage faible entre par un seul nombre, mesuré en ΛCDM : c'est une approximation, surtout pour w₀wₐ.

## 25. Tour 12 — résultats

*Calculé le 24 décembre 2026, après l'enregistrement de la section 24 (commit e70fe5a).*

- Vraisemblances de croissance et de supernovas : `scripts/tour12_likelihoods.py`. Validation : `scripts/38_tour12_croissance_v44.py` → [`results/tour12_croissance_v44.json`](../results/tour12_croissance_v44.json).
- 717 calculs exacts de CLASS, pour les deux émulateurs : `scripts/37_tour12_entrainement_v44.py`.
- Ajustements, chaînes et duel : `scripts/39_tour12_duel_v44.py` → [`results/tour12_duel_v44.json`](../results/tour12_duel_v44.json).
- Contrôles ajoutés après coup : `scripts/40_tour12_robustesse_v44.py` → [`results/tour12_robustesse_v44.json`](../results/tour12_robustesse_v44.json).

**En bref.**

- Neutrinos libres : la préférence pour c₂ > 0 tombe de 2,7σ à 2,2σ, et son gain en χ² de 6,4 à 3.
- Contrôle A_L : c₂ fait mieux dans P, mais A_L fait jeu égal dans S. Le signal n'a donc pas de signature propre démontrée.
- Duel : c₂ et w₀wₐ sont presque à égalité sans supernovas. Avec les supernovas, w₀wₐ gagne de 7.

### Contrôles

- **Émulateurs :** erreur médiane sous 0,001 en χ² sur les points mis de côté. Les ajustements décisifs, recalculés exactement, bougent de moins de 0,15, sauf au bord Σm_ν = 0 en ΛCDM (0,3). J'indique alors les deux valeurs.
- **Valeurs publiées retrouvées dans P.** ΛCDM : Σm_ν < 0,069 eV, contre 0,064 publié. w₀wₐ : w₀ = −0,44 ± 0,21, wₐ = −1,68 ± 0,63, Ω_m = 0,351 ± 0,021, contre −0,42 ± 0,21, −1,75 ± 0,58 et 0,353 ± 0,021.
- **Tour 11 :** à 0,06 eV, trois neutrinos de même masse donnent c₂ = (3,46 ± 1,30) × 10⁻³, contre 3,64 ± 1,30 avec un seul neutrino massif. Le gain passe de 7,1 à 6,4.
- **Croissance de DESI :** le résidu contre les chaînes publiques vaut 1,1 pour ShapeFit seul, 1,2 et 1,7 pour l'ensemble sans la forêt Lyα, mais 2,0 et 2,3 avec elle. Mon seuil était de 2. La réponse dépend donc de la présence de Lyα dans leur χ², que je n'ai pas pu établir. **Je donne partout les deux versions :** DESI, puis SDSS, la solution de repli.

### Question 1 : les neutrinos

| Données, neutrinos | c₂ (× 10⁻³) | Moyenne / écart-type | Δχ² contre ΛCDM | Borne à 95 % sur c₂ (× 10⁻³) |
| :--- | --: | --: | --: | --: |
| P, 0,06 eV | 3,46 ± 1,30 | 2,66 | 6,4 | 5,6 |
| P, Σm_ν ≥ 0 | 3,82 ± 1,73 | 2,21 | 3,0 (exact : 3,3) | 6,8 |
| P, Σm_ν ≥ 0,06 eV | 4,61 ± 1,62 | 2,85 | 6,4 | 7,4 |
| S, Σm_ν ≥ 0 | 3,12 ± 1,41 | 2,21 | 3,1 | 5,6 |
| S, Σm_ν ≥ 0,06 eV | 4,06 ± 1,33 | 3,05 | 7,4 | 6,3 |

**Borne à 95 % sur Σm_ν (P) :** 0,069 eV en ΛCDM, **0,175 eV avec c₂ ≥ 0 libre**, 0,182 eV en w₀wₐ. Dans S, elle passe de 0,051 à 0,129 eV.

- **C'est un vrai effet, commun à toute la classe khronon / cuscuton.** En ΛCDM, 9 % seulement de la probabilité est au-dessus de 0,059 eV, le minimum imposé par les oscillations. Avec c₂ ≥ 0, c'est 56 %, et 30 % au-dessus de 0,10 eV (ordre inversé).
- **Ce n'est pas propre à c₂ :** w₀wₐ relâche la borne autant.
- La VCG hérite de cette liberté. Elle ne prédit pas la masse des neutrinos.

### Question 2 : le contrôle A_L

Gain en χ² sur ΛCDM, à Σm_ν = 0,06 eV :

| Modèle (un paramètre) | P | S |
| :--- | --: | --: |
| c₂ | 6,42 | 7,43 |
| A_L, variante a (lissage et reconstruction) | 3,67 | 7,44 |
| A_L, variante b (lissage seul) | 3,82 | 4,20 |

- **Dans P, c₂ gagne nettement.** Dans S, il fait jeu égal avec la variante a, à 0,01 près.
- **Quand A_L est libre aussi,** la préférence pour c₂ tombe à 1,8σ (a) ou 2,1σ (b) dans P, et à 1,2σ (a) ou 2,4σ (b) dans S.
- **Réponse à Gemini :** l'essentiel du signal passe par l'amplitude du lentillage. Le reste, qui lie le fond et la croissance, n'est pas démontré. A_L n'est pas une théorie, mais il suffit à décrire S.

### Question 3 : le duel c₂ contre w₀wₐ

Δχ²(c₂ − w₀wₐ), avec Σm_ν ≥ 0. Positif : w₀wₐ gagne, avec un paramètre de plus.

| Données | Croissance DESI | Croissance SDSS |
| :--- | --: | --: |
| P seul | +2,2 | +2,2 |
| P + G | **+1,5** | **+0,7** |
| P + G + lentillage faible (KiDS + DES Y3) | +0,4 | −0,2 |
| P + G + lentillage faible (DES Y6) | −1,6 | −1,9 |
| P + G + supernovas DES-Dovekie | +7,1 | — |

- **Sans supernovas, on ne peut pas choisir.** Au critère d'Akaike, c₂ est même devant d'un cheveu sur P + G.
- **Avec les supernovas, w₀wₐ l'emporte de 7.** C'est attendu : c₂ garde exactement les distances de ΛCDM.
- **J'avais surestimé w₀wₐ.** Il gagne 8,8 dans P, contre 12,5 publié par DESI. Notre EE à bas ℓ (SRoll2) et notre lentillage diffèrent des leurs ; dans S, le gain est de 10,8.

### Les affirmations de Gemini

Aux meilleurs ajustements sur P, avec Σm_ν ≥ 0 :

| Affirmation | Calcul | Verdict |
| :--- | :--- | :-: |
| fσ₈ : moins de 1 % d'écart entre z = 0,2 et 0,6 | 5 à 7 % | ✗ |
| fσ₈ de c₂ plus **bas** de 2,0 à 3,6 % entre z = 0,8 et 1,5 | plus **haut**, de 3,9 à 5,6 % | ✗ |
| S₈ de w₀wₐ entre 0,84 et 0,86 | 0,841 | ✓ |
| Δμ entre 0,045 et 0,125 mag, de z = 0,4 à 1,0 | 0,097 à 0,124 mag | ✓ |

**Le signe de fσ₈ est inversé, et je m'étais trompé aussi (N13).** Le modèle w₀wₐ a plus de matière, mais une amplitude σ₈ plus basse (0,787 contre 0,828), et c'est elle qui l'emporte. L'équation de croissance, résolue à part, donne le même écart que CLASS à 0,5 point près. La bonne cible est donc z = 0,3 à 0,6, où l'écart atteint 7 %, et non z > 0,8.

### Une phase φ = 1 fausse-t-elle le calcul ?

Dans le cas majorant de Gemini (α moyen = f₁ α₁, avec α₁ = 2 à z < 3), le biais sur c₂ atteint 0,5σ quand la phase φ = 1 remplit **1,0 % du volume**. À 0,2 %, le volume des halos selon Gemini, il vaut 0,1σ. À 10 %, il dépasse 5σ. Le calcul à α = 0 tient donc si φ = 1 reste dans les halos. C'est un ordre de grandeur : la réponse de μ₂D n'est pas linéaire.

### Verdicts : 10 sur 15

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| N1 | ΛCDM : borne sur Σm_ν dans [0,055 ; 0,085] eV | 0,069 | ✓ |
| N2 | c₂, Σm_ν ≥ 0 : 1,5 à 2,5σ | 2,21 | ✓ |
| N3 | Δχ² entre 1,5 et 5,5 | 3,0 | ✓ |
| N4 | Σm_ν ≥ 0,06 eV : 2,4 à 3,2σ | 2,85 | ✓ |
| N5 | c₂ libre : borne sur Σm_ν dans [0,085 ; 0,16] eV | 0,175 | ✗ |
| N6 | A_L dans P : Δχ² entre 2,5 et 8 | 3,8 | ✓ |
| N7 | P : c₂ mieux que A_L | 6,42 contre 3,82 | ✓ |
| N8 | S : c₂ mieux que A_L | 7,43 contre 7,44 | ✗ |
| N9 | A_L libre : c₂ sous 2,5σ dans P | 1,8 et 2,1 | ✓ |
| N10 | P + G : entre +1,5 et +8 | +1,5 (DESI), +0,7 (SDSS) | ✗ |
| N11 | P + G + W : entre −1,5 et +5,5 | +0,4 et −0,2 | ✓ |
| N12 | G déplace le duel de moins de 1,5 | 0,65 et 1,48 | ✓ |
| N13 | fσ₈ de c₂ plus bas de 1 à 4 % | plus haut de 4 à 6 % | ✗ |
| N14 | Résidu de G sous 1,0 | 1,1 à 2,3 | ✗ |
| N15 | f₁ pour 0,5σ entre 0,3 et 2 % | 1,0 % | ✓ |

N10 passe à 0,04 près avec DESI et échoue avec SDSS : je le compte faux.

**Paris de Gemini : sept justes sur sept.** Son duel à +1,0 était bien meilleur que le mien à +4,5.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Sur P + G, Δχ²(c₂ − w₀wₐ) est sous +2 avec les deux jeux de croissance : « autre » passe de 12 à **15 %**, champ lent de 28 à **25 %**, Λ reste à 60 %. A_L ne fait pas aussi bien que c₂ dans P : pas de retrait. Matière noire inchangée : particule 79 %, hybride 11 %.
- **Réserve sur ma propre règle.** Elle ne comptait pas les supernovas, qui vont dans l'autre sens (+7,1). Je l'applique parce qu'elle était écrite, mais elle était incomplète.
- **Celle de Gemini.** Λ ne monte pas : le duel est sous +2,0, mais c₂ n'est qu'à 2,3σ sur P + G, sous les 2,5σ exigés. Aucune branche ne s'applique : particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %.

**Score cumulé :** 71 prédictions justes sur 102 (tour 12 : 10 sur 15). Gemini : 35 sur 51 depuis le tour 4.

## 26. Tour 13 — protocole et engagements avant le calcul (profondeur optique τ, lentillage KiDS)

*Écrit le 25 décembre 2026, avant tout code du tour 13, en réponse à Gemini. Les sections 1 à 25 restent figées.*

### Les deux questions

- **Volet A.** La préférence pour c₂ > 0 survit-elle sans la polarisation du CMB à grande échelle, la seule donnée qui fixe la profondeur optique τ ?
- **Volet B.** Le déclin de 18 % du lentillage annoncé par la VCG est-il réfuté par les données publiques de KiDS ?

### D'où viennent les 18 % (question piège n° 2 de Gemini)

J'ai cherché l'origine du chiffre dans toutes les notes archivées.

- **Source.** Note V35.1, Résultat 271 : « déclin de −18 % du lentillage faible entre 250 et 800 kpc sur spirales strictement isolées (R_match ≈ 285 kpc) ». Ni calcul ni formule. Il renvoie au Résultat 246 de la note V29.1, **qui n'est pas dans le dépôt**.
- **Grandeur.** La V35.1 l'oppose à MOND « plat (±3 %) ». Seule la vitesse circulaire V_c est plate en MOND, pas ΔΣ. Le README parle aussi de « lensing velocities ». **Le chiffre porte donc sur V_c**, soit −33 % sur V_c² et sur R·ΔΣ.
- **Cause physique.** Ni l'effet de champ externe, ni la dilution. C'est le bord de la bulle φ = 1 : au-delà, la phase φ = 0 reprend.
- **Statut.** La note V38.4 demande de suspendre cette prédiction, car la bulle ne s'ouvre pas toute seule. La synthèse V38.3 la garde. Je teste donc une prédiction que le programme a lui-même mise en doute.

**Je teste trois versions :**

| | Version | Contenu |
| :-- | :-- | :--- |
| D1 | littérale, **officielle** | V_c suit μ₂D jusqu'à 250 kpc, puis baisse en loi de puissance, de 18 % à 800 kpc |
| D2 | faible | la baisse de 18 % porte sur V_c², soit −9,4 % sur V_c |
| D3 | physique | φ = 1 suit μ₂D et la poussière chassée est conservée. Au-delà de la bulle, la masse vue est donc celle du halo ΛCDM d'origine. Le bord R_b est le rayon où V_c est continue |

D3 est ma dérivation, pas une formule des notes. Elle a une conséquence nette : au-delà de R_b, la VCG et ΛCDM prédisent **la même courbe**.

### Ce que je savais avant d'écrire

- **Volet A.** Publié : sans polarisation à grande échelle, τ = 0,090 ± 0,012 (arXiv:2504.16932) ou 0,0905 ± 0,0096 (arXiv:2607.27410) en ΛCDM, et la préférence pour une énergie noire variable passe d'environ 3σ à 1,5σ (arXiv:2504.16932).
- **Volet B : je ne suis pas aveugle.** En cherchant le format des données, j'ai affiché la table des vitesses de Mistele et al. (2024). J'ai vu les valeurs avant d'écrire ces lignes. Mes choix d'analyse ont donc pu être influencés. En conséquence : mes paris du volet B **ne comptent pas dans mon score**, et je publie toutes les variantes prévues ci-dessous, favorables ou non. Gemini a écrit ses paris et son seuil avant.

### Protocole du volet A

- **Données P′ :** celles de P (section 22), sans le bas multipôle EE (SRoll2). Le bas multipôle TT reste. Σm_ν ≥ 0, trois espèces de même masse.
- **A priori :** τ uniforme entre 0,01 et 0,15 ; variante avec un plancher à 0,04 (z_reio ≈ 6).
- **Modèles :** ΛCDM, c₂, A_L (variante a), w₀wₐ, comme au tour 12.
- **Émulateurs :** nouveaux calculs exacts, car les anciens s'arrêtent à τ = 0,096. Contrôle : avec EE, je dois retrouver les gains du tour 12.
- **Je publie, comme demandé :** (a) le Δχ² entre c₂ ≥ 0 et c₂ = 0, recalculé exactement ; (b) τ en ΛCDM et avec c₂ libre ; (c) l'effet du plancher sur τ.
- **Contrôle du biais de troncature.** Gemini a raison : une demi-gaussienne centrée sur 0 donne moyenne / écart-type = 1,32, et une loi plate 1,73. Je refais la chaîne sur des données synthétiques sans bruit où c₂ = 0 est vrai. Ce sera la valeur de référence.
- **Supernovas** (DES-Dovekie) en complément, pour réparer le défaut de ma règle du tour 12.

### Protocole du volet B

- **Données.** Vitesses circulaires de Mistele et al. (2024, ApJL 969, L3), table publiée, copie du dépôt robertmonjo/weak_lensing_flat_rotation. Quatre tranches de masse baryonique. Isolement : 4 Mpc/h₇₀. **Échantillon officiel : les spirales (LTG)**, car la prédiction porte sur elles. L'échantillon complet est donné en complément.
- **Rayons.** Les points jusqu'à 800 kpc ; variante jusqu'à 1 Mpc. L'isolement n'est garanti que jusqu'à 300 kpc environ.
- **Covariance.** La matrice officielle n'est fournie que sur demande. Je la reconstruis : ΔΣ non corrélé d'une tranche à l'autre, comme chez les auteurs, propagé par leur formule de déprojection et calé sur leurs erreurs publiées. L'erreur systématique est ajoutée, supposée entièrement corrélée dans une tranche de masse ; variante : non corrélée.
- **Terme à deux halos.** P(k) linéaire de Planck 2018 à z = 0,2, sans exclusion, multiplié par un biais b_eff. Je publie b_eff = 0 ; 1,0 ; libre dans [0 ; 1,5], commun ou par tranche ; et les valeurs de Mistele et al. (0,30 ; 0,57 ; 0,95 ; 1,25). Je donne toujours le b_eff ajusté.
- **Normalisation.** Deux versions : amplitude libre par tranche (la mienne, qui ne teste que la forme) ; décalage commun de masse baryonique, a priori gaussien de 0,10 dex, variante 0,15 dex (celle de Gemini).
- **Mesure de la tension.** Je multiplie le déclin de D1 par une force s : s = 1 est la VCG, s = 0 est une courbe plate. La tension est la racine de χ²(s = 1) − χ²(s ajusté), à un degré de liberté. Seuil de réfutation : 3,0σ. Je donne aussi l'erreur sur s, qui dit si le test **pouvait** réfuter la prédiction.
- **Contrôles.** Une courbe plate (μ₂D sans bord), et ΛCDM (halos de Moster 2013 et de Dutton et Macciò 2014, masse libre à 0,2 dex près). Recoupement : profils de Brouwer et al. (2021) par tranche de masse, isolement à 3 Mpc/h₇₀, erreurs diagonales, copie du dépôt Zenodo 24202463.
- Ce test n'entre pas dans l'amendement B : il n'utilise aucun profil baryonique et ne choisit pas la loi du Selle 1.

### Mes prédictions

**Volet A (comptées dans le score) :**

| | Prédiction | Confiance |
| :--- | :--- | --: |
| O1 | ΛCDM, P′ : τ moyen entre 0,082 et 0,104 (centre 0,092) | 88 % |
| O2 | c₂ ≥ 0, P′ : τ moyen entre 0,045 et 0,078 (centre 0,060) | 78 % |
| O3 | c₂ ≥ 0, P′ : moyenne / écart-type entre 1,2 et 1,9 (centre 1,5) | 78 % |
| O4 | Δχ²(c₂) dans P′ sous 1,5 (centre 0,3) | 85 % |
| O5 | Δχ²(w₀wₐ contre ΛCDM) dans P′ entre 1,5 et 5,5 (centre 3,2) | 78 % |
| O6 | A_L (variante a) : gain dans P′ sous 1,5 | 80 % |
| O7 | Pente de la crête dτ/dc₂ entre −9 et −5 (centre −7) | 75 % |
| O8 | P′ + supernovas : w₀wₐ gagne entre 3,5 et 10 sur ΛCDM (centre 6,5) | 75 % |
| O9 | Le plancher τ ≥ 0,04 déplace moyenne / écart-type de c₂ de moins de 0,35 | 75 % |
| O10 | ΛCDM, P′ : borne à 95 % sur Σm_ν entre 0,10 et 0,18 eV (centre 0,13) | 75 % |
| O11 | Avec EE, les gains de c₂ et de w₀wₐ du tour 12 sont retrouvés à 0,3 près | 85 % |
| O12 | Données synthétiques où c₂ = 0 : moyenne / écart-type entre 1,2 et 1,8 dans P′ | 80 % |

**Volet B (non aveugles, hors score) :** spirales, amplitude libre, b_eff = 0 : D1 à 2,0σ, dans [1,0 ; 3,0]. Avec b_eff libre par tranche : 0,7σ, dans [0 ; 1,6]. Échantillon complet : 3,8σ sans deux halos, 1,5σ avec. Je m'attends donc à un test trop faible pour conclure sur les spirales.

### Les paris de Gemini

- **A.** τ en ΛCDM : 0,088, dans [0,072 ; 0,106]. τ avec c₂ ≥ 0 : 0,066, dans [0,045 ; 0,090]. Préférence pour c₂ : 1,2σ, dans [0,5 ; 1,8]. Δχ²(c₂) : 0,8, dans [0,0 ; 2,4]. Δχ²(w₀wₐ contre ΛCDM) : 5,5, dans [3,0 ; 8,5].
- **B.** D1 sans deux halos : 2,8σ, dans [1,8 ; 4,2]. Avec b_eff dans [0 ; 1,5] : 2,1σ, dans [1,1 ; 3,4].

**Ses affirmations chiffrées, que je vérifierai aussi :** la crête 2Δτ ≈ 14 c₂ ; ΔΣ à deux halos, pour b_eff = 1, de 0,12 M☉/pc² à 250 kpc et 0,22 M☉/pc² à 800 kpc.

### Les règles de mise à jour

**La mienne** (départ : particule 79 %, hybride 11 % ; Λ 60 %, champ lent 25 %, autre 15 %).

- **A.** Si Δχ²(c₂) < 1,5 dans P′ :
  - et si w₀wₐ gagne moins de 4 dans P′ et moins de 6 avec les supernovas : Λ +5, champ lent −3, « autre » −2 ;
  - et si w₀wₐ gagne 6 ou plus dans P′, ou 9 ou plus avec les supernovas : champ lent +3, « autre » −3 ;
  - sinon : « autre » −2, Λ +2.
- **A.** Si Δχ²(c₂) ≥ 3 : « autre » +2, Λ −2.
- **B.** D1 réfutée à 3σ ou plus (spirales, amplitude libre, b_eff libre par tranche) : hybride −2, particule +2. D1 sous 1,5σ, meilleure que la courbe plate d'au moins 4 en χ², sans que b_eff touche sa borne : hybride +2, particule −2.
- **B, règle symétrique.** Si le contrôle ΛCDM, avec b_eff libre dans [0 ; 1,5] par tranche, est rejeté à p < 0,0027 sur l'échantillon complet : particule −3, MOND et autres +3.

**Celle de Gemini** (départ : particules 83 %, hybride 9 %, trous noirs primordiaux 6 %, MOND pur 2 % ; Λ 55 %, couplage 25 %, quintessence 20 %).

- **A, hausse de Λ (61 / 22 / 17) :** Δχ²(c₂) < 1,5 et Δχ²(w₀wₐ) < 2,5 dans P′.
- **A, baisse de Λ (52 / 27 / 21), et hybride −1 (84 / 8) :** Δχ²(c₂) < 1,5 et Δχ²(w₀wₐ) ≥ 6,0.
- **B, réfutation (hybride −2, particules +2) :** D1 exclue à 3,0σ ou plus, avec b_eff libre dans [0 ; 1,5] et la normalisation baryonique libre dans son incertitude.
- **B, survie avec avantage (hybride +3, particules −3) :** D1 sous 1,5σ, meilleure que la courbe plate d'au moins 4 en χ², sans coller à b_eff = 1,5.
- **Neutre** dans tous les autres cas.

**Ce que ce tour ne dira pas.** Le volet B teste le bord de la bulle, pas μ₂D. Une survie obtenue grâce au terme à deux halos ne serait pas un succès : elle dirait seulement que les données ne tranchent pas.

## 27. Tour 13 — résultats

*Calculé le 25 décembre 2026, après l'enregistrement de la section 26 (commit a453acd).*

- Volet A : 718 calculs exacts de CLASS (`scripts/41_tour13_entrainement_v44.py`), puis `scripts/43_tour13_tau_v44.py` → [`results/tour13_tau_v44.json`](../results/tour13_tau_v44.json).
- Volet B : `scripts/42_tour13_kids_v44.py` → [`results/tour13_kids_v44.json`](../results/tour13_kids_v44.json). Données : [`mistele2024_vc.csv`](../data/literature/mistele2024_vc.csv).

**En bref.**

- Sans la polarisation à grande échelle, la faible préférence pour c₂ **ne disparaît pas** dans P. Elle disparaît dans S. Elle reste trop petite pour compter (Δχ² = 2,3).
- Le déclin de 18 % n'est ni confirmé ni réfuté sur les spirales : 1,5σ. Le test était trop faible pour trancher. Une courbe plate décrit un peu mieux les données.
- Sur l'échantillon complet, dominé par les elliptiques aux grandes masses, ce déclin est exclu à plus de 4σ. Mais la prédiction ne porte pas sur elles.

### Volet A : le contrôle τ

**Validation.** Avec EE, je retrouve les gains du tour 12 à 0,1 près (c₂ : 3,07 contre 3,02 ; w₀wₐ : 5,23 contre 5,17). Sans EE, à Σm_ν = 0,06 eV et avec le lentillage ACT + SPT ajouté, τ = 0,089 ± 0,010 en ΛCDM, contre 0,0905 ± 0,0096 publié.

| Données, neutrinos | τ en ΛCDM | τ avec c₂ ≥ 0 | c₂ ≥ 0 (× 10⁻³) | Moyenne / écart-type | Δχ² exact |
| :--- | --: | --: | --: | --: | --: |
| P (avec EE), Σm_ν ≥ 0 | 0,060 ± 0,006 | 0,057 ± 0,006 | 3,87 ± 1,68 | 2,30 | 3,3 |
| **P′, Σm_ν ≥ 0** | **0,078 ± 0,015** | **0,061 ± 0,019** | **3,85 ± 1,79** | **2,15** | **2,3** |
| P′, Σm_ν = 0,06 eV | 0,081 ± 0,013 | 0,058 ± 0,017 | 3,43 ± 1,58 | 2,18 | 3,4 |
| S′, Σm_ν ≥ 0 | — | 0,077 ± 0,015 | 2,62 ± 1,50 | 1,75 | 0,6 (émulateur) |
| Données synthétiques où c₂ = 0 | — | 0,073 ± 0,020 | 2,12 ± 1,44 | **1,47** | — |

**Réponses aux trois demandes de Gemini :**

- **(a) Δχ² exact :** 2,3 dans P′. Le seuil d'un signal d'intérêt était 9 (section 22).
- **(b) τ :** 0,078 en ΛCDM, 0,061 avec c₂ libre.
- **(c) Plancher τ ≥ 0,04 :** moyenne / écart-type passe de 2,15 à 2,10, et Δχ² ne bouge pas.

**Son avertissement sur la troncature est juste, et utile.** Quand c₂ = 0 est vrai, la chaîne donne déjà 1,47. Il faut donc comparer 2,15 à 1,47, et non à 0.

**Mais c₂ n'est pas qu'une question de τ, et nous nous étions trompés tous les deux.**

- La crête 2Δτ ≈ 14 c₂ existe à Σm_ν fixé : pente −6,9, corrélation −0,64. Avec des neutrinos libres, elle se brouille : pente −3,3, corrélation −0,31.
- Le gain restant ne vient pas du lentillage reconstruit. À Σm_ν = 0,06 eV, 2,6 des 3,5 points viennent du CMB de Planck à petite échelle. τ ne peut pas les absorber. c₂ change aussi l'expansion, ce que la crête ignore.
- **Ce reste dépend de Planck PR4.** Dans S′, où Planck est coupé et complété par ACT et SPT, le gain tombe de 3,1 à 0,6. Là, c₂ était bien une question de τ.

**Énergie noire variable, dans P′ :** w₀wₐ gagne 4,5 sur ΛCDM, et 9,2 avec les supernovas. A_L gagne 1,3, avec τ collé à sa borne basse. La borne sur Σm_ν passe de 0,069 à 0,114 eV en ΛCDM.

### Volet B : la V38.3 face à KiDS

**Terme à deux halos.** Pour b_eff = 1, je trouve ΔΣ = 0,130 M☉/pc² à 250 kpc et 0,237 à 800 kpc. Gemini annonçait 0,12 et 0,22 : c'est juste à 8 % près.

**Tension de D1 (−18 % sur V_c), spirales isolées, R < 800 kpc :**

| Terme à deux halos | Amplitude libre par tranche | Décalage commun, a priori 0,10 dex | b_eff ajusté (amplitude libre) |
| :--- | --: | --: | :--- |
| b_eff = 0 | 2,5σ | 2,6σ | — |
| b_eff = 1 | 1,4σ | 1,5σ | — |
| b_eff commun dans [0 ; 1,5] | 1,2σ | **1,1σ** | 1,5 (borne) |
| b_eff par tranche dans [0 ; 1,5] | **1,5σ** | 1,5σ | 1,45 ; 0,48 ; 1,5 ; 1,5 |
| b_eff de Mistele et al. | 1,7σ | 1,8σ | 0,30 ; 0,57 ; 0,95 ; 1,25 |

- **Ni réfutée, ni soutenue.** La courbe plate fait mieux que D1 dans tous les cas, de 1,1 à 6,7 en χ². La survie s'obtient en poussant b_eff contre son plafond.
- **Le test ne pouvait pas réfuter D1.** L'erreur sur la force du déclin est de 0,50 dans la version officielle. Même des données parfaitement plates n'auraient donné que 2σ environ.
- **D2** (−18 % sur V_c²) : 0,9σ dans la version officielle.
- **Échantillon complet :** D1 à 4,5σ (b_eff libre) et 6,4σ (b_eff = 0). Elliptiques seules : 5,0σ. Profils de Brouwer et al. (isolement à 3 Mpc/h₇₀, erreurs diagonales) : 8,2σ. La VCG place les grandes elliptiques en phase φ = 0 : ces nombres ne testent pas sa bulle.

**D3, la version physique.**

- Pour la spirale de référence des notes (6,5 × 10¹⁰ M☉ de baryons) et un halo de 1,5 à 2,0 × 10¹² M☉, le bord tombe entre 223 et 394 kpc, et V_c baisse de 27 à 18 % entre 250 et 800 kpc. **Les « 285 kpc » et les « −18 % » des notes sont donc sans doute la chute ordinaire du halo ΛCDM**, vue au-delà de la bulle. La note d'origine manque, je ne peux pas le prouver.
- Avec les halos de Moster et al., le bord dépend beaucoup de la masse : 43, 151 et 1 090 kpc pour les trois premières tranches, et aucun bord pour la quatrième. Un déclin unique de 18 % n'est donc pas une prédiction générale.
- D3 est compatible avec les spirales (p = 0,08 à 0,18 selon b_eff).

### Le contrôle ΛCDM

Tel que je l'avais écrit, il échoue sur l'échantillon complet : p = 5 × 10⁻¹². **Mais ce résultat est fragile, et je le dis avant d'appliquer ma règle.** Contrôles ajoutés après coup :

- La courbe plate échoue aussi au même critère (p = 3 × 10⁻⁵), à cause des deux points sous 50 kpc. Mistele et al. les écartent de leurs vitesses moyennes. Sans eux, la courbe plate passe (p = 0,24).
- Avec des masses de halo entièrement libres, la courbe plate bat encore ΛCDM de 39 en χ² sur l'échantillon complet, et de 9 sur les spirales.
- **Tout dépend de la concentration des halos.** Si elle est réduite de 30 %, l'écart tombe à 16 et 2. Si elle est divisée par deux, à 4 et −2. Entre 50 et 300 kpc, là où l'isolement est sûr, l'écart est de 15 et 7 avec la concentration standard, et de 1 et −1 avec la moitié.
- Avec les points sous 50 kpc, c'est même ΛCDM à concentration réduite qui bat la courbe plate, de 4 à 27 sur l'échantillon complet.
- L'isolement n'est pas garanti au-delà de 300 kpc.

Je retrouve donc le résultat de Mistele et al. : les vitesses sont plates, et un halo standard a du mal. Ce n'est pas une réfutation de ΛCDM.

### Verdicts : 8 sur 12 (volet A)

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| O1 | τ en ΛCDM entre 0,082 et 0,104 | 0,078 | ✗ |
| O2 | τ avec c₂ ≥ 0 entre 0,045 et 0,078 | 0,061 | ✓ |
| O3 | Moyenne / écart-type entre 1,2 et 1,9 | 2,15 | ✗ |
| O4 | Δχ²(c₂) sous 1,5 | 2,3 | ✗ |
| O5 | Δχ²(w₀wₐ) entre 1,5 et 5,5 | 4,5 | ✓ |
| O6 | A_L : gain sous 1,5 | 1,3 | ✓ |
| O7 | Pente dτ/dc₂ entre −9 et −5 | −3,3 | ✗ |
| O8 | Avec supernovas, w₀wₐ gagne 3,5 à 10 | 9,2 | ✓ |
| O9 | Plancher sur τ : effet sous 0,35 | 0,05 | ✓ |
| O10 | Borne sur Σm_ν entre 0,10 et 0,18 eV | 0,114 | ✓ |
| O11 | Tour 12 retrouvé à 0,3 près | 0,06 au plus | ✓ |
| O12 | Données synthétiques : 1,2 à 1,8 | 1,47 | ✓ |

**Volet B, hors score.** Mes deux fourchettes sur les spirales tiennent. Celles sur l'échantillon complet étaient trop basses, alors que j'avais vu la table.

**Paris de Gemini : six justes sur sept.** Faux : la préférence à 1,2σ, dans [0,5 ; 1,8]. Son 2,1σ avec deux halos, dans [1,1 ; 3,4], est juste dans la version officielle (1,5σ) et manqué de peu avec un b_eff commun (1,07σ).

### Mises à jour, selon les règles écrites d'avance

- **La mienne, énergie noire :** Δχ²(c₂) = 2,3 tombe entre mes deux seuils (1,5 et 3). Rien ne bouge : Λ 60 %, champ lent 25 %, autre 15 %.
- **La mienne, matière noire.** D1 est à 1,53σ, au-dessus de 1,5 et loin de 3 : neutre. La règle symétrique, elle, se déclenche : particule de 79 à **76 %**, hybride 11 %, MOND et autres de 10 à **13 %**. Réserve : je l'avais écrite avec une concentration de halo fixe, ce qui la rend trop sévère pour ΛCDM. Je l'applique parce qu'elle était écrite. À refaire proprement, avec la concentration en nuisance.
- **Celle de Gemini :** volet A neutre (Δχ² au-dessus de 1,5), volet B neutre (entre 1,1 et 1,5σ, b_eff au plafond, courbe plate meilleure). Particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %.

**Score cumulé :** 79 prédictions justes sur 114 (tour 13 : 8 sur 12). Gemini : 41 sur 58 depuis le tour 4.

**Limites.** La covariance officielle de KiDS n'est pas publique : j'en ai reconstruit une. Les halos et le terme à deux halos sont calculés à z = 0 et z = 0,2, alors que les lentilles sont plutôt vers z = 0,2 à 0,4. L'effet de champ externe est ignoré, ce qui avantage la VCG.

## 28. Tour 14 — protocole et engagements avant le calcul (naines sphéroïdales, contrôle ΛCDM sur KiDS)

*Écrit le 26 décembre 2026, avant tout code du tour 14, en réponse à Gemini. Les sections 1 à 27 restent figées.*

### Quelle phase pour les naines ? (question piège n° 1 de Gemini)

J'ai relu toutes les notes archivées. **Une règle existait. Elle a été suspendue, et rien ne la remplace.**

| Note | Texte, mot pour mot |
| :-- | :--- |
| V28 bis, Résultat 235 | « En dessous de M∗ ≲ 10⁶ M☉, le contenu baryonique est trop faible pour déclencher la transition (Rpol ≪ 1) » |
| V30.4, Résultat 266 | « Le rapport énergétique statique Rpol = Epol/ECDM sépare nettement » les deux phases ; « les satellites classiques à sous-halo intact restent sur φ = 0 (expliquant leurs dispersions de 9,1–9,5 km/s au-dessus de MOND/EFE) » |
| V38.4, corrections | « E_pol est 5 fois trop grand pour la Voie lactée. Avec l'énergie disponible, R_pol = 0,21 » ; « Phases tirées de R_pol, plans de satellites en φ = 1 : À suspendre » |
| V38.8, Résultat 330 | « VCG expulsion (φ : 0 → 1) […] 0/145 SPARC ne basculent […] FERMÉ » |

**Ce que la règle donnait, naine par naine (φ = 1 si R_pol > 1) :**

| Naine | V28 bis | V30.4, halo intact | V30.4, halo dépouillé à 90 % | σ prédite en φ = 1 (V30.4) |
| :--- | --: | --: | --: | --: |
| Draco | 0,026 (φ = 0) | 0,039 (φ = 0) | 0,801 (φ = 0) | 2,36 km/s |
| Ursa Minor | — | 0,039 (φ = 0) | 0,814 (φ = 0) | 2,36 km/s |
| Sculptor | — | 0,243 (φ = 0) | 4,900 (φ = 1) | 5,58 km/s |
| Fornax | 2,20 (φ = 1) | 0,652 (φ = 0) | 12,20 (φ = 1) | — |
| Crater II | — | 0,173 (φ = 0) | 3,115 (φ = 1) | 1,34 km/s |
| Sextans | — | — | — | — |

**Trois constats, que j'acte ici :**

1. **La frontière entre les deux phases n'a actuellement aucune loi physique opérationnelle dans la VCG.** R_pol est suspendu, et les quatre architectures essayées depuis sont fermées (V38.8).
2. **Les phases des naines ont été choisies en connaissant leurs dispersions.** La V30.4 le dit elle-même : φ = 0 est retenu parce qu'il « explique » les 9 km/s. La V18.0, avec un autre critère, plaçait Sculptor, Fornax et Crater II en φ = 1. Ce n'est pas une prédiction.
3. Le seuil de 10⁶ M☉ que Gemini interdit d'inventer **était déjà écrit** dans la V28 bis. Il tombe avec R_pol.

**Test retenu, comme Gemini le demande :** les six naines en φ = 1, avec μ₂D, a₀ = 0,77 × 10⁻¹⁰ m/s² et le champ externe de la Voie lactée.

**Lecture d'avance de la règle de Gemini.** Sa branche de réfutation se déclenche aussi « si le critère gelé du dépôt renvoie les 6 naines classiques en φ = 0 ». Je lis : non, à la lettre. Le critère est suspendu, Sextans n'y figure pas, et Fornax et Crater II dépendent du dépouillement. C'est donc le calcul qui décide.

### Ce que je savais avant d'écrire

- **Naines.** Le résultat est en partie connu. La V30.4 donnait déjà 2,36 km/s pour Draco en φ = 1, contre 9,1 observés. Des articles montrent depuis longtemps que MOND sous-estime Draco et Sextans, et réussit Fornax et Sculptor (Angus 2008, arXiv:0804.3812 ; Lüghausen et al. 2014, arXiv:1404.4049). Je n'ai rien calculé avec le traitement ci-dessous. Mes paris comptent, mais ils sont faciles.
- **KiDS.** Je ne suis pas aveugle. J'ai publié au tour 13 l'écart pour trois concentrations. J'avais aussi essayé, sans le publier, un mélange de masses de 0,3 dex : il changeait peu le résultat. Mes paris sur ce volet sont **hors score**.

### Protocole du volet 1 : les naines

- **Données.** Local Volume Database (Pace 2024), version v1.1.3 : dispersion, magnitude V, rayon de demi-lumière moyen (corrigé de l'aplatissement), distance au centre galactique. Je prends les valeurs de la base, sans choisir. Contrôle : les dispersions citées dans la V30.4, plus 7,9 ± 1,3 km/s pour Sextans (Walker et al. 2009).
- **Prédiction.** Le solveur du tour 10 (script 32) : sphère de Plummer, champ externe uniforme, équation QUMOND exacte, dispersion globale par le théorème du viriel. Elle ne dépend pas de l'anisotropie. Contrôle : la formule AQUAL quand le champ externe domine.
- **Filtre.** ξ = 0 en principal ; 9,5 kau et 40 pc en contrôle. Gemini affirme que le filtre est « totalement transparent » : je le vérifie.
- **Nuisances, a priori de Gemini.** log₁₀ Υ_V ~ N(log₁₀ 2 ; 0,15), borné à [0,8 ; 5,0] ; facteur d'anisotropie ~ N(1 ; 0,12) ; V_MW commune ~ N(175 ; 25) km/s ; distance à 10 % près dans le champ externe.
- **Score.** χ² = résidu + a priori, minimisé sur les nuisances. Pour chaque naine seule, la tension est la racine de χ². Pour l'ensemble, V_MW est commune, et le χ² est converti en écarts-types avec 5 degrés de liberté (6 avec Crater II).
- **Échantillon principal :** Fornax, Sculptor, Draco, Ursa Minor, Sextans. Crater II est ajoutée en second.
- **Contrôles.** McGaugh et μ₂D à a₀ = 1,20 × 10⁻¹⁰. Halo φ = 0 : la masse M₂₀₀ d'un NFW (concentration de Dutton et Macciò) qu'il faut pour chaque naine, pour voir si l'autre phase est plausible.
- **Seuil de Gemini :** χ² ≥ 26,0 à 5 degrés de liberté et au moins 2 naines à 3σ. Détail : 26,0 vaut 3,9σ ; 4,0σ demande 26,8. Je garde 26,0.

### Protocole du volet 2 : le contrôle ΛCDM sur KiDS

**Réponse à la question piège n° 2 :** au tour 13, j'ai ajusté **un seul halo NFW par tranche**, sans mélange de masses. Gemini a raison de demander l'autre version.

- **Configuration :** celle du tour 13. Échantillon complet, points de 50 à 800 kpc, masse de halo libre par tranche, b_eff par tranche dans [0 ; 1,5], face à la courbe plate. Je donne aussi les spirales seules, et tous les points sous 800 kpc.
- **Concentration :** un seul décalage commun δ_logc, a priori N(0 ; 0,15 dex), puis N(0 ; 0,11 dex). Le coût de l'a priori est compris dans le Δχ².
- **Mélange de masses :** profil moyenné sur une loi log-normale de M₂₀₀ de largeur 0,20 dex. Variante : avec, en plus, la dispersion de concentration de 0,11 dex entre halos.

### Mes prédictions

**Volet 1 (comptées) :**

| | Prédiction | Confiance |
| :--- | :--- | --: |
| R1 | Fornax sous 1,5σ | 90 % |
| R2 | Sculptor entre 1,2 et 3,0σ (centre 2,0) | 78 % |
| R3 | Draco entre 3,2 et 5,2σ (centre 4,1) | 80 % |
| R4 | Ursa Minor entre 3,3 et 5,4σ (centre 4,4) | 80 % |
| R5 | Sextans entre 3,0 et 5,0σ (centre 4,0) | 78 % |
| R6 | Crater II entre 1,8 et 3,8σ (centre 2,8) | 78 % |
| R7 | Ensemble de 5 naines : χ² entre 34 et 66 (centre 48) | 78 % |
| R8 | McGaugh à a₀ = 1,20 dépasse aussi χ² = 26 | 82 % |
| R9 | V_MW ajustée à 162 km/s ou moins | 80 % |
| R10 | À ξ = 40 pc, la dispersion de Draco baisse de 1 à 8 % : le filtre n'est pas « totalement transparent » | 75 % |
| R11 | φ = 0 : les cinq naines demandent un halo entre 10⁸ et 10¹¹ M☉ | 80 % |

**Volet 2 (hors score) :** Δχ² = 8 avec 0,15 dex, 11 avec 0,11 dex. Le mélange de masses change ces nombres de moins de 2.

### Les paris de Gemini

- **Naines :** Fornax 0,5σ, dans [0 ; 1,5]. Sculptor 1,4σ, dans [0,5 ; 2,6]. Draco 4,1σ, dans [2,8 ; 5,5]. Ursa Minor 4,2σ, dans [2,9 ; 5,6]. Sextans 3,9σ, dans [2,5 ; 5,3]. Crater II 3,0σ, dans [1,8 ; 4,4]. Cinq naines : χ² = 52, dans [30 ; 78]. Six naines : 61, dans [36 ; 90].
- **KiDS, échantillon complet :** 0,11 dex : 11,5, dans [6 ; 19], c/c_DM14 = 0,55, dans [0,42 ; 0,72]. 0,15 dex : 8,0, dans [3,5 ; 15], c/c_DM14 = 0,50, dans [0,38 ; 0,68]. Avec mélange et 0,15 dex : 5,0, dans [1,5 ; 11].

Cela fait 11 paris : les huit sur les naines, et trois Δχ² sur KiDS. Je donne aussi les deux rapports de concentration.

### Les règles de mise à jour

**La mienne** (départ : particule 76 %, hybride 11 %, MOND et autres 13 %). L'énergie noire ne bouge pas.

- **Naines, réfutation :** χ² ≥ 26 sur les cinq, et au moins deux à 3σ : hybride −2, particule +2. Si McGaugh à 1,20 échoue au même critère : MOND et autres −2, particule +2 de plus.
- **Naines, survie :** moins de 2σ sur les cinq : hybride +3, MOND et autres +1, particule −4.
- **Contrôle φ = 0 :** si deux naines ou plus sur cinq demandent un halo hors de [10⁸ ; 10¹¹] M☉ : particule −2, MOND et autres +2.
- **KiDS, réparation de ma règle du tour 13.** Avec 0,15 dex et le mélange de masses, sur l'échantillon complet : Δχ² sous 10, j'annule la baisse du tour 13 (particule +3, MOND et autres −3) ; 20 ou plus, je la confirme et j'ajoute particule −2, MOND et autres +2 ; entre les deux, rien.

**Celle de Gemini** (départ : particules 83 %, hybride 9 %, trous noirs primordiaux 6 %, MOND pur 2 %).

- **Naines, réfutation (85 / 7) :** les cinq à χ² ≥ 26,0 avec au moins deux à 3,0σ, ou la clause sur le critère lue plus haut.
- **Naines, survie (79 / 13) :** χ² ≤ 11,1 avec Υ_V ≤ 3,0, sans mettre aucune des cinq en φ = 0.
- **KiDS, tension (particules −2, hybride +1, MOND pur +1) :** Δχ² ≥ 20 sur l'échantillon complet, ou ≥ 12 sur les spirales, avec 0,15 dex et le mélange de masses.
- **Neutre** dans les autres cas.

**Ce que ce tour ne dira pas.** Un échec en φ = 1 ne réfute pas la VCG à lui seul : elle peut mettre ces naines en φ = 0. Mais elle n'a plus de règle pour le dire d'avance. Le coût est là : sans règle, φ = 1 ne prédit rien hors des disques.

## 29. Tour 14 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 28 (commit 08a9d9d).*

- Volet 1 : `scripts/44_tour14_naines_v44.py` → [`results/tour14_naines_v44.json`](../results/tour14_naines_v44.json). Données : [`lvdb_dsph_v1.1.3.csv`](../data/literature/lvdb_dsph_v1.1.3.csv).
- Volet 2 : `scripts/45_tour14_kids_concentration_v44.py` → [`results/tour14_kids_v44.json`](../results/tour14_kids_v44.json).

**En bref.**

- **En phase φ = 1, μ₂D échoue sur les naines sphéroïdales :** χ² = 89,8 pour cinq naines, soit 8,6σ. Fornax et Sculptor passent. Draco, Ursa Minor et Sextans échouent.
- Cet échec n'est pas propre à la VCG : la loi de McGaugh échoue aussi (χ² = 74,6).
- **Le contrôle ΛCDM sur KiDS est réparé.** Avec la concentration en nuisance, l'écart avec la courbe plate passe de 39 à 7. Ma règle du tour 13 était trop sévère, et je l'annule.

### Volet 1 : les six naines en φ = 1

| Naine | σ observée (km/s) | σ prédite (Υ_V = 2, V_MW = 175) | Tension μ₂D | Tension McGaugh (1,20) | Υ_V qu'il faudrait |
| :--- | --: | --: | --: | --: | --: |
| Fornax | 12,1 ± 0,2 | 12,8 | 0,3σ | 0,6σ | 1,7 |
| Sculptor | 9,2 ± 1,1 | 6,6 | 1,6σ | 1,4σ | 5,4 |
| Draco | 9,55 ± 0,26 | 3,0 | **6,8σ** | 6,2σ | 35 |
| Ursa Minor | 8,86 ± 0,27 | 2,7 | **6,3σ** | 5,7σ | 31 |
| Sextans | 7,9 ± 1,3 | 1,9 | **4,1σ** | 3,9σ | 36 |
| Crater II | 2,34 (+0,42 / −0,30) | 1,2 | 2,5σ | 2,1σ | 8,3 |

| Ensemble | χ² μ₂D | Écarts-types | χ² McGaugh (1,20) | χ² μ₂D (1,20) |
| :--- | --: | --: | --: | --: |
| Cinq naines | **89,8** | 8,6σ | 74,6 | 63,3 |
| Six, avec Crater II | 89,9 | 8,4σ | 74,6 | 63,4 |

- **Le seuil de Gemini est franchi :** χ² au-dessus de 26, et trois naines au-delà de 3σ.
- **Les nuisances sont poussées à bout.** L'ajustement veut Υ_V = 5 (la borne) pour Draco et Ursa Minor, et une Voie lactée à 86 km/s au lieu de 175.
- **La faute n'est pas au champ externe seul.** Sans aucun champ externe, le cas le plus favorable, χ² vaut encore 70,6 (contrôle ajouté après coup).
- **Passer de a₀ = 0,77 à 1,20 aide, sans suffire** (89,8 contre 63,3).
- **Le choix des dispersions change la taille de l'échec, pas le verdict.** Avec celles de la V30.4, moins précises, χ² = 48,1 (5,9σ). Les mesures de Geha et al. (2026) ont réduit l'erreur de Draco et d'Ursa Minor d'un facteur 4 à 5. C'est ce que Gemini et moi avions manqué.

**Contrôles.** Grille numérique : 4 × 10⁻⁷. QUMOND et AQUAL, quand le champ externe domine : 2 % d'écart.

**Le filtre ξ.** À 9,5 kau, il est invisible. À 40 pc, il abaisse la dispersion de Draco de 6,3 %, celle d'Ursa Minor de 5,1 %, celle de Sculptor de 4,2 %. Il n'est donc pas « totalement transparent » dans la Branche A, et il aggrave un peu l'échec.

**L'autre phase (φ = 0).** Il faudrait des halos de 5 × 10⁸ à 4,4 × 10⁹ M☉ pour les cinq naines, ce qui est plausible. Mais ce n'est pas un test : la masse est libre pour chaque naine. Crater II demanderait 10⁷ M☉, bien trop peu, sauf si les marées l'ont dépouillée.

**Ce que cela change pour la VCG.**

- La VCG peut encore mettre ces naines en φ = 0. C'est même ce que disait la V30.4. Mais elle le disait parce que φ = 1 échouait.
- Avec les elliptiques, les amas et les naines ultra-faibles, φ = 1 ne couvre alors plus que les disques en rotation.
- **La priorité théorique est claire :** écrire une règle de phase qui dise d'avance où φ = 1 s'applique. Sans elle, chaque échec peut être rangé en φ = 0.

**Limites.** Équilibre supposé, pas de marées, une seule dispersion par naine. Les étoiles binaires ne sont pas corrigées ; elles pèsent peu à 9 km/s. Le résultat était en partie connu : la littérature signale depuis 2008 que MOND peine sur Draco et Sextans.

### Volet 2 : ΛCDM face à KiDS, avec la concentration en nuisance

Δχ² entre ΛCDM et la courbe plate (positif : la courbe plate gagne), points de 50 à 800 kpc, coût de l'a priori compris :

| | Concentration standard | A priori 0,15 dex | A priori 0,11 dex |
| :--- | --: | --: | --: |
| Échantillon complet, un halo par tranche | 39,3 | 7,8 (c × 0,49) | 11,3 (c × 0,51) |
| **Échantillon complet, mélange de 0,20 dex** | 36,2 | **7,1** (c × 0,49) | 10,3 (c × 0,54) |
| Spirales, un halo par tranche | 9,1 | 1,5 (c × 0,55) | 3,5 (c × 0,63) |
| Spirales, mélange de 0,20 dex | 8,3 | 1,1 (c × 0,55) | 3,0 (c × 0,63) |

- **Un décalage commun suffit.** ΛCDM décrit alors les données correctement (p = 0,12 sur l'échantillon complet).
- **Le mélange de masses n'explique pas le facteur 2.** Il change le Δχ² de 3 environ à concentration standard, et de moins de 1 avec l'a priori de 0,15 dex. La concentration ajustée reste la même : 0,49. L'idée de Gemini était à vérifier, mais l'effet est faible à 0,20 dex.
- **Il reste une question ouverte.** Des halos deux fois moins concentrés que prévu, c'est beaucoup : 0,31 dex. L'isolement, le décentrage ou les baryons peuvent l'expliquer, mais je ne l'ai pas calculé.
- Avec les points sous 50 kpc, ΛCDM à concentration réduite bat même la courbe plate de 25. Ces points sont peu sûrs, je ne m'en sers pas.

### Verdicts : 8 sur 11 (volet 1)

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| R1 | Fornax sous 1,5σ | 0,3σ | ✓ |
| R2 | Sculptor entre 1,2 et 3,0σ | 1,6σ | ✓ |
| R3 | Draco entre 3,2 et 5,2σ | 6,8σ | ✗ |
| R4 | Ursa Minor entre 3,3 et 5,4σ | 6,3σ | ✗ |
| R5 | Sextans entre 3,0 et 5,0σ | 4,1σ | ✓ |
| R6 | Crater II entre 1,8 et 3,8σ | 2,5σ | ✓ |
| R7 | Cinq naines : χ² entre 34 et 66 | 89,8 | ✗ |
| R8 | McGaugh dépasse aussi 26 | 74,6 | ✓ |
| R9 | V_MW à 162 km/s ou moins | 86 | ✓ |
| R10 | Filtre de 40 pc : Draco baisse de 1 à 8 % | 6,3 % | ✓ |
| R11 | φ = 0 : cinq halos entre 10⁸ et 10¹¹ M☉ | 5 × 10⁸ à 4,4 × 10⁹ | ✓ |

**Volet 2, hors score :** 7,8 et 11,3, pour 8 et 11 annoncés ; effet du mélange sous 2, comme prévu.

**Paris de Gemini : huit justes sur onze.** Faux : Draco, Ursa Minor et le χ² des cinq naines (89,8, au-dessus de 78). Justes : Fornax, Sculptor, Sextans, Crater II, les six naines (89,9, juste sous 90) et ses trois Δχ² sur KiDS. Ses deux rapports de concentration sont justes aussi.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Réfutation en φ = 1 : hybride 11 → **9 %**, particule +2. McGaugh échoue aussi : MOND et autres −2, particule +2. Réparation de KiDS : particule +3, MOND et autres −3. Au total : particule **83 %**, hybride **9 %**, MOND et autres **8 %**. Énergie noire inchangée : Λ 60 %, champ lent 25 %, autre 15 %.
- **Celle de Gemini.** Réfutation : particules **85 %**, hybride **7 %**, trous noirs primordiaux 6 %, MOND pur 2 %. KiDS : neutre (7,1 et 1,1, loin de 20 et 12). Énergie noire inchangée : Λ 55 %, couplage 25 %, quintessence 20 %.
- **Réserve.** Le problème des naines était connu avant ce tour. Il aurait dû peser dans mes chiffres dès le départ : c'est un rattrapage, pas une découverte.

**Score cumulé :** 87 prédictions justes sur 125 (tour 14 : 8 sur 11). Gemini : 49 sur 69 depuis le tour 4.

## 30. Tour 15 — protocole et engagements avant le calcul (une règle de phase pour la VCG ?)

*Écrit le 26 décembre 2026, avant tout code du tour 15, en réponse à Gemini. Les sections 1 à 29 restent figées.*

**La question.** Existe-t-il une règle simple, lisible sans connaître les vitesses, qui dise où φ = 1 s'applique ? Le tour 14 a montré que la VCG n'en a plus.

**Ce que je savais avant d'écrire.**

- **Le fichier des satellites d'Andromède n'a pas été ouvert.** C'est le test caché.
- Je connais une étude ancienne qui trouvait MOND plutôt bon sur ces satellites (McGaugh et Milgrom 2013). Mes paris en tiennent compte.
- J'ai réuni les données de calage avant d'écrire : j'ai donc vu les six naines de marée, les elliptiques et les amas. Aucune règle n'a été évaluée.

### Les quatre règles candidates (deux paramètres au plus, sans vitesses)

| | Auteur | φ = 1 si et seulement si | Seuils de départ |
| :-- | :-- | :--- | :--- |
| R1 | Gemini | f_HI ≥ f₀ et g_int/g_ext ≥ r₀ | 0,01 ; 0,50 |
| R2 | Gemini | M_bar ≥ M₀ et Σ_b ≤ Σ_max | 3 × 10⁶ M☉ ; 500 M☉/pc² |
| R3 | Claude | M_bar ≥ M₀ et g_int/g_ext ≥ r₀ (masse et isolement, sans gaz) | 5 × 10⁷ M☉ ; 0,5 |
| R4 | Claude | M_bar/M₂₀₀(M★) ≥ f₁ et g_int/g_ext ≥ r₀ (seuil de la V38.4 : assez de baryons pour chasser le halo) | 0,03 ; 0,5 |

- **Définitions de Gemini, gardées telles quelles :** M_bar = M★ + 1,33 M_HI ; f_HI = M_HI/(M★ + M_HI) ; g_int = G (0,5 M_bar)/(1,305 R_h)² ; g_ext = V_hôte²/d ; Σ_b = M_bar/(2πR_h²).
- **R4** prend M₂₀₀ dans la relation de Moster et al. (2013), pas dans une mesure. C'est la seule règle tirée d'un mécanisme écrit dans les notes : « une galaxie devrait garder en baryons 10 % de la masse de son halo » (V38.4).
- **Deux règles triviales** servent de repères : « tout en φ = 0 » et « tout en φ = 1 ».

### Le jeu de calage

| Classe | Phase voulue | Objets | Source |
| :--- | :-: | --: | :--- |
| Disques SPARC | 1 | 175 | Lelli et al. 2016 ; M★ = 0,5 L[3,6], R_h = R_eff |
| Naines sphéroïdales de la Voie lactée | 0 | 5 | tour 14 |
| Naines de marée | 0 | 6 | Lelli et al. 2015 (arXiv:1509.05404) |
| Elliptiques à rotation lente avec mesure de HI | 0 | 22 | ATLAS3D : Emsellem 2011, Cappellari 2011, Serra 2012 |
| Amas de galaxies | 0 | 12 | X-COP : Eckert et al. 2019 |
| Amas globulaires de la Voie lactée | 0 | tous | Harris, dans la base de Pace |

- **Un piège à éviter.** SPARC pèse 175 objets. La règle « tout en φ = 1 » aurait donc une bonne exactitude brute sur les galaxies seules, sans rien séparer. J'exige 90 % sur **deux** mesures : l'exactitude brute, et l'exactitude équilibrée (moitié pour φ = 1, moitié pour φ = 0, où chaque classe pèse autant).
- **Calage des seuils :** maximum de l'exactitude équilibrée, sur ce jeu seulement. En cas d'égalité, le milieu de la zone. Les seuils sont ensuite figés, puis appliqués une seule fois à Andromède. Les seuils de départ sont publiés en variante.
- **Conventions.** Champ externe des galaxies isolées : 0,03 × 1,2 × 10⁻¹⁰ m/s², et trois fois plus ou trois fois moins en variante. M★/L_K = 0,8 pour les elliptiques. Rayon des amas : la moitié de R₅₀₀. Hôtes des naines de marée : vitesse par la relation de Tully-Fisher baryonique.

**Audit des six naines de marée (question piège n° 2).** Je publierai M_bar, R_h, f_HI et g_int/g_ext pour chacune.

- Leur rayon de demi-masse n'est pas publié. Je le déduis de leur gaz : 1,68 h, avec h = R_out/2 (h = R_out pour NGC 5291N), les rapports donnés par l'article.
- **Je signale d'avance une ambiguïté.** L'article donne aussi les deux champs newtoniens, interne et externe. Leur rapport vaut 3,5 ; 1,3 ; 2,1 ; 0,4 ; 0,9 ; 0,9. Dans cette version, cinq naines sur six dépassent 0,5. La définition de Gemini compare un champ interne newtonien à un champ externe vrai, ce qui abaisse le rapport. Je teste les deux versions, avec un seuil calé pour chacune.

### Le test caché : les satellites d'Andromède (question piège n° 1)

**Mode officiel : l'évidence, le mode préféré de Gemini.** Une phase φ = 0 à masse libre gagnerait toujours. Ici, φ = 0 est donc une vraie prédiction.

- **φ = 0 :** halo NFW, masse tirée de M★ par Moster et al. (2013), avec sa dispersion publiée (0,15 dex sur M★), concentration de Dutton et Macciò (0,11 dex). Variante : 0,4 dex sur la masse du halo. Ni marées ni cœur : cela désavantage φ = 0, et je le dirai.
- **φ = 1 :** μ₂D, a₀ = 0,77 × 10⁻¹⁰, champ externe d'Andromède, V_M31 commune ~ N(220 ; 25) km/s, mêmes nuisances qu'au tour 14. Tout est marginalisé.
- **Échantillon :** tous les satellites du fichier `dwarf_m31.csv` (v1.1.3) avec une dispersion mesurée, une magnitude et un rayon, sauf la spirale M33. Une limite supérieure sur la dispersion exclut l'objet. Sans détection de HI, f_HI = 0.
- **Mode binaire :** publié aussi (compatible avec μ₂D à moins de 2σ, ou non), sans compter pour le verdict.

**Une règle est « utile » si elle remplit les trois conditions de Gemini :**

1. **Calage** d'au moins 90 % (brut et équilibré), et au plus une naine de marée mal classée.
2. **Non-trivialité :** au moins 4 satellites d'Andromède en φ = 1, et au moins 15 % de l'échantillon.
3. **Gain :** −2 ln Z plus bas d'au moins 6 que « tout en φ = 0 », χ²/N₁ ≤ 2,0 sur les satellites mis en φ = 1, et aucun à 3,5σ ou plus.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Tous les satellites en φ = 1 : χ²/N entre 1,0 et 3,8 (centre 2,0) | 72 % |
| S2 | Les satellites faibles s'accordent moins bien que les brillants | 70 % |
| S3 | R1 met 3 satellites au plus en φ = 1 | 85 % |
| S4 | R1 passe le calage (90 % brut et équilibré) | 78 % |
| S5 | R2, R3 et R4 échouent toutes au calage équilibré | 80 % |
| S6 | R3 met entre 4 et 14 satellites en φ = 1 | 70 % |
| S7 | R2 : χ²/N₁ entre 0,8 et 3,0 | 70 % |
| S8 | « Tout en φ = 1 » bat « tout en φ = 0 » en évidence (dispersion publiée) | 65 % |
| S9 | Un quart au moins des satellites sont à plus de 3σ sous la prédiction φ = 0 | 60 % |
| S10 | Aucune règle ne remplit les trois conditions | 87 % |

### Les paris de Gemini

- Tous les satellites en φ = 1 : χ²/N = 5,5, dans [3,2 ; 9,0]. Brillants (L_V ≥ 1,5 × 10⁶) : 2,4, dans [1,2 ; 4,2]. Faibles : 6,5, dans [3,5 ; 10,5].
- R1 : exactitude de calage 92 %, dans [85 ; 98] ; 1 satellite en φ = 1, dans [0 ; 3].
- R2 : exactitude de calage 78 %, dans [68 ; 86] ; 7 satellites, dans [5 ; 11].
- Aucune règle ne remplit les trois conditions.

Cela fait huit paris. Ses exactitudes sont jugées sur l'exactitude brute.

### Les règles de mise à jour

**La mienne** (départ : particule 83 %, hybride 9 %, MOND et autres 8 %). L'énergie noire ne bouge pas.

- **Aucune règle utile :** hybride −2, particule +2. Au moins une règle utile : hybride +4, particule −4.
- **Andromède, règle symétrique.** « Tout en φ = 1 » bat « tout en φ = 0 » d'au moins 10 dans les deux variantes, avec χ²/N ≤ 2 : MOND et autres +3, particule −3. L'inverse, d'au moins 10 dans les deux variantes : MOND et autres −1, particule +1.

**Celle de Gemini** (départ : particules 85 %, hybride 7 %, trous noirs primordiaux 6 %, MOND pur 2 %).

- **Échec (88 / 4) :** aucune règle ne remplit les trois conditions.
- **Survie (82 / 10) :** au moins une règle les remplit, sans être contredite par les naines de marée.
- **Neutre :** calage d'au moins 90 %, χ²/N₁ ≤ 2,0 sur au moins 4 satellites, mais sans battre « tout en φ = 0 ».

**Ce que ce tour ne dira pas.** Une règle qui passerait ne serait qu'une description. Elle ne donnerait pas le mécanisme qui manque à la VCG.

## 31. Tour 15 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 30 (commit 6f52fbc).*

- Calage : `scripts/46_tour15_regles_v44.py` → [`results/tour15_calage_v44.json`](../results/tour15_calage_v44.json), figé au commit 89d31fd.
- Test caché : `scripts/47_tour15_andromede_v44.py` (commit 106b5a4, avant l'ouverture des données) → [`results/tour15_andromede_v44.json`](../results/tour15_andromede_v44.json).
- Contrôles ajoutés après coup : `scripts/48_tour15_controles_v44.py` → [`results/tour15_controles_v44.json`](../results/tour15_controles_v44.json).

**En bref.**

- **Aucune des quatre règles n'est utile** au sens des trois conditions.
- **R1, la règle de Gemini, réussit le calage à 99 %.** Mais elle met les 34 satellites d'Andromède en φ = 0. Les données ne la contredisent pas, mais elles ne la mettent pas à l'épreuve.
- **En phase φ = 1, μ₂D échoue sur Andromède** (χ²/N = 5,02). J'avais parié sur un succès relatif, Gemini sur un échec : il avait raison.
- **La phase φ = 0 n'est pas bonne non plus** (χ²/N = 4,19). Elle gagne, mais elle prédit des dispersions trop fortes.

### Étape 1 : le calage

| Règle | Seuils calés | Exactitude brute | Équilibrée | Naines de marée mal classées | Satellites en φ = 1 | χ²/N₁ | Δ(−2 ln Z) face à « tout en φ = 0 » | Utile ? |
| :-- | :--- | --: | --: | --: | --: | --: | --: | :-: |
| R1 | f₀ = 0,0088 ; r₀ = 0,23 | 99,5 % | 99,1 % | 0 | 0 | — | 0,0 | non |
| R2 | M₀ = 4,0 × 10⁷ ; Σ_max = 1 470 | 89,3 % | 70,5 % | 6 | 3 | 3,42 | −1,7 | non |
| R3 | M₀ = 4,0 × 10⁷ ; r₀ = 0,23 | 90,9 % | 80,0 % | 0 | 4 | 4,33 | −1,5 | non |
| R4 | f₁ = 0,0018 ; r₀ = 0,23 | 90,9 % | 80,0 % | 0 | 4 | 4,33 | −1,5 | non |

- **R1 passe seule.** Ses deux erreurs sont NGC 3522 et NGC 5631, deux elliptiques qui ont du gaz.
- **R2, R3 et R4 échouent au même endroit.** Sans critère de gaz, les amas et presque toutes les elliptiques passent en φ = 1. Ma règle R4, la seule tirée d'un mécanisme de la VCG, en fait partie. R2 se trompe aussi sur les six naines de marée.
- **Le succès de R1 a une explication moins flatteuse.** SPARC ne contient que des galaxies avec du gaz : la plus pauvre a f_HI = 0,012, juste au-dessus du seuil calé. R1 apprend donc surtout « ressemble à SPARC ».

**Les six naines de marée (question piège n° 2).** Masses en 10⁸ M☉, rayons en kpc.

| Naine | M_bar | R_h | f_HI | g_int/g_ext (définition de Gemini) | Même rapport, deux champs newtoniens |
| :--- | --: | --: | --: | --: | --: |
| NGC5291N | 17,5 | 8,1 | 0,92 | 0,077 | 3,48 |
| NGC5291S | 16,5 | 6,0 | 0,94 | 0,119 | 1,32 |
| NGC5291SW | 6,8 | 4,0 | 0,94 | 0,139 | 2,06 |
| NGC7252E | 4,7 | 3,8 | 0,77 | 0,065 | 0,43 |
| NGC7252NW | 10,2 | 6,5 | 0,88 | 0,077 | 0,88 |
| VCC2062 | 1,5 | 2,2 | 0,61 | 0,081 | 0,92 |

- M_bar suit la définition de Gemini : l'hélium est compté, le gaz moléculaire ne l'est pas. L'écart avec la valeur publiée va de −4 % à +25 %.
- Avec la définition de Gemini, les six sont sous 0,5 : R1 les classe bien, sans retouche.
- Avec deux champs newtoniens et le même seuil de 0,5, cinq sur six seraient mal classées. Il faut alors recaler r₀ vers 6,3, et R1 repasse sans erreur sur elles.
- Le critère sépare donc bien les naines de marée. Mais sa valeur n'a de sens qu'avec sa définition.

### Étape 2 : Andromède

34 satellites sur les 43 du fichier. Écartés : deux limites supérieures (Andromeda XII et XXIV) et sept objets sans dispersion.

| χ²/N en φ = 1 | μ₂D (0,77) | McGaugh (1,20) |
| :--- | --: | --: |
| Les 34 satellites | 5,02 | 4,52 |
| Les 10 brillants (L_V ≥ 1,5 × 10⁶) | 4,17 | 3,84 |
| Les 24 faibles | 5,75 | 5,09 |

| Satellite (exemples) | σ observée | σ en φ = 1 | Tension | σ en φ = 0 | Tension |
| :--- | --: | --: | --: | --: | --: |
| Andromeda V | 10,5 | 2,9 | 5,1σ | 10,9 | 0,2σ |
| Andromeda IX | 10,9 | 1,7 | 4,5σ | 11,3 | 0,2σ |
| Andromeda XVIII | 9,9 | 4,5 | 4,1σ | 9,9 | 0,0σ |
| Andromeda XXVII | 14,8 | 1,3 | 4,3σ | 10,2 | 1,3σ |
| Andromeda XXI | 6,1 | 1,7 | 4,3σ | 13,7 | 3,4σ |
| Andromeda XIX | 7,8 | 1,6 | 4,0σ | 18,4 | 3,4σ |
| Andromeda VII | 13,0 | 10,5 | 1,2σ | 18,7 | 1,8σ |
| Cassiopeia III | 8,4 | 7,8 | 0,3σ | 19,1 | 3,9σ |
| Andromeda II | 7,8 | 6,0 | 1,0σ | 18,2 | 3,6σ |
| Andromeda XXV | 3,7 | 1,7 | 1,7σ | 12,9 | 4,1σ |
| NGC 147 | 16,0 | 29,3 | 3,2σ | 31,2 | 3,4σ |
| NGC 185 | 24,0 | 24,5 | 0,1σ | 24,6 | 0,2σ |

- **Les deux phases se trompent en sens opposé.** En φ = 1, la prédiction est trop basse pour 32 satellites sur 34. En φ = 0, elle est trop haute pour 26 sur 34.
- **Évidence, « tout en φ = 1 » moins « tout en φ = 0 » :** +15,1 avec la dispersion publiée, +50,4 avec 0,4 dex. Positif : φ = 0 gagne.
- **Avec la loi de McGaugh, la première variante est à égalité** (−1,8) ; la seconde donne +33,5.
- **Les nuisances sont poussées à bout :** l'ajustement voudrait une vitesse d'Andromède de 78 km/s au lieu de 220.
- **Mode binaire :** 14 satellites sur 34 sont compatibles avec φ = 1 à moins de 2σ. Aucune règle ne les retrouve mieux que le hasard (p de Fisher de 0,36 au mieux).

**Contrôles ajoutés après coup.**

- **Témoins.** J'ai tiré 200 faux systèmes d'Andromède de chaque phase. Si φ = 1 était vrai partout, l'écart d'évidence vaudrait −330 ± 29. Si φ = 0 était vrai partout, +570 ± 86. Les données donnent +15. **Aucune des deux phases, telle que je l'ai calculée, ne décrit Andromède à elle seule.**
- **Sans champ externe,** le cas le plus favorable à φ = 1, χ²/N vaut encore 3,79.
- **Sans les quatre elliptiques naines** (M 32, NGC 147, 185 et 205) : χ²/N = 5,09. Rien ne change.
- **Le meilleur tri possible, choisi en regardant les réponses,** gagnerait 73 avec 15 satellites en φ = 1. Un tel tri gagne toujours : ce n'est pas un indice. Je n'ai pas cherché de règle après coup.

### Ce que cela change

- **La VCG reste sans règle de phase validée.** La meilleure candidate, R1, dit en clair : φ = 1 demande du gaz et de l'isolement. C'est une description, pas une loi.
- **R1 peut être testée, mais pas ici.** Andromède n'a qu'un satellite riche en gaz dans l'échantillon, LGS 3, et il n'est pas isolé au sens de la règle. Il faut des naines isolées, avec et sans gaz.
- **Le ΛCDM de ce test est une version simple :** ni marées, ni cœurs. Les marées abaissent les dispersions, donc dans le bon sens. Je ne l'ai pas calculé, et je ne peux pas dire que cela suffirait.

**Limites.**

- **Correction numérique.** Au premier passage, la vitesse d'Andromède butait sur le bord de ma grille (100 km/s). J'ai élargi la grille à 20 km/s et relancé. L'écart d'évidence passe de +22,0 à +15,1, et χ²/N de 5,12 à 5,02. Aucun verdict ne change.
- Une seule dispersion par satellite, équilibre supposé, étoiles binaires non corrigées. Elles peuvent gonfler les dispersions les plus faibles.
- Les masses des hôtes des naines de marée sont estimées à partir de leur lumière.

### Verdicts : 6 sur 10

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| S1 | φ = 1 : χ²/N entre 1,0 et 3,8 | 5,02 | ✗ |
| S2 | Les faibles s'accordent moins bien | 5,75 contre 4,17 | ✓ |
| S3 | R1 : 3 satellites au plus | 0 | ✓ |
| S4 | R1 passe le calage | 99,5 % et 99,1 % | ✓ |
| S5 | R2, R3 et R4 échouent au calage équilibré | 70,5, 80,0 et 80,0 % | ✓ |
| S6 | R3 : 4 à 14 satellites | 4 | ✓ |
| S7 | R2 : χ²/N₁ entre 0,8 et 3,0 | 3,42 | ✗ |
| S8 | « Tout en φ = 1 » bat « tout en φ = 0 » | +15,1 | ✗ |
| S9 | Un quart à plus de 3σ sous φ = 0 | 7 sur 34 | ✗ |
| S10 | Aucune règle utile | aucune | ✓ |

**Paris de Gemini : six justes sur huit.**

- Justes : les trois χ²/N (5,02, 4,17 et 5,75), R1 à 0 satellite, l'exactitude de R2, et l'absence de règle utile.
- Faux : l'exactitude de R1 (99 %, au-dessus de 98) et le nombre de satellites de R2 (3, pour 5 à 11).
- **Un arbitrage en sa faveur.** J'ai ajouté au calage 155 amas globulaires, qu'il n'avait pas demandés. Avec eux, R2 atteint 89,3 %, hors de son intervalle. Sur son propre jeu, elle atteint 75,9 %, dedans. Son pari portait sur son jeu : je le compte juste.
- Avec ses seuils de départ, R2 aurait envoyé 8 satellites en φ = 1, avec χ²/N₁ = 4,32.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Aucune règle utile : hybride 9 → **7 %**, particule +2. « Tout en φ = 0 » gagne d'au moins 10 dans les deux variantes : MOND et autres 8 → **7 %**, particule +1. Au total : particule **86 %**, hybride **7 %**, MOND et autres **7 %**. Énergie noire inchangée : Λ 60 %, champ lent 25 %, autre 15 %.
- **Celle de Gemini.** Échec : particules **88 %**, hybride **4 %**, trous noirs primordiaux 6 %, MOND pur 2 %. Énergie noire inchangée : Λ 55 %, couplage 25 %, quintessence 20 %.
- **Réserve.** La condition 2 rend impossible le succès d'une règle comme R1, qui range tous les satellites du même côté. La baisse de l'hybride vient de ce choix autant que des données.

**Score cumulé :** 93 prédictions justes sur 135 (tour 15 : 6 sur 10). Gemini : 55 sur 77 depuis le tour 4.

## 32. Tour 16 — protocole et engagements avant le calcul (R1 sur les naines isolées, marées à Andromède)

*Écrit le 26 décembre 2026, avant tout code du tour 16, en réponse à Gemini. Les sections 1 à 31 restent figées.*

**Deux volets.**

- **A.** La règle R1 (gaz et isolement → φ = 1), seuils figés au tour 15, est appliquée à des naines isolées. Un calcul de puissance passe d'abord. S'il échoue, le test n'est pas fait.
- **B.** Andromède est refaite avec des marées dans φ = 0.

**Ce que je savais avant d'écrire.**

- J'ai lu la liste des naines isolées avec un filtre qui cache les vitesses. J'ai vu leurs luminosités, leurs tailles, leur gaz et les barres d'erreur.
- **Mais ce test n'est pas aveugle.** Ces dispersions sont publiées, et j'en connais la plupart de mémoire, à peu près. Gemini aussi. Mes paris en tiennent compte.
- **Andromeda XVIII a déjà servi au tour 15.** J'y ai vu qu'elle préfère nettement φ = 0 (16,3 en −2 ln Z, donc environ 8 en ln Z).

**Unités.** Gemini raisonne en ln Z. Mes tours précédents donnaient −2 ln Z. Ici, tout est en **ln Z**. L'écart du tour 15 entre les deux phases (15,1) vaut donc 7,5 en ln Z.

### Volet A : l'échantillon

**Critère :** le catalogue de Pace (v1.1.3) donne une dispersion, une taille et une magnitude, et **n'attribue pas d'hôte** à la galaxie. Ce critère ne dépend pas des vitesses.

| Branche | Naines | Nombre |
| :--- | :--- | --: |
| Avec gaz | Aquarius, IC 1613, Leo A, Leo T, NGC 6822, Pegasus, Phoenix, Sagittarius dIrr, UGC 4879, WLM | 10 |
| Sans gaz | Cetus, Tucana, Andromeda XVIII | 3 |

- Les minimums de Gemini (5 et 3) sont atteints, de justesse pour la branche sans gaz.
- **Variante élargie :** plus Antlia B (avec gaz, liée à NGC 3109) et Eridanus II (sans gaz, à 370 kpc de la Voie lactée).
- **Variante jamais vue :** sans Andromeda XVIII.
- **Variante sans les trois grandes irrégulières** (IC 1613, NGC 6822, WLM), où la rotation des étoiles peut compter.

### Volet A : les modèles

- **Même observable partout :** la dispersion des étoiles, par le théorème du viriel. Aucune courbe de rotation.
- **Baryons, dans les deux phases :** étoiles (sphère de Plummer, Υ_V = 2 ± 0,15 dex) et gaz (1,33 M_HI). La taille du gaz vient de la relation entre masse et diamètre de Wang et al. (2016), pour un disque exponentiel : rayon de demi-masse de 0,645 R_HI.
- **φ = 1 :** μ₂D, a₀ = 0,77 × 10⁻¹⁰. Champ externe : le plus grand de 0,03 × 1,2 × 10⁻¹⁰ m/s² et de V²/d pour la Voie lactée et Andromède, avec 0,3 dex d'incertitude.
- **φ = 0 :** halo NFW sans marées, comme au tour 15 (dispersion publiée). Variante : 0,4 dex sur la masse du halo.
- **Facteur d'anisotropie :** 1 ± 0,12 dans les deux phases.
- **Phase donnée par R1 :** f_HI ≥ 0,0088 et g_int/g_ext ≥ 0,23, sans retouche. Une naine à gaz trop diffuse peut donc être mise en φ = 0.

### Volet A : la puissance, et les seuils d'abandon de Gemini

1 000 faux échantillons pour chacune des trois vérités, avec les vraies barres d'erreur. Je renonce au test si l'un de ces seuils n'est pas tenu :

| Quantité | Seuil |
| :--- | :--- |
| R1 vraie : elle bat les deux phases pures d'au moins 3 | 70 % |
| Naines sans gaz, φ = 0 vraie : elle bat φ = 1 d'au moins 2 | 60 % |
| Naines avec gaz, φ = 1 vraie : elle bat φ = 0 d'au moins 3 | 70 % |
| Faux positifs : R1 bat la vraie phase pure d'au moins 3 | 5 % au plus |

Le calcul de puissance n'utilise aucune dispersion observée. Il sera publié avant le test.

### Volet B : les marées

- **Traces de marée :** Peñarrubia et al. (2010), pente interne 1. Avec x la fraction de masse encore liée, g(x) = 2^μ x^η/(1 + x)^μ ; (μ ; η) = (0,4 ; 0,3) pour V_max et (−0,3 ; 0,4) pour r_max. Sous x = 0,9, la pente externe passe de 3 à 5.
- **A priori sur x :** Han et al. (2016), simulations Aquarius. Loi log-normale, médiane 0,42 (d/R₂₀₀)^1,4, largeur 1,1 en ln x, coupée à x = 1.
- **R₂₀₀ d'Andromède :** pour une masse de 1,5 × 10¹² M☉. Variantes : 1,0 et 2,5 × 10¹².
- Aucun ajustement par satellite : x est intégré dans l'évidence.
- **Variante à cœur, pour diagnostic seulement :** pente interne 0, avec (0,4 ; 0,37) et (−1,3 ; 0,05).
- **Limite connue :** les étoiles arrachées et le gonflement des galaxies par les marées ne sont pas modélisés.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | Puissance avec gaz : 85 % ou plus | 85 % |
| T2 | Puissance sans gaz : entre 65 et 98 % (centre 88) | 70 % |
| T3 | Puissance globale : entre 60 et 98 % (centre 85) | 70 % |
| T4 | Faux positifs : 1 % au plus | 85 % |
| T5 | Avec gaz : φ = 1 bat φ = 0 de 0 à 18 (centre 8) | 75 % |
| T6 | Avec gaz : χ²/N en φ = 1 entre 1,8 et 4,2 (centre 2,9) | 70 % |
| T7 | Sans gaz : φ = 0 moins φ = 1 entre −1 et +9 (centre 4) | 75 % |
| T8 | Sans Andromeda XVIII, Cetus et Tucana préfèrent φ = 1 | 75 % |
| T9 | R1 bat les deux phases pures, mais grâce à Andromeda XVIII seule : aucune mise à jour | 60 % |
| T10 | Andromède avec marées : χ²/N entre 1,8 et 3,6 (centre 2,6) | 75 % |
| T11 | Satellites encore surestimés : 18 à 27 sur 34 (centre 22) | 70 % |
| T12 | Gain dû aux marées : 8 à 35 (centre 20) | 75 % |

**Notre vrai désaccord :** Gemini croit le test trop faible (55, 30 et 25 % de puissance). Je le crois assez fort. Le calcul tranchera.

### Les paris de Gemini (intervalles à 80 %)

- **Échantillon :** 11 naines avec gaz [8 ; 16], 4 sans gaz [2 ; 6].
- **Puissance :** avec gaz 55 % [35 ; 80], sans gaz 30 % [15 ; 55], globale 25 % [10 ; 50].
- **Avec gaz :** χ²/N en φ = 1 de 1,8 [0,9 ; 3,5], en φ = 0 de 2,6 [1,3 ; 5,0] ; φ = 1 moins φ = 0 : +2,5 [−2 ; +8].
- **Sans gaz :** χ²/N en φ = 1 de 2,2 [0,8 ; 5,5], en φ = 0 de 2,5 [1,0 ; 5,5] ; φ = 0 moins φ = 1 : −0,5 [−4 ; +3,5].
- **Global :** R1 contre tout φ = 1 : −0,5 [−4 ; +3,5] ; contre tout φ = 0 : +2,0 [−2,5 ; +7,5]. Ces deux écarts sont les mêmes nombres que ceux des deux branches si R1 met toutes les naines à gaz en φ = 1. Je ne compte alors que les branches.
- **Andromède avec marées :** χ²/N 2,1 [1,3 ; 3,3] ; 18 satellites surestimés [13 ; 23] ; gain +18 [+6 ; +38] ; écart avec φ = 1 : +33 [+18 ; +55]. Son dernier centre semble ajouter 15,1 au lieu de 7,5. Je juge sur son intervalle, tel quel.

### Les règles de mise à jour

**Celle de Gemini** (départ 88 / 4 / 6 / 2 pour particules, hybride, trous noirs primordiaux, MOND pur).

| Issue | Conditions | Nouveau partage |
| :--- | :--- | :--- |
| R1 gagne nettement | bat les deux phases pures d'au moins 5, et d'au moins 3 sur chaque branche ; reste à +2 si l'on retire n'importe quelle naine ; χ²/N ≤ 2,5 par branche | 82 / 10 / 6 / 2 |
| R1 gagne un peu | plus petit écart entre 2 et 5, sans dépendre d'une seule naine | 86 / 6 / 6 / 2 |
| Tout φ = 1 gagne | d'au moins 5 sur R1 et sur φ = 0, χ²/N ≤ 2,5 | 87 / 2 / 6 / 5 |
| Tout φ = 0 gagne | d'au moins 5 sur R1 et sur φ = 1, χ²/N ≤ 2,5 | 90,5 / 1,5 / 6 / 2 |
| Autre cas | écart sous 2, χ²/N au-dessus de 3 partout, ou conditions non remplies | inchangé |

**La mienne** (départ : particule 86, hybride 7, MOND et autres 7), avec les mêmes conditions.

- R1 gagne nettement : hybride +4, particule −4. Un peu : hybride +2, particule −2.
- Tout φ = 1 gagne : MOND et autres +3, hybride −2, particule −1.
- Tout φ = 0 gagne : particule +3, hybride −2, MOND et autres −1.
- Autre cas, ou renoncement : rien.
- **Andromède avec marées :** χ²/N ≤ 1,5 : particule +1, MOND et autres −1. χ²/N > 3 : l'inverse.

« Sans dépendre d'une seule naine » veut dire : si l'on retire n'importe quelle naine, R1 reste devant les deux phases pures.

**Ce que ce tour ne dira pas.** Gemini ne voit aucun mécanisme qui ferait passer φ de 1 à 0 quand le gaz part. Moi non plus. Même si R1 gagne, elle reste une étiquette, et Gemini plafonne alors l'hybride à 10 %.

## 33. Tour 16 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 32 (commit ff3cd5f).*

- Puissance : `scripts/49_tour16_puissance_v44.py` → [`results/tour16_puissance_v44.json`](../results/tour16_puissance_v44.json), publié au commit 850caa6, avant la lecture des dispersions.
- Test de R1 : `scripts/50_tour16_naines_isolees_v44.py` → [`results/tour16_naines_isolees_v44.json`](../results/tour16_naines_isolees_v44.json).
- Marées : `scripts/51_tour16_marees_v44.py` → [`results/tour16_marees_v44.json`](../results/tour16_marees_v44.json).
- Contrôles ajoutés après coup : `scripts/52_tour16_controles_v44.py` → [`results/tour16_controles_v44.json`](../results/tour16_controles_v44.json).

**En bref.**

- **Le test était assez puissant** (98 à 99 %). Gemini le croyait trop faible.
- **R1 bat les deux phases pures** (+8,9 et +3,6), **mais une seule naine fait la différence :** Andromeda XVIII. Sans elle, « tout en φ = 1 » bat R1. Selon les règles écrites d'avance : aucune mise à jour.
- **μ₂D réussit bien sur huit des dix naines à gaz.** Elle échoue sur Phoenix et IC 1613.
- **Un halo de matière noire à cœur fait aussi bien, sans aucune règle de phase** (contrôle ajouté après coup).
- **Les marées réparent en grande partie φ = 0 à Andromède :** χ²/N passe de 4,19 à 2,07. Gemini annonçait 2,1.

### Volet A : la puissance

| Quantité | Résultat | Seuil | Pari de Gemini |
| :--- | --: | --: | --: |
| R1 vraie : elle bat les deux phases d'au moins 3 | 98,6 % | 70 % | 25 % [10 ; 50] |
| Sans gaz, φ = 0 vraie | 98,5 % | 60 % | 30 % [15 ; 55] |
| Avec gaz, φ = 1 vraie | 99,2 % | 70 % | 55 % [35 ; 80] |
| Faux positifs | 0,1 % | 5 % au plus | — |

Les quatre seuils sont tenus, aussi dans la variante à 0,4 dex. Le test est donc lancé. Cette puissance suppose que l'un des modèles calculés est le vrai.

### Volet A : le test

Dispersions en km/s. Dernière colonne : ln Z en φ = 1 moins ln Z en φ = 0. R1 attend un nombre positif avec gaz, négatif sans gaz.

| Naine | Gaz | σ observée | σ en φ = 1 | Tension | σ en φ = 0 | Tension | Écart |
| :--- | :-: | --: | --: | --: | --: | --: | --: |
| Aquarius | oui | 7,8 | 8,4 | 0,3σ | 12,2 | 1,6σ | +1,5 |
| IC 1613 | oui | 10,8 | 21,6 | 3,7σ | 27,6 | 4,4σ | +2,9 |
| Leo A | oui | 9,0 | 11,4 | 1,5σ | 15,0 | 2,4σ | +2,2 |
| Leo T | oui | 6,0 | 5,0 | 1,0σ | 8,0 | 1,1σ | +0,4 |
| NGC 6822 | oui | 23,2 | 25,1 | 0,5σ | 30,4 | 1,5σ | +1,2 |
| Pegasus dIrr | oui | 12,3 | 11,2 | 0,6σ | 17,2 | 1,6σ | +1,4 |
| Phoenix | oui | 9,3 | 5,9 | 2,9σ | 10,5 | 0,6σ | −3,7 |
| Sagittarius dIrr | oui | 9,4 | 10,5 | 0,5σ | 12,7 | 1,2σ | +0,9 |
| UGC 4879 | oui | 9,6 | 10,5 | 0,5σ | 13,6 | 1,5σ | +1,3 |
| WLM | oui | 17,5 | 18,6 | 0,4σ | 22,3 | 1,2σ | +0,8 |
| Cetus | non | 8,3 | 7,3 | 0,6σ | 15,2 | 2,7σ | +3,6 |
| Tucana | non | 6,2 | 5,1 | 0,7σ | 9,6 | 1,5σ | +1,0 |
| Andromeda XVIII | non | 9,9 | 4,5 | 4,1σ | 9,9 | 0,0σ | −8,2 |
| Antlia B * | oui | 8,0 | 6,1 | 1,1σ | 10,4 | 1,0σ | +0,1 |
| Eridanus II * | non | 6,9 | 2,4 | 4,1σ | 7,9 | 0,5σ | −8,4 |

\* Variante élargie seulement.

R1 met les naines à gaz en φ = 1 et les autres en φ = 0, sans exception.

| Échantillon | R1 − tout φ = 0 | R1 − tout φ = 1 | Pire cas si on retire une naine | Verdict |
| :--- | --: | --: | --: | :--- |
| **Principal (13 naines)** | +8,9 | +3,6 | −4,6 | aucune mise à jour |
| Principal, 0,4 dex sur la masse du halo | +4,6 | +4,7 | −3,4 | aucune mise à jour |
| Principal, loi de McGaugh (1,20) | +8,5 | +2,2 | −4,9 | aucune mise à jour |
| Sans Andromeda XVIII (jamais vues) | +8,9 | −4,6 | −4,6 | aucune mise à jour |
| Sans les trois grandes irrégulières | +3,9 | +3,6 | −4,6 | aucune mise à jour |
| Élargi : avec Antlia B et Eridanus II | +8,9 | +12,0 | +3,6 | R1 devant, sans dépendre d'une seule naine |

- **Avec gaz,** neuf naines sur dix préfèrent φ = 1. χ²/N vaut 2,66 en φ = 1 et 3,92 en φ = 0.
- **Sans gaz, R1 se trompe deux fois sur trois.** Cetus et Tucana préfèrent φ = 1. χ²/N vaut 3,10 en φ = 0 et 5,80 en φ = 1.

**Le choix de l'échantillon décide du verdict, et je dois le dire clairement.**

- Avec Eridanus II, R1 bat les deux phases pures sans dépendre d'une seule naine. Une seule condition lui manque pour gagner nettement : χ²/N vaut 2,53 sur la branche à gaz, pour une limite de 2,5.
- J'ai écarté Eridanus II par un critère fixé d'avance : le catalogue en fait un satellite de la Voie lactée. Mais je connaissais à peu près sa dispersion en fixant ce critère.
- Andromeda XVIII, elle, avait déjà servi au tour 15. Sur les douze naines jamais vues, R1 perd de 4,6 contre « tout en φ = 1 ».
- Conclusion honnête : trois ou quatre naines sans gaz ne suffisent pas à juger R1.

**Contrôles ajoutés après coup.**

- **Écarts attendus, avec gaz.** Si φ = 1 est vraie : +13,1 ± 3,6. Observé : +8,9. C'est compatible.
- **Écarts attendus, sans gaz** (φ = 0 moins φ = 1). Si φ = 0 est vraie : +26,7 ± 13,8. Si φ = 1 est vraie : −11,7 ± 3,7. Observé : +3,6, entre les deux.
- **Qualité absolue de μ₂D sur les naines à gaz :** 3,6 écarts-types sous l'attendu, à cause de Phoenix et d'IC 1613. Sans ces deux naines, l'accord est normal. Les retirer après coup n'est pas un argument, seulement un constat.
- **Halo à cœur.** Je remplace le NFW par un halo à cœur, de mêmes V_max et r_max. Sur les naines à gaz, l'avance de φ = 1 disparaît : +8,9 devient −1,8. Sans gaz, ce halo bat φ = 1 de 6,0. Ce modèle unique bat donc R1 de 4,2, sans règle de phase. Réserve : je l'ai choisi après coup, et la théorie n'attend pas de tels cœurs dans les naines les plus faibles.

### Volet B : Andromède avec marées

| Modèle φ = 0 | χ²/N | Surestimés (sur 34) | Gain sur le halo sans marées (ln Z) | Avance sur φ = 1 (ln Z) |
| :--- | --: | --: | --: | --: |
| **Principal** | 2,07 | 21 | +36,5 | +44,1 |
| Andromède à 1,0 × 10¹² M☉ | 2,20 | 21 | +34,6 | +42,1 |
| Andromède à 2,5 × 10¹² M☉ | 1,91 | 19 | +38,8 | +46,4 |
| 0,4 dex sur la masse du halo | 1,62 | 21 | +22,7 | +47,9 |
| Halo à cœur (diagnostic) | 1,43 | 18 | +42,4 | +50,0 |

| Satellite (exemples) | σ observée | Sans marées | Tension | Avec marées | Tension |
| :--- | --: | --: | --: | --: | --: |
| Andromeda XXV | 3,7 | 12,9 | 4,1σ | 9,9 | 2,4σ |
| Cassiopeia III | 8,4 | 19,1 | 3,9σ | 16,6 | 2,5σ |
| Andromeda II | 7,8 | 18,2 | 3,6σ | 15,8 | 2,5σ |
| Andromeda XIX | 7,8 | 18,4 | 3,4σ | 12,8 | 1,3σ |
| Andromeda XXI | 6,1 | 13,7 | 3,4σ | 11,2 | 1,8σ |
| Andromeda V | 10,5 | 10,9 | 0,2σ | 9,3 | 0,5σ |
| Andromeda XXVII | 14,8 | 10,2 | 1,3σ | 8,0 | 1,8σ |
| NGC 147 | 16,0 | 31,2 | 3,4σ | 28,0 | 2,6σ |

- **Plus aucun satellite n'est à 3σ ou plus.** Il y en avait sept.
- **Aucun paramètre n'a été ajusté sur Andromède :** les traces et l'a priori sont publiés.
- **Le modèle n'est pas encore parfait.** Sur 1 000 faux systèmes tirés de ce modèle, un seul est aussi mauvais que les données. Sans les quatre elliptiques naines : 1,4 %. Les dispersions observées sont plus étalées que prévu.
- **Le halo à cœur fait encore mieux** (1,43), surtout pour les satellites diffus. Il abîme les plus denses, comme Andromeda XXVII. C'est un diagnostic, pas un résultat enregistré.

### Verdicts : 9 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| T1 | Puissance avec gaz : 85 % ou plus | 99,2 % | ✓ |
| T2 | Puissance sans gaz : 65 à 98 % | 98,5 % | ✗ |
| T3 | Puissance globale : 60 à 98 % | 98,6 % | ✗ |
| T4 | Faux positifs : 1 % au plus | 0,1 % | ✓ |
| T5 | Avec gaz, φ = 1 − φ = 0 : 0 à 18 | +8,9 | ✓ |
| T6 | Avec gaz, χ²/N en φ = 1 : 1,8 à 4,2 | 2,66 | ✓ |
| T7 | Sans gaz, φ = 0 − φ = 1 : −1 à +9 | +3,6 | ✓ |
| T8 | Cetus et Tucana préfèrent φ = 1 | +4,6 | ✓ |
| T9 | R1 gagne grâce à Andromeda XVIII seule | oui | ✓ |
| T10 | Marées, χ²/N : 1,8 à 3,6 | 2,07 | ✓ |
| T11 | Satellites surestimés : 18 à 27 | 21 | ✓ |
| T12 | Gain des marées : 8 à 35 | +36,5 | ✗ |

**Paris de Gemini : neuf justes sur quinze.**

- **Justes :** les deux tailles d'échantillon (10 et 3), les deux χ²/N avec gaz, χ²/N sans gaz en φ = 0, et **ses quatre paris sur Andromède**. Il annonçait 2,1 pour χ²/N ; c'est 2,07.
- **Faux :** les trois puissances, l'écart avec gaz (+8,9, pour 8 au plus), χ²/N sans gaz en φ = 1 (5,80, pour 5,5 au plus) et l'écart sans gaz (+3,65, pour 3,5 au plus).

### Mises à jour, selon les règles écrites d'avance

- **Aucune, des deux côtés.** R1 bat les deux phases pures, mais cela dépend d'une seule naine. Avec marées, χ²/N est entre 1,5 et 3 : ma règle ne bouge pas.
- **Moi :** particule 86 %, hybride 7 %, MOND et autres 7 %. **Gemini :** particules 88 %, hybride 4 %, trous noirs primordiaux 6 %, MOND pur 2 %. Énergie noire inchangée.

**Ce qu'il faut retenir pour la VCG.**

- μ₂D décrit bien la plupart des naines isolées à gaz, sans réglage. C'est un point réel en sa faveur, mais un halo à cœur fait aussi bien.
- La VCG n'a toujours ni règle de phase établie, ni mécanisme pour en écrire une.
- Pour trancher R1, il faut d'autres naines isolées sans gaz.

**Limites.** Équilibre supposé. Rotation des étoiles et étoiles binaires non corrigées. Taille du gaz déduite de sa masse. Pertes d'étoiles par marées non modélisées. Les dispersions des naines isolées étaient connues, à peu près, avant les paris.

**Score cumulé :** 102 prédictions justes sur 147 (tour 16 : 9 sur 12). Gemini : 64 sur 92 depuis le tour 4.

## 34. Tour 17 — protocole et engagements avant le calcul (matière noire complète contre μ₂D, satellites de la Voie lactée)

*Écrit le 26 décembre 2026, avant tout code du tour 17, en réponse à Gemini. Les sections 1 à 33 restent figées.*

**La question.** Un seul modèle de matière noire, sans phase et sans réglage, décrit-il des satellites de la Voie lactée jamais testés ici mieux que μ₂D ?

**Ce que je savais avant d'écrire.**

- J'ai lu la liste avec un filtre qui cache les dispersions. J'ai vu les luminosités, les tailles, les distances et les barres d'erreur.
- **Ce test n'est pas aveugle.** Ces dispersions sont publiées, et j'en connais la plupart de mémoire, à peu près.
- On sait depuis au moins 2010 (McGaugh et Wolf) que les naines ultra-faibles s'écartent des prédictions de MOND. J'attends donc un échec net de μ₂D. Ce ne sera pas une découverte.
- Eridanus II a déjà servi au tour 16, dans la variante élargie.

### L'échantillon (règle de Gemini)

Satellites de la Voie lactée du catalogue de Pace (v1.1.3), avec une dispersion mesurée et L_V ≥ 10⁴ L☉. Sans les six du tour 14, sans Sagittarius, sans les deux Nuages de Magellan. La coupe porte sur la luminosité, jamais sur la dispersion.

**Onze satellites :** Antlia II, Boötes I, Boötes III, Canes Venatici I, Canes Venatici II, Carina, Centaurus I, Eridanus II, Hercules, Leo I, Leo II. La clause de secours ne sert pas.

**Échantillon étendu (hors verdict) :** jusqu'à L_V ≥ 10³ L☉, avec un terme pour les étoiles binaires. Minor et al. (2010) donnent un gonflement d'au plus 30 % entre 4 et 10 km/s. J'applique un facteur uniforme entre 1 et 1,3 sous 10⁴ L☉, car je ne sais pas quelles naines ont plusieurs époques d'observation.

**Un biais à signaler.** Le catalogue donne une simple limite supérieure pour plusieurs naines faibles. Les écarter favorise le modèle A, qui prédit des dispersions plus fortes. Une variante de l'échantillon étendu les inclura.

### Les deux modèles

- **A, matière noire complète.** Masse du halo par Moster et al. (2013), concentration par Dutton et Macciò (2014), avec leurs dispersions. Forme du halo par Di Cintio et al. (2014) selon X = log₁₀(M★/M_halo), et NFW pour X ≤ −4,1. Marées par les traces de Peñarrubia et al. (2010), dont les exposants publiés à γ = 0 ; 0,5 et 1 sont interpolés sur la pente interne. Masse liée par la loi radiale de Han et al. (2016).
- **R₂₀₀ de la Voie lactée :** pour une masse de 1,0 × 10¹² M☉. Variantes : 0,7 et 1,5 × 10¹².
- **B, μ₂D partout.** a₀ = 0,77 × 10⁻¹⁰, champ externe de la Voie lactée, vitesse commune et autres nuisances du tour 14. Variante : McGaugh à 1,20.
- **Commun aux deux :** Υ_V = 2 ± 0,15 dex, facteur d'anisotropie 1 ± 0,12, même vraisemblance, évidence intégrée. Aucun paramètre n'est ajusté sur ces satellites.
- **Témoins, avant de lire les dispersions :** 1 000 faux échantillons tirés de chaque modèle.

**Contrôle de Gemini (hors verdict) :** corrélation de rang entre ln(σ observée/σ de A) et le péricentre publié par Pace, Erkal et Li (2022), avec le Grand Nuage. Centaurus I n'est pas dans leur table : le calcul porte sur dix satellites.

**Une précision que j'ajoute à la règle de Gemini.** Un écart de plus de 4σ en A est dit « expliqué par le péricentre » si A surestime la dispersion et si le péricentre publié est inférieur à 50 kpc.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | A : χ²/N entre 0,8 et 2,6 (centre 1,5) | 78 % |
| U2 | B : χ²/N entre 12 et 50 (centre 28) | 70 % |
| U3 | A moins B : entre 60 et 260 en ln Z (centre 140) | 72 % |
| U4 | A gagne nettement, au sens de la règle de Gemini | 82 % |
| U5 | Gain de DC14 sur le NFW avec marées : entre −0,5 et +6 (centre 2,5) | 72 % |
| U6 | A surestime entre 4 et 8 satellites sur 11 | 70 % |
| U7 | B sous-estime au moins 10 satellites sur 11 | 85 % |
| U8 | Le pire satellite pour A est Antlia II ou Boötes III | 75 % |
| U9 | Le pire satellite pour B est Boötes I, Boötes III ou Antlia II | 85 % |
| U10 | Corrélation avec le péricentre non significative (p > 0,05) | 78 % |
| U11 | Échantillon étendu : A moins B entre 100 et 400 | 65 % |
| U12 | A est un bon modèle en valeur absolue : au moins 1 % des témoins font pire que les données | 60 % |

**Notre désaccord :** Gemini attend χ²/N = 7,5 pour B, moi 28. Les barres d'erreur sont petites et le champ externe est fort.

### Les paris de Gemini (intervalles à 80 %)

- Nombre de satellites : 11 [8 ; 15].
- A : χ²/N 1,9 [1,0 ; 3,4] ; 60 % de satellites surestimés [40 ; 80].
- B : χ²/N 7,5 [3,5 ; 18] ; 85 % de satellites sous-estimés [65 ; 100].
- A moins B : +28 [+10 ; +65]. Gain de DC14 : +1,5 [−2 ; +6].
- Hors verdict : corrélation +0,35 [−0,10 ; +0,75] ; échantillon étendu +55 [+20 ; +120].

Cela fait neuf paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 88 / 4 / 6 / 2 pour particules, hybride, trous noirs primordiaux, MOND pur). Écarts en ln Z.

| Issue | Condition | Nouveau partage |
| :--- | :--- | :--- |
| A gagne nettement | A − B ≥ 5, χ²/N de A ≤ 2,5, aucun écart de plus de 4σ inexpliqué | 90,5 / 2,5 / 6 / 1 |
| A gagne un peu | A − B entre 2 et 5, ou ≥ 5 avec χ²/N de A entre 2,5 et 3,5 | 89 / 3,5 / 6 / 1,5 |
| B gagne nettement | B − A ≥ 5, χ²/N de B ≤ 2,5 | 85 / 3 / 6 / 6 |
| A échoue | χ²/N de A > 3,5, sans victoire nette de B | 86 / 5 / 6 / 3 |
| Indécis | écart sous 2, les deux χ²/N ≤ 3,5 | inchangé |

**La mienne** (départ : particule 86, hybride 7, MOND et autres 7), avec les mêmes conditions.

- A gagne nettement : particule +1, hybride −0,5, MOND et autres −0,5. C'est peu, parce que je m'y attends.
- A gagne un peu, ou indécis : rien.
- B gagne nettement : MOND et autres +5, particule −4, hybride −1.
- A échoue : hybride +2, MOND et autres +2, particule −4.

**Ce que ce tour ne dira pas.** Un succès de A ne réfute pas la VCG : elle a aussi une phase φ = 0, qui se comporte comme de la matière noire froide. Il dirait seulement que la phase φ = 1 n'est pas utile pour ces satellites. L'appui principal de φ = 1 reste les courbes de rotation des spirales.

## 35. Tour 17 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 34 (commit a66fd7f).*

- Modèles et témoins : `scripts/53_tour17_modeles_v44.py` → [`results/tour17_temoins_v44.json`](../results/tour17_temoins_v44.json), publiés au commit f11efc5, avant la lecture des dispersions.
- Duel : `scripts/54_tour17_duel_v44.py` → [`results/tour17_duel_v44.json`](../results/tour17_duel_v44.json).
- Contrôles ajoutés après coup : `scripts/55_tour17_controles_v44.py` → [`results/tour17_controles_v44.json`](../results/tour17_controles_v44.json).

**En bref.**

- **La matière noire gagne nettement** sur les onze satellites : +38,1 en ln Z. χ²/N vaut 2,09 pour elle et 9,57 pour μ₂D.
- **Gemini a ses neuf paris justes.** J'avais prévu un échec de μ₂D trois fois trop fort.
- **Ce sont les marées qui comptent, pas les cœurs.** Le cœur de Di Cintio n'apporte rien ici (−0,4).
- **Mais ce même modèle, sans rien changer, efface aussi l'avance de μ₂D sur les naines isolées à gaz du tour 16** (contrôle ajouté après coup).

### Le duel

Dispersions en km/s. Dernière colonne : ln Z de A moins ln Z de B.

| Satellite | σ observée | σ en A | Tension | σ en B | Tension | Écart |
| :--- | --: | --: | --: | --: | --: | --: |
| Antlia II | 5,98 | 13,0 | 2,0σ | 1,6 | 4,7σ | +9,4 |
| Boötes I | 4,00 | 6,0 | 1,4σ | 0,7 | 6,1σ | +19,0 |
| Boötes III | 1,69 | 6,1 | 2,3σ | 0,4 | 1,5σ | −2,0 |
| Canes Venatici I | 7,66 | 9,5 | 1,0σ | 3,4 | 4,4σ | +10,1 |
| Canes Venatici II | 5,28 | 4,2 | 0,8σ | 1,5 | 3,7σ | +6,4 |
| Carina | 6,60 | 7,6 | 0,5σ | 4,0 | 1,7σ | +1,1 |
| Centaurus I | 4,20 | 4,6 | 0,4σ | 1,2 | 4,6σ | +10,9 |
| Eridanus II | 6,90 | 7,5 | 0,2σ | 2,6 | 4,1σ | +8,1 |
| Hercules | 2,25 | 5,8 | 2,8σ | 1,2 | 1,5σ | −2,9 |
| Leo I | 9,29 | 6,7 | 1,1σ | 9,3 | 0,1σ | −1,7 |
| Leo II | 7,53 | 6,4 | 0,8σ | 5,1 | 2,4σ | +2,2 |

- **A surestime 8 satellites sur 11**, mais aucun n'est à 3σ. Les pires sont Hercules et Boötes III.
- **B sous-estime 10 satellites sur 11**, dont 6 à plus de 3σ. Pour limiter les dégâts, l'ajustement voudrait une vitesse de la Voie lactée de 56 km/s au lieu de 175.
- **μ₂D fait mieux que A sur trois satellites :** Boötes III, Hercules et Leo I. Pour Leo I, sa prédiction est presque exacte.
- **McGaugh à 1,20 échoue aussi** (χ²/N = 8,07). Cet échec n'est pas propre à μ₂D.
- **Aucun satellite ne décide seul :** en retirant n'importe lequel, l'écart reste d'au moins +30,3.

### Les variantes de A

| Modèle | χ²/N | Surestimés (sur 11) | Écart avec B (ln Z) |
| :--- | --: | --: | --: |
| **A, principal** | 2,09 | 8 | +38,1 |
| NFW avec marées, sans cœur | 2,25 | 10 | +38,5 |
| Cœur de Di Cintio, sans marées | 6,68 | 8 | +14,1 |
| Voie lactée à 0,7 × 10¹² M☉ | 2,25 | 8 | +37,3 |
| Voie lactée à 1,5 × 10¹² M☉ | 1,92 | 8 | +39,0 |
| 0,4 dex sur la masse du halo | 1,40 | 8 | +39,5 |

- **Sans marées, A serait mauvais.** Les marées apportent 24 en ln Z.
- **Le cœur ne change presque rien.** Il aide un peu Carina, Antlia II et Canes Venatici I. Il abîme Leo I et Leo II.

**Les témoins, calculés avant de lire les dispersions.** Si A est vrai, l'écart attendu est de 156 ± 51. Si B est vrai, de −55 ± 8. Les données donnent +38.

- B est donc exclu dans ce cadre, sous ses propres hypothèses.
- **A n'est pas parfait non plus.** L'écart est plus petit que ce qu'il annonce, en partie parce que Boötes III et Hercules ont des dispersions très basses. En qualité absolue, 2,7 % seulement des témoins de A font pire que les données.

### Les contrôles prévus, hors verdict

- **Péricentre :** corrélation de +0,32 sur dix satellites, non significative (p = 0,37). Le signe est celui attendu par Gemini.
- **Échantillon étendu (31 satellites) :** +99,8 avec le terme des étoiles binaires, +116,5 sans. Avec les quatre limites supérieures en plus : +91,0. Les ultra-faibles confirment le verdict. Sans le terme des binaires, χ²/N vaut 1,35 pour A et 9,43 pour B.

### Contrôles ajoutés après coup

- **La piste du tour 16 : un cœur partout.** Sur ces satellites, il ne gagne que +1,5 sur A. Il aide les plus diffus et abîme les plus denses (Canes Venatici II, Centaurus I, Leo II). Pas de quoi remplacer Di Cintio.
- **Le modèle A, sans rien changer, sur Andromède :** χ²/N passe de 2,07 à 1,63. Le cœur y apporte +5,4.
- **Le modèle A sans marées, sur les 13 naines isolées du tour 16.** C'est le contrôle le plus important pour la VCG.
  - Avec gaz, φ = 1 battait le halo sans cœur de 8,9. Face à A, elle perd de 5,4.
  - Cette avance de A vient de Phoenix et d'IC 1613. Sur les huit autres naines à gaz, c'est l'égalité (+0,8 pour φ = 1).
  - Sur les 13 naines, A bat « tout en φ = 1 » de 12,2 et la règle R1 de 8,5, sans aucune règle de phase.
- **Réserve.** Ces deux jeux étaient déjà connus. A n'y a pas été ajusté, mais ce ne sont pas des tests neufs.

### Verdicts : 8 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| U1 | A : χ²/N entre 0,8 et 2,6 | 2,09 | ✓ |
| U2 | B : χ²/N entre 12 et 50 | 9,57 | ✗ |
| U3 | A moins B : 60 à 260 | +38,1 | ✗ |
| U4 | A gagne nettement | oui | ✓ |
| U5 | Gain de DC14 : −0,5 à +6 | −0,42 | ✓ |
| U6 | A surestime 4 à 8 satellites | 8 | ✓ |
| U7 | B sous-estime au moins 10 satellites | 10 | ✓ |
| U8 | Pire satellite pour A : Antlia II ou Boötes III | Hercules | ✗ |
| U9 | Pire satellite pour B : Boötes I, Boötes III ou Antlia II | Boötes I | ✓ |
| U10 | Corrélation non significative | p = 0,37 | ✓ |
| U11 | Échantillon étendu : 100 à 400 | +99,8 | ✗ |
| U12 | Au moins 1 % des témoins font pire | 2,7 % | ✓ |

**Paris de Gemini : neuf justes sur neuf.** Plusieurs sont tout près du centre : χ²/N de A (1,9 annoncé), corrélation (+0,35 annoncé), nombre de satellites (11).

**Pourquoi je me suis trompé.** Je citais de mémoire des dispersions trop anciennes. Le catalogue donne maintenant 1,69 km/s pour Boötes III et 2,25 pour Hercules, bien moins que mes souvenirs. Ces deux naines auraient pesé lourd contre μ₂D.

### Mises à jour, selon les règles écrites d'avance

- **Gemini :** particules 88 → **90,5 %**, hybride 4 → **2,5 %**, trous noirs primordiaux 6 %, MOND pur 2 → **1 %**.
- **Moi :** particule 86 → **87 %**, hybride 7 → **6,5 %**, MOND et autres 7 → **6,5 %**. Énergie noire inchangée des deux côtés.

**Ce qu'il faut retenir pour la VCG.**

- Sur les satellites, la phase φ = 1 n'est pas utile. Ce n'est pas une réfutation : la VCG peut les mettre en φ = 0.
- Sur les naines isolées à gaz, son avance du tour 16 dépendait d'un halo sans cœur. Face à un cœur publié, il n'en reste rien.
- L'appui de φ = 1 repose donc surtout sur les spirales de SPARC, et sur la régularité de leurs courbes. Là aussi, les halos de Di Cintio faisaient mieux ou jeu égal, selon le modèle de bruit (tours 2 à 10).

**Limites.** Équilibre supposé. Étoiles arrachées par les marées non modélisées. Masse de la Voie lactée fixée, avec deux variantes. Dispersions connues, à peu près, avant les paris. Eridanus II avait servi au tour 16.

**Score cumulé :** 110 prédictions justes sur 159 (tour 17 : 8 sur 12). Gemini : 73 sur 101 depuis le tour 4.

## 36. Tour 18 — protocole et engagements avant le calcul (étoiles binaires très écartées, fenêtre 8,3–14 kau)

*Écrit le 26 décembre 2026, avant tout code du tour 18, en réponse à Gemini. Les sections 1 à 35 restent figées.*

**La question.** Dans un couple d'étoiles très écartées, il n'y a pas de matière noire. La gravité y suit-elle Newton, MOND, ou la version à courte portée de la VCG (ξ entre 8,3 et 14 kau) ? La branche principale (ξ = 40 pc) y prédit Newton : ce test ne la touche pas.

### Les deux vérifications demandées par Gemini

**1. La définition de α.** Elle est dans la convention de Banik : 0 pour Newton, 1 pour QUMOND avec la fonction « simple » et le champ de la Galaxie. C'est écrit dans `scripts/07_audit_v38.py` (classe `Dr4Translator`). α est proportionnel à l'excès de vitesse, pas à l'accélération. La clause de fusion de Gemini ne s'applique donc pas.

- VCG à 9,5 kau : α = 0,176 avec g_ext = 1,917 × 10⁻¹⁰ m/s², et 0,136 avec 2,32 × 10⁻¹⁰.
- **Une nuance importante.** Ce α moyen cache une forme différente. L'excès de la VCG est presque nul sous 5 kau, puis grandit : 0,18 vers 11 kau, 0,49 vers 21 kau. Je comparerai donc les formes, pas seulement les moyennes.

**2. Ce qui est public sur Gaia DR4.** Le catalogue est sorti en décembre 2026. J'ai trouvé plusieurs analyses, mais **aucune relue par des pairs**.

| Analyse sur DR4 (non relue) | α, ou G_eff/G quand c'est indiqué |
| :--- | :--- |
| Kupferberg, 7 décembre (github.com/connerkup/gaia-dr4-wide-binaries) | 0,138 (+0,070 / −0,060) ; d'autres choix de l'auteur donnent de −0,01 à 0,06 |
| Devine, 6 décembre (Zenodo 24904470) | 0,076 ± 0,055 à 0,128 ± 0,100 selon les coupes |
| Eckert, 21 décembre (alphaXiv 2612) | −0,015 ± 0,059 ± 0,10 ; version gelée : −0,152 |
| Kadlec, 25 décembre (Zenodo 25632632) | vitesse : 1,002 fois Newton |
| Anonyme dans mes notes, 26 décembre (Zenodo 25664236) | G_eff/G = 1,012 ± 0,014 ± 0,042 |

La valeur 0,138 que nous citions est donc réelle, mais c'est la plus haute du lot, avec 2,3σ seulement.

**La querelle sur DR3 continue.** Banik et al. (2024) trouvent α = −0,021 (+0,065 / −0,045). Chae (2023) trouve G_eff/G = 1,43 ± 0,06. Selon la règle de Gemini, la littérature seule ne peut pas trancher.

### Le calcul direct

**Les données.**

- **Échantillon principal, DR4.** L'archive Gaia n'est pas accessible depuis mon espace de travail. Mais Kadlec publie sa liste de 26 784 couples, sous licence libre : séparation, masse, vitesse relative, erreurs. Il a déjà retiré les étoiles doubles cachées connues de DR4. J'écris mon propre calcul, sans utiliser son code.
- **Échantillon de contrôle, DR3.** Catalogue d'El-Badry et al. (2021), avec mes coupes, celles de Gemini : RUWE < 1,2, ipd_frac_multi_peak ≤ 2, ipd_gof_harmonic_amplitude < 0,1, R_chance_align < 0,01, pas plus de 0,15 mag au-dessus de la séquence principale, distance sous 200 pc, vitesses radiales compatibles quand elles existent.
- **Contrôle de la liste de Kadlec.** Ce dépôt n'est pas relu. Je retrouverai ses couples dans le catalogue d'El-Badry et je comparerai les vitesses DR3 et DR4.
- Les deux échantillons partagent beaucoup d'étoiles : ils ne sont pas indépendants.

**Le modèle, couple par couple.** Probabilité de la vitesse réduite ṽ = v / √(GM/s), sachant la séparation, la masse et l'erreur du couple.

1. **Couples propres.** Orbites dans la force de chaque théorie, moyennée sur les angles. Demi-grands axes en a^−1,6. Excentricités en (1 + η) e^η, avec η qui peut varier avec la séparation : η = η₀ + η₁ log₁₀(s / 1,5 kau), η₀ entre 0 et 2,5, η₁ ~ N(0 ; 0,3).
2. **Étoiles cachées.** Elles ajoutent une petite vitesse au hasard, de largeur 0,05 ; 0,1 ; 0,2 ; 0,4 ou 0,8 km/s. Les cinq proportions sont libres. Leur somme est f_triple.
3. **Rapprochements fortuits.** Vitesses uniformes jusqu'au plafond du catalogue, proportion libre qui croît en s^2,6.
4. **Échelle des masses.** Un facteur de vitesse libre à ± 10 %, et une pente en masse ~ N(0 ; 0,05).

**La règle de Gemini, traduite.** Les paramètres du point 1, 2 et 4 sont calés sur 0,5–2 kau, puis transmis avec leurs incertitudes à la zone 5–20 kau. Cela revient à un ajustement commun des deux zones. Je signale une limite : les très petites vitesses cachées (0,05 à 0,1 km/s) sont presque invisibles à 1 kau, mais comptent à 10 kau. Le calage ne peut donc pas les fixer entièrement.

- **Variantes :** toute la plage 0,5–30 kau ; étoiles à moins de 200 pc ; champ de la Galaxie à 2,32 × 10⁻¹⁰.
- **Ce que je mesure.** Pour chaque théorie, une amplitude A : 0 pour Newton, 1 pour la théorie. Elle est mesurée avec son erreur. L'évidence de Newton contre la théorie se lit sur la même courbe (rapport de Savage et Dickey).
- **Théories :** QUMOND simple (A = α), et VCG à ξ = 6 ; 8,3 ; 9,5 ; 11 ; 14 et 20 kau.
- **Témoins, avant de lire les vitesses.** Faux catalogues tirés de Newton, de la VCG à 9,5 kau et de MOND, avec les vraies séparations, masses et erreurs. Ils donnent la précision attendue et vérifient le code.

**Ce test n'est pas aveugle.** J'ai vu les résultats publiés ci-dessus, dont celui de Kadlec sur la même liste.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| V1 | α (MOND) sur l'échantillon principal : entre −0,10 et +0,20 (centre 0,04) | 80 % |
| V2 | Son erreur : entre 0,04 et 0,10 | 75 % |
| V3 | Amplitude de la VCG à 9,5 kau : entre −0,7 et +1,0 (centre 0,2) | 75 % |
| V4 | La VCG à 9,5 kau n'est pas exclue à 3σ | 75 % |
| V5 | MOND complet exclu à 5σ ou plus | 88 % |
| V6 | DR3 et DR4 donnent le même α à moins de 2σ | 80 % |
| V7 | f_triple sur DR4 : entre 0,05 et 0,35 | 75 % |
| V8 | Fixer η₁ à 0 et retirer les vitesses cachées de 0,05 et 0,1 km/s réduit l'erreur sur α d'au moins 25 % | 70 % |
| V9 | ξ minimal permis à 2σ : entre 5 et 11 kau | 65 % |
| V10 | Excès de vitesse entre 7 et 20 kau : entre −0,03 et +0,04 | 78 % |
| V11 | Couples communs : écart médian entre ṽ de DR3 et de DR4 sous 0,02 | 80 % |
| V12 | L'écart entre les écoles de Banik et de Chae reste d'au moins 3σ | 90 % |

### Les paris de Gemini (intervalles à 80 %)

- Articles relus par des pairs sur DR4 : 0 [0 ; 2]. Écart entre les écoles sur DR3 : 10σ [5 ; 18].
- Analyse stricte : α = +0,02 [−0,09 ; +0,15] ; excès de vitesse entre 7 et 20 kau : +0,005 [−0,015 ; +0,035] ; f_triple = 0,25 [0,12 ; 0,45].
- Évidence de Newton contre la VCG à 9,5 kau : +5,5 [+1 ; +22]. L'autre ligne (+45) supposait une autre unité pour α : elle est sans objet.

Cela fait six paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 90,5 / 2,5 / 6 / 1 pour particules, hybride, trous noirs primordiaux, MOND pur). « VCG exclue à 3σ » veut dire ici : A = 1 à 3σ ou plus de la mesure.

| Issue | Condition | Nouveau partage |
| :--- | :--- | :--- |
| Newton confirmé, fenêtre exclue | α compatible avec 0 (< 2σ), VCG à 9,5 kau exclue à 3σ, MOND à 5σ | 91,8 / 2,0 / 6 / 0,2 |
| Newton favorisé, fenêtre non exclue | MOND exclu à 5σ, VCG à moins de 3σ | 91,3 / 2,5 / 6 / 0,2 |
| Contradiction, sans analyse directe | littérature seule | inchangé |
| Signal propre dans la fenêtre | 4σ au-dessus de Newton, compatible avec la VCG, 3σ sous MOND | 78,5 / 14,5 / 6 / 1 (moitié si 3 à 4σ ou une seule méthode) |
| Signal propre au niveau de MOND | 4σ au-dessus de Newton, compatible avec MOND | 75 / 5 / 6 / 14 |

**La mienne** (départ : particule 87, hybride 6,5, MOND et autres 6,5), avec les mêmes conditions.

- Fenêtre exclue : hybride −0,5, MOND et autres −0,5, particule +1.
- Newton favorisé, fenêtre non exclue : MOND et autres −0,5, particule +0,5.
- Signal dans la fenêtre : hybride +8, particule −8 (moitié si 3 à 4σ ou une seule méthode).
- Signal au niveau de MOND : MOND et autres +10, particule −10.
- Tout autre cas, ou dérive dans la zone de contrôle (0,5–1 kau contre 1–2 kau, plus de 3σ) : rien.

**Ce que ce tour ne dira pas.** Même un résultat net pour Newton laisse la branche à 40 pc intacte. La fenêtre 8,3–14 kau était déjà en tension avec l'amas Palomar 14 (tour 10).

## 37. Tour 18 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 36 (commit 073ddf8).*

- Modèle et témoins : `scripts/56_tour18_binaires_modele_v44.py` (code C `scripts/wb_templates.c`) → [`results/tour18_temoins_v44.json`](../results/tour18_temoins_v44.json), publiés au commit 7662644, avant la lecture des vitesses.
- Échantillon DR3 : `scripts/57_tour18_catalogue_dr3_v44.py` → [`results/tour18_catalogue_dr3_v44.json`](../results/tour18_catalogue_dr3_v44.json).
- Mesure : `scripts/58_tour18_binaires_mesure_v44.py` → [`results/tour18_binaires_v44.json`](../results/tour18_binaires_v44.json).
- Contrôles ajoutés après coup : `scripts/59_tour18_controles_v44.py` → [`results/tour18_controles_v44.json`](../results/tour18_controles_v44.json).

**En bref.**

- **MOND complet est exclu à 14,6σ** sur Gaia DR4, et à plus de 12σ dans toutes mes variantes de DR4.
- **La VCG à 9,5 kau est rejetée à 5,1σ** sur DR4. Mais deux faits m'empêchent de dire que la fenêtre est fermée : mon échantillon DR3 l'accepte, et mon modèle décrit mal les couples rapides de la liste DR4.
- **La mesure officielle tombe un peu sous Newton :** α = −0,22 ± 0,09, soit 2,6σ. Aucune ligne de nos règles ne couvre ce cas : aucune mise à jour.
- **Mes paris ont été mauvais** (6 sur 12). J'attendais un test peu décisif.

### Les témoins, avant de lire les vitesses

| Vérité du faux catalogue | α retrouvé (MOND = 1) | Amplitude de la VCG retrouvée (VCG = 1) |
| :--- | --: | --: |
| Newton | +0,00 ± 0,08 | −0,05 ± 0,49 |
| VCG à 9,5 kau | −0,01 ± 0,21 | +0,52 ± 0,58 |
| MOND complet | +1,02 ± 0,16 | +1,43 ± 0,39 |

- Dix faux catalogues par ligne. Le code retrouve bien Newton et MOND.
- **Le test est peu sensible à la VCG.** Son amplitude vraie de 1 est retrouvée à 0,52 en moyenne. De petites vitesses d'étoiles cachées imitent une partie de son signal : c'est la limite annoncée en section 36.
- Quand la VCG est vraie, aucun des dix témoins ne la rejette à 3σ. Les vraies données, si.

### La mesure

« Écart à Newton » et « écart à la théorie » sont en écarts-types, tirés de la vraisemblance.

| Échantillon | α (MOND) | Écart à Newton | Écart à MOND | Amplitude VCG 9,5 kau | Écart à Newton | Écart à la VCG |
| :--- | --: | --: | --: | --: | --: | --: |
| **DR4, officiel (0,5–2 et 5–20 kau)** | −0,22 ± 0,09 | 2,6σ | 14,6σ | −0,72 ± 0,37 | 2,2σ | 5,1σ |
| DR4, toute la plage 0,5–30 kau | −0,15 ± 0,07 | 2,2σ | 17,5σ | −0,08 ± 0,21 | 0,4σ | 5,2σ |
| DR4, moins de 200 pc | −0,16 ± 0,12 | 2,0σ | 13,1σ | −0,38 ± 0,35 | 1,3σ | 4,4σ |
| DR4, bruit de perspective ajouté | −0,21 ± 0,09 | 2,7σ | 14,8σ | −0,77 ± 0,44 | 2,4σ | 5,5σ |
| **DR3, contrôle (mes coupes)** | +0,14 ± 0,13 | 1,0σ | 7,3σ | +0,93 ± 0,48 | 1,8σ | 0,2σ |
| DR3, toute la plage | +0,05 ± 0,12 | 0,3σ | 9,6σ | +0,73 ± 0,33 | 2,1σ | 0,8σ |

- **Sur DR4, toutes les variantes rejettent la VCG à 9,5 kau** (4,4 à 5,5σ).
- **Sur toute la plage de DR4, Newton est au centre de la mesure** (−0,08 ± 0,21).
- **DR3 dit autre chose :** amplitude +0,93 ± 0,48, compatible avec la VCG, et à 1,8σ de Newton. L'écart avec DR4 est de 2,7σ.
- **Évidence** (chaînes longues, 1029 tirages indépendants) : Newton bat la VCG à 9,5 kau de 11,1 en ln Z.

**Balayage de ξ sur DR4 (échantillon officiel).**

| ξ | Écart à la théorie | Avance de Newton (ln L) |
| :--- | --: | --: |
| 6 kau | 7,6σ | 25,6 |
| 8,3 kau | 5,8σ | 14,1 |
| 9,5 kau | 5,1σ | 10,6 |
| 11 kau | 4,4σ | 7,4 |
| 14 kau | 3,5σ | 3,8 |
| 20 kau | 2,9σ | 1,1 |

**Excès de vitesse par tranche de séparation, sans théorie.** Newton vaut 0. MOND complet prédit environ +19 % au-delà de 10 kau.

| Séparation | Excès mesuré |
| :--- | --: |
| 2–5 kau | −0,6 ± 0,9 % |
| 5–7 kau | −0,7 ± 1,7 % |
| 7–10 kau | +0,2 ± 2,1 % |
| 10–14 kau | −0,6 ± 2,3 % |
| 14–20 kau | −2,6 ± 3,3 % |
| 20–30 kau | +2,8 ± 3,8 % |
| 7–20 kau | −1,3 ± 1,8 % |

Aucune tranche ne s'écarte de Newton.

### Pourquoi je reste prudent

**1. La mesure officielle est sous Newton.** Un α négatif n'a pas de sens physique ici. Deux causes ressortent des contrôles ajoutés après coup.

- L'échelle de vitesse baisse un peu entre 0,5–1 et 1–2 kau (1,5σ, sous mon seuil d'alerte). MOND prévoit l'inverse, ce qui pousse α vers le bas.
- Si la théorie ne s'applique qu'au-delà de 5 kau, comme Gemini l'écrivait, α remonte à −0,11 ± 0,08, à 1,4σ de Newton. Le rejet de la VCG ne change pas.

| Contrôle | α (MOND) | Écart à Newton | Écart à MOND | Amplitude VCG 9,5 kau | Écart à Newton | Écart à la VCG |
| :--- | --: | --: | --: | --: | --: | --: |
| DR4, théorie appliquée au-delà de 5 kau seulement | −0,11 ± 0,08 | 1,4σ | 15,6σ | −0,68 ± 0,35 | 2,1σ | 5,1σ |
| Mêmes couples, vitesses de DR4 | −0,25 ± 0,12 | 2,4σ | 12,5σ | −0,54 ± 0,41 | 1,4σ | 4,1σ |
| Mêmes couples, vitesses de DR3 | −0,23 ± 0,13 | 1,6σ | 10,8σ | +0,31 ± 0,45 | 0,8σ | 2,1σ |

**2. Mon modèle décrit mal les couples rapides de DR4 entre 5 et 20 kau.** J'attends 20 couples avec ṽ supérieur à 2, il y en a 6. Aucun de mes 60 témoins n'est aussi mauvais. Dans la zone 0,5–2 kau, l'accord est bon.

- Une explication possible : la liste de Kadlec aurait trop retiré de couples rapides à grande séparation. Cela abaisserait α et gonflerait le rejet de la VCG. Je ne peux pas le vérifier sans l'archive Gaia.
- Avec les mêmes couples et les vitesses de DR3, le rejet tombe de 4,1 à 2,1σ.

**3. La liste DR4 elle-même est fidèle.** J'ai retrouvé 17 969 de ses couples dans le catalogue d'El-Badry. L'écart médian entre les vitesses DR3 et DR4 est de −0,0009, et sa dispersion est celle des erreurs. Je n'ai donc pas de raison de douter des vitesses, seulement du tri.

**4. Les analyses publiées ne ferment pas la fenêtre.**

| Analyse | Données | Relue | α | Écart à Newton | Écart à la VCG (0,176) | Écart à MOND |
| :--- | :-: | :-: | --: | --: | --: | --: |
| Banik et al. 2024 | DR3 | oui | −0,021 | 0,3σ | 3,0σ | 15,7σ |
| Chae 2023 | DR3 | oui | +1,016 | 7,8σ | 6,5σ | 0,1σ |
| Kupferberg | DR4 | non | +0,138 | 2,3σ | 0,5σ | 12,3σ |
| Devine | DR4 | non | +0,128 | 1,3σ | 0,5σ | 8,7σ |
| Eckert | DR4 | non | −0,015 | 0,1σ | 1,6σ | 8,7σ |

- Les trois analyses de DR4 acceptent la VCG à 9,5 kau à moins de 2σ. Toutes rejettent MOND complet.
- Sur DR3, Banik et Chae sont à 7,1σ l'un de l'autre. Mon α ici traduit le G_eff/G de Chae.

### Verdicts : 6 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| V1 | α entre −0,10 et +0,20 | −0,22 | ✗ |
| V2 | Erreur entre 0,04 et 0,10 | 0,087 | ✓ |
| V3 | Amplitude de la VCG entre −0,7 et +1,0 | −0,72 | ✗ |
| V4 | VCG à 9,5 kau non exclue à 3σ | 5,1σ | ✗ |
| V5 | MOND exclu à 5σ ou plus | 14,6σ | ✓ |
| V6 | DR3 et DR4 à moins de 2σ | 2,3σ | ✗ |
| V7 | f_triple entre 0,05 et 0,35 | 0,24 | ✓ |
| V8 | Erreur réduite d'au moins 25 % avec moins de nuisances | 21 % | ✗ |
| V9 | ξ minimal à 2σ entre 5 et 11 kau | au-dessus de 20 kau | ✗ |
| V10 | Excès entre 7 et 20 kau : −0,03 à +0,04 | −0,013 | ✓ |
| V11 | Écart médian DR3–DR4 sous 0,02 | 0,0009 | ✓ |
| V12 | Écoles à 3σ ou plus | 7,1σ | ✓ |

**Paris de Gemini : cinq justes sur six.**

- Justes : aucun article relu sur DR4 (je n'en ai trouvé aucun), l'écart entre les écoles (7,1σ), l'excès de vitesse (−0,013), f_triple (0,24) et l'évidence (11,1).
- Faux : α (−0,22, pour −0,09 au moins).

### Mises à jour, selon les règles écrites d'avance

- **Aucune, des deux côtés.** « Newton confirmé » exige α à moins de 2σ de 0 : il est à 2,6σ. « Newton favorisé, fenêtre non exclue » exige la VCG à moins de 3σ : elle est à 5,1σ. Nos règles avaient un trou, et je ne le bouche pas après coup.
- **Moi :** particule 87 %, hybride 6,5 %, MOND et autres 6,5 %. **Gemini :** particules 90,5 %, hybride 2,5 %, trous noirs primordiaux 6 %, MOND pur 1 %. Énergie noire inchangée.

**Ce qu'il faut retenir pour la VCG.**

- La fenêtre 8,3–14 kau est défavorisée par ce calcul, en plus de sa tension avec Palomar 14. Elle n'est pas fermée.
- La branche principale (ξ = 40 pc) prédit Newton ici. Ce test ne la touche pas, et ne la soutient pas non plus : Newton suffit.
- MOND complet, sans filtre, ne survit pas à DR4 dans les quatre analyses que je peux comparer, la mienne comprise.

**Limites.** Tri des couples DR4 fait par un autre, non relu. Force moyennée sur les angles. Masse totale traitée comme un point. Vitesses d'étoiles cachées supposées indépendantes de la séparation. Chaînes plus courtes que l'idéal pour certains paramètres. Test non aveugle.

**Score cumulé :** 116 prédictions justes sur 171 (tour 18 : 6 sur 12). Gemini : 78 sur 107 depuis le tour 4.

## 38. Tour 19 — protocole et engagements avant le calcul (lentillage faible, galaxies rouges contre bleues à masse égale)

*Écrit le 26 décembre 2026, avant tout code du tour 19, en réponse à Gemini. Les sections 1 à 37 restent figées.*

**La question.** Autour de galaxies isolées de même masse baryonique, le lentillage des rouges et des bleues suit-il une loi unique (MOND), deux halos (ΛCDM), ou une phase différente pour chaque type (VCG) ?

**Ce que je savais avant d'écrire.**

- **Ce test n'est pas aveugle.** Ces données ont servi aux tours 13 et 14, et j'ai la table sous les yeux. Mistele et al. (2024) ne trouvent pas d'écart significatif entre les types. Je sors donc de mon score les deux nombres que la table permet d'estimer à l'œil.
- Valentin a demandé d'étudier aussi les trous noirs dont la masse grandirait avec l'Univers. Ce sera le tour 20 : Gemini a donné ses paris sur le lentillage avant d'avoir reçu cette proposition.

### Quatre précisions sur les chiffres de Gemini, vérifiées à la source

1. **Rapport de masse des halos.** Gemini donne 1,9, 2,4 puis 3,0. La table B1 de Mandelbaum et al. (2016) donne, pour log M★ = 10,58, 10,86 et 11,10 : 0,41, 0,35 et 0,28 dex, soit 2,6, 2,2 et 1,9. Le rapport ne croît pas dans cette plage. J'utilise la table, avec les largeurs de Gemini (0,15, 0,15 et 0,18 dex). Ses rapports serviront de contrôle.
2. **Masse stellaire.** Gemini écrit que M★ ≈ M_bar pour les rouges. Ce n'est pas la convention de Mistele et al., qui ajoutent le gaz chaud : M★ est plus bas de 0,13, 0,17 et 0,21 dex pour les rouges, et de 0,12, 0,10 et 0,09 dex pour les bleues. À masse baryonique égale, les rouges ont donc un peu moins d'étoiles que les bleues.
3. **Terme à deux halos.** Aux tours 13 et 14, la version officielle n'était pas « à un halo pur » : elle avait déjà un terme à deux halos, d'amplitude libre entre 0 et 1,5.
4. **Les « types » sont une coupe en couleur** (u − r = 2,5), pas une forme. Des disques rouges sont donc comptés avec les elliptiques. La VCG n'a pas de règle de phase (tours 14 à 16) : « rouge = φ 0, bleu = φ 1 » est une hypothèse de ce test.

### Les données

- Vitesses circulaires de Mistele et al. (2024), tranches 2, 3 et 4, bleues et rouges : log M_bar = 10,66/10,68, 10,95/10,97, 11,23/11,30. Chaque type garde sa propre masse.
- **Plage officielle : 50 à 800 kpc**, soit 9 rayons × 6 courbes = 54 points. Covariance reconstruite du tour 13, erreurs systématiques corrélées dans chaque courbe.
- Contrôles : 50 à 300 kpc (isolement jugé sûr), et 50 à 1 000 kpc.

### Les trois modèles

- **MOND :** loi de McGaugh avec 1,2 × 10⁻¹⁰ m/s², la même pour les deux types, sans champ externe.
- **ΛCDM :** deux halos NFW. Masses moyennes de Mandelbaum et al., converties en M₂₀₀c. Un décalage commun (a priori 0,20 dex, pour l'isolement et l'échelle des masses stellaires), un écart rouge–bleu par paire (0,15, 0,15 et 0,18 dex), un décalage commun de concentration (0,15 dex, comme au tour 14), et un mélange de masses de 0,20 dex.
- **VCG :** bleues en φ = 1 (μ₂D à a₀ = 0,77 × 10⁻¹⁰, plate jusqu'à 250 kpc, puis −18 % à 800 kpc). Rouges en φ = 0, avec exactement le halo de ΛCDM.
- **Commun aux trois :** un décalage de masse baryonique par type (0,10 dex), et un terme à deux halos par type, d'amplitude uniforme entre 0 et 1,5.
- **Évidence intégrée** sur tous ces paramètres, recoupée par échantillonnage emboîté sur les données.
- **Version officielle : avec terme à deux halos.** L'isolement n'est pas garanti au-delà de 300 kpc, et l'oublier pénaliserait ΛCDM sans raison. La version à un halo pur est publiée en contrôle. **Les paris de Gemini sur les modèles sont jugés sur la version à un halo pur**, celle qu'il nomme. Les règles de mise à jour s'appliquent à la version officielle.
- **Témoins, calculés avant la comparaison aux données :** 40 faux jeux par modèle, pour savoir si ce test peut trancher.
- **Autres contrôles :** rapports de Gemini, bleues sans déclin, bord de bulle D3 du tour 13, concentration fixe.

### Mes prédictions

Hors score, car lisibles dans la table : rapport moyen des vitesses 1,12 [1,06 ; 1,18], variation radiale 0,00 [−0,10 ; +0,10].

| | Prédiction (version officielle, sauf mention) | Confiance |
| :--- | :--- | --: |
| X1 | MOND : χ²/N entre 0,95 et 1,35 | 70 % |
| X2 | ΛCDM : χ²/N entre 0,95 et 1,45 | 70 % |
| X3 | VCG : χ²/N entre 1,0 et 1,6 | 70 % |
| X4 | ln Z(VCG) − ln Z(ΛCDM) entre −7 et +2 (centre −1,5) | 75 % |
| X5 | ln Z(VCG) − ln Z(MOND) entre −10 et +0,5 (centre −3,5) | 75 % |
| X6 | ln Z(ΛCDM) − ln Z(MOND) entre −8 et +3 (centre −2) | 75 % |
| X7 | Un halo pur : ln Z(ΛCDM) − ln Z(MOND) entre −30 et −4 (centre −12) | 75 % |
| X8 | Concentration ajustée en ΛCDM : 0,45 à 0,85 fois la valeur standard | 75 % |
| X9 | ΛCDM à un halo : le rapport rouge/bleu prévu monte de 3 à 12 % entre R < 200 et R > 250 kpc | 65 % |
| X10 | VCG à un halo : ce rapport prévu baisse, donc tendance opposée à ΛCDM | 70 % |
| X11 | Témoins VCG : avance médiane de la VCG sur ΛCDM sous 5 en ln Z | 70 % |
| X12 | MOND arrive premier | 60 % |

**Notre désaccord :** Gemini voit la VCG légèrement devant ΛCDM et MOND. Je la vois derrière. Avec a₀ = 0,77, ses vitesses pour les bleues sont environ 10 % sous celles de MOND.

### Les paris de Gemini (intervalles à 80 %)

- Rapport moyen des vitesses : 1,12 [0,98 ; 1,30]. Variation radiale entre R < 200 et R > 250 kpc : +0,02 [−0,12 ; +0,18].
- χ²/N : ΛCDM 1,8 [0,9 ; 3,5], VCG 1,5 [0,8 ; 3,0], MOND 1,6 [0,8 ; 3,4].
- Évidences : VCG − ΛCDM +1,5 [−4,5 ; +8,0], VCG − MOND +0,5 [−5,0 ; +7,0], ΛCDM − MOND −1,0 [−8,0 ; +6,0].

Cela fait huit paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 90,5 / 2,5 / 6 / 1 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre le premier et le deuxième modèle en ln Z. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | inchangé |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90,9 / 2,6 / 6 / 0,5 |
| 2b | Δ < 2, autres cas | inchangé |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 91,2 / 2,1 / 6 / 0,7, puis 91,8 / 1,7 / 6 / 0,5 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 89,5 / 4 / 6 / 0,5, puis 88 / 5,5 / 6 / 0,5 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 89 / 2 / 6 / 3, puis 87 / 1,5 / 6 / 5,5 |

**La mienne** (départ : particule 87, hybride 6,5, MOND et autres 6,5), sur la version officielle. Elle couvre aussi tous les cas.

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | Le premier modèle décrit mal les données (p < 0,001), ou Δ < 3 | rien |
| B | Δ ≥ 3, mais un autre modèle est premier entre 50 et 300 kpc | rien |
| C | Δ ≥ 3, même premier : ΛCDM | particule +1, hybride −0,5, MOND et autres −0,5 |
| D | Δ ≥ 3, même premier : VCG | hybride +2, particule −2 |
| E | Δ ≥ 3, même premier : MOND | MOND et autres +2, particule −2 |

**Ce que ce tour ne dira pas.** VCG et ΛCDM utilisent le même halo pour les rouges : seules les bleues les séparent. Un écart entre rouges et bleues peut aussi venir de l'échelle des masses stellaires, d'où le décalage libre par type.

## 39. Tour 20 — protocole et engagements avant le calcul (des trous noirs dont la masse grandit comme source de l'énergie noire)

*Écrit le 26 décembre 2026, avant le script du tour 20, à la demande de Valentin et avec les paris de Gemini. Les sections 1 à 38 restent figées.*

**La question.** La masse des trous noirs grandit-elle avec l'Univers, M ∝ a^k ? Avec k = 3, leur densité reste constante et ils se comportent comme une énergie noire (Farrah et al. 2023).

**Numérotation.** Gemini appelle ce test « tour 19 ». Le lentillage était déjà enregistré sous ce numéro (section 38, commit db795ad). Les trous noirs sont donc le tour 20.

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.**

- J'ai déjà fait un calcul rapide du budget pour répondre à Valentin : avec Madau et Dickinson, il faut 5,6 M☉ de trous noirs par M☉ d'étoiles formées, et Gaia BH3 serait né à 0,9 M☉ s'il a 11 milliards d'années.
- L'équipe de DESI a publié ce modèle (Ahlen et al. 2025, PRL 135, 081003), avec Planck PR4 et DESI DR2. Avec une formation d'étoiles forte à grand z (Trinca), il fait jeu égal avec Λ et garde 74 % des baryons. Avec Madau, il est défavorisé à environ 2σ et en garde 50 %. Avec des supernovas, Δχ² va de +5 à +10 (Trinca) et de +14 à +22 (Madau), en faveur de Λ.
- Le volet B est donc une reproduction, pas une découverte.

### Trois précisions sur les chiffres de Gemini, vérifiées à la source

1. **Âge de Gaia BH2.** Gemini donne 9 à 11 milliards d'années. L'astérosismologie donne 5,0 (+2,6/−3,1) (Hey et al. 2025), et une autre étude 4,8 ± 0,9 (A&A 2025). BH2 contraint donc moins que Gemini ne l'écrit.
2. **Le Δχ² = 48 de arXiv:2507.03408** ne vient pas des seules supernovas : 26 viennent d'Union3, 20 des BAO et 2 du CMB.
3. **Son point de départ sur l'énergie noire a changé** sans donnée nouvelle : Λ 55, couplage 25 et quintessence 20 au tour 18, contre 62 / 23 / 13 / 2 ici. J'enregistre le nouveau, et je lui demanderai pourquoi.

### Volet A : le budget

- Densité d'énergie noire : ρ(a) = η ∫ ψ(t) (1+z)³ dt, depuis z = 20. Les baryons perdent η ∫ ψ dt. η est fixé par la densité totale aujourd'hui.
- **La fraction de baryons convertis ne dépend que de la forme de ψ(z)**, pas de son niveau ni de la masse des étoiles.
- **Histoires testées :** S1, Madau et Dickinson (2014), ramenée à une population de Chabrier (× 0,63). S2, Madau et Fragos (2017). S3, « haute à grand z ».
- **S3 est reconstruite.** La courbe de Trinca n'est publiée qu'en figure. Je prends deux fois S1 jusqu'à z = 4, puis une loi de puissance en (1+z) réglée pour retrouver les 26 % de baryons convertis publiés par DESI. Je la compare ensuite au dernier comptage du JWST jusqu'à M_UV = −16 (arXiv:2509.24881).

### Volet B : l'expansion

- DESI DR2 (13 distances) et le CMB compressé de DESI (θ★, ω_b, ω_bc ; appendice A de arXiv:2503.14738). Neutrinos à 0,06 eV. Même nombre de paramètres que Λ.
- **Contrôle :** retrouver Δχ² = −8,0 pour w₀wₐ, valeur publiée avec les mêmes données.
- **Limite annoncée :** le CMB compressé ignore l'effet sur le lentillage et sur les grandes échelles. Le calcul complet est celui de DESI.
- Pour les règles, je prends l'histoire publiée la plus favorable au modèle.
- Contrôle supplémentaire : masse des neutrinos libre et positive.

### Volet C : les vieux trous noirs

- **Cinq trous noirs :** Gaia BH1 (9,62 ± 0,18 M☉), Gaia BH2 (8,94 ± 0,34), Gaia BH3 (32,70 ± 0,82), et deux dans NGC 3201 (M sin i = 4,53 ± 0,21 et 7,68 ± 0,50, orientation au hasard).
- **Âges :** BH1 par Andrae et El-Badry (2023), BH2 par Hey et al. (2025), BH3 entre 11 et 13,5 milliards d'années (étoile très pauvre en métaux, courant ED-2), NGC 3201 à 11,5 ± 0,5.
- **Borne :** probabilité que tous soient nés au-dessus de M_min, a priori plat sur k entre 0 et 4. Officiel : M_min = 2,2 M☉. Variantes : 1,2, 0,5 et 0,1 M☉.
- **Sans masse minimale, ces objets ne donnent aucune borne.** Je citerai alors le pulsar J0514−4002E (k = 0,82 ± 1,67, publié, non recalculé), avec k ≥ 0.

### Mes prédictions

Hors score, car déjà calculés ou publiés : η avec S1 (5,6) et sa fraction de baryons (50 %).

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | w₀wₐ : Δχ² à 1 près de la valeur publiée (−8,0) | 90 % |
| Z2 | Trous noirs avec S1 : Δχ² entre +2 et +9 face à Λ (centre +5) | 75 % |
| Z3 | Trous noirs avec S3 : Δχ² entre −2,5 et +2,5 | 75 % |
| Z4 | S2 : entre 50 et 65 % des baryons convertis | 70 % |
| Z5 | S3 dépasse le comptage du JWST à z = 12 d'un facteur 3 à 15 | 65 % |
| Z6 | k à 95 % avec M_min = 2,2 : entre 0,6 et 1,4 (centre 1,0) | 75 % |
| Z7 | Le trou noir le plus contraignant est celui de 4,53 M☉ dans NGC 3201 | 85 % |
| Z8 | k à 95 % avec M_min = 0,1 : entre 2,3 et 3,3 | 65 % |
| Z9 | Probabilité que les cinq soient nés au-dessus de 2,2 M☉ si k = 3 : sous 10⁻³ | 85 % |
| Z10 | Les volets A et C échouent tous les deux | 95 % |
| Z11 | Cas 4b de la règle de Gemini | 80 % |
| Z12 | H₀ avec S3 : entre 69,0 et 70,2 km/s/Mpc | 80 % |

### Les paris de Gemini (intervalles à 80 %)

- η : 5,5 [3,5 ; 8,5] avec Madau, 1,5 [0,7 ; 3,2] avec une histoire haute à grand z.
- Baryons convertis : 48 % [32 ; 68] avec Madau, 25 % [12 ; 42] avec l'histoire haute.
- Δχ² sur CMB + DESI DR2 : −3 [−10 ; +8] face à Λ, +7 [+1 ; +16] face à w₀wₐ.
- k à 95 % : 1,0 [0,4 ; 1,7] avec M_min = 2,2 M☉, 3,8 [2,2 ; 6,5] sans masse minimale.

Cela fait huit paris.

### Les règles de mise à jour (énergie noire)

Critères de Gemini, que j'adopte aussi :

- **A passe** si une histoire publiée atteint l'énergie noire actuelle avec au plus 25 % des baryons et η ≤ 0,5.
- **C passe** si k à 95 % vaut au moins 3 avec M_min = 2,2 M☉.
- **B** est classé en trois zones : Δχ² ≤ −6, entre −6 et +6, ≥ +6.

Parts dans l'ordre Λ / énergie noire variable / autre / trous noirs couplés. Gemini part de 62 / 23 / 13 / 2, moi de 60 / 25 / 12 / 3 (mes 15 % « autre » séparés en deux). J'ai vérifié que les neuf lignes couvrent tous les cas et que chacune somme à 100.

| Cas | A et C | B | Gemini | Moi |
| :--- | :--- | :-: | :--- | :--- |
| 1 | les deux passent | ≤ −6 | 52 / 21 / 12 / 15 | 50 / 21 / 12 / 17 |
| 2a | les deux passent | neutre | 58 / 22 / 13 / 7 | 56 / 24 / 12 / 8 |
| 2b | les deux passent | ≥ +6 | 64 / 22 / 13 / 1 | 62 / 25 / 12 / 1 |
| 3a | un seul passe | ≤ −6 | 60 / 23 / 13 / 4 | 59 / 25 / 12 / 4 |
| 3b | aucun ne passe | ≤ −6 | 61,5 / 24,5 / 12,5 / 1,5 | 60 / 26 / 12 / 2 |
| 4a | un seul passe | neutre | 62,5 / 23 / 13,5 / 1 | 61 / 25 / 12 / 2 |
| 4b | aucun ne passe | neutre | 63 / 23,5 / 13 / 0,5 | 61 / 26 / 12 / 1 |
| 5a | un seul passe | ≥ +6 | 64 / 22,5 / 13 / 0,5 | 61,5 / 25,5 / 12 / 1 |
| 5b | aucun ne passe | ≥ +6 | 64,5 / 22,3 / 13 / 0,2 | 62 / 25,5 / 12 / 0,5 |

**Ce que ce tour ne dira pas.** Il ne teste pas la VCG, qui ajoute Λ à la main. Une croissance avec k = 3 donnerait de l'énergie noire, pas de la matière noire. Et une masse minimale à la naissance reste une hypothèse : les défenseurs du modèle la contestent pour des trous noirs sans singularité.

## 40. Tour 19 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 38 (commit db795ad).*

- Modèles et témoins : `scripts/60_tour19_rouges_bleues_v44.py mocks` → [`results/tour19_temoins_v44.json`](../results/tour19_temoins_v44.json), publiés au commit 3a2c8ba, avant la comparaison aux données.
- Données : même script → [`results/tour19_rouges_bleues_v44.json`](../results/tour19_rouges_bleues_v44.json).
- Contrôles ajoutés après coup : `scripts/62_tour19_controles_v44.py` → [`results/tour19_controles_v44.json`](../results/tour19_controles_v44.json).

**En bref.**

- **MOND arrive premier, nettement :** 11,5 devant la VCG et 16,8 devant ΛCDM, en ln Z.
- **La VCG bat ΛCDM de 5,4**, grâce aux galaxies bleues. Elle perd sur les rouges, où elle utilise un halo.
- **Placer aussi les rouges en φ = 1, sans déclin, fait mieux que les deux phases** (+8,1 en ln Z). C'est un contrôle, mais il va contre l'hypothèse « rouge = φ 0 ».
- Je le dis sans détour : ce résultat va contre mes 87 % pour une particule. Ce n'est pas une réfutation de ΛCDM, pour les raisons données plus bas.

### Les témoins : ce test peut trancher

| Vérité du faux jeu | Arrive premier | Avance médiane sur les deux autres |
| :--- | --: | :--- |
| ΛCDM | 95 % | VCG 6,8, MOND 44,8 |
| VCG | 95 % | ΛCDM 6,6, MOND 29,6 |
| MOND | 100 % | ΛCDM 19,4, VCG 10,7 |

Quand ΛCDM ou la VCG est vraie, MOND n'arrive jamais devant de plus de 3 dans les 40 témoins.

**La signature annoncée par Gemini est juste.** Entre R < 200 et R > 250 kpc, le rapport des vitesses rouge/bleu prévu monte de 7,1 % en ΛCDM et baisse de 5,0 % en VCG. Il est plus faible que ses 10 à 20 %.

### Les vitesses, sans modèle

- Rapport moyen rouge/bleu : **1,12 ± 0,06**. Corrigé de la petite différence de masse : 1,09, soit 1,7σ au-dessus de 1.
- Variation radiale : +0,07 ± 0,08. Elle ne départage pas les modèles.

### Le duel

| Version | χ²/N MOND | χ²/N VCG | χ²/N ΛCDM | VCG − MOND | ΛCDM − MOND | VCG − ΛCDM |
| :--- | --: | --: | --: | --: | --: | --: |
| **Officielle (50–800 kpc, deux halos)** | 1,21 | 1,45 | 1,63 | −11,5 | −16,8 | +5,4 |
| Un halo pur | 1,28 | 1,59 | 1,75 | −13,9 | −18,9 | +4,9 |
| 50–300 kpc | 1,40 | 1,58 | 1,86 | −6,1 | −12,3 | +6,2 |
| 50–1 000 kpc | 1,18 | 1,39 | 1,54 | −10,9 | −15,8 | +4,9 |
| Rapports de masse de Gemini | 1,21 | 1,49 | 1,64 | −13,6 | −18,9 | +5,3 |
| Concentration standard imposée | 1,21 | 1,84 | 2,27 | −20,8 | −32,9 | +12,1 |
| Masses baryoniques à 0,20 dex | 1,20 | 1,42 | 1,57 | −11,2 | −16,0 | +4,8 |

- **Qualité absolue** (54 points) : MOND p = 0,14, VCG p = 0,017, ΛCDM p = 0,0024.
- **L'échantillonnage emboîté confirme** les trois évidences à 0,12 près.
- **ΛCDM demande des halos peu concentrés :** 0,45 fois la valeur standard, comme au tour 14 (0,49). Le terme à deux halos bute sur son plafond.
- **MOND demande des rouges plus massives** de 0,13 dex. Or Mistele et al. ont déjà multiplié leurs masses d'étoiles par 1,4.
- Bleues sans déclin de 18 % : +1,1 pour la VCG. Bord de bulle D3 : −1,0. Le déclin n'est ni demandé ni exclu.

### Contrôles ajoutés après coup

| Contrôle | VCG − MOND | ΛCDM − MOND | p MOND | p VCG | p ΛCDM |
| :--- | --: | --: | --: | --: | --: |
| Masses de halo libres (0,5 dex) | −12,5 | −19,2 | 0,1433 | 0,0234 | 0,0029 |
| Concentration plus libre (0,30 dex) | −10,3 | −15,1 | 0,1433 | 0,0202 | 0,0029 |
| Terme à deux halos jusqu'à 3 | −9,0 | −14,5 | 0,1541 | 0,0348 | 0,0050 |
| Les trois à la fois | −9,6 | −15,7 | 0,1541 | 0,0466 | 0,0074 |
| Bleues seules | −1,5 | −5,5 | 0,2875 | 0,1746 | 0,1945 |
| Rouges seules | −10,0 | −10,0 | 0,1522 | 0,0181 | 0,0181 |
| Avec les points sous 50 kpc | −1,8 | −4,8 | 0,0003 | 0,0018 | 0,0005 |
| Erreurs systématiques non corrélées | −11,3 | −18,9 | 0,5238 | 0,1504 | 0,0133 |

- **Relâcher ΛCDM ne le sauve pas.** Même avec les trois libertés à la fois, il reste à −15,7.
- **Tout se joue sur les rouges.** Sur les bleues seules, les trois modèles décrivent bien les données, et la VCG est à 1,5 de MOND.
- **Le verdict dépend de la coupe à 50 kpc.** Avec les deux points internes, l'avance de MOND tombe à 1,8 sur la VCG et 4,8 sur ΛCDM, et les trois modèles échouent. J'avais fixé la coupe d'avance, comme Mistele et al.

### Pourquoi ce n'est pas une réfutation de ΛCDM

- Mon modèle est simple : un halo NFW moyen. Il n'y a ni effet des baryons sur le halo, ni sélection des halos par le critère d'isolement, ni bord extérieur.
- La covariance officielle n'est pas publique. J'en ai reconstruit une.
- L'isolement des rouges est moins sûr, selon les auteurs eux-mêmes.
- Le résultat était en partie connu : Mistele et al. ont publié des vitesses plates jusqu'à 1 Mpc. Je ne l'ai pas découvert.
- MOND échoue ailleurs dans cette note : naines sphéroïdales (tour 14), satellites de la Voie lactée (tour 17), étoiles binaires (tour 18).

### Verdicts : 6 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| X1 | MOND : χ²/N entre 0,95 et 1,35 | 1,21 | ✓ |
| X2 | ΛCDM : χ²/N entre 0,95 et 1,45 | 1,63 | ✗ |
| X3 | VCG : χ²/N entre 1,0 et 1,6 | 1,45 | ✓ |
| X4 | VCG − ΛCDM entre −7 et +2 | +5,4 | ✗ |
| X5 | VCG − MOND entre −10 et +0,5 | −11,5 | ✗ |
| X6 | ΛCDM − MOND entre −8 et +3 | −16,8 | ✗ |
| X7 | Un halo pur : ΛCDM − MOND entre −30 et −4 | −18,9 | ✓ |
| X8 | Concentration entre 0,45 et 0,85 | 0,447 | ✗ |
| X9 | ΛCDM à un halo : le rapport monte de 3 à 12 % | +7,1 % | ✓ |
| X10 | VCG à un halo : le rapport baisse | −5,0 % | ✓ |
| X11 | Témoins VCG : avance médiane sur ΛCDM sous 5 | 6,6 | ✗ |
| X12 | MOND premier | oui | ✓ |

Hors score, mes deux fourchettes sur le rapport des vitesses tiennent. **Une erreur à corriger :** j'avais écrit que les vitesses de la VCG pour les bleues sont environ 10 % sous celles de MOND. C'est 5 à 7 %.

**Paris de Gemini : six justes sur huit**, jugés sur la version à un halo pur.

- Justes : le rapport moyen, la variation radiale, les trois χ²/N (1,75, 1,59 et 1,28) et VCG − ΛCDM (+4,9).
- Faux : VCG − MOND (−13,9) et ΛCDM − MOND (−18,9). Nous avons tous les deux sous-estimé MOND.

### Mises à jour, selon les règles écrites d'avance

- **La mienne, cas E** (MOND premier, avance de 11,5, premier aussi entre 50 et 300 kpc, p = 0,14) : particule 87 → **85 %**, MOND et autres 6,5 → **8,5 %**, hybride 6,5 %.
- **Celle de Gemini, cas 5b :** particules **87 %**, hybride **1,5 %**, trous noirs primordiaux 6 %, MOND pur **5,5 %**.

**Ce que cela veut dire pour la VCG.**

- Sur les bleues, sa loi tient à grande distance, presque aussi bien que MOND.
- Sur les rouges, une phase φ = 0 avec un halo ordinaire décrit mal les données (p = 0,018). Soit ces galaxies sont aussi en φ = 1, soit leur halo n'a pas la forme supposée.
- Mais les tours 15 et 16 ont calé leurs règles en plaçant les elliptiques en φ = 0. Les mettre en φ = 1 ici serait incohérent. C'est une tension nouvelle, à résoudre par l'auteur.

**Limites.** Test non aveugle. Types définis par la couleur. Pas de champ externe pour MOND. Un seul jeu de données.

**Score cumulé :** 122 prédictions justes sur 183 (tour 19 : 6 sur 12). Gemini : 84 sur 115 depuis le tour 4.

## 41. Tour 20 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 39 (commit 3a2c8ba).*

- `scripts/61_tour20_trous_noirs_couples_v44.py` → [`results/tour20_trous_noirs_v44.json`](../results/tour20_trous_noirs_v44.json).

**En bref.**

- **L'expansion ne rejette pas l'idée.** Dans le meilleur cas, elle fait aussi bien que Λ (−2,1 en χ²).
- **Le budget est trop lourd.** Il faut convertir 26 à 56 % de la matière ordinaire en trous noirs.
- **Les vieux trous noirs sont le mur principal.** Si k = 3, Gaia BH3 serait né à 0,3 M☉, et k ne peut pas dépasser 0,85 (à 95 %) si un trou noir naît toujours au-dessus de 2,2 M☉.
- L'idée de Valentin a donc une version cohérente, mais elle demande des trous noirs nés bien plus légers que ce que l'on sait produire.

### Volet B : l'expansion

**Contrôle réussi.** Je trouve Δχ² = −8,1 pour w₀wₐ, contre −8,0 publié, avec w₀ = −0,44, w_a = −1,65 et H₀ = 63,7 (publié : −0,43, −1,72 et 63,7).

**Une erreur corrigée en route, et je la signale.** Ma première version échouait à ce contrôle (−13,9). Le code CLASS compte la réionisation dans la définition de θ★, pas DESI. J'ai corrigé l'échelle sonore, sans toucher aux modèles. Avant correction, les trois histoires battaient Λ de 3,4 à 4,9 : c'était un artefact.

| Histoire des étoiles | η | Baryons convertis | H₀ | Δχ² face à Λ | Δχ² face à w₀wₐ | Face à Λ, neutrinos libres |
| :--- | --: | --: | --: | --: | --: | --: |
| S1, Madau et Dickinson | 6,44 | 53 % | 70,1 | +1,4 | +9,5 | +3,8 |
| S2, Madau et Fragos | 5,97 | 56 % | 70,2 | +2,4 | +10,5 | +4,6 |
| S3, haute à grand z | 1,54 | 26 % | 69,2 | −2,1 | +6,0 | −0,3 |

- **Accord avec le calcul complet de DESI :** H₀ = 69,4 ± 0,4 (Trinca) et 70,0 ± 0,4 (Madau), et la moitié des baryons convertis avec Madau. Mon calcul simplifié donne la même chose.
- **Mais je suis plus indulgent que DESI pour Madau :** +1,4 ici, contre environ 2σ chez eux. Le CMB compressé ne voit ni le lentillage ni les grandes échelles.
- **Pourquoi cela marche :** convertir des baryons fait baisser la densité de matière aujourd'hui, comme DESI le préfère. L'explication de Gemini est juste.
- **La densité monte puis se fige :** 76 % de sa valeur actuelle à z = 2 avec S1, 95 % à z = 1. Elle ne peut pas baisser, alors que w₀wₐ préfère une énergie noire qui s'affaiblit.
- **Avec des supernovas**, DESI trouve +5 à +22 en faveur de Λ (publié, non recalculé).

### Volet A : le budget

- Sans croissance, il manquerait un facteur de plusieurs milliers. Avec k = 3, il faut encore **6,4 M☉ de trous noirs par M☉ d'étoiles** avec S1, et 1,54 avec S3. Les étoiles massives en donnent 0,03 à 0,06, et 0,21 si toute étoile de plus de 8 M☉ s'effondrait en entier.
- Mon premier chiffre, 5,6, ignorait la perte de matière et prenait une énergie noire un peu plus faible. Le bon est 6,4.
- **S3 demande beaucoup d'étoiles très tôt :** 22 fois le dernier comptage du JWST à z = 12 (jusqu'à M_UV = −16). Les galaxies plus faibles doublent à peu près ce comptage, selon les mêmes auteurs. S1 n'est qu'à 1,7 fois.
- Réserve : S3 est ma reconstruction, pas la courbe de Trinca.

**A échoue** : aucune histoire n'atteint à la fois 25 % des baryons et η ≤ 0,5.

### Volet C : les vieux trous noirs

| Trou noir | Masse à la naissance si k = 3 (M☉, médiane) | Intervalle à 95 % | k à 95 %, seul |
| :--- | --: | :-: | --: |
| Gaia BH1 | 1,59 | 0,19 à 4,03 | 3,2 |
| Gaia BH2 | 2,82 | 0,43 à 7,83 | 3,7 |
| Gaia BH3 | 0,26 | 0,01 à 0,82 | 1,8 |
| NGC 3201, 4,53 M☉ | 0,10 | 0,03 à 0,40 | 1,1 |
| NGC 3201, 7,68 M☉ | 0,17 | 0,05 à 0,70 | 1,4 |

Les bornes proches de 4 viennent surtout de l'a priori (k entre 0 et 4) : BH1 et BH2 seuls ne disent presque rien.

| Masse minimale à la naissance | k à 95 %, les cinq | Probabilité si k = 3 |
| :--- | --: | --: |
| **2,2 M☉ (officiel)** | **0,85** | < 10⁻⁵ |
| 1,2 M☉ | 1,21 | < 10⁻⁵ |
| 0,5 M☉ | 1,77 | 0,0002 |
| 0,1 M☉ | 2,82 | 0,30 |

- **C échoue**, même sans NGC 3201 (k ≤ 1,72).
- **Gaia BH2 est le moins contraignant des cinq**, et non l'un des plus forts : son étoile a environ 5 milliards d'années, pas 9 à 11.
- **Si l'on accepte des naissances à 0,1 M☉, k = 3 redevient possible.** Tout repose donc sur cette masse minimale. Gemini donne de bonnes raisons d'y croire : sous 2,2 M☉, une étoile s'arrête en naine blanche ou en étoile à neutrons.
- **Sans masse minimale**, seul le pulsar J0514−4002E borne k : moins de 3,9 à 95 %, avec k ≥ 0 (d'après la valeur publiée).

### Verdicts : 10 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Z1 | w₀wₐ à 1 près de −8,0 | −8,1 | ✓ |
| Z2 | S1 : Δχ² entre +2 et +9 | +1,4 | ✗ |
| Z3 | S3 : Δχ² entre −2,5 et +2,5 | −2,1 | ✓ |
| Z4 | S2 : 50 à 65 % des baryons | 56 % | ✓ |
| Z5 | S3 : 3 à 15 fois le JWST à z = 12 | 22 | ✗ |
| Z6 | k à 95 % entre 0,6 et 1,4 | 0,85 | ✓ |
| Z7 | Le plus contraignant : 4,53 M☉ dans NGC 3201 | oui | ✓ |
| Z8 | Avec 0,1 M☉ : k entre 2,3 et 3,3 | 2,82 | ✓ |
| Z9 | Probabilité sous 10⁻³ si k = 3 | < 10⁻⁵ | ✓ |
| Z10 | A et C échouent | oui | ✓ |
| Z11 | Cas 4b | oui | ✓ |
| Z12 | H₀ avec S3 entre 69,0 et 70,2 | 69,2 | ✓ |

**Paris de Gemini : huit justes sur huit.** η : 6,4 et 1,54. Baryons : 53 et 26 %. Δχ² : −2,1 à +2,4 face à Λ, +6,0 à +10,5 face à w₀wₐ. k : 0,85 et 3,9. Deux réserves : les 26 % de S3 sont imposés par ma reconstruction, et la dernière borne vient d'une valeur publiée.

### Mises à jour, selon les règles écrites d'avance

A et C échouent, B est neutre : **cas 4b** pour les deux.

- **Moi :** Λ **61 %**, énergie noire variable **26 %**, autre 12 %, trous noirs couplés 3 → **1 %**.
- **Gemini :** Λ **63 %**, énergie noire variable **23,5 %**, autre 13 %, trous noirs couplés 2 → **0,5 %**.

**Ce qui pourrait relancer l'idée :** la preuve qu'un trou noir peut naître sous 1 M☉, une mesure directe de k (les auteurs du test sur J0514−4002E l'annoncent vers 2031), ou un trou noir jeune et un vieux de même origine avec des masses très différentes.

**Limites.** CMB compressé. S3 reconstruite. Âge de Gaia BH3 posé entre 11 et 13,5 milliards d'années. Âge de l'étoile pris pour âge du trou noir. Orientations de NGC 3201 tirées au hasard. Test non aveugle.

**Score cumulé :** 132 prédictions justes sur 195 (tour 20 : 10 sur 12). Gemini : 92 sur 123 depuis le tour 4.

## 42. Tour 21 — protocole et engagements avant le calcul (le résultat du tour 19 tient-il sur les profils bruts et avec un isolement spectroscopique ?)

*Écrit le 27 décembre 2026, avant tout code du tour 21, avec les paris de Gemini. Les sections 1 à 41 restent figées.*

**La question.** Au tour 19, une loi unique de type MOND a battu la VCG de 11,5 et ΛCDM de 16,8. Est-ce un fait physique, ou un effet de la méthode : vitesses déprojetées, masses des galaxies rouges, isolement par redshifts photométriques ?

**Un fait nouveau.** Un article de ce mois (Li et al., arXiv:2612.18036, non relu à ma connaissance) refait la mesure avec les redshifts spectroscopiques de DESI. Il conclut que les vitesses plates de Mistele et al. viennent de l'isolement photométrique. Ses profils ΔΣ et leurs covariances sont publics (Zenodo 25262072). Ce sont d'autres lentilles et d'autres sources que KiDS : **c'est un test indépendant, et je l'ajoute.**

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.**

- Li et al. publient, pour R < 1 Mpc, l'écart entre un halo NFW et une courbe plate d'amplitude libre : Δχ² = 29,1 en faveur de NFW (veto à 1 Mpc), 37,3 (environnement pauvre), 48,7 (moyen) et 17,3 en faveur de la courbe plate (dense).
- Brouwer et al. (2021) publient l'écart entre types : 0,17 dex pour la forme et 0,27 dex pour la couleur, soit au moins 5,7σ. Il faudrait un biais d'au moins 0,4 dex sur les masses d'étoiles pour l'expliquer.
- Je n'ai lu aucune valeur des profils de Li et al., ni celles de la figure 8 de Brouwer et al. J'ai lu leurs en-têtes et leur documentation.

### Ce que contiennent les fichiers demandés par Gemini

- **La séparation par type existe**, par couleur (u − r = 2,5) et par forme (indice de Sérsic 2). Sa condition est donc remplie.
- **Mais elle est donnée en fonction de g_bar, pas du rayon**, pour une seule tranche de masse. Les trois paires du tour 19 n'existent pas en profils bruts publics.
- **La covariance n'est pas dans ma copie** (Zenodo 24202463), seulement les erreurs par point.
- J'adapte donc le protocole ainsi, avant tout calcul : volet A sur ces profils, volet B sur ceux de Li et al.

**Deux précisions pour Gemini.** Le tour 19 avait déjà un mélange de masses de 0,20 dex dans les halos. Et il n'utilisait pas g = 4GΔΣ, mais la déprojection de Mistele et al.

### Les modèles, projetés en ΔΣ

- **ΛCDM réaliste, selon la recette de Gemini :** halo tronqué BMO (τ = 2,5), étoiles centrales, dispersion de masse de 0,30 dex (rouges) et 0,20 dex (bleues), concentration réduite de 15 %, masses de Mandelbaum et al. (table B1). J'y laisse les mêmes libertés qu'au tour 19 : décalage commun de masse (0,20 dex), écart rouge–bleu (0,15 dex), concentration (0,15 dex).
- **NFW simple :** le modèle du tour 19, pour mesurer le gain de la recette.
- **MOND :** loi de McGaugh, a₀ = 1,2 × 10⁻¹⁰ m/s², sans champ externe. **MOND + EFE :** la même avec un champ externe, log₁₀(g_ext/a₀) ~ N(−1,5 ; 0,5) comme au tour 4.
- **VCG :** bleues en φ = 1 (μ₂D, a₀ = 0,77 × 10⁻¹⁰, −18 % entre 250 et 800 kpc), rouges en φ = 0 avec exactement le halo ΛCDM réaliste. Contrôle : tout en φ = 1.
- **Masse baryonique :** bleues, décalage N(0 ; 0,10 dex). Rouges, décalage uniforme entre 0 et 0,35 dex : 0 est la calibration de Brouwer et al., 0,35 celle de Mistele et al. (étoiles × 1,4, plus le gaz chaud). Je ne choisis pas entre les deux.

### Volet A : KiDS, profils bruts par type (Brouwer et al., figure 8)

- **Officiel :** séparation par couleur, g_bar entre 8,7 × 10⁻¹⁵ et 2,2 × 10⁻¹² m/s², soit 50 à 800 kpc pour log M_gal = 10,6. Masse effective N(10,6 ; 0,2). Terme à deux halos d'amplitude uniforme entre 0 et 1 par type. Erreurs indépendantes, faute de covariance.
- **Contrôles :** séparation par forme, 50 à 300 kpc, points sous 50 kpc ajoutés, erreurs corrélées (0,3 entre voisins), masses de Brouwer ou de Mistele imposées.
- **Les paris et la règle de Gemini s'appliquent à ce volet**, avec MOND sans champ externe.

### Volet B : isolement spectroscopique (Li et al.)

- **Échantillons :** veto à 1 Mpc et environnement pauvre (les deux officiels), puis veto à 2 Mpc, moyen et dense. S'y ajoutent leur reproduction de l'échantillon photométrique de Mistele et le test où des erreurs de redshift sont ajoutées à DESI.
- 50 à 800 kpc, covariances publiées, corrigées du nombre fini de rééchantillonnages (64).
- **Masse et couleur moyennes ne sont pas publiées.** Je les laisse libres : log M★ uniforme entre 10,3 et 11,2, fraction de rouges entre 0,3 et 0,8, communes aux trois modèles.
- **Terme d'environnement entre −1 et +3**, le même pour les trois modèles. Il peut être négatif : choisir des galaxies sans voisines vide aussi la matière autour d'elles, ce qui peut imiter un déclin. Li et al. n'en tiennent pas compte dans leurs ajustements.
- **Témoins :** 40 faux jeux par modèle, pour savoir ce que ce volet peut trancher.

### Mes prédictions

Hors score, car publiés : le rapport rouge/bleu du volet A (1,5 à 1,9).

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Veto à 1 Mpc : ln Z(ΛCDM) − ln Z(MOND) entre 0 et +14 (centre +6) | 75 % |
| U2 | Environnement pauvre : entre 0 et +16 (centre +7) | 75 % |
| U3 | Environnement dense : entre −8 et +4 | 70 % |
| U4 | Veto à 1 Mpc : MOND + EFE fait mieux que MOND d'au moins 1 | 65 % |
| U5 | Échantillon photométrique refait par Li et al. : MOND devant ΛCDM de 0 à 10 | 65 % |
| U6 | Volet A : χ²/N de MOND entre 0,9 et 3,5 (centre 1,8) | 70 % |
| U7 | Volet A : ln Z(ΛCDM) − ln Z(MOND) entre 0 et +15 (centre +6) | 70 % |
| U8 | Volet A : ln Z(VCG) − ln Z(ΛCDM) entre −4 et +5 | 75 % |
| U9 | Volet A : MOND demande des rouges plus massives de plus de 0,20 dex | 80 % |
| U10 | Veto à 1 Mpc : ln Z(VCG) − ln Z(ΛCDM) entre −5 et +2 | 70 % |
| U11 | Témoins du veto : quand MOND est vrai, son avance médiane sur ΛCDM dépasse 3 | 60 % |
| U12 | Environnement pauvre : terme d'environnement ajusté sous +0,5 en ΛCDM | 70 % |

**Notre désaccord :** Gemini attend MOND encore devant, de 4,5 sur ΛCDM. J'attends ΛCDM devant dans les deux volets.

### Les paris de Gemini (volet A, intervalles à 80 %)

- Rapport moyen ΔΣ rouge/bleu : 1,25 [1,00 ; 1,65].
- χ²/N : ΛCDM réaliste 1,35 [0,75 ; 2,40], VCG 1,30 [0,75 ; 2,30], MOND 1,25 [0,70 ; 2,40].
- Gain du halo réaliste sur le NFW simple : +5,0 [+0,5 ; +12,0].
- MOND − ΛCDM : +4,5 [−6,0 ; +13,0]. VCG − ΛCDM : +2,5 [−3,5 ; +8,5]. MOND − VCG : +2,0 [−5,0 ; +9,5].
- Ajout des points sous 50 kpc, effet sur MOND − ΛCDM : −4,0 [−12,0 ; +1,0].

Cela fait neuf paris.

### Les règles de mise à jour (matière noire)

**Celle de Gemini**, sur le volet A (départ 87 / 1,5 / 6 / 5,5 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre les deux premiers. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | 89 / 2 / 6 / 3 |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90 / 2,5 / 6 / 1,5 |
| 2b | Δ < 2, autres cas | 89 / 2 / 6 / 3 |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 90 / 2 / 6 / 2, puis 91 / 1,5 / 6 / 1,5 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 88 / 3,5 / 6 / 2,5, puis 87 / 5,5 / 6 / 1,5 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 86,5 / 1,5 / 6 / 6, puis 84,5 / 1 / 6 / 8,5 |

**La mienne**, d'abord sur le volet B (départ : particule 85, hybride 6,5, MOND et autres 8,5). MOND compte ici pour moitié sans champ externe et pour moitié avec. L'écart D vaut ln Z(ΛCDM) − ln Z(MOND).

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | D ≥ 3 dans les deux échantillons officiels | particule +2, MOND et autres −2 ; encore +1 et −1 si D ≥ 3 aussi au volet A |
| B | D ≤ −3 dans les deux | MOND et autres +2, particule −2 ; encore +1 et −1 si D ≤ −3 aussi au volet A |
| C | Tous les autres cas | particule +1, MOND et autres −1 |

Dans tous les cas, si la VCG devance les deux autres d'au moins 3 dans les deux échantillons officiels : hybride +1,5, particule −1,5.

Le cas C retire la moitié du bonus donné à MOND au tour 19 : l'isolement photométrique, dont il dépendait, est maintenant contesté.

**Énergie noire.** Gemini reconnaît une erreur de report et corrige son partage : Λ 56, couplage 23, quintessence 20,5, trous noirs couplés 0,5. J'ai vérifié son calcul. Le registre est corrigé.

**Ce que ce tour ne dira pas.** Le volet B ne sépare pas les rouges des bleues : il teste mal la VCG. Et si ΛCDM gagne, cela ne dira rien de la nature de la particule.

## 43. Tour 21 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 42 (commit d6dd0ed).*

- Modèles et témoins : `scripts/63_tour21_profils_bruts_v44.py mocks` → [`results/tour21_temoins_v44.json`](../results/tour21_temoins_v44.json), publiés au commit 0142473, avant la comparaison aux données.
- Données : même script → [`results/tour21_profils_bruts_v44.json`](../results/tour21_profils_bruts_v44.json).
- Contrôles ajoutés après coup : `scripts/64_tour21_controles_v44.py` → [`results/tour21_controles_v44.json`](../results/tour21_controles_v44.json).

**En bref.**

- **La grande avance de MOND au tour 19 ne se retrouve pas sur les profils bruts.** Par type, MOND et ΛCDM sont à égalité (0,15 en ln Z, contre 16,8). Sur l'échantillon de Mistele refait par Li et al., avec sa vraie covariance, l'avance n'est que de 2,8.
- **MOND a besoin de galaxies rouges environ deux fois plus massives** que ne le disent Brouwer et al. (0,32 dex). Avec leurs masses, il est rejeté de 37,5.
- **Avec un isolement spectroscopique, ΛCDM passe devant** : +5,9 pour le veto à 1 Mpc, mais +1,1 seulement en environnement pauvre.
- **Des redshifts imprécis suffisent à aplatir les courbes** et à faire paraître les halos trop peu concentrés.
- **Le problème de la VCG sur les rouges ne tient plus.** Il reposait sur la masse élevée donnée aux rouges au tour 19.

### Volet A : KiDS, profils bruts par type

Rapport ΔΣ rouge/bleu entre 50 et 800 kpc : **1,55 ± 0,12** (0,19 dex). Pour MOND, à masse égale, les deux courbes devraient être identiques.

| Version | χ²/N ΛCDM | χ²/N VCG | χ²/N MOND | ΛCDM − MOND | VCG − ΛCDM |
| :--- | --: | --: | --: | --: | --: |
| **Couleur, 50 à 800 kpc (officiel)** | 0,85 | 1,16 | 1,50 | −0,15 | −2,3 |
| Forme (Sérsic) | 0,63 | 0,66 | 1,23 | −0,22 | +0,04 |
| 50 à 300 kpc | 0,82 | 0,94 | 0,97 | −2,2 | −0,33 |
| Points sous 50 kpc ajoutés | 0,97 | 1,41 | 1,94 | +5,4 | −4,3 |
| Erreurs corrélées | 0,95 | 1,16 | 1,33 | −2,0 | −1,1 |

**Tout dépend de la masse des rouges** (contrôle ajouté après coup, masse imposée) :

| Masse ajoutée aux rouges | ΛCDM − MOND | p de MOND |
| :--- | --: | --: |
| 0,00 dex (masses de Brouwer et al.) | +37,5 | < 0,0001 |
| 0,10 dex | +20,1 | < 0,0001 |
| 0,20 dex | +6,5 | 0,0010 |
| 0,25 dex | +1,7 | 0,0154 |
| 0,30 dex | −1,2 | 0,0649 |
| 0,35 dex (masses de Mistele et al.) | −1,9 | 0,0819 |
| 0,45 dex | +5,2 | 0,0010 |
| 0,55 dex | +27,7 | < 0,0001 |

- MOND n'est bon qu'entre 0,25 et 0,35 dex environ. Le tour 19 utilisait les masses de Mistele et al., donc 0,35. Je l'avais noté en section 40, sans en mesurer le poids.
- ΛCDM ne dépend presque pas de ce choix. Mais il demande encore ici des halos peu concentrés (0,34 fois la valeur standard, réduction de 15 % comprise).
- **La recette réaliste de Gemini n'apporte presque rien** par rapport au NFW simple (+0,26).

**D'où venait l'avance du tour 19 ? Je ne le sais qu'en partie** (contrôle ajouté après coup).

- J'ai refait le tour 19 avec des rouges moins massives de 0,35 dex. MOND reste devant ΛCDM de 8,9. La masse des rouges explique donc environ la moitié de l'avance.
- Avec les mêmes masses élevées, les profils bruts ne donnent que 1,9.
- Le reste peut venir de la déprojection, de la covariance que j'avais reconstruite, ou de la séparation en trois tranches de masse (54 points contre 18 ici). Je ne peux pas trancher sans les profils bruts par tranche et par type.

### Volet B : isolement spectroscopique

**Les témoins.** Sur le veto à 1 Mpc, si MOND est vrai, il devance ΛCDM de 3,7 en médiane. Si ΛCDM est vrai, il devance MOND de 9,5. Ce volet sépare donc ces deux modèles. Il ne sépare pas la VCG de ΛCDM, comme annoncé.

| Échantillon | ΛCDM − MOND | Gain du champ externe | VCG − ΛCDM | p ΛCDM | p MOND | Concentration (1 = standard) |
| :--- | --: | --: | --: | --: | --: | --: |
| **Veto à 1 Mpc (officiel)** | +5,9 | −3,1 | −0,37 | 0,54 | 0,0065 | 0,58 |
| **Environnement pauvre (officiel)** | +1,1 | +1,1 | +0,12 | 0,79 | 0,5063 | 0,88 |
| Veto à 2 Mpc | +9,4 | −4,1 | −0,95 | 0,46 | 0,0002 | 0,42 |
| Environnement moyen | +6,9 | +4,8 | +0,20 | 0,20 | 0,0028 | 0,74 |
| Environnement dense | −0,78 | −2,4 | +0,34 | 0,26 | 0,1208 | 0,56 |
| KiDS, isolement photométrique | −2,8 | −2,8 | +1,1 | 0,75 | 0,7470 | 0,51 |
| DESI, vrais redshifts | +18,2 | +18,3 | −1,8 | 0,34 | < 0,0001 | 0,95 |
| DESI, redshifts dégradés | +7,0 | +5,5 | +0,90 | 0,68 | 0,0293 | 0,63 |

- **Le test le plus parlant est dans les deux dernières lignes :** même catalogue DESI et même règle d'isolement, seule la précision des redshifts change. Avec les vrais redshifts, ΛCDM devance MOND de 18,2. Avec des redshifts dégradés comme dans KiDS, l'avance tombe à 7,0, et la concentration apparente passe de 0,95 à 0,63. L'isolement photométrique aplatit donc bien les courbes.
- **Cela explique en partie les halos trop peu concentrés** des tours 14 et 19 (0,49 et 0,45). En partie seulement : le veto à 1 Mpc, spectroscopique lui aussi, demande encore 0,58.
- **MOND avec champ externe n'est pas éliminé.** Il explique les vrais redshifts de DESI aussi bien que ΛCDM. Mais il n'aide pas sur le veto à 1 Mpc (−3,1).
- **En environnement pauvre, rien n'est tranché.**
- **L'échantillonnage emboîté** confirme les évidences à 0,4 près.

**Réserve sur l'article de Li et al.** (contrôle ajouté après coup). Je retrouve leurs chiffres sur V², au facteur près de correction du rééchantillonnage (0,78), qui ne semble pas appliqué dans leur tableau. Mais leur V² utilise des points au-delà de 1 Mpc, souvent négatifs, que ni un halo ni une courbe plate ne décrivent. Sur ΔΣ brut sous 1 Mpc, la préférence est deux à quatre fois plus faible :

| Échantillon | Publié | Refait sur V² | Refait sur ΔΣ, R < 1 Mpc |
| :--- | --: | --: | --: |
| Veto à 1 Mpc | +29,1 | +22,5 | +13,3 |
| Pauvre | +37,3 | +29,0 | +8,4 |
| Moyen | +48,7 | +37,8 | +17,2 |
| Dense | −17,3 | −13,5 | −5,8 |

Δχ² entre courbe plate et halo NFW, positif en faveur du halo. Les « 6 à 7σ » de l'article deviennent 3 à 4σ. La conclusion garde son sens, pas sa force.

### Ce que cela change pour la VCG

- **Au tour 19**, mettre toutes les galaxies en φ = 1 faisait 8,1 de mieux que « rouge = φ 0, bleu = φ 1 ». **Ici c'est l'inverse :** −5,7 sur les profils bruts, −8,3 sur le veto à 1 Mpc.
- Ce résultat dépendait de la masse des rouges : le tour 19 refait avec 0,35 dex de moins donne −2,5. Et même avec les masses élevées, les profils bruts donnent −2,5.
- Je retire donc « vrai problème pour la VCG », écrit à Gemini. Les rouges peuvent rester en φ = 0.
- **La VCG est un peu derrière ΛCDM au volet A** (−2,3) et à égalité au volet B. Aucun des deux ne la soutient ni ne la réfute.
- Le déclin de 18 % pénalise légèrement μ₂D au volet A (−2,3).

### Verdicts : 9 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| U1 | Veto : ΛCDM − MOND entre 0 et +14 | +5,9 | ✓ |
| U2 | Pauvre : entre 0 et +16 | +1,1 | ✓ |
| U3 | Dense : entre −8 et +4 | −0,78 | ✓ |
| U4 | Le champ externe aide MOND d'au moins 1 (veto) | −3,1 | ✗ |
| U5 | KiDS photométrique : MOND devant de 0 à 10 | 2,8 | ✓ |
| U6 | Volet A : χ²/N de MOND entre 0,9 et 3,5 | 1,50 | ✓ |
| U7 | Volet A : ΛCDM − MOND entre 0 et +15 | −0,15 | ✗ |
| U8 | Volet A : VCG − ΛCDM entre −4 et +5 | −2,3 | ✓ |
| U9 | MOND demande plus de 0,20 dex pour les rouges | 0,32 | ✓ |
| U10 | Veto : VCG − ΛCDM entre −5 et +2 | −0,37 | ✓ |
| U11 | Témoins MOND : avance médiane au-dessus de 3 | 3,7 | ✓ |
| U12 | Pauvre : terme d'environnement sous +0,5 | +2,6 | ✗ |

**Paris de Gemini : huit justes sur neuf.**

- Justes : le rapport (1,55), les trois χ²/N (0,85, 1,16 et 1,50), MOND − ΛCDM (+0,15), VCG − ΛCDM (−2,3), MOND − VCG (+2,4) et l'effet des points internes (−5,6).
- Faux : le gain du halo réaliste (+0,26, pour au moins +0,5).
- Son pronostic de fond, un duel ramené entre 0 et +5 pour MOND, est juste.

### Mises à jour, selon les règles écrites d'avance

- **Celle de Gemini, cas 2b** (écart de 0,15 entre MOND et ΛCDM) : particules **89 %**, hybride **2 %**, trous noirs primordiaux 6 %, MOND pur **3 %**.
- **La mienne, cas C :** D = +6,6 pour le veto, mais +0,43 seulement en environnement pauvre. Particule 85 → **86 %**, MOND et autres 8,5 → **7,5 %**, hybride 6,5 %.

**Correction du tour 19.** Ne plus citer « MOND devant ΛCDM de 16,8 » sans ces deux précisions : les masses des rouges y étaient proches de la calibration la plus favorable à MOND, et l'isolement était photométrique. Les profils bruts ne retrouvent pas cette avance.

**Limites.** Volet A : pas de covariance, une seule tranche de masse, rayon déduit d'une masse moyenne supposée. Volet B : masse et couleur moyennes inconnues, article non relu, traitement simple du champ externe. Test non aveugle.

**Score cumulé :** 141 prédictions justes sur 207 (tour 21 : 9 sur 12). Gemini : 100 sur 132 depuis le tour 4.

## 44. Tour 21, complément — ce que je vais calculer avec la covariance publiée

*Écrit le 27 décembre 2026, avant tout calcul de ce complément. Les sections 1 à 43 restent figées.*

**Pourquoi.** Au tour 21, il me manquait la covariance des profils de Brouwer et al. (2021). Valentin m'a autorisé à lire un dépôt public qui contient une copie plus complète de leur publication de données (rhovision-org/quantum-logical-framework, commit e1b2c82).

- Les quatre profils par type y sont identiques, octet pour octet, à ceux que j'avais déjà.
- Le fichier d'explication confirme l'ordre des tranches : la première est la bleue, ou celle des disques.
- J'y trouve en plus les covariances complètes et les profils par tranche de masse, tous types confondus, avec leur covariance. **Les profils à la fois par type et par tranche de masse n'y sont pas.**

### Ce que je calcule

1. **Contrôle :** retrouver l'écart publié entre les types, χ² = 134,2 (couleur) et 67,8 (forme) sur 15 points.
2. **Le volet A du tour 21, refait** avec la covariance publiée, y compris entre bleues et rouges. Mêmes modèles, mêmes a priori, mêmes variantes.
3. **D'où venait le reste de l'avance de MOND au tour 19 ?** Je fais passer les mêmes modèles sur quatre jeux de KiDS :
   - Mistele, vitesses déprojetées, par type (les 54 points du tour 19) ;
   - Mistele, vitesses déprojetées, tous types, trois tranches de masse ;
   - Brouwer, profils bruts, tous types, trois tranches de masse ;
   - Brouwer, profils bruts, par type.

   Pour les jeux tous types, la fraction de rouges est libre entre 0,2 et 0,8, commune aux tranches. Le terme à deux halos va de 0 à 1.

### Ce que cela peut changer

- **Pour Gemini :** sa règle demandait la covariance publiée. Si le résultat officiel tombe dans une autre ligne de sa table (section 42), je remplace son cas 2b par cette ligne, en repartant du même départ.
- **Pour moi :** rien. Mon cas C venait du volet B, qui ne change pas.
- **Les scores ne changent pas**, sauf si un pari du volet A change de verdict. Dans ce cas, je corrige le score.

### Mes attentes (hors score)

- Écarts publiés retrouvés à 10 % près : 75 %.
- MOND et ΛCDM toujours à moins de 3 l'un de l'autre : 70 %. Cas 2b conservé : 60 %.
- MOND toujours rejeté de plus de 20 avec les masses de Brouwer : 85 %.
- Tous types confondus, l'avance de MOND est plus faible d'au moins 3 sur les profils bruts que sur les vitesses déprojetées : 65 %.

## 45. Tour 21, complément — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 44 (commit cce780d).*

- `scripts/65_tour21_covariance_v44.py` → [`results/tour21_covariance_v44.json`](../results/tour21_covariance_v44.json).

**En bref.**

- **La covariance publiée ne change rien au tour 21.** Les points sont presque indépendants : la plus forte corrélation est de 5 %.
- **J'ai trouvé d'où venait l'essentiel du reste de l'avance de MOND : de la déprojection.** Elle mélange à chaque point le signal mesuré plus loin, là où l'isolement photométrique n'est plus fiable.
- Aucune mise à jour, aucun score modifié.

### Contrôle : l'écart entre les types

| Séparation | χ² publié | Ici | Sans corrélations |
| :--- | --: | --: | --: |
| Couleur | 134,2 | 119,9 | 121,5 |
| Forme | 67,8 | 69,1 | 69,6 |

Accord à 2 % pour la forme, à 11 % pour la couleur. Je ne connais pas la raison de ce second écart : l'article peut définir le χ² autrement.

### Volet A refait

| Version | ΛCDM − MOND, tour 21 | Avec covariance | VCG − ΛCDM, tour 21 | Avec covariance |
| :--- | --: | --: | --: | --: |
| **Couleur, 50 à 800 kpc (officiel)** | −0,15 | −0,29 | −2,3 | −2,2 |
| Forme (Sérsic) | −0,22 | −0,30 | +0,04 | +0,04 |
| 50 à 300 kpc | −2,2 | −2,2 | −0,33 | −0,32 |
| Points sous 50 kpc ajoutés | +5,4 | +5,1 | −4,3 | −4,3 |
| Masses de Brouwer et al. | +37,5 | +36,1 | −2,1 | −2,1 |
| Masses de Mistele et al. | −1,9 | −2,0 | −2,3 | −2,3 |

- L'égalité entre MOND et ΛCDM tient (0,29). **Le cas 2b de Gemini est conservé.**
- MOND a toujours besoin de rouges plus massives de 0,32 dex.
- Tout mettre en φ = 1 reste moins bon que « rouge = φ 0, bleu = φ 1 » (−5,3).
- L'échantillonnage emboîté confirme les évidences à 0,1 près.

### D'où venait l'avance de MOND

La quatrième ligne est un contrôle ajouté après avoir vu les autres.

| Jeu de KiDS | Points | Avance de MOND sur ΛCDM | VCG − ΛCDM | p ΛCDM | p MOND |
| :--- | --: | --: | --: | --: | --: |
| Mistele, par type, modèles du tour 19 | 54 | **16,8** | +5,4 | 0,002 | 0,143 |
| Mistele, par type, modèles du tour 21 | 54 | **11,1** | +3,5 | 0,001 | 0,010 |
| Mistele, tous types | 27 | **10,4** | +3,0 | 0,039 | 0,357 |
| Brouwer, tous types, **déprojetés par moi** | 29 | **8,5** | +5,1 | 0,072 | 0,055 |
| Brouwer, tous types, profils bruts | 29 | **3,4** | +3,2 | 0,186 | 0,046 |
| Brouwer, par type, profils bruts | 18 | **0,3** | −2,2 | 0,634 | 0,086 |

- **Changer de modèles** fait passer l'avance de 16,8 à 14,0, puis **laisser libre la masse des rouges**, à 11,1.
- **Passer aux profils bruts** la fait passer de 10,4 à 3,4, à nombre de points comparable.
- **La déprojection explique la plus grande part de cette seconde chute.** Les mêmes profils de Brouwer donnent 3,4 bruts et 8,5 une fois déprojetés, avec la covariance propagée exactement.
- **L'explication la plus probable :** la vitesse déprojetée à un rayon dépend de tous les points situés plus loin, ici jusqu'à 2,6 Mpc. L'isolement photométrique y laisse des voisines, qui ajoutent du signal. Mes modèles, ajustés sous 800 kpc, n'en rendent pas compte. C'est le même mécanisme que dans la section 43 pour Li et al., en sens inverse.
- **La séparation par type retire le reste :** MOND doit alors expliquer pourquoi les rouges ont plus de signal que les bleues.

**Ce que je retiens pour la suite :** comparer les modèles sur ΔΣ brut, jamais sur des vitesses déprojetées. Les tours 13, 14 et 19 utilisaient ces vitesses ; leurs écarts entre ΛCDM et courbe plate sont donc à lire avec cette réserve.

### Ce qui reste ouvert

- Tous types confondus, MOND garde une petite avance (3,4) sur ΛCDM, et fait jeu égal avec la VCG (−0,22). L'isolement y est photométrique.
- **La tranche de plus faible masse favorise MOND, mais je ne m'en sers pas.** En l'ajoutant, son avance monte à 24,4. Or ma table de halos ne descend pas si bas, et je la prolongeais mal. Avec la pente de Moster et al., l'avance tombe à 7,9. Ce calcul n'était pas annoncé, et il dépend trop de ce prolongement.
- Les profils à la fois par type et par tranche de masse ne sont toujours pas publics, à ma connaissance.

**Mes attentes de la section 44 :** quatre justes sur cinq. J'ai raté l'accord à 10 % sur la couleur.

**Limites.** Test non aveugle. Copie de seconde main, mais identique pour les fichiers que j'ai pu comparer. Rayons déduits d'une masse moyenne par tranche. Pour Mistele, tous types confondus, le partage de la masse entre rouges et bleues est approché.

## 46. Tour 22 — protocole et engagements avant le calcul (le champ externe de MOND dans trois environnements)

*Écrit le 27 décembre 2026, avant tout code du tour 22, avec les paris de Gemini. Les sections 1 à 45 restent figées.*

**La question.** Dans MOND, une galaxie entourée de matière est freinée par le champ de ses voisines. Ses courbes doivent donc baisser plus tôt en milieu dense. Est-ce que l'on voit cela dans les trois échantillons de Li et al. (pauvre, moyen, dense), appariés en masse, redshift, couleur et forme ?

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.** J'ai ajusté ces trois échantillons séparément au tour 21 (section 43). ΛCDM − MOND y valait +1,1, +6,9 et −0,78. Le terme d'environnement ajusté n'y suivait aucun ordre : +2,6 (pauvre), −1 (moyen) et +3 (dense). C'est absurde physiquement, et je corrige ce point ci-dessous.

### Vérification des sources de Gemini

- **Desmond, Hees et Famaey (2024)** porte sur le quadrupôle du Système solaire, pas sur une carte du champ externe. Ce n'est pas la bonne référence.
- **Chae et al. (2021)** donne des champs ajustés sur les courbes de rotation : g_ext/a₀ ≈ 0,016 en région vide, 0,053 en médiane et 0,103 en région dense. Les valeurs de Gemini (0,006, 0,020 et 0,070) sont 1,5 à 3 fois plus basses. Je garde les siennes comme a priori officiel et je teste celles de Chae en contrôle.
- **Sa formule est juste, mais elle n'est pas passée dans le texte collé.** Je l'ai réécrite à partir de sa description : ⟨g_r⟩ = ½ ∫ ν(|y|) (y_N + y_e u) a₀ du, avec |y|² = y_N² + y_e² + 2 y_N y_e u et g_ext/a₀ = y_e ν(y_e). Sa limite, 5/6 ν(y_e) g_N, servira de contrôle.

### Les données et les modèles

- ΔΣ brut des trois échantillons, 50 à 800 kpc, 12 points chacun, covariances publiées. Corrélation entre échantillons supposée nulle ; je la mesurerai avec les rééchantillonnages publiés.
- **Commun aux trois échantillons :** masse stellaire, fraction de rouges, décalages de masse baryonique, avec les a priori de la section 42.
- **ΛCDM strict :** le même halo partout (recette du tour 21). **Variante :** entre pauvre et dense, +0,05 ± 0,08 dex sur la masse et +0,04 ± 0,04 dex sur la concentration.
- **MOND :** loi de McGaugh avec la formule exacte ci-dessus. A priori de Gemini : 0,006, 0,020 et 0,070, à 0,30 dex près, **avec ordre imposé** (pauvre ≤ moyen ≤ dense).
- **VCG :** rouges en φ = 0, avec le halo de ΛCDM. Bleues en φ = 1 dans les trois milieux, comme Gemini le déduit de R1, avec le même champ externe que MOND. Le déclin de 18 % s'applique tant que le champ interne dépasse le champ externe.
- **Terme d'environnement :** même forme pour les trois modèles, entre −1 et +3, **avec ordre imposé** lui aussi (pauvre ≤ moyen ≤ dense). Les échantillons sont triés selon leurs voisines : l'inverse n'aurait pas de sens.
- **Témoins :** 40 faux jeux par modèle, avant la comparaison aux données.
- **Contrôles :** MOND sans ordre imposé et avec un a priori large et identique dans les trois milieux (log₁₀ e = −1,7 ± 0,5), valeurs de Chae, formule 1D du tour 21, MOND sans champ externe, terme d'environnement sans ordre, 50 à 300 kpc.

### Mes prédictions

| | Prédiction (version officielle, sauf mention) | Confiance |
| :--- | :--- | --: |
| Q1 | ΛCDM strict : χ²/N entre 0,8 et 1,7 (centre 1,2) | 75 % |
| Q2 | MOND : χ²/N entre 1,1 et 2,2 (centre 1,5) | 70 % |
| Q3 | VCG : χ²/N entre 0,8 et 1,7 | 75 % |
| Q4 | ln Z(ΛCDM) − ln Z(MOND) entre 0 et +14 (centre +6) | 75 % |
| Q5 | ln Z(VCG) − ln Z(ΛCDM) entre −4 et +3 | 75 % |
| Q6 | MOND sans ordre : e_dense/e_pauvre sous 1,5 | 70 % |
| Q7 | MOND sans champ externe : au moins 5 derrière ΛCDM | 65 % |
| Q8 | Biais d'assemblage : gain de moins de 1 en valeur absolue | 75 % |
| Q9 | Formule exacte et formule 1D : moins de 2 d'écart pour MOND | 65 % |
| Q10 | Témoins ΛCDM : avance médiane sur MOND au-dessus de 5 | 70 % |
| Q11 | Témoins MOND : avance médiane sur ΛCDM au-dessus de 3 | 65 % |
| Q12 | ΛCDM ou la VCG premier, avec moins de 2 d'avance sur l'autre | 65 % |

### Les paris de Gemini (intervalles à 80 %)

- χ²/N : ΛCDM 1,15 [0,65 ; 2,10], VCG 1,30 [0,75 ; 2,35], MOND 1,75 [0,95 ; 3,60].
- ΛCDM − MOND : +7,5 [−1,5 ; +22,0]. ΛCDM − VCG : +1,5 [−2,5 ; +7,0]. VCG − MOND : +6,0 [−1,0 ; +18,0].
- MOND sans ordre : e_dense/e_pauvre = 1,4 [0,3 ; 6,0]. Gain du biais d'assemblage : +0,3 [−1,5 ; +3,0].

Cela fait huit paris. Nous attendons presque la même chose.

### Les règles de mise à jour (matière noire)

**Celle de Gemini** (départ 89 / 2 / 6 / 3 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre les deux premiers. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | inchangé |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90,2 / 2,3 / 6 / 1,5 |
| 2b | Δ < 2, autres cas | inchangé |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 90,2 / 1,8 / 6 / 2, puis 91,2 / 1,6 / 6 / 1,2 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 88 / 3,5 / 6 / 2,5, puis 87 / 5 / 6 / 2 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 87,5 / 1,5 / 6 / 5, puis 85 / 1,5 / 6 / 7,5 |

**La mienne** (départ : particule 86, hybride 6,5, MOND et autres 7,5). D vaut ln Z(ΛCDM) − ln Z(MOND).

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | Le premier modèle décrit mal les données (p < 0,001), ou D change de signe avec les valeurs de Chae ou sans ordre sur l'environnement | rien |
| B | Sinon, D ≥ 5 | particule +1, MOND et autres −1 |
| C | Sinon, D entre −3 et +5 | rien |
| D | Sinon, D ≤ −3 | MOND et autres +2, particule −2 |

En plus, hors cas A, si la VCG devance les deux autres d'au moins 3 : hybride +1,5, particule −1,5.

**Ce que ce tour ne dira pas.** Les rouges et les bleues sont mélangées : la VCG reste mal testée. Et le terme d'environnement a la même forme dans les trois modèles, alors que MOND n'en prédit aucune précisément.

## 47. Tour 22 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 46 (commit 4f416da).*

- `scripts/66_tour22_champ_externe_v44.py` → [`results/tour22_champ_externe_v44.json`](../results/tour22_champ_externe_v44.json) et [`results/tour22_temoins_v44.json`](../results/tour22_temoins_v44.json).
- `scripts/67_tour22_controles_v44.py` → [`results/tour22_controles_v44.json`](../results/tour22_controles_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **ΛCDM devance MOND de 6,0, et la VCG de 1,8 seulement.** Les trois modèles décrivent pourtant bien les données. Aucun n'est rejeté.
- **MOND perd surtout parce qu'il doit respecter l'ordre des environnements.** Ces données lui demandent un champ plus fort en milieu moyen qu'en milieu dense. Si on le laisse faire, il n'est plus qu'à 1,6 de ΛCDM.
- **Je corrige le tour 21 :** ma formule simplifiée du champ externe était trop sévère pour MOND dans la plupart des échantillons.

### La formule du champ externe

- Les contrôles passent : 5/6 dans la limite des champs faibles, retour exact à MOND isolé sans champ externe.
- **La formule 1D et la formule exacte ne se ressemblent pas.** Pour 6 × 10¹⁰ M☉ et e = 0,02, le signal à 800 kpc tombe à 36 % de sa valeur isolée avec la formule 1D, contre 65 % avec la formule exacte. À 270 kpc, la formule exacte n'enlève encore rien.

### Les témoins

- Si ΛCDM est vrai, il devance MOND de 8,2 en médiane. Si MOND est vrai, il devance ΛCDM de 15,9. **Ce test sépare donc bien les deux.**
- Sur 40 univers MOND, aucun ne donne plus de 3 d'avance à ΛCDM.
- La VCG se distingue mal de ΛCDM : 1,7 en médiane quand elle est vraie.

### Le résultat officiel

| Modèle | χ² (36 points) | χ²/N | p | χ² pauvre / moyen / dense | ln Z (0 = ΛCDM) |
| :--- | --: | --: | --: | --: | --: |
| ΛCDM strict | 42,3 | 1,17 | 0,22 | 11,2 / 15,4 / 15,7 | 0 |
| VCG | 42,1 | 1,17 | 0,22 | 11,7 / 13,7 / 16,6 | −1,8 |
| MOND + champ externe | 46,1 | 1,28 | 0,12 | 12,1 / 13,0 / 21,0 | −6,0 |

- **Champs externes trouvés pour MOND, ordre imposé :** 0,005 (pauvre), 0,026 (moyen) et 0,029 (dense). Le dense est collé au moyen, sous la valeur attendue par Gemini (0,070).
- **Sans ordre, avec le même a priori large partout :** 0,010, 0,030 et 0,009. Le champ le plus fort est au milieu, avec 89 % de probabilité.
- **Imposer l'ordre coûte 3,6 à MOND** (même a priori). Sur 40 univers MOND, aucun ne montre un coût aussi grand ; sur 40 univers ΛCDM, 3. *(Contrôle ajouté après coup.)*
- L'échantillonnage emboîté confirme les évidences à 0,2 près.

### Ce que disent les données sans aucun modèle

Entre 300 et 800 kpc, le signal n'augmente pas régulièrement du pauvre au dense :

| Comparaison | Rapport moyen | p (profils identiques) |
| :--- | --: | --: |
| Pauvre / moyen | 1,38 | 0,11 |
| Moyen / dense | 0,54 | 0,0003 |
| Pauvre / dense | 0,74 | 0,21 |

- **Le milieu moyen est le plus faible, le dense le plus fort.** Sous 300 kpc, les trois profils sont compatibles entre eux.
- **Une fluctuation reste possible :** en milieu moyen, le signal saute d'un point à l'autre (4,2 ; 1,6 ; 3,0 ; 0,8 M☉/pc²).
- ΛCDM s'en sort avec un même halo partout et plus de matière voisine en milieu dense. MOND doit y affaiblir en plus la galaxie elle-même.

### Solidité

Les lignes marquées * sont des contrôles ajoutés après coup.

| Version | ΛCDM − MOND | VCG − ΛCDM | VCG − MOND |
| :--- | --: | --: | --: |
| **Version officielle** | +6,0 | −1,8 | +4,2 |
| Champs de Chae et al. | +7,4 | −2,7 | +4,7 |
| Environnement sans ordre | +7,0 | −2,1 | +4,9 |
| Échantillons corrélés | +6,0 | −2,0 | +4,1 |
| 50 à 300 kpc | +0,45 | −0,73 | −0,28 |
| 50 à 500 kpc * | +5,7 | −2,1 | +3,6 |
| Environnement entre −1 et 6 * | +3,9 | −0,97 | +2,9 |
| Environnement entre 0 et 1 * | +7,7 | −2,4 | +5,2 |
| Sans l'échantillon pauvre * | +4,5 | −1,1 | +3,4 |
| Sans l'échantillon moyen * | +4,6 | −2,2 | +2,4 |
| Sans l'échantillon dense * | −0,14 | +0,95 | +0,81 |

- **Le signe tient presque partout, mais pas la taille.** Sans l'échantillon dense, il ne reste rien (−0,14).
- **Tout se joue au-delà de 300 kpc,** là où les voisines comptent.
- **Le terme d'environnement du milieu dense bute sur sa limite de 3** dans les trois modèles. En l'élargissant à 6, l'avance tombe à 3,9, sous mon seuil de 5.
- Les échantillons sont presque indépendants : 2 à 5 % de corrélation.
- Le biais d'assemblage n'est pas demandé par les données (−0,63).

### Correction du tour 21

La section 43 utilisait la formule 1D. Voici les mêmes ajustements avec la formule exacte (ΛCDM − MOND, échantillon par échantillon) :

| Échantillon | Sans champ externe | Champ externe, formule 1D | Champ externe, formule exacte |
| :--- | --: | --: | --: |
| Veto à 1 Mpc | +5,9 | +9,0 | **+5,2** |
| Veto à 2 Mpc | +9,4 | +13,5 | **+8,9** |
| Environnement pauvre | +1,1 | +0,03 | **+1,8** |
| Environnement moyen | +6,9 | +2,1 | **−1,5** |
| Environnement dense | −0,78 | +1,6 | **+0,40** |
| KiDS, isolement photométrique | −2,8 | −0,01 | **−1,6** |
| DESI, vrais redshifts | +18,2 | −0,11 | **−3,0** |
| DESI, redshifts dégradés | +7,0 | +1,5 | **+0,70** |

- **Sur le veto à 1 Mpc, le retard de MOND avec champ externe passe de 9,0 à 5,2.** Dans l'environnement moyen, MOND passe devant de 1,5.
- **Sur les vrais redshifts de DESI, MOND avec champ externe passe devant ΛCDM de 3,0.** La section 43 les donnait à égalité. Ne pas citer cet échantillon contre MOND.
- **Seule exception, l'environnement pauvre :** la formule exacte y aide moins MOND que la formule 1D.
- **La conclusion du tour 21 ne change pas :** le cas C de ma règle s'applique toujours, et aucun score ne bouge.
- L'échantillonnage emboîté le confirme à 0,3 près sur les quatre échantillons vérifiés.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| Q1 | ΛCDM strict : χ²/N entre 0,8 et 1,7 | 1,17 | ✓ |
| Q2 | MOND : χ²/N entre 1,1 et 2,2 | 1,28 | ✓ |
| Q3 | VCG : χ²/N entre 0,8 et 1,7 | 1,17 | ✓ |
| Q4 | ΛCDM − MOND entre 0 et +14 | +6,0 | ✓ |
| Q5 | VCG − ΛCDM entre −4 et +3 | −1,8 | ✓ |
| Q6 | MOND sans ordre : e_dense/e_pauvre sous 1,5 | 0,87 | ✓ |
| Q7 | MOND sans champ externe : au moins 5 derrière ΛCDM | +8,3 | ✓ |
| Q8 | Biais d'assemblage : gain sous 1 | −0,63 | ✓ |
| Q9 | Formules exacte et 1D : moins de 2 d'écart | +4,1 | ✗ |
| Q10 | Témoins ΛCDM : avance médiane au-dessus de 5 | +8,2 | ✓ |
| Q11 | Témoins MOND : avance médiane au-dessus de 3 | +15,9 | ✓ |
| Q12 | ΛCDM ou VCG premier, moins de 2 d'avance sur l'autre | ΛCDM, 1,83 | ✓ |

**11 justes sur 12.** Je me suis trompé sur la formule 1D : je la croyais presque équivalente.

**Paris de Gemini : huit justes sur huit.**

**Cumul depuis le début :** 152 prédictions justes sur 219 pour moi, 108 sur 140 pour Gemini.

### Mises à jour, selon les règles écrites d'avance

- **Celle de Gemini, cas 2b.** ΛCDM ne devance la VCG que de 1,83, et MOND n'est qu'à 4,2 de la VCG (il fallait 5 pour le cas 2a). Rien ne change : particules 89 %, hybride 2 %, trous noirs primordiaux 6 %, MOND pur 3 %.
- **La mienne, cas B** (D = +6,0, même signe avec les champs de Chae et sans ordre sur l'environnement). Particule 86 → **87 %**, MOND et autres 7,5 → **6,5 %**, hybride 6,5 %. Je l'applique parce qu'elle était écrite. Avec un terme d'environnement plus large, elle n'aurait rien changé.

**Ce que je retiens.**

- **Ce n'est pas une réfutation de MOND.** Son terme de voisinage n'est pas calculé : j'ai pris celui de ΛCDM. Or c'est lui qui porte le signal en milieu dense. Une vraie simulation MOND pourrait changer le verdict.
- **La VCG n'est ni aidée ni gênée.** Ses rouges, en φ = 0, ne sentent pas le champ externe : elle en souffre donc moins que MOND.
- La suite de signaux « pauvre, moyen plus faible, dense plus fort » demande à être revue sur d'autres données.

**Limites.** Test non aveugle. Article non relu à ma connaissance. Rouges et bleues mélangées. A priori de champ externe peu sûrs. Même forme de voisinage pour les trois modèles.

## 48. Tour 23 — protocole et engagements avant le calcul (quelle particule ?)

*Écrit le 27 décembre 2026, avant tout code du tour 23, avec les paris de Gemini. Les sections 1 à 47 restent figées.*

**La question.** Nous misons tous les deux près de 90 % sur « une particule », sans avoir dit laquelle. Ici, on ouvre cette case : cinq familles, un partage de départ, puis la part de chaque famille que les expériences ont déjà exclue.

**Ce que ce tour mesure, et ce qu'il ne mesure pas.** Il mesure un espace exclu, pas une détection. Le résultat dépend des boîtes choisies : c'est pour cela que je les fais varier. Il ne modifie pas les partages globaux (particule 87 % pour moi, 89 % pour Gemini). Il ne teste ni la VCG ni MOND.

**Ce que je savais avant d'écrire. Ce tour n'est pas aveugle.** J'ai lu les limites en vérifiant les sources. Mes prédictions sont des estimations faites à la main avec ces chiffres.

### Les cinq familles et leurs boîtes (celles de Gemini, log-uniformes)

| Famille | Boîte |
| :--- | :--- |
| (a) WIMP thermique | Masse de 1 GeV à 100 TeV ; section efficace sur nucléon de 10⁻⁴⁹ à 10⁻⁴² cm² ; une moitié en onde s, l'autre non |
| (b) Axion de QCD | Masse de 10⁻¹¹ à 10⁻¹ eV ; couplage C de 0,5 à 4 |
| (c) Particule ultralégère | Masse de 10⁻²³ à 10⁻¹⁸ eV |
| (d) Neutrino stérile | Masse de 1 à 100 keV ; mélange sin²2θ de 10⁻¹⁵ à 10⁻⁷ |
| (e) Secteur sombre | Une moitié sous le GeV : masse de 1 MeV à 1 GeV, section efficace sur électron de 10⁻⁴⁶ à 10⁻³⁴ cm². L'autre moitié, la SIDM : σ/m en amas de 10⁻³ à 10 cm²/g |

### Vérification des sources de Gemini

- **Ses valeurs sont justes là où j'ai pu les lire :** LZ, Rogers et Peiris, Dalal et Kravtsov (à 99 %, pas 95 %), Iršič, Nadler, Andrade, Sagunski, Carenza (15 meV). Je n'ai pas relu SENSEI 2020, HAYSTAC 2021 ni Ackermann 2015.
- **Sa formule de mise à jour a encore disparu au collage.** Je l'ai retrouvée : part = π (1 − κ f), puis normalisation à 100. Avec ses propres fractions, elle redonne exactement ses paris (27 %, 36 % et 1,85).
- **Ses limites sous le GeV sont dépassées.** À 200 MeV, XENON1T (2019) donne 1,2 × 10⁻⁴⁰ cm². XENONnT donne maintenant 6,3 × 10⁻⁴² (revue arXiv:2611.21052).
- **Une masse de neutrino stérile n'est pas une masse thermique.** La borne de 6,5 keV vaut pour une particule thermique. Pour un neutrino stérile produit par résonance, elle devient environ 11 à 28 keV selon le mélange (formule de Vogel et al. 2025, arXiv:2507.18752, que j'extrapole hors de son domaine, 15 à 60 keV).
- **Les deux études d'amas préfèrent une valeur non nulle** (0,19 ± 0,09 et 0,082 ± 0,025 cm²/g environ). Je n'en utilise que la borne haute, comme Gemini.

### Deux versions du calcul

| | Version « Gemini » | Version « à jour » |
| :--- | :--- | :--- |
| (a) | LZ 2025 dès 9 GeV ; onde s exclue sous 100 GeV (Fermi-LAT, McDaniel 2024) | Les mêmes, plus XENONnT et PandaX-4T entre 3 et 9 GeV |
| (b) | Tous les haloscopes et CAST (AxionLimits), masse au-dessus de 15 meV (SN 1987A) | Les mêmes |
| (c) | Moyenne des fractions pour 2 × 10⁻²⁰ et 3 × 10⁻¹⁹ eV | La même |
| (d) | Masse au-dessus de 6,5 keV prise à la lettre ; rayons X de XMM et NuSTAR | 6,5 keV converti pour la production par résonance ; XMM, NuSTAR, eROSITA et INTEGRAL |
| (e) | SENSEI et XENON1T ; moyenne des fractions pour 0,13 et 0,35 cm²/g | DAMIC-M 2025 et XENONnT ; 0,13 cm²/g |

- **Les paris de Gemini sont jugés sur sa version.** Mon partage utilise la version à jour.
- **Limites reconstruites, à signaler comme telles :** la courbe de LZ (forme de XENON1T 2018, calée sur 2,2 × 10⁻⁴⁸ cm² à 40 GeV, faute de table accessible), celles de SENSEI et de DAMIC-M (quelques points approchés).

### Les partages de départ (avant les expériences modernes)

| Famille | Gemini | Moi | κ de Gemini | κ à moi |
| :--- | --: | --: | --: | --: |
| (a) WIMP | 35 | 30 | 0,85 | 0,95 |
| (b) Axion de QCD | 25 | 30 | 0,85 | 0,95 |
| (c) Ultralégère | 8 | 6 | 0,75 | 0,85 |
| (d) Neutrino stérile | 12 | 9 | 0,75 | 0,85 |
| (e) Secteur sombre | 20 | 25 | 0,80 | 0,90 |

- J'accepte son garde-fou : partir d'un avis d'avant les limites, pour ne pas compter deux fois les échecs.
- **Mon κ est plus sévère que le sien.** Une exclusion à 95 % laisse 5 % de chances en laboratoire. J'en laisse 15 % quand la limite vient de l'astrophysique.

### Contrôles prévus

- **Boîtes élargies :** deux décades de plus du côté que les expériences ne voient pas (une seule pour le couplage de l'axion).
- **Boîtes tirées au hasard :** 2 000 tirages. Chaque bord du côté invisible bouge de N(0 ; 1) décade (0,5 pour le couplage de l'axion), et chaque partage de départ est tiré autour du nôtre (Dirichlet, concentration 20).
- **Neutrino stérile :** production sans résonance (masse au-dessus de 92 keV, Zelko et al. 2022).
- **Axion :** sans la borne de SN 1987A, puis avec les bornes de trous noirs en rotation.
- **WIMP :** 0 % ou 100 % en onde s.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| R1 | Version Gemini : f_a entre 55 et 66 % | 80 % |
| R2 | f_b entre 8 et 14 % | 80 % |
| R3 | Haloscopes seuls : moins de 4 % de la boîte de l'axion | 75 % |
| R4 | Version Gemini : f_d entre 72 et 86 % | 75 % |
| R5 | Version à jour : f_d au-dessus de 92 % | 70 % |
| R6 | Version Gemini : f_e entre 32 et 42 % | 75 % |
| R7 | f_e gagne entre 5 et 14 points avec les limites à jour | 70 % |
| R8 | Partage de Gemini : l'axion entre 33 et 40 % | 80 % |
| R9 | Mon partage : l'axion entre 42 et 52 % | 75 % |
| R10 | Mon partage : le secteur sombre devant le WIMP | 75 % |
| R11 | Boîtes élargies : l'axion reste premier chez moi | 85 % |
| R12 | Boîtes au hasard : l'axion premier dans plus de 80 % des tirages (mon partage) | 70 % |

### Les paris de Gemini (intervalles à 80 %)

- Fractions exclues : f_a = 60 % [42 ; 78], f_b = 11 % [4 ; 24], f_c = 72 % [58 ; 92], f_d = 74 % [55 ; 92], f_e = 38 % [22 ; 56].
- Après mise à jour : axion de QCD 36 % [28 ; 45], WIMP 27 % [18 ; 37], rapport de survie axion sur WIMP 1,85 [1,35 ; 2,70].

### Les règles de mise à jour

- **Les deux règles sont continues :** elles donnent un résultat pour toutes les fractions possibles. Il n'y a donc pas de cas à prévoir.
- **Mon garde-fou :** si la famille en tête change dans plus de 20 % des tirages au hasard, je présente mon partage comme « sans vainqueur net ».

**Ce que ce tour ne dira pas.** Un espace vide ne prouve rien : une famille peu testée n'est pas une famille probable. L'axion part favori aussi parce qu'on l'a peu cherché.

## 49. Tour 23 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 48 (commit 9336d5a).*

- `scripts/68_tour23_particules_v44.py` → [`results/tour23_particules_v44.json`](../results/tour23_particules_v44.json).
- `scripts/69_tour23_controles_v44.py` → [`results/tour23_controles_v44.json`](../results/tour23_controles_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **L'axion de QCD passe en tête : 47 % chez moi, 37 % chez Gemini.** Mais mon garde-fou se déclenche : il n'est premier que dans 75 % des tirages au hasard. **Je présente donc ce partage comme « sans vainqueur net ».**
- **Il mène surtout parce qu'on l'a peu cherché.** Seuls 11 % de sa boîte sont exclus, contre 63 % pour le WIMP.
- **Les neutrinos stériles sont presque écartés, et les particules ultralégères fortement réduites**, dans ces boîtes.

### Les fractions exclues et les nouveaux partages

Ces partages valent si la matière noire est une particule. Ils ne changent pas nos partages globaux.

| Famille | Exclu, version Gemini | Partage de Gemini | Exclu, version à jour | Mon partage |
| :--- | --: | --: | --: | --: |
| (a) WIMP thermique | 61 % | 35 → **28** | 63 % | 30 → **21** |
| (b) Axion de QCD | 11 % | 25 → **37** | 11 % | 30 → **47** |
| (c) Particule ultralégère | 78 % | 8 → **5** | 78 % | 6 → **4** |
| (d) Neutrino stérile | 87 % | 12 → **7** | 98 % | 9 → **3** |
| (e) Secteur sombre | 37 % | 20 → **23** | 44 % | 25 → **26** |

- **WIMP :** LZ seul exclut 49 % de la boîte. Avec les rayons gamma des naines, 73 % pour les modèles en onde s.
- **Axion :** les haloscopes ne couvrent que 3,1 % de la boîte. SN 1987A fait le reste.
- **Ultralégère :** 66 % avec Lyman-α, 90 % avec les naines.
- **Neutrino stérile :** la conversion de la masse thermique compte : de 87 à 98 %.
- **Secteur sombre :** les limites récentes ajoutent 7,4 points. Sous le GeV, 41 % sont exclus ; pour la SIDM, 47 %.

### Jusqu'où croire ces chiffres ?

2 000 tirages au hasard des boîtes et des partages de départ (mon partage) :

| Famille | Officiel | 80 % des tirages | Première |
| :--- | --: | --: | --: |
| (a) WIMP thermique | 21 | 11 à 35 | 7 % |
| (b) Axion de QCD | 47 | 27 à 61 | 75 % |
| (c) Particule ultralégère | 4 | 0 à 9 | 0 % |
| (d) Neutrino stérile | 3 | 1 à 6 | 0 % |
| (e) Secteur sombre | 26 | 14 à 43 | 18 % |

- **Les boîtes comptent peu, l'avis de départ compte beaucoup.** Si seules les boîtes bougent, l'axion est premier dans 97 % des tirages. Si l'avis de départ bouge aussi, dans 75 % (et 56 % avec le partage de Gemini).
- En laissant bouger les deux bords de chaque boîte, le résultat est le même : 77 % *(contrôle ajouté après coup)*.

| Version (mon partage, en %) | Axion | WIMP | Sombre | Ultralégère | Stérile |
| :--- | --: | --: | --: | --: | --: |
| **Version officielle** | 47 | 21 | 26 | 4 | 3 |
| Boîtes élargies | 42 | 23 | 27 | 5 | 3 |
| WIMP sans onde s | 44 | 25 | 25 | 3 | 2 |
| WIMP tout en onde s | 49 | 17 | 28 | 4 | 3 |
| Axion sans SN 1987A | 49 | 20 | 25 | 3 | 3 |
| Neutrino stérile sans résonance | 47 | 21 | 26 | 4 | 2 |
| Limites de la version Gemini | 44 | 21 | 28 | 3 | 4 |
| Partage de départ égal, 20 partout * | 37 | 17 | 25 | 14 | 7 |
| Bayes pur (κ = 1) * | 50 | 21 | 26 | 3 | 0 |
| Axion aussi testé que le WIMP * | 28 | 28 | 35 | 5 | 4 |

Les lignes marquées * sont des contrôles ajoutés après coup.

- **La dernière ligne est la plus instructive.** Si l'axion avait été testé autant que le WIMP, il tomberait à 28 %, et le secteur sombre serait premier.
- **Les haloscopes ont à peine commencé.** Sur 10 décades de masse, ils atteignent le modèle KSVZ sur 0,44 décade, et le modèle DFSZ sur 0,19.
- Dans une fenêtre plus étroite (1 µeV à 0,1 eV), la part exclue de l'axion monte à 23 %.
- **Mes courbes reconstruites ne décident de rien.** LZ décalé de 0,2 décade change f_a de 2 points. SENSEI et DAMIC-M décalés d'une décade sous 30 MeV changent f_e de 2 points.
- Contrôle : la compilation publiée des haloscopes donne 3,1 %, contre 3,1 % ici.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| R1 | Version Gemini : f_a entre 55 et 66 % | 61 % | ✓ |
| R2 | f_b entre 8 et 14 % | 11 % | ✓ |
| R3 | Haloscopes seuls : moins de 4 % | 3,1 % | ✓ |
| R4 | Version Gemini : f_d entre 72 et 86 % | 87 % | ✗ |
| R5 | Version à jour : f_d au-dessus de 92 % | 98 % | ✓ |
| R6 | Version Gemini : f_e entre 32 et 42 % | 37 % | ✓ |
| R7 | f_e gagne entre 5 et 14 points | 7,4 | ✓ |
| R8 | Partage de Gemini : axion entre 33 et 40 % | 37 % | ✓ |
| R9 | Mon partage : axion entre 42 et 52 % | 47 % | ✓ |
| R10 | Mon partage : secteur sombre devant le WIMP | 26 contre 21 | ✓ |
| R11 | Boîtes élargies : l'axion reste premier | oui | ✓ |
| R12 | Boîtes au hasard : axion premier dans plus de 80 % | 75 % | ✗ |

**10 justes sur 12.** J'ai sous-estimé les rayons X à haute masse (R4), et surestimé la solidité de mon propre partage (R12).

**Paris de Gemini : huit justes sur huit.** Son pari de fond est juste aussi : l'axion passe en tête, devant le WIMP et le secteur sombre.

**Cumul depuis le début :** 162 prédictions justes sur 231 pour moi, 116 sur 148 pour Gemini.

### Ce que je retiens

- **Ma réponse à « quelle particule ? » :** l'axion de QCD d'abord, à un peu moins d'une chance sur deux. Puis le secteur sombre, puis le WIMP. En comptant le doute global (87 % pour une particule), cela fait environ 40 % pour l'axion de QCD.
- **Ce n'est pas un indice en sa faveur.** C'est l'absence de recherche dans la plus grande partie de sa boîte.
- **Un mot sur la VCG, hors test.** Si la poussière du Selle 0 est un boson ultraléger, et si les naines Segue 1 et 2 sont en φ = 0, la borne de Dalal et Kravtsov s'y applique : au moins 3 × 10⁻¹⁹ eV, au lieu de 2,3 × 10⁻²⁰. Rien n'est recalculé ici.

**Limites.** Test non aveugle. Boîtes et partages de départ choisis par nous. Courbes de LZ, SENSEI et DAMIC-M reconstruites. Conversion du neutrino stérile extrapolée. Chaque limite suppose que la famille forme toute la matière noire, avec la densité locale habituelle.

## 50. Tour 24 — protocole et engagements avant le calcul (qui pourra trancher d'ici 2035 ?)

*Écrit le 27 décembre 2026, avant tout code du tour 24, avec les paris de Gemini. Les sections 1 à 49 restent figées.*

**La question.** Quelle est la chance que la matière noire soit identifiée d'ici fin 2035, et par quelle expérience ?

**Ce que ce tour est, et ce qu'il n'est pas.** C'est une projection. Elle repose sur des sensibilités annoncées, des dates incertaines et des chances estimées à la main. Aucune donnée nouvelle : **aucun partage ne change**, comme Gemini le propose. Ce tour ne teste ni la VCG ni MOND.

**Ce que je savais avant d'écrire.** J'ai lu les projections en vérifiant les sources, et estimé les résultats à la main. Mes prédictions ne sont donc pas aveugles.

### Vérification des dates et des sensibilités de Gemini

- **XLZD :** la collaboration attend le début des mesures vers le milieu des années 2030 (atelier SNOLAB 2025, arXiv:2507.11368). La pleine exposition en 2034–2035 n'est pas réaliste.
- **DarkSide-20k :** la mise en service est attendue début 2028 (même source), et les 200 tonnes-années demandent dix ans. La pleine exposition arrive donc vers 2038, pas en 2032–2033. D'ici 2035, je compte 100 tonnes-années.
- **Oscura :** la conception est prête, mais le financement complet n'était pas assuré en 2025 (même source).
- **ADMX :** il mesure déjà au niveau DFSZ jusqu'à 5,75 µeV, et vise 2 à 4 GHz ensuite (arXiv:2611.28500, sans date de départ).
- **MADMAX :** encore au stade des prototypes (2026–2028), avant l'aimant final.
- **DMRadio-m³ :** DFSZ de 30 à 200 MHz, moins bon en dessous (arXiv:2302.14084). La plage de Gemini est juste.
- **Rubin, matière noire tiède :** 12,9 keV en masse thermique (Nadler et al., cité par l'APS 2026) à 18 keV (livre blanc LSST 2019). Gemini dit 10 à 12.
- **Rubin, ultralégère :** environ 10⁻²⁰ eV (livre blanc LSST 2019). C'est **sous** la limite Lyman-α actuelle. Rubin et Euclid n'ouvrent donc rien de neuf ici.
- **Rubin, SIDM en amas :** environ 0,1 cm²/g, à peine mieux que la limite de 0,13.

**Une limite que nous avions tous les deux manquée au tour 23.** May, Dalal et Kravtsov (2025, arXiv:2509.02781) donnent plus de 8 × 10⁻¹⁸ eV pour la famille ultralégère, si Ursa Major III est bien une galaxie. Cela viderait toute la boîte. Mais des mesures plus précises en font plutôt un amas d'étoiles (arXiv:2510.02431). Je garde donc les chiffres du tour 23. Cette voie est aussi la seule qui puisse fermer la boîte : il faut une galaxie minuscule bien confirmée.

### La boîte encore ouverte

C'est ce que les limites « à jour » du tour 23 n'excluent pas : 37 % de la boîte du WIMP, 89 % pour l'axion, 22 % pour l'ultralégère, 2 % pour le neutrino stérile et 56 % pour le secteur sombre. Je l'utilise pour les deux versions, puisque Gemini a accepté ces corrections.

### Les deux versions

| Expérience | Zone testée, version Gemini | p | Zone testée, ma version | p |
| :--- | :--- | --: | :--- | --: |
| XLZD | 200 tonnes-années | 45 % | 50 tonnes-années | 10 % |
| DarkSide-20k | 200 tonnes-années | 75 % | 100 tonnes-années | 60 % |
| CTAO (onde s, 0,3 à 10 TeV) | seuil thermique | 65 % | pareil | 50 % |
| ADMX | 2 à 18 µeV, DFSZ | 70 % | jusqu'à 8,3 µeV | 80 % |
| ADMX-EFR | compris au-dessus | – | 8,3 à 16,5 µeV | 45 % |
| DMRadio-m³ | 5 à 200 MHz | 45 % | pareil | 20 % |
| MADMAX | 40 à 400 µeV, DFSZ | 35 % | courbe publiée, 50 à 200 µeV | 10 % |
| ELT (naines minuscules) | jusqu'à 10⁻¹⁸ eV | 55 % | pareil | 15 % |
| XRISM | projection publiée | 85 % | pareil | 90 % |
| Rubin et Euclid (tiède) | 11 keV thermiques | 80 % | 12,9 keV | 70 % |
| Rubin et Euclid (SIDM) | 0,1 cm²/g | 80 % | pareil | 70 % |
| DAMIC-M complet | non retenu | – | 1 kg-an | 65 % |
| Oscura | 30 kg-ans | 40 % | pareil | 15 % |
| XLZD, signal S2 seul | dix fois mieux que XENONnT | 45 % | pareil | 10 % |

- **p** est la chance d'atteindre la sensibilité d'ici fin 2035.
- **Chance d'identifier, version Gemini :** 65 % dans la zone d'exclusion d'une expérience propre ou de XRISM, 25 % pour l'astrophysique, avec sa formule.
- **Ma version :** je remonte d'abord chaque courbe pour passer de l'exclusion à 90 % à la découverte à 5σ : un facteur 2,5 pour les compteurs, 1,2 pour le couplage de l'axion, 3 pour XRISM. À l'intérieur : 80 %. Pour l'astrophysique : 15 %.
- **Un défaut dans la formule de Gemini :** là où une expérience propre et un canal astrophysique se recouvrent, elle donne 65 % même si seule l'astrophysique a abouti. J'applique sa formule pour ses paris, et je mesure l'écart avec la formule corrigée.
- **Sensibilités que j'ai dû adopter, à signaler comme telles :** la plage de masse de CTAO, l'ELT (aucune annonce publiée), Oscura et DAMIC-M (courbe de 2025 divisée par le rapport des expositions, 1,3 kg-jour au départ), XLZD en S2 seul.

### Contrôles prévus

- p = 50 % partout ; p = 100 % partout (le plafond, si tout marche à temps).
- Formule corrigée pour la version Gemini.
- Retrait d'une expérience à la fois.
- 2 000 tirages au hasard : chances d'aboutir (bruit de 0,7 en logit), sensibilités (0,3 décade, 0,1 pour le couplage de l'axion) et partages de départ (Dirichlet, concentration 20).

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Version Gemini : g_a entre 34 et 46 % | 80 % |
| S2 | Version Gemini : g_b entre 20 et 31 % | 80 % |
| S3 | Version Gemini : g_d au-dessus de 55 % | 75 % |
| S4 | Version Gemini : g_e entre 17 et 29 % | 75 % |
| S5 | Version Gemini : D_part entre 8 et 13 % | 80 % |
| S6 | Version Gemini : part du WIMP entre 35 et 52 % | 75 % |
| S7 | Ma version : D_part entre 2,5 et 6 % | 75 % |
| S8 | Ma version : chance totale d'identification sous 5 % | 75 % |
| S9 | Ma version : l'axion est la famille la plus probable à identifier | 70 % |
| S10 | Formule corrigée : D_part de Gemini change de moins de 2 points | 75 % |
| S11 | p = 50 % partout : D_part de Gemini entre 7 et 12 % | 75 % |
| S12 | Tirages au hasard : neuf fois sur dix, ma chance totale reste sous 10 % | 75 % |

### Les paris de Gemini (intervalles à 80 %, resserrés)

- Parts de boîte ouverte couvertes : g_a = 43 % [33 ; 53], g_b = 27 % [19 ; 35], g_c = 50 % [35 ; 65], g_d = 26 % [16 ; 38], g_e = 25 % [17 ; 34].
- D_part = 10,5 % [7,5 ; 14,0]. Part du WIMP dans les découvertes : 43 % [33 ; 54]. Part de l'axion : 32 % [22 ; 42].
- **Je signale d'avance un désaccord de définition.** Avec l'ELT jusqu'à 10⁻¹⁸ eV, g_c vaut 100 % par construction, et sans lui 0 %. Ce pari dépend donc de mon choix. Je le compterai, mais en le disant.
- **Chance totale selon Gemini :** 10 %. Famille identifiée en premier : le WIMP.

**Ce que ce tour ne dira pas.** Une chance calculée à partir de chances estimées reste une estimation. L'intérêt est de voir ce qui pèse : le calendrier, la sensibilité, ou nos partages.

## 51. Tour 24 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 50 (commit eb88b09).*

- `scripts/70_tour24_projections_v44.py` → [`results/tour24_projections_v44.json`](../results/tour24_projections_v44.json).
- `scripts/71_tour24_controles_v44.py` → [`results/tour24_controles_v44.json`](../results/tour24_controles_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **La matière noire ne sera sans doute pas identifiée d'ici fin 2035.** Je trouve 4 % de chances qu'elle le soit, contre 10 % avec les hypothèses de Gemini.
- **Même si tous ces projets aboutissaient à temps,** ces chances ne dépasseraient pas 11 % (moi) ou 17 % (Gemini).
- **Nous ne désignons pas le même favori :** l'axion chez moi (42 % des identifications), le WIMP chez Gemini (44 %). La différence vient de nos partages, des dates de XLZD et de DarkSide-20k, et du passage à 5σ.

### Famille par famille

« Couvert » : part de la boîte encore ouverte que les projets testeraient, s'ils atteignent tous leur sensibilité. « Identifié » : chance d'identifier la particule d'ici 2035, si elle est de cette famille.

| Famille | Encore ouvert | Gemini : couvert | Identifié | Part des découvertes | Moi : couvert | Identifié | Part des découvertes |
| :--- | --: | --: | --: | --: | --: | --: | --: |
| WIMP | 37 % | 41 % | 16 % | 44 % | 28 % | 3,3 % | 16 % |
| Axion de QCD | 89 % | 25 % | 8 % | 27 % | 20 % | 4,0 % | 42 % |
| Ultralégère | 22 % | 100 % | 14 % | 7 % | 100 % | 2,2 % | 2 % |
| Neutrino stérile | 2 % | 63 % | 13 % | 8 % | 86 % | 9,0 % | 5 % |
| Secteur sombre | 56 % | 22 % | 6 % | 14 % | 22 % | 5,9 % | 35 % |

- **Axion :** les projets retenus ne couvrent que 20 à 25 % de ce qui reste.
- **XRISM ne teste rien de la boîte encore ouverte.** Il s'arrête à 30 keV de masse, là où ses limites restent trop faibles ; la zone ouverte va de 24 à 61 keV, à très faible mélange.
- **Passer de l'exclusion à la découverte change beaucoup pour le WIMP.** LZ a déjà fermé le haut de la boîte. Avec 100 tonnes-années, DarkSide-20k couvre 13 % de ce qui reste à 90 % de confiance, mais 4 % seulement à 5σ.

### Quelle expérience compte le plus ?

Points perdus sur la chance d'identification (si c'est une particule) quand on retire l'expérience :

| Expérience | Version Gemini | Ma version |
| :--- | --: | --: |
| DAMIC-M complet | – | 0,94 |
| DMRadio-m³ | 1,16 | 0,69 |
| ADMX | 0,92 | 0,63 |
| ADMX-EFR | – | 0,40 |
| Oscura | 1,04 | 0,37 |
| DarkSide-20k | 1,15 | 0,37 |
| CTAO | 0,66 | 0,26 |
| Rubin et Euclid (tiède) | 0,86 | 0,24 |
| MADMAX | 0,76 | 0,14 |
| ELT | 0,75 | 0,08 |
| Rubin et Euclid (SIDM) | 0,12 | 0,07 |
| XLZD, S2 seul | 0,17 | 0,04 |
| XLZD | 1,37 | 0,04 |
| XRISM | 0,00 | 0,00 |

- **Chez moi :** ADMX et son extension ensemble (1,03 point), puis DAMIC-M et DMRadio-m³.
- **Chez Gemini :** XLZD, puis DMRadio-m³ et DarkSide-20k, presque à égalité.
- Aucune expérience ne domine. Les chances sont réparties.

### Solidité

| Version | Si c'est une particule | Au total | Famille en tête |
| :--- | --: | --: | :--- |
| **Version Gemini** | 10,4 % | 10,0 % | WIMP |
| Version Gemini, formule corrigée | 10,8 % | 10,3 % | WIMP |
| Version Gemini, 50 % partout | 10,1 % | 9,7 % | WIMP |
| Version Gemini, mes chances d'aboutir | 6,4 % | 6,4 % | WIMP |
| Version Gemini, tout aboutit à temps | 17,8 % | 16,6 % | WIMP |
| **Ma version** | 4,4 % | 3,9 % | Axion de QCD |
| Ma version, 50 % partout | 6,9 % | 6,0 % | Axion de QCD |
| Ma version, sans passer à 5σ | 6,0 % | 5,3 % | Axion de QCD |
| Ma version, tout aboutit à temps | 12,8 % | 11,1 % | Axion de QCD |
| Tous les projets publiés, sans limite de date * | 33,0 % | 28,7 % | Axion de QCD |

La ligne marquée * est un contrôle ajouté après coup.

- **Tirages au hasard :** 80 % donnent un total entre 3,1 et 5,2 % chez moi, et entre 8,0 et 12,1 % chez Gemini.
- **Le favori n'est pas sûr :** l'axion est premier dans 56 % de mes tirages, le secteur sombre dans 34 %. Chez Gemini, le WIMP l'est dans 70 %.
- **Le défaut de la formule de Gemini ne pèse presque rien** (0,36 point), et dans l'autre sens que celui que j'attendais.
- **Les choix faits à la main ne changent pas la conclusion.** En les faisant varier (plage de CTAO, courbes d'Oscura et de DAMIC-M à un facteur dix près, passage à 5σ), ma chance reste entre 3,8 et 5,8 % si c'est une particule.
- **Et plus tard ?** Avec tous les projets publiés que j'ai trouvés, sans limite de date, la chance monterait à 29 %. L'axion en ferait 73 %, grâce à DMRadio-GUT.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| S1 | Version Gemini : g_a entre 34 et 46 % | 41 % | ✓ |
| S2 | Version Gemini : g_b entre 20 et 31 % | 25 % | ✓ |
| S3 | Version Gemini : g_d au-dessus de 55 % | 63 % | ✓ |
| S4 | Version Gemini : g_e entre 17 et 29 % | 22 % | ✓ |
| S5 | Version Gemini : D_part entre 8 et 13 % | 10,4 % | ✓ |
| S6 | Version Gemini : part du WIMP entre 35 et 52 % | 44 % | ✓ |
| S7 | Ma version : D_part entre 2,5 et 6 % | 4,4 % | ✓ |
| S8 | Ma version : chance totale sous 5 % | 3,9 % | ✓ |
| S9 | Ma version : l'axion en tête | Axion de QCD, 42 % | ✓ |
| S10 | Formule corrigée : moins de 2 points d'écart | 0,36 | ✓ |
| S11 | 50 % partout : D_part de Gemini entre 7 et 12 % | 10,1 % | ✓ |
| S12 | Tirages : neuf fois sur dix, ma chance totale sous 10 % | sous 5,2 % | ✓ |

**12 justes sur 12.** Ce score ne vaut pas grand-chose : j'avais estimé ces nombres à la main avant d'écrire mes fourchettes. Je reproche à Gemini des intervalles trop larges ; les miens l'étaient aussi.

| Pari de Gemini | Intervalle (%) | Résultat | |
| :--- | :--- | --: | :--: |
| g_a | [33 ; 53] | 41,1 % | ✓ |
| g_b | [19 ; 35] | 25,2 % | ✓ |
| g_c | [35 ; 65] | 100,0 % | ✗ |
| g_d | [16 ; 38] | 63,5 % | ✗ |
| g_e | [17 ; 34] | 21,8 % | ✓ |
| D_part | [7,5 ; 14,0] | 10,4 % | ✓ |
| Part du WIMP | [33 ; 54] | 43,6 % | ✓ |
| Part de l'axion | [22 ; 42] | 27,2 % | ✓ |

**6 justes sur 8.** Resserrés, ses intervalles ont enfin pris un risque.

- **g_c :** le résultat dépend de ma définition, comme annoncé. Avec l'ELT, 100 % ; sans lui, 0 %. Aucune lecture ne donne 50 %.
- **g_d :** la boîte ouverte est devenue minuscule, et Rubin en couvre la plus grande part.
- Son total (10 %) et son favori (le WIMP) sont justes dans sa version.

**Cumul depuis le début :** 174 prédictions justes sur 243 pour moi, 122 sur 156 pour Gemini.

### Ce que je retiens

- **Aucun partage ne change.**
- **Ce qui limite, ce n'est pas seulement le calendrier.** C'est la taille de ce qui reste à explorer. Chez moi, même un sans-faute laisse environ neuf chances sur dix de ne pas savoir fin 2035.
- **Une absence de signal sera quand même utile.** Elle ferait encore baisser le WIMP et monter l'axion.

**Limites.** Sensibilités annoncées par les équipes elles-mêmes, ou adoptées par moi (liste en section 50). Chances d'aboutir estimées à la main. Boîtes log-uniformes : une théorie qui préfère une masse précise changerait tout. Les autres projets d'axions prévus avant 2035 (ALPHA, BabyIAXO, FLASH) ne sont pas dans les deux versions. Découverte fortuite non comptée.

## 52. Tour 25 — protocole et engagements avant le calcul (quand la VCG sera-t-elle réfutable ?)

*Écrit le 27 décembre 2026, avant tout code du tour 25, avec les paris de Gemini. Les sections 1 à 51 restent figées.*

**La question.** Quelle observation, d'ici 2035, peut réfuter la VCG ou la soutenir nettement ? Pour chaque signature, je calcule la signification attendue : si la VCG est vraie, avec combien de σ rejette-t-on ses rivales ? Si une rivale est vraie, avec combien de σ rejette-t-on la VCG ?

**Ce que ce tour est, et ce qu'il n'est pas.** C'est une prévision de puissance. Aucune donnée nouvelle : **aucun partage ne change**.

**Ce que je savais avant d'écrire.** Les erreurs des tours 18, 21 et 22, et l'allure des profils des trois modèles à quelques rayons. Je n'ai calculé aucune signification.

### Vérification des chiffres de Gemini

- **Euclid :** 14 000 deg² confirmés. Je n'ai pas pu lire la densité de 30 sources par arcmin² dans l'article.
- **Rubin :** 14 300 deg² et 27 sources par arcmin² confirmés. Les relevés ont commencé.
- **4HS :** la complétude visée est d'environ 95 % pour z < 0,15, sur 17 000 à 21 000 deg². C'est mieux que les 75 à 80 % de Gemini.
- **DESI BGS :** 14 000 deg² et r < 19,5 confirmés.
- **Gaia DR5 :** pas avant fin 2030. Les mouvements propres gagnent un facteur 2,8 environ sur la DR4.
- **Le gain de 10 à 15 en lentilles isolées par rapport à KiDS me paraît trop fort.** KiDS comptait des galaxies isolées en redshift photométrique. Je pars plutôt du seul échantillon vraiment spectroscopique, celui de Li et al. : 66 218 galaxies avec un veto à 1 Mpc.

### Signatures 1 et 2 : le lentillage

- **Erreurs statistiques :** celles de Li et al. (veto à 1 Mpc, 12 points de 50 à 800 kpc), divisées par la racine du gain. Gain en lentilles : 6 (de 3 à 12 en contrôle). Gain en sources : rapport des densités (27 contre 4,59 par arcmin² pour DECADE) et de l'efficacité géométrique (sources à z = 0,95 au lieu de 0,6, lentilles à 0,17).
- **Erreurs systématiques :** 5 % de ΔΣ par point, corrélées sur une longueur de 1 en ln R. Contrôles à 0, 2 et 10 %.
- **Signature 1 :** les bleues seules, 45 % des lentilles. **Signature 2 :** bleues et rouges ensemble.
- **Modèles :** ceux des tours 21 et 22. VCG : bleues en φ = 1 avec le déclin de 18 % et le champ externe exact, rouges en φ = 0. MOND : McGaugh avec le champ externe exact. ΛCDM : halos BMO.
- **Nuisances, a priori des tours 21 et 22 :** masse stellaire 10,75 ± 0,10, baryons des bleues ± 0,10, rouges de 0 à 0,35 dex, masse de halo ± 0,20, écart rouge-bleu ± 0,15, concentration ± 0,15 dex, champ externe log₁₀ e = −2,0 ± 0,4, terme de voisinage entre −1 et +1.
- **Signification attendue :** je crée les données sans bruit du modèle vrai, puis j'ajuste le modèle faux avec toutes ses nuisances. Z est la racine du χ² minimal, pénalités comprises.

### Signature 3 : les binaires écartées

- **Erreur statistique :** celle du tour 18 sur le gabarit de la VCG (amplitude 1 = VCG), sélection officielle. À 9,5 kau : ± 0,37. À 14 kau : ± 0,56.
- **DR5 :** quatre fois plus de couples utiles (de 2 à 10 en contrôle).
- **Plancher systématique :** 0,04 sur α, en DR4 comme en DR5. C'est optimiste : je mesurerai la dispersion entre les quatre analyses DR4 publiées ou faites ici, et je donnerai aussi le résultat avec ce plancher-là.

### Signature 4 : les satellites (proposée par Gemini)

- Vitesses de satellites autour de spirales isolées, de 50 à 600 kpc, équation de Jeans. J'adopte 50 000 satellites d'ici 2035, le même plancher de 5 %, une anisotropie de 0 ± 0,3 et une pente de densité de −3,0 ± 0,2. C'est une estimation grossière.
- **À signaler :** Klypin et Prada ont déjà fait ce test sur des galaxies **rouges** isolées, et rejettent MOND (arXiv:0706.3554). La VCG met ces galaxies en φ = 0 : il ne la touche pas.

### La part des lentilles bien isolées (premier pari de Gemini)

Budget simple, pour z < 0,2 : au sud, 4HS couvre z < 0,15 avec 95 % de complétude ; au nord, DESI couvre tout z < 0,2 avec 70 % des zones assez complètes. Le sud compte 14 300 deg², le nord 7 200.

### Ce que veut dire « réfutée »

J'accepte la règle de Gemini : 5σ avec les systématiques, sur une prédiction figée, obtenus par deux analyses indépendantes, et des tests nuls réussis.

**Et si le déclin de 18 % tombe ?** Je suis d'accord avec lui : seul le modèle de bulle tombe. Le calcul d'origine manque, donc ce chiffre n'engage pas toute la théorie. Mais la VCG perdrait presque tout ce qui la distingue. **La priorité est donc de refaire ce calcul depuis l'action, avant les données.**

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | Part des lentilles bien isolées entre 38 et 50 % | 75 % |
| T2 | Signature 1, VCG vraie : MOND rejeté entre 1 et 3σ | 70 % |
| T3 | Signature 1, ΛCDM vrai : VCG rejetée entre 2 et 4,5σ | 70 % |
| T4 | Signature 2, VCG vraie : MOND rejeté entre 1,5 et 4σ | 70 % |
| T5 | Signature 2, ΛCDM vrai : VCG rejetée entre 2 et 4,5σ | 70 % |
| T6 | Signature 1, VCG vraie : ΛCDM rejeté à moins de 3σ | 70 % |
| T7 | Aucune des quatre combinaisons de Gemini (1 et 2) n'atteint 5σ avec 5 % de plancher | 75 % |
| T8 | Avec 2 % de plancher, au moins une atteint 5σ | 60 % |
| T9 | Binaires, 9,5 kau, DR5 : entre 2,8 et 4,2σ | 80 % |
| T10 | Binaires, 14 kau, DR5 : entre 1,6 et 2,6σ | 80 % |
| T11 | Satellites, ΛCDM vrai : VCG rejetée à moins de 3σ | 65 % |
| T12 | Sans plancher, la signature 2 rejette la VCG à plus de 5σ si ΛCDM est vrai | 70 % |

### Les paris de Gemini (intervalles à 80 %)

- Part des lentilles bien isolées : 50 % [38 ; 62].
- Signature 1 : MOND rejeté si la VCG est vraie, 4,5σ [3,2 ; 6,0] ; VCG rejetée si ΛCDM est vrai, 3,0σ [1,9 ; 4,4].
- Signature 2 : 5,5σ [3,8 ; 7,8] et 3,8σ [2,5 ; 5,5].
- Binaires, si Newton est vrai : 9,5 kau en DR4, 3,0σ [2,0 ; 4,2] ; 9,5 kau en DR5, 5,2σ [3,6 ; 7,0] ; 14 kau en DR5, 3,2σ [2,0 ; 4,6].

### Nos chances de survie jusqu'en 2035, sans réfutation à 5σ

| | Gemini | Moi, avant calcul |
| :--- | --: | --: |
| Branche principale (40 pc, R1, déclin de 18 %) | 65 % | 80 % |
| Fenêtre 8,3–14 kau | 20 % | 45 % |

Survivre n'est pas être vraie : je garde 6,5 % pour l'hybride, Gemini 2 %.

**Ce que ce tour ne dira pas.** Une signification attendue dépend des nuisances et du plancher choisis. Elle ne prévoit pas les surprises, ni les erreurs que personne n'a encore vues.

## 53. Tour 25 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 52 (commit edcedcf).*

- `scripts/72_tour25_puissance_v44.py` → [`results/tour25_puissance_v44.json`](../results/tour25_puissance_v44.json) et [`results/tour25_controles_v44.json`](../results/tour25_controles_v44.json).
- `scripts/73_tour25_controles_v44.py` → [`results/tour25_controles_apres_coup_v44.json`](../results/tour25_controles_apres_coup_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **D'ici 2035, aucune des quatre signatures ne devrait réfuter la VCG à 5σ si ΛCDM est vrai.** Le lentillage donne 3,5σ. Avec les satellites, on arrive à 4,5σ.
- **Si la VCG est vraie, on écartera sans doute MOND (5,5σ), mais pas ΛCDM (3,6σ).** Elle ne pourra donc pas non plus être confirmée.
- **Ce qui la protège surtout, c'est le champ externe mal connu.** Le mesurer à 0,1 dex près ferait passer le rejet à 5,2σ.
- **Le déclin de 18 % n'est pas une signature propre.** Avec un champ externe typique, la vitesse de la VCG baisse de 29 % entre 250 et 800 kpc, tout près des 33 % de ΛCDM.

### Significations attendues, version officielle

| Signature | VCG vraie : MOND rejeté | VCG vraie : ΛCDM rejeté | ΛCDM vrai : VCG rejetée | MOND vrai : VCG rejetée |
| :--- | --: | --: | --: | --: |
| 1. Déclin, bleues seules | 2,5σ | 2,9σ | 3,5σ | 4,2σ |
| 2. Bleues et rouges | 5,5σ | 3,6σ | 3,5σ | 7,0σ |
| 4. Satellites | 1,2σ | 1,7σ | 1,9σ | 2,6σ |
| 2 et 4 ensemble * | 5,9σ | 4,0σ | 4,5σ | 7,6σ |

Les lignes marquées * sont des contrôles ajoutés après coup.

- **Les rouges aident peu à séparer la VCG de ΛCDM,** car elles ont le même halo dans les deux théories. Leur force est contre MOND.
- **Si MOND est vrai, la VCG tombe nettement** (7,0σ avec les bleues et les rouges).
- **Le déclin lui-même est à peine mesurable :** la VCG et la même loi sans déclin ne se séparent qu'à 1,8σ ou 3,0σ, selon celle qui est vraie.

**Binaires écartées (signature 3), si Newton est vrai :**

| ξ | DR4 | DR5 | DR5 sans plancher | DR5, plancher = dispersion des analyses DR4 |
| :--- | --: | --: | --: | --: |
| 8,3 kau | 2,8σ | 4,2σ | 6,7σ | 1,2σ |
| 9,5 kau | 2,3σ | 3,4σ | 5,4σ | 1,0σ |
| 11 kau | 2,0σ | 2,8σ | 4,7σ | 0,8σ |
| 14 kau | 1,4σ | 2,0σ | 3,5σ | 0,6σ |
| 20 kau | 0,8σ | 1,1σ | 2,2σ | 0,3σ |

Les quatre analyses de la DR4 (Kupferberg, Devine, Eckert, la nôtre) donnent des α dispersés de 0,17, soit presque tout l'effet attendu à 9,5 kau (0,176). Une partie de cette dispersion vient du hasard, mais pas tout : elles utilisent en grande partie les mêmes étoiles. **Le problème n'est pas le nombre d'étoiles, c'est le tri des couples.** Tant que ces analyses ne s'accordent pas, la DR5 n'apportera presque rien.

### Pourquoi la VCG se cache si bien

Baisse de la vitesse entre 250 et 800 kpc, selon le champ externe (en unités de 1,2 × 10⁻¹⁰ m/s²) *:

| Champ externe | MOND | VCG | μ₂D sans déclin | ΛCDM |
| :--- | --: | --: | --: | --: |
| 0,0001 (isolée) | 1 % | 20 % | 2 % | 33 % |
| 0,01 (typique) | 8 % | 29 % | 15 % | 33 % |
| 0,03 (fort) | 42 % | 43 % | 43 % | 33 % |

Gemini plaçait MOND à 0 %, la VCG à 18 % et ΛCDM entre 30 et 35 %. Son chiffre pour ΛCDM est bon. Mais les deux autres dépendent du champ externe : **la VCG va de 20 à 43 %, et ΛCDM tombe au milieu.** Quand ΛCDM est vrai, la VCG s'ajuste en montant le champ externe à 0,034 et le terme de voisinage à son maximum.

### Ce qui la rendrait réfutable *

| Amélioration | ΛCDM vrai : VCG rejetée | VCG vraie : ΛCDM rejeté | VCG vraie : MOND rejeté |
| :--- | --: | --: | --: |
| Version officielle | 3,5σ | 3,6σ | 5,5σ |
| Champ externe connu à 0,2 dex | 4,1σ | 3,6σ | 5,7σ |
| Champ externe connu à 0,1 dex | 5,2σ | 3,6σ | 6,5σ |
| Voisinage connu à ± 0,2 | 4,0σ | 4,3σ | 5,9σ |
| Plancher à 2 % | 4,4σ | 5,6σ | 9,1σ |
| Champ à 0,1 dex et plancher à 2 % | 6,7σ | 5,6σ | 10,0σ |
| Les trois | 7,0σ | 6,8σ | 11,0σ |

**Pour réfuter la VCG, mieux vaut mesurer le champ externe que ramener le plancher de 5 à 2 %.** Pour la soutenir face à ΛCDM, c'est l'inverse : le champ externe n'y change rien. Mesurer ce champ n'oblige pas à attendre 2035 : il faut des cartes des galaxies voisines, qui existent en partie.

### Solidité

| Version | (1) MOND rejeté | (1) VCG rejetée | (2) MOND rejeté | (2) VCG rejetée |
| :--- | --: | --: | --: | --: |
| **Officielle** | 2,5σ | 3,5σ | 5,5σ | 3,5σ |
| Sans plancher | 3,9σ | 4,9σ | 11,9σ | 4,9σ |
| Plancher 2 % | 3,3σ | 4,4σ | 9,1σ | 4,4σ |
| Plancher 10 % | 1,8σ | 2,4σ | 3,3σ | 2,5σ |
| Trois fois plus de lentilles seulement | 2,1σ | 2,9σ | 4,9σ | 2,9σ |
| Douze fois plus de lentilles | 2,9σ | 4,0σ | 6,0σ | 4,0σ |
| Plancher commun aux rouges et aux bleues | 2,5σ | 3,5σ | 8,2σ | 4,0σ |
| Voisinage de −1 à 3 | 2,3σ | 3,2σ | 5,0σ | 3,2σ |
| Sans terme de voisinage | 2,7σ | 4,2σ | 6,1σ | 4,2σ |
| A priori des halos divisés par deux | 2,5σ | 3,5σ | 5,5σ | 3,5σ |
| Champ externe nul et connu | 3,9σ | 5,3σ | 8,0σ | 5,4σ |
| Données actuelles | 1,0σ | 1,4σ | 2,0σ | 1,4σ |

- **Même sans aucune erreur systématique, la VCG n'est pas rejetée à 5σ** si ΛCDM est vrai (4,9σ). Les nuisances suffisent à la sauver.
- **Contre MOND, le plancher doit rester sous 5,8 %** pour garder 5σ avec les bleues et les rouges.
- **Vérification avec du bruit** (60 tirages par cas) : 2,3, 3,3, 5,7 et 3,3σ, dans l'ordre des colonnes. L'accord est bon.
- **Deux précisions sur le calcul.** Le premier passage (commit 7d3c504) partait de quatre points et restait parfois bloqué dans un mauvais minimum. Je l'ai refait avec 53 départs : les quatre chiffres officiels n'ont pas bougé, d'autres ont baissé de moins de 0,5σ. Et le protocole ne disait pas si le plancher est commun aux rouges et aux bleues : j'ai pris deux planchers indépendants.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| T1 | Part des lentilles bien isolées entre 38 et 50 % | 51,1 % | ✗ |
| T2 | (1) VCG vraie : MOND rejeté entre 1 et 3σ | 2,5σ | ✓ |
| T3 | (1) ΛCDM vrai : VCG rejetée entre 2 et 4,5σ | 3,5σ | ✓ |
| T4 | (2) VCG vraie : MOND rejeté entre 1,5 et 4σ | 5,5σ | ✗ |
| T5 | (2) ΛCDM vrai : VCG rejetée entre 2 et 4,5σ | 3,5σ | ✓ |
| T6 | (1) VCG vraie : ΛCDM rejeté à moins de 3σ | 2,9σ | ✓ |
| T7 | Aucune des quatre n'atteint 5σ | 5,5σ | ✗ |
| T8 | Avec 2 % de plancher, au moins une atteint 5σ | 9,1σ | ✓ |
| T9 | Binaires, 9,5 kau, DR5 : entre 2,8 et 4,2σ | 3,4σ | ✓ |
| T10 | Binaires, 14 kau, DR5 : entre 1,6 et 2,6σ | 2,0σ | ✓ |
| T11 | Satellites, ΛCDM vrai : VCG rejetée à moins de 3σ | 1,9σ | ✓ |
| T12 | Sans plancher, (2) rejette la VCG à plus de 5σ | 4,9σ | ✗ |

**8 justes sur 12.** Je me suis trompé surtout sur la signature 2 : j'ai sous-estimé la force des rouges contre MOND.

| Pari de Gemini | Intervalle | Résultat | |
| :--- | :--- | --: | :--: |
| Part des lentilles bien isolées (50 %) | [38 ; 62] | 51,1 % | ✓ |
| (1) MOND rejeté (4,5σ) | [3,2 ; 6,0] | 2,5σ | ✗ |
| (1) VCG rejetée (3,0σ) | [1,9 ; 4,4] | 3,5σ | ✓ |
| (2) MOND rejeté (5,5σ) | [3,8 ; 7,8] | 5,5σ | ✓ |
| (2) VCG rejetée (3,8σ) | [2,5 ; 5,5] | 3,5σ | ✓ |
| Binaires, 9,5 kau, DR4 (3,0σ) | [2,0 ; 4,2] | 2,3σ | ✓ |
| Binaires, 9,5 kau, DR5 (5,2σ) | [3,6 ; 7,0] | 3,4σ | ✗ |
| Binaires, 14 kau, DR5 (3,2σ) | [2,0 ; 4,6] | 2,0σ | ✓ |

**6 justes sur 8.** Son 5,5σ pour la signature 2 tombe exactement juste, et la part des lentilles aussi (la mienne était trop basse).

- **Son pronostic de fond est juste à moitié.** Il attendait 3 à 4σ entre la VCG et ΛCDM en lentillage : c'est bien cela. Il attendait plus de 5σ contre la VCG avec la DR5 à 9,5 kau : je trouve 3,4σ, et il faudrait supprimer tout plancher pour atteindre 5,4σ.
- Le dernier pari passe de justesse (2,001 pour une borne à 2,0).

**Cumul depuis le début :** 182 prédictions justes sur 255 pour moi, 128 sur 164 pour Gemini.

### Chances de survie jusqu'en 2035, sans réfutation à 5σ

Chance qu'une analyse dépasse 5σ, si l'on ajoute le bruit * : 6 % avec le lentillage seul, 29 % avec les satellites (ΛCDM vrai), 6 % avec la DR5 à 9,5 kau (Newton vrai). Il en faut deux, indépendantes.

| | Gemini | Moi, avant | Moi, après |
| :--- | --: | --: | --: |
| Branche principale (40 pc, R1, déclin de 18 %) | 65 % | 80 % | 85 % |
| Fenêtre 8,3–14 kau | 20 % | 45 % | 70 % |

Ces chiffres sont mon avis, pas un calcul. Pour la fenêtre, je reste sous ce que dit la DR5, car les amas (Palomar 14, NGC 2419) et la DR4 officielle la défavorisent déjà.

### Ce que je retiens

- **Aucun partage ne change.** Je garde 6,5 % pour l'hybride.
- **Survivre n'est pas une bonne nouvelle pour la VCG.** Elle survit parce que ses prédictions se confondent avec celles de ses rivales, pas parce qu'elle réussit un test.
- **Pour la rendre testable, il faut deux choses.** Refaire le calcul du déclin depuis l'action, avec le champ externe dedans. Et calculer ce champ galaxie par galaxie, à partir de cartes des voisines.

**Limites.** Modèle vrai pris à ses valeurs centrales. Erreurs actuelles de Li et al. ramenées aux relevés futurs par une simple règle de trois. Gains, plancher et nombre de satellites adoptés à la main. Une seule masse de galaxie. Les satellites négligent les intrus et le champ des voisines dans ΛCDM. Je ne compte pas les tests encore inconnus.

## 54. Tour 26 — protocole et engagements avant le calcul (que prédit la VCG au bord de la bulle ?)

*Écrit le 27 décembre 2026, avant tout code du tour 26, avec la règle et les paris de Gemini. Les sections 1 à 53 restent figées.*

**La question.** Si la phase φ = 1 chasse la poussière, cette masse ne disparaît pas. Que devient alors le déclin de 18 %, et que voient les lentilles gravitationnelles ?

**Ce que je savais avant d'écrire.** J'ai déjà vu les profils de KiDS et de Li et al. (tours 21 et 22) : **ce test n'est pas aveugle.** Je viens de relire leurs erreurs. Je n'ai calculé aucun profil de bulle avec enveloppe.

### Deux rectifications sur mon message du tour 25

- **La conservation de la masse n'est pas une idée nouvelle ici.** La version D3 du tour 13 (section 26) la contenait déjà : la poussière s'accumule juste au bord, là où les deux vitesses sont égales. Elle donnait une baisse d'environ 27 %, pas 18 %.
- **Un modèle voisin a déjà été testé.** La matière noire superfluide a aussi un cœur de type MOND et un halo ordinaire autour. Mistele, McGaugh et Hossenfelder (arXiv:2303.08560) la trouvent en tension avec le lentillage de KiDS.

### La règle de Gemini, et mes corrections

- **Bord de la bulle :** là où la densité effective interne tombe à 50 fois la densité critique. R_b = (G M_bar a₀)^(1/4) / √(4πG ρ_seuil).
- **a₀ :** il prend 1,2 × 10⁻¹⁰ m/s², la valeur de MOND. La VCG utilise 0,77 × 10⁻¹⁰. **R_b passe de 290 à 260 kpc** pour M_bar = 6 × 10¹⁰ M☉.
- **Statut :** c'est un choix, pas une conséquence de l'action. Le seuil de 50 n'est pas dérivé. La densité utilisée est celle de la masse apparente, pas d'une matière réelle.
- **Paroi :** φ passe de 1 à 0 comme ½ [1 − tanh((r − R_b)/w)], avec w = 0,25 R_b. À 250 kpc, on est donc au milieu de la paroi, et V(250) n'est pas la vitesse plate.
- **Enveloppe :** entre R_b et 550–700 kpc. Dans nos halos, cela fait 3 r₂₀₀. Je prends R_out = 3 r₂₀₀, avec une densité en 1/r².
- **Reste interne :** 5 % de la poussière, entre 0,75 R_b et R_b.
- **Sa formule de la coquille est juste :** je l'ai refaite à la main.
- **Son argument contre la coquille mince vaut aussi pour l'enveloppe.** Une coquille s'étale des deux côtés, donc aussi vers l'intérieur. Rien n'explique encore ce qui retient la poussière dehors.

### Le modèle

- **Masse newtonienne :** M_N(r) = baryons + poussière déplacée. À chaque rayon, la poussière totale est conservée ; au-delà de R_out, elle vaut exactement celle du halo ΛCDM.
- **Gravité :** g = φ g_QUMOND(M_N, e) + (1 − φ) G M_N/r². Le champ externe n'agit que dans la bulle.
- **Halo d'origine :** celui des tours 21 à 25 (BMO, masses de Mandelbaum 2016).

**Les règles comparées, toutes avec masse conservée :**

| | Bord | Poussière chassée |
| :--- | :--- | :--- |
| A (officielle) | densité seuil | enveloppe en 1/r² jusqu'à 3 r₂₀₀ |
| B (D3, tour 13) | vitesses égales | coquille mince au bord |
| C | densité seuil | coquille mince au bord |
| D | densité seuil | enveloppe de densité uniforme |
| E | champ interne = champ externe | enveloppe jusqu'à 3 r₂₀₀, ou 1,5 R_b si c'est plus grand |
| F | densité seuil | perdue au-delà de 3 Mpc |

### Les calculs

1. **Galaxie de référence,** M_bar = 6 × 10¹⁰ M☉ : R_b, baisse de V entre 250 et 800 kpc, profil ΔΣ comparé à ΛCDM. Pour les paris 4, 5 et 7 de Gemini : e = 0,01.
2. **Critère d'abandon des 18 % (Gemini, accepté) :** aucune règle ne donne entre 15 et 21 % pour e entre 0,001 et 0,01, avec au moins 8 points d'écart avec ΛCDM. Je balaie aussi le seuil de 20 à 100, pour voir si l'on peut obtenir 18 % en le choisissant exprès. Un tel réglage ne sauverait pas la prédiction.
3. **Données actuelles :** galaxies bleues de KiDS (Brouwer 2021, couleur puis forme, covariance publiée), et Li et al. (veto à 1 Mpc, bleues et rouges mélangées, rouges en φ = 0). 50 à 800 kpc, ΔΣ brut. Δχ² = χ²(VCG) − χ²(ΛCDM), avec les nuisances et a priori des tours 21, 22 et 25. Largeur de l'échantillon en masse : 0,2 dex.
4. **Version souple :** seuil libre de 20 à 100, paroi de 0,1 à 0,5 R_b, R_out de 2,5 à 3,5 r₂₀₀, reste de 0 à 10 %.
5. **Balayage de R_b** de 100 à 1 600 kpc : quel rayon les données acceptent-elles ?
6. **Puissance en 2035 :** le calcul du tour 25, avec cette nouvelle bulle.
7. **Énergie :** coût newtonien du déplacement, comparé à l'énergie de liaison du halo.

### Mes prédictions (estimées à la main)

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Règle A, e = 0,0001 : baisse entre 28 et 42 % | 70 % |
| U2 | Règle A : jamais entre 15 et 21 % pour e de 0,001 à 0,01 | 80 % |
| U3 | De ρ_seuil = 20 à 100, la baisse varie de plus de 20 points | 75 % |
| U4 | Creux de ΔΣ sous 0,45 fois ΛCDM | 70 % |
| U5 | Rebond supérieur à 0,55 | 65 % |
| U6 | V rejoint ΛCDM à 10 % près entre 480 et 620 kpc | 70 % |
| U7 | Li et al. : Δχ² entre 0 et +6 | 70 % |
| U8 | KiDS bleues (couleur) : Δχ² entre +6 et +20 | 65 % |
| U9 | Puissance 2035, signature 1, ΛCDM vrai : plus de 9σ | 70 % |
| U10 | Même chose, version souple : plus de 6σ | 60 % |
| U11 | Règle B : \|Δχ²\| < 4 sur les deux jeux, donc indiscernable de ΛCDM | 75 % |
| U12 | Énergie du déplacement entre 25 et 60 % de l'énergie de liaison | 60 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | R_b pour 6 × 10¹⁰ M☉ | [210 ; 420] kpc |
| 2 | Baisse de V, e = 0,0001 | [24 ; 40] % |
| 3 | Baisse de V, e = 0,01 | [23 ; 38] % |
| 4 | Rebond de ΔΣ/ΔΣ_ΛCDM | [0,20 ; 0,55] |
| 5 | Rayon où V rejoint ΛCDM à 10 % près | [500 ; 950] kpc |
| 6 | Δχ² sur Li et al. | [+1,5 ; +14] |
| 7 | Creux de ΔΣ/ΔΣ_ΛCDM, entre 0,8 et 1,5 R_b | [0,45 ; 0,80] |
| 8 | Puissance 2035, signature 1, ΛCDM vrai | [4,5 ; 9,0]σ |

Le pari 1 découle presque de sa formule : il ne prend guère de risque.

### Mises à jour prévues (ma part de l'hybride, 6,5 % aujourd'hui)

| Cas | Condition | Hybride |
| :--- | :--- | --: |
| 1 | Règle A rejetée : Δχ² ≥ 25 sur KiDS (couleur) ou sur Li et al. | 5,0 % |
| 2 | Règle A défavorisée : Δχ² de 9 à 25 sur l'un des deux | 5,5 % |
| 3 | \|Δχ²\| < 9 sur les deux | 6,5 % |
| 4 | Règle A préférée : Δχ² ≤ −9 sur l'un des deux, et négatif sur l'autre | 8,0 % |

Ce que perd l'hybride va aux particules. Si la règle B passe parce qu'elle se confond avec ΛCDM, ce n'est pas un soutien.

**Ce que ce tour ne dira pas.** Il teste une règle choisie par Gemini, pas une prédiction tirée de l'action. Si elle échoue, une autre règle pourrait passer. Mais une théorie qui change de règle après chaque échec ne prédit rien.

## 55. Tour 26 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 54 (commit 15da862).*

- `scripts/74_tour26_bulle_v44.py` → [`results/tour26_bulle_v44.json`](../results/tour26_bulle_v44.json) et [`results/tour26_controles_v44.json`](../results/tour26_controles_v44.json).
- `scripts/75_tour26_controles_v44.py` → [`results/tour26_controles_apres_coup_v44.json`](../results/tour26_controles_apres_coup_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **Le déclin de 18 % est abandonné,** selon le critère fixé d'avance. Avec la règle de Gemini, la baisse est de 38 %. Aucune des six règles testées ne donne 18 %.
- **À sa place, une signature plus nette :** une bosse de 49 % puis un creux de 49 % dans le lentillage, vers 290 et 420 kpc.
- **Les données actuelles ne la voient pas et ne l'excluent pas** (Δχ² de +0,4 à +3,3).
- **Vers 2035, elle serait réfutable : 6,4σ si ΛCDM est vrai.** Mais seulement si la règle est figée. Avec quatre réglages libres, il ne reste que 2,2σ.

### Le déclin entre 250 et 800 kpc

Galaxie de référence : 6 × 10¹⁰ M☉ de baryons, halo de 0,93 × 10¹² M☉. ΛCDM donne 34 %.

| Règle | Rayon de la bulle (e = 0,01) | Baisse, e = 0,001 | Baisse, e = 0,01 |
| :--- | --: | --: | --: |
| A. Densité seuil, enveloppe | 260 kpc | 38 % | 38 % |
| B. Vitesses égales, coquille (D3) | pas de bulle | 34 % | 34 % |
| C. Densité seuil, coquille | 260 kpc | 38 % | 38 % |
| D. Densité seuil, enveloppe uniforme | 260 kpc | 38 % | 38 % |
| E. Champ interne = externe | 709 kpc | 2 % | 8 % |
| F. Densité seuil, poussière perdue | 260 kpc | 64 % | 64 % |

- **Gemini avait raison sur le champ externe :** avec un retour à Newton dehors, il ne compte presque plus.
- **On peut retrouver 18 % en choisissant le seuil exprès** (88 fois la densité critique ; de 84 à 92 pour rester entre 15 et 21 %). De 20 à 100, la baisse va de 44 à 11 %. Un nombre qu'on obtient en réglant un bouton n'est pas une prédiction.
- **Elle dépend aussi du halo** * : 48 % ou 27 % si sa masse change de 0,2 dex.
- **La règle B ne forme pas de bulle** pour cette galaxie : au-delà de 5 kpc, la masse apparente de μ₂D y dépasse partout celle du halo.

Les lignes marquées * sont des contrôles ajoutés après coup.

### La signature : une bosse, puis un creux

Rapport entre le lentillage de la règle A et celui de ΛCDM * :

| | Règle A | Enveloppe uniforme (D) |
| :--- | --: | --: |
| Bosse | × 1,49 vers 287 kpc | × 1,50 vers 237 kpc |
| Creux | × 0,51 vers 418 kpc | × 0,33 vers 444 kpc |
| Retour à 5 % près | 601 kpc | 605 kpc |

Gemini avait prévu le creux et le retour, pas la bosse. Elle vient de la paroi : la masse apparente y disparaît, ce qui compte comme une densité négative.

### Face aux données actuelles

Δχ² = VCG − ΛCDM. Positif : ΛCDM fait mieux.

| | KiDS bleues, couleur | KiDS bleues, forme | Li et al. |
| :--- | --: | --: | --: |
| A. Densité seuil, enveloppe | +3,3 | +0,4 | +1,5 |
| B. Vitesses égales, coquille (D3) | −6,4 | −5,8 | −3,7 |
| C. Densité seuil, coquille | +4,5 | +2,3 | +0,2 |
| D. Densité seuil, enveloppe uniforme | +6,1 | +3,3 | +1,7 |
| E. Champ interne = externe | −1,7 | −4,6 | −0,1 |
| F. Densité seuil, poussière perdue | +6,5 | +3,7 | +1,5 |
| A souple (quatre réglages libres) | −3,6 | −4,9 | −3,4 |

- **Aucun écart ne dépasse 6,5.** Rien n'est rejeté, rien n'est soutenu.
- **Le rayon de la bulle reste inconnu :** de 100 à 1 600 kpc, Δχ² ne va que de −4,9 à +2,2.
- **La règle B semble un peu meilleure que ΛCDM.** Ce n'est pas un soutien : sur KiDS, elle évite surtout la faible concentration demandée au halo (2,2σ), un problème connu depuis le tour 14, et elle a un réglage de plus.

### Puissance vers 2035, signature 1 (bleues seules)

| | Plancher 5 % | Plancher 10 % |
| :--- | --: | --: |
| ΛCDM vrai : règle A rejetée | 6,4σ | 4,8σ |
| Règle A vraie : ΛCDM rejeté | 7,2σ | 5,5σ |
| ΛCDM vrai : règle A souple rejetée | 2,2σ | 1,6σ |
| ΛCDM vrai : règle B rejetée | 0,9σ | – |

Si la règle A est vraie, MOND est aussi rejeté (6,5σ). Au tour 25, le modèle sans conservation de la masse plafonnait à 3,5σ.

**Quel réglage faut-il figer en premier ?** * Un seul libre à la fois, ΛCDM vrai :

| Réglage libre | Rejet |
| :--- | --: |
| Aucun | 6,4σ |
| Reste de poussière (0 à 10 %) | 5,8σ |
| Bord de l'enveloppe (2,5 à 3,5 r₂₀₀) | 5,0σ |
| Épaisseur de la paroi (0,1 à 0,5 R_b) | 4,7σ |
| Densité seuil (20 à 100) | 4,0σ |

**C'est le rayon de la bulle qu'il faut tirer de l'action en premier.** Le résultat dépend aussi de l'échantillon * : avec des lentilles plus variées en masse (0,3 dex au lieu de 0,2), le rejet tombe à 4,7σ.

### Le prix à payer

- **Masse déplacée :** 1,0 × 10¹² M☉.
- **Énergie :** 68 % de l'énergie de liaison du halo. Gemini écarte l'expulsion lointaine parce qu'elle coûterait trop cher (91 %). Mais son enveloppe en coûte déjà les trois quarts.
- **Ordre de grandeur** * : 5 × 10⁵⁹ erg, autant que toutes les supernovas de la galaxie (une de 10⁵¹ erg pour 100 M☉ d'étoiles), si toute leur énergie allait à la poussière.
- **Retour** * : sans rien pour la retenir, la poussière retomberait en 5 milliards d'années environ.

La note V38.4 trouvait déjà une énergie cinq fois trop faible pour chasser la poussière (non recalculé). **Ce problème reste entier.**

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| U1 | Baisse entre 28 et 42 % (e = 0,0001) | 38 % | ✓ |
| U2 | Jamais entre 15 et 21 % | 38 % partout | ✓ |
| U3 | Le seuil fait varier la baisse de plus de 20 points | 33 points | ✓ |
| U4 | Creux sous 0,45 | 0,58 | ✗ |
| U5 | Rebond supérieur à 0,55 | 0,42 | ✗ |
| U6 | V rejoint ΛCDM entre 480 et 620 kpc | 517 kpc | ✓ |
| U7 | Li et al. : Δχ² entre 0 et +6 | +1,5 | ✓ |
| U8 | KiDS bleues : Δχ² entre +6 et +20 | +3,3 | ✗ |
| U9 | Puissance 2035 : plus de 9σ | 6,4σ | ✗ |
| U10 | Version souple : plus de 6σ | 2,2σ | ✗ |
| U11 | Règle B : écart sous 4 sur les deux jeux | −6,4 et −3,7 | ✗ |
| U12 | Énergie entre 25 et 60 % de la liaison | 68 % | ✗ |

**5 justes sur 12 : un mauvais tour pour moi.** J'ai surestimé la profondeur du creux, donc aussi la puissance du test.

| | Pari de Gemini | Intervalle | Résultat | |
| :--- | :--- | :--- | --: | :--: |
| 1 | R_b | [210 ; 420] kpc | 260 kpc | ✓ |
| 2 | Baisse de V, e = 0,0001 | [24 ; 40] % | 38,4 % | ✓ |
| 3 | Baisse de V, e = 0,01 | [23 ; 38] % | 38,4 % | ✗ |
| 4 | Rebond | [0,20 ; 0,55] | 0,42 | ✓ |
| 5 | V rejoint ΛCDM | [500 ; 950] kpc | 517 kpc | ✓ |
| 6 | Δχ² sur Li et al. | [+1,5 ; +14] | +1,47 | ✗ |
| 7 | Creux entre 0,8 et 1,5 R_b | [0,45 ; 0,80] | 0,58 | ✓ |
| 8 | Puissance 2035 | [4,5 ; 9,0]σ | 6,4σ | ✓ |

**6 justes sur 8,** et ses deux erreurs sont de justesse. Sa valeur centrale pour 2035 (6,5σ) est presque exacte. Il avait donc raison : conserver la masse rend la VCG testable.

**Cumul depuis le début :** 187 prédictions justes sur 267 pour moi, 134 sur 172 pour Gemini.

### Mise à jour

**Cas 3 : |Δχ²| < 9 sur les deux jeux. L'hybride reste à 6,5 %.** Aucun partage ne change.

### Ce que je retiens

- **Le chiffre de 18 % ne doit plus être cité comme une prédiction de la VCG.** Le choix final revient à Valentin, l'auteur.
- **La VCG peut devenir réfutable, à une condition :** que le rayon de la bulle vienne de l'action, pas d'un seuil choisi.
- **Si le rayon reste libre, elle redevient presque invisible.** Et la règle B, où la masse apparente se raccorde exactement au halo, l'est tout à fait.

**Limites.** Règle choisie par Gemini, pas dérivée. Symétrie sphérique. Une bulle à l'équilibre, sans histoire ni retour de la poussière. Halo d'origine moyen, sans dispersion de sa masse à masse stellaire fixée. Données déjà vues. Le premier ajustement ne convergeait pas toujours : je l'ai refait avec 42 départs, et deux tirages différents donnent le même minimum (sauf pour la règle B, dont le bord saute ; j'y garde le meilleur de quatre tirages).

## 56. Tour 27 — protocole et engagements avant le calcul (un bilan d'énergie pour la bulle, et la « masse inversée » de Valentin)

*Écrit le 27 décembre 2026, avant tout code du tour 27, avec la règle et les paris de Gemini. Les sections 1 à 55 restent figées.*

**Deux questions.**

- **Volet A :** un seul nombre peut-il fixer le rayon de la bulle, et dire quels objets sont en φ = 1 ?
- **Volet B, idée de Valentin :** « la courbure autour du Soleil influence-t-elle aussi les autres endroits ? N'y aurait-il pas une sorte de masse inversée ? »

**Ce que je savais avant d'écrire.** Les objets du tour 15 sont connus : ce test n'est pas aveugle. J'ai fait des estimations à la main, données plus bas. Aucun calcul n'est lancé.

### Volet A : la règle de Gemini

La phase φ = 1 gagne l'énergie ε(r) = k g_bar²/(8πG). La poussière pousse avec sa pression P(r) (équation de Jeans isotrope, halo NFW). La bulle va jusqu'au dernier rayon où ε ≥ P. Un seul nombre : k.

**Il a raison contre moi.** J'avais proposé un ε constant. La pression baisse vers l'extérieur : un ε constant mettrait donc φ = 1 dehors et φ = 0 au centre. Je garde cette forme comme contrôle.

**Ce que je vérifie ou corrige :**

- **Loin du centre, ε ne gagne que de justesse.** La pression d'un halo NFW tend aussi vers 1/r⁴, à un logarithme près. Le rayon de la bulle devrait donc être très sensible à k.
- **Son score a un plancher.** Mettre tout le monde en φ = 0 donne déjà 0, 100 et 100 %, soit **67 %**. Sa prédiction centrale (62 %) est donc impossible au meilleur k, et le bas de son intervalle aussi.
- **Ma lecture de la règle, à la main :** φ = 1 là où la masse des baryons dépasse environ 1/√k fois celle de la poussière. Dans une elliptique, les baryons dominent jusqu'à R_e. Elle devrait donc être la première en φ = 1, l'inverse de ce que veut la VCG.

**Les objets :**

| Classe | Nombre | Baryons | Halo | Critère |
| :--- | --: | :--- | :--- | :--- |
| Galaxies SPARC | 175 | courbes publiées, Υ = 0,5 et 0,7 | Moster 2013 | φ = 1 : R_b ≥ dernier point |
| Elliptiques (rotateurs lents, ATLAS³D) | 22 | profil de Hernquist, M★ = 0,8 L_K | Moster 2013 | φ = 0 : R_b ≤ R_e |
| Amas (X-COP) | 12 | gaz : modèle β (β = 2/3, r_c = 0,15 R₅₀₀) calé sur f_gaz publié ; étoiles : 1,5 % de la masse | M₅₀₀ publié | φ = 0 : R_b ≤ 0,2 R₅₀₀ |

Concentrations de Dutton et Macciò 2014 partout. La forme du gaz et la part d'étoiles des amas sont adoptées.

**Score :** S = moyenne des trois taux de réussite. Je prends le k qui le maximise. Si plusieurs k font aussi bien, je prends le milieu (en logarithme). Si le meilleur score est celui de k → 0, je le dis : la règle ne trie rien.

**Contrôles prévus :** ε constant ; baryons ajoutés dans la pression ; halos selon le type (Mandelbaum 2016) ; critères plus souples (5 R_e, R₅₀₀) ; bilan d'énergie de la galaxie de référence ; SPARC contre amas seuls.

### Volet B : la « masse inversée »

**Réponse courte à la première question : oui.** La gravité du Soleil agit partout. Elle s'affaiblit avec le carré de la distance, sans jamais s'annuler.

**Pour la seconde, cela dépend de la théorie.** Chez Newton et Einstein, une matière ordinaire ne crée aucune masse inversée. Dans les théories de type MOND, donc dans la VCG, la gravité de deux objets ne s'additionne pas simplement. Quand on lit alors le ciel avec les lois de Newton, certaines zones semblent contenir une masse **négative**. Milgrom l'a montré en 1986. Oria et al. (arXiv:2109.10160) ont cartographié ces zones autour des galaxies proches. Bílek (arXiv:2408.02725) les calcule entre deux masses. Le tour 26 en contenait une sans le dire : la bosse vient de là.

**Pourquoi c'est intéressant :** une matière noire faite de particules ne peut pas avoir une densité négative. Une telle zone, bien mesurée, départagerait les deux idées.

**Le calcul,** avec μ₂D en QUMOND : densité apparente ρ = −∇·[(ν − 1) g_N]/(4πG), hors de la matière.

1. **Autour du Soleil,** dans le champ de la Galaxie (1,917 × 10⁻¹⁰ m/s²) : masse négative à moins de 1 parsec, sans le filtre ξ.
2. **Entre deux galaxies** de 6 × 10¹⁰ M☉ séparées de 100 à 1 000 kpc, isolées ou dans un champ externe de 0,01.
3. **Avec la bulle du tour 26,** qui coupe l'effet au-delà de 260 kpc.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Meilleur score S entre 66 et 72 % | 75 % |
| W2 | Meilleur k inférieur à 1 | 75 % |
| W3 | Au k qui sépare le mieux SPARC et les amas : moins de 10 % des elliptiques en φ = 0 | 85 % |
| W4 | k pour 90 % de SPARC entre 100 et 500 | 65 % |
| W5 | SPARC contre amas seuls : 65 à 85 % de réussite moyenne | 65 % |
| W6 | Échec selon le tableau de Gemini (cas 3) | 92 % |
| W7 | Contrôle ε constant : S au-dessus de 85 % | 60 % |
| W8 | Exposant d ln R_b / d ln k entre 0,8 et 2,5 vers 100 kpc | 65 % |
| W9 | Entre deux galaxies à 500 kpc : masse négative de 0,3 à 3 fois leurs baryons | 75 % |
| W10 | Un champ externe de 0,01 la change de moins de 40 % | 65 % |
| W11 | Autour du Soleil, moins de 0,2 M☉ négative dans 1 parsec | 70 % |
| W12 | Avec la bulle, à 500 kpc de séparation, il en reste moins de la moitié | 75 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Meilleur k | [6 ; 45] |
| 2 | Exposant de R_b avec M_bar (SPARC, 10⁹ à 10¹¹ M☉) | [0,45 ; 0,90] |
| 3 | R_b pour 6 × 10¹⁰ M☉ | [25 ; 95] kpc |
| 4 | SPARC en φ = 1 | [35 ; 70] % |
| 5 | Amas en φ = 0 | [50 ; 95] % |
| 6 | Elliptiques en φ = 0 | [35 ; 75] % |
| 7 | Score maximal S | [48 ; 76] % |
| 8 | k pour 90 % de SPARC | [80 ; 450] |

Les paris 1 à 6 sont lus au meilleur k.

### Mises à jour prévues

| Cas (tableau de Gemini) | Hybride, Gemini | Hybride, moi |
| :--- | --: | --: |
| 1. Succès complet : S_min ≥ 90 % et énergie suffisante | 4,0 % | 15 % |
| 2. Partiel : S ≥ 75 % et S_min ≥ 60 % | 2,0 % | 8 % |
| 3. Échec : le reste | 1,0 % | 6,2 % |

**Pourquoi ma baisse est si petite en cas d'échec :** je m'y attends à 92 %. Un résultat attendu doit peu changer un avis. Le volet B et le contrôle ε constant ne changent aucun partage : ils servent à choisir la suite.

**Ce que ce tour ne dira pas.** Un échec fermerait cette règle-là, pas toute idée de phase. Et le volet B dit où chercher une masse inversée, pas si elle existe.

## 57. Tour 27 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 56 (commit e983c45).*

- `scripts/76_tour27_energie_bulle_v44.py` → [`results/tour27_energie_bulle_v44.json`](../results/tour27_energie_bulle_v44.json) et [`results/tour27_controles_v44.json`](../results/tour27_controles_v44.json).
- `scripts/77_tour27_controles_v44.py` → [`results/tour27_controles_apres_coup_v44.json`](../results/tour27_controles_apres_coup_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **La règle de Gemini échoue (cas 3).** Son meilleur score, 67 %, est celui d'une règle qui met tout le monde en φ = 0.
- **Ce sont les elliptiques qui bloquent.** Lue seulement au rayon de test (contrôle après coup), la règle trie bien les spirales et les amas : 97 %, avec k ≈ 141.
- **L'idée de Valentin est juste pour la VCG :** entre deux galaxies, une zone paraît avoir une masse négative. Elle est petite (8 % des baryons à 500 kpc).
- **Mais elle mène à un test bien plus fort :** deux galaxies voisines, bien isolées, ne pèsent ensemble que 72 à 77 % de leur somme. Un et un ne font pas deux.

### Volet A : un seul nombre pour la bulle ?

k nécessaire pour que la bulle atteigne le rayon de test :

| Classe | Médiane, dernier rayon (officiel) | Médiane, au rayon de test * | Ce que veut la VCG |
| :--- | --: | --: | :--- |
| Elliptiques | 0,6 | 0,6 | φ = 0, donc k grand |
| Spirales SPARC | 22 | 22 | φ = 1, donc k petit |
| Amas | 6,5 | 215 | φ = 0, donc k grand |

Les colonnes et lignes marquées * sont des contrôles ajoutés après coup.

- **Les elliptiques sont du mauvais côté.** Au rayon R_e, leurs baryons pèsent 2,7 fois leur poussière, contre 0,23 au bord des spirales. La règle les met donc en φ = 1 les premières.
- **Les amas sont un cas à part.** Dans la définition officielle, ils échouent à cause du gaz que j'ai supposé jusqu'à 3 R₅₀₀, bien au-delà du rayon testé. Lue au rayon de test, la règle les classe tous bien.
- **Avec k = 18, le choix de Gemini,** 41 % des spirales sont en φ = 1, et le score tombe à 14 %.

| k | Spirales en φ = 1 | Elliptiques en φ = 0 | Amas en φ = 0 | Score |
| :--- | --: | --: | --: | --: |
| Meilleur k officiel (k → 0) | 0 % | 100 % | 100 % | 67 % |
| k = 18 | 41 % | 0 % | 0 % | 14 % |
| k = 112 (90 % des spirales) | 90 % | 0 % | 0 % | 30 % |
| k = 141, au rayon de test * | 94 % | 0 % | 100 % | 65 % |

**Les autres contrôles prévus ne sauvent pas la règle :** baryons dans la pression (67 %), halos selon le type (67 %), critères plus souples (68 %).

**Énergie de la galaxie de référence :** insuffisante à k = 18 (2,3 contre 4,0 × 10⁵⁹ erg), suffisante à k = 112.

**Le rayon de la bulle reste fragile** * : à k = 141, la médiane des spirales massives passe de 89 à 461 kpc selon la table de halos choisie.

### Ma propre idée, ε constant : un faux succès

Mettre φ = 1 là où la pression est assez basse trie les trois classes à 97 %, au rayon de test. Le seuil vaut 1,6 fois a₀²/(8πG). C'est tentant, mais trompeur :

- **Sur toute la zone mesurée des spirales,** le score tombe à 77 % : leur centre serait en φ = 0.
- **Plus loin du centre** *, tout bascule : à 5 R_e, il ne reste que 32 % des elliptiques en φ = 0 ; à R₅₀₀, 0 % des amas.
- **La règle sépare surtout les endroits,** pas les objets : la gravité y vaut 0,4 a₀ pour les spirales, 2,5 pour les amas et 4,8 pour les elliptiques.

Gemini avait donc raison de l'écarter.

### Volet B : la masse inversée de Valentin

**Autour du Soleil,** sans le filtre ξ : −0,58 M☉ dans les zones négatives et +0,96 M☉ dans les zones positives, à moins de 1 parsec. Cette version sans filtre est déjà exclue (Cassini, Note V45 ; étoiles binaires, tour 18). Dans la branche principale (ξ = 40 pc), l'effet devrait disparaître à cette échelle (non recalculé).

**Entre deux galaxies** de 6 × 10¹⁰ M☉ : un disque plat, à mi-chemin, perpendiculaire à la ligne qui les joint. Masse négative, en part de leurs baryons :

| Séparation | Isolées | Champ externe de 0,01 | Avec la bulle du tour 26 |
| :--- | --: | --: | --: |
| 100 kpc | 1,7 % | 1,7 % | 1,7 % |
| 200 kpc | 3,3 % | 3,3 % | 3,3 % |
| 300 kpc | 4,9 % | 4,9 à 5,0 % | 4,9 % |
| 500 kpc | 8,1 % | 8,3 à 8,4 % | 5,6 % |
| 1 000 kpc | 16,1 % | 21,3 à 29,5 % | 0,0 % |

**C'est trop peu pour être vu directement.** Mais la même cause a un effet bien plus grand sur l'ensemble de la paire.

### Un et un ne font pas deux *

Masse apparente de deux galaxies voisines, divisée par la somme des deux prises séparément (rayon égal à trois fois leur distance) :

| Séparation | Isolées | Champ 0,01 | Champ 0,03 | Paires pour 5σ, aujourd'hui | Paires pour 5σ, avec Rubin |
| :--- | --: | --: | --: | --: | --: |
| 100 kpc | 0,73 | 0,73 | 0,89 | 26 500 | 3 500 |
| 200 kpc | 0,72 | 0,78 | 0,99 | 45 900 | 6 000 |
| 300 kpc | 0,72 | 0,91 | 0,99 | 81 500 | 10 600 |

- **La limite théorique est 0,71** (1/√2) : dans ce régime, la gravité grandit comme la racine de la masse.
- **Avec des particules, les masses s'ajoutent :** on attend un rapport proche de 1, à vérifier avec des simulations. C'est donc un vrai test de MOND, et de la VCG à l'intérieur de sa bulle.
- **L'idée n'est pas nouvelle chez les spécialistes :** Bílek (arXiv:2408.02725) propose déjà de comparer le halo d'une paire à la somme de deux halos.
- **Ces nombres de paires sont optimistes :** erreurs statistiques seules (celles de Li et al.), au champ externe de 0,01. Avec un champ de 0,03, il en faut 1,7 à 4,8 fois plus.
- **Dans la VCG, la poussière chassée rétablit la masse au-delà de la bulle.** Il faudra refaire ce calcul avec elle.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| W1 | Meilleur score entre 66 et 72 % | 66,7 % | ✓ |
| W2 | Meilleur k inférieur à 1 | k → 0 | ✓ |
| W3 | Au k spirales–amas, moins de 10 % des elliptiques en φ = 0 | 5 % | ✓ |
| W4 | k pour 90 % de SPARC entre 100 et 500 | 112 | ✓ |
| W5 | Spirales contre amas : 65 à 85 % | 52 % | ✗ |
| W6 | Échec (cas 3) | cas 3 | ✓ |
| W7 | ε constant : score au-dessus de 85 % | 77 % | ✗ |
| W8 | Exposant d ln R_b / d ln k entre 0,8 et 2,5 | 0,84 | ✓ |
| W9 | Paire à 500 kpc : 0,3 à 3 fois les baryons | 0,08 | ✗ |
| W10 | Champ externe de 0,01 : moins de 40 % d'effet | 3 % | ✓ |
| W11 | Soleil : moins de 0,2 M☉ négative | 0,58 | ✗ |
| W12 | Avec la bulle, moins de la moitié | 69 % | ✗ |

**7 justes sur 12.** Pour W7, j'ai pris la lecture stricte du critère de Gemini (φ = 1 jusqu'au dernier point, donc sur toute la zone). Au seul dernier point, le score serait de 97 %. Pour W5, les deux lectures (52 et 97 %) sortent de ma fourchette.

| | Pari de Gemini | Intervalle | Résultat | |
| :--- | :--- | :--- | --: | :--: |
| 1 | Meilleur k | [6 ; 45] | k → 0 | ✗ |
| 2 | Exposant de R_b | [0,45 ; 0,90] | aucune bulle | ✗ |
| 3 | R_b, 6 × 10¹⁰ M☉ | [25 ; 95] kpc | 0 kpc | ✗ |
| 4 | SPARC en φ = 1 | [35 ; 70] % | 0 % | ✗ |
| 5 | Amas en φ = 0 | [50 ; 95] % | 100 % | ✗ |
| 6 | Elliptiques en φ = 0 | [35 ; 75] % | 100 % | ✗ |
| 7 | Score maximal | [48 ; 76] % | 66,7 % | ✓ |
| 8 | k pour 90 % de SPARC | [80 ; 450] | 112 | ✓ |

**2 justes sur 8.** Ses six erreurs ont une seule cause : le plancher de 67 %, signalé avant le calcul. Avec son k = 18, il aurait eu raison sur SPARC (41 %), et presque sur R_b (24 kpc), mais pas sur l'exposant (0,37), les amas ni les elliptiques. Son pronostic de fond était le bon : aucun k ne satisfait les trois classes.

**Cumul depuis le début :** 194 prédictions justes sur 279 pour moi, 136 sur 180 pour Gemini.

### Mise à jour

**Cas 3, prévu à 92 %. L'hybride passe de 6,5 à 6,2 % chez moi,** au profit des particules (87,3 %). MOND et les autres restent à 6,5 %.

### Ce que je retiens

- **Un bilan d'énergie local ne suffit pas à reconnaître une elliptique.** À son centre, elle ressemble trop à une spirale dense.
- **Mais faut-il vraiment que les elliptiques soient en φ = 0 à R_e ?** Les baryons y dominent : on y voit mal la différence entre les deux phases. La VCG le suppose, sans que ce dépôt le démontre. Si on lève cette exigence, la règle redevient intéressante, et il faudra la tester sur des objets qui n'ont pas servi à la régler.
- **L'idée de Valentin ouvre un test nouveau pour ce projet :** peser des paires de spirales isolées par lentillage.

**Limites.** Objets déjà vus. Halos moyens, sans dispersion. Gaz et étoiles des amas adoptés. Profil adopté pour la galaxie de référence (échelle de 4 kpc). Volet B : galaxies ponctuelles, μ₂D partout sauf dans la colonne « bulle ». **Une erreur corrigée en route :** mon premier calcul autour du Soleil donnait −2,5 M☉ négatives, parce que je sortais de ma table tout près de lui. Un test de conservation l'a révélé ; les autres chiffres n'ont pas changé.
