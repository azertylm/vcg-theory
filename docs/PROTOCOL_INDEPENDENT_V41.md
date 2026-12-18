# Protocole pré-enregistré V41 : validation indépendante de μ₂D(0,77) hors SPARC

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Gelé le :** 18 décembre 2026, avant tout téléchargement ou inspection du corpus Zenodo `10.5281/zenodo.21768240`.
**Origine :** retour de David Flynn (EPS Research) sur la nécessité d'un test hors échantillon.

## 0. Statut

- Travail exploratoire, mené hors du cadre académique, avec des calculs assistés par IA. **Non relu par des pairs.**
- Ce protocole est versionné dans Git **avant** l'inspection des données indépendantes : l'horodatage du commit qui l'introduit fait foi. Toute modification ultérieure doit être un nouveau commit, signalée comme écart au protocole dans le rapport final.
- Portée : un succès sur ces courbes de rotation validerait seulement la **loi empirique** μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)) avec a₀ = 0,77 × 10⁻¹⁰ m/s², hors SPARC. Il **ne lève pas** les 10 obstructions relativistes (classes d'actions fermées) documentées dans `CORPUS_INTEGRAL_V1_V40_2.md` et `HISTORY_V1_V40_2.md`, ni les problèmes ouverts du README (bascule φ, Amas du Boulet, lentillage KiDS, choix de ξ).

## 1. Paramètres gelés (aucun réajustement sur les données indépendantes)

| Modèle | Loi | a₀ gelé | Origine |
| :--- | :--- | :--- | :--- |
| VCG | μ₂D | **0,77 × 10⁻¹⁰ m/s²** | Ajustement hiérarchique SPARC (`scripts/07_audit_v38.py`, valeur exacte 0,7675) |
| RAR de McGaugh | g_obs = g_bar / (1 − e^(−√(g_bar/a₀))) | **1,062 × 10⁻¹⁰ m/s²** | Meilleur ajustement SPARC du même script |
| MOND standard | fonction « simple » ν(y) = ½ + √(¼ + 1/y) | **1,20 × 10⁻¹⁰ m/s²** | Valeur de référence de la littérature |

**Règle M/L gelée** (issue du test V40.3, `results/SPARC_V40_3_REPORT.md`) :

- **Référence principale M1 :** Υ_disque = 0,50, Υ_bulbe = 0,70 (3,6 µm).
- **Variante secondaire pré-enregistrée M2a :** Υ_disque linéaire en log₁₀Σ₀ de 0,35 (log₁₀Σ₀ ≤ 1,5) à 0,65 (log₁₀Σ₀ ≥ 3,0), bornée sur [0,35 ; 0,65], Υ_bulbe = 0,75 ; le Σ₀ qui fixe Υ est celui calculé avec Υ_disque = 0,50. M2a est retenue parce qu'en V40.3 elle ramène l'excès TRGB/Céphéides sous 2σ ; elle est rapportée à côté de M1, jamais à sa place.
- **Interdit :** tout ajustement de M/L, de distance ou d'inclinaison galaxie par galaxie sur les jeux indépendants (le modèle M3 de la V40.3 n'est pas utilisé).
- Gaz : les profils Vgas publiés sont pris tels quels (correction hélium incluse si la source l'inclut, sinon facteur 1,33 appliqué et signalé). Les mêmes Υ sont appliqués aux trois modèles.

## 2. Échantillons et critères d'inclusion (neutres, indépendants du modèle)

Les critères sont appliqués **avant** tout calcul de résidu. Aucune exclusion ne peut être décidée après examen des résidus. Les exclusions spécifiques au paramètre ω de Flynn ne sont **pas** appliquées.

**Points retenus (tous jeux) :** r > 0, V_obs > 0, errV / V_obs < 0,15, g_bar > 0.

**Contrôle interne — SPARC haute qualité** (`data/sparc/`) : Q == 1 ; N_pts ≥ 10 points retenus ; 30° ≤ i ≤ 85°.

**Validation indépendante 1 — LITTLE THINGS hors SPARC :** toute galaxie du relevé absente de `data/sparc/` (noms normalisés et alias), avec N_pts ≥ 6 en analyse principale (les naines ont des profils courts) et une analyse de sensibilité à N_pts ≥ 10 ; 30° ≤ i ≤ 85° si l'inclinaison est fournie ; décomposition baryonique publiée et vérifiable (Vgas, Vdisk, Vbul, ou profils de masse publiés convertibles sans hypothèse supplémentaire).

**Validation indépendante 2 — THINGS hors SPARC :** mêmes critères qu'au point précédent, avec N_pts ≥ 10 en analyse principale.

**WALLABY DR2 :** mis en réserve pour une phase V41.2, seulement si des profils baryoniques homogènes existent.

**Baryons manquants :** toute galaxie sans décomposition baryonique publiée et vérifiable est exclue et tracée dans `results/EXCLUSIONS_LOG_V41.csv` (nom, relevé, motif). Aucune masse baryonique approximée ou reconstruite n'est autorisée.

**Recouvrement :** une galaxie présente à la fois dans SPARC et dans un relevé indépendant n'entre que dans le contrôle SPARC.

## 3. Métriques (calculées à l'identique pour μ₂D, McGaugh et MOND simple)

Résidu par point : Δ = log₁₀(g_obs / g_pred), g_obs = V_obs² / r, g_pred = g_bar ν(g_bar / a₀).

1. **Biais moyen** ⟨Δ⟩ (moyenne par galaxie, puis moyenne sur les galaxies) et son erreur bootstrap.
2. **Dispersion RMS** (dex) sur tous les points.
3. **χ² réduit** avec σ_i² = (2 errV_i / (V_obs,i ln 10))² + σ_int², où σ_int est déterminé **une seule fois** par modèle sur le contrôle SPARC haute qualité (valeur rendant χ²_réd = 1), puis gelé pour les jeux indépendants.
4. **Δ(−2 ln L)** de μ₂D face à McGaugh avec la même vraisemblance gaussienne en log g_obs (positif = μ₂D moins bon).
5. **Pente immunisée aux distances** dΔ/dlog₁₀Σ₀, Σ₀ = (Υ_disque L[3,6] + 1,33 M_HI) / (2π R_d²), si L[3,6] (ou une luminosité équivalente publiée), M_HI et R_d sont disponibles ; sinon la pente n'est pas calculée pour ce jeu et le rapport le dit.
6. Incertitudes : bootstrap par galaxie, **2 000 tirages, graine 20261218**.
7. Sous-échantillon « naines riches en gaz » : f_gas = M_gaz / M_baryons > 0,5 (avec la règle M/L du modèle).

## 4. Verdict (écrit avant exécution)

Évalué séparément pour LITTLE THINGS et THINGS, en M1 (principal) et M2a (secondaire) :

- **Cohérent (passe)** si les trois conditions tiennent : |⟨Δ⟩| < 0,05 dex ; RMS ≤ 1,25 × le RMS du contrôle SPARC haute qualité pour le même modèle et la même règle M/L ; pente Σ₀ compatible avec 0 à moins de 2σ (ou non calculable, ce qui est alors signalé).
- **Échec clair** si au moins une condition tient : |⟨Δ⟩| > 0,10 dex à plus de 3σ sur les naines riches en gaz ; ou Δ(−2 ln L) > 10 face à McGaugh sur un jeu indépendant propre.
- **Non concluant** dans tous les autres cas, ou si un jeu compte moins de 8 galaxies retenues.

## 5. Engagements

- Le verdict est publié intégralement dans le dépôt, **y compris en cas d'échec**.
- Le recouvrement avec SPARC et toutes les exclusions sont listés nommément.
- Les étapes sont séparées : (1) ce protocole ; (2) inspection du corpus et mesure du recouvrement, **sans aucun calcul de résidu** ; (3) calcul des métriques une fois les étapes 1 et 2 versionnées.

---

## Amendement A (18 décembre 2026, 12 h) — rédigé APRÈS l'inspection de structure, AVANT tout score

**Statut de transparence.** Cet amendement est postérieur au commit `027ca1e` (inspection de la structure du corpus Zenodo et recouvrement avec SPARC). À ce moment, **aucun résidu ni score μ₂D / McGaugh / MOND n'avait été calculé** sur LITTLE THINGS, THINGS ou WALLABY ; en revanche, la liste des colonnes et le nombre de points par galaxie étaient connus. Le texte gelé ci-dessus (commit `5ce2c44`, antérieur à toute inspection) **reste l'analyse principale**. Les points de l'amendement qui diffèrent sont calculés **en plus** et rapportés comme analyses secondaires, jamais à la place.

Ajouts et précisions (compatibles avec le texte gelé) :

- **A1. Périmètre V41.1 :** contrôle SPARC, LITTLE THINGS hors SPARC, THINGS hors SPARC. Hors périmètre : WALLABY DR2 (sans décomposition baryonique homogène certifiée), CMB, Cassini.
- **A2. Δ(−2 ln L)** est aussi rapporté face à MOND standard (a₀ = 1,20, ν simple), en plus de McGaugh.
- **A3. Déduplication :** noms normalisés et alias NGC/UGC/DDO/IC, plus coordonnées (séparation < 1 arcmin) quand les deux sources en donnent.
- **A4. std(S_io)** n'est pas un critère de verdict (déclassé par la V40.3 : dispersion intrinsèque de 0,09 à 0,15 dex quel que soit le M/L).
- **A5. Profils baryoniques admis :** Vgas, Vdisk, Vbul publiés, ou profils de densité surfacique publiés (Oh et al. 2015 ; de Blok et al. 2008) convertis par la formule standard d'un disque fin, sans paramètre libre ; la conversion est versionnée dans un script.

Variantes secondaires (calculées en plus de l'analyse principale) :

- **S1. Nombre de points :** N ≥ 10 pour tous les jeux (l'analyse principale garde N ≥ 6 pour LITTLE THINGS, N ≥ 10 pour THINGS).
- **S2. Pente Σ₀ en régime profond** (g_bar < 3 × 10⁻¹¹ m/s²) seulement (l'analyse principale utilise tous les points).
- **S3. Naines riches en gaz :** f_gas > 0,70 (l'analyse principale garde f_gas > 0,5).
- **S4. Verdict :** si M1 et M2a donnent des verdicts différents, le résultat global est « non concluant ».

Rien dans cet amendement ne modifie les a₀ gelés, la règle M/L, le filtre errV/V < 0,15, la graine ni le nombre de tirages.
