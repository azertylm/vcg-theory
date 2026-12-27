# VCG : un champ de temps contre la matière noire ? Synthèse, échecs et tests (ébauche de préprint)

**Auteur :** Valentin Richaud (`contact@alphabette.fr`). **Date :** 18 décembre 2026. **Statut :** ébauche, travail amateur exploratoire assisté par IA, non relu par des pairs. Cible : 12 pages (fenêtre 10–15). Plan : les six sections de la Note n° 8 (`notes/reflexions_v41/`).

> **Règle de ce document.** Chaque nombre renvoie à un script ou à un fichier du dépôt, ou porte la mention « non recalculé ». Aucune affirmation de supériorité sur MOND. Rien n'est présenté comme prouvé.

## 1. Statut et périmètre (≈ 1 page)

VCG est un **modèle empirique en recherche d'une action relativiste**. Il teste si un champ de temps (le khronon) peut jouer le rôle de matière noire froide à grande échelle et de gravité modifiée dans les galaxies calmes. L'audit V38.4 a fait tomber le mécanisme d'ouverture de la phase galactique (voir §3) : la loi galactique reste, à ce jour, une loi empirique.

- **Testé et reproductible :** ajustement μ₂D sur SPARC, pentes Σ₀ et S_io, gradients de M/L, Système solaire (Q₂ en ξ⁻³), ratio du no-go n° 10, 33 chiffres des Notes 5 à 7.
- **Non testé ou non recalculé :** les neuf autres no-go, les prévisions Euclid/Gaia/SNR (le déclin de 18 % du lentillage a été testé sur KiDS : 1,5σ sur les spirales, sans verdict ; Note V44, section 27), la bascule φ : 0 → 1, l'Amas du Boulet (aucune simulation), les résultats 300–302 et 307–310.
- **Bloqué :** test indépendant V41, faute de données (§6).

## 2. Formulation théorique exacte (≈ 2,5 pages)

**Définition unique de a₀.** a₀ désigne la constante de la loi μ₂D (version 2D) ajustée sur SPARC : (0,77 ± 0,02) × 10⁻¹⁰ m/s² (`constants.yaml`, ajustement libre 0,7675). Les autres valeurs ne sont pas des synonymes : 1,062 (McGaugh) et 1,20 (MOND simple, archive V11.1) sont des constantes d'autres lois ; 0,875 est retirée. L'échelle cH₀/6 (≈ 1,09 × 10⁻¹⁰ pour H₀ = 67,4 ; ≈ 1,13 × 10⁻¹⁰ pour H₀ = 70) citée par la Note 7 n'est **pas** la valeur utilisée : elle vaut 1,42 fois a₀ (`scripts/verify_notes_v41.py`). La coïncidence avec cH_Λ/(2π) est un ordre de grandeur (écart de 11 %), pas une dérivation.

**Convention de signe de σ, verrouillée.**
- Δ_RAR = log g_obs − log g_pred ; positif si l'accélération observée dépasse la prédiction.
- σ = (pente mesurée − valeur attendue) / erreur bootstrap ; positif si la pente est **au-dessus** du modèle.
- Exposants : en champ fort (g ≫ a₀), g ∝ g_bar¹ (exposant +1, retour à Newton) ; en champ faible (g ≪ a₀), g ∝ g_bar^(+1/2) (exposant +1/2, g → √(g_bar a₀)). Un signe contraire de l'exposant inverse le comportement entre Système solaire et périphérie des galaxies.
- Verrou : `tests/test_conventions_v41.py`.

**Frontière entre action dérivée et loi empirique.**
- μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)) est une loi **fermée ajustée**, non dérivée d'un principe. Une action explicite la **réalise** ([Note V42](NOTE_V42_ACTION_SELLE1.md)) : φ L_pol = φ (M_Pl²/2)(2a₀²/c⁴) H(c⁴|O_ξ a|²/a₀²), avec H = 30 − e^(−s)(s⁴ + 5s³ + 15s² + 30s + 30), s = √(2x). Son équation d'Euler-Lagrange est l'équation doublement filtrée de `scripts/07_audit_v38.py` (contrôle numérique : jacobien symétrique à 2 × 10⁻¹¹ ; 2,4 × 10⁻² avec un seul filtre).
- **Dictionnaire khronométrique** (Blas, Pujolàs et Sibiryakov 2011) : α est un tenseur, α_⊥ = 2φ(1 − μ)K_ξ², α_∥ = 2φ(1 − (xμ)′)K_ξ² (0,694 et 0,159 au voisinage solaire). Il remplace celui du Résultat 279.
- **Stabilité** : le mode scalaire exige (xμ)′ ≤ 1 (condition de Flanagan 2023). μ₂D la viole pour x > 2 + √3, soit g > 2,87 × 10⁻¹⁰ m/s² ; le filtre ne change pas le signe (Note V42, `scripts/13_action_selle1_v42.py`).
- Architecture envisagée (Notes 1 et 5) : vecteur unitaire de type temps u^μ, invariants Q = u^μ∂_μφ (temps) et Y (espace), type AeST. La séparation évite le verrou de l'invariant unique ; la démonstration en trois actes n'est **pas recalculée**.
- Limite cuscuton (α → 0⁺) : seule branche qui survit aux bornes de la Note 6, au prix de ne pas porter la poussière froide du CMB à elle seule.

## 3. Journal des échecs et retraits (≈ 1,5 page)

Les corrections détaillées sont dans `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` et `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md`.

| Élément | Statut |
| :--- | :--- |
| Audit V38.4 : mécanisme d'expulsion | Tombé. Le dépôt rapporte R_pol = 0,21 et une énergie 5 fois trop faible (`HISTORY_V1_V40_2.md`, non recalculé). La Note 5 évoque « 0/145 galaxies » : ce décompte **n'est pas** dans le dépôt. |
| Loi Q₂ en ξ⁻⁷, facteur 1/6, Branche B (3,1–4,1 kau) | Retirés (ξ⁻³, facteur 1/15). |
| a₀ = 0,875 et accord à 1,4 % avec l'horizon | Retirés. |
| Bascule en 9 millions d'années | Retirée (environ 2 milliards d'années). |
| Facteurs de Bayes de la V35.2 | Retirés : aucune vraisemblance fournie. |
| « Retrait V39 », « retrait P10 » (Note 8) | **Source à fournir** : ces deux retraits ne sont documentés nulle part dans le dépôt. |
| Sélection C de V40.3 | Erratum `min` → `max` (18/12/2026), testé. |
| Énoncés de la Note 7 (μ = x/(1+x) « dérivée d'une action », a₀ = cH₀/6, 139 galaxies, 13 prédictions) | Absents du README du dépôt (recherche textuelle). Ils ne sont pas repris. |
| Dictionnaire du Résultat 279, α = φ(μ⁻¹ − 1)K_ξ² | Corrigé : tensoriel (Note V42). |
| c_s = 0,0724 c (R304, R306) | Formule hors BPS et a₀ = 0,875 retiré : 0,043 c (⊥) et 0,107 c (∥) pour c₂ = 2 × 10⁻³ ; R304 et R306 à refaire. |
| Résultat 255B : dispersion réelle à tout k dans la phase φ = 1 | Faux pour μ₂D au-delà de x = 2 + √3 : instabilité de gradient le long du champ (Note V42). |

## 4. Résultats empiriques reproductibles (≈ 2,5 pages)

Commande unique : `python scripts/audit_all_v1_v40_2.py` (rapport : `results/AUDIT_GLOBAL_V1_V40_2.md`).

- **SPARC.** 175 galaxies ; 145 passent les coupes (2 696 points). μ₂D est à égalité approximative avec McGaugh (Δ(−2 ln L) = +4,2), sans le dépasser (`scripts/07_audit_v38.py`).
- **139 contre 145 galaxies, expliqué.** Le nombre 145 est celui des mesures V40.2/V40.3. L'estimateur grossier de `scripts/mu2d_sparc.py` en garde 135 (au moins 3 points sous a₀, R_d > 0). **Aucun décompte à 139** n'a été retrouvé : coupes testées sur le nombre de points (≥ 2, 3, 5, 8, 10) et sur le nombre de points profonds (≥ 1, 2, 3, 5), avec a₀ = 0,77, 1,0, 1,13 et 1,2 × 10⁻¹⁰. L'écart de dispersion cité par la Note 7 (0,182 contre 0,237 dex) n'a pas de source dans le dépôt et n'est pas repris.
- **Pentes Σ₀ et S_io.** Estimateurs grossiers à Υ★ fixes (V40.2), puis gradients de M/L (V40.3). À distances précises (TRGB/Céphéides) la pente est au-dessus de μ₂D à +2,5σ avec Υ★ fixes ; elle dépend du modèle de M/L (`results/SPARC_V40_3_REPORT.md`). Ce n'est pas le test à 4,7σ de la note V40.2.
- **Système solaire.** Q₂ ∝ ξ⁻³ : ξ ≥ 5,2 kau (Cassini 2026, 2σ) et ≥ 8,3 kau (Saturne) ; la Branche A (40 pc) passe.
- **Notes 5 à 7.** 33/33 chiffres imprimés reproduits (`results/notes_v41_checks.json`).
- **Lois stables (Note V42).** Sur la même vraisemblance SPARC, Δ(−2 ln L) face à McGaugh : μ₂D +4,21 (instable au-delà de 2 + √3) ; μ₂D stabilisée +9,69 ; McGaugh stabilisée stricte +0,16 (a₀ = 1,071 × 10⁻¹⁰) ; famille lisse stable +10,79 ; simple +14,03. Système solaire avec la loi stable retenue : ξ ≥ 5,10 kau (Cassini 2026, 2σ), ξ ≥ 8,24 kau (Saturne). Le choix est fait sur SPARC : ce n'est pas un test (`results/action_selle1_v42.json`).
- **Pas de victoire non vérifiée :** aucune prédiction publiée n'est présentée comme confirmée.

## 5. Les murs ouverts (≈ 3 pages)

Synthèse des Notes 1 à 6, puis des Notes V42 et V43.

1. **Caustiques dans les amas (Note 2).** Un champ réel donne un flux monovalué ; deux flux ne peuvent pas se croiser (Amas du Boulet). Voie proposée : champ complexe quasi libre (potentiel quantique de Bohm). Contraintes : pas de choc, vortex, masse ≳ 10⁻²¹–10⁻²⁰ eV (Lyman-α). Rien n'est simulé ; la masse reste indéterminée (`constants.yaml`).
2. **Origine de a₀ (Note 3).** Trois hypothèses : horizon de Sitter (A), condensat (B), sélection dans ΛCDM (C). Le discriminant est a₀(z) à z ≈ 1–2 et le lentillage à grand rayon (Note 4 : platitude jusqu'à ≈ 1 Mpc, effet de champ externe, écart ETG/LTG, quadrupôle). Les prédictions numériques d'Euclid sont **non recalculées**.
3. **Dilemme de la vitesse du son : vides et trous noirs (Note 5).** À β = 0 (GW170817), la fenêtre de Tcherenkov et de BBN est un petit triangle : α ≲ 0,05, λ ≲ 0,074 (seuil BBN 10 %), recalculé. Pour imiter la poussière froide du CMB, un fluide K(Q) doit avoir une vitesse du son adiabatique ≲ 10⁻⁶ c, ce qui déstabilise les vides cosmiques (potentiel 10⁵ à 10⁸ fois le coussin δQ₀/Q₀) et fait croître M87* en 75 000 ans à 22 millions d'années. Un khronon à c_s ≥ c ou la limite cuscuton évite le problème, sans porter la poussière du CMB.
4. **Contraintes locales PPN, Système solaire (Note 6).** γ = 1 en khronométrique pur ; les bornes de pulsars (α₁, α₂) ne laissent que la limite cuscuton. La loi simple μ = x/(1+x) sans écran serait exposée au quadrupôle de Cassini (valeur de la note, **non recalculée**) ; ce n'est pas μ₂D. Branche B exclue, Branche B′ en tension avec Palomar 14, Branche A non auditée faute d'action.

5. **Stabilité du Selle 1 (Note V42).** Dans le plongement khronométrique, la loi galactique doit vérifier (xμ)′ ≤ 1. μ₂D la viole dans 17 % des points SPARC (38 galaxies). Le filtre ξ lève toutefois l'obstruction de Flanagan : le Système solaire ne voit pas la queue de la loi, si bien qu'une loi stable reste compatible avec Cassini et Saturne. Le filtre rend aussi automatique, à petite échelle, la limite cuscuton exigée par la Note 6.

6. **Énergie noire et c₂ (Note V43).** La VCG ajoute Λ à la main : w = −1, même statut que ΛCDM face à DESI, et aucune explication de l'énergie noire. L'énergie de polarisation sature à 0,20 ρ_Λc² (simple réécriture de la coïncidence a₀ ~ c√Λ), mais sa moyenne cosmique ne dépasse pas 4,4 × 10⁻⁶ ρ_Λc². En cosmologie, la VCG est le coin α = β = 0 du khronon : G_cos/G_N = 1/(1 + 3c₂/2). Les bornes publiées (CMB, lentillage, supernovas, après GW170817), transposées, donnent c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³ ; la valeur canonique 2 × 10⁻³ y semblait en tension (`scripts/15_dark_sector_v43.py`). Le calcul de Boltzmann propre à la VCG (CLASS modifié, Planck PR4, lentillage, DESI DR2 ; Note V44, section 23) ne confirme pas cette tension : c₂ < 5,8 × 10⁻³ à 95 %, avec une préférence de 2,8σ pour c₂ > 0, portée par l'écart entre le CMB et DESI et commune à la gravité de Hořava. Avec des neutrinos de masse libre, elle tombe à 2,2σ ; un paramètre A_L fait aussi bien sur Planck + ACT + SPT, et w₀wₐ l'emporte de 7 en χ² avec les supernovas (section 25). Sans la polarisation du CMB à grande échelle, le gain de c₂ n'est plus que de 2,3 avec Planck PR4 et de 0,6 avec Planck + ACT + SPT (section 27).
7. **Naines sphéroïdales et frontière de phase (Note V44, section 29).** En φ = 1, μ₂D échoue sur les naines classiques (χ² = 89,8 pour cinq naines, comme McGaugh à 74,6). Le critère R_pol, qui les plaçait en φ = 0, est suspendu depuis la V38.4 et rien ne le remplace : la frontière entre les deux phases n'a pas de loi opérationnelle. Quatre règles à deux seuils, calées sur 375 objets puis testées une fois sur 34 satellites d'Andromède, ne remplissent pas les critères fixés d'avance (section 31) ; μ₂D en φ = 1 y donne χ²/N = 5,02, un halo ΛCDM sans marées 4,19. Avec des marées publiées, ce halo descend à 2,07 (section 33). Sur 13 naines isolées, la meilleure règle (gaz et isolement) n'obtient pas de verdict : son avance tient à une seule naine. μ₂D y décrit bien huit des dix naines à gaz, comme un halo à cœur. Sur onze satellites de la Voie lactée, un modèle ΛCDM sans réglage (cœurs et marées publiés) bat μ₂D de 38 en ln Z (χ²/N = 2,09 contre 9,57 ; section 35). Sur les étoiles binaires écartées de Gaia DR4, MOND complet est exclu à 14,6σ et la fenêtre ξ = 8,3–14 kau est défavorisée, sans être fermée (section 37) ; la branche à 40 pc y prédit Newton. En lentillage faible, entre 50 et 800 kpc, la VCG (bleues en φ = 1, rouges en φ = 0) bat ΛCDM de 5,4 en ln Z mais perd de 11,5 face à une loi unique de type MOND, à cause des rouges (section 40). Sur les profils bruts, cette avance de MOND disparaît : égalité avec ΛCDM par type, et ΛCDM devant de 5,9 avec un isolement spectroscopique (section 43) ; la VCG y est à égalité avec ΛCDM ou un peu derrière. Dans trois environnements ajustés ensemble, avec le champ externe exact de QUMOND, ΛCDM devance MOND de 6,0 et la VCG de 1,8 ; aucun des trois n'est rejeté (section 47).

8. **Concurrence ΛCDM avec rétroaction (Note V44, tour 2).** Sur les 62 galaxies du contrôle, avec Υ, distance et inclinaison en nuisance pour tous et l'évidence de Laplace, des halos DC14 font mieux que μ₂D : Δ(−2 ln Z) de −330 à −1 000 selon le modèle de bruit, intervalles à 95 % sous 0 ; l'échantillonnage emboîté confirme l'approximation de Laplace (`scripts/19_tour3_audit_v44.py`). Au tour 4 (`scripts/22_tour4_efe_corenfw_v44.py`), avec l'effet de champ externe, a₀ libre et le bulbe séparé, DC14 reste devant (−319), mais NFW et coreNFW font jeu égal avec les lois de type MOND ; l'a₀ de μ₂D monte à 0,89 × 10⁻¹⁰ m/s² (1,22 × 10⁻¹⁰ avec l'effet de champ externe). Au tour 5 (`scripts/23_tour5_sidm_cein_v44.py`, `scripts/24_tour5_sidm_importance_v44.py`), SIDM et core-Einasto font jeu égal avec μ₂D, et sans les 5 galaxies extrêmes seul DC14 garde un intervalle sous 0 (sur 53 galaxies). Au tour 6 (`scripts/25_tour6_gnfw_dc14libre_v44.py`), un halo à pente centrale libre bat aussi μ₂D, et DC14 à X libre fait au moins aussi bien que DC14 : les lois universelles de type MOND perdent face aux halos dont la forme centrale s'ajuste. Au tour 7 (`scripts/27_tour7_yang_diversite_v44.py`), au τ de μ₂D, tous les halos (dont le SIDM de Yang 2024, sans paramètre de forme par galaxie) battent μ₂D sur les 62 galaxies mais plus sur les 53 propres ; la corrélation entre γ et la brillance de surface est reproduite par des courbes simulées sous μ₂D ; et sur ces courbes simulées μ₂D bat gNFW (contrôle ajouté, non prévu), alors que c'est l'inverse sur les vraies courbes. Au tour 8 (`scripts/28_tour8_calibration_v44.py`), la calibration par simulations le confirme : gNFW perd sur les 20 témoins où μ₂D est vrai, avec ou sans systématiques injectées, et les vraies données ressemblent aux témoins où SIDM est vrai ; les systématiques testées restent limitées. Au tour 9 (scripts 29 et 30), des systématiques fortes effacent l'avance des halos sur les courbes simulées, mais au prix de résidus trois fois plus grands que ceux des données ; et le filtre ξ de la V38.3 reste sous la borne Cassini en QUMOND (1,55 fois le chiffre AQUAL). Au tour 10 (scripts 31 et 32), les systématiques ramenées au bruit observé ne comblent plus l'écart, sans que cela exclue μ₂D ; et la fenêtre ξ de 8,3 à 14 kau, seule testable par Gaia, est en tension avec Palomar 14 et NGC 2419, contrairement à ξ = 40 pc. Il reste à refaire la comparaison hors SPARC (`scripts/18_tour2_dc14_v44.py`).

**Bilan honnête :** un seul champ khronon ne peut pas jouer les deux rôles (poussière lente au CMB, rapide partout ailleurs) sans mécanisme non linéaire spécifique. La Note 3 conclut plus largement que les mécanismes locaux à champ réel unique sont « morts » : le dépôt ne le démontre pas, seul le no-go n° 10 est recalculé.

## 6. Protocole V41 horodaté (≈ 1,5 page)

- **Protocole gelé avant les données :** `docs/PROTOCOL_INDEPENDENT_V41.md` (commit `5ce2c44`), amendement A (`0201182`). Empreintes SHA-256 dans [`V41_SHA256SUMS.txt`](../V41_SHA256SUMS.txt) pour les trois fichiers gelés (protocole, `scripts/11_run_v41_independent.py`, `tests/test_v41_protocol.py`).
- **Horodatage externe :** DOI Zenodo ou OSF **à renseigner** ([`docs/DOI_V41_A_RENSEIGNER.md`](DOI_V41_A_RENSEIGNER.md)). Aucun DOI n'existe à ce jour.
- **Verdict mécanique actuel : non concluant.** Les catalogues publiés de LITTLE THINGS (Oh+2015) et de THINGS (de Blok+2008) ne donnent pas de profils Vgas(r) et V★(r) séparés ; le corpus Zenodo n'en a que pour SPARC. 24 galaxies exclues (`results/EXCLUSIONS_LOG_V41.csv`). Le contrôle SPARC (62 galaxies) a été exécuté ; aucun score sur données indépendantes.
- **Critères de falsification (Note 4, à instruire avant tout test) :** CDM en difficulté si v_c reste plate jusqu'à 1–2 Mpc pour des galaxies ultra-isolées, sans écart ETG/LTG et avec un effet de champ externe négatif ; MOND pur en difficulté si une coupure universelle de v_c apparaît en milieu ultra-isolé, avec un écart ETG/LTG robuste et sans effet de champ externe.
- **Amendement B (gelé le 18 décembre 2026) :** [`PROTOCOL_V41_AMENDMENT_B.md`](PROTOCOL_V41_AMENDMENT_B.md) ajoute la loi stable H_B de la Note V42 (McGaugh stabilisée, a₀ = 1,071 × 10⁻¹⁰ gelé), élargit les sources admissibles et fixe une règle de décision entre μ₂D et H_B. Empreintes : `V41B_SHA256SUMS.txt`. Sur le contrôle SPARC, à M/L fixe, le classement des deux lois s'inverse entre M1 et M2a (9,8 et 6,9 unités) : seule une décision qui tient sous les deux règles sera dite robuste.
- **Suite :** trouver une source de profils baryoniques séparés hors SPARC (procédure du §6 de l'amendement B), la consigner dans `results/V41B_SOURCES_LOG.csv`, puis scorer une seule fois.
