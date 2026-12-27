# Note V62 — Tour 12 : neutrinos, A_L et w₀wₐ

[← V61](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V63 →](NOTE_V63_TOUR_13_TAU_KIDS.md)

**En une phrase :** Avec des neutrinos libres, la préférence pour c₂ tombe à 2,2σ.

*Sections 24 et 25 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 24. Tour 12 — protocole et engagements avant le calcul (neutrinos, A_L, w₀wₐ)

*Écrit le 24 décembre 2026, avant tout code du tour 12, en réponse à Gemini. Les sections 1 à 23 restent figées.*

### Les trois questions

1. La préférence pour c₂ > 0 survit-elle quand la masse des neutrinos est libre ?
2. Un simple paramètre A_L, qui gonfle le lentillage du CMB sans théorie derrière, fait-il aussi bien que c₂ ? C'est le contrôle demandé par Gemini.
3. Face à la croissance des structures, c₂ fait-il mieux ou moins bien qu'une énergie noire variable (w₀, wₐ) ?

### Ce que je savais avant d'écrire

J'ai lu ces valeurs publiées aujourd'hui. Mes paris ne sont donc pas aveugles.

- **DESI DR2 + CMB** (arXiv:2503.14738) : w₀wₐ gagne Δχ² = 12,5 sur ΛCDM, avec w₀ = −0,42 ± 0,21, wₐ = −1,75 ± 0,58 et Ω_m = 0,353 ± 0,021. Avec un CMB proche du nôtre, Σm_ν < 0,064 eV en ΛCDM et < 0,163 eV en w₀wₐ.
- **DESI DR1 (croissance) + DR2 (BAO) + CMB** (arXiv:2602.18761) : Σm_ν < 0,062 eV en ΛCDM et < 0,144 eV en w₀wₐ ; σ₈ = 0,778 ± 0,015 et Ω_m = 0,356 ± 0,020 en w₀wₐ, soit S₈ ≈ 0,85.
- **Tour 11 :** c₂ gagne 7,1 sur ΛCDM dans P, à Σm_ν = 0,06 eV.

Une soustraction suffit donc à prévoir le duel : c₂ doit perdre d'environ 5 contre w₀wₐ, avant la croissance. Gemini parie sur +1.

### Protocole

**Modèles.** Tous ont les six paramètres de ΛCDM et Σm_ν.

| Modèle | Paramètres ajoutés |
| :-- | :--- |
| ΛCDM | aucun |
| c₂ | c₂, libre de signe ; borne et préférence comme en section 22 |
| A_L | A_L, en deux variantes : (a) il agit sur le lissage des pics et sur le lentillage reconstruit ; (b) il n'agit que sur le lissage |
| c₂ + A_L | les deux |
| w₀wₐ | w₀ et wₐ, avec w₀ + wₐ < 0 ; perturbations PPF |

**Neutrinos.** Trois espèces de même masse, comme DESI. Trois cas : Σm_ν = 0,06 eV fixé, Σm_ν ≥ 0, et Σm_ν ≥ 0,06 eV. Contrôle : à 0,06 eV fixé, je dois retrouver le tour 11.

**Données.**

- **P et S :** définies en section 22.
- **Croissance (G) :** ShapeFit de DESI DR1 pour cinq tranches (LRG1, LRG2, LRG3, ELG2, QSO). Valeurs du tableau 9 de l'arXiv:2411.12021 ; covariances croisées avec les BAO de DR2 du dépôt Zenodo 18629072. Je marginalise sur le paramètre de forme m. **Validation :** le χ² recalculé doit suivre celui des chaînes publiques des mêmes auteurs. Si l'écart-type du résidu dépasse 2, je me rabats sur les fσ₈ de SDSS et je le signale.
- **Lentillage faible (W) :** S₈ = 0,818 ± 0,013 (KiDS-Legacy + DES Y3, arXiv:2503.19442), en a priori gaussien. Variante : DES Y6 3×2pt, S₈ = 0,789 ± 0,012 (arXiv:2601.14559).
- **Supernovas, en contrôle :** DES-Dovekie, comme au tour 11.

**Mesure.** Δχ² est la différence de −2 ln P au meilleur ajustement. Pour le duel, Δχ²(c₂ − w₀wₐ) > 0 veut dire que w₀wₐ gagne. Il a un paramètre de plus.

**Méthode.** Deux émulateurs de CLASS, construits comme au tour 11 et contrôlés sur des points mis de côté : l'un en (c₂, A_L, Σm_ν), l'autre en (w₀, wₐ, Σm_ν). Les meilleurs ajustements décisifs sont recalculés exactement.

**Phase φ = 1 (question 5).** Je calcule le biais que créerait un α moyen, α_eff = f₁ α₁, sur la croissance à z < 3. Je prends α₁ = 2, car dans la Note V42 α = 2(1 − μ₂D) tend vers 2 en champ faible. La fourchette de Gemini (0,1 à 1) est donc trop basse d'un facteur 2 au moins.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| N1 | ΛCDM, P, Σm_ν ≥ 0 : borne à 95 % entre 0,055 et 0,085 eV | 88 % |
| N2 | c₂, P, Σm_ν ≥ 0 : moyenne / écart-type entre 1,5 et 2,5 (centre 2,0) | 78 % |
| N3 | Même cas : Δχ² entre 1,5 et 5,5 (centre 3,5) | 78 % |
| N4 | c₂, P, Σm_ν ≥ 0,06 eV : moyenne / écart-type entre 2,4 et 3,2 (centre 2,8) | 80 % |
| N5 | P, c₂ ≥ 0 libre : borne sur Σm_ν entre 0,085 et 0,16 eV (centre 0,12) | 75 % |
| N6 | A_L, meilleure variante, P, 0,06 eV : Δχ² entre 2,5 et 8 (centre 5) | 75 % |
| N7 | P, 0,06 eV : c₂ fait mieux que A_L | 70 % |
| N8 | S, 0,06 eV : c₂ fait mieux que A_L | 75 % |
| N9 | P, 0,06 eV, A_L libre : la préférence pour c₂ tombe sous 2,5σ (centre 1,8σ) | 75 % |
| N10 | P + G, Σm_ν ≥ 0 : Δχ²(c₂ − w₀wₐ) entre +1,5 et +8 (centre +4,5) | 78 % |
| N11 | P + G + W : Δχ²(c₂ − w₀wₐ) entre −1,5 et +5,5 (centre +2) | 78 % |
| N12 | Ajouter G déplace Δχ²(c₂ − w₀wₐ) de moins de 1,5 | 85 % |
| N13 | Aux meilleurs ajustements, fσ₈ de c₂ est de 1 à 4 % sous celui de w₀wₐ entre z = 0,8 et 1,5 | 70 % |
| N14 | Vraisemblance G : résidu contre les chaînes publiques sous 1,0 (écart-type) | 75 % |
| N15 | f₁ qui biaise c₂ de 0,5σ, pour α₁ = 2 : entre 0,3 et 2 % | 80 % |

### Les paris de Gemini

- Σm_ν ≥ 0, P : préférence 2,1σ, dans [1,4 ; 2,6] ; Δχ² = 4,5, dans [2,0 ; 6,5] ; borne sur Σm_ν à c₂ ≥ 0 libre de 0,14 eV, dans [0,09 ; 0,21].
- Σm_ν ≥ 0,06 eV, P : préférence 2,75σ, dans [2,3 ; 3,2] ; Δχ² = 7,0, dans [6,0 ; 8,0].
- P + G : Δχ²(c₂ − w₀wₐ) = +1,0, dans [−3,0 ; +5,0].
- P + G + W : Δχ²(c₂ − w₀wₐ) = −3,0, dans [−7,0 ; +1,0].

**Ses affirmations chiffrées, que je vérifierai aussi :** fσ₈ à moins de 1 % d'écart entre z = 0,2 et 0,6 ; écart de 2,0 à 3,6 % entre z = 0,8 et 1,5 ; S₈ de 0,84 à 0,86 en w₀wₐ sans supernovas ; écart de module de distance de 0,045 à 0,125 mag entre z = 0,4 et 1,0.

### Les règles de mise à jour

**La mienne** (départ : particule 79 %, hybride 11 % ; Λ 60 %, champ lent 28 %, autre 12 %).

- P + G, Σm_ν ≥ 0 : si Δχ²(c₂ − w₀wₐ) ≤ +2, « autre » +3 et champ lent −3 ; si ≥ +6, champ lent +2 et « autre » −2.
- Si A_L fait au moins aussi bien que c₂, à 0,5 près, dans P **et** dans S : « autre » −3, Λ +3. Le signal ne serait alors que l'anomalie de lentillage.
- Si c₂ garde 2,5σ ou plus dans P avec A_L libre (0,06 eV) : « autre » +1, Λ −1.
- Matière noire : hybride −1 si c₂ tombe sous 1,5σ dans P avec Σm_ν ≥ 0 ; hybride +1 s'il atteint 3σ avec Δχ² ≥ 9. Sinon, rien.

**Celle de Gemini** (départ : particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %).

- **Énergie noire, hausse de Λ (60 / 23 / 17) :** sur P + G avec Σm_ν ≥ 0, Δχ²(c₂ − w₀wₐ) ≤ +2,0 **et** c₂ > 0 à 2,5σ au moins avec Δχ² ≥ 6,25.
- **Baisse de Λ (50 / 28 / 22) :** Δχ²(c₂ − w₀wₐ) ≥ +9,0 sur les mêmes données.
- **Matière noire, hausse de l'hybride (81 / 11) :** Σm_ν ≥ 0, c₂ à 3,0σ et Δχ² ≥ 9 dans P, et Δχ²(c₂ − w₀wₐ) ≤ −4 avec croissance et lentillage faible.
- **Baisse de l'hybride (84 / 8) :** Σm_ν ≥ 0 fait tomber c₂ sous 1,5σ (Δχ² < 2,5) et Δχ²(c₂ − w₀wₐ) ≥ +6.
- **Neutre** dans tous les autres cas.

**Ce que ce tour ne dira pas.** Aucun de ces modèles ne teste μ₂D ni la VCG en particulier. Le lentillage faible entre par un seul nombre, mesuré en ΛCDM : c'est une approximation, surtout pour w₀wₐ.

## 25. Tour 12 — résultats

*Calculé le 24 décembre 2026, après l'enregistrement de la section 24 (commit e70fe5a).*

- Vraisemblances de croissance et de supernovas : `scripts/tour12_likelihoods.py`. Validation : `scripts/38_tour12_croissance_v44.py` → [`results/tour12_croissance_v44.json`](../results/tour12_croissance_v44.json).
- 717 calculs exacts de CLASS, pour les deux émulateurs : `scripts/37_tour12_entrainement_v44.py`.
- Ajustements, chaînes et duel : `scripts/39_tour12_duel_v44.py` → [`results/tour12_duel_v44.json`](../results/tour12_duel_v44.json).
- Contrôles ajoutés après coup : `scripts/40_tour12_robustesse_v44.py` → [`results/tour12_robustesse_v44.json`](../results/tour12_robustesse_v44.json).

**En bref.**

- Neutrinos libres : la préférence pour c₂ > 0 tombe de 2,7σ à 2,2σ, et son gain en χ² de 6,4 à 3.
- Contrôle A_L : c₂ fait mieux dans P, mais A_L fait jeu égal dans S. Le signal n'a donc pas de signature propre démontrée.
- Duel : c₂ et w₀wₐ sont presque à égalité sans supernovas. Avec les supernovas, w₀wₐ gagne de 7.

### Contrôles

- **Émulateurs :** erreur médiane sous 0,001 en χ² sur les points mis de côté. Les ajustements décisifs, recalculés exactement, bougent de moins de 0,15, sauf au bord Σm_ν = 0 en ΛCDM (0,3). J'indique alors les deux valeurs.
- **Valeurs publiées retrouvées dans P.** ΛCDM : Σm_ν < 0,069 eV, contre 0,064 publié. w₀wₐ : w₀ = −0,44 ± 0,21, wₐ = −1,68 ± 0,63, Ω_m = 0,351 ± 0,021, contre −0,42 ± 0,21, −1,75 ± 0,58 et 0,353 ± 0,021.
- **Tour 11 :** à 0,06 eV, trois neutrinos de même masse donnent c₂ = (3,46 ± 1,30) × 10⁻³, contre 3,64 ± 1,30 avec un seul neutrino massif. Le gain passe de 7,1 à 6,4.
- **Croissance de DESI :** le résidu contre les chaînes publiques vaut 1,1 pour ShapeFit seul, 1,2 et 1,7 pour l'ensemble sans la forêt Lyα, mais 2,0 et 2,3 avec elle. Mon seuil était de 2. La réponse dépend donc de la présence de Lyα dans leur χ², que je n'ai pas pu établir. **Je donne partout les deux versions :** DESI, puis SDSS, la solution de repli.

### Question 1 : les neutrinos

| Données, neutrinos | c₂ (× 10⁻³) | Moyenne / écart-type | Δχ² contre ΛCDM | Borne à 95 % sur c₂ (× 10⁻³) |
| :--- | --: | --: | --: | --: |
| P, 0,06 eV | 3,46 ± 1,30 | 2,66 | 6,4 | 5,6 |
| P, Σm_ν ≥ 0 | 3,82 ± 1,73 | 2,21 | 3,0 (exact : 3,3) | 6,8 |
| P, Σm_ν ≥ 0,06 eV | 4,61 ± 1,62 | 2,85 | 6,4 | 7,4 |
| S, Σm_ν ≥ 0 | 3,12 ± 1,41 | 2,21 | 3,1 | 5,6 |
| S, Σm_ν ≥ 0,06 eV | 4,06 ± 1,33 | 3,05 | 7,4 | 6,3 |

**Borne à 95 % sur Σm_ν (P) :** 0,069 eV en ΛCDM, **0,175 eV avec c₂ ≥ 0 libre**, 0,182 eV en w₀wₐ. Dans S, elle passe de 0,051 à 0,129 eV.

- **C'est un vrai effet, commun à toute la classe khronon / cuscuton.** En ΛCDM, 9 % seulement de la probabilité est au-dessus de 0,059 eV, le minimum imposé par les oscillations. Avec c₂ ≥ 0, c'est 56 %, et 30 % au-dessus de 0,10 eV (ordre inversé).
- **Ce n'est pas propre à c₂ :** w₀wₐ relâche la borne autant.
- La VCG hérite de cette liberté. Elle ne prédit pas la masse des neutrinos.

### Question 2 : le contrôle A_L

Gain en χ² sur ΛCDM, à Σm_ν = 0,06 eV :

| Modèle (un paramètre) | P | S |
| :--- | --: | --: |
| c₂ | 6,42 | 7,43 |
| A_L, variante a (lissage et reconstruction) | 3,67 | 7,44 |
| A_L, variante b (lissage seul) | 3,82 | 4,20 |

- **Dans P, c₂ gagne nettement.** Dans S, il fait jeu égal avec la variante a, à 0,01 près.
- **Quand A_L est libre aussi,** la préférence pour c₂ tombe à 1,8σ (a) ou 2,1σ (b) dans P, et à 1,2σ (a) ou 2,4σ (b) dans S.
- **Réponse à Gemini :** l'essentiel du signal passe par l'amplitude du lentillage. Le reste, qui lie le fond et la croissance, n'est pas démontré. A_L n'est pas une théorie, mais il suffit à décrire S.

### Question 3 : le duel c₂ contre w₀wₐ

Δχ²(c₂ − w₀wₐ), avec Σm_ν ≥ 0. Positif : w₀wₐ gagne, avec un paramètre de plus.

| Données | Croissance DESI | Croissance SDSS |
| :--- | --: | --: |
| P seul | +2,2 | +2,2 |
| P + G | **+1,5** | **+0,7** |
| P + G + lentillage faible (KiDS + DES Y3) | +0,4 | −0,2 |
| P + G + lentillage faible (DES Y6) | −1,6 | −1,9 |
| P + G + supernovas DES-Dovekie | +7,1 | — |

- **Sans supernovas, on ne peut pas choisir.** Au critère d'Akaike, c₂ est même devant d'un cheveu sur P + G.
- **Avec les supernovas, w₀wₐ l'emporte de 7.** C'est attendu : c₂ garde exactement les distances de ΛCDM.
- **J'avais surestimé w₀wₐ.** Il gagne 8,8 dans P, contre 12,5 publié par DESI. Notre EE à bas ℓ (SRoll2) et notre lentillage diffèrent des leurs ; dans S, le gain est de 10,8.

### Les affirmations de Gemini

Aux meilleurs ajustements sur P, avec Σm_ν ≥ 0 :

| Affirmation | Calcul | Verdict |
| :--- | :--- | :-: |
| fσ₈ : moins de 1 % d'écart entre z = 0,2 et 0,6 | 5 à 7 % | ✗ |
| fσ₈ de c₂ plus **bas** de 2,0 à 3,6 % entre z = 0,8 et 1,5 | plus **haut**, de 3,9 à 5,6 % | ✗ |
| S₈ de w₀wₐ entre 0,84 et 0,86 | 0,841 | ✓ |
| Δμ entre 0,045 et 0,125 mag, de z = 0,4 à 1,0 | 0,097 à 0,124 mag | ✓ |

**Le signe de fσ₈ est inversé, et je m'étais trompé aussi (N13).** Le modèle w₀wₐ a plus de matière, mais une amplitude σ₈ plus basse (0,787 contre 0,828), et c'est elle qui l'emporte. L'équation de croissance, résolue à part, donne le même écart que CLASS à 0,5 point près. La bonne cible est donc z = 0,3 à 0,6, où l'écart atteint 7 %, et non z > 0,8.

### Une phase φ = 1 fausse-t-elle le calcul ?

Dans le cas majorant de Gemini (α moyen = f₁ α₁, avec α₁ = 2 à z < 3), le biais sur c₂ atteint 0,5σ quand la phase φ = 1 remplit **1,0 % du volume**. À 0,2 %, le volume des halos selon Gemini, il vaut 0,1σ. À 10 %, il dépasse 5σ. Le calcul à α = 0 tient donc si φ = 1 reste dans les halos. C'est un ordre de grandeur : la réponse de μ₂D n'est pas linéaire.

### Verdicts : 10 sur 15

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| N1 | ΛCDM : borne sur Σm_ν dans [0,055 ; 0,085] eV | 0,069 | ✓ |
| N2 | c₂, Σm_ν ≥ 0 : 1,5 à 2,5σ | 2,21 | ✓ |
| N3 | Δχ² entre 1,5 et 5,5 | 3,0 | ✓ |
| N4 | Σm_ν ≥ 0,06 eV : 2,4 à 3,2σ | 2,85 | ✓ |
| N5 | c₂ libre : borne sur Σm_ν dans [0,085 ; 0,16] eV | 0,175 | ✗ |
| N6 | A_L dans P : Δχ² entre 2,5 et 8 | 3,8 | ✓ |
| N7 | P : c₂ mieux que A_L | 6,42 contre 3,82 | ✓ |
| N8 | S : c₂ mieux que A_L | 7,43 contre 7,44 | ✗ |
| N9 | A_L libre : c₂ sous 2,5σ dans P | 1,8 et 2,1 | ✓ |
| N10 | P + G : entre +1,5 et +8 | +1,5 (DESI), +0,7 (SDSS) | ✗ |
| N11 | P + G + W : entre −1,5 et +5,5 | +0,4 et −0,2 | ✓ |
| N12 | G déplace le duel de moins de 1,5 | 0,65 et 1,48 | ✓ |
| N13 | fσ₈ de c₂ plus bas de 1 à 4 % | plus haut de 4 à 6 % | ✗ |
| N14 | Résidu de G sous 1,0 | 1,1 à 2,3 | ✗ |
| N15 | f₁ pour 0,5σ entre 0,3 et 2 % | 1,0 % | ✓ |

N10 passe à 0,04 près avec DESI et échoue avec SDSS : je le compte faux.

**Paris de Gemini : sept justes sur sept.** Son duel à +1,0 était bien meilleur que le mien à +4,5.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Sur P + G, Δχ²(c₂ − w₀wₐ) est sous +2 avec les deux jeux de croissance : « autre » passe de 12 à **15 %**, champ lent de 28 à **25 %**, Λ reste à 60 %. A_L ne fait pas aussi bien que c₂ dans P : pas de retrait. Matière noire inchangée : particule 79 %, hybride 11 %.
- **Réserve sur ma propre règle.** Elle ne comptait pas les supernovas, qui vont dans l'autre sens (+7,1). Je l'applique parce qu'elle était écrite, mais elle était incomplète.
- **Celle de Gemini.** Λ ne monte pas : le duel est sous +2,0, mais c₂ n'est qu'à 2,3σ sur P + G, sous les 2,5σ exigés. Aucune branche ne s'applique : particules 83 %, hybride 9 % ; Λ 55 %, couplage 25 %, quintessence 20 %.

**Score cumulé :** 71 prédictions justes sur 102 (tour 12 : 10 sur 15). Gemini : 35 sur 51 depuis le tour 4.

