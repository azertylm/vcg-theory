# Note V61 — Tour 11 : énergie noire et c₂

[← V60](NOTE_V60_TOUR_10_CLOTURE_SPARC.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V62 →](NOTE_V62_TOUR_12_NEUTRINOS_AL_W0WA.md)

**En une phrase :** c₂ < 5,8 × 10⁻³ à 95 % ; préférence de 2,8σ, qui n'est pas propre à la VCG.

*Sections 22 et 23 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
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

