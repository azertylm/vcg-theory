# Note V60 — Tour 10 : dernier tour sur SPARC

[← V59](NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V61 →](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)

**En une phrase :** Les données restent du côté des halos ; μ₂D n'est pas exclue pour autant.

*Sections 20 et 21 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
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

