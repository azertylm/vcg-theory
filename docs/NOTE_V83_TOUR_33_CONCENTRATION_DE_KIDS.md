# Note V83 — Tour 33 : pourquoi la matière noire paraît-elle si peu concentrée dans KiDS ?

[← V82](NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V84 →](NOTE_V84_TOUR_34_BLEUES_SEULES.md)

**En une phrase :** le tri imprécis des galaxies explique une grande part de l'écart, et efface les avances de MOND et de la VCG sur KiDS ; savoir s'il reste une anomalie dépend de la forme exacte de cette fuite.

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

*Suite : la fuite est additive, donc l'anomalie de ΛCDM sur KiDS revient (Note V84).*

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

## 2. Résultats

*Écrit le 28 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Ce qui est solide : les avances de MOND et de la VCG sur KiDS disparaissent.** Une fois le tri des galaxies corrigé, les trois modèles sont à égalité ou presque, quelle que soit la façon de corriger.
- **Ce qui est solide aussi : une grande part de l'écart de concentration vient du tri,** de 41 à 81 % selon la correction.
- **Ce qui ne l'est pas : savoir s'il reste une anomalie de ΛCDM.** Le calcul officiel dit non. \* Deux autres façons de corriger disent oui, à plus de 3 sigma.

### Les trois corrections

| Concentration sur KiDS (0 = prédiction de ΛCDM), en dex | A priori officiel | A priori large |
| :--- | --: | --: |
| Sans correction | −0,35 ± 0,04 | −0,43 ± 0,05 |
| 1. Fuite de l'isolement seule | −0,08 ± 0,08 | −0,18 ± 0,12 |
| 2. Gaz expulsé seul | −0,28 ± 0,05 | −0,36 ± 0,05 |
| 3. Voisinage seul | −0,37 ± 0,05 | −0,47 ± 0,05 |
| **Les trois ensemble (officiel)** | −0,07 ± 0,08 | −0,17 ± 0,13 |
| DESI, mêmes masses, sans correction | +0,00 ± 0,09 | +0,04 ± 0,25 |

- **La fuite fait presque tout** : +0,28 dex. Le tri imprécis multiplie le signal par 1,2 à 200 kpc et par 1,7 à 800 kpc : la courbe s'aplatit, et le halo paraît mou.
- **Vérification sans KiDS :** un ΛCDM parfaitement normal, vu à travers cette fuite, paraît déjà à −0,14 ± 0,03 dex.
- **Le voisinage aggrave un peu l'écart** (−0,018), comme je l'avais annoncé : les galaxies vraiment isolées ont moins de matière que la moyenne autour d'elles.

### Le verdict officiel : cas 1, pas d'anomalie

Il reste −0,07 ± 0,08 dex, soit 0,8 sigma. Avec l'a priori large : −0,17 ± 0,13, soit 1,3 sigma.

**Attention :** l'écart se réduit, mais l'erreur double aussi. « Pas d'anomalie » veut dire ici « pas mesurable », pas « démontré absent ».

**Mises à jour, selon les règles écrites d'avance :**

- **Gemini, cas 1 :** 91,0 / 0,5 / 6,0 / 2,5.
- **Moi, « pas d'anomalie dans les deux mesures, et d_LM ≥ 2 » :** **88,3 / 5,9 / 5,8** (au lieu de 87,8 / 6,0 / 6,2).

### Le point faible : la forme de la fuite

J'avais fixé d'avance une fuite qui **multiplie** le signal. Le contrôle prévu n° 3 l'**ajoute** à la place. Le résultat change. \* J'ai donc laissé la forme libre : la fuite croît avec la masse de la lentille comme M^k, k entre 0 (additive) et 1.

| Forme de la fuite | Écart restant (officiel) | Écart restant (large) | Anomalie ? | d_LM | d_LV |
| :--- | --: | --: | :--- | --: | --: |
| Multiplicative (officielle) | −0,07 ± 0,08 (0,8 σ) | −0,17 ± 0,13 (1,3 σ) | non | +3,2 | −0,4 |
| Additive (prévue) | −0,21 ± 0,06 (3,5 σ) | −0,31 ± 0,08 (4,0 σ) | oui | +1,3 | +0,1 |
| \* Libre | −0,20 ± 0,06 (3,3 σ) | −0,30 ± 0,08 (3,8 σ) | oui | +2,2 | +0,6 |

- **Les données penchent un peu pour la forme additive.** Elle décrit mieux l'échantillon de Li et al. (χ² de 6,8 contre 10,9 pour 12 points). \* KiDS la préfère aussi, de 2,8 en ln Z pour ΛCDM. \* La forme libre donne k = 0,28 ± 0,19.
- **Avec la forme libre, le cas de Gemini serait le 7** (90,0 / 0,7 / 6,0 / 3,3), et mes parts n'auraient pas bougé. Je garde le verdict officiel, car la règle était écrite, mais il est **fragile**.
- **Ce qui trancherait :** la même expérience de redshifts brouillés, faite dans quatre tranches de masse.

### Le duel sur KiDS

| | MOND | VCG | ΛCDM |
| :--- | --: | --: | --: |
| Retard au tour 31 (gaz libre) | 0,0 | 4,2 | 5,6 |
| Retard au tour 32 (gaz mesuré) | 2,2 | 0,0 | 3,5 |
| **Retard après correction (officiel)** | **3,5** | **0,0** | **0,4** |
| χ²_fix/N, réglages à leur valeur prédite | 14,6 | 2,3 | 2,2 |

- **La VCG et ΛCDM sont à égalité.** C'est attendu : ses galaxies rouges sont en φ = 0, donc comme ΛCDM.
- **MOND est un peu derrière ΛCDM,** de 1,3 à 3,2 selon la forme de la fuite. Ce n'est pas un rejet.
- **Le très mauvais χ²_fix de MOND vient du gaz.** \* Sans gaz chaud, il tombe à 1,5. MOND n'accepte KiDS qu'en réduisant fortement le gaz mesuré autour des galaxies de 5,5 × 10¹⁰ M☉, la valeur la moins sûre d'eROSITA (à 50 % près).
- **ΛCDM non plus n'est pas parfait** à réglages fixés : 2,16 par point (et 3,44 avant les corrections).
- \* **Ce qu'on attendrait :** d_LM de +12 si ΛCDM est vrai (de 6 à 16, six tirages), −33 si MOND l'est avec ce gaz. Avec +3,2, on est plus près de ΛCDM, mais sous tous ses tirages.

### DESI : une convention corrigée

Avec la convention publiée par les auteurs, que j'avais laissée libre, le retard de MOND passe de 12,0 à **13,9**. La VCG reste à 1,1 de ΛCDM. L'unité que j'avais supposée est confirmée : rapport de 1,03 ± 0,05.

### Les autres contrôles

| Contrôle (trois corrections) | A priori officiel | A priori large |
| :--- | --: | --: |
| 50 à 300 kpc seulement | −0,06 ± 0,08 | −0,14 ± 0,13 |
| Dispersion étoiles-halo de 0,30 dex | −0,07 ± 0,08 | −0,18 ± 0,13 |
| Sans la tranche la plus légère | −0,07 ± 0,08 | −0,19 ± 0,13 |
| Voisinage libre | −0,05 ± 0,08 | −0,11 ± 0,12 |

Aucun ne change le verdict : seule la forme de la fuite compte.

### Mes prédictions : 7 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| X1 | Fuite seule : +0,05 à +0,20 dex | +0,28 | **non** |
| X2 | Gaz expulsé seul : 0 à +0,06 dex | +0,075 | **non** |
| X3 | Voisinage seul : baisse | −0,018 | oui |
| X4 | Écart restant de −0,32 à −0,15 dex | −0,07 | **non** |
| X5 | Anomalie selon Gemini | non | **non** |
| X6 | Anomalie aussi avec l'a priori large | non | **non** |
| X7 | DESI, gaz expulsé : moins de 0,05 dex | +0,006 | oui |
| X8 | d_LM au-dessus de −1,3 | +3,2 | oui |
| X9 | d_LM entre −2 et +4 | +3,2 | oui |
| X10 | VCG devant ΛCDM | d_LV = −0,4 | oui |
| X11 | ΛCDM normal vu à travers la fuite : −0,25 à −0,08 dex | −0,14 | oui |
| X12 | DESI, convention publiée : retard de MOND au-dessus de 12,0 | 13,9 | oui |

Je pariais sur une anomalie. Le calcul officiel me donne tort.

### Les paris de Gemini : 6 sur 8

| | Pari | Intervalle | Résultat | Juste ? |
| :--- | :--- | :--- | --: | :--- |
| 1 | Concentration de DESI aux masses de KiDS | [−0,14 ; +0,06] | +0,002 | oui |
| 2 | Fuite seule | [+0,11 ; +0,23] | +0,28 | **non** |
| 3 | Gaz expulsé seul | [+0,02 ; +0,11] | +0,075 | oui |
| 4 | Voisinage seul | [−0,03 ; +0,09] | −0,018 | oui |
| 5 | Écart restant | [−0,19 ; −0,01] | −0,07 | oui |
| 6 | d_LM | [−0,5 ; +6,5] | +3,2 | oui |
| 7 | d_LV | [−3,0 ; +2,5] | −0,4 | oui |
| 8 | χ²_fix/N de ΛCDM | [0,85 ; 2,10] | 2,16 | **non** |

**Depuis le début :** 247 sur 351 pour moi, 169 sur 228 pour Gemini.

### Limites

- **Ce tour n'est pas aveugle,** et ces profils ont servi six fois.
- **La fuite est mesurée sur DESI, avec une seule tranche de masse,** et un isolement de 4 Mpc au lieu de 3.
- **Article de Li et al. non relu,** à ma connaissance.
- **Tables d'eROSITA et de DESI lues à travers des résumés d'articles.**
- **Le voisinage mesuré est mal connu** (−2,1 ± 0,8), et partage des données avec la fuite.

### Fichiers

- `scripts/89_tour33_concentration_v83.py` → [`results/tour33_concentration_v83.json`](../results/tour33_concentration_v83.json) et [`results/tour33_controles_v83.json`](../results/tour33_controles_v83.json) (contrôles sans signal de KiDS).
- `scripts/90_tour33_controles_v83.py` → [`results/tour33_controles_apres_coup_v83.json`](../results/tour33_controles_apres_coup_v83.json) : contrôles ajoutés après coup.
- `tests/test_paris_v83.py` ; protocole figé par empreinte.
