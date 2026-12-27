# Note V59 — Tour 9 : systématiques fortes et filtre ξ

[← V58](NOTE_V58_TOUR_08_CALIBRATION.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V60 →](NOTE_V60_TOUR_10_CLOTURE_SPARC.md)

**En une phrase :** Des systématiques fortes effacent l'avance des halos, mais elles ne sont pas réalistes.

*Sections 18 et 19 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 18. Tour 9 — protocole et engagements avant le calcul

*Écrit le 20 décembre 2026, avant tout code du tour 9, en réponse à Gemini. Les sections 1 à 17 restent figées.*

### Ce que Gemini apporte

- **Des systématiques asymétriques.** Celles du tour 8 avaient une moyenne nulle. Il propose le lissage par le faisceau, une erreur résiduelle sur la correction de pression des naines, un gauchissement et des mouvements non circulaires doublés. Je reprends ses ordres de grandeur, sans avoir relu les articles.
- **Des témoins où DC14 est vrai,** pour ne plus dépendre d'un seul halo simulé.
- **Une règle réparée,** fondée sur z_sys = (Δ observé − moyenne des témoins « systématiques fortes ») / écart-type, sans borne basse sur le monde halo.
- **Deux questions pièges.** Le triplet des τ sous systématiques asymétriques ; la cohérence entre le Q₂ du script 07 (1,31 × 10⁻²⁷ s⁻² à 8,3 kau) et un solveur QUMOND.
- **Le filtre ξ.** Deux formes locales, ν_eff = 1 + (ν − 1) S, avec F1 : S = (r/ξ)^p / (1 + (r/ξ)^p), et F2 : la même avec ξ(M) = ξ₀ (M/M☉)^(1/3). Sa règle : la fenêtre survit s'il existe (ξ₀, p ≤ 4) avec Q₂ < 5,2 × 10⁻²⁷ s⁻² et α_DR4 ≥ 0,08 ; elle est fermée si, à p = 4, tout ξ₀ compatible avec Cassini donne α_DR4 < 0,05.
- **Ses paris.**
  - Δ = gNFW − μ₂D sur les témoins DC14 vrai : −310 dans [−410 ; −210] (62, τ libre), −280 dans [−380 ; −180] (62, τ de μ₂D), −130 dans [−210 ; −50] (53, τ libre), −75 dans [−145 ; −10] (53, τ de μ₂D).
  - Sur les témoins « systématiques fortes » : +95 dans [+10 ; +180], +115 dans [+20 ; +210], +75 dans [+10 ; +140], +90 dans [+15 ; +165] (mêmes colonnes).
  - À ξ = 9,5 kau : α_DR4 = 0,14 dans [0,11 ; 0,17] ; Q₂ = 6,5 × 10⁻²⁷ dans [2,5 × 10⁻²⁷ ; 1,4 × 10⁻²⁶] pour p = 2 ; Q₂ = 2,2 × 10⁻²⁷ dans [0,9 × 10⁻²⁷ ; 4,5 × 10⁻²⁷] pour p = 4.
- **Son compteur :** particules 76 %, hybride 16 %, trous noirs primordiaux 6 %, MOND seul 2 %.
- **Sa règle (tour 9).**
  - Forte (82 / 10) : z_sys ≤ −3 sur les 62 et les 53, aux deux τ, et Δ observé au plus au 95ᵉ centile des témoins DC14 vrai ou SIDM vrai.
  - Modérée (79 / 13) : z_sys ≤ −3 sur les 62 aux deux τ, mais −3 < z_sys ≤ −1 sur les 53 au τ de μ₂D.
  - Sauvetage hybride (73 / 19) : z_sys > −2 sur les 62 et les 53 au τ de μ₂D, et Δ observé au-dessus du 95ᵉ centile des témoins DC14 vrai.
  - Sinon, rien ne bouge.

### Protocole du tour 9

**A. Galaxies** (cadre du tour 8, script 28 importé : mêmes ajustements, 150 points vivants, repondération au τ de μ₂D, μ₂D et SIDM de Yang par Laplace).

1. **Témoins « systématiques fortes » (10 tirages).** Vérité μ₂D à son maximum, avec le gradient de M/L du tour 8, puis, dans cet ordre :
   - **Pression** (seulement si V_max < 80 km/s) : V² − 2 σ_r² (r/R_d) e^(1 − r/R_d), σ_r ~ U(6 ; 10) km/s.
   - **Gauchissement :** V × sin(i + Δi(r)) / sin(i), Δi = 0 jusqu'à 2 R_d puis linéaire jusqu'à ±Δi_max au dernier point, Δi_max ~ U(5° ; 8°), signe au hasard.
   - **Faisceau :** convolution gaussienne de V(r) le long du rayon (courbe prolongée en −r par antisymétrie), de largeur r_b ~ U(0,3 ; 0,7) R_d.
   - **Mouvements non circulaires doublés :** la forme du tour 8, avec A_med = 2 max(4,5 km/s ; 0,05 V_max) et A borné à min(50 km/s ; 0,5 V_max).
   - V reste au moins à 0,3 fois sa valeur sans systématiques. Le bruit de fond τ_base est réglé sur le premier tirage (deux corrections) pour que μ₂D retrouve τ = 0,0416.
2. **Témoins DC14 vrai (6 tirages) :** vérité DC14 à son maximum, avec le (σ, τ) de DC14 du tour 5 (τ = 0,0233).
3. **Mêmes tableaux qu'au tour 8,** plus z_sys et le triplet des τ.

**B. Filtre ξ et Cassini** (nouveau script, a₀ = 0,77 × 10⁻¹⁰ m/s² gelé, g_ext = 2,32 × 10⁻¹⁰ m/s²).

1. **Question piège de Gemini :** le filtre de la V38.3 (l'opérateur (1 − ξ²∇²)⁻¹ du script 07) passé en mode QUMOND dans le solveur du script 07, et par sa méthode des noyaux, à 8,3 et 9,5 kau. On compare au 1,31 × 10⁻²⁷ du mode AQUAL. Ce filtre n'est pas local : le solveur de la Note V45 ne peut pas l'exprimer tel quel.
2. **Filtres locaux F1 et F2 :** dans la quadrature de la Note V45, ν − 1 est remplacé par S(r)(ν − 1). Contrôle : S = 1 redonne 3,642 × 10⁻²⁶.
3. **Binaires larges :** au premier ordre, le gain angulairement moyen devient 1 + S(r)(gain sans filtre − 1) pour un filtre local. α_DR4 est calculé avec le traducteur du script 07. Contrôle : la loi simple de référence redonne α = 1.
4. **Grille :** ξ₀ de 3 à 60 kau, p = 2 et 4. On applique la règle de Gemini telle qu'il l'a écrite.

### Mes prédictions, avant le calcul

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Q1 | Témoins DC14 vrai, 62, τ libre : moyenne de Δ dans [−330 ; −150] | 60 % |
| Q2 | Témoins « systématiques fortes », 62, τ libre : moyenne de Δ au-dessus de +100 | 70 % |
| Q3 | Témoins « systématiques fortes », 53, τ de μ₂D : moyenne de Δ au-dessus de +50 | 65 % |
| Q4 | Données, 62, τ libre : z_sys ≤ −3 | 85 % |
| Q5 | Données, 53, τ de μ₂D : z_sys ≤ −3 | 60 % |
| Q6 | Témoins « systématiques fortes » : τ moyen de gNFW au moins celui de μ₂D | 70 % |
| Q7 | Filtre de la V38.3 en QUMOND à 8,3 kau : à moins d'un facteur 3 du chiffre AQUAL (1,31 × 10⁻²⁷) | 65 % |
| Q8 | Règle de Gemini sur F1 : la fenêtre survit (Q₂ < 5,2 × 10⁻²⁷ et α_DR4 ≥ 0,08 pour un ξ₀, avec p ≤ 4) | 50 % |

### Mes règles de mise à jour, fixées avant le calcul

- **Vers la particule.** z_sys ≤ −3 sur les 62 et sur les 53, aux deux τ. Alors la particule passe de 78 à 81 % et l'hybride de 12 à 9 %.
- **Vers l'hybride.** Sur les 53 au τ de μ₂D, z_sys > −2. Alors l'hybride passe de 12 à 15 % et la particule de 78 à 75 %.
- **Sinon,** rien ne bouge. La partie B (filtre ξ) ne change pas mes chiffres : elle porte sur la forme du filtre, pas sur la nature de la matière noire.

## 19. Tour 9 — résultats

*Ajoutés le 20 décembre 2026, après le calcul. Les sections 1 à 18 restent figées, la section 18 depuis le commit 05b978b (16 h 35).*

Partie A : [`scripts/29_tour9_systematiques_dc14_v44.py`](../scripts/29_tour9_systematiques_dc14_v44.py) → [`results/tour9_systematiques_dc14_v44.json`](../results/tour9_systematiques_dc14_v44.json), environ 1 h 25 sur 2 cœurs, 992 échantillonnages emboîtés. Partie B : [`scripts/30_tour9_filtre_xi_v44.py`](../scripts/30_tour9_filtre_xi_v44.py) → [`results/tour9_filtre_xi_v44.json`](../results/tour9_filtre_xi_v44.json), 30 s. Δ = −2 ln Z du modèle moins celui de μ₂D.

**A. Le réglage du bruit a échoué.** Avec les systématiques fortes, μ₂D retrouve τ = 0,119 avec τ_base = 0,035, et encore 0,112 avec le bruit de fond réduit au minimum (τ_base = 0,001). Le réglage prévu (τ = 0,042) est donc impossible : ces systématiques, aux amplitudes proposées, laissent à elles seules près de trois fois plus de résidus corrélés que les vraies données.

**B. gNFW face à μ₂D (moyenne ± écart-type des témoins).**

| | 62, τ libre | 62, τ de μ₂D | 53, τ libre | 53, τ de μ₂D |
| :--- | :-: | :-: | :-: | :-: |
| Vraies données (tour 8) | −286,1 | −267,7 | −141,5 | −47,8 |
| μ₂D + systématiques fortes (10) | +4,7 ± 23,4 | −35,3 ± 20,4 | +0,7 ± 20,8 | −13,4 ± 18,0 |
| z_sys des données | −12,4 | −11,4 | −6,8 | −1,9 |
| DC14 vrai (6) | −195,1 ± 38,7 | −212,7 ± 28,0 | −66,2 ± 37,1 | −54,7 ± 21,2 |

- Ces systématiques effacent l'avance de gNFW : sur leurs témoins, gNFW et μ₂D font à peu près jeu égal.
- Sur les 62, les vraies données restent très loin de ces témoins (12 écarts-types). Sur les 53 au τ de μ₂D, elles y entrent presque (z = −1,9).
- Les témoins DC14 vrai ressemblent aux données sur les 53 au τ de μ₂D (−54,7 contre −47,8). Sur les 62, les données vont plus loin qu'eux (z = −2,4 à τ libre).

**C. Le triplet des τ (question de Gemini).**

| τ moyen | μ₂D | gNFW | SIDM de Yang |
| :--- | :-: | :-: | :-: |
| μ₂D + systématiques fortes | 0,115 | 0,082 | 0,083 |
| DC14 vrai | 0,038 | 0,018 | 0,017 |
| Vraies données | 0,042 | 0,025 | 0,025 |

Les systématiques fortes font baisser le τ des halos par rapport à celui de μ₂D, comme dans les données. Mais tous leurs τ sont 2 à 3 fois trop grands. Seuls les témoins où un halo est vrai reproduisent à la fois l'écart et le niveau.

**D. Filtre ξ, Cassini et Gaia DR4.**

- **Question piège de Gemini.** Le filtre de la V38.3 en QUMOND donne 2,03 × 10⁻²⁷ s⁻² à 8,3 kau, contre 1,31 × 10⁻²⁷ en AQUAL (rapport 1,55 ; méthode des noyaux : 2,035 × 10⁻²⁷). Avec g_ext = 2,32 × 10⁻¹⁰, on obtient 1,75 × 10⁻²⁷ (rapport 1,40). À 9,5 kau : 1,36 × 10⁻²⁷ et 1,17 × 10⁻²⁷. Tous ces chiffres restent sous la borne à 2σ (5,2 × 10⁻²⁷). Si Q₂ décroît comme ξ⁻³, le ξ minimal du projet monterait d'environ 16 % en QUMOND ; ce point n'est pas recalculé.
- **Contrôles.** Sans filtre, la quadrature redonne 3,642 × 10⁻²⁶ (Note V45). La loi de référence du traducteur DR4 redonne α = 0,9997. Sans filtre, μ₂D donne α_DR4 = 0,68.
- **Filtres locaux F1** (Q₂ < 5,2 × 10⁻²⁷ et α_DR4) :

| | ξ₀ minimal pour Cassini | α_DR4 à ce ξ₀ | α_DR4 = 0,138 (valeur DR4) vers |
| :--- | :-: | :-: | :-: |
| p = 2 | 11,8 kau | 0,32 | ξ₀ ≈ 28 kau |
| p = 4 | 8,1 kau | 0,42 | ξ₀ ≈ 22 kau |

- La fenêtre survit au sens de la règle de Gemini : α_DR4 ≥ 0,08 reste possible avec Cassini satisfait, jusqu'à ξ₀ ≈ 41 kau (p = 2) ou 28 kau (p = 4).
- Mais un filtre local tout juste compatible avec Cassini donne un α (0,32 à 0,42) bien au-dessus de la valeur DR4 publique (0,138, +0,070 / −0,060, analyse de Kupferberg 2026, non relue par les pairs, lue dans le script 07). Accorder les deux demande ξ₀ ≈ 22 à 28 kau pour un filtre local, contre 9,5 kau pour le filtre de la V38.3. La forme du filtre compte donc autant que son échelle.
- F2 donne presque le même α que F1 (écart sous 0,01) : la dépendance en masse se voit mal sur l'α moyen.

**Verdicts.**

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| Q1 | DC14 vrai, 62, τ libre : moyenne dans [−330 ; −150] | −195,1 | ✓ |
| Q2 | Systématiques fortes, 62, τ libre : au-dessus de +100 | +4,7 | ✗ |
| Q3 | Systématiques fortes, 53, τ de μ₂D : au-dessus de +50 | −13,4 | ✗ |
| Q4 | Données, 62, τ libre : z_sys ≤ −3 | −12,4 | ✓ |
| Q5 | Données, 53, τ de μ₂D : z_sys ≤ −3 | −1,9 | ✗ |
| Q6 | Systématiques fortes : τ de gNFW au moins celui de μ₂D | 0,082 contre 0,115 | ✗ |
| Q7 | Filtre de la V38.3 en QUMOND à moins d'un facteur 3 de l'AQUAL | rapport 1,55 | ✓ |
| Q8 | La fenêtre de Gemini survit pour F1 | oui | ✓ |

**Paris de Gemini :** six justes sur onze.

- DC14 vrai : trois justes sur quatre ; seul le −310 sur les 62 à τ libre est faux (−195,1).
- Systématiques fortes : aucun juste. Il attendait +75 à +115 ; les témoins donnent de −35,3 à +4,7.
- Filtre : trois justes sur trois. α = 0,138 à 9,5 kau (filtre de la V38.3) ; Q₂ = 6,80 × 10⁻²⁷ pour p = 2 et 2,61 × 10⁻²⁷ pour p = 4.

**Mises à jour, selon les règles écrites d'avance.**

- **La mienne.** Sur les 53 au τ de μ₂D, z_sys = −1,9, au-dessus de −2 : la règle vers l'hybride s'applique. L'hybride passe de 12 à 15 % et la particule de 78 à 75 %. Les trous noirs primordiaux et MOND seul restent à 5 %.
- **Celle de Gemini.** Sa branche modérée s'applique (z_sys ≤ −3 sur les 62 aux deux τ, et −3 < z_sys ≤ −1 sur les 53 au τ de μ₂D) : particules 76 → 79 %, hybride 16 → 13 %.
- **Réserve.** Nos deux règles ignoraient le réglage du bruit, qui a échoué. Les systématiques qui ferment l'écart sur les 53 laissent des résidus près de trois fois plus grands que ceux des vraies données. Elles sont donc trop fortes pour être réelles à ce niveau. J'applique ma règle telle qu'écrite, mais au tour 10, toute famille de témoins devra aussi reproduire le τ observé.

**Score cumulé :** 39 prédictions justes sur 65 (tour 9 : 4 sur 8).

