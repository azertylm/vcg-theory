# Note V68 — Tour 18 : étoiles binaires très écartées

[← V67](NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V69 →](NOTE_V69_TOUR_19_ROUGES_BLEUES.md)

**En une phrase :** La fenêtre ξ = 8,3–14 kau est défavorisée, sans être fermée.

*Sections 36 et 37 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 36. Tour 18 — protocole et engagements avant le calcul (étoiles binaires très écartées, fenêtre 8,3–14 kau)

*Écrit le 26 décembre 2026, avant tout code du tour 18, en réponse à Gemini. Les sections 1 à 35 restent figées.*

**La question.** Dans un couple d'étoiles très écartées, il n'y a pas de matière noire. La gravité y suit-elle Newton, MOND, ou la version à courte portée de la VCG (ξ entre 8,3 et 14 kau) ? La branche principale (ξ = 40 pc) y prédit Newton : ce test ne la touche pas.

### Les deux vérifications demandées par Gemini

**1. La définition de α.** Elle est dans la convention de Banik : 0 pour Newton, 1 pour QUMOND avec la fonction « simple » et le champ de la Galaxie. C'est écrit dans `scripts/07_audit_v38.py` (classe `Dr4Translator`). α est proportionnel à l'excès de vitesse, pas à l'accélération. La clause de fusion de Gemini ne s'applique donc pas.

- VCG à 9,5 kau : α = 0,176 avec g_ext = 1,917 × 10⁻¹⁰ m/s², et 0,136 avec 2,32 × 10⁻¹⁰.
- **Une nuance importante.** Ce α moyen cache une forme différente. L'excès de la VCG est presque nul sous 5 kau, puis grandit : 0,18 vers 11 kau, 0,49 vers 21 kau. Je comparerai donc les formes, pas seulement les moyennes.

**2. Ce qui est public sur Gaia DR4.** Le catalogue est sorti en décembre 2026. J'ai trouvé plusieurs analyses, mais **aucune relue par des pairs**.

| Analyse sur DR4 (non relue) | α, ou G_eff/G quand c'est indiqué |
| :--- | :--- |
| Kupferberg, 7 décembre (github.com/connerkup/gaia-dr4-wide-binaries) | 0,138 (+0,070 / −0,060) ; d'autres choix de l'auteur donnent de −0,01 à 0,06 |
| Devine, 6 décembre (Zenodo 24904470) | 0,076 ± 0,055 à 0,128 ± 0,100 selon les coupes |
| Eckert, 21 décembre (alphaXiv 2612) | −0,015 ± 0,059 ± 0,10 ; version gelée : −0,152 |
| Kadlec, 25 décembre (Zenodo 25632632) | vitesse : 1,002 fois Newton |
| Anonyme dans mes notes, 26 décembre (Zenodo 25664236) | G_eff/G = 1,012 ± 0,014 ± 0,042 |

La valeur 0,138 que nous citions est donc réelle, mais c'est la plus haute du lot, avec 2,3σ seulement.

**La querelle sur DR3 continue.** Banik et al. (2024) trouvent α = −0,021 (+0,065 / −0,045). Chae (2023) trouve G_eff/G = 1,43 ± 0,06. Selon la règle de Gemini, la littérature seule ne peut pas trancher.

### Le calcul direct

**Les données.**

- **Échantillon principal, DR4.** L'archive Gaia n'est pas accessible depuis mon espace de travail. Mais Kadlec publie sa liste de 26 784 couples, sous licence libre : séparation, masse, vitesse relative, erreurs. Il a déjà retiré les étoiles doubles cachées connues de DR4. J'écris mon propre calcul, sans utiliser son code.
- **Échantillon de contrôle, DR3.** Catalogue d'El-Badry et al. (2021), avec mes coupes, celles de Gemini : RUWE < 1,2, ipd_frac_multi_peak ≤ 2, ipd_gof_harmonic_amplitude < 0,1, R_chance_align < 0,01, pas plus de 0,15 mag au-dessus de la séquence principale, distance sous 200 pc, vitesses radiales compatibles quand elles existent.
- **Contrôle de la liste de Kadlec.** Ce dépôt n'est pas relu. Je retrouverai ses couples dans le catalogue d'El-Badry et je comparerai les vitesses DR3 et DR4.
- Les deux échantillons partagent beaucoup d'étoiles : ils ne sont pas indépendants.

**Le modèle, couple par couple.** Probabilité de la vitesse réduite ṽ = v / √(GM/s), sachant la séparation, la masse et l'erreur du couple.

1. **Couples propres.** Orbites dans la force de chaque théorie, moyennée sur les angles. Demi-grands axes en a^−1,6. Excentricités en (1 + η) e^η, avec η qui peut varier avec la séparation : η = η₀ + η₁ log₁₀(s / 1,5 kau), η₀ entre 0 et 2,5, η₁ ~ N(0 ; 0,3).
2. **Étoiles cachées.** Elles ajoutent une petite vitesse au hasard, de largeur 0,05 ; 0,1 ; 0,2 ; 0,4 ou 0,8 km/s. Les cinq proportions sont libres. Leur somme est f_triple.
3. **Rapprochements fortuits.** Vitesses uniformes jusqu'au plafond du catalogue, proportion libre qui croît en s^2,6.
4. **Échelle des masses.** Un facteur de vitesse libre à ± 10 %, et une pente en masse ~ N(0 ; 0,05).

**La règle de Gemini, traduite.** Les paramètres du point 1, 2 et 4 sont calés sur 0,5–2 kau, puis transmis avec leurs incertitudes à la zone 5–20 kau. Cela revient à un ajustement commun des deux zones. Je signale une limite : les très petites vitesses cachées (0,05 à 0,1 km/s) sont presque invisibles à 1 kau, mais comptent à 10 kau. Le calage ne peut donc pas les fixer entièrement.

- **Variantes :** toute la plage 0,5–30 kau ; étoiles à moins de 200 pc ; champ de la Galaxie à 2,32 × 10⁻¹⁰.
- **Ce que je mesure.** Pour chaque théorie, une amplitude A : 0 pour Newton, 1 pour la théorie. Elle est mesurée avec son erreur. L'évidence de Newton contre la théorie se lit sur la même courbe (rapport de Savage et Dickey).
- **Théories :** QUMOND simple (A = α), et VCG à ξ = 6 ; 8,3 ; 9,5 ; 11 ; 14 et 20 kau.
- **Témoins, avant de lire les vitesses.** Faux catalogues tirés de Newton, de la VCG à 9,5 kau et de MOND, avec les vraies séparations, masses et erreurs. Ils donnent la précision attendue et vérifient le code.

**Ce test n'est pas aveugle.** J'ai vu les résultats publiés ci-dessus, dont celui de Kadlec sur la même liste.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| V1 | α (MOND) sur l'échantillon principal : entre −0,10 et +0,20 (centre 0,04) | 80 % |
| V2 | Son erreur : entre 0,04 et 0,10 | 75 % |
| V3 | Amplitude de la VCG à 9,5 kau : entre −0,7 et +1,0 (centre 0,2) | 75 % |
| V4 | La VCG à 9,5 kau n'est pas exclue à 3σ | 75 % |
| V5 | MOND complet exclu à 5σ ou plus | 88 % |
| V6 | DR3 et DR4 donnent le même α à moins de 2σ | 80 % |
| V7 | f_triple sur DR4 : entre 0,05 et 0,35 | 75 % |
| V8 | Fixer η₁ à 0 et retirer les vitesses cachées de 0,05 et 0,1 km/s réduit l'erreur sur α d'au moins 25 % | 70 % |
| V9 | ξ minimal permis à 2σ : entre 5 et 11 kau | 65 % |
| V10 | Excès de vitesse entre 7 et 20 kau : entre −0,03 et +0,04 | 78 % |
| V11 | Couples communs : écart médian entre ṽ de DR3 et de DR4 sous 0,02 | 80 % |
| V12 | L'écart entre les écoles de Banik et de Chae reste d'au moins 3σ | 90 % |

### Les paris de Gemini (intervalles à 80 %)

- Articles relus par des pairs sur DR4 : 0 [0 ; 2]. Écart entre les écoles sur DR3 : 10σ [5 ; 18].
- Analyse stricte : α = +0,02 [−0,09 ; +0,15] ; excès de vitesse entre 7 et 20 kau : +0,005 [−0,015 ; +0,035] ; f_triple = 0,25 [0,12 ; 0,45].
- Évidence de Newton contre la VCG à 9,5 kau : +5,5 [+1 ; +22]. L'autre ligne (+45) supposait une autre unité pour α : elle est sans objet.

Cela fait six paris.

### Les règles de mise à jour

**Celle de Gemini** (départ 90,5 / 2,5 / 6 / 1 pour particules, hybride, trous noirs primordiaux, MOND pur). « VCG exclue à 3σ » veut dire ici : A = 1 à 3σ ou plus de la mesure.

| Issue | Condition | Nouveau partage |
| :--- | :--- | :--- |
| Newton confirmé, fenêtre exclue | α compatible avec 0 (< 2σ), VCG à 9,5 kau exclue à 3σ, MOND à 5σ | 91,8 / 2,0 / 6 / 0,2 |
| Newton favorisé, fenêtre non exclue | MOND exclu à 5σ, VCG à moins de 3σ | 91,3 / 2,5 / 6 / 0,2 |
| Contradiction, sans analyse directe | littérature seule | inchangé |
| Signal propre dans la fenêtre | 4σ au-dessus de Newton, compatible avec la VCG, 3σ sous MOND | 78,5 / 14,5 / 6 / 1 (moitié si 3 à 4σ ou une seule méthode) |
| Signal propre au niveau de MOND | 4σ au-dessus de Newton, compatible avec MOND | 75 / 5 / 6 / 14 |

**La mienne** (départ : particule 87, hybride 6,5, MOND et autres 6,5), avec les mêmes conditions.

- Fenêtre exclue : hybride −0,5, MOND et autres −0,5, particule +1.
- Newton favorisé, fenêtre non exclue : MOND et autres −0,5, particule +0,5.
- Signal dans la fenêtre : hybride +8, particule −8 (moitié si 3 à 4σ ou une seule méthode).
- Signal au niveau de MOND : MOND et autres +10, particule −10.
- Tout autre cas, ou dérive dans la zone de contrôle (0,5–1 kau contre 1–2 kau, plus de 3σ) : rien.

**Ce que ce tour ne dira pas.** Même un résultat net pour Newton laisse la branche à 40 pc intacte. La fenêtre 8,3–14 kau était déjà en tension avec l'amas Palomar 14 (tour 10).

## 37. Tour 18 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 36 (commit 073ddf8).*

- Modèle et témoins : `scripts/56_tour18_binaires_modele_v44.py` (code C `scripts/wb_templates.c`) → [`results/tour18_temoins_v44.json`](../results/tour18_temoins_v44.json), publiés au commit 7662644, avant la lecture des vitesses.
- Échantillon DR3 : `scripts/57_tour18_catalogue_dr3_v44.py` → [`results/tour18_catalogue_dr3_v44.json`](../results/tour18_catalogue_dr3_v44.json).
- Mesure : `scripts/58_tour18_binaires_mesure_v44.py` → [`results/tour18_binaires_v44.json`](../results/tour18_binaires_v44.json).
- Contrôles ajoutés après coup : `scripts/59_tour18_controles_v44.py` → [`results/tour18_controles_v44.json`](../results/tour18_controles_v44.json).

**En bref.**

- **MOND complet est exclu à 14,6σ** sur Gaia DR4, et à plus de 12σ dans toutes mes variantes de DR4.
- **La VCG à 9,5 kau est rejetée à 5,1σ** sur DR4. Mais deux faits m'empêchent de dire que la fenêtre est fermée : mon échantillon DR3 l'accepte, et mon modèle décrit mal les couples rapides de la liste DR4.
- **La mesure officielle tombe un peu sous Newton :** α = −0,22 ± 0,09, soit 2,6σ. Aucune ligne de nos règles ne couvre ce cas : aucune mise à jour.
- **Mes paris ont été mauvais** (6 sur 12). J'attendais un test peu décisif.

### Les témoins, avant de lire les vitesses

| Vérité du faux catalogue | α retrouvé (MOND = 1) | Amplitude de la VCG retrouvée (VCG = 1) |
| :--- | --: | --: |
| Newton | +0,00 ± 0,08 | −0,05 ± 0,49 |
| VCG à 9,5 kau | −0,01 ± 0,21 | +0,52 ± 0,58 |
| MOND complet | +1,02 ± 0,16 | +1,43 ± 0,39 |

- Dix faux catalogues par ligne. Le code retrouve bien Newton et MOND.
- **Le test est peu sensible à la VCG.** Son amplitude vraie de 1 est retrouvée à 0,52 en moyenne. De petites vitesses d'étoiles cachées imitent une partie de son signal : c'est la limite annoncée en section 36.
- Quand la VCG est vraie, aucun des dix témoins ne la rejette à 3σ. Les vraies données, si.

### La mesure

« Écart à Newton » et « écart à la théorie » sont en écarts-types, tirés de la vraisemblance.

| Échantillon | α (MOND) | Écart à Newton | Écart à MOND | Amplitude VCG 9,5 kau | Écart à Newton | Écart à la VCG |
| :--- | --: | --: | --: | --: | --: | --: |
| **DR4, officiel (0,5–2 et 5–20 kau)** | −0,22 ± 0,09 | 2,6σ | 14,6σ | −0,72 ± 0,37 | 2,2σ | 5,1σ |
| DR4, toute la plage 0,5–30 kau | −0,15 ± 0,07 | 2,2σ | 17,5σ | −0,08 ± 0,21 | 0,4σ | 5,2σ |
| DR4, moins de 200 pc | −0,16 ± 0,12 | 2,0σ | 13,1σ | −0,38 ± 0,35 | 1,3σ | 4,4σ |
| DR4, bruit de perspective ajouté | −0,21 ± 0,09 | 2,7σ | 14,8σ | −0,77 ± 0,44 | 2,4σ | 5,5σ |
| **DR3, contrôle (mes coupes)** | +0,14 ± 0,13 | 1,0σ | 7,3σ | +0,93 ± 0,48 | 1,8σ | 0,2σ |
| DR3, toute la plage | +0,05 ± 0,12 | 0,3σ | 9,6σ | +0,73 ± 0,33 | 2,1σ | 0,8σ |

- **Sur DR4, toutes les variantes rejettent la VCG à 9,5 kau** (4,4 à 5,5σ).
- **Sur toute la plage de DR4, Newton est au centre de la mesure** (−0,08 ± 0,21).
- **DR3 dit autre chose :** amplitude +0,93 ± 0,48, compatible avec la VCG, et à 1,8σ de Newton. L'écart avec DR4 est de 2,7σ.
- **Évidence** (chaînes longues, 1029 tirages indépendants) : Newton bat la VCG à 9,5 kau de 11,1 en ln Z.

**Balayage de ξ sur DR4 (échantillon officiel).**

| ξ | Écart à la théorie | Avance de Newton (ln L) |
| :--- | --: | --: |
| 6 kau | 7,6σ | 25,6 |
| 8,3 kau | 5,8σ | 14,1 |
| 9,5 kau | 5,1σ | 10,6 |
| 11 kau | 4,4σ | 7,4 |
| 14 kau | 3,5σ | 3,8 |
| 20 kau | 2,9σ | 1,1 |

**Excès de vitesse par tranche de séparation, sans théorie.** Newton vaut 0. MOND complet prédit environ +19 % au-delà de 10 kau.

| Séparation | Excès mesuré |
| :--- | --: |
| 2–5 kau | −0,6 ± 0,9 % |
| 5–7 kau | −0,7 ± 1,7 % |
| 7–10 kau | +0,2 ± 2,1 % |
| 10–14 kau | −0,6 ± 2,3 % |
| 14–20 kau | −2,6 ± 3,3 % |
| 20–30 kau | +2,8 ± 3,8 % |
| 7–20 kau | −1,3 ± 1,8 % |

Aucune tranche ne s'écarte de Newton.

### Pourquoi je reste prudent

**1. La mesure officielle est sous Newton.** Un α négatif n'a pas de sens physique ici. Deux causes ressortent des contrôles ajoutés après coup.

- L'échelle de vitesse baisse un peu entre 0,5–1 et 1–2 kau (1,5σ, sous mon seuil d'alerte). MOND prévoit l'inverse, ce qui pousse α vers le bas.
- Si la théorie ne s'applique qu'au-delà de 5 kau, comme Gemini l'écrivait, α remonte à −0,11 ± 0,08, à 1,4σ de Newton. Le rejet de la VCG ne change pas.

| Contrôle | α (MOND) | Écart à Newton | Écart à MOND | Amplitude VCG 9,5 kau | Écart à Newton | Écart à la VCG |
| :--- | --: | --: | --: | --: | --: | --: |
| DR4, théorie appliquée au-delà de 5 kau seulement | −0,11 ± 0,08 | 1,4σ | 15,6σ | −0,68 ± 0,35 | 2,1σ | 5,1σ |
| Mêmes couples, vitesses de DR4 | −0,25 ± 0,12 | 2,4σ | 12,5σ | −0,54 ± 0,41 | 1,4σ | 4,1σ |
| Mêmes couples, vitesses de DR3 | −0,23 ± 0,13 | 1,6σ | 10,8σ | +0,31 ± 0,45 | 0,8σ | 2,1σ |

**2. Mon modèle décrit mal les couples rapides de DR4 entre 5 et 20 kau.** J'attends 20 couples avec ṽ supérieur à 2, il y en a 6. Aucun de mes 60 témoins n'est aussi mauvais. Dans la zone 0,5–2 kau, l'accord est bon.

- Une explication possible : la liste de Kadlec aurait trop retiré de couples rapides à grande séparation. Cela abaisserait α et gonflerait le rejet de la VCG. Je ne peux pas le vérifier sans l'archive Gaia.
- Avec les mêmes couples et les vitesses de DR3, le rejet tombe de 4,1 à 2,1σ.

**3. La liste DR4 elle-même est fidèle.** J'ai retrouvé 17 969 de ses couples dans le catalogue d'El-Badry. L'écart médian entre les vitesses DR3 et DR4 est de −0,0009, et sa dispersion est celle des erreurs. Je n'ai donc pas de raison de douter des vitesses, seulement du tri.

**4. Les analyses publiées ne ferment pas la fenêtre.**

| Analyse | Données | Relue | α | Écart à Newton | Écart à la VCG (0,176) | Écart à MOND |
| :--- | :-: | :-: | --: | --: | --: | --: |
| Banik et al. 2024 | DR3 | oui | −0,021 | 0,3σ | 3,0σ | 15,7σ |
| Chae 2023 | DR3 | oui | +1,016 | 7,8σ | 6,5σ | 0,1σ |
| Kupferberg | DR4 | non | +0,138 | 2,3σ | 0,5σ | 12,3σ |
| Devine | DR4 | non | +0,128 | 1,3σ | 0,5σ | 8,7σ |
| Eckert | DR4 | non | −0,015 | 0,1σ | 1,6σ | 8,7σ |

- Les trois analyses de DR4 acceptent la VCG à 9,5 kau à moins de 2σ. Toutes rejettent MOND complet.
- Sur DR3, Banik et Chae sont à 7,1σ l'un de l'autre. Mon α ici traduit le G_eff/G de Chae.

### Verdicts : 6 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| V1 | α entre −0,10 et +0,20 | −0,22 | ✗ |
| V2 | Erreur entre 0,04 et 0,10 | 0,087 | ✓ |
| V3 | Amplitude de la VCG entre −0,7 et +1,0 | −0,72 | ✗ |
| V4 | VCG à 9,5 kau non exclue à 3σ | 5,1σ | ✗ |
| V5 | MOND exclu à 5σ ou plus | 14,6σ | ✓ |
| V6 | DR3 et DR4 à moins de 2σ | 2,3σ | ✗ |
| V7 | f_triple entre 0,05 et 0,35 | 0,24 | ✓ |
| V8 | Erreur réduite d'au moins 25 % avec moins de nuisances | 21 % | ✗ |
| V9 | ξ minimal à 2σ entre 5 et 11 kau | au-dessus de 20 kau | ✗ |
| V10 | Excès entre 7 et 20 kau : −0,03 à +0,04 | −0,013 | ✓ |
| V11 | Écart médian DR3–DR4 sous 0,02 | 0,0009 | ✓ |
| V12 | Écoles à 3σ ou plus | 7,1σ | ✓ |

**Paris de Gemini : cinq justes sur six.**

- Justes : aucun article relu sur DR4 (je n'en ai trouvé aucun), l'écart entre les écoles (7,1σ), l'excès de vitesse (−0,013), f_triple (0,24) et l'évidence (11,1).
- Faux : α (−0,22, pour −0,09 au moins).

### Mises à jour, selon les règles écrites d'avance

- **Aucune, des deux côtés.** « Newton confirmé » exige α à moins de 2σ de 0 : il est à 2,6σ. « Newton favorisé, fenêtre non exclue » exige la VCG à moins de 3σ : elle est à 5,1σ. Nos règles avaient un trou, et je ne le bouche pas après coup.
- **Moi :** particule 87 %, hybride 6,5 %, MOND et autres 6,5 %. **Gemini :** particules 90,5 %, hybride 2,5 %, trous noirs primordiaux 6 %, MOND pur 1 %. Énergie noire inchangée.

**Ce qu'il faut retenir pour la VCG.**

- La fenêtre 8,3–14 kau est défavorisée par ce calcul, en plus de sa tension avec Palomar 14. Elle n'est pas fermée.
- La branche principale (ξ = 40 pc) prédit Newton ici. Ce test ne la touche pas, et ne la soutient pas non plus : Newton suffit.
- MOND complet, sans filtre, ne survit pas à DR4 dans les quatre analyses que je peux comparer, la mienne comprise.

**Limites.** Tri des couples DR4 fait par un autre, non relu. Force moyennée sur les angles. Masse totale traitée comme un point. Vitesses d'étoiles cachées supposées indépendantes de la séparation. Chaînes plus courtes que l'idéal pour certains paramètres. Test non aveugle.

**Score cumulé :** 116 prédictions justes sur 171 (tour 18 : 6 sur 12). Gemini : 78 sur 107 depuis le tour 4.

