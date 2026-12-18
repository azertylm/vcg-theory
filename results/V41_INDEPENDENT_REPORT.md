# V41 — exécution du protocole gelé

*Calculs assistés par IA, non relus par des pairs.*

Protocole : [`docs/PROTOCOL_INDEPENDENT_V41.md`](../docs/PROTOCOL_INDEPENDENT_V41.md) (texte principal `5ce2c44`, amendement A `0201182`). Aucun paramètre ajusté. Bootstrap par galaxie : 2000 tirages, graine 20261218.

## 1. Jeux indépendants

| Jeu | Statut |
|---|---|
| LITTLE THINGS hors SPARC | **non exécuté** : tables baryoniques non récupérées : cdsarc.cds.unistra.fr refusé par le proxy (HTTP 403) et vizier.cds.unistra.fr derrière une page anti-robot ; contenu de J/AJ/149/180 non vérifié |
| THINGS hors SPARC | **non exécuté** : tables baryoniques non récupérées : cdsarc.cds.unistra.fr refusé par le proxy (HTTP 403) et vizier.cds.unistra.fr derrière une page anti-robot ; contenu de J/AJ/136/2648 non vérifié |

Conséquence mécanique (protocole §4) : moins de 8 galaxies retenues par jeu, donc **non concluant** pour LITTLE THINGS et THINGS. Ce n'est pas un résultat scientifique : c'est l'absence de données baryoniques vérifiables dans cette session.

## 2. Jeu 0 — contrôle interne SPARC haute qualité

62 galaxies (Q = 1, ≥ 10 points avec errV/V < 0,15, 30° ≤ i ≤ 85°), 1543 points. σ_int est calibré ici (χ² réduit = 1 par construction) puis gelé pour les jeux indépendants.

### Règle M1

| Modèle | biais (dex) | RMS (dex) | σ_int | Δ(−2 ln L) vs McGaugh | vs MOND simple | pente Σ₀ (tous) | pente Σ₀ profond (S2) |
|---|--:|--:|--:|--:|--:|--:|--:|
| mu2D_0.77 | +0.026 ± 0.014 | 0.130 | 0.121 | -19.2 | +71.2 | -0.021 ± 0.028 (-0.8σ) | -0.041 ± 0.032 (-1.3σ) |
| McGaugh_1.062 | +0.028 ± 0.014 | 0.131 | 0.121 | +0.0 | +90.4 | -0.018 ± 0.030 (-0.6σ) | -0.036 ± 0.032 (-1.1σ) |
| MOND_simple_1.20 | +0.004 ± 0.014 | 0.127 | 0.118 | -90.4 | +0.0 | -0.018 ± 0.029 (-0.6σ) | -0.035 ± 0.032 (-1.1σ) |
| MOND_MLS_1.20 | +0.009 ± 0.013 | 0.128 | 0.118 | -71.9 | +18.5 | -0.013 ± 0.030 (-0.4σ) | -0.034 ± 0.031 (-1.1σ) |

### Règle M2a

| Modèle | biais (dex) | RMS (dex) | σ_int | Δ(−2 ln L) vs McGaugh | vs MOND simple | pente Σ₀ (tous) | pente Σ₀ profond (S2) |
|---|--:|--:|--:|--:|--:|--:|--:|
| mu2D_0.77 | +0.001 ± 0.015 | 0.132 | 0.123 | +11.7 | -59.9 | -0.085 ± 0.027 (-3.1σ) | -0.095 ± 0.030 (-3.2σ) |
| McGaugh_1.062 | +0.004 ± 0.015 | 0.132 | 0.122 | +0.0 | -71.6 | -0.081 ± 0.027 (-2.9σ) | -0.089 ± 0.030 (-3.0σ) |
| MOND_simple_1.20 | -0.021 ± 0.015 | 0.135 | 0.125 | +71.6 | +0.0 | -0.081 ± 0.028 (-2.9σ) | -0.089 ± 0.030 (-3.0σ) |
| MOND_MLS_1.20 | -0.016 ± 0.014 | 0.133 | 0.124 | +29.3 | -42.2 | -0.076 ± 0.028 (-2.7σ) | -0.088 ± 0.030 (-2.9σ) |

**Exploratoire (hors protocole)** : a₀ libre de μ₂D sur ces galaxies, M1 : 0.907 × 10⁻¹⁰ ; M2a : 0.764 × 10⁻¹⁰ m/s² (minimisation de la somme des Δ², sans nuisances).

## 3. Lecture

- Contrôle SPARC (M1) : μ₂D biais +0.026 dex, RMS 0.130 ; McGaugh biais +0.028, RMS 0.131 ; Δ(−2 ln L) μ₂D − McGaugh = -19.2 (positif = μ₂D moins bon).
- Meilleure vraisemblance sur le contrôle : M1 → MOND_simple_1.20, M2a → McGaugh_1.062. À M/L fixe et sans nuisances, μ₂D(0,77) n'est pas le meilleur modèle du contrôle : les a₀ gelés viennent d'ajustements avec nuisances (M/L, distance, inclinaison par galaxie).
- Pente Σ₀ (tous points) de μ₂D : M1 -0.021 (-0.8σ), M2a -0.085 (-3.1σ) : la pente du contrôle dépend du M/L supposé, comme en V40.3.
- Le contrôle SPARC n'est pas un test indépendant : a₀ = 0,77 et 1,062 ont été ajustés sur SPARC (avec nuisances). Il sert à calibrer σ_int et le RMS de référence.
- **Verdict V41 : non concluant, faute de données indépendantes exploitables** (aucune table baryonique vérifiée pour LITTLE THINGS et THINGS).

SHA-256 des résultats : `5bb4f0787adc48018cecd91878cf6ed2d7fee01a4de1e8e1693039704b586a48`.
