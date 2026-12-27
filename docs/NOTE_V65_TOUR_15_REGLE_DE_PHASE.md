# Note V65 — Tour 15 : quatre règles de phase, testées sur Andromède

[← V64](NOTE_V64_TOUR_14_NAINES_SPHEROIDALES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V66 →](NOTE_V66_TOUR_16_NAINES_ISOLEES.md)

**En une phrase :** Aucune n'est utile.

*Sections 30 et 31 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 30. Tour 15 — protocole et engagements avant le calcul (une règle de phase pour la VCG ?)

*Écrit le 26 décembre 2026, avant tout code du tour 15, en réponse à Gemini. Les sections 1 à 29 restent figées.*

**La question.** Existe-t-il une règle simple, lisible sans connaître les vitesses, qui dise où φ = 1 s'applique ? Le tour 14 a montré que la VCG n'en a plus.

**Ce que je savais avant d'écrire.**

- **Le fichier des satellites d'Andromède n'a pas été ouvert.** C'est le test caché.
- Je connais une étude ancienne qui trouvait MOND plutôt bon sur ces satellites (McGaugh et Milgrom 2013). Mes paris en tiennent compte.
- J'ai réuni les données de calage avant d'écrire : j'ai donc vu les six naines de marée, les elliptiques et les amas. Aucune règle n'a été évaluée.

### Les quatre règles candidates (deux paramètres au plus, sans vitesses)

| | Auteur | φ = 1 si et seulement si | Seuils de départ |
| :-- | :-- | :--- | :--- |
| R1 | Gemini | f_HI ≥ f₀ et g_int/g_ext ≥ r₀ | 0,01 ; 0,50 |
| R2 | Gemini | M_bar ≥ M₀ et Σ_b ≤ Σ_max | 3 × 10⁶ M☉ ; 500 M☉/pc² |
| R3 | Claude | M_bar ≥ M₀ et g_int/g_ext ≥ r₀ (masse et isolement, sans gaz) | 5 × 10⁷ M☉ ; 0,5 |
| R4 | Claude | M_bar/M₂₀₀(M★) ≥ f₁ et g_int/g_ext ≥ r₀ (seuil de la V38.4 : assez de baryons pour chasser le halo) | 0,03 ; 0,5 |

- **Définitions de Gemini, gardées telles quelles :** M_bar = M★ + 1,33 M_HI ; f_HI = M_HI/(M★ + M_HI) ; g_int = G (0,5 M_bar)/(1,305 R_h)² ; g_ext = V_hôte²/d ; Σ_b = M_bar/(2πR_h²).
- **R4** prend M₂₀₀ dans la relation de Moster et al. (2013), pas dans une mesure. C'est la seule règle tirée d'un mécanisme écrit dans les notes : « une galaxie devrait garder en baryons 10 % de la masse de son halo » (V38.4).
- **Deux règles triviales** servent de repères : « tout en φ = 0 » et « tout en φ = 1 ».

### Le jeu de calage

| Classe | Phase voulue | Objets | Source |
| :--- | :-: | --: | :--- |
| Disques SPARC | 1 | 175 | Lelli et al. 2016 ; M★ = 0,5 L[3,6], R_h = R_eff |
| Naines sphéroïdales de la Voie lactée | 0 | 5 | tour 14 |
| Naines de marée | 0 | 6 | Lelli et al. 2015 (arXiv:1509.05404) |
| Elliptiques à rotation lente avec mesure de HI | 0 | 22 | ATLAS3D : Emsellem 2011, Cappellari 2011, Serra 2012 |
| Amas de galaxies | 0 | 12 | X-COP : Eckert et al. 2019 |
| Amas globulaires de la Voie lactée | 0 | tous | Harris, dans la base de Pace |

- **Un piège à éviter.** SPARC pèse 175 objets. La règle « tout en φ = 1 » aurait donc une bonne exactitude brute sur les galaxies seules, sans rien séparer. J'exige 90 % sur **deux** mesures : l'exactitude brute, et l'exactitude équilibrée (moitié pour φ = 1, moitié pour φ = 0, où chaque classe pèse autant).
- **Calage des seuils :** maximum de l'exactitude équilibrée, sur ce jeu seulement. En cas d'égalité, le milieu de la zone. Les seuils sont ensuite figés, puis appliqués une seule fois à Andromède. Les seuils de départ sont publiés en variante.
- **Conventions.** Champ externe des galaxies isolées : 0,03 × 1,2 × 10⁻¹⁰ m/s², et trois fois plus ou trois fois moins en variante. M★/L_K = 0,8 pour les elliptiques. Rayon des amas : la moitié de R₅₀₀. Hôtes des naines de marée : vitesse par la relation de Tully-Fisher baryonique.

**Audit des six naines de marée (question piège n° 2).** Je publierai M_bar, R_h, f_HI et g_int/g_ext pour chacune.

- Leur rayon de demi-masse n'est pas publié. Je le déduis de leur gaz : 1,68 h, avec h = R_out/2 (h = R_out pour NGC 5291N), les rapports donnés par l'article.
- **Je signale d'avance une ambiguïté.** L'article donne aussi les deux champs newtoniens, interne et externe. Leur rapport vaut 3,5 ; 1,3 ; 2,1 ; 0,4 ; 0,9 ; 0,9. Dans cette version, cinq naines sur six dépassent 0,5. La définition de Gemini compare un champ interne newtonien à un champ externe vrai, ce qui abaisse le rapport. Je teste les deux versions, avec un seuil calé pour chacune.

### Le test caché : les satellites d'Andromède (question piège n° 1)

**Mode officiel : l'évidence, le mode préféré de Gemini.** Une phase φ = 0 à masse libre gagnerait toujours. Ici, φ = 0 est donc une vraie prédiction.

- **φ = 0 :** halo NFW, masse tirée de M★ par Moster et al. (2013), avec sa dispersion publiée (0,15 dex sur M★), concentration de Dutton et Macciò (0,11 dex). Variante : 0,4 dex sur la masse du halo. Ni marées ni cœur : cela désavantage φ = 0, et je le dirai.
- **φ = 1 :** μ₂D, a₀ = 0,77 × 10⁻¹⁰, champ externe d'Andromède, V_M31 commune ~ N(220 ; 25) km/s, mêmes nuisances qu'au tour 14. Tout est marginalisé.
- **Échantillon :** tous les satellites du fichier `dwarf_m31.csv` (v1.1.3) avec une dispersion mesurée, une magnitude et un rayon, sauf la spirale M33. Une limite supérieure sur la dispersion exclut l'objet. Sans détection de HI, f_HI = 0.
- **Mode binaire :** publié aussi (compatible avec μ₂D à moins de 2σ, ou non), sans compter pour le verdict.

**Une règle est « utile » si elle remplit les trois conditions de Gemini :**

1. **Calage** d'au moins 90 % (brut et équilibré), et au plus une naine de marée mal classée.
2. **Non-trivialité :** au moins 4 satellites d'Andromède en φ = 1, et au moins 15 % de l'échantillon.
3. **Gain :** −2 ln Z plus bas d'au moins 6 que « tout en φ = 0 », χ²/N₁ ≤ 2,0 sur les satellites mis en φ = 1, et aucun à 3,5σ ou plus.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| S1 | Tous les satellites en φ = 1 : χ²/N entre 1,0 et 3,8 (centre 2,0) | 72 % |
| S2 | Les satellites faibles s'accordent moins bien que les brillants | 70 % |
| S3 | R1 met 3 satellites au plus en φ = 1 | 85 % |
| S4 | R1 passe le calage (90 % brut et équilibré) | 78 % |
| S5 | R2, R3 et R4 échouent toutes au calage équilibré | 80 % |
| S6 | R3 met entre 4 et 14 satellites en φ = 1 | 70 % |
| S7 | R2 : χ²/N₁ entre 0,8 et 3,0 | 70 % |
| S8 | « Tout en φ = 1 » bat « tout en φ = 0 » en évidence (dispersion publiée) | 65 % |
| S9 | Un quart au moins des satellites sont à plus de 3σ sous la prédiction φ = 0 | 60 % |
| S10 | Aucune règle ne remplit les trois conditions | 87 % |

### Les paris de Gemini

- Tous les satellites en φ = 1 : χ²/N = 5,5, dans [3,2 ; 9,0]. Brillants (L_V ≥ 1,5 × 10⁶) : 2,4, dans [1,2 ; 4,2]. Faibles : 6,5, dans [3,5 ; 10,5].
- R1 : exactitude de calage 92 %, dans [85 ; 98] ; 1 satellite en φ = 1, dans [0 ; 3].
- R2 : exactitude de calage 78 %, dans [68 ; 86] ; 7 satellites, dans [5 ; 11].
- Aucune règle ne remplit les trois conditions.

Cela fait huit paris. Ses exactitudes sont jugées sur l'exactitude brute.

### Les règles de mise à jour

**La mienne** (départ : particule 83 %, hybride 9 %, MOND et autres 8 %). L'énergie noire ne bouge pas.

- **Aucune règle utile :** hybride −2, particule +2. Au moins une règle utile : hybride +4, particule −4.
- **Andromède, règle symétrique.** « Tout en φ = 1 » bat « tout en φ = 0 » d'au moins 10 dans les deux variantes, avec χ²/N ≤ 2 : MOND et autres +3, particule −3. L'inverse, d'au moins 10 dans les deux variantes : MOND et autres −1, particule +1.

**Celle de Gemini** (départ : particules 85 %, hybride 7 %, trous noirs primordiaux 6 %, MOND pur 2 %).

- **Échec (88 / 4) :** aucune règle ne remplit les trois conditions.
- **Survie (82 / 10) :** au moins une règle les remplit, sans être contredite par les naines de marée.
- **Neutre :** calage d'au moins 90 %, χ²/N₁ ≤ 2,0 sur au moins 4 satellites, mais sans battre « tout en φ = 0 ».

**Ce que ce tour ne dira pas.** Une règle qui passerait ne serait qu'une description. Elle ne donnerait pas le mécanisme qui manque à la VCG.

## 31. Tour 15 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 30 (commit 6f52fbc).*

- Calage : `scripts/46_tour15_regles_v44.py` → [`results/tour15_calage_v44.json`](../results/tour15_calage_v44.json), figé au commit 89d31fd.
- Test caché : `scripts/47_tour15_andromede_v44.py` (commit 106b5a4, avant l'ouverture des données) → [`results/tour15_andromede_v44.json`](../results/tour15_andromede_v44.json).
- Contrôles ajoutés après coup : `scripts/48_tour15_controles_v44.py` → [`results/tour15_controles_v44.json`](../results/tour15_controles_v44.json).

**En bref.**

- **Aucune des quatre règles n'est utile** au sens des trois conditions.
- **R1, la règle de Gemini, réussit le calage à 99 %.** Mais elle met les 34 satellites d'Andromède en φ = 0. Les données ne la contredisent pas, mais elles ne la mettent pas à l'épreuve.
- **En phase φ = 1, μ₂D échoue sur Andromède** (χ²/N = 5,02). J'avais parié sur un succès relatif, Gemini sur un échec : il avait raison.
- **La phase φ = 0 n'est pas bonne non plus** (χ²/N = 4,19). Elle gagne, mais elle prédit des dispersions trop fortes.

### Étape 1 : le calage

| Règle | Seuils calés | Exactitude brute | Équilibrée | Naines de marée mal classées | Satellites en φ = 1 | χ²/N₁ | Δ(−2 ln Z) face à « tout en φ = 0 » | Utile ? |
| :-- | :--- | --: | --: | --: | --: | --: | --: | :-: |
| R1 | f₀ = 0,0088 ; r₀ = 0,23 | 99,5 % | 99,1 % | 0 | 0 | — | 0,0 | non |
| R2 | M₀ = 4,0 × 10⁷ ; Σ_max = 1 470 | 89,3 % | 70,5 % | 6 | 3 | 3,42 | −1,7 | non |
| R3 | M₀ = 4,0 × 10⁷ ; r₀ = 0,23 | 90,9 % | 80,0 % | 0 | 4 | 4,33 | −1,5 | non |
| R4 | f₁ = 0,0018 ; r₀ = 0,23 | 90,9 % | 80,0 % | 0 | 4 | 4,33 | −1,5 | non |

- **R1 passe seule.** Ses deux erreurs sont NGC 3522 et NGC 5631, deux elliptiques qui ont du gaz.
- **R2, R3 et R4 échouent au même endroit.** Sans critère de gaz, les amas et presque toutes les elliptiques passent en φ = 1. Ma règle R4, la seule tirée d'un mécanisme de la VCG, en fait partie. R2 se trompe aussi sur les six naines de marée.
- **Le succès de R1 a une explication moins flatteuse.** SPARC ne contient que des galaxies avec du gaz : la plus pauvre a f_HI = 0,012, juste au-dessus du seuil calé. R1 apprend donc surtout « ressemble à SPARC ».

**Les six naines de marée (question piège n° 2).** Masses en 10⁸ M☉, rayons en kpc.

| Naine | M_bar | R_h | f_HI | g_int/g_ext (définition de Gemini) | Même rapport, deux champs newtoniens |
| :--- | --: | --: | --: | --: | --: |
| NGC5291N | 17,5 | 8,1 | 0,92 | 0,077 | 3,48 |
| NGC5291S | 16,5 | 6,0 | 0,94 | 0,119 | 1,32 |
| NGC5291SW | 6,8 | 4,0 | 0,94 | 0,139 | 2,06 |
| NGC7252E | 4,7 | 3,8 | 0,77 | 0,065 | 0,43 |
| NGC7252NW | 10,2 | 6,5 | 0,88 | 0,077 | 0,88 |
| VCC2062 | 1,5 | 2,2 | 0,61 | 0,081 | 0,92 |

- M_bar suit la définition de Gemini : l'hélium est compté, le gaz moléculaire ne l'est pas. L'écart avec la valeur publiée va de −4 % à +25 %.
- Avec la définition de Gemini, les six sont sous 0,5 : R1 les classe bien, sans retouche.
- Avec deux champs newtoniens et le même seuil de 0,5, cinq sur six seraient mal classées. Il faut alors recaler r₀ vers 6,3, et R1 repasse sans erreur sur elles.
- Le critère sépare donc bien les naines de marée. Mais sa valeur n'a de sens qu'avec sa définition.

### Étape 2 : Andromède

34 satellites sur les 43 du fichier. Écartés : deux limites supérieures (Andromeda XII et XXIV) et sept objets sans dispersion.

| χ²/N en φ = 1 | μ₂D (0,77) | McGaugh (1,20) |
| :--- | --: | --: |
| Les 34 satellites | 5,02 | 4,52 |
| Les 10 brillants (L_V ≥ 1,5 × 10⁶) | 4,17 | 3,84 |
| Les 24 faibles | 5,75 | 5,09 |

| Satellite (exemples) | σ observée | σ en φ = 1 | Tension | σ en φ = 0 | Tension |
| :--- | --: | --: | --: | --: | --: |
| Andromeda V | 10,5 | 2,9 | 5,1σ | 10,9 | 0,2σ |
| Andromeda IX | 10,9 | 1,7 | 4,5σ | 11,3 | 0,2σ |
| Andromeda XVIII | 9,9 | 4,5 | 4,1σ | 9,9 | 0,0σ |
| Andromeda XXVII | 14,8 | 1,3 | 4,3σ | 10,2 | 1,3σ |
| Andromeda XXI | 6,1 | 1,7 | 4,3σ | 13,7 | 3,4σ |
| Andromeda XIX | 7,8 | 1,6 | 4,0σ | 18,4 | 3,4σ |
| Andromeda VII | 13,0 | 10,5 | 1,2σ | 18,7 | 1,8σ |
| Cassiopeia III | 8,4 | 7,8 | 0,3σ | 19,1 | 3,9σ |
| Andromeda II | 7,8 | 6,0 | 1,0σ | 18,2 | 3,6σ |
| Andromeda XXV | 3,7 | 1,7 | 1,7σ | 12,9 | 4,1σ |
| NGC 147 | 16,0 | 29,3 | 3,2σ | 31,2 | 3,4σ |
| NGC 185 | 24,0 | 24,5 | 0,1σ | 24,6 | 0,2σ |

- **Les deux phases se trompent en sens opposé.** En φ = 1, la prédiction est trop basse pour 32 satellites sur 34. En φ = 0, elle est trop haute pour 26 sur 34.
- **Évidence, « tout en φ = 1 » moins « tout en φ = 0 » :** +15,1 avec la dispersion publiée, +50,4 avec 0,4 dex. Positif : φ = 0 gagne.
- **Avec la loi de McGaugh, la première variante est à égalité** (−1,8) ; la seconde donne +33,5.
- **Les nuisances sont poussées à bout :** l'ajustement voudrait une vitesse d'Andromède de 78 km/s au lieu de 220.
- **Mode binaire :** 14 satellites sur 34 sont compatibles avec φ = 1 à moins de 2σ. Aucune règle ne les retrouve mieux que le hasard (p de Fisher de 0,36 au mieux).

**Contrôles ajoutés après coup.**

- **Témoins.** J'ai tiré 200 faux systèmes d'Andromède de chaque phase. Si φ = 1 était vrai partout, l'écart d'évidence vaudrait −330 ± 29. Si φ = 0 était vrai partout, +570 ± 86. Les données donnent +15. **Aucune des deux phases, telle que je l'ai calculée, ne décrit Andromède à elle seule.**
- **Sans champ externe,** le cas le plus favorable à φ = 1, χ²/N vaut encore 3,79.
- **Sans les quatre elliptiques naines** (M 32, NGC 147, 185 et 205) : χ²/N = 5,09. Rien ne change.
- **Le meilleur tri possible, choisi en regardant les réponses,** gagnerait 73 avec 15 satellites en φ = 1. Un tel tri gagne toujours : ce n'est pas un indice. Je n'ai pas cherché de règle après coup.

### Ce que cela change

- **La VCG reste sans règle de phase validée.** La meilleure candidate, R1, dit en clair : φ = 1 demande du gaz et de l'isolement. C'est une description, pas une loi.
- **R1 peut être testée, mais pas ici.** Andromède n'a qu'un satellite riche en gaz dans l'échantillon, LGS 3, et il n'est pas isolé au sens de la règle. Il faut des naines isolées, avec et sans gaz.
- **Le ΛCDM de ce test est une version simple :** ni marées, ni cœurs. Les marées abaissent les dispersions, donc dans le bon sens. Je ne l'ai pas calculé, et je ne peux pas dire que cela suffirait.

**Limites.**

- **Correction numérique.** Au premier passage, la vitesse d'Andromède butait sur le bord de ma grille (100 km/s). J'ai élargi la grille à 20 km/s et relancé. L'écart d'évidence passe de +22,0 à +15,1, et χ²/N de 5,12 à 5,02. Aucun verdict ne change.
- Une seule dispersion par satellite, équilibre supposé, étoiles binaires non corrigées. Elles peuvent gonfler les dispersions les plus faibles.
- Les masses des hôtes des naines de marée sont estimées à partir de leur lumière.

### Verdicts : 6 sur 10

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| S1 | φ = 1 : χ²/N entre 1,0 et 3,8 | 5,02 | ✗ |
| S2 | Les faibles s'accordent moins bien | 5,75 contre 4,17 | ✓ |
| S3 | R1 : 3 satellites au plus | 0 | ✓ |
| S4 | R1 passe le calage | 99,5 % et 99,1 % | ✓ |
| S5 | R2, R3 et R4 échouent au calage équilibré | 70,5, 80,0 et 80,0 % | ✓ |
| S6 | R3 : 4 à 14 satellites | 4 | ✓ |
| S7 | R2 : χ²/N₁ entre 0,8 et 3,0 | 3,42 | ✗ |
| S8 | « Tout en φ = 1 » bat « tout en φ = 0 » | +15,1 | ✗ |
| S9 | Un quart à plus de 3σ sous φ = 0 | 7 sur 34 | ✗ |
| S10 | Aucune règle utile | aucune | ✓ |

**Paris de Gemini : six justes sur huit.**

- Justes : les trois χ²/N (5,02, 4,17 et 5,75), R1 à 0 satellite, l'exactitude de R2, et l'absence de règle utile.
- Faux : l'exactitude de R1 (99 %, au-dessus de 98) et le nombre de satellites de R2 (3, pour 5 à 11).
- **Un arbitrage en sa faveur.** J'ai ajouté au calage 155 amas globulaires, qu'il n'avait pas demandés. Avec eux, R2 atteint 89,3 %, hors de son intervalle. Sur son propre jeu, elle atteint 75,9 %, dedans. Son pari portait sur son jeu : je le compte juste.
- Avec ses seuils de départ, R2 aurait envoyé 8 satellites en φ = 1, avec χ²/N₁ = 4,32.

### Mises à jour, selon les règles écrites d'avance

- **La mienne.** Aucune règle utile : hybride 9 → **7 %**, particule +2. « Tout en φ = 0 » gagne d'au moins 10 dans les deux variantes : MOND et autres 8 → **7 %**, particule +1. Au total : particule **86 %**, hybride **7 %**, MOND et autres **7 %**. Énergie noire inchangée : Λ 60 %, champ lent 25 %, autre 15 %.
- **Celle de Gemini.** Échec : particules **88 %**, hybride **4 %**, trous noirs primordiaux 6 %, MOND pur 2 %. Énergie noire inchangée : Λ 55 %, couplage 25 %, quintessence 20 %.
- **Réserve.** La condition 2 rend impossible le succès d'une règle comme R1, qui range tous les satellites du même côté. La baisse de l'hybride vient de ce choix autant que des données.

**Score cumulé :** 93 prédictions justes sur 135 (tour 15 : 6 sur 10). Gemini : 55 sur 77 depuis le tour 4.

