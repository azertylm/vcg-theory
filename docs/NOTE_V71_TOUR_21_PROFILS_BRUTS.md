# Note V71 — Tour 21 : le tour 19 refait sur les profils bruts

[← V70](NOTE_V70_TOUR_20_TROUS_NOIRS_COUPLES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V72 →](NOTE_V72_TOUR_22_TROIS_ENVIRONNEMENTS.md)

**En une phrase :** Par type, MOND et ΛCDM sont à égalité ; avec isolement spectroscopique, ΛCDM est devant de 5,9.

*Sections 42, 43, 44 et 45 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 42. Tour 21 — protocole et engagements avant le calcul (le résultat du tour 19 tient-il sur les profils bruts et avec un isolement spectroscopique ?)

*Écrit le 27 décembre 2026, avant tout code du tour 21, avec les paris de Gemini. Les sections 1 à 41 restent figées.*

**La question.** Au tour 19, une loi unique de type MOND a battu la VCG de 11,5 et ΛCDM de 16,8. Est-ce un fait physique, ou un effet de la méthode : vitesses déprojetées, masses des galaxies rouges, isolement par redshifts photométriques ?

**Un fait nouveau.** Un article de ce mois (Li et al., arXiv:2612.18036, non relu à ma connaissance) refait la mesure avec les redshifts spectroscopiques de DESI. Il conclut que les vitesses plates de Mistele et al. viennent de l'isolement photométrique. Ses profils ΔΣ et leurs covariances sont publics (Zenodo 25262072). Ce sont d'autres lentilles et d'autres sources que KiDS : **c'est un test indépendant, et je l'ajoute.**

**Ce que je savais avant d'écrire. Ce test n'est pas aveugle.**

- Li et al. publient, pour R < 1 Mpc, l'écart entre un halo NFW et une courbe plate d'amplitude libre : Δχ² = 29,1 en faveur de NFW (veto à 1 Mpc), 37,3 (environnement pauvre), 48,7 (moyen) et 17,3 en faveur de la courbe plate (dense).
- Brouwer et al. (2021) publient l'écart entre types : 0,17 dex pour la forme et 0,27 dex pour la couleur, soit au moins 5,7σ. Il faudrait un biais d'au moins 0,4 dex sur les masses d'étoiles pour l'expliquer.
- Je n'ai lu aucune valeur des profils de Li et al., ni celles de la figure 8 de Brouwer et al. J'ai lu leurs en-têtes et leur documentation.

### Ce que contiennent les fichiers demandés par Gemini

- **La séparation par type existe**, par couleur (u − r = 2,5) et par forme (indice de Sérsic 2). Sa condition est donc remplie.
- **Mais elle est donnée en fonction de g_bar, pas du rayon**, pour une seule tranche de masse. Les trois paires du tour 19 n'existent pas en profils bruts publics.
- **La covariance n'est pas dans ma copie** (Zenodo 24202463), seulement les erreurs par point.
- J'adapte donc le protocole ainsi, avant tout calcul : volet A sur ces profils, volet B sur ceux de Li et al.

**Deux précisions pour Gemini.** Le tour 19 avait déjà un mélange de masses de 0,20 dex dans les halos. Et il n'utilisait pas g = 4GΔΣ, mais la déprojection de Mistele et al.

### Les modèles, projetés en ΔΣ

- **ΛCDM réaliste, selon la recette de Gemini :** halo tronqué BMO (τ = 2,5), étoiles centrales, dispersion de masse de 0,30 dex (rouges) et 0,20 dex (bleues), concentration réduite de 15 %, masses de Mandelbaum et al. (table B1). J'y laisse les mêmes libertés qu'au tour 19 : décalage commun de masse (0,20 dex), écart rouge–bleu (0,15 dex), concentration (0,15 dex).
- **NFW simple :** le modèle du tour 19, pour mesurer le gain de la recette.
- **MOND :** loi de McGaugh, a₀ = 1,2 × 10⁻¹⁰ m/s², sans champ externe. **MOND + EFE :** la même avec un champ externe, log₁₀(g_ext/a₀) ~ N(−1,5 ; 0,5) comme au tour 4.
- **VCG :** bleues en φ = 1 (μ₂D, a₀ = 0,77 × 10⁻¹⁰, −18 % entre 250 et 800 kpc), rouges en φ = 0 avec exactement le halo ΛCDM réaliste. Contrôle : tout en φ = 1.
- **Masse baryonique :** bleues, décalage N(0 ; 0,10 dex). Rouges, décalage uniforme entre 0 et 0,35 dex : 0 est la calibration de Brouwer et al., 0,35 celle de Mistele et al. (étoiles × 1,4, plus le gaz chaud). Je ne choisis pas entre les deux.

### Volet A : KiDS, profils bruts par type (Brouwer et al., figure 8)

- **Officiel :** séparation par couleur, g_bar entre 8,7 × 10⁻¹⁵ et 2,2 × 10⁻¹² m/s², soit 50 à 800 kpc pour log M_gal = 10,6. Masse effective N(10,6 ; 0,2). Terme à deux halos d'amplitude uniforme entre 0 et 1 par type. Erreurs indépendantes, faute de covariance.
- **Contrôles :** séparation par forme, 50 à 300 kpc, points sous 50 kpc ajoutés, erreurs corrélées (0,3 entre voisins), masses de Brouwer ou de Mistele imposées.
- **Les paris et la règle de Gemini s'appliquent à ce volet**, avec MOND sans champ externe.

### Volet B : isolement spectroscopique (Li et al.)

- **Échantillons :** veto à 1 Mpc et environnement pauvre (les deux officiels), puis veto à 2 Mpc, moyen et dense. S'y ajoutent leur reproduction de l'échantillon photométrique de Mistele et le test où des erreurs de redshift sont ajoutées à DESI.
- 50 à 800 kpc, covariances publiées, corrigées du nombre fini de rééchantillonnages (64).
- **Masse et couleur moyennes ne sont pas publiées.** Je les laisse libres : log M★ uniforme entre 10,3 et 11,2, fraction de rouges entre 0,3 et 0,8, communes aux trois modèles.
- **Terme d'environnement entre −1 et +3**, le même pour les trois modèles. Il peut être négatif : choisir des galaxies sans voisines vide aussi la matière autour d'elles, ce qui peut imiter un déclin. Li et al. n'en tiennent pas compte dans leurs ajustements.
- **Témoins :** 40 faux jeux par modèle, pour savoir ce que ce volet peut trancher.

### Mes prédictions

Hors score, car publiés : le rapport rouge/bleu du volet A (1,5 à 1,9).

| | Prédiction | Confiance |
| :--- | :--- | --: |
| U1 | Veto à 1 Mpc : ln Z(ΛCDM) − ln Z(MOND) entre 0 et +14 (centre +6) | 75 % |
| U2 | Environnement pauvre : entre 0 et +16 (centre +7) | 75 % |
| U3 | Environnement dense : entre −8 et +4 | 70 % |
| U4 | Veto à 1 Mpc : MOND + EFE fait mieux que MOND d'au moins 1 | 65 % |
| U5 | Échantillon photométrique refait par Li et al. : MOND devant ΛCDM de 0 à 10 | 65 % |
| U6 | Volet A : χ²/N de MOND entre 0,9 et 3,5 (centre 1,8) | 70 % |
| U7 | Volet A : ln Z(ΛCDM) − ln Z(MOND) entre 0 et +15 (centre +6) | 70 % |
| U8 | Volet A : ln Z(VCG) − ln Z(ΛCDM) entre −4 et +5 | 75 % |
| U9 | Volet A : MOND demande des rouges plus massives de plus de 0,20 dex | 80 % |
| U10 | Veto à 1 Mpc : ln Z(VCG) − ln Z(ΛCDM) entre −5 et +2 | 70 % |
| U11 | Témoins du veto : quand MOND est vrai, son avance médiane sur ΛCDM dépasse 3 | 60 % |
| U12 | Environnement pauvre : terme d'environnement ajusté sous +0,5 en ΛCDM | 70 % |

**Notre désaccord :** Gemini attend MOND encore devant, de 4,5 sur ΛCDM. J'attends ΛCDM devant dans les deux volets.

### Les paris de Gemini (volet A, intervalles à 80 %)

- Rapport moyen ΔΣ rouge/bleu : 1,25 [1,00 ; 1,65].
- χ²/N : ΛCDM réaliste 1,35 [0,75 ; 2,40], VCG 1,30 [0,75 ; 2,30], MOND 1,25 [0,70 ; 2,40].
- Gain du halo réaliste sur le NFW simple : +5,0 [+0,5 ; +12,0].
- MOND − ΛCDM : +4,5 [−6,0 ; +13,0]. VCG − ΛCDM : +2,5 [−3,5 ; +8,5]. MOND − VCG : +2,0 [−5,0 ; +9,5].
- Ajout des points sous 50 kpc, effet sur MOND − ΛCDM : −4,0 [−12,0 ; +1,0].

Cela fait neuf paris.

### Les règles de mise à jour (matière noire)

**Celle de Gemini**, sur le volet A (départ 87 / 1,5 / 6 / 5,5 pour particules, hybride, trous noirs primordiaux, MOND pur). Δ est l'écart entre les deux premiers. J'ai vérifié que les lignes couvrent tous les cas et que chacune somme à 100.

| Cas | Condition | Nouveau partage |
| :--- | :--- | :--- |
| 1 | χ²/N du premier au-dessus de 3 | 89 / 2 / 6 / 3 |
| 2a | Δ < 2 entre VCG et ΛCDM, MOND à 5 ou plus derrière les deux | 90 / 2,5 / 6 / 1,5 |
| 2b | Δ < 2, autres cas | 89 / 2 / 6 / 3 |
| 3a, 3b | ΛCDM premier, Δ de 2 à 5, puis ≥ 5 | 90 / 2 / 6 / 2, puis 91 / 1,5 / 6 / 1,5 |
| 4a, 4b | VCG première, Δ de 2 à 5, puis ≥ 5 | 88 / 3,5 / 6 / 2,5, puis 87 / 5,5 / 6 / 1,5 |
| 5a, 5b | MOND premier, Δ de 2 à 5, puis ≥ 5 | 86,5 / 1,5 / 6 / 6, puis 84,5 / 1 / 6 / 8,5 |

**La mienne**, d'abord sur le volet B (départ : particule 85, hybride 6,5, MOND et autres 8,5). MOND compte ici pour moitié sans champ externe et pour moitié avec. L'écart D vaut ln Z(ΛCDM) − ln Z(MOND).

| Cas | Condition | Effet |
| :--- | :--- | :--- |
| A | D ≥ 3 dans les deux échantillons officiels | particule +2, MOND et autres −2 ; encore +1 et −1 si D ≥ 3 aussi au volet A |
| B | D ≤ −3 dans les deux | MOND et autres +2, particule −2 ; encore +1 et −1 si D ≤ −3 aussi au volet A |
| C | Tous les autres cas | particule +1, MOND et autres −1 |

Dans tous les cas, si la VCG devance les deux autres d'au moins 3 dans les deux échantillons officiels : hybride +1,5, particule −1,5.

Le cas C retire la moitié du bonus donné à MOND au tour 19 : l'isolement photométrique, dont il dépendait, est maintenant contesté.

**Énergie noire.** Gemini reconnaît une erreur de report et corrige son partage : Λ 56, couplage 23, quintessence 20,5, trous noirs couplés 0,5. J'ai vérifié son calcul. Le registre est corrigé.

**Ce que ce tour ne dira pas.** Le volet B ne sépare pas les rouges des bleues : il teste mal la VCG. Et si ΛCDM gagne, cela ne dira rien de la nature de la particule.

## 43. Tour 21 — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 42 (commit d6dd0ed).*

- Modèles et témoins : `scripts/63_tour21_profils_bruts_v44.py mocks` → [`results/tour21_temoins_v44.json`](../results/tour21_temoins_v44.json), publiés au commit 0142473, avant la comparaison aux données.
- Données : même script → [`results/tour21_profils_bruts_v44.json`](../results/tour21_profils_bruts_v44.json).
- Contrôles ajoutés après coup : `scripts/64_tour21_controles_v44.py` → [`results/tour21_controles_v44.json`](../results/tour21_controles_v44.json).

**En bref.**

- **La grande avance de MOND au tour 19 ne se retrouve pas sur les profils bruts.** Par type, MOND et ΛCDM sont à égalité (0,15 en ln Z, contre 16,8). Sur l'échantillon de Mistele refait par Li et al., avec sa vraie covariance, l'avance n'est que de 2,8.
- **MOND a besoin de galaxies rouges environ deux fois plus massives** que ne le disent Brouwer et al. (0,32 dex). Avec leurs masses, il est rejeté de 37,5.
- **Avec un isolement spectroscopique, ΛCDM passe devant** : +5,9 pour le veto à 1 Mpc, mais +1,1 seulement en environnement pauvre.
- **Des redshifts imprécis suffisent à aplatir les courbes** et à faire paraître les halos trop peu concentrés.
- **Le problème de la VCG sur les rouges ne tient plus.** Il reposait sur la masse élevée donnée aux rouges au tour 19.

### Volet A : KiDS, profils bruts par type

Rapport ΔΣ rouge/bleu entre 50 et 800 kpc : **1,55 ± 0,12** (0,19 dex). Pour MOND, à masse égale, les deux courbes devraient être identiques.

| Version | χ²/N ΛCDM | χ²/N VCG | χ²/N MOND | ΛCDM − MOND | VCG − ΛCDM |
| :--- | --: | --: | --: | --: | --: |
| **Couleur, 50 à 800 kpc (officiel)** | 0,85 | 1,16 | 1,50 | −0,15 | −2,3 |
| Forme (Sérsic) | 0,63 | 0,66 | 1,23 | −0,22 | +0,04 |
| 50 à 300 kpc | 0,82 | 0,94 | 0,97 | −2,2 | −0,33 |
| Points sous 50 kpc ajoutés | 0,97 | 1,41 | 1,94 | +5,4 | −4,3 |
| Erreurs corrélées | 0,95 | 1,16 | 1,33 | −2,0 | −1,1 |

**Tout dépend de la masse des rouges** (contrôle ajouté après coup, masse imposée) :

| Masse ajoutée aux rouges | ΛCDM − MOND | p de MOND |
| :--- | --: | --: |
| 0,00 dex (masses de Brouwer et al.) | +37,5 | < 0,0001 |
| 0,10 dex | +20,1 | < 0,0001 |
| 0,20 dex | +6,5 | 0,0010 |
| 0,25 dex | +1,7 | 0,0154 |
| 0,30 dex | −1,2 | 0,0649 |
| 0,35 dex (masses de Mistele et al.) | −1,9 | 0,0819 |
| 0,45 dex | +5,2 | 0,0010 |
| 0,55 dex | +27,7 | < 0,0001 |

- MOND n'est bon qu'entre 0,25 et 0,35 dex environ. Le tour 19 utilisait les masses de Mistele et al., donc 0,35. Je l'avais noté en section 40, sans en mesurer le poids.
- ΛCDM ne dépend presque pas de ce choix. Mais il demande encore ici des halos peu concentrés (0,34 fois la valeur standard, réduction de 15 % comprise).
- **La recette réaliste de Gemini n'apporte presque rien** par rapport au NFW simple (+0,26).

**D'où venait l'avance du tour 19 ? Je ne le sais qu'en partie** (contrôle ajouté après coup).

- J'ai refait le tour 19 avec des rouges moins massives de 0,35 dex. MOND reste devant ΛCDM de 8,9. La masse des rouges explique donc environ la moitié de l'avance.
- Avec les mêmes masses élevées, les profils bruts ne donnent que 1,9.
- Le reste peut venir de la déprojection, de la covariance que j'avais reconstruite, ou de la séparation en trois tranches de masse (54 points contre 18 ici). Je ne peux pas trancher sans les profils bruts par tranche et par type.

### Volet B : isolement spectroscopique

**Les témoins.** Sur le veto à 1 Mpc, si MOND est vrai, il devance ΛCDM de 3,7 en médiane. Si ΛCDM est vrai, il devance MOND de 9,5. Ce volet sépare donc ces deux modèles. Il ne sépare pas la VCG de ΛCDM, comme annoncé.

| Échantillon | ΛCDM − MOND | Gain du champ externe | VCG − ΛCDM | p ΛCDM | p MOND | Concentration (1 = standard) |
| :--- | --: | --: | --: | --: | --: | --: |
| **Veto à 1 Mpc (officiel)** | +5,9 | −3,1 | −0,37 | 0,54 | 0,0065 | 0,58 |
| **Environnement pauvre (officiel)** | +1,1 | +1,1 | +0,12 | 0,79 | 0,5063 | 0,88 |
| Veto à 2 Mpc | +9,4 | −4,1 | −0,95 | 0,46 | 0,0002 | 0,42 |
| Environnement moyen | +6,9 | +4,8 | +0,20 | 0,20 | 0,0028 | 0,74 |
| Environnement dense | −0,78 | −2,4 | +0,34 | 0,26 | 0,1208 | 0,56 |
| KiDS, isolement photométrique | −2,8 | −2,8 | +1,1 | 0,75 | 0,7470 | 0,51 |
| DESI, vrais redshifts | +18,2 | +18,3 | −1,8 | 0,34 | < 0,0001 | 0,95 |
| DESI, redshifts dégradés | +7,0 | +5,5 | +0,90 | 0,68 | 0,0293 | 0,63 |

- **Le test le plus parlant est dans les deux dernières lignes :** même catalogue DESI et même règle d'isolement, seule la précision des redshifts change. Avec les vrais redshifts, ΛCDM devance MOND de 18,2. Avec des redshifts dégradés comme dans KiDS, l'avance tombe à 7,0, et la concentration apparente passe de 0,95 à 0,63. L'isolement photométrique aplatit donc bien les courbes.
- **Cela explique en partie les halos trop peu concentrés** des tours 14 et 19 (0,49 et 0,45). En partie seulement : le veto à 1 Mpc, spectroscopique lui aussi, demande encore 0,58.
- **MOND avec champ externe n'est pas éliminé.** Il explique les vrais redshifts de DESI aussi bien que ΛCDM. Mais il n'aide pas sur le veto à 1 Mpc (−3,1).
- **En environnement pauvre, rien n'est tranché.**
- **L'échantillonnage emboîté** confirme les évidences à 0,4 près.

**Réserve sur l'article de Li et al.** (contrôle ajouté après coup). Je retrouve leurs chiffres sur V², au facteur près de correction du rééchantillonnage (0,78), qui ne semble pas appliqué dans leur tableau. Mais leur V² utilise des points au-delà de 1 Mpc, souvent négatifs, que ni un halo ni une courbe plate ne décrivent. Sur ΔΣ brut sous 1 Mpc, la préférence est deux à quatre fois plus faible :

| Échantillon | Publié | Refait sur V² | Refait sur ΔΣ, R < 1 Mpc |
| :--- | --: | --: | --: |
| Veto à 1 Mpc | +29,1 | +22,5 | +13,3 |
| Pauvre | +37,3 | +29,0 | +8,4 |
| Moyen | +48,7 | +37,8 | +17,2 |
| Dense | −17,3 | −13,5 | −5,8 |

Δχ² entre courbe plate et halo NFW, positif en faveur du halo. Les « 6 à 7σ » de l'article deviennent 3 à 4σ. La conclusion garde son sens, pas sa force.

### Ce que cela change pour la VCG

- **Au tour 19**, mettre toutes les galaxies en φ = 1 faisait 8,1 de mieux que « rouge = φ 0, bleu = φ 1 ». **Ici c'est l'inverse :** −5,7 sur les profils bruts, −8,3 sur le veto à 1 Mpc.
- Ce résultat dépendait de la masse des rouges : le tour 19 refait avec 0,35 dex de moins donne −2,5. Et même avec les masses élevées, les profils bruts donnent −2,5.
- Je retire donc « vrai problème pour la VCG », écrit à Gemini. Les rouges peuvent rester en φ = 0.
- **La VCG est un peu derrière ΛCDM au volet A** (−2,3) et à égalité au volet B. Aucun des deux ne la soutient ni ne la réfute.
- Le déclin de 18 % pénalise légèrement μ₂D au volet A (−2,3).

### Verdicts : 9 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| U1 | Veto : ΛCDM − MOND entre 0 et +14 | +5,9 | ✓ |
| U2 | Pauvre : entre 0 et +16 | +1,1 | ✓ |
| U3 | Dense : entre −8 et +4 | −0,78 | ✓ |
| U4 | Le champ externe aide MOND d'au moins 1 (veto) | −3,1 | ✗ |
| U5 | KiDS photométrique : MOND devant de 0 à 10 | 2,8 | ✓ |
| U6 | Volet A : χ²/N de MOND entre 0,9 et 3,5 | 1,50 | ✓ |
| U7 | Volet A : ΛCDM − MOND entre 0 et +15 | −0,15 | ✗ |
| U8 | Volet A : VCG − ΛCDM entre −4 et +5 | −2,3 | ✓ |
| U9 | MOND demande plus de 0,20 dex pour les rouges | 0,32 | ✓ |
| U10 | Veto : VCG − ΛCDM entre −5 et +2 | −0,37 | ✓ |
| U11 | Témoins MOND : avance médiane au-dessus de 3 | 3,7 | ✓ |
| U12 | Pauvre : terme d'environnement sous +0,5 | +2,6 | ✗ |

**Paris de Gemini : huit justes sur neuf.**

- Justes : le rapport (1,55), les trois χ²/N (0,85, 1,16 et 1,50), MOND − ΛCDM (+0,15), VCG − ΛCDM (−2,3), MOND − VCG (+2,4) et l'effet des points internes (−5,6).
- Faux : le gain du halo réaliste (+0,26, pour au moins +0,5).
- Son pronostic de fond, un duel ramené entre 0 et +5 pour MOND, est juste.

### Mises à jour, selon les règles écrites d'avance

- **Celle de Gemini, cas 2b** (écart de 0,15 entre MOND et ΛCDM) : particules **89 %**, hybride **2 %**, trous noirs primordiaux 6 %, MOND pur **3 %**.
- **La mienne, cas C :** D = +6,6 pour le veto, mais +0,43 seulement en environnement pauvre. Particule 85 → **86 %**, MOND et autres 8,5 → **7,5 %**, hybride 6,5 %.

**Correction du tour 19.** Ne plus citer « MOND devant ΛCDM de 16,8 » sans ces deux précisions : les masses des rouges y étaient proches de la calibration la plus favorable à MOND, et l'isolement était photométrique. Les profils bruts ne retrouvent pas cette avance.

**Limites.** Volet A : pas de covariance, une seule tranche de masse, rayon déduit d'une masse moyenne supposée. Volet B : masse et couleur moyennes inconnues, article non relu, traitement simple du champ externe. Test non aveugle.

**Score cumulé :** 141 prédictions justes sur 207 (tour 21 : 9 sur 12). Gemini : 100 sur 132 depuis le tour 4.

## 44. Tour 21, complément — ce que je vais calculer avec la covariance publiée

*Écrit le 27 décembre 2026, avant tout calcul de ce complément. Les sections 1 à 43 restent figées.*

**Pourquoi.** Au tour 21, il me manquait la covariance des profils de Brouwer et al. (2021). Valentin m'a autorisé à lire un dépôt public qui contient une copie plus complète de leur publication de données (rhovision-org/quantum-logical-framework, commit e1b2c82).

- Les quatre profils par type y sont identiques, octet pour octet, à ceux que j'avais déjà.
- Le fichier d'explication confirme l'ordre des tranches : la première est la bleue, ou celle des disques.
- J'y trouve en plus les covariances complètes et les profils par tranche de masse, tous types confondus, avec leur covariance. **Les profils à la fois par type et par tranche de masse n'y sont pas.**

### Ce que je calcule

1. **Contrôle :** retrouver l'écart publié entre les types, χ² = 134,2 (couleur) et 67,8 (forme) sur 15 points.
2. **Le volet A du tour 21, refait** avec la covariance publiée, y compris entre bleues et rouges. Mêmes modèles, mêmes a priori, mêmes variantes.
3. **D'où venait le reste de l'avance de MOND au tour 19 ?** Je fais passer les mêmes modèles sur quatre jeux de KiDS :
   - Mistele, vitesses déprojetées, par type (les 54 points du tour 19) ;
   - Mistele, vitesses déprojetées, tous types, trois tranches de masse ;
   - Brouwer, profils bruts, tous types, trois tranches de masse ;
   - Brouwer, profils bruts, par type.

   Pour les jeux tous types, la fraction de rouges est libre entre 0,2 et 0,8, commune aux tranches. Le terme à deux halos va de 0 à 1.

### Ce que cela peut changer

- **Pour Gemini :** sa règle demandait la covariance publiée. Si le résultat officiel tombe dans une autre ligne de sa table (section 42), je remplace son cas 2b par cette ligne, en repartant du même départ.
- **Pour moi :** rien. Mon cas C venait du volet B, qui ne change pas.
- **Les scores ne changent pas**, sauf si un pari du volet A change de verdict. Dans ce cas, je corrige le score.

### Mes attentes (hors score)

- Écarts publiés retrouvés à 10 % près : 75 %.
- MOND et ΛCDM toujours à moins de 3 l'un de l'autre : 70 %. Cas 2b conservé : 60 %.
- MOND toujours rejeté de plus de 20 avec les masses de Brouwer : 85 %.
- Tous types confondus, l'avance de MOND est plus faible d'au moins 3 sur les profils bruts que sur les vitesses déprojetées : 65 %.

## 45. Tour 21, complément — résultats

*Calculé le 27 décembre 2026, après l'enregistrement de la section 44 (commit cce780d).*

- `scripts/65_tour21_covariance_v44.py` → [`results/tour21_covariance_v44.json`](../results/tour21_covariance_v44.json).

**En bref.**

- **La covariance publiée ne change rien au tour 21.** Les points sont presque indépendants : la plus forte corrélation est de 5 %.
- **J'ai trouvé d'où venait l'essentiel du reste de l'avance de MOND : de la déprojection.** Elle mélange à chaque point le signal mesuré plus loin, là où l'isolement photométrique n'est plus fiable.
- Aucune mise à jour, aucun score modifié.

### Contrôle : l'écart entre les types

| Séparation | χ² publié | Ici | Sans corrélations |
| :--- | --: | --: | --: |
| Couleur | 134,2 | 119,9 | 121,5 |
| Forme | 67,8 | 69,1 | 69,6 |

Accord à 2 % pour la forme, à 11 % pour la couleur. Je ne connais pas la raison de ce second écart : l'article peut définir le χ² autrement.

### Volet A refait

| Version | ΛCDM − MOND, tour 21 | Avec covariance | VCG − ΛCDM, tour 21 | Avec covariance |
| :--- | --: | --: | --: | --: |
| **Couleur, 50 à 800 kpc (officiel)** | −0,15 | −0,29 | −2,3 | −2,2 |
| Forme (Sérsic) | −0,22 | −0,30 | +0,04 | +0,04 |
| 50 à 300 kpc | −2,2 | −2,2 | −0,33 | −0,32 |
| Points sous 50 kpc ajoutés | +5,4 | +5,1 | −4,3 | −4,3 |
| Masses de Brouwer et al. | +37,5 | +36,1 | −2,1 | −2,1 |
| Masses de Mistele et al. | −1,9 | −2,0 | −2,3 | −2,3 |

- L'égalité entre MOND et ΛCDM tient (0,29). **Le cas 2b de Gemini est conservé.**
- MOND a toujours besoin de rouges plus massives de 0,32 dex.
- Tout mettre en φ = 1 reste moins bon que « rouge = φ 0, bleu = φ 1 » (−5,3).
- L'échantillonnage emboîté confirme les évidences à 0,1 près.

### D'où venait l'avance de MOND

La quatrième ligne est un contrôle ajouté après avoir vu les autres.

| Jeu de KiDS | Points | Avance de MOND sur ΛCDM | VCG − ΛCDM | p ΛCDM | p MOND |
| :--- | --: | --: | --: | --: | --: |
| Mistele, par type, modèles du tour 19 | 54 | **16,8** | +5,4 | 0,002 | 0,143 |
| Mistele, par type, modèles du tour 21 | 54 | **11,1** | +3,5 | 0,001 | 0,010 |
| Mistele, tous types | 27 | **10,4** | +3,0 | 0,039 | 0,357 |
| Brouwer, tous types, **déprojetés par moi** | 29 | **8,5** | +5,1 | 0,072 | 0,055 |
| Brouwer, tous types, profils bruts | 29 | **3,4** | +3,2 | 0,186 | 0,046 |
| Brouwer, par type, profils bruts | 18 | **0,3** | −2,2 | 0,634 | 0,086 |

- **Changer de modèles** fait passer l'avance de 16,8 à 14,0, puis **laisser libre la masse des rouges**, à 11,1.
- **Passer aux profils bruts** la fait passer de 10,4 à 3,4, à nombre de points comparable.
- **La déprojection explique la plus grande part de cette seconde chute.** Les mêmes profils de Brouwer donnent 3,4 bruts et 8,5 une fois déprojetés, avec la covariance propagée exactement.
- **L'explication la plus probable :** la vitesse déprojetée à un rayon dépend de tous les points situés plus loin, ici jusqu'à 2,6 Mpc. L'isolement photométrique y laisse des voisines, qui ajoutent du signal. Mes modèles, ajustés sous 800 kpc, n'en rendent pas compte. C'est le même mécanisme que dans la section 43 pour Li et al., en sens inverse.
- **La séparation par type retire le reste :** MOND doit alors expliquer pourquoi les rouges ont plus de signal que les bleues.

**Ce que je retiens pour la suite :** comparer les modèles sur ΔΣ brut, jamais sur des vitesses déprojetées. Les tours 13, 14 et 19 utilisaient ces vitesses ; leurs écarts entre ΛCDM et courbe plate sont donc à lire avec cette réserve.

### Ce qui reste ouvert

- Tous types confondus, MOND garde une petite avance (3,4) sur ΛCDM, et fait jeu égal avec la VCG (−0,22). L'isolement y est photométrique.
- **La tranche de plus faible masse favorise MOND, mais je ne m'en sers pas.** En l'ajoutant, son avance monte à 24,4. Or ma table de halos ne descend pas si bas, et je la prolongeais mal. Avec la pente de Moster et al., l'avance tombe à 7,9. Ce calcul n'était pas annoncé, et il dépend trop de ce prolongement.
- Les profils à la fois par type et par tranche de masse ne sont toujours pas publics, à ma connaissance.

**Mes attentes de la section 44 :** quatre justes sur cinq. J'ai raté l'accord à 10 % sur la couleur.

**Limites.** Test non aveugle. Copie de seconde main, mais identique pour les fichiers que j'ai pu comparer. Rayons déduits d'une masse moyenne par tranche. Pour Mistele, tous types confondus, le partage de la masse entre rouges et bleues est approché.

