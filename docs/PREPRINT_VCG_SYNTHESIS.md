# VCG : synthèse du programme, état des tests et limites (ébauche de préprint)

**Auteur :** Valentin Richaud (`contact@alphabette.fr`). **Date :** 18 décembre 2026. **Statut :** ébauche, travail exploratoire assisté par IA, non relu par des pairs. Cible : 10 à 15 pages.

> **Plan provisoire.** Les Notes n° 4 à 8 du lot « VCG_Reflexions_V41 » n'étaient pas disponibles lors de la rédaction de cette ébauche, et le plan en six sections de la Note n° 8 n'a pas pu être consulté. Les six sections ci-dessous sont construites **uniquement** sur ce que le dépôt contient (README, registres, résultats JSON, Notes 1 à 3). Elles sont à aligner sur la Note n° 8 avant toute rédaction définitive. Aucun chiffre n'est introduit ici : chaque nombre renvoie à un fichier du dépôt, ou porte la mention « non recalculé ».

## 1. Introduction et statut des résultats

À écrire (≈ 1 page) : question posée (un champ de temps, le khronon, peut-il jouer le rôle de matière noire froide à grande échelle et de gravité modifiée dans les galaxies calmes ?) ; statut exploratoire ; convention « un chiffre publié = un script ».

- Ce qui est recalculé : `results/AUDIT_GLOBAL_V1_V40_2.md`.
- Ce qui est retiré : `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md`.
- Ce qui n'est pas vérifié : résultats 300–302 et 307–310 (notes V38.1, V38.3 absentes).

## 2. Cadre théorique : le khronon et la loi galactique

À écrire (≈ 2 pages) : deux phases (selle 0 : poussière ; selle 1 : régime galactique), séparation temps/espace par un vecteur unitaire de type temps (Note 1).

- La loi μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)) est une **fonction d'interpolation ajustée**, pas une quantité dérivée d'une action. L'action ne la produit pas encore.
- Argument de la Note 1 : un seul invariant cinétique soude φ̇² et (∇φ)² ; le khronon sépare Q (temps) et Y (espace). Démonstration en trois actes (cT = c, poussière froide au CMB, régime quasi statique) : **non recalculée**.
- Quatre murs ouverts : caustiques, origine de a₀, stabilité non linéaire, contraintes PPN.

## 3. Test galactique : SPARC et pentes immunisées

À écrire (≈ 3 pages), à partir de `results/SPARC_V40_2_REPORT.md`, `results/SPARC_V40_3_REPORT.md` et de la section « a₀ et tailles d'échantillon » du README.

- Ajustement μ₂D : à égalité approximative avec McGaugh, pas meilleur (`scripts/07_audit_v38.py`).
- Pentes Σ₀ et S_io : estimateurs grossiers à Υ★ fixes (V40.2), puis gradients de M/L (V40.3). L'excès à distances précises dépend du modèle de M/L.
- Test indépendant V41 : protocole gelé avant les données (`docs/PROTOCOL_INDEPENDENT_V41.md`, empreintes dans `V41_SHA256SUMS.txt`). Verdict mécanique : **non concluant**, faute de profils baryoniques séparés pour LITTLE THINGS et THINGS (`results/V41_INDEPENDENT_REPORT.md`).

## 4. Contraintes locales, cosmologiques et catalogue d'obstructions

À écrire (≈ 2 pages).

- Système solaire : Q₂ ∝ ξ⁻³ avec le facteur 1/15 ; bornes de Cassini et de Saturne (`constants.yaml`, `scripts/08_verification_v38_3.py`).
- Catalogue de dix classes d'obstructions : un seul ratio recalculé (n° 10), trois bornes ou ratios versionnés, six fiches documentaires (`results/nogo_bounds_check.json`). Ce n'est pas une preuve formelle.
- Réserve Lyman-α : en φ = 0 la croissance est newtonienne, les bornes dérivées en gravité newtonienne s'appliquent.
- Points analytiques non recoupés : décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité, verrou A'.

## 5. Deux murs de la théorie : caustiques et origine de a₀

À écrire (≈ 3 pages), à partir des Notes 2 et 3 (`notes/reflexions_v41/`).

- Caustiques (Amas du Boulet) : la voie proposée est un champ complexe quasi libre. Contraintes rappelées par la note : absence de choc, singularités de phase aux vortex, borne Lyman-α sur la masse. Rien n'est simulé ; la masse du boson reste indéterminée (`constants.yaml`).
- Origine de a₀ : trois hypothèses (horizon de Sitter, émergence dans un condensat, sélection dans ΛCDM). La coïncidence avec cH_Λ/(2π) est un ordre de grandeur (11 % d'écart avec 0,77 × 10⁻¹⁰ m/s²), non une dérivation. Le discriminant proposé est a₀(z) à z ≈ 1–2.

## 6. Limites, tests décisifs et reproductibilité

À écrire (≈ 2 pages).

- Questions ouvertes : action complète de la bascule φ : 0 → 1 et expulsion de la poussière ; tension avec KiDS sur le déclin du lentillage ; choix de ξ ; réglage fin de cT = c.
- Tests à venir : pentes sur WALLABY/SKA, a₀(z), lentillage à grand rayon, Gaia DR4 : chiffres de prévision **non recalculés**.
- Reproductibilité : `python run_all.py`, `python scripts/audit_all_v1_v40_2.py`, `pytest -v` ; empreintes des fichiers gelés dans `V41_SHA256SUMS.txt`.
