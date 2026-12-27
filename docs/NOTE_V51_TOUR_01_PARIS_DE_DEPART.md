# Note V51 — Tour 1 : les paris de départ, et deux premiers calculs

[Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V52 →](NOTE_V52_TOUR_02_HALOS_DC14.md)

**En une phrase :** Premiers paris (particules : 75 %) et une conclusion sur SPARC, corrigée au tour 2.

*Sections 1, 2 et 3 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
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

