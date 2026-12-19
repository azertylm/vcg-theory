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

*À ajouter après les calculs, sans modifier les sections 1 et 2.*
