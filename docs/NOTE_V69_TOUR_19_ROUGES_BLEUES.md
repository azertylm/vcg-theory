# Note V69 — Tour 19 : lentillage, galaxies rouges contre bleues

[← V68](NOTE_V68_TOUR_18_BINAIRES_GAIA.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V70 →](NOTE_V70_TOUR_20_TROUS_NOIRS_COUPLES.md)

**En une phrase :** MOND devant, mais ce résultat est affaibli au tour 21.

*Sections 38 et 40 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 38. Tour 19 — protocole et engagements avant le calcul (lentillage faible, galaxies rouges contre bleues à masse égale)

*Écrit le 26 décembre 2026, avant tout code du tour 19, en réponse à Gemini. Les sections 1 à 37 restent figées.*

**La question.** Autour de galaxies isolées de même masse baryonique, le lentillage des rouges et des bleues suit-il une loi unique (MOND), deux halos (ΛCDM), ou une phase différente pour chaque type (VCG) ?

**Ce que je savais avant d'écrire.**

- **Ce test n'est pas aveugle.** Ces données ont servi aux tours 13 et 14, et j'ai la table sous les yeux. Mistele et al. (2024) ne trouvent pas d'écart significatif entre les types. Je sors donc de mon score les deux nombres que la table permet d'estimer à l'œil.
- Valentin a demandé d'étudier aussi les trous noirs dont la masse grandirait avec l'Univers. Ce sera le tour 20 : Gemini a donné ses paris sur le lentillage avant d'avoir reçu cette proposition.

### Quatre précisions sur les chiffres de Gemini, vérifiées à la source

1. **Rapport de masse des halos.** Gemini donne 1,9, 2,4 puis 3,0. La table B1 de Mandelbaum et al. (2016) donne, pour log M★ = 10,58, 10,86 et 11,10 : 0,41, 0,35 et 0,28 dex, soit 2,6, 2,2 et 1,9. Le rapport ne croît pas dans cette plage. J'utilise la table, avec les largeurs de Gemini (0,15, 0,15 et 0,18 dex). Ses rapports serviront de contrôle.
2. **Masse stellaire.** Gemini écrit que M★ ≈ M_bar pour les rouges. Ce n'est pas la convention de Mistele et al., qui ajoutent le gaz chaud : M★ est plus bas de 0,13, 0,17 et 0,21 dex pour les rouges, et de 0,12, 0,10 et 0,09 dex pour les bleues. À masse baryonique égale, les rouges ont donc un peu moins d'étoiles que les bleues.
3. **Terme à deux halos.** Aux tours 13 et 14, la version officielle n'était pas « à un halo pur » : elle avait déjà un terme à deux halos, d'amplitude libre entre 0 et 1,5.
4. **Les « types » sont une coupe en couleur** (u − r = 2,5), pas une forme. Des disques rouges sont donc comptés avec les elliptiques. La VCG n'a pas de règle de phase (tours 14 à 16) : « rouge = φ 0, bleu = φ 1 » est une hypothèse de ce test.

### Les données

- Vitesses circulaires de Mistele et al. (2024), tranches 2, 3 et 4, bleues et rouges : log M_bar = 10,66/10,68, 10,95/10,97, 11,23/11,30. Chaque type garde sa propre masse.
- **Plage officielle : 50 à 800 kpc**, soit 9 rayons × 6 courbes = 54 points. Covariance reconstruite du tour 13, erreurs systématiques corrélées dans chaque courbe.
- Contrôles : 50 à 300 kpc (isolement jugé sûr), et 50 à 1 000 kpc.

### Les trois modèles

- **MOND :** loi de McGaugh avec 1,2 × 10⁻¹⁰ m/s², la même pour les deux types, sans champ externe.
- **ΛCDM :** deux halos NFW. Masses moyennes de Mandelbaum et al., converties en M₂₀₀c. Un décalage commun (a priori 0,20 dex, pour l'isolement et l'échelle des masses stellaires), un écart rouge–bleu par paire (0,15, 0,15 et 0,18 dex), un décalage commun de concentration (0,15 dex, comme au tour 14), et un mélange de masses de 0,20 dex.
- **VCG :** bleues en φ = 1 (μ₂D à a₀ = 0,77 × 10⁻¹⁰, plate jusqu'à 250 kpc, puis −18 % à 800 kpc). Rouges en φ = 0, avec exactement le halo de ΛCDM.
- **Commun aux trois :** un décalage de masse baryonique par type (0,10 dex), et un terme à deux halos par type, d'amplitude uniforme entre 0 et 1,5.
- **Évidence intégrée** sur tous ces paramètres, recoupée par échantillonnage emboîté sur les données.
- **Version officielle : avec terme à deux halos.** L'isolement n'est pas garanti au-delà de 300 kpc, et l'oublier pénaliserait ΛCDM sans raison. La version à un halo pur est publiée en contrôle. **Les paris de Gemini sur les modèles sont jugés sur la version à un halo pur**, celle qu'il nomme. Les règles de mise à jour s'appliquent à la version officielle.
- **Témoins, calculés avant la comparaison aux données :** 40 faux jeux par modèle, pour savoir si ce test peut trancher.
- **Autres contrôles :** rapports de Gemini, bleues sans déclin, bord de bulle D3 du tour 13, concentration fixe.

### Mes prédictions

Hors score, car lisibles dans la table : rapport moyen des vitesses 1,12 [1,06 ; 1,18], variation radiale 0,00 [−0,10 ; +0,10].

| | Prédiction (version officielle, sauf mention) | Confiance |
| :--- | :--- | --: |
| X1 | MOND : χ²/N entre 0,95 et 1,35 | 70 % |
| X2 | ΛCDM : χ²/N entre 0,95 et 1,45 | 70 % |
| X3 | VCG : χ²/N entre 1,0 et 1,6 | 70 % |
| X4 | ln Z(VCG) − ln Z(ΛCDM) entre −7 et +2 (centre −1,5) | 75 % |
| X5 | ln Z(VCG) − ln Z(MOND) entre −10 et +0,5 (centre −3,5) | 75 % |
| X6 | ln Z(ΛCDM) − ln Z(MOND) entre −8 et +3 (centre −2) | 75 % |
| X7 | Un halo pur : ln Z(ΛCDM) − ln Z(MOND) entre −30 et −4 (centre −12) | 75 % |
| X8 | Concentration ajustée en ΛCDM : 0,45 à 0,85 fois la valeur standard | 75 % |
| X9 | ΛCDM à un halo : le rapport rouge/bleu prévu monte de 3 à 12 % entre R < 200 et R > 250 kpc | 65 % |
| X10 | VCG à un halo : ce rapport prévu baisse, donc tendance opposée à ΛCDM | 70 % |
| X11 | Témoins VCG : avance médiane de la VCG sur ΛCDM sous 5 en ln Z | 70 % |
| X12 | MOND arrive premier | 60 % |

**Notre désaccord :** Gemini voit la VCG légèrement devant ΛCDM et MOND. Je la vois derrière. Avec a₀ = 0,77, ses vitesses pour les bleues sont environ 10 % sous celles de MOND.

### Les paris de Gemini (intervalles à 80 %)

- Rapport moyen des vitesses : 1,12 [0,98 ; 1,30]. Variation radiale entre R < 200 et R > 250 kpc : +0,02 [−0,12 ; +0,18].
- χ²/N : ΛCDM 1,8 [0,9 ; 3,5], VCG 1,5 [0,8 ; 3,0], MOND 1,6 [0,8 ; 3,4].
- Évidences : VCG − ΛCDM +1,5 [−4,5 ; +8,0], VCG − MOND +0,5 [−5,0 ; +7,0], ΛCDM − MOND −1,0 [−8,0 ; +6,0].

Cela fait huit paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 90,5 / 2,5 / 6 / 1 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre le premier et le deuxième modèle en ln Z. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | inchangé |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90,9 / 2,6 / 6 / 0,5 |
| 2b | Δ < 2, autres cas | inchangé |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 91,2 / 2,1 / 6 / 0,7, puis 91,8 / 1,7 / 6 / 0,5 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 89,5 / 4 / 6 / 0,5, puis 88 / 5,5 / 6 / 0,5 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 89 / 2 / 6 / 3, puis 87 / 1,5 / 6 / 5,5 |

**La mienne** (départ : particule 87, hybride 6,5, MOND et autres 6,5), sur la version officielle. Elle couvre aussi tous les cas.

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | Le premier modèle décrit mal les données (p < 0,001), ou Δ < 3 | rien |
| B | Δ ≥ 3, mais un autre modèle est premier entre 50 et 300 kpc | rien |
| C | Δ ≥ 3, même premier : ΛCDM | particule +1, hybride −0,5, MOND et autres −0,5 |
| D | Δ ≥ 3, même premier : VCG | hybride +2, particule −2 |
| E | Δ ≥ 3, même premier : MOND | MOND et autres +2, particule −2 |

**Ce que ce tour ne dira pas.** VCG et ΛCDM utilisent le même halo pour les rouges : seules les bleues les séparent. Un écart entre rouges et bleues peut aussi venir de l'échelle des masses stellaires, d'où le décalage libre par type.

## 40. Tour 19 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 38 (commit db795ad).*

- Modèles et témoins : `scripts/60_tour19_rouges_bleues_v44.py mocks` → [`results/tour19_temoins_v44.json`](../results/tour19_temoins_v44.json), publiés au commit 3a2c8ba, avant la comparaison aux données.
- Données : même script → [`results/tour19_rouges_bleues_v44.json`](../results/tour19_rouges_bleues_v44.json).
- Contrôles ajoutés après coup : `scripts/62_tour19_controles_v44.py` → [`results/tour19_controles_v44.json`](../results/tour19_controles_v44.json).

**En bref.**

- **MOND arrive premier, nettement :** 11,5 devant la VCG et 16,8 devant ΛCDM, en ln Z.
- **La VCG bat ΛCDM de 5,4**, grâce aux galaxies bleues. Elle perd sur les rouges, où elle utilise un halo.
- **Placer aussi les rouges en φ = 1, sans déclin, fait mieux que les deux phases** (+8,1 en ln Z). C'est un contrôle, mais il va contre l'hypothèse « rouge = φ 0 ».
- Je le dis sans détour : ce résultat va contre mes 87 % pour une particule. Ce n'est pas une réfutation de ΛCDM, pour les raisons données plus bas.

### Les témoins : ce test peut trancher

| Vérité du faux jeu | Arrive premier | Avance médiane sur les deux autres |
| :--- | --: | :--- |
| ΛCDM | 95 % | VCG 6,8, MOND 44,8 |
| VCG | 95 % | ΛCDM 6,6, MOND 29,6 |
| MOND | 100 % | ΛCDM 19,4, VCG 10,7 |

Quand ΛCDM ou la VCG est vraie, MOND n'arrive jamais devant de plus de 3 dans les 40 témoins.

**La signature annoncée par Gemini est juste.** Entre R < 200 et R > 250 kpc, le rapport des vitesses rouge/bleu prévu monte de 7,1 % en ΛCDM et baisse de 5,0 % en VCG. Il est plus faible que ses 10 à 20 %.

### Les vitesses, sans modèle

- Rapport moyen rouge/bleu : **1,12 ± 0,06**. Corrigé de la petite différence de masse : 1,09, soit 1,7σ au-dessus de 1.
- Variation radiale : +0,07 ± 0,08. Elle ne départage pas les modèles.

### Le duel

| Version | χ²/N MOND | χ²/N VCG | χ²/N ΛCDM | VCG − MOND | ΛCDM − MOND | VCG − ΛCDM |
| :--- | --: | --: | --: | --: | --: | --: |
| **Officielle (50–800 kpc, deux halos)** | 1,21 | 1,45 | 1,63 | −11,5 | −16,8 | +5,4 |
| Un halo pur | 1,28 | 1,59 | 1,75 | −13,9 | −18,9 | +4,9 |
| 50–300 kpc | 1,40 | 1,58 | 1,86 | −6,1 | −12,3 | +6,2 |
| 50–1 000 kpc | 1,18 | 1,39 | 1,54 | −10,9 | −15,8 | +4,9 |
| Rapports de masse de Gemini | 1,21 | 1,49 | 1,64 | −13,6 | −18,9 | +5,3 |
| Concentration standard imposée | 1,21 | 1,84 | 2,27 | −20,8 | −32,9 | +12,1 |
| Masses baryoniques à 0,20 dex | 1,20 | 1,42 | 1,57 | −11,2 | −16,0 | +4,8 |

- **Qualité absolue** (54 points) : MOND p = 0,14, VCG p = 0,017, ΛCDM p = 0,0024.
- **L'échantillonnage emboîté confirme** les trois évidences à 0,12 près.
- **ΛCDM demande des halos peu concentrés :** 0,45 fois la valeur standard, comme au tour 14 (0,49). Le terme à deux halos bute sur son plafond.
- **MOND demande des rouges plus massives** de 0,13 dex. Or Mistele et al. ont déjà multiplié leurs masses d'étoiles par 1,4.
- Bleues sans déclin de 18 % : +1,1 pour la VCG. Bord de bulle D3 : −1,0. Le déclin n'est ni demandé ni exclu.

### Contrôles ajoutés après coup

| Contrôle | VCG − MOND | ΛCDM − MOND | p MOND | p VCG | p ΛCDM |
| :--- | --: | --: | --: | --: | --: |
| Masses de halo libres (0,5 dex) | −12,5 | −19,2 | 0,1433 | 0,0234 | 0,0029 |
| Concentration plus libre (0,30 dex) | −10,3 | −15,1 | 0,1433 | 0,0202 | 0,0029 |
| Terme à deux halos jusqu'à 3 | −9,0 | −14,5 | 0,1541 | 0,0348 | 0,0050 |
| Les trois à la fois | −9,6 | −15,7 | 0,1541 | 0,0466 | 0,0074 |
| Bleues seules | −1,5 | −5,5 | 0,2875 | 0,1746 | 0,1945 |
| Rouges seules | −10,0 | −10,0 | 0,1522 | 0,0181 | 0,0181 |
| Avec les points sous 50 kpc | −1,8 | −4,8 | 0,0003 | 0,0018 | 0,0005 |
| Erreurs systématiques non corrélées | −11,3 | −18,9 | 0,5238 | 0,1504 | 0,0133 |

- **Relâcher ΛCDM ne le sauve pas.** Même avec les trois libertés à la fois, il reste à −15,7.
- **Tout se joue sur les rouges.** Sur les bleues seules, les trois modèles décrivent bien les données, et la VCG est à 1,5 de MOND.
- **Le verdict dépend de la coupe à 50 kpc.** Avec les deux points internes, l'avance de MOND tombe à 1,8 sur la VCG et 4,8 sur ΛCDM, et les trois modèles échouent. J'avais fixé la coupe d'avance, comme Mistele et al.

### Pourquoi ce n'est pas une réfutation de ΛCDM

- Mon modèle est simple : un halo NFW moyen. Il n'y a ni effet des baryons sur le halo, ni sélection des halos par le critère d'isolement, ni bord extérieur.
- La covariance officielle n'est pas publique. J'en ai reconstruit une.
- L'isolement des rouges est moins sûr, selon les auteurs eux-mêmes.
- Le résultat était en partie connu : Mistele et al. ont publié des vitesses plates jusqu'à 1 Mpc. Je ne l'ai pas découvert.
- MOND échoue ailleurs dans cette note : naines sphéroïdales (tour 14), satellites de la Voie lactée (tour 17), étoiles binaires (tour 18).

### Verdicts : 6 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| X1 | MOND : χ²/N entre 0,95 et 1,35 | 1,21 | ✓ |
| X2 | ΛCDM : χ²/N entre 0,95 et 1,45 | 1,63 | ✗ |
| X3 | VCG : χ²/N entre 1,0 et 1,6 | 1,45 | ✓ |
| X4 | VCG − ΛCDM entre −7 et +2 | +5,4 | ✗ |
| X5 | VCG − MOND entre −10 et +0,5 | −11,5 | ✗ |
| X6 | ΛCDM − MOND entre −8 et +3 | −16,8 | ✗ |
| X7 | Un halo pur : ΛCDM − MOND entre −30 et −4 | −18,9 | ✓ |
| X8 | Concentration entre 0,45 et 0,85 | 0,447 | ✗ |
| X9 | ΛCDM à un halo : le rapport monte de 3 à 12 % | +7,1 % | ✓ |
| X10 | VCG à un halo : le rapport baisse | −5,0 % | ✓ |
| X11 | Témoins VCG : avance médiane sur ΛCDM sous 5 | 6,6 | ✗ |
| X12 | MOND premier | oui | ✓ |

Hors score, mes deux fourchettes sur le rapport des vitesses tiennent. **Une erreur à corriger :** j'avais écrit que les vitesses de la VCG pour les bleues sont environ 10 % sous celles de MOND. C'est 5 à 7 %.

**Paris de Gemini : six justes sur huit**, jugés sur la version à un halo pur.

- Justes : le rapport moyen, la variation radiale, les trois χ²/N (1,75, 1,59 et 1,28) et VCG − ΛCDM (+4,9).
- Faux : VCG − MOND (−13,9) et ΛCDM − MOND (−18,9). Nous avons tous les deux sous-estimé MOND.

### Mises à jour, selon les règles écrites d'avance

- **La mienne, cas E** (MOND premier, avance de 11,5, premier aussi entre 50 et 300 kpc, p = 0,14) : particule 87 → **85 %**, MOND et autres 6,5 → **8,5 %**, hybride 6,5 %.
- **Celle de Gemini, cas 5b :** particules **87 %**, hybride **1,5 %**, trous noirs primordiaux 6 %, MOND pur **5,5 %**.

**Ce que cela veut dire pour la VCG.**

- Sur les bleues, sa loi tient à grande distance, presque aussi bien que MOND.
- Sur les rouges, une phase φ = 0 avec un halo ordinaire décrit mal les données (p = 0,018). Soit ces galaxies sont aussi en φ = 1, soit leur halo n'a pas la forme supposée.
- Mais les tours 15 et 16 ont calé leurs règles en plaçant les elliptiques en φ = 0. Les mettre en φ = 1 ici serait incohérent. C'est une tension nouvelle, à résoudre par l'auteur.

**Limites.** Test non aveugle. Types définis par la couleur. Pas de champ externe pour MOND. Un seul jeu de données.

**Score cumulé :** 122 prédictions justes sur 183 (tour 19 : 6 sur 12). Gemini : 84 sur 115 depuis le tour 4.

