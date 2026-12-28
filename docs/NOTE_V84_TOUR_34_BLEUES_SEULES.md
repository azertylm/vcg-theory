# Note V84 — Tour 34 : la forme de la fuite, et les galaxies bleues seules

[← V83](NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V85 →](NOTE_V85_TOUR_35_UNIVERS_SIMULE.md)

**En une phrase :** la fuite est additive, donc l'anomalie de ΛCDM sur KiDS revient, et les bleues seules penchent pour la VCG et MOND (2,5 et 2,2, sous le seuil de 3) ; mais une simulation ΛCDM triée comme KiDS reproduirait ces données.

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 28 décembre 2026, avant tout code du tour 34, avec les règles et les paris de Gemini.*

**Deux réponses de Gemini.** Valentin a reçu une première réponse d'un modèle plus léger (Hélium), puis a fait recommencer Gemini avec son modèle habituel (Néon). **La réponse de Néon est officielle.** Je note aussi les paris d'Hélium, pour comparer, sans les compter dans le cumul.

**Volet A.** Au tour 33, l'anomalie de ΛCDM sur KiDS disparaissait ou restait selon la forme de la fuite : proportionnelle au signal, ou simplement ajoutée. D'autres données peuvent trancher.

**Volet B.** La VCG met les galaxies rouges en φ = 0, comme ΛCDM, et les bleues en φ = 1. **Les bleues seules sont donc le seul endroit où elle prédit autre chose que la matière noire.**

### Volet A : mesurer la forme de la fuite avec DESI

- **L'idée :** les fausses isolées sont en partie des satellites de galaxies plus lourdes. Shao et al. 2026 donnent, par tranche de masse, le signal total et celui des centrales. Leur différence est le signal des satellites.
- **Mesure officielle (choix de Néon) :** pente k de la différence brute, en M^k, avec M la masse de baryons (étoiles et gaz froid). Rayons de 300 à 800 kpc, cinq tranches de DESI dans la gamme de KiDS (10^10,1 à 10^11,05 M☉).
- **L'algèbre de Néon est la bonne :** le signal publié des centrales est déjà pondéré par leur part (vérifié au tour 33). La différence vaut donc f_sat × (signal d'un satellite). La formule d'Hélium suppose l'autre convention.
- **À côté, sans rôle dans le verdict :** pente par satellite (divisée par f_sat), pente propre des centrales k_cen, pente du surplus par rapport à une centrale pure, et les douze tranches.

| k mesuré | Forme appliquée à KiDS |
| :--- | :--- |
| moins de 0,3 | additive |
| de 0,3 à 0,7 | en M^k, avec l'erreur sur k |
| plus de 0,7 | proportionnelle au signal |

**Limites de cette mesure :** un seul rayon par tranche tombe entre 300 et 800 kpc, vers 460 à 520 kpc. Et le signal des satellites de Shao et al. vient d'un modèle ΛCDM ajusté, pas d'une mesure directe.

L'écart de concentration de KiDS est ensuite recalculé comme au tour 33 (trois corrections). **Anomalie :** plus de 0,15 dex **et** au moins 3 sigma.

### Volet B : les bleues seules

- **Données :** galaxies bleues isolées de Brouwer et al. 2021 (figure 8, u − r < 2,5), signal brut, covariance publiée, de 50 à 800 kpc.
- **ΛCDM :** halos des centrales bleues de Mandelbaum et al. 2016 (décalage libre de 0,20 dex, dispersion de 0,20 dex), concentration à 0,10 dex, gaz expulsé du halo.
- **VCG :** loi μ₂D (a₀ = 0,77 × 10⁻¹⁰) partout de 50 à 800 kpc. **MOND :** loi de McGaugh (1,2 × 10⁻¹⁰). Champ externe exact pour les deux.
- **Masse moyenne de l'échantillon :** 10^(10,6 ± 0,2) M☉, comme au tour 21, et 0,10 dex sur la calibration des baryons.
- **Fuite :** forme du volet A, multipliée par A = 0,60 ± 0,30 (au moins 0).
- **Gaz chaud :** celui d'eROSITA, multiplié par 10^(−0,25 ± 0,30), avec ses propres erreurs.
- **Voisinage :** valeur mesurée au tour 33 sur les vraies isolées, pour chaque modèle.
- **ln Z par échantillonnage emboîté,** et χ²_fix/N avec tous les réglages à leur valeur prédite.

**Les marges de Gemini sont raisonnables.** Zhang et al. 2025 (arXiv:2411.19945) détectent le gaz chaud des galaxies à formation d'étoiles au-dessus de 10^11,0 M☉ d'étoiles seulement ; ici, on est à 10^10,5. Mandelbaum et al. 2006 (astro-ph/0511164) trouvent 10 à 15 % de satellites parmi les spirales, et davantage parmi les elliptiques.

### Contrôles prévus

1. **Puissance :** données fictives où ΛCDM, la VCG ou MOND est vrai. Le test peut-il atteindre 3 ?
2. Sans gaz chaud ; avec le gaz d'eROSITA entier (0,0 ± 0,30 dex).
3. L'autre forme de fuite ; pas de fuite ; fuite entière (A = 1).
4. **Disques au lieu de bleues** (indice de Sérsic inférieur à 2).
5. **50 à 300 kpc seulement.**
6. Concentration avec un a priori large (0,40 dex).

### Le verdict de Gemini (Néon)

d_VL = ln Z(VCG) − ln Z(ΛCDM) ; d_ML = ln Z(MOND) − ln Z(ΛCDM) ; d_VM = ln Z(VCG) − ln Z(MOND).

| Bleues | Condition |
| :--- | :--- |
| ΛCDM | d_VL ≤ −3 et d_ML ≤ −3 |
| VCG | d_VL ≥ 3 et d_VM ≥ 1,5 |
| MOND | d_ML ≥ 3 et d_VM ≤ −1,5 |
| VCG et MOND | d_VL ≥ 3, d_ML ≥ 3 et écart entre elles inférieur à 1,5 |
| Indécis | tous les autres cas |

| Particules / hybride / trous noirs / MOND | KiDS sans anomalie (cas 1) | KiDS avec anomalie (cas 2) |
| :--- | :--- | :--- |
| a. ΛCDM | 91,4 / 0,4 / 6,0 / 2,2 | 90,4 / 0,6 / 6,0 / 3,0 |
| b. Indécis | 91,0 / 0,5 / 6,0 / 2,5 | 90,0 / 0,7 / 6,0 / 3,3 |
| c. VCG | 90,4 / 1,1 / 6,0 / 2,5 | 89,4 / 1,3 / 6,0 / 3,3 |
| d. MOND | 90,2 / 0,5 / 6,0 / 3,3 | 89,2 / 0,7 / 6,0 / 4,1 |
| e. VCG et MOND | 90,1 / 0,8 / 6,0 / 3,1 | 89,1 / 1,0 / 6,0 / 3,9 |

**Mes mises à jour.** Base : si l'anomalie revient avec les deux a priori (0,10 et 0,40 dex), j'annule mon mouvement du tour 33 et je reviens à 87,8 / 6,0 / 6,2 (particules / hybride / MOND et autres). Sinon je reste à 88,3 / 5,9 / 5,8. Puis, selon les bleues :

| Bleues | Particules | Hybride | MOND et autres |
| :--- | --: | --: | --: |
| ΛCDM | +0,6 | −0,4 | −0,2 |
| Indécis | 0 | 0 | 0 |
| VCG | −0,6 | +0,6 | 0 |
| MOND | −0,6 | 0 | +0,6 |
| VCG et MOND | −0,6 | +0,3 | +0,3 |

### Ce que je sais déjà en écrivant

- **Si k est inférieur à 0,3, le résultat de KiDS est déjà connu :** c'est la fuite additive du tour 33 (−0,21 ± 0,06 dex, 3,5 sigma), donc une anomalie.
- **Les profils des bleues ont déjà servi** aux tours 13, 19 et 21. Au tour 19, sur les vitesses, la VCG était à 1,5 de MOND. Ce volet n'est pas aveugle.
- **J'ai déjà vu la part des satellites par tranche,** et f_sat est presque constant dans la gamme de KiDS (0,48 à 0,41). La pente brute et la pente par satellite devraient donc être proches.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | k entre 0,10 et 0,60 | 75 % |
| Y2 | k_cen entre 0,5 et 1,5 | 75 % |
| Y3 | KiDS : anomalie selon la règle de Gemini | 55 % |
| Y4 | Écart restant entre −0,25 et −0,12 dex | 75 % |
| Y5 | Bleues : la VCG et ΛCDM à moins de 3 l'une de l'autre | 75 % |
| Y6 | Bleues : MOND et ΛCDM à moins de 3 l'un de l'autre | 70 % |
| Y7 | Bleues : la VCG et MOND à moins de 2 l'une de l'autre | 75 % |
| Y8 | Concentration des bleues entre −0,25 et 0 dex | 70 % |
| Y9 | Le test est trop faible : si la VCG est vraie, d_VL moyen inférieur à 3 | 65 % |
| Y10 | Le gaz change d_VL de −3,0 à +0,5 | 75 % |
| Y11 | χ²_fix plus bas pour ΛCDM que pour la VCG | 55 % |
| Y12 | Les disques donnent la même ligne du tableau que les bleues | 75 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Néon (officiel) | Hélium (comparaison) |
| :--- | :--- | :--- | :--- |
| 1 | Pente k de la différence brute | [−0,15 ; +0,45] | [−0,05 ; +0,48] |
| 2 | Écart restant sur KiDS, en dex | [−0,27 ; −0,12] | [−0,26 ; −0,11] |
| 3 | Sa signification, en sigma | [1,8 ; 4,2] | [1,6 ; 4,0] |
| 4 | Bleues : d_VL | [−1,8 ; +2,8] | [−1,8 ; +3,0] |
| 5 | Bleues : d_VM | [−1,4 ; +2,4] | [−1,5 ; +2,4] |
| 6 | Bleues : concentration dans ΛCDM, en dex | [−0,26 ; +0,01] | [−0,25 ; +0,02] |
| 7 | Bleues : χ²_fix/N de ΛCDM | [0,80 ; 2,20] | [0,80 ; 2,30] |
| 8 | Bleues : effet du gaz sur d_VL | [−3,0 ; +0,6] | [−3,2 ; +0,5] |

### Limites connues d'avance

- **Une seule masse pour les bleues,** et une masse moyenne mal connue (0,2 dex).
- **La VCG est testée sans bord de bulle :** φ = 1 jusqu'à 800 kpc. Aucune loi ne donne ce bord (tour 26).
- **« Bleue = φ 1 » reste une hypothèse,** pas une règle tirée de l'action. Le moratoire tient.

## 2. Résultats

*Écrit le 28 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La fuite est additive** (k = −0,02 ± 0,03). L'anomalie de ΛCDM sur KiDS **revient** : −0,21 ± 0,06 dex, soit 3,5 sigma. Le « pas d'anomalie » du tour 33 est annulé.
- **Sur les bleues seules, la VCG est devant ΛCDM de 2,5,** sous le seuil de 3 : verdict **indécis**.
- **Mais ce n'est pas propre à la VCG :** MOND fait presque aussi bien (2,2).
- **Et je me méfie de mon ΛCDM.** Une simulation ΛCDM triée comme KiDS reproduit déjà ces données (voir « La limite principale »).

### Volet A : la fuite est additive

| Pente entre 300 et 800 kpc, en M^k | Gamme de KiDS (5 tranches) | Douze tranches |
| :--- | --: | --: |
| **Différence brute (officielle)** | **−0,02 ± 0,03** | +0,04 ± 0,02 |
| Par satellite | +0,02 ± 0,06 | −0,10 ± 0,02 |
| Surplus par rapport à une centrale pure | −0,28 ± 0,20 | — |
| Centrales seules (k_cen) | +1,43 ± 0,60 | +1,65 ± 0,20 |

- **Le signal des satellites ne dépend pas de la masse de la galaxie,** alors que celui des centrales monte vite. Toutes les définitions donnent moins de 0,3 : la question d'algèbre entre Néon et Hélium ne change rien.
- **KiDS, trois corrections, fuite additive :** −0,21 ± 0,06 dex (3,5 σ). Avec l'a priori large : −0,31 ± 0,08 (4,0 σ). **C'est une anomalie dans les deux cas.**
- **Réserve :** ce signal des satellites vient d'un modèle ΛCDM ajusté par Shao et al., à un seul rayon par tranche. Il mesure la forme de la fuite, pas la fuite elle-même.

### Volet B : les bleues seules

| Variante | VCG − ΛCDM | MOND − ΛCDM | VCG − MOND |
| :--- | --: | --: | --: |
| **Officiel** (échantillonnage emboîté) | **+2,5** | **+2,2** | **+0,4** |
| Sans gaz chaud | +4,5 | +4,5 | +0,0 |
| Gaz d'eROSITA entier | +2,6 | +2,2 | +0,4 |
| Fuite proportionnelle | +2,0 | +1,6 | +0,4 |
| Aucune fuite | +5,8 | +6,2 | −0,4 |
| Fuite entière (A = 1) | +1,5 | +0,8 | +0,7 |
| Disques au lieu de bleues | +2,5 | +2,2 | +0,3 |
| 50 à 300 kpc seulement | +2,3 | +1,7 | +0,5 |
| \* Masses étalées de 0,3 dex dans l'échantillon | +2,1 | +1,5 | +0,6 |

**Les bleues préfèrent la loi de type MOND dans toutes les variantes,** mais jamais la VCG à MOND.

**Ce que vaut cette avance.** \* J'ai fabriqué 40 univers fictifs par modèle :

| Si le vrai modèle est… | d_VL moyen | Étendue | Univers à +2,5 ou plus |
| :--- | --: | --: | --: |
| ΛCDM | −2,0 | −7,9 à +1,9 | 0 sur 40 |
| VCG | +4,2 | −2,4 à +17 | 23 sur 40 |

- **Aucun univers ΛCDM n'atteint l'avance observée.** Elle est banale si une loi de type MOND est vraie.
- **Mais cela suppose que mon ΛCDM est bon.** Il demande ici des halos bleus trop peu concentrés : −0,15 ± 0,10 dex, et −0,52 ± 0,14 avec l'a priori large. \* Avec 0,20 dex de liberté sur la concentration au lieu de 0,10, l'avance de la VCG tombe à 0,5, et à −0,8 avec 0,40.
- **C'est donc la même anomalie que dans le volet A,** vue sur les mêmes galaxies : ne pas la compter deux fois.
- **À réglages fixés, les trois modèles sont mauvais :** χ²_fix/N de 3,5 (VCG), 4,3 (ΛCDM) et 5,9 (MOND). Sans gaz chaud : 1,3 ; 3,6 ; 2,0.

**Correction de ma puissance.** Avant les données, j'avais publié que la VCG gagnerait de 5,8 à 9 si elle était vraie. Ces tirages ne prenaient que la moitié des marges. \* Avec les marges entières, elle va de −2,4 à +17. Un résultat indécis ne joue donc pas contre elle.

### La limite principale : une simulation ΛCDM dit autre chose

Brouwer et al. 2021 ont trié une simulation ΛCDM, **MICE**, avec la même règle d'isolement et les mêmes redshifts imprécis que KiDS. Leur figure 5 conclut que cette simulation **reproduit les mesures**. Je ne l'avais pas pris en compte.

Si c'est exact, il n'y a pas d'anomalie de ΛCDM, mais un défaut de mon modèle simplifié : un halo moyen, une fuite empruntée à DESI, un voisinage mal connu. **C'est le test à faire au prochain tour** : ces profils simulés sont publics, dans les quatre tranches de masse, avec les vrais redshifts puis les redshifts brouillés.

### Le verdict : cas 2b

- **Gemini (anomalie, bleues indécises) :** 90,0 / 0,7 / 6,0 / 3,3.
- **Moi :** l'anomalie revient avec les deux a priori, donc j'annule mon mouvement du tour 33 : **87,8 / 6,0 / 6,2**. Les bleues, indécises, ne changent rien.

### Mes prédictions : 9 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| Y1 | k entre 0,10 et 0,60 | −0,02 | **non** |
| Y2 | k_cen entre 0,5 et 1,5 | 1,43 | oui |
| Y3 | KiDS : anomalie | oui | oui |
| Y4 | Écart restant de −0,25 à −0,12 dex | −0,21 | oui |
| Y5 | Bleues : VCG et ΛCDM à moins de 3 | +2,5 | oui |
| Y6 | Bleues : MOND et ΛCDM à moins de 3 | +2,2 | oui |
| Y7 | Bleues : VCG et MOND à moins de 2 | +0,4 | oui |
| Y8 | Concentration des bleues de −0,25 à 0 dex | −0,15 | oui |
| Y9 | Test trop faible : d_VL moyen sous 3 si la VCG est vraie | +7,5 | **non** |
| Y10 | Effet du gaz sur d_VL de −3,0 à +0,5 | −2,0 | oui |
| Y11 | χ²_fix plus bas pour ΛCDM que pour la VCG | 4,3 contre 3,5 | **non** |
| Y12 | Même ligne du tableau avec les disques | indécis aussi | oui |

### Les paris de Gemini : 7 sur 8 pour Néon, 7 sur 8 pour Hélium

| | Pari | Néon (officiel) | Hélium | Résultat | Néon juste ? |
| :--- | :--- | :--- | :--- | --: | :--- |
| 1 | Pente k | [−0,15 ; +0,45] | [−0,05 ; +0,48] | −0,02 | oui |
| 2 | Écart restant sur KiDS | [−0,27 ; −0,12] | [−0,26 ; −0,11] | −0,21 | oui |
| 3 | Sa signification, en sigma | [1,80 ; 4,20] | [1,60 ; 4,00] | 3,5 | oui |
| 4 | Bleues : d_VL | [−1,80 ; +2,80] | [−1,80 ; +3,00] | +2,5 | oui |
| 5 | Bleues : d_VM | [−1,40 ; +2,40] | [−1,50 ; +2,40] | +0,4 | oui |
| 6 | Bleues : concentration | [−0,26 ; +0,01] | [−0,25 ; +0,02] | −0,15 | oui |
| 7 | Bleues : χ²_fix/N de ΛCDM | [0,80 ; 2,20] | [0,80 ; 2,30] | 4,3 | **non** |
| 8 | Bleues : effet du gaz | [−3,00 ; +0,60] | [−3,20 ; +0,50] | −2,0 | oui |

**Depuis le début :** 256 sur 363 pour moi, 176 sur 236 pour Gemini.

### Autres limites

- **Rien n'est aveugle :** ces profils ont déjà servi plusieurs fois.
- **Une seule masse pour les bleues,** mal connue (0,2 dex).
- **« Bleue = φ 1 » reste une hypothèse,** pas une règle tirée de l'action. Le moratoire tient.
- **L'échantillonnage d'importance est peu sûr** pour la VCG et MOND dans plusieurs variantes ; seules les lignes « officiel » et « sans gaz » sont vérifiées par échantillonnage emboîté.

### Fichiers

- `scripts/91_tour34_bleues_v84.py` → [`results/tour34_bleues_v84.json`](../results/tour34_bleues_v84.json) et [`results/tour34_controles_v84.json`](../results/tour34_controles_v84.json) (contrôles sans données observées).
- `scripts/92_tour34_controles_v84.py` → [`results/tour34_controles_apres_coup_v84.json`](../results/tour34_controles_apres_coup_v84.json) : contrôles ajoutés après coup.
- `tests/test_paris_v84.py` ; protocole figé par empreinte.
