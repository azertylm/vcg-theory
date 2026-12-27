# VCG — Historique V1 → V40.2 (362 résultats)

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Mise à jour :** 18 décembre 2026
**Statut :** recherche exploratoire, calculs assistés par IA, non relue par des pairs.

**Sources et limites.** Ce document reprend les notes présentes dans le dépôt (V36.1 → V38.2 et V40.2) et le brief de l'auteur du 18 décembre 2026. Les notes V38.1, V38.3 et V38.4 → V40.1 ne sont pas dans le dépôt : leurs résultats (dont 300–302 et 307–310) sont rapportés tels que l'auteur les décrit et **ne sont pas présentés comme vérifiés**. Tout chiffre non produit par un script du dépôt porte la mention « non recalculé ». Les chiffres produits par les scripts sont dans `results/`.

---

## 1. Chronologie par cycle

| Cycle | Contenu | Statut |
| :--- | :--- | :--- |
| V1 – V11.1 | Base historique : branche haute 1D, Forme S, catalogue de 23 obstructions, borne Cassini ξ ≥ 8 200 UA. Figée au tag `v11.1-legacy` et dans `archive/v11.1/`. | Archive ; ne pas mélanger ses valeurs (a₀ = 1,20e-10, c₂, c₁₄) avec V38+ |
| V12 – V29 | Extensions galactiques, loi fermée μ₂D, filtre O_ξ. | Notes non versées |
| V30 – V37 | Cycle cosmologique, AMR, Hořava, mimétique, trous noirs précoces. | Audité ; errata au registre (§2) |
| V38.0 – V38.4 | Erratum ξ⁻³ (la loi ξ⁻⁷ est retirée), exclusion de la Branche B (3,1–4,1 kau), recalibration SPARC a₀ = 0,77e-10 m/s², mécanisme d'expulsion (R_pol = 0,21) et tension avec les TDGs. | V38.0 et V38.2 dans le dépôt ; V38.1, V38.3, V38.4 non versées |
| V38.5 – V40.1 | Les 10 classes d'actions fermées et le méta-théorème des 3 axiomes A, B, C ; piège de l'erreur de distance sur R_d. | Notes non versées ; non recalculé, sauf le ratio du 10e no-go (script 09) |
| V40.1 – V40.2 | Estimateurs Σ₀ (∝ D⁰) et S_io, systématiques Υ\*, RAR à z = 2, protocoles Gaia DR4 et Euclid. | Note V40.2 dans `archive/notes_historiques/v38_v40/` ; Rés. 359 et 362 en partie recalculés (script 09) |

## 2. Registre des rétractations et corrections

| Élément | Correction | Source |
| :--- | :--- | :--- |
| V30.0 | Loi ξ⁻⁷ → ξ⁻³ pour Q₂ ; le facteur 1/6 devient 1/15 | `docs/notes`, V38.0 ; `scripts/08_verification_v38_3.py` |
| Branche B | 3,1–4,1 kau exclue par Cassini | `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` |
| a₀ | 0,875e-10 → 0,77e-10 m/s² ; l'accord à 1,4 % avec cH_Λ/(2π) est retiré | idem |
| Quench 9 Myr, expulsion V25–V38.3 | Suspendus | idem |
| TDGs en φ = 1 | Réfutées par Lelli et al. 2015 (d'après le brief) | non recalculé |
| ln B de V35.2 | Retiré : aucune vraisemblance n'était fournie | idem |
| Dérive c_T = c (V36.1) | Corrigée | idem |
| Préfacteur 3π²/5 (V36.2) | Corrigé | idem |
| Rés. 279 (V36.1), dictionnaire Hořava | Corrigé : tensoriel, α_⊥ = 2φ(1 − μ)K², α_∥ = 2φ(1 − (xμ)′)K² | `docs/NOTE_V42_ACTION_SELLE1.md` |
| c_s = 0,0724 c (V28 bis → V36.1) | Formule hors BPS et a₀ retiré ; R304 et R306 à refaire | idem |
| Rés. 255B (V30.1), dispersion réelle à tout k | Fausse pour μ₂D au-delà de x = 2 + √3 (instabilité le long du champ) | idem, `scripts/13_action_selle1_v42.py` |
| c₂ = 2 × 10⁻³ (V29–V30) | En tension avec les bornes cosmologiques transposées (c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³) ; tension non confirmée par le calcul Boltzmann du 24 décembre 2026 : c₂ < 5,8 × 10⁻³ à 95 %, 2 × 10⁻³ permis ; constants.yaml inchangé | `docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md`, `docs/NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md` (section 23), `scripts/35_tour11_contraintes_c2_v44.py` |
| Énergie noire | La VCG ajoute Λ à la main (w = −1) ; l'énergie de polarisation n'est pas de l'énergie noire (≤ 4,4 × 10⁻⁶ ρ_Λc² en moyenne) | idem |

## 3. Les 10 classes d'actions fermées (méta-théorème des axiomes A, B, C)

Le dépôt parle d'un **catalogue** d'obstructions, pas d'une preuve formelle absolue. Les nombres ci-dessous sont ceux des notes V38.4 → V40.1, **non recalculés** ici, sauf le n° 10 (ratio 217, script 09).

| N° | Classe | Obstruction rapportée |
| :--- | :--- | :--- |
| 1 | VCG expulsion (V38.4) | R_pol = 0,21, énergie 5 fois trop faible |
| 2 | VCG-SF une métrique (V38.5) | Double comptage de +0,43 à +0,55 dex |
| 3 | VCG-SF disforme (V38.7) | GW170817 ⇒ \|α₂\| = 3,35e-6, soit 1 675 fois la borne |
| 4 | VCG-Uni / AeST-K(Q) (V38.8) | Ly-α : c_s² ≤ 3e-10 ⇒ densité statique ≥ 60 000 fois celle de la Voie lactée |
| 5 | Dipolaire BLT/BH (V39.0) | Fantôme, instabilité UV −k²ξ² |
| 6 | Verlinde / non-local DEW (V39.1) | Saturne 8,4e6 fois la borne ; z_eq = 545 < z_CMB |
| 7 | Inertie modifiée (V39.2) | Déficit de lentillage 3,8 fois à 30 kpc, 30,3 fois à 300 kpc |
| 8 | Couplage baryon–matière noire (V39.4) | σ/m ≥ 0,126 cm²/g, 126 fois les limites CMB/Ly-α |
| 9 | Horndeski c_T = c et Palatini (V40.0) | Invariance conforme de Maxwell 4D ; vide Palatini = RG |
| 10 | f(T), f(Q), bimétrique (V40.1) | \|Q_FLRW(0)\| / \|Q_gal(a₀)\| = 217 fois (**recalculé : 217,0**) |

## 4. Socle phénoménologique et tests 2027–2029

| Élément | Valeur | Statut |
| :--- | :--- | :--- |
| Loi galactique | μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)), a₀ = (0,77 ± 0,02)e-10 m/s² | Ajustement hiérarchique de `06_sparc_fit.py` ; dispersion 0,0570 dex |
| Cassini / Saturne | ξ ≥ 5,2 kau (2σ) ; ξ ≥ 8,3 kau ; Branche A 40 pc ; fenêtre 8,3–14 kau (tension avec Palomar 14) | `08`, `09`, `vcg_checks.py` (facteur 1/15) |
| Test n° 1 : pente Σ₀ | ΛCDM −0,079 dex/dex ; μ₂D 0,000 ; biais Υ\* −0,0037 (SPARC), −0,0063 (WALLABY), −0,0009 (gaz-dominé) | Biais recalculés (script 09) ; pente ΛCDM et SNR (4,7, 13,3, 29,2 σ) non recalculés |
| Pente Σ₀ sur SPARC local | +0,017 ± 0,026 (135 galaxies, voir README) ; +0,10 ± 0,06 (gaz-dominé, 30 galaxies) | `scripts/mu2d_sparc.py`, estimateur grossier (voir README) |
| Test n° 2 : lentillage Euclid | v_WL(500 kpc) de 189,1 à 127,6 km/s quand b_eff → 0 | Non recalculé |
| Test n° 3 : binaires Gaia DR4 | Fenêtre 8,3–14 kau, pic +11–12 % à log g_N = −11 ; Branche A γ_g = 1,0000 | Non recalculé ; filtre `nss_acceleration` requis |

Estimateur S_io (D⁰, sin(i)⁰) : décrit dans les notes, **non implémenté ici**.
