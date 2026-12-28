# Note V84 — Tour 34 : la forme de la fuite, et les galaxies bleues seules

[← V83](NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
