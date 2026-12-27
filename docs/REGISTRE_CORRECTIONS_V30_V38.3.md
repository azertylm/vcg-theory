# Registre des corrections (V30.0 → V38.3)

Ce registre prolonge `REGISTRE_CORRECTIONS_V1_V11.1.md`. Il liste les affirmations des notes V30.0 à V38.3 qui ne doivent plus être reprises, et ce qui les remplace. Les valeurs corrigées sont recalculées par `scripts/07_audit_v38.py` à partir de `constants.yaml`.

## Cycles V30 à V36

| Note | Affirmation initiale | Correction |
| :--- | :--- | :--- |
| **V30.0**, Rés. 250 | Q₂ ∝ ξ⁻⁷, ξ_min = 2,7 kau. | Q₂ ∝ ξ⁻³. L'annulation supposait un seul noyau de filtrage ; les noyaux radial et angulaire diffèrent. ξ_min = 5,2 kau (Cassini 2026, 2σ) et 8,3 kau (densité à Saturne). |
| **V30.0**, Rés. 250 | Q₂ = 5,15 × 10⁻⁴⁶ s⁻² à 40 pc. | Q₂ = 1,3 × 10⁻³⁶ s⁻². La V28 (2,36 × 10⁻³⁶) avait le bon ordre de grandeur. |
| **V30.0 → V37.3** | Branche B : ξ = 3,1–4,1 kau. | Exclue par Cassini à 9,7σ et 4,7σ. Une première analyse de Gaia DR4, non relue par des pairs, la rejette aussi : de 3,5 à 4,9σ à 3,1 kau et de 2,3 à 3,4σ à 4,1 kau, selon le champ galactique retenu. |
| **V25 → V37.3** | a₀ = 0,875 × 10⁻¹⁰ m/s² pour la loi μ₂D. | a₀ = (0,77 ± 0,02) × 10⁻¹⁰ m/s² sur SPARC. La valeur 0,875 était celle d'une autre fonction, l'ensemble 1D de la V11.1. |
| **V30.2**, Rés. 258 | Horizon universel à 0,75 r_s et horizon sonique à 2,42 r_s. | Ces valeurs supposent deux vitesses différentes. À c_s = 0,0724 c : 0,56 r_s et 3,99 r_s, en théorie locale. Le cas filtré reste à calculer. |
| **V30.3**, Rés. 261 | Rayon de quench fondé sur la vitesse relative. | Pris à la lettre, le Grand Nuage de Magellan éteindrait la Voie lactée aujourd'hui. Il faut tenir compte de la masse. La V38.2 retient la vitesse de recul v·q/(1 + q), avec q = compagnon / hôte ; l'action ne l'impose pas encore. |
| **V30.3**, Rés. 262 | Amas globulaires de Fornax calculés en φ = 1. | La V30.4 place Fornax en φ = 0. L'amas GC3 ne survit que 0,49 Gyr sur la Branche A, contre 0,43 en NFW : le problème n'est pas résolu. |
| **V30.3**, Rés. 263 | Bascule en 9 millions d'années, quasi-isopotentielle. | La poussière doit sortir de la bulle : environ 2 milliards d'années. Au quench, la vitesse à 20 kpc tombe au niveau des baryons seuls (118 km/s) avant que le halo ne retombe. |
| **V35.1**, Rés. 270 | Gaia DR4 attendu. | Publié le 2 décembre 2026. |
| **V35.1**, Rés. 271 | Déclin de −18 % du lentillage entre 250 et 800 kpc, à tester avec Euclid. | KiDS montre déjà des vitesses à peu près plates jusqu'à 1 Mpc, sûres jusqu'à 300 kpc (Mistele et al. 2024). Tension chiffrée : 1,5σ sur les spirales isolées, ni réfuté ni soutenu (Note V63, section 27). **Abandonné** (section 55) : une fois la poussière conservée, aucune règle testée ne donne 18 %. |
| **V35.2**, Rés. 274 | ln B de +8,5 à +15 face à ΛCDM, plus de +42 face à MOND. | Retiré : la note ne montre aucun calcul de vraisemblance. Sur SPARC, μ₂D est légèrement derrière McGaugh (Δ(−2 ln L) = +4,2). |
| **V36.1**, Rés. 281 | c_T = c protégé des corrections quantiques. | La dérive estimée (8 × 10⁻⁴) dépasse la borne de 10⁻¹⁵ d'un facteur 10¹². Il faut un réglage fin, ou une symétrie à trouver. |
| **V30.1**, Rés. 255B | Dans la phase φ = 1, ω(k) = c_s k à tout k, avec c_s = 0,0724 c. | Faux pour μ₂D au-delà de x = 2 + √3 (g > 2,87 × 10⁻¹⁰ m/s²) : le long du champ, α_∥ < 0 et ω² < 0 (instabilité de gradient), que θ soit filtré ou non ([Note V42](NOTE_V42_ACTION_SELLE1.md), `scripts/13_action_selle1_v42.py`). |
| **V28 bis → V36.1** | Vitesse du khronon c_s = √(2c₂/c₄) = 0,0724 c. | c₄ = 0,763 venait de a₀ = 0,875 (retiré), et la formule n'est pas celle du mode scalaire de Blas, Pujolàs et Sibiryakov (2011). Aux échelles > ξ, pour c₂ = 2 × 10⁻³ : 0,043 c perpendiculairement au champ, 0,107 c parallèlement (Note V42). Les valeurs R304 et R306 calculées à 0,0724 c sont à refaire. |
| **V29–V30** | c₂ = 2 × 10⁻³, dans un couloir [2,5 × 10⁻⁴ ; 0,38]. | En cosmologie, la VCG est le coin α = β = 0 du khronon : G_cos/G_N = 1/(1 + 3c₂/2). La BBN donne c₂ ≤ 0,028 à 0,0996. Les bornes Hořava publiées après GW170817 (CMB, lentillage, supernovas), transposées, donnent c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³ : 2 × 10⁻³ est exclu par les 7 combinaisons avec supernovas. `constants.yaml` reste inchangé ([Note V43](NOTE_V43_MATIERE_ENERGIE_NOIRES.md), `scripts/15_dark_sector_v43.py`). **Corrigé le 24 décembre 2026 :** le calcul Boltzmann direct ([Note V61, section 23](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)) donne c₂ < 5,8 × 10⁻³ à 95 % ; 2 × 10⁻³ n'est pas exclu. Le haut du couloir (0,38) l'est. |
| **V36.1**, Rés. 279 | Dictionnaire α_HL(k) = φ(μ₂D⁻¹ − 1)K_ξ(k)². | Ne redonne pas la limite statique : G_eff/G = 1,36 au lieu de 1,53 au voisinage solaire. Le dictionnaire exact est tensoriel : α_⊥ = 2φ(1 − μ)K_ξ², α_∥ = 2φ(1 − (xμ)′)K_ξ² (Note V42). |
| **V36.2**, Rés. 282 | a₀ = cH_Λ/(2π) à 1,4 % près. | L'écart est de 11 %. Seul l'ordre de grandeur coïncide. |
| **V36.2**, Rés. 283 | u_exp/u_pol,max = (π²/5) c₂ (H/H_Λ)². | Le préfacteur est 3π²/5. Le rapport atteint 1 vers z ≈ 4,2, pas vers z ≈ 1. |
| **V36.2**, Rés. 284 | Entropie 2,9 × 10¹²² ; DESI à 2–3σ. | 3,3 × 10¹²² ; DESI DR2 donne 2,8 à 4,2σ selon les supernovas. |

## Cycles V37 et V38

| Note | Affirmation initiale | Correction |
| :--- | :--- | :--- |
| **V37.0**, Rés. 290 | Horizon universel à 0,75 r_s. | Voir V30.2. |
| **V37.1** | Manuscrit maître : loi en ξ⁻⁷, Branche B, a₀ = 0,875, facteurs de Bayes. | Remplacé par `SYNTHESE_V38.3_FR.md`. |
| **V37.3**, Rés. 295 | Cibles des tests publics B1, B2, B3 et B5. | B1 : Σ_M = 87,6 M☉/pc². B2 : pente −3, ξ_min = 5,2 et 8,3 kau. B3 : clivage de +10 à +13 % à ξ = 8,3 kau, nul à 40 pc. B5 : rayon de quench avec recul. B4 et B6 n'ont pas été recalculés. |
| **V38.0**, Rés. 297–298 | Q₂ = GM x_e μ′(x_e)/(6 ξ³), d'où ξ ≥ 8 360 UA par Cassini. | Le facteur est 1/15. Le 1/6 vient d'une équation vectorielle qui oublie la projection sur les champs de gradient. Cassini seul donne 5,2 kau (2σ, 2026) ou 6,3 kau (3 × 10⁻²⁷ s⁻²). La borne de 8,3 kau vient de Saturne. |
| **V38.0**, Rés. 299 | a₀ = 0,875 ; Résultats 258–293 invariants. | Révisé par la V38.2. |
| **V38.2**, Rés. 303 | À ξ = 8,3 kau : rapport 1,11 à 20 kau, clivage de +11 %. | Calculés avec un champ galactique de 2,16 × 10⁻¹⁰ m/s². Avec la valeur de `constants.yaml` (1,917) : 1,13 et +13 %. Avec celle de Gaia EDR3 (2,32) : 1,10 et +10 %. |
| **V38.2**, Rés. 304 | Rayon de quench : 23,7 kpc (Grand Nuage) et 105 kpc (Andromède). | À a₀ = 0,77 : 26,9 kpc pour le Grand Nuage. À l'approche d'Andromède, 160 kpc pour la bulle de la Voie lactée et 117 kpc pour celle d'Andromède. |
| **V38.2**, Rés. 305 | Masse du boson m > 5 × 10⁻²⁸ eV. | Cette condition ne vaut que pour l'Amas du Boulet. La coupure k ≥ 50 Mpc⁻¹, déjà exigée pour M_D, impose m ≥ 2,3 × 10⁻²⁰ eV. |
| **V38.3**, brouillon des paramètres | Masse canonique m = 1,6 × 10⁻²⁵ eV. | C'est ħc/ξ, une échelle de filtre. À cette masse, la longueur d'onde atteint 377 kpc à 200 km/s : aucun halo de galaxie ne se formerait. La masse reste indéterminée. |
| **V38.3**, brouillon du script | Raccordement externe R = V²/a₀ = 14,4 kpc. | C'est le rayon de transition MOND. Le raccordement externe est vers 285 kpc (Rés. 246). |

## Limites de ce registre

- Les notes V38.1 (Résultats 300–302) et V38.3 (Résultats 307–310) n'ont pas été versées au dépôt. Leurs affirmations ne sont pas vérifiées ici.
- Les notes V12 à V29, les plans de satellites, les réseaux de pulsars et les calculs de V35.0 n'ont pas été recalculés.
