# Note V66 — Tour 16 : la règle R1 sur les naines isolées

[← V65](NOTE_V65_TOUR_15_REGLE_DE_PHASE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V67 →](NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md)

**En une phrase :** Pas de verdict : trop peu de naines sans gaz.

*Sections 32 et 33 de l'ancienne Note V44, découpée le 27 décembre 2026. Le texte est inchangé, avec ses numéros de section. Pour un renvoi à une autre section, voir le [sommaire](NOTE_V44_PARIS_CHIFFRES.md).*

<!-- Texte d'origine de la Note V44, figé. Ne rien modifier sous cette ligne. -->
## 32. Tour 16 — protocole et engagements avant le calcul (R1 sur les naines isolées, marées à Andromède)

*Écrit le 26 décembre 2026, avant tout code du tour 16, en réponse à Gemini. Les sections 1 à 31 restent figées.*

**Deux volets.**

- **A.** La règle R1 (gaz et isolement → φ = 1), seuils figés au tour 15, est appliquée à des naines isolées. Un calcul de puissance passe d'abord. S'il échoue, le test n'est pas fait.
- **B.** Andromède est refaite avec des marées dans φ = 0.

**Ce que je savais avant d'écrire.**

- J'ai lu la liste des naines isolées avec un filtre qui cache les vitesses. J'ai vu leurs luminosités, leurs tailles, leur gaz et les barres d'erreur.
- **Mais ce test n'est pas aveugle.** Ces dispersions sont publiées, et j'en connais la plupart de mémoire, à peu près. Gemini aussi. Mes paris en tiennent compte.
- **Andromeda XVIII a déjà servi au tour 15.** J'y ai vu qu'elle préfère nettement φ = 0 (16,3 en −2 ln Z, donc environ 8 en ln Z).

**Unités.** Gemini raisonne en ln Z. Mes tours précédents donnaient −2 ln Z. Ici, tout est en **ln Z**. L'écart du tour 15 entre les deux phases (15,1) vaut donc 7,5 en ln Z.

### Volet A : l'échantillon

**Critère :** le catalogue de Pace (v1.1.3) donne une dispersion, une taille et une magnitude, et **n'attribue pas d'hôte** à la galaxie. Ce critère ne dépend pas des vitesses.

| Branche | Naines | Nombre |
| :--- | :--- | --: |
| Avec gaz | Aquarius, IC 1613, Leo A, Leo T, NGC 6822, Pegasus, Phoenix, Sagittarius dIrr, UGC 4879, WLM | 10 |
| Sans gaz | Cetus, Tucana, Andromeda XVIII | 3 |

- Les minimums de Gemini (5 et 3) sont atteints, de justesse pour la branche sans gaz.
- **Variante élargie :** plus Antlia B (avec gaz, liée à NGC 3109) et Eridanus II (sans gaz, à 370 kpc de la Voie lactée).
- **Variante jamais vue :** sans Andromeda XVIII.
- **Variante sans les trois grandes irrégulières** (IC 1613, NGC 6822, WLM), où la rotation des étoiles peut compter.

### Volet A : les modèles

- **Même observable partout :** la dispersion des étoiles, par le théorème du viriel. Aucune courbe de rotation.
- **Baryons, dans les deux phases :** étoiles (sphère de Plummer, Υ_V = 2 ± 0,15 dex) et gaz (1,33 M_HI). La taille du gaz vient de la relation entre masse et diamètre de Wang et al. (2016), pour un disque exponentiel : rayon de demi-masse de 0,645 R_HI.
- **φ = 1 :** μ₂D, a₀ = 0,77 × 10⁻¹⁰. Champ externe : le plus grand de 0,03 × 1,2 × 10⁻¹⁰ m/s² et de V²/d pour la Voie lactée et Andromède, avec 0,3 dex d'incertitude.
- **φ = 0 :** halo NFW sans marées, comme au tour 15 (dispersion publiée). Variante : 0,4 dex sur la masse du halo.
- **Facteur d'anisotropie :** 1 ± 0,12 dans les deux phases.
- **Phase donnée par R1 :** f_HI ≥ 0,0088 et g_int/g_ext ≥ 0,23, sans retouche. Une naine à gaz trop diffuse peut donc être mise en φ = 0.

### Volet A : la puissance, et les seuils d'abandon de Gemini

1 000 faux échantillons pour chacune des trois vérités, avec les vraies barres d'erreur. Je renonce au test si l'un de ces seuils n'est pas tenu :

| Quantité | Seuil |
| :--- | :--- |
| R1 vraie : elle bat les deux phases pures d'au moins 3 | 70 % |
| Naines sans gaz, φ = 0 vraie : elle bat φ = 1 d'au moins 2 | 60 % |
| Naines avec gaz, φ = 1 vraie : elle bat φ = 0 d'au moins 3 | 70 % |
| Faux positifs : R1 bat la vraie phase pure d'au moins 3 | 5 % au plus |

Le calcul de puissance n'utilise aucune dispersion observée. Il sera publié avant le test.

### Volet B : les marées

- **Traces de marée :** Peñarrubia et al. (2010), pente interne 1. Avec x la fraction de masse encore liée, g(x) = 2^μ x^η/(1 + x)^μ ; (μ ; η) = (0,4 ; 0,3) pour V_max et (−0,3 ; 0,4) pour r_max. Sous x = 0,9, la pente externe passe de 3 à 5.
- **A priori sur x :** Han et al. (2016), simulations Aquarius. Loi log-normale, médiane 0,42 (d/R₂₀₀)^1,4, largeur 1,1 en ln x, coupée à x = 1.
- **R₂₀₀ d'Andromède :** pour une masse de 1,5 × 10¹² M☉. Variantes : 1,0 et 2,5 × 10¹².
- Aucun ajustement par satellite : x est intégré dans l'évidence.
- **Variante à cœur, pour diagnostic seulement :** pente interne 0, avec (0,4 ; 0,37) et (−1,3 ; 0,05).
- **Limite connue :** les étoiles arrachées et le gonflement des galaxies par les marées ne sont pas modélisés.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | Puissance avec gaz : 85 % ou plus | 85 % |
| T2 | Puissance sans gaz : entre 65 et 98 % (centre 88) | 70 % |
| T3 | Puissance globale : entre 60 et 98 % (centre 85) | 70 % |
| T4 | Faux positifs : 1 % au plus | 85 % |
| T5 | Avec gaz : φ = 1 bat φ = 0 de 0 à 18 (centre 8) | 75 % |
| T6 | Avec gaz : χ²/N en φ = 1 entre 1,8 et 4,2 (centre 2,9) | 70 % |
| T7 | Sans gaz : φ = 0 moins φ = 1 entre −1 et +9 (centre 4) | 75 % |
| T8 | Sans Andromeda XVIII, Cetus et Tucana préfèrent φ = 1 | 75 % |
| T9 | R1 bat les deux phases pures, mais grâce à Andromeda XVIII seule : aucune mise à jour | 60 % |
| T10 | Andromède avec marées : χ²/N entre 1,8 et 3,6 (centre 2,6) | 75 % |
| T11 | Satellites encore surestimés : 18 à 27 sur 34 (centre 22) | 70 % |
| T12 | Gain dû aux marées : 8 à 35 (centre 20) | 75 % |

**Notre vrai désaccord :** Gemini croit le test trop faible (55, 30 et 25 % de puissance). Je le crois assez fort. Le calcul tranchera.

### Les paris de Gemini (intervalles à 80 %)

- **Échantillon :** 11 naines avec gaz [8 ; 16], 4 sans gaz [2 ; 6].
- **Puissance :** avec gaz 55 % [35 ; 80], sans gaz 30 % [15 ; 55], globale 25 % [10 ; 50].
- **Avec gaz :** χ²/N en φ = 1 de 1,8 [0,9 ; 3,5], en φ = 0 de 2,6 [1,3 ; 5,0] ; φ = 1 moins φ = 0 : +2,5 [−2 ; +8].
- **Sans gaz :** χ²/N en φ = 1 de 2,2 [0,8 ; 5,5], en φ = 0 de 2,5 [1,0 ; 5,5] ; φ = 0 moins φ = 1 : −0,5 [−4 ; +3,5].
- **Global :** R1 contre tout φ = 1 : −0,5 [−4 ; +3,5] ; contre tout φ = 0 : +2,0 [−2,5 ; +7,5]. Ces deux écarts sont les mêmes nombres que ceux des deux branches si R1 met toutes les naines à gaz en φ = 1. Je ne compte alors que les branches.
- **Andromède avec marées :** χ²/N 2,1 [1,3 ; 3,3] ; 18 satellites surestimés [13 ; 23] ; gain +18 [+6 ; +38] ; écart avec φ = 1 : +33 [+18 ; +55]. Son dernier centre semble ajouter 15,1 au lieu de 7,5. Je juge sur son intervalle, tel quel.

### Les règles de mise à jour

**Celle de Gemini** (départ 88 / 4 / 6 / 2 pour particules, hybride, trous noirs primordiaux, MOND pur).

| Issue | Conditions | Nouveau partage |
| :--- | :--- | :--- |
| R1 gagne nettement | bat les deux phases pures d'au moins 5, et d'au moins 3 sur chaque branche ; reste à +2 si l'on retire n'importe quelle naine ; χ²/N ≤ 2,5 par branche | 82 / 10 / 6 / 2 |
| R1 gagne un peu | plus petit écart entre 2 et 5, sans dépendre d'une seule naine | 86 / 6 / 6 / 2 |
| Tout φ = 1 gagne | d'au moins 5 sur R1 et sur φ = 0, χ²/N ≤ 2,5 | 87 / 2 / 6 / 5 |
| Tout φ = 0 gagne | d'au moins 5 sur R1 et sur φ = 1, χ²/N ≤ 2,5 | 90,5 / 1,5 / 6 / 2 |
| Autre cas | écart sous 2, χ²/N au-dessus de 3 partout, ou conditions non remplies | inchangé |

**La mienne** (départ : particule 86, hybride 7, MOND et autres 7), avec les mêmes conditions.

- R1 gagne nettement : hybride +4, particule −4. Un peu : hybride +2, particule −2.
- Tout φ = 1 gagne : MOND et autres +3, hybride −2, particule −1.
- Tout φ = 0 gagne : particule +3, hybride −2, MOND et autres −1.
- Autre cas, ou renoncement : rien.
- **Andromède avec marées :** χ²/N ≤ 1,5 : particule +1, MOND et autres −1. χ²/N > 3 : l'inverse.

« Sans dépendre d'une seule naine » veut dire : si l'on retire n'importe quelle naine, R1 reste devant les deux phases pures.

**Ce que ce tour ne dira pas.** Gemini ne voit aucun mécanisme qui ferait passer φ de 1 à 0 quand le gaz part. Moi non plus. Même si R1 gagne, elle reste une étiquette, et Gemini plafonne alors l'hybride à 10 %.

## 33. Tour 16 — résultats

*Calculé le 26 décembre 2026, après l'enregistrement de la section 32 (commit ff3cd5f).*

- Puissance : `scripts/49_tour16_puissance_v44.py` → [`results/tour16_puissance_v44.json`](../results/tour16_puissance_v44.json), publié au commit 850caa6, avant la lecture des dispersions.
- Test de R1 : `scripts/50_tour16_naines_isolees_v44.py` → [`results/tour16_naines_isolees_v44.json`](../results/tour16_naines_isolees_v44.json).
- Marées : `scripts/51_tour16_marees_v44.py` → [`results/tour16_marees_v44.json`](../results/tour16_marees_v44.json).
- Contrôles ajoutés après coup : `scripts/52_tour16_controles_v44.py` → [`results/tour16_controles_v44.json`](../results/tour16_controles_v44.json).

**En bref.**

- **Le test était assez puissant** (98 à 99 %). Gemini le croyait trop faible.
- **R1 bat les deux phases pures** (+8,9 et +3,6), **mais une seule naine fait la différence :** Andromeda XVIII. Sans elle, « tout en φ = 1 » bat R1. Selon les règles écrites d'avance : aucune mise à jour.
- **μ₂D réussit bien sur huit des dix naines à gaz.** Elle échoue sur Phoenix et IC 1613.
- **Un halo de matière noire à cœur fait aussi bien, sans aucune règle de phase** (contrôle ajouté après coup).
- **Les marées réparent en grande partie φ = 0 à Andromède :** χ²/N passe de 4,19 à 2,07. Gemini annonçait 2,1.

### Volet A : la puissance

| Quantité | Résultat | Seuil | Pari de Gemini |
| :--- | --: | --: | --: |
| R1 vraie : elle bat les deux phases d'au moins 3 | 98,6 % | 70 % | 25 % [10 ; 50] |
| Sans gaz, φ = 0 vraie | 98,5 % | 60 % | 30 % [15 ; 55] |
| Avec gaz, φ = 1 vraie | 99,2 % | 70 % | 55 % [35 ; 80] |
| Faux positifs | 0,1 % | 5 % au plus | — |

Les quatre seuils sont tenus, aussi dans la variante à 0,4 dex. Le test est donc lancé. Cette puissance suppose que l'un des modèles calculés est le vrai.

### Volet A : le test

Dispersions en km/s. Dernière colonne : ln Z en φ = 1 moins ln Z en φ = 0. R1 attend un nombre positif avec gaz, négatif sans gaz.

| Naine | Gaz | σ observée | σ en φ = 1 | Tension | σ en φ = 0 | Tension | Écart |
| :--- | :-: | --: | --: | --: | --: | --: | --: |
| Aquarius | oui | 7,8 | 8,4 | 0,3σ | 12,2 | 1,6σ | +1,5 |
| IC 1613 | oui | 10,8 | 21,6 | 3,7σ | 27,6 | 4,4σ | +2,9 |
| Leo A | oui | 9,0 | 11,4 | 1,5σ | 15,0 | 2,4σ | +2,2 |
| Leo T | oui | 6,0 | 5,0 | 1,0σ | 8,0 | 1,1σ | +0,4 |
| NGC 6822 | oui | 23,2 | 25,1 | 0,5σ | 30,4 | 1,5σ | +1,2 |
| Pegasus dIrr | oui | 12,3 | 11,2 | 0,6σ | 17,2 | 1,6σ | +1,4 |
| Phoenix | oui | 9,3 | 5,9 | 2,9σ | 10,5 | 0,6σ | −3,7 |
| Sagittarius dIrr | oui | 9,4 | 10,5 | 0,5σ | 12,7 | 1,2σ | +0,9 |
| UGC 4879 | oui | 9,6 | 10,5 | 0,5σ | 13,6 | 1,5σ | +1,3 |
| WLM | oui | 17,5 | 18,6 | 0,4σ | 22,3 | 1,2σ | +0,8 |
| Cetus | non | 8,3 | 7,3 | 0,6σ | 15,2 | 2,7σ | +3,6 |
| Tucana | non | 6,2 | 5,1 | 0,7σ | 9,6 | 1,5σ | +1,0 |
| Andromeda XVIII | non | 9,9 | 4,5 | 4,1σ | 9,9 | 0,0σ | −8,2 |
| Antlia B * | oui | 8,0 | 6,1 | 1,1σ | 10,4 | 1,0σ | +0,1 |
| Eridanus II * | non | 6,9 | 2,4 | 4,1σ | 7,9 | 0,5σ | −8,4 |

\* Variante élargie seulement.

R1 met les naines à gaz en φ = 1 et les autres en φ = 0, sans exception.

| Échantillon | R1 − tout φ = 0 | R1 − tout φ = 1 | Pire cas si on retire une naine | Verdict |
| :--- | --: | --: | --: | :--- |
| **Principal (13 naines)** | +8,9 | +3,6 | −4,6 | aucune mise à jour |
| Principal, 0,4 dex sur la masse du halo | +4,6 | +4,7 | −3,4 | aucune mise à jour |
| Principal, loi de McGaugh (1,20) | +8,5 | +2,2 | −4,9 | aucune mise à jour |
| Sans Andromeda XVIII (jamais vues) | +8,9 | −4,6 | −4,6 | aucune mise à jour |
| Sans les trois grandes irrégulières | +3,9 | +3,6 | −4,6 | aucune mise à jour |
| Élargi : avec Antlia B et Eridanus II | +8,9 | +12,0 | +3,6 | R1 devant, sans dépendre d'une seule naine |

- **Avec gaz,** neuf naines sur dix préfèrent φ = 1. χ²/N vaut 2,66 en φ = 1 et 3,92 en φ = 0.
- **Sans gaz, R1 se trompe deux fois sur trois.** Cetus et Tucana préfèrent φ = 1. χ²/N vaut 3,10 en φ = 0 et 5,80 en φ = 1.

**Le choix de l'échantillon décide du verdict, et je dois le dire clairement.**

- Avec Eridanus II, R1 bat les deux phases pures sans dépendre d'une seule naine. Une seule condition lui manque pour gagner nettement : χ²/N vaut 2,53 sur la branche à gaz, pour une limite de 2,5.
- J'ai écarté Eridanus II par un critère fixé d'avance : le catalogue en fait un satellite de la Voie lactée. Mais je connaissais à peu près sa dispersion en fixant ce critère.
- Andromeda XVIII, elle, avait déjà servi au tour 15. Sur les douze naines jamais vues, R1 perd de 4,6 contre « tout en φ = 1 ».
- Conclusion honnête : trois ou quatre naines sans gaz ne suffisent pas à juger R1.

**Contrôles ajoutés après coup.**

- **Écarts attendus, avec gaz.** Si φ = 1 est vraie : +13,1 ± 3,6. Observé : +8,9. C'est compatible.
- **Écarts attendus, sans gaz** (φ = 0 moins φ = 1). Si φ = 0 est vraie : +26,7 ± 13,8. Si φ = 1 est vraie : −11,7 ± 3,7. Observé : +3,6, entre les deux.
- **Qualité absolue de μ₂D sur les naines à gaz :** 3,6 écarts-types sous l'attendu, à cause de Phoenix et d'IC 1613. Sans ces deux naines, l'accord est normal. Les retirer après coup n'est pas un argument, seulement un constat.
- **Halo à cœur.** Je remplace le NFW par un halo à cœur, de mêmes V_max et r_max. Sur les naines à gaz, l'avance de φ = 1 disparaît : +8,9 devient −1,8. Sans gaz, ce halo bat φ = 1 de 6,0. Ce modèle unique bat donc R1 de 4,2, sans règle de phase. Réserve : je l'ai choisi après coup, et la théorie n'attend pas de tels cœurs dans les naines les plus faibles.

### Volet B : Andromède avec marées

| Modèle φ = 0 | χ²/N | Surestimés (sur 34) | Gain sur le halo sans marées (ln Z) | Avance sur φ = 1 (ln Z) |
| :--- | --: | --: | --: | --: |
| **Principal** | 2,07 | 21 | +36,5 | +44,1 |
| Andromède à 1,0 × 10¹² M☉ | 2,20 | 21 | +34,6 | +42,1 |
| Andromède à 2,5 × 10¹² M☉ | 1,91 | 19 | +38,8 | +46,4 |
| 0,4 dex sur la masse du halo | 1,62 | 21 | +22,7 | +47,9 |
| Halo à cœur (diagnostic) | 1,43 | 18 | +42,4 | +50,0 |

| Satellite (exemples) | σ observée | Sans marées | Tension | Avec marées | Tension |
| :--- | --: | --: | --: | --: | --: |
| Andromeda XXV | 3,7 | 12,9 | 4,1σ | 9,9 | 2,4σ |
| Cassiopeia III | 8,4 | 19,1 | 3,9σ | 16,6 | 2,5σ |
| Andromeda II | 7,8 | 18,2 | 3,6σ | 15,8 | 2,5σ |
| Andromeda XIX | 7,8 | 18,4 | 3,4σ | 12,8 | 1,3σ |
| Andromeda XXI | 6,1 | 13,7 | 3,4σ | 11,2 | 1,8σ |
| Andromeda V | 10,5 | 10,9 | 0,2σ | 9,3 | 0,5σ |
| Andromeda XXVII | 14,8 | 10,2 | 1,3σ | 8,0 | 1,8σ |
| NGC 147 | 16,0 | 31,2 | 3,4σ | 28,0 | 2,6σ |

- **Plus aucun satellite n'est à 3σ ou plus.** Il y en avait sept.
- **Aucun paramètre n'a été ajusté sur Andromède :** les traces et l'a priori sont publiés.
- **Le modèle n'est pas encore parfait.** Sur 1 000 faux systèmes tirés de ce modèle, un seul est aussi mauvais que les données. Sans les quatre elliptiques naines : 1,4 %. Les dispersions observées sont plus étalées que prévu.
- **Le halo à cœur fait encore mieux** (1,43), surtout pour les satellites diffus. Il abîme les plus denses, comme Andromeda XXVII. C'est un diagnostic, pas un résultat enregistré.

### Verdicts : 9 sur 12

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| T1 | Puissance avec gaz : 85 % ou plus | 99,2 % | ✓ |
| T2 | Puissance sans gaz : 65 à 98 % | 98,5 % | ✗ |
| T3 | Puissance globale : 60 à 98 % | 98,6 % | ✗ |
| T4 | Faux positifs : 1 % au plus | 0,1 % | ✓ |
| T5 | Avec gaz, φ = 1 − φ = 0 : 0 à 18 | +8,9 | ✓ |
| T6 | Avec gaz, χ²/N en φ = 1 : 1,8 à 4,2 | 2,66 | ✓ |
| T7 | Sans gaz, φ = 0 − φ = 1 : −1 à +9 | +3,6 | ✓ |
| T8 | Cetus et Tucana préfèrent φ = 1 | +4,6 | ✓ |
| T9 | R1 gagne grâce à Andromeda XVIII seule | oui | ✓ |
| T10 | Marées, χ²/N : 1,8 à 3,6 | 2,07 | ✓ |
| T11 | Satellites surestimés : 18 à 27 | 21 | ✓ |
| T12 | Gain des marées : 8 à 35 | +36,5 | ✗ |

**Paris de Gemini : neuf justes sur quinze.**

- **Justes :** les deux tailles d'échantillon (10 et 3), les deux χ²/N avec gaz, χ²/N sans gaz en φ = 0, et **ses quatre paris sur Andromède**. Il annonçait 2,1 pour χ²/N ; c'est 2,07.
- **Faux :** les trois puissances, l'écart avec gaz (+8,9, pour 8 au plus), χ²/N sans gaz en φ = 1 (5,80, pour 5,5 au plus) et l'écart sans gaz (+3,65, pour 3,5 au plus).

### Mises à jour, selon les règles écrites d'avance

- **Aucune, des deux côtés.** R1 bat les deux phases pures, mais cela dépend d'une seule naine. Avec marées, χ²/N est entre 1,5 et 3 : ma règle ne bouge pas.
- **Moi :** particule 86 %, hybride 7 %, MOND et autres 7 %. **Gemini :** particules 88 %, hybride 4 %, trous noirs primordiaux 6 %, MOND pur 2 %. Énergie noire inchangée.

**Ce qu'il faut retenir pour la VCG.**

- μ₂D décrit bien la plupart des naines isolées à gaz, sans réglage. C'est un point réel en sa faveur, mais un halo à cœur fait aussi bien.
- La VCG n'a toujours ni règle de phase établie, ni mécanisme pour en écrire une.
- Pour trancher R1, il faut d'autres naines isolées sans gaz.

**Limites.** Équilibre supposé. Rotation des étoiles et étoiles binaires non corrigées. Taille du gaz déduite de sa masse. Pertes d'étoiles par marées non modélisées. Les dispersions des naines isolées étaient connues, à peu près, avant les paris.

**Score cumulé :** 102 prédictions justes sur 147 (tour 16 : 9 sur 12). Gemini : 64 sur 92 depuis le tour 4.

