# Note V83 — Tour 33 : pourquoi la matière noire paraît-elle si peu concentrée dans KiDS ?

[← V82](NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 28 décembre 2026, avant tout code du tour 33, avec les règles et les paris de Gemini.*

**La question.** Le même modèle ΛCDM donne des halos normaux avec DESI, et 2,3 fois trop peu concentrés avec KiDS (−0,355 ± 0,043 dex). Les avances de MOND (tour 31) puis de la VCG (tour 32) sur KiDS reposent sur cet écart. Vient-il de la sélection des galaxies, ou d'une vraie anomalie de ΛCDM ?

### Ce qui est déjà connu

- **KiDS trie ses galaxies isolées avec des redshifts photométriques,** imprécis. Les auteurs (Brouwer et al. 2021) disent eux-mêmes que l'isolement n'est plus sûr au-delà de 0,3 Mpc environ.
- **Li et al. 2026 (arXiv:2612.18036, non relu à ma connaissance) ont mesuré l'effet :** mêmes galaxies de DESI, triées avec leurs vrais redshifts, puis avec des redshifts brouillés de 0,018 (1 + z). Avec les redshifts brouillés, **75,5 % des galaxies dites isolées ne le sont pas.**
- **Au tour 21,** j'avais trouvé sur ces profils une concentration apparente de 0,95 (vrais redshifts) et 0,63 (brouillés), avec un autre modèle de halo.

### Les trois corrections

| | Correction | Comment |
| :--- | :--- | :--- |
| 1 | **Fuite de l'isolement** | rapport des profils « brouillé / vrai » de Li et al., ajusté par une loi de puissance entre 50 et 800 kpc, avec son erreur. Il multiplie tous les modèles, ΛCDM, MOND et VCG |
| 2 | **Gaz expulsé** | halo réduit à sa matière noire (× 0,843), plus le gaz d'eROSITA du tour 32 |
| 3 | **Voisinage d'un échantillon vraiment isolé** | amplitude du terme de voisinage mesurée sur l'échantillon « vrais redshifts », avec le même modèle ; elle remplace l'intervalle [0 ; 1] |

**Pas de double comptage :** la fuite est définie comme l'écart entre les deux tris. Le voisinage est mesuré après, sur le bon tri. C'est ce que Gemini demandait.

Chaque correction est appliquée seule, puis les trois ensemble. La correction 2 est aussi appliquée à DESI, aux mêmes masses.

### Comment mesurer l'écart

- **Mesure officielle :** même a priori qu'aux tours 31 et 32 (0,10 dex autour de la prédiction). Les chiffres de Gemini sont écrits dans cette convention.
- **Son défaut :** cet a priori tire la mesure vers zéro. Je donne donc aussi la mesure avec un a priori large (0,40 dex). **Ma propre mise à jour exige l'anomalie dans les deux.**
- **Anomalie (Gemini) :** écart restant supérieur à 0,15 dex **et** à 3 sigma, erreurs des corrections comprises.

### Le duel

- **ln Z seul juge les modèles.** Calcul officiel sur KiDS par échantillonnage emboîté : l'autre méthode était instable au tour 32.
- MOND et la VCG portent le gaz mesuré, comme au tour 32, avec les corrections 1 et 3. Le voisinage est mesuré séparément pour chaque modèle.
- **χ²_fix/N :** tous les réglages communs à leur valeur prédite, rien d'ajusté. Seule l'erreur de masse de chaque tranche (0,07 dex) reste comptée comme une erreur de mesure.

### Contrôles prévus

1. **Données fictives :** un ΛCDM normal, passé à travers la fuite. Quelle concentration apparente donne-t-il ?
2. **50 à 300 kpc seulement,** là où l'isolement photométrique est fiable.
3. **Fuite additive** au lieu de multiplicative.
4. **Dispersion étoiles-halo de 0,30 dex** au lieu de 0,20 : les tranches de KiDS sont larges.
5. **Sans la tranche la plus légère,** la plus large de toutes.
6. **Voisinage libre** entre −3 et +3, au lieu de la valeur mesurée.
7. **DESI, douze tranches, avec la convention publiée** (voir plus bas).

### Une vérification faite avant ce protocole

Aux tours 31 et 32, j'avais **supposé** l'unité du signal de DESI. L'article ne la donne pas. Mais il publie la masse moyenne des halos par tranche. J'ai comparé : le signal vaut 1,03 ± 0,05 fois celui de ces halos, avec mon unité et une pondération par la part de centrales. **L'unité est donc la bonne.**

L'article dit aussi que le signal des centrales **n'est pas divisé** par leur part. J'avais laissé cette convention libre, et MOND en profitait. Le contrôle 7 la fixe.

### Mes corrections à Gemini

- **« Halos isolés moins concentrés de 0,04 dex » :** les simulations publiées ne le confirment pas. Macciò et al. 2007 (astro-ph/0608157) ne trouvent pas de lien avec l'environnement, et Mistele et al. 2024 (arXiv:2406.09685) signalent plutôt une légère **hausse** dans les vides. Je n'applique aucune correction.
- **Le voisinage pourrait aggraver l'écart au lieu de le réduire.** Au tour 21, l'échantillon vraiment isolé demandait un voisinage **négatif** (moins de matière que la moyenne autour). Le halo doit alors fournir plus de signal loin du centre, donc paraître moins concentré.
- **D'accord sur la matière noire qui interagit avec elle-même :** elle agit trop près du centre pour jouer ici.

### Ce que je sais déjà en écrivant

- La concentration de DESI aux masses de KiDS est connue depuis le tour 31 : +0,001 ± 0,095 dex. **Le pari 1 de Gemini est donc déjà joué** (il est juste).
- J'ai déjà vu tous ces profils. **Ce tour n'est pas aveugle.** Le rapport « brouillé / vrai » n'a pas été calculé avant ce protocole.

### Les mises à jour

d_LM = ln Z(ΛCDM) − ln Z(MOND) ; d_LV = ln Z(ΛCDM) − ln Z(VCG) ; d_VM = ln Z(VCG) − ln Z(MOND), sur KiDS après les trois corrections.

| Cas | Condition | Gemini : particules / hybride / trous noirs / MOND |
| :--- | :--- | :--- |
| 1 | pas d'anomalie, d_LM ≥ 2, d_LV > −2 | 91,0 / 0,5 / 6,0 / 2,5 |
| 2 | pas d'anomalie, d_LM ≥ 2, d_LV ≤ −2 | 90,5 / 1,0 / 6,0 / 2,5 |
| 3 | pas d'anomalie, −2 < d_LM < 2 | 90,5 / 0,6 / 6,0 / 2,9 |
| 4 | pas d'anomalie, d_LM ≤ −2 | 89,6 / 0,6 / 6,0 / 3,8 |
| 5 | anomalie, d_LM ≤ −2, d_VM < 2 | 89,2 / 0,7 / 6,0 / 4,1 |
| 6 | anomalie, d_LV ≤ −2, d_VM ≥ 2 | 89,4 / 1,1 / 6,0 / 3,5 |
| 7 | anomalie, tous les autres cas | 90,0 / 0,7 / 6,0 / 3,3 |

**Les miennes (petites, car ces données ont déjà servi six fois) :**

| Condition | Particules / hybride / MOND et autres |
| :--- | :--- |
| Pas d'anomalie dans les deux mesures, et d_LM ≥ 2 | 88,3 / 5,9 / 5,8 |
| Anomalie dans les deux mesures, et d_LM ≤ −2 | 87,3 / 6,0 / 6,7 |
| Anomalie dans les deux mesures, et la VCG devant les deux autres de 2 ou plus | 87,4 / 6,4 / 6,2 |
| Tous les autres cas | 87,8 / 6,0 / 6,2 (inchangé) |

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| X1 | Fuite seule : la concentration de KiDS remonte de 0,05 à 0,20 dex | 70 % |
| X2 | Gaz expulsé seul : elle remonte de 0 à 0,06 dex | 75 % |
| X3 | Voisinage seul : elle **baisse** | 75 % |
| X4 | Écart restant après les trois corrections entre −0,32 et −0,15 dex | 65 % |
| X5 | Anomalie selon la règle de Gemini | 65 % |
| X6 | Anomalie aussi avec l'a priori large | 65 % |
| X7 | DESI aux mêmes masses : le gaz expulsé change la concentration de moins de 0,05 dex | 75 % |
| X8 | d_LM remonte au-dessus de −1,3, sa valeur du tour 32 | 75 % |
| X9 | d_LM entre −2 et +4 | 65 % |
| X10 | La VCG reste devant ΛCDM (d_LV négatif) | 65 % |
| X11 | Un ΛCDM normal passé à travers la fuite paraît à −0,25 à −0,08 dex : l'effet ne suffit pas | 70 % |
| X12 | DESI avec la convention publiée : le retard de MOND dépasse 12,0 | 80 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Concentration de DESI aux masses de KiDS | [−0,14 ; +0,06] dex |
| 2 | Décalage dû à la fuite seule | [+0,11 ; +0,23] dex |
| 3 | Décalage dû au gaz expulsé seul | [+0,02 ; +0,11] dex |
| 4 | Décalage dû au voisinage seul | [−0,03 ; +0,09] dex |
| 5 | Écart restant après les trois corrections | [−0,19 ; −0,01] dex |
| 6 | d_LM sur KiDS après corrections | [−0,5 ; +6,5] |
| 7 | d_LV sur KiDS après corrections | [−3,0 ; +2,5] |
| 8 | χ²_fix/N de ΛCDM | [0,85 ; 2,10] |

### Limites connues d'avance

- **La fuite vient de galaxies de DESI, pas de KiDS :** même règle d'isolement à peu près (4 Mpc au lieu de 3), mais une seule tranche de masse. Je l'applique aux quatre.
- **Le voisinage et la fuite partagent un échantillon,** celui des vrais redshifts : leurs erreurs sont un peu liées.
- **Le moratoire tient :** aucune nouvelle règle de phase pour la VCG.
