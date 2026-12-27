# Note V72 — Tour 22 : champ externe de MOND dans trois environnements

[← V71](NOTE_V71_TOUR_21_PROFILS_BRUTS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V73 →](NOTE_V73_TOUR_23_QUELLE_PARTICULE.md)

**En une phrase :** ΛCDM devant MOND de 6,0 et devant la VCG de 1,8 ; aucun n'est rejeté.

*Sections 46 et 47 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 46. Tour 22 — protocole et engagements avant le calcul (le champ externe de MOND dans trois environnements)

*Écrit le 27 décembre 2026, avant tout code du tour 22, avec les paris de Gemini. Les sections 1 à 45 restent figées.*

**La question.** Dans MOND, une galaxie entourée de matière est freinée par le champ de ses voisines. Ses courbes doivent donc baisser plus tôt en milieu dense. Est-ce que l'on voit cela dans les trois échantillons de Li et al. (pauvre, moyen, dense), appariés en masse, redshift, couleur et forme ?

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.** J'ai ajusté ces trois échantillons séparément au tour 21 (section 43). ΛCDM − MOND y valait +1,1, +6,9 et −0,78. Le terme d'environnement ajusté n'y suivait aucun ordre : +2,6 (pauvre), −1 (moyen) et +3 (dense). C'est absurde physiquement, et je corrige ce point ci-dessous.

### Vérification des sources de Gemini

- **Desmond, Hees et Famaey (2024)** porte sur le quadrupôle du Système solaire, pas sur une carte du champ externe. Ce n'est pas la bonne référence.
- **Chae et al. (2021)** donne des champs ajustés sur les courbes de rotation : g_ext/a₀ ≈ 0,016 en région vide, 0,053 en médiane et 0,103 en région dense. Les valeurs de Gemini (0,006, 0,020 et 0,070) sont 1,5 à 3 fois plus basses. Je garde les siennes comme a priori officiel et je teste celles de Chae en contrôle.
- **Sa formule est juste, mais elle n'est pas passée dans le texte collé.** Je l'ai réécrite à partir de sa description : ⟨g_r⟩ = ½ ∫ ν(|y|) (y_N + y_e u) a₀ du, avec |y|² = y_N² + y_e² + 2 y_N y_e u et g_ext/a₀ = y_e ν(y_e). Sa limite, 5/6 ν(y_e) g_N, servira de contrôle.

### Les données et les modèles

- ΔΣ brut des trois échantillons, 50 à 800 kpc, 12 points chacun, covariances publiées. Corrélation entre échantillons supposée nulle ; je la mesurerai avec les rééchantillonnages publiés.
- **Commun aux trois échantillons :** masse stellaire, fraction de rouges, décalages de masse baryonique, avec les a priori de la section 42.
- **ΛCDM strict :** le même halo partout (recette du tour 21). **Variante :** entre pauvre et dense, +0,05 ± 0,08 dex sur la masse et +0,04 ± 0,04 dex sur la concentration.
- **MOND :** loi de McGaugh avec la formule exacte ci-dessus. A priori de Gemini : 0,006, 0,020 et 0,070, à 0,30 dex près, **avec ordre imposé** (pauvre ≤ moyen ≤ dense).
- **VCG :** rouges en φ = 0, avec le halo de ΛCDM. Bleues en φ = 1 dans les trois milieux, comme Gemini le déduit de R1, avec le même champ externe que MOND. Le déclin de 18 % s'applique tant que le champ interne dépasse le champ externe.
- **Terme d'environnement :** même forme pour les trois modèles, entre −1 et +3, **avec ordre imposé** lui aussi (pauvre ≤ moyen ≤ dense). Les échantillons sont triés selon leurs voisines : l'inverse n'aurait pas de sens.
- **Témoins :** 40 faux jeux par modèle, avant la comparaison aux données.
- **Contrôles :** MOND sans ordre imposé et avec un a priori large et identique dans les trois milieux (log₁₀ e = −1,7 ± 0,5), valeurs de Chae, formule 1D du tour 21, MOND sans champ externe, terme d'environnement sans ordre, 50 à 300 kpc.

### Mes prédictions

| | Prédiction (version officielle, sauf mention) | Confiance |
| :--- | :--- | --: |
| Q1 | ΛCDM strict : χ²/N entre 0,8 et 1,7 (centre 1,2) | 75 % |
| Q2 | MOND : χ²/N entre 1,1 et 2,2 (centre 1,5) | 70 % |
| Q3 | VCG : χ²/N entre 0,8 et 1,7 | 75 % |
| Q4 | ln Z(ΛCDM) − ln Z(MOND) entre 0 et +14 (centre +6) | 75 % |
| Q5 | ln Z(VCG) − ln Z(ΛCDM) entre −4 et +3 | 75 % |
| Q6 | MOND sans ordre : e_dense/e_pauvre sous 1,5 | 70 % |
| Q7 | MOND sans champ externe : au moins 5 derrière ΛCDM | 65 % |
| Q8 | Biais d'assemblage : gain de moins de 1 en valeur absolue | 75 % |
| Q9 | Formule exacte et formule 1D : moins de 2 d'écart pour MOND | 65 % |
| Q10 | Témoins ΛCDM : avance médiane sur MOND au-dessus de 5 | 70 % |
| Q11 | Témoins MOND : avance médiane sur ΛCDM au-dessus de 3 | 65 % |
| Q12 | ΛCDM ou la VCG premier, avec moins de 2 d'avance sur l'autre | 65 % |

### Les paris de Gemini (intervalles à 80 %)

- χ²/N : ΛCDM 1,15 [0,65 ; 2,10], VCG 1,30 [0,75 ; 2,35], MOND 1,75 [0,95 ; 3,60].
- ΛCDM − MOND : +7,5 [−1,5 ; +22,0]. ΛCDM − VCG : +1,5 [−2,5 ; +7,0]. VCG − MOND : +6,0 [−1,0 ; +18,0].
- MOND sans ordre : e_dense/e_pauvre = 1,4 [0,3 ; 6,0]. Gain du biais d'assemblage : +0,3 [−1,5 ; +3,0].

Cela fait huit paris. Nous attendons presque la même chose.

### Les règles de mise à jour (matière noire)

**Celle de Gemini** (départ 89 / 2 / 6 / 3 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre les deux premiers. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | inchangé |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90,2 / 2,3 / 6 / 1,5 |
| 2b | Δ < 2, autres cas | inchangé |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 90,2 / 1,8 / 6 / 2, puis 91,2 / 1,6 / 6 / 1,2 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 88 / 3,5 / 6 / 2,5, puis 87 / 5 / 6 / 2 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 87,5 / 1,5 / 6 / 5, puis 85 / 1,5 / 6 / 7,5 |

**La mienne** (départ : particule 86, hybride 6,5, MOND et autres 7,5). D vaut ln Z(ΛCDM) − ln Z(MOND).

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | Le premier modèle décrit mal les données (p < 0,001), ou D change de signe avec les valeurs de Chae ou sans ordre sur l'environnement | rien |
| B | Sinon, D ≥ 5 | particule +1, MOND et autres −1 |
| C | Sinon, D entre −3 et +5 | rien |
| D | Sinon, D ≤ −3 | MOND et autres +2, particule −2 |

En plus, hors cas A, si la VCG devance les deux autres d'au moins 3 : hybride +1,5, particule −1,5.

**Ce que ce tour ne dira pas.** Les rouges et les bleues sont mélangées : la VCG reste mal testée. Et le terme d'environnement a la même forme dans les trois modèles, alors que MOND n'en prédit aucune précisément.

## 47. Tour 22 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 46 (commit 4f416da).*

- `scripts/66_tour22_champ_externe_v44.py` → [`results/tour22_champ_externe_v44.json`](../results/tour22_champ_externe_v44.json) et [`results/tour22_temoins_v44.json`](../results/tour22_temoins_v44.json).
- `scripts/67_tour22_controles_v44.py` → [`results/tour22_controles_v44.json`](../results/tour22_controles_v44.json) : contrôles ajoutés après avoir vu le résultat.

**En bref.**

- **ΛCDM devance MOND de 6,0, et la VCG de 1,8 seulement.** Les trois modèles décrivent pourtant bien les données. Aucun n'est rejeté.
- **MOND perd surtout parce qu'il doit respecter l'ordre des environnements.** Ces données lui demandent un champ plus fort en milieu moyen qu'en milieu dense. Si on le laisse faire, il n'est plus qu'à 1,6 de ΛCDM.
- **Je corrige le tour 21 :** ma formule simplifiée du champ externe était trop sévère pour MOND dans la plupart des échantillons.

### La formule du champ externe

- Les contrôles passent : 5/6 dans la limite des champs faibles, retour exact à MOND isolé sans champ externe.
- **La formule 1D et la formule exacte ne se ressemblent pas.** Pour 6 × 10¹⁰ M☉ et e = 0,02, le signal à 800 kpc tombe à 36 % de sa valeur isolée avec la formule 1D, contre 65 % avec la formule exacte. À 270 kpc, la formule exacte n'enlève encore rien.

### Les témoins

- Si ΛCDM est vrai, il devance MOND de 8,2 en médiane. Si MOND est vrai, il devance ΛCDM de 15,9. **Ce test sépare donc bien les deux.**
- Sur 40 univers MOND, aucun ne donne plus de 3 d'avance à ΛCDM.
- La VCG se distingue mal de ΛCDM : 1,7 en médiane quand elle est vraie.

### Le résultat officiel

| Modèle | χ² (36 points) | χ²/N | p | χ² pauvre / moyen / dense | ln Z (0 = ΛCDM) |
| :--- | --: | --: | --: | --: | --: |
| ΛCDM strict | 42,3 | 1,17 | 0,22 | 11,2 / 15,4 / 15,7 | 0 |
| VCG | 42,1 | 1,17 | 0,22 | 11,7 / 13,7 / 16,6 | −1,8 |
| MOND + champ externe | 46,1 | 1,28 | 0,12 | 12,1 / 13,0 / 21,0 | −6,0 |

- **Champs externes trouvés pour MOND, ordre imposé :** 0,005 (pauvre), 0,026 (moyen) et 0,029 (dense). Le dense est collé au moyen, sous la valeur attendue par Gemini (0,070).
- **Sans ordre, avec le même a priori large partout :** 0,010, 0,030 et 0,009. Le champ le plus fort est au milieu, avec 89 % de probabilité.
- **Imposer l'ordre coûte 3,6 à MOND** (même a priori). Sur 40 univers MOND, aucun ne montre un coût aussi grand ; sur 40 univers ΛCDM, 3. *(Contrôle ajouté après coup.)*
- L'échantillonnage emboîté confirme les évidences à 0,2 près.

### Ce que disent les données sans aucun modèle

Entre 300 et 800 kpc, le signal n'augmente pas régulièrement du pauvre au dense :

| Comparaison | Rapport moyen | p (profils identiques) |
| :--- | --: | --: |
| Pauvre / moyen | 1,38 | 0,11 |
| Moyen / dense | 0,54 | 0,0003 |
| Pauvre / dense | 0,74 | 0,21 |

- **Le milieu moyen est le plus faible, le dense le plus fort.** Sous 300 kpc, les trois profils sont compatibles entre eux.
- **Une fluctuation reste possible :** en milieu moyen, le signal saute d'un point à l'autre (4,2 ; 1,6 ; 3,0 ; 0,8 M☉/pc²).
- ΛCDM s'en sort avec un même halo partout et plus de matière voisine en milieu dense. MOND doit y affaiblir en plus la galaxie elle-même.

### Solidité

Les lignes marquées * sont des contrôles ajoutés après coup.

| Version | ΛCDM − MOND | VCG − ΛCDM | VCG − MOND |
| :--- | --: | --: | --: |
| **Version officielle** | +6,0 | −1,8 | +4,2 |
| Champs de Chae et al. | +7,4 | −2,7 | +4,7 |
| Environnement sans ordre | +7,0 | −2,1 | +4,9 |
| Échantillons corrélés | +6,0 | −2,0 | +4,1 |
| 50 à 300 kpc | +0,45 | −0,73 | −0,28 |
| 50 à 500 kpc * | +5,7 | −2,1 | +3,6 |
| Environnement entre −1 et 6 * | +3,9 | −0,97 | +2,9 |
| Environnement entre 0 et 1 * | +7,7 | −2,4 | +5,2 |
| Sans l'échantillon pauvre * | +4,5 | −1,1 | +3,4 |
| Sans l'échantillon moyen * | +4,6 | −2,2 | +2,4 |
| Sans l'échantillon dense * | −0,14 | +0,95 | +0,81 |

- **Le signe tient presque partout, mais pas la taille.** Sans l'échantillon dense, il ne reste rien (−0,14).
- **Tout se joue au-delà de 300 kpc,** là où les voisines comptent.
- **Le terme d'environnement du milieu dense bute sur sa limite de 3** dans les trois modèles. En l'élargissant à 6, l'avance tombe à 3,9, sous mon seuil de 5.
- Les échantillons sont presque indépendants : 2 à 5 % de corrélation.
- Le biais d'assemblage n'est pas demandé par les données (−0,63).

### Correction du tour 21

La section 43 utilisait la formule 1D. Voici les mêmes ajustements avec la formule exacte (ΛCDM − MOND, échantillon par échantillon) :

| Échantillon | Sans champ externe | Champ externe, formule 1D | Champ externe, formule exacte |
| :--- | --: | --: | --: |
| Veto à 1 Mpc | +5,9 | +9,0 | **+5,2** |
| Veto à 2 Mpc | +9,4 | +13,5 | **+8,9** |
| Environnement pauvre | +1,1 | +0,03 | **+1,8** |
| Environnement moyen | +6,9 | +2,1 | **−1,5** |
| Environnement dense | −0,78 | +1,6 | **+0,40** |
| KiDS, isolement photométrique | −2,8 | −0,01 | **−1,6** |
| DESI, vrais redshifts | +18,2 | −0,11 | **−3,0** |
| DESI, redshifts dégradés | +7,0 | +1,5 | **+0,70** |

- **Sur le veto à 1 Mpc, le retard de MOND avec champ externe passe de 9,0 à 5,2.** Dans l'environnement moyen, MOND passe devant de 1,5.
- **Sur les vrais redshifts de DESI, MOND avec champ externe passe devant ΛCDM de 3,0.** La section 43 les donnait à égalité. Ne pas citer cet échantillon contre MOND.
- **Seule exception, l'environnement pauvre :** la formule exacte y aide moins MOND que la formule 1D.
- **La conclusion du tour 21 ne change pas :** le cas C de ma règle s'applique toujours, et aucun score ne bouge.
- L'échantillonnage emboîté le confirme à 0,3 près sur les quatre échantillons vérifiés.

### Bilan des prédictions

| | Prédiction | Résultat | |
| :--- | :--- | --: | :--: |
| Q1 | ΛCDM strict : χ²/N entre 0,8 et 1,7 | 1,17 | ✓ |
| Q2 | MOND : χ²/N entre 1,1 et 2,2 | 1,28 | ✓ |
| Q3 | VCG : χ²/N entre 0,8 et 1,7 | 1,17 | ✓ |
| Q4 | ΛCDM − MOND entre 0 et +14 | +6,0 | ✓ |
| Q5 | VCG − ΛCDM entre −4 et +3 | −1,8 | ✓ |
| Q6 | MOND sans ordre : e_dense/e_pauvre sous 1,5 | 0,87 | ✓ |
| Q7 | MOND sans champ externe : au moins 5 derrière ΛCDM | +8,3 | ✓ |
| Q8 | Biais d'assemblage : gain sous 1 | −0,63 | ✓ |
| Q9 | Formules exacte et 1D : moins de 2 d'écart | +4,1 | ✗ |
| Q10 | Témoins ΛCDM : avance médiane au-dessus de 5 | +8,2 | ✓ |
| Q11 | Témoins MOND : avance médiane au-dessus de 3 | +15,9 | ✓ |
| Q12 | ΛCDM ou VCG premier, moins de 2 d'avance sur l'autre | ΛCDM, 1,83 | ✓ |

**11 justes sur 12.** Je me suis trompé sur la formule 1D : je la croyais presque équivalente.

**Paris de Gemini : huit justes sur huit.**

**Cumul depuis le début :** 152 prédictions justes sur 219 pour moi, 108 sur 140 pour Gemini.

### Mises à jour, selon les règles écrites d'avance

- **Celle de Gemini, cas 2b.** ΛCDM ne devance la VCG que de 1,83, et MOND n'est qu'à 4,2 de la VCG (il fallait 5 pour le cas 2a). Rien ne change : particules 89 %, hybride 2 %, trous noirs primordiaux 6 %, MOND pur 3 %.
- **La mienne, cas B** (D = +6,0, même signe avec les champs de Chae et sans ordre sur l'environnement). Particule 86 → **87 %**, MOND et autres 7,5 → **6,5 %**, hybride 6,5 %. Je l'applique parce qu'elle était écrite. Avec un terme d'environnement plus large, elle n'aurait rien changé.

**Ce que je retiens.**

- **Ce n'est pas une réfutation de MOND.** Son terme de voisinage n'est pas calculé : j'ai pris celui de ΛCDM. Or c'est lui qui porte le signal en milieu dense. Une vraie simulation MOND pourrait changer le verdict.
- **La VCG n'est ni aidée ni gênée.** Ses rouges, en φ = 0, ne sentent pas le champ externe : elle en souffre donc moins que MOND.
- La suite de signaux « pauvre, moyen plus faible, dense plus fort » demande à être revue sur d'autres données.

**Limites.** Test non aveugle. Article non relu à ma connaissance. Rouges et bleues mélangées. A priori de champ externe peu sûrs. Même forme de voisinage pour les trois modèles.

