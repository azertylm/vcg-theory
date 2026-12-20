# Note V45 : test pré-enregistré de μ₂D contre Cassini (quadrupole Q₂ de l'effet de champ externe)

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Date :** 20 décembre 2026
**Statut :** travail exploratoire indépendant, assisté par IA, non relu par les pairs, aucune découverte revendiquée.
**Protocole :** les sections 1 à 8 sont pré-enregistrées sur GitHub (Commit 1) **avant** que le solveur existe et avant tout calcul sur μ₂D. La section 9 est remplie au Commit 2 ; aucun mot des sections 1 à 8 n'y est modifié.

---

## 1. Cadre physique et limites

- **Ce qu'on teste.** La loi phénoménologique μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)) (définition exacte lue dans `scripts/07_audit_v38.py`, fonction `mu2d`), supposée valable **partout dans le Système solaire**, sans filtre : c'est la limite ξ → 0 du cadre filtré de la V38.3.
- **Formulation.** QUMOND (Milgrom 2009, *MNRAS* 399, 474) : ∇²Φ = ∇·[ν(|∇Φ_N|/a₀) ∇Φ_N], avec ν(y) défini par x μ(x) = y et ν = x/y. Le champ galactique externe g_ext brise la symétrie sphérique autour du Soleil et produit, près du Soleil, un potentiel quadrupolaire δΦ = −(1/2) Q₂ r² (cos²θ − 1/3), θ mesuré depuis la direction du centre galactique (convention de Blanchet & Novak 2011 ; Q₂ > 0 = déformation allongée vers le centre galactique).
- **AQUAL contre QUMOND.** Blanchet & Novak (2011, *MNRAS* 412, 2530) traitent AQUAL ; Park et al. (2026) indiquent qu'AQUAL prédit un effet un peu plus grand que QUMOND. L'écart est d'ordre 1 : un excès net en QUMOND est donc un problème sérieux, sauf mécanisme d'écrantage supplémentaire non encore dérivé pour cette loi.
- **Limite de portée.** Un verdict EXCLU ici vise μ₂D prise comme loi universelle non filtrée. Il ne tranche pas le cadre filtré de la V38.3, dont le résultat propre (ξ ≥ 5,2 kau à 2σ, formule Q₂ ≃ GM☉ x_e μ′(x_e)/(15 ξ³), `scripts/07_audit_v38.py`) reste « non recalculé » ici.
- μ₂D n'est pas dérivée (Note V42) : ce test ne la dérive pas et ne lève aucun problème ouvert.

## 2. Paramètres gelés et contrôles de sensibilité

| Paramètre | Valeur | Statut |
|---|---|---|
| a₀ | **0,77 × 10⁻¹⁰ m/s²** | principal, gelé (Protocole V41, `constants.yaml`) |
| a₀ (contrôles) | 1,20 × 10⁻¹⁰ ; 0,89 × 10⁻¹⁰ ; 1,22 × 10⁻¹⁰ m/s² | sensibilité ; 1,20 demandé, 0,89 (sans EFE) et 1,22 (avec EFE) sont les a₀ de μ₂D du tour 4 de la Note V44 |
| g_ext (champ total de la Voie lactée au Soleil) | **2,32 × 10⁻¹⁰ m/s²** nominal | Gaia EDR3, (2,32 ± 0,16) × 10⁻¹⁰ (Klioner et al. 2021, arXiv:2012.02036) ; valeur déjà dans `constants.yaml` |
| g_ext, plage de sensibilité | −25 % : 1,74 × 10⁻¹⁰ ; +25 % : 2,90 × 10⁻¹⁰ | la valeur 1,917 × 10⁻¹⁰ de la V38.0 (`constants.yaml`) est dans la plage ; elle est calculée en plus |
| GM☉ | 1,32712440018 × 10²⁰ m³/s² | valeur de `scripts/07_audit_v38.py` |
| Orbite de référence | Saturne, r = 9,54 UA | demandé ; `constants.yaml` porte 9,58 UA (demi-grand axe) : l'écart est sans effet sur le verdict |
| Dépendance radiale | r de 1 UA à 30 UA | contrôle |

**Traitement de g_ext en QUMOND.** g_ext est le champ total observé. Le champ newtonien externe g_N,ext = e_N a₀ s'en déduit par ν(e_N) e_N = g_ext/a₀, soit e_N = x_e μ(x_e) avec x_e = g_ext/a₀. (Même construction que Park et al. 2026 : a_e = 2,32 × 10⁻¹⁰ avec a₀ = 1,02 × 10⁻¹⁰ donne e_N ≈ 1,64.)

## 3. Sources des bornes, et ce qui a été vérifié

| Borne | Valeur | Vérification (20 décembre 2026) |
|---|---|---|
| **Principale :** Park, Hees, Famaey, Desmond, Durakovic (2026), arXiv:2602.17884, *Phys. Rev. D* (DOI 10.1103/r7n8-kw38), « All Data » | Q₂ = (1,6 ± 1,8) × 10⁻²⁷ s⁻² (1σ) | lu dans le résumé de l'article ; même valeur que `constants.yaml` (`cassini_q2_2026_s2`, `cassini_q2_2026_sigma_s2`) |
| **Secondaire :** Hees, Folkner, Jacobson, Park (2014), *Phys. Rev. D* 89, 102002, arXiv:1402.6950 | Q₂ = (3 ± 3) × 10⁻²⁷ s⁻² | lu dans le résumé de l'article ; même valeur que `constants.yaml` (`cassini_q2_limit_1sigma_s2`) |
| Éphémérides : Pitjev & Pitjeva (2013), *Astron. Lett.* 39, 141, arXiv:1306.5534 | ρ_dm < 1,1 × 10⁻²⁰ g/cm³ à l'orbite de Saturne | lu dans le résumé ; même valeur que `constants.yaml` (`dark_density_max_g_cm3`) |
| Étalon de calibration (AQUAL) : Blanchet & Novak (2011), Table 1, g_e = 1,9 × 10⁻¹⁰, a₀ = 1,2 × 10⁻¹⁰ | μ₁ : 3,8 × 10⁻²⁶ ; μ₂ : 2,2 × 10⁻²⁶ ; μ_exp : 3,0 × 10⁻²⁶ ; μ_TeVeS : 4,1 × 10⁻²⁶ s⁻² | lu dans le texte de l'article (arXiv:1010.1349) |
| Étalon de calibration (QUMOND) : Park et al. (2026), Éqs. 9a–9b | forme RAR/McGaugh (δ = γ = 1), a₀ = 1,02 × 10⁻¹⁰, a_e = 2,32 × 10⁻¹⁰, e_N = 1,643 : Q₂ = 3,387 × 10⁻²⁶ s⁻² (3,411 × 10⁻²⁶ avec terme de densité surfacique, non utilisé ici) | lu sur la page de l'article ; les formules sont recoupées au Commit 2 par le solveur indépendant |

Formule QUMOND publiée (Park et al. 2026, Éqs. 9a–9b, d'après Milgrom 2009), avec R_M = √(GM☉/a₀), v² = R_M/r et ξ = cos θ : Q₂ = −(3 a₀ / 2 R_M) q, q = (3/2) ∫₀^∞ dv ∫₋₁¹ dξ (ν − 1) e_N [3ξ − 5ξ³ + v²(1 − 3ξ²)], avec ν évalué en √(e_N² + v⁴ + 2 e_N v² ξ). Elle sert de contrôle, pas de définition : le solveur du Commit 2 est écrit séparément.

Aucune constante observationnelle n'est introduite sans source : toute valeur absente de ce tableau ou de `constants.yaml` est marquée « non vérifiée ».

## 4. Observables testées

1. **Quadrupole Q₂** (s⁻²) au Soleil, face à la borne Cassini. Écart en σ : n_σ = |Q₂(μ₂D) − 1,6 × 10⁻²⁷| / 1,8 × 10⁻²⁷ (principal) ; |Q₂ − 3 × 10⁻²⁷| / 3 × 10⁻²⁷ (secondaire, Hees 2014).
   Seuils équivalents sur Q₂ positif : 2σ à 5,2 × 10⁻²⁷ et 3σ à 7,0 × 10⁻²⁷ (principal) ; 2σ à 9 × 10⁻²⁷ et 3σ à 1,2 × 10⁻²⁶ (secondaire).
2. **Déviation radiale monopolaire** δg_r/g_N = ν(y) − 1 à 9,54 UA, y = GM☉/(a₀ r²) (champ du Soleil seul), et la densité fantôme correspondante ρ_ph = (M☉/4π r²) · d(ν − 1)/dr, comparée à 1,1 × 10⁻²⁰ g/cm³ (Pitjev & Pitjeva 2013). Compatible si ρ_ph est inférieure à cette borne.

## 5. Prédictions chiffrées a priori

Écrites avant tout calcul sur μ₂D, par analogie avec des résultats publiés et par mise à l'échelle.

- **P1. Q₂(μ₂D) à a₀ gelé, g_ext nominal : ≈ 2 × 10⁻²⁶ s⁻², plage plausible 8 × 10⁻²⁷ à 5 × 10⁻²⁶, signe positif.** Raisonnement : la forme RAR/McGaugh donne 3,4 × 10⁻²⁶ en QUMOND avec a₀ = 1,02 × 10⁻¹⁰ (Park et al. 2026) ; Q₂ ∝ a₀^(3/2)/√(GM☉) × q(e_N), d'où un facteur (0,77/1,02)^(3/2) ≈ 0,66, et μ₂D, ajustée sur les mêmes données que la loi RAR, a une zone de transition voisine (ν − 1 ≈ 0,4 à g_N ≈ 1,6 × 10⁻¹⁰ m/s² pour les deux).
- **P2. La queue asymptotique ne décide pas de Q₂.** 1 − μ₂D(x) = (1 + √(2x)) e^(−√(2x)) décroît de façon exponentielle, ce qui supprime la déviation radiale à Saturne, mais Q₂ est fixé par la zone de transition (r de l'ordre de R_M ≈ 9 000 UA, où g_N est de l'ordre de a₀ et du champ externe). Une décroissance rapide en champ fort ne protège donc pas de l'excès de Q₂ : la forme RAR/McGaugh, elle aussi exponentielle, donne un excès net.
- **P3. Sensibilité.** Q₂ reste dans un facteur 3 de sa valeur nominale sur la plage de ±25 % en g_ext ; à a₀ = 1,20 × 10⁻¹⁰ il est environ 1,5 à 2 fois plus grand (Q₂ ∝ a₀^(3/2) à e_N fixé), soit 3 × 10⁻²⁶ à 4 × 10⁻²⁶.
- **P4. Déviation radiale :** ν(y) − 1 à 9,54 UA sous 10⁻³⁰⁰ (au-dessous de la précision machine), ρ_ph sans conséquence ; compatible avec les éphémérides.
- **P5. Verdict attendu : EXCLU** (comme loi universelle non filtrée), n_σ central ≈ 10 (principal), et supérieur à 3 sur toute la plage de P1. La prédiction est réfutable : un Q₂ inférieur à 7,0 × 10⁻²⁷ en un point de la plage de g_ext la contredit.
- **P6. Calibration.** Le solveur reproduit : (a) Q₂ = 0 pour ν constant (test exact) ; (b) 3,387 × 10⁻²⁶ pour la forme RAR/McGaugh aux paramètres de Park et al. à 2 % près ; (c) pour μ₁ et μ₂ aux paramètres de Blanchet & Novak, un rapport QUMOND/AQUAL compris entre 0,5 et 1,1.

## 6. Règle mécanique de verdict (à a₀ = 0,77 × 10⁻¹⁰ gelé)

Évaluation aux trois valeurs g_ext = 1,74 ; 2,32 ; 2,90 × 10⁻¹⁰ m/s², avec la borne principale (Park et al. 2026).

- **EXCLU (comme loi universelle sans écrantage additionnel)** si n_σ > 3 aux trois valeurs de g_ext (c'est-à-dire |Q₂ − 1,6 × 10⁻²⁷| > 5,4 × 10⁻²⁷).
- **COMPATIBLE** si n_σ < 2 aux trois valeurs de g_ext **et** si la déviation radiale est compatible (observable 2).
- **TENSION / MARGINAL** dans tous les autres cas : entre 2σ et 3σ, ou verdict dépendant de la valeur de g_ext dans la plage de ±25 %.
- La borne secondaire (Hees 2014) et les a₀ de contrôle sont rapportés à côté. Si un contrôle donne un verdict différent du principal, le verdict principal reste officiel et la différence est signalée.
- Si la calibration de la section 5 (P6) échoue, le verdict n'est pas émis : le solveur est corrigé et l'incident consigné ; les valeurs de la section 5 ne changent pas.

## 7. Plan de calcul (annoncé, exécuté au Commit 2)

Script autonome `scripts/27_cassini_q2_qumond_v45.py` (numérotation dans la continuité des scripts 25 et 26 de la Note V44), test `tests/test_cassini_q2.py`, résultats `results/cassini_q2_v45.json`. Partie A : asymptotique de 1 − μ et ν − 1 de 10² à 10⁸ pour μ₁, μ₂, McGaugh et μ₂D (importée de `scripts/07_audit_v38.py`). Partie B : Q₂ par quadrature 2D (r, cos θ) du champ fantôme QUMOND, avec doublement de grille. Partie C : calibration (section 5, P6). Partie D : μ₂D.

## 8. Cahier des charges CMB (non calculable en l'état)

Aucun spectre C_ℓ n'est lancé ici, car les briques suivantes manquent :

1. **Action covariante.** La Note V42 donne une action explicite pour le Selle 1 mais pas une dérivation de μ₂D (voir CLAUDE.md, règle 14) : sans action dérivée, pas d'équations de fond ni de perturbations.
2. **Signe de σ** : ouvert.
3. **Limite post-newtonienne :** γ, β, α₁, α₂ non dérivés pour cette action.
4. **Vitesse tensorielle c_T :** compatibilité avec la borne GW170817 / GRB 170817A non vérifiée.
5. **Équations de fond et de perturbations** absentes ; croissance en φ = 0 newtonienne par hypothèse (CLAUDE.md, règle 3), non vérifiée avec un code de Boltzmann.
6. **Solveurs publics de référence pour l'étape suivante :** CLASS ; hi_class (théories scalaire-tenseur de Horndeski) ; code de perturbations AeST/RelMOND de Skordis & Złośnik (2021), cité dans la demande : à localiser et à vérifier avant tout usage.

## 9. Résultats et verdict

*(Rempli au Commit 2. Les sections 1 à 8 ne sont pas modifiées : leur empreinte est dans `tests/test_cassini_q2.py`. Script : `scripts/27_cassini_q2_qumond_v45.py` (≈ 10 s) ; résultats bruts : `results/cassini_q2_v45.json`.)*

### 9.1 Verdict mécanique : **EXCLU** (comme loi universelle non filtrée, sans écrantage additionnel)

À a₀ = 0,77 × 10⁻¹⁰ m/s² gelé, μ₂D donne en QUMOND un Q₂ positif, au-dessus de la borne Cassini à plus de 3σ aux trois valeurs de g_ext de la règle (section 6) :

| g_ext (10⁻¹⁰ m/s²) | e_N | Q₂ (10⁻²⁶ s⁻²) | n_σ (Park 2026) | n_σ (Hees 2014) |
|---|---|---|---|---|
| 1,74 (−25 %) | 1,417 | 2,626 | 13,7 | 7,8 |
| 1,917 (V38.0, hors règle) | 1,626 | 2,947 | 15,5 | 8,8 |
| **2,32 (Gaia, nominal)** | 2,119 | **3,642** | **19,3** | 11,1 |
| 2,90 (+25 %) | 2,860 | 4,541 | 24,3 | 14,1 |

Borne : Q₂ = (1,6 ± 1,8) × 10⁻²⁷ s⁻² (Park et al. 2026) ; contrôle (3 ± 3) × 10⁻²⁷ (Hees et al. 2014), même verdict EXCLU. Déviation radiale compatible (section 9.4), ce qui ne change pas le verdict.

### 9.2 Contrôles de sensibilité (hors règle de verdict)

| a₀ (10⁻¹⁰ m/s²) | Q₂ à g_ext = 1,74 | 2,32 | 2,90 (10⁻²⁶ s⁻²) |
|---|---|---|---|
| 0,77 (gelé) | 2,626 | 3,642 | 4,541 |
| 0,89 (V44, sans EFE) | 2,725 | 3,860 | 4,907 |
| 1,20 | 2,853 | 4,205 | 5,537 |
| 1,22 (V44, avec EFE) | 2,858 | 4,220 | 5,566 |

Aucun a₀ de la liste ne change le verdict (n_σ de 13,7 à 30,0 selon Park 2026). Q₂ varie peu avec a₀ parce que e_N change en sens inverse. Q₂(r) à 1, 9,54 et 30 UA est égal à Q₂(0) à 7 × 10⁻⁵ près : le quadrupole est constant dans le Système solaire interne et externe, comme attendu pour R_M ≈ 8 800 UA.

### 9.3 Calibration du solveur (réussie avant la lecture de μ₂D)

| Test | Résultat | Critère (section 5, P6) |
|---|---|---|
| ν constant : Q₂ | −3,8 × 10⁻³¹ s⁻² (valeur de référence 3,4 × 10⁻²⁶) | ≈ 0 : réussi |
| RAR/McGaugh, a₀ = 1,02 × 10⁻¹⁰, e_N = 1,643 | 3,3868 × 10⁻²⁶ (formule de Park/Milgrom : 3,3868 × 10⁻²⁶) ; publié 3,387 × 10⁻²⁶ ; écart 7 × 10⁻⁵ | 2 % : réussi |
| a_e = 2,32 × 10⁻¹⁰ inversé en e_N | e_N = 1,6433 (publié 1,643), Q₂ = 3,3873 × 10⁻²⁶ | cohérent |
| μ₁ (B&N : g_e = 1,9, a₀ = 1,2), QUMOND | 2,80 × 10⁻²⁶ ; AQUAL publié 3,8 × 10⁻²⁶ ; rapport 0,74 | 0,5 à 1,1 : réussi |
| μ₂ (idem) | 1,98 × 10⁻²⁶ ; AQUAL publié 2,2 × 10⁻²⁶ ; rapport 0,90 | 0,5 à 1,1 : réussi |
| Solveur contre formule indépendante | écart maximal 1 × 10⁻⁴ | — |

Convergence (doublement de la grille et élargissement du domaine de r) : écart inférieur à 5 × 10⁻⁵ pour tous les points, contre un seuil de 1 %.

### 9.4 Asymptotique et déviation radiale

Partie A (`x`, `y` de 10² à 10⁸) :

| x | 1 − μ₁ | 1 − μ₂ | 1 − μ McGaugh | 1 − μ₂D | log₁₀(ν₂D − 1) |
|---|---|---|---|---|---|
| 10² | 9,9 × 10⁻³ | 5,0 × 10⁻⁵ | 4,5 × 10⁻⁵ | 1,1 × 10⁻⁵ | −5,0 |
| 10³ | 1,0 × 10⁻³ | 5,0 × 10⁻⁷ | 1,9 × 10⁻¹⁴ | 1,7 × 10⁻¹⁸ | −17,8 |
| 10⁴ | 1,0 × 10⁻⁴ | 5,0 × 10⁻⁹ | 3,7 × 10⁻⁴⁴ | 5,4 × 10⁻⁶⁰ | −59,3 |
| 10⁵ | 1,0 × 10⁻⁵ | 5,0 × 10⁻¹¹ | 4,6 × 10⁻¹³⁸ | 2,7 × 10⁻¹⁹² | −191,6 |
| 10⁶ | 1,0 × 10⁻⁶ | 5,0 × 10⁻¹³ | 0 (sous-flux) | 0 (sous-flux) | −611,0 |
| 10⁷ | 1,0 × 10⁻⁷ | 5,0 × 10⁻¹⁵ | 0 (sous-flux) | 0 (sous-flux) | −1 938,6 |
| 10⁸ | 1,0 × 10⁻⁸ | 5,0 × 10⁻¹⁷ | 0 (sous-flux) | 0 (sous-flux) | −6 137,7 |

**Comportement de μ₂D en champ fort :** 1 − μ₂D(x) = (1 + √(2x)) e^(−√(2x)), décroissance exponentielle comme la loi de McGaugh (e^(−√x)), plus rapide que μ₁ (1/x) et μ₂ (1/(2x²)). Les complémentaires algébriques recoupent le module gelé à 1,1 × 10⁻¹⁶ (1 − μ₂D) et 1,2 × 10⁻¹⁵ (ν₂D).

Déviation radiale (champ du Soleil seul, a₀ gelé) : à 9,54 UA, y = 8,5 × 10⁵ et log₁₀(ν − 1) = −561,9 ; la densité fantôme est nulle en double précision, très inférieure à 1,1 × 10⁻²⁰ g/cm³ (Pitjev & Pitjeva 2013). À 30 UA, ν − 1 = 9,0 × 10⁻¹⁷⁸ (ρ_ph = 6,5 × 10⁻¹⁸⁷ g/cm³) ; à 1 UA, log₁₀(ν − 1) = −5 386. **Compatible.**

### 9.5 Prédictions de la section 5 : bilan

| Prédiction | Résultat |
|---|---|
| P1 : Q₂ ≈ 2 × 10⁻²⁶, plage 0,8 à 5 × 10⁻²⁶ | **3,64 × 10⁻²⁶** : dans la plage, 1,8 fois la valeur centrale |
| P2 : la queue asymptotique ne décide pas de Q₂ | confirmé : ν − 1 est nul à Saturne et Q₂ vaut 3,6 × 10⁻²⁶ |
| P3 : Q₂ dans un facteur 3 sur ±25 % de g_ext | confirmé : 2,63 à 4,54 × 10⁻²⁶ (facteur 1,7) |
| P3 (suite) : à a₀ = 1,20, 3 à 4 × 10⁻²⁶ (1,5 à 2 fois) | **manquée** : 4,2 × 10⁻²⁶ (1,15 fois), car e_N varie avec a₀ ; sans effet sur le verdict |
| P4 : ν − 1 sous 10⁻³⁰⁰, éphémérides compatibles | confirmé |
| P5 : EXCLU, n_σ central ≈ 10 | EXCLU confirmé ; n_σ central **19,3**, au-dessus de l'estimation |
| P6 : calibration (a), (b), (c) | réussie ; les trois critères sont tenus |

### 9.6 Incidents et écarts de protocole, consignés avant le verdict

1. **Formule de Park et al. (2026) mal transcrite.** Lue d'après un résumé de la page, elle plaçait e_N devant tout le crochet et donnait 6,68 × 10⁻²⁶ au lieu de 3,387 × 10⁻²⁶. Le solveur principal donnait déjà 3,387 × 10⁻²⁶. La dérivation (intégration par parties de la même intégrale) montre que e_N ne multiplie que le terme en (3ξ − 5ξ³) : la forme corrigée est dans le script et reproduit le solveur à 1 × 10⁻⁴. Corrigée au Commit 2, avant toute lecture de μ₂D ; les critères de la section 5 n'ont pas changé.
2. **Seuil du test ν constant.** La section 5 dit « Q₂ = 0 » sans tolérance chiffrée. Un premier seuil absolu (10⁻¹⁰ de a₀/R_M) était inférieur au bruit d'arrondi de la quadrature (4 × 10⁻⁶ de a₀/R_M) ; la tolérance retenue est 10⁻⁴ du Q₂ de référence RAR. Fixée avant la lecture de μ₂D.
3. **Rayon de Saturne.** 9,54 UA (demandé) et non 9,58 UA (`constants.yaml`) : sans effet, ν − 1 est nul aux deux.

### 9.7 Portée et limites

- Le verdict vise μ₂D prise comme loi QUMOND universelle, non filtrée (ξ → 0). Il ne dit rien du cadre filtré de la V38.3 : l'écrantage par le filtre ξ (ξ ≥ 5,2 kau par Cassini, `scripts/07_audit_v38.py`) n'est pas recalculé ici.
- La loi RAR/McGaugh donne un excès comparable (3,4 × 10⁻²⁶, Park et al. 2026) : l'exclusion n'est pas propre à μ₂D, elle touche toute loi qui reste à ν − 1 ≈ 0,4 pour g ≈ 1,6 × 10⁻¹⁰ m/s².
- QUMOND uniquement : AQUAL donne un effet un peu plus grand (Park et al. 2026 ; rapport QUMOND/AQUAL de 0,74 et 0,90 ici, section 9.3), donc un verdict AQUAL ne serait pas plus favorable.
- Terme de densité surfacique de Park et al. (2026) non inclus. La borne de Cassini suppose une direction fixe du champ externe, comme ici.
- μ₂D reste une loi empirique non dérivée ; ce test ne dit rien de la physique sous-jacente. Aucun spectre CMB n'a été calculé (section 8).
