# Note V43 — Matière noire et énergie noire : ce que l'on sait fin 2026, et où se place la VCG

*Calculs assistés par IA, non relus par des pairs (19 décembre 2026). Chiffres VCG : [`scripts/15_dark_sector_v43.py`](../scripts/15_dark_sector_v43.py) → [`results/dark_sector_v43.json`](../results/dark_sector_v43.json). Valeurs publiées, recopiées avec leur source et non recalculées : [`data/literature/dark_sector_2026.yaml`](../data/literature/dark_sector_2026.yaml).*

## En bref

- **Personne ne sait** ce que sont la matière noire et l'énergie noire. Fin 2026, il n'y a ni détection directe ni théorie confirmée.
- **Matière noire.** Les données exigent quelque chose qui gravite sans briller. Ce quelque chose est froid et sans collision à l'échelle cosmique. Dans les galaxies, pourtant, la gravité en trop suit les baryons avec une régularité que ni le CDM ni MOND n'expliquent partout.
- **Énergie noire.** Une constante Λ décrit encore presque tout. DESI voit un indice d'évolution (2,8 à 4,2σ selon les supernovas), ramené à 3,2σ par la recalibration des supernovas de DES. Aucun seuil de découverte n'est atteint.
- **VCG.** Elle propose une réponse partielle pour la matière noire (deux phases). Elle n'en a **aucune** pour l'énergie noire : Λ est ajouté à la main, donc w = −1.
- **Nouveau chiffre.** Le khronon cosmique change la constante G de l'équation de Friedmann. Les bornes publiées donnent c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³. La valeur canonique c₂ = 2 × 10⁻³ est exclue par 7 sur 7 des combinaisons qui incluent les supernovas. C'est une transposition, à confirmer avec un code de Boltzmann.

> **Mise à jour du 24 décembre 2026.** Le calcul est fait ([Note V61, section 23](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)). Avec Planck PR4, le lentillage et DESI DR2, c₂ < 5,8 × 10⁻³ à 95 % : la valeur 2 × 10⁻³ n'est pas exclue. Les bornes transposées du § 3.3, gardées telles quelles, sont donc remplacées par ce calcul.

## 1. Matière noire : ce que disent les données

| Indice | État en décembre 2026 | Source |
| :--- | :--- | :--- |
| Fond diffus (CMB) | Compatible avec un CDM sans collision. Aucune annihilation, aucune interaction avec les baryons. Σmν < 0,082 eV. | ACT DR6 (Calabrese et al. 2025) |
| Détection directe | Aucun WIMP en 4,2 t·an : σ_SI < 2,2 × 10⁻⁴⁸ cm² à 40 GeV. Premiers neutrinos solaires ⁸B en décembre 2025 (le « brouillard » est atteint). En septembre 2026 : un événement, 2,6σ, « pas une découverte ». | LZ, PRL 135, 011802 (2025) ; annonces 2025–2026 |
| Détection indirecte | L'excès de 20 GeV dans le halo (Totani 2025) est contesté : il « ne suit pas » une annihilation. | Foster et al., arXiv:2612.15648 |
| Amas du Boulet | Les cartes JWST montrent que la masse suit la lumière intra-amas (à environ 20 kpc près) et se sépare du gaz. Le sous-amas est aligné sur sa galaxie centrale à 4 kpc près, et σ/m < 0,2 cm²/g. La fusion serait mineure. Aucune simulation n'a reproduit le décalage d'environ 0,3 Mpc dans l'amas principal. | Cha et al. 2025 (ApJL 987, L15) ; Cho et al. 2025 ; Rihtaršič et al. 2026 |
| Galaxies | Relation d'accélération radiale (RAR) et Tully-Fisher baryonique. D'après le lentillage faible de KiDS, les vitesses restent plates jusqu'à environ 1 Mpc. L'isolement des lentilles est sûr jusqu'à environ 300 kpc d'après les simulations ; au-delà, il est étendu empiriquement. | Mistele et al. 2024 ; Brouwer et al. 2021 |
| Binaires larges | En débat. Un cadre de qualité ne trouve « aucune preuve de MOND » ; une autre analyse revendique une « confirmation ». Un protocole préenregistré existe pour Gaia DR4, publié le 2 décembre 2026 (66 mois, 2,8 milliards de sources). | Cookson et al. 2026 ; arXiv:2607.14450 ; arXiv:2608.24556 ; ESA |
| MOND seul | Le livre blanc de 2026 place les baryons manquants des amas en tête de ses problèmes. | arXiv:2612.15663 |

**Lecture.** Trois faits tiennent. (1) Le cosmos jeune et les grandes structures demandent une composante froide et sans collision. (2) Elle n'est pas faite de baryons, ni d'une particule couplée assez fort pour LZ. (3) Dans les galaxies, la gravité en trop est fixée par les baryons. Deux disputes restent ouvertes : les binaires larges et l'Amas du Boulet en détail.

## 2. Énergie noire : ce que disent les données

| Données | Préférence publiée pour w(z) variable |
| :--- | --: |
| DESI DR2 BAO + CMB | 3,1σ |
| + Pantheon+ | 2,8σ |
| + Union3 | 3,8σ |
| + DESY5 | 4,2σ |
| + DES-Dovekie (supernovas de DES recalibrées) | 3,2σ |

Avec Dovekie, w₀ = −0,803 ± 0,054 et w_a = −0,72 ± 0,21. Pour un w constant, ACT DR6 et les données combinées donnent w = −0,986 ± 0,025 (Calabrese et al. 2025). L'analyse « full-shape » de la forêt Lyman-α de DESI DR2 (juillet 2026) se rapproche de ΛCDM. DESI a fini son relevé de 5 ans le 15 avril 2026 ; les résultats finaux sont attendus en 2027. Euclid a publié sa DR1 le 12 novembre 2026 (environ 1 900 deg²) ; sa première cosmologie est prévue pour juin 2027.

**Lecture.** L'univers accélère, c'est établi. Pour la cause, trois familles restent ouvertes :

- une énergie du vide constante, mais les estimations théoriques dépassent la valeur observée de dizaines d'ordres de grandeur ;
- un champ qui évolue, si l'indice de DESI se confirme ;
- une gravité modifiée.

## 3. La VCG face à ces données

### 3.1 Matière noire : l'hypothèse VCG

Dans la VCG, la « matière noire » n'est ni tout à fait une particule ni tout à fait une loi.

- **Selle 0 (φ = 0).** Une vraie poussière, issue du champ complexe Φ₀, dont la masse n'est pas déterminée (au moins 2,3 × 10⁻²⁰ eV, règle 11). Elle joue le rôle du CDM dans le cosmos jeune, les amas et les grandes elliptiques. Le CMB et la croissance y sont donc de type CDM, et les bornes Lyman-α s'appliquent (règle 3). Les détecteurs directs ne doivent rien voir, car aucun couplage au Modèle standard n'est prévu. LZ ne peut donc pas tester la VCG : c'est une faiblesse, pas un succès.
- **Selle 1 (φ = 1).** Dans les galaxies calmes, la poussière est expulsée. La polarisation du khronon donne alors la loi μ₂D, ou H_B (amendement B).
- **Ouvert :**
  - l'action de la bascule φ : 0 → 1 ;
  - l'Amas du Boulet : la poussière à un seul flot ne suffit pas, et le champ complexe n'est pas simulé ;
  - le lentillage : la VCG prévoit un déclin de 18 % entre 250 et 800 kpc (V35.1, non recalculé), face aux vitesses plates de KiDS.
- **Binaires larges** (relu dans R306, script 07, sans recalcul). Une première analyse publique de Gaia DR4, non relue, donne α = 0,138 (+0,070 / −0,060). Elle placerait ξ à 9,5 kau (7,1 à 13,6 kau à 1σ). La Branche A (ξ = 40 pc) est newtonienne.

### 3.2 Énergie noire : la VCG ne l'explique pas

- **w = −1.** Le fond cosmique est en phase φ = 0 : la poussière plus un Λ ajouté à la main. D'où w₀ = −1 et w_a = 0, exactement. Face à DESI, la VCG a donc le même statut que ΛCDM. Le terme λK² du khronon change G_cos, pas w. Le critère d'échec de la synthèse (« énergie noire variable confirmée à plus de 5σ ») n'est pas atteint : le maximum publié est de 4,2σ, et 3,2σ après Dovekie.
- **Énergie de polarisation (action de la Note V42).** Sa saturation vaut 30 a₀²/(8πG) = 1,06 × 10⁻¹⁰ J/m³, soit 0,20 ρ_Λc². Ce n'est que la coïncidence connue a₀ ~ c√Λ, écrite autrement : 10 (a₀/(cH_Λ))².
  - Avec H(0) = 0, ce terme agit comme une constante cosmologique **négative** (−0,20 Λ) dans les régions φ = 1 à champ fort. Son effet local est nul en pratique : 2,6 × 10⁻⁶ a₀ à 10 kpc.
  - Sa constante est dégénérée avec le Λ nu : elle ne prédit rien.
  - Sa moyenne cosmique est bornée. En champ fort, la fraction de volume ne dépasse pas 7,5 × 10⁻⁶, d'où au plus 1,5 × 10⁻⁶ ρ_Λc². En champ profond, l'énergie de champ jusqu'à 3 Mpc ajoute au plus 2,9 × 10⁻⁶. Le total ne dépasse pas **4,4 × 10⁻⁶ ρ_Λc²** (masse baryonique maximale 10¹² M☉, hypothèses majorantes du fichier YAML).
- **Lois stables : aucun terme de vide.** Pour une loi stable ((xμ)′ ≤ 1), g − g_N ne décroît jamais quand g_N croît. Au-delà de tout x₁, on a donc 1 − μ ≥ Δ₁/x, puis H ≥ H(x₁) + 2Δ₁(x − x₁). L'énergie croît sans limite et ne sature pas. Pour H_B, H/x passe de 1,22 à 1,44 entre x = 10 et x = 10⁴.
- **Coïncidences.** Avec μ₂D, a₀ = 0,74 cH₀/(2π) = 0,89 cH_Λ/(2π). Avec H_B, ces rapports valent 1,03 et 1,24. Ils bougent de 39 % entre deux lois aussi bonnes sur SPARC : ce n'est pas une prédiction (règles 6 et 10 ; pas d'« accord à 1,4 % »).

### 3.3 Nouveau : le couloir de c₂ resserré par la cosmologie

**Hypothèse.** Le fond cosmique est en phase φ = 0 (Note V42, §6), donc α = 0. De plus β = 0 (vitesse des ondes gravitationnelles) et α local est nul (filtre). La VCG cosmique est donc le coin α = β = 0 du khronon, avec λ = c₂ : G_cos/G_N = 1/(1 + 3c₂/2). Dans ce coin, les trous noirs restent réguliers à l'horizon universel et les ondes gravitationnelles ne contraignent guère λ (Barausse 2019) : c'est la cosmologie qui le borne.

**Valeur canonique.** Pour c₂ = 2 × 10⁻³, |ΔG/G| = 0,30 %, soit un équivalent ΔN_eff = −0,022 pendant la BBN.

| Borne publiée | Niveau | c₂ maximal | c₂ = 2 × 10⁻³ |
| :--- | :--- | --: | :--- |
| BBN, \|ΔG/G\| < 0,13 (Carroll et Lim) | cité | 0,0996 | permis |
| BBN, 1/8 (Gümrükçüoğlu et al. 2018) | cité | 0,095 | permis |
| BBN + Planck (Alvey et al. 2020) | 2σ | 0,043 | permis |
| BBN (Yeh et al. 2022) | — | 0,028 | permis |
| WMAP-7 + SPT + WiggleZ (Audren et al. 2013) | 95 % | 0,012 | permis |
| Planck 2018 + BICEP/Keck (BKP), après GW170817 | 95 % | 0,0023 | permis |
| BKP, masse des neutrinos libre | 95 % | 0,0029 | permis |
| BKP + lentillage + DES + Pantheon | 95 % | 0,0013 | **exclu** |
| BKP + lentillage + DES + JLA | 95 % | 0,0018 | **exclu** |
| idem, neutrinos libres (Pantheon / JLA) | 95 % | 0,0015 / 0,0019 | **exclu** |
| log₁₀(λ − 1), Pantheon / JLA / neutrinos libres | 95 % | 6,3 × 10⁻⁴ / 7,9 × 10⁻⁴ / 1,6 × 10⁻³ | **exclu** |

Les six dernières lignes (neuf bornes) viennent de Frusciante et Benetti (arXiv:2005.14705).

**Lecture.**

- La BBN laisse c₂ ≤ 0,028 à 0,0996.
- Le CMB, le lentillage et les supernovas donnent c₂ ≲ **6,3 × 10⁻⁴ à 2,9 × 10⁻³**.
- La valeur canonique est exclue par **7 sur 7** des combinaisons avec supernovas. Seul le CMB sans supernovas la permet.
- La borne basse du dépôt (2,5 × 10⁻⁴) reste permise partout.

**Précautions.**

- Les bornes publiées sont transposées au coin α = β = 0, sans code de Boltzmann propre à la VCG.
- Les priors sur λ − 1 et η sont logarithmiques : les limites à 95 % dépendent du prior.
- La poussière du Selle 0 est traitée comme du CDM ; une violation de Lorentz dans le secteur sombre n'est pas modélisée.
- DESI n'est pas inclus.
- Tout est à refaire avec CLASS ou EFTCAMB (chantier 6).

**Conséquences pour la Note V42.** Un c₂ plus petit laisse les temps de croissance dans la plage déjà chiffrée (c₂ de 2,5 × 10⁻⁴ à 0,074). Le khronon devient lent (moins de 200 km/s) dès g < 2,9 × 10⁻¹³ m/s² pour c₂ = 2,5 × 10⁻⁴ (V42, §6).

**Ce qui ne change pas.** `constants.yaml` n'est pas modifié : c₂ = 2 × 10⁻³ reste la valeur des scripts 07 et 08. La tension est inscrite au registre des corrections.

## 4. Ce qui tranchera, et quand

| Test | Date | Ce que dit la VCG |
| :--- | :--- | :--- |
| DESI, résultats finaux (5 ans) | 2027 | w = −1 : réfutée, avec ΛCDM, si l'évolution dépasse 5σ |
| Euclid DR1, cosmologie | juin 2027 | idem ; et lentillage des galaxies isolées jusqu'à 1 Mpc, où un déclin de 18 % est prévu (non recalculé) |
| Gaia DR4, binaires larges | données publiques depuis le 2 décembre 2026 ; analyses en cours | Branche A : Newton. Fenêtre 8,3–14 kau : excès au-delà de ξ (+3 % à 10 kau, +13 % à 20 kau pour ξ = 8,3 kau, R303). Un protocole gelé doit précéder toute lecture des données. |
| Suite de LZ, puis XLZD (en projet) | à venir | aucun signal prévu : ce test ne départage pas la VCG |
| Code de Boltzmann VCG (CLASS/EFTCAMB) | fait pour c₂ le 24 décembre 2026 (Note V61, section 23) ; reste une simulation | fixe c₂ et la croissance en φ = 0 |
| Amas du Boulet avec le champ complexe | à faire (chantier 2) | test interne décisif |
| Amendement B, courbes hors SPARC | en attente de profils baryoniques séparés | tranche entre μ₂D et H_B |

## 5. Ce que cette note ne fait pas

- Elle ne dit pas ce que sont la matière noire et l'énergie noire : personne ne le sait.
- Les chiffres publiés sont recopiés, pas recalculés. La transposition au coin α = β = 0 n'est pas vérifiée par un code de Boltzmann.
- Elle n'apporte aucun chiffre nouveau sur le lentillage, l'Amas du Boulet ou Gaia DR4 (non recalculé).

## Sources

- Matière noire :
  - [ACT DR6, modèles étendus (Calabrese et al. 2025, JCAP 11, 063)](https://arxiv.org/abs/2503.14454)
  - [LZ 2025](https://doi.org/10.1103/PhysRevLett.135.011802)
  - [Foster et al. 2026](https://arxiv.org/abs/2612.15648)
  - [Cha et al. 2025](https://arxiv.org/abs/2503.21870)
  - [Cho et al. 2025](https://arxiv.org/abs/2512.03150)
  - [Rihtaršič et al. 2026](https://arxiv.org/abs/2601.22245)
  - [Mistele et al. 2024](https://arxiv.org/abs/2406.09685)
  - [Brouwer et al. 2021](https://arxiv.org/abs/2106.11677)
  - [Cookson et al. 2026](https://arxiv.org/abs/2602.24035)
  - [arXiv:2607.14450](https://arxiv.org/abs/2607.14450)
  - [protocole DR4, arXiv:2608.24556](https://arxiv.org/abs/2608.24556)
  - [Livre blanc MOND 2026](https://arxiv.org/abs/2612.15663)
  - [Gaia DR4 (CNES)](https://cnes.fr/en/node/2995)
- Énergie noire :
  - [DESI DR2](https://arxiv.org/abs/2503.14738)
  - [Popovic et al. 2026 (Dovekie)](https://arxiv.org/abs/2511.07517)
  - [DESI DR2 Lyman-α full-shape](https://arxiv.org/abs/2607.27410)
  - [Planck 2018](https://arxiv.org/abs/1807.06209)
- Khronon et G cosmologique :
  - [Blas, Pujolàs et Sibiryakov 2011](https://arxiv.org/abs/1007.3503)
  - [Audren et al. 2013](https://arxiv.org/abs/1305.0009)
  - [Audren et al. 2014](https://arxiv.org/abs/1410.6514)
  - [Gümrükçüoğlu, Saravani et Sotiriou 2018](https://arxiv.org/abs/1711.08845)
  - [Barausse 2019](https://arxiv.org/abs/1907.05958)
  - [Frusciante et Benetti](https://arxiv.org/abs/2005.14705)
  - [Alvey et al. 2020](https://arxiv.org/abs/1910.10730)
  - [Uzan 2024 (Yeh et al. 2022)](https://arxiv.org/abs/2410.07281)
  - [Blanchet et Skordis 2024](https://arxiv.org/abs/2404.06584)
