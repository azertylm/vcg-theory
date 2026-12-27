# Note V79 — Tour 29 : deux galaxies, ou une seule deux fois plus lourde ?

[← V78](NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V80 →](NOTE_V80_TOUR_30_REGLE_K141_NAINES.md)

**En une phrase :** Une paire pèse comme une galaxie double dans MOND, mais ΛCDM peut dire presque pareil ; il faut trois mesures à la fois, et elles donneraient 2,9σ avec Rubin au mieux.

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 27 décembre 2026, avant tout code du tour 29, avec les règles et les paris de Gemini.*

**La question.** Une paire de spirales pèse-t-elle autant qu'une seule spirale deux fois plus lourde ? Dans MOND, oui : de loin, seule compte la masse totale de matière ordinaire. Avec des particules, non : la galaxie lourde vit dans un halo beaucoup plus que deux fois plus massif.

**Ce que ce tour est.** Une étude de faisabilité, sans donnée nouvelle. **Aucun partage ne change.**

### Ce que je savais avant d'écrire

- **Les rapports eux-mêmes sont connus** (contrôle après coup du tour 28), à 300 kpc et sans fausses paires : MOND 0,99 ; VCG 0,97 (0,75 à 500 kpc) ; ΛCDM 0,64 avec un halo commun, donc 0,70 avec deux halos superposés. Les paris 1 à 3 de Gemini sont de vraies prédictions pour lui sur la VCG seulement : je lui avais donné les deux autres.
- **Le nombre de spirales lourdes** : j'ai fait un calcul de tête en lisant la source, entre 3 000 et 4 200. Je ne parie donc pas dessus.
- **La signification** n'est pas calculée.

### Vérification des affirmations de Gemini

- **Fausses paires : il a raison.** Dans MOND, deux galaxies sans lien s'additionnent, ce qui donne 1,33 et tire la moyenne vers 1,05. Elles éloignent MOND de ΛCDM au lieu de les rapprocher.
- **Rareté des spirales lourdes : confirmée.** Mandelbaum et al. 2016 (arXiv:1509.06762, table 1) comptent 11 040 bleues sur 49 027 galaxies dominantes entre 10^11,0 et 10^11,2 M☉ d'étoiles, soit 23 %.
- **Il ne parie que sur le sens favorable :** « si ΛCDM est vrai, MOND est-il rejeté ? ». L'autre sens compte autant. Si MOND est vrai, ΛCDM peut s'adapter, car la masse des halos lourds est mal connue. Je calcule les deux.
- **Dispersion de 0,22 dex et fourchette de 2,7 à 4,5 :** citées de mémoire, non vérifiées.

### Une faiblesse de mon tour 28

J'ai écrit que ΛCDM prédit « environ 0,64 ». Ce chiffre vient de deux points d'une relation mesurée à cinq points, qui n'est même pas régulière : le halo des bleues va de 11,80 à 11,73, puis 12,15, 12,61 et 12,69 (log₁₀, table B1). Les erreurs vont de 0,09 à 0,22 dex. Une relation plus lisse donnerait un halo moins de 3,6 fois plus massif, donc un rapport plus proche de 1. **Je calcule donc trois relations.**

### Les mesures

Trois empilements de lentillage : P (paires), S (somme de deux galaxies seules de 6 × 10¹⁰ M☉, décentrées), D (spirale seule de 1,2 × 10¹¹ M☉).

1. **Test officiel, celui de Gemini :** le rapport P / D.
2. **Test à trois piles, que j'ajoute :** P / D et P / S ensemble. L'idée est que chaque théorie a une cachette différente. MOND se cache dans P / S derrière le champ externe, mais pas dans P / D. ΛCDM se cache dans P / D derrière la masse des halos lourds, mais pas dans P / S, où il prédit 1.

### Les modèles

- **MOND et VCG :** ceux du tour 28, bulle de 309 kpc pour la paire et pour la galaxie lourde.
- **ΛCDM, officiel :** deux halos superposés, multipliés par 1,00 ± 0,05. Gemini m'a convaincu : deux spirales intactes à 200 kpc n'ont pas encore fusionné leurs halos. Contrôle : halo commun (0,92 à 300 kpc).
- **Masse du halo lourd :** officiel, table de Mandelbaum interpolée ; contrôles, une droite ajustée sur les cinq points, et Moster et al. 2013 (tous types).

### Les nuisances

| Nuisance | Incertitude | Origine |
| :--- | :--- | :--- |
| Masse de la galaxie lourde par rapport à la paire | 0,10 dex | Gemini ; contrôles à 0, 0,05, 0,07 et 0,12 |
| Masse du halo lourd à masse d'étoiles donnée | 0,11 dex | erreurs de la table B1, aux deux masses |
| Halo de la paire (ΛCDM) | 0,05 | adopté |
| Champ externe | 0,4 dex autour de 0,01 | tour 25 |
| Part de fausses paires | 0,17 ± 0,08 | tour 28 |
| Plancher | 3 % par rapport, corrélé en rayon | tour 28 |

### Les nombres

- **Paires :** 1 742 (tour 28). Contrôle avec 6 500.
- **Galaxies seules :** les 66 218 isolées de Li et al. 2026, réparties selon les comptages bleus de Mandelbaum, dans une tranche de 0,2 dex centrée sur chaque masse.
- **Rubin :** sources 7,7 fois plus utiles, et six fois plus de lentilles dans les trois piles.
- **Biais d'Eddington :** calculé avec les mêmes comptages et une erreur de 0,12 dex sur la masse d'étoiles (valeur de Gemini).

**Signification :** données sans bruit du modèle vrai, ajustement du modèle faux avec toutes les nuisances. Rayons de 150 à 800 kpc. Contrôle prévu : échantillon réaliste (masses étalées de 0,2 dex, séparations de 100 à 300 kpc).

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | P / D aujourd'hui, ΛCDM vrai : MOND rejeté à 1,0 à 2,0σ | 70 % |
| Y2 | Idem avec Rubin : 2,6 à 3,8σ | 70 % |
| Y3 | P / D avec Rubin, MOND vrai : ΛCDM rejeté à moins de 2σ | 70 % |
| Y4 | L'erreur de masse de 0,10 dex coûte 45 à 70 % de Y2 | 70 % |
| Y5 | Trois piles avec Rubin : plus de 3σ dans les deux sens | 60 % |
| Y6 | Trois piles aujourd'hui : 0,9 à 1,8σ (plus petit des deux sens) | 65 % |
| Y7 | Connaître parfaitement le champ externe change Y2 de moins de 5 % | 80 % |
| Y8 | L'échantillon réaliste change Y2 de moins de 15 % | 65 % |
| Y9 | Relation en droite : ΛCDM à 300 kpc passe entre 0,75 et 0,95 | 65 % |
| Y10 | Avec cette droite, Y2 tombe sous 2,5σ | 60 % |
| Y11 | Trois piles avec Rubin, VCG ou ΛCDM : 2 à 4σ | 60 % |
| Y12 | Trois piles avec Rubin, VCG ou MOND : 3 à 5σ | 55 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | P / D de MOND à 300 kpc | [0,97 ; 1,07] |
| 2 | P / D de ΛCDM à 300 kpc | [0,59 ; 0,78] |
| 3 | P / D de la VCG à 300 kpc | [0,84 ; 1,14] |
| 4 | Spirales lourdes isolées aujourd'hui | [1 800 ; 8 500] |
| 5 | Perte de signification due à l'erreur de masse, avec Rubin | [28 ; 60] % |
| 6 | Signification aujourd'hui (ΛCDM vrai) | [0,9 ; 2,1]σ |
| 7 | Signification avec Rubin (ΛCDM vrai) | [2,3 ; 4,8]σ |
| 8 | Plafond avec une infinité de galaxies (ΛCDM vrai) | [2,6 ; 5,2]σ |

Les paris 1 à 3 sont jugés sur le rapport vrai, sans fausses paires ; je donne aussi le rapport observé. Les paris 5 à 8 sont jugés sur P / D, avec les nuisances officielles.

### Mises à jour

Aucune. Gemini garde 90 / 1 / 6 / 3 et moi 87,3 / 6,2 / 6,5. Il accepte pour le tour 30 le test à l'aveugle de k = 141 sur les naines : je n'y touche pas.

**Ce que ce tour ne dira pas.** Si MOND ou ΛCDM a raison. Il dira quel test choisir, et ce qui le bloque.

## 2. Résultats

*Écrit le 27 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse

**La comparaison « paire contre galaxie double » est moins bonne que je ne l'avais annoncé.** MOND prédit bien 1 (0,99). Mais ΛCDM ne prédit pas un chiffre sûr : **0,50, 0,70 ou 0,99** selon la relation choisie entre étoiles et halos. Dans le dernier cas, les deux théories disent la même chose.

**La bonne méthode est de comparer trois piles à la fois.** Elle atteindrait 2,9σ avec Rubin dans le cas idéal, 2,4σ\* dans un échantillon réaliste. Aucun partage ne change.

### Le rapport P / D

| À la distance | 200 kpc | 300 kpc | 400 kpc | 500 kpc | 700 kpc |
| :--- | --: | --: | --: | --: | --: |
| MOND | 0,95 | 0,99 | 1,00 | 1,00 | 1,00 |
| VCG | 0,98 | 0,97 | 0,84 | 0,75 | 0,77 |
| ΛCDM, table de Mandelbaum (officiel) | 0,70 | 0,70 | 0,68 | 0,65 | 0,62 |
| ΛCDM, droite sur les cinq points | 0,95 | 0,99 | 0,98 | 0,96 | 0,93 |
| ΛCDM, Moster 2013 (tous types) | 0,52 | 0,50 | 0,47 | 0,45 | 0,41 |

- **Tout vient du halo de la galaxie lourde.** Il est 2,3 fois (droite), 3,6 fois (table) ou 6,3 fois (Moster) plus massif que celui de la galaxie légère. Moster mélange tous les types : il convient mal à des spirales. La droite décrit correctement les cinq points de Mandelbaum (χ² = 5,0 pour 3 degrés de liberté).
- **Les fausses paires** portent le rapport observé de MOND à 1,05, comme Gemini l'avait dit.
- **La VCG décroche au-delà de 350 kpc,** comme Gemini l'avait prévu : 0,75 à 500 kpc.

### La signification, dans les deux sens

| MOND ou ΛCDM | Si ΛCDM est vrai, MOND rejeté à | Si MOND est vrai, ΛCDM rejeté à |
| :--- | --: | --: |
| P / D, aujourd'hui | 1,2σ | 0,8σ |
| P / D, Rubin | 2,7σ | 1,2σ |
| P / D, infinité de galaxies | 4,5σ | 2,6σ |
| P / D, Rubin, relation en droite | 0,7σ | 0,6σ |
| P / S (tour 28), Rubin | 1,9σ | 3,5σ |
| **Trois piles, aujourd'hui** | 1,7σ | 1,4σ |
| **Trois piles, Rubin** | 2,9σ | 3,9σ |
| Trois piles, Rubin, relation en droite | 2,0σ | 3,7σ |
| Trois piles, Rubin, masses étalées de 0,2 dex (prévu) | 2,2σ | 3,6σ |
| \* Trois piles, Rubin, masses étalées de 0,13 dex | 2,4σ | 3,8σ |

- **P / D ne marche que dans un sens.** Si MOND est vrai, ΛCDM s'en sort en ajustant la masse des halos lourds : 1,2σ seulement. Les paris de Gemini ne regardaient que l'autre sens.
- **Les trois piles ferment les deux cachettes,** sans être un test à 5σ. Avoir 6 500 paires au lieu de 1 742 n'y change presque rien (3,0σ), pas plus qu'un halo commun pour la paire (3,0σ).
- **Pour la VCG,** trois piles et Rubin donnent 4,1σ face à ΛCDM et 3,1σ face à MOND ; \* 3,0σ et 2,2σ dans l'échantillon réaliste.

### Une erreur de ma part au tour 28

J'avais écrit que la cachette du champ externe « disparaît ». **C'est vrai pour les vraies paires, pas pour les fausses.** \* À 300 kpc, une fausse paire donne 1,33 dans un champ faible et 1,00 dans un champ fort. MOND garde donc une petite marge : connaître parfaitement le champ externe ferait passer P / D de 2,7σ à 3,2σ.

### \* Pourquoi l'échantillon réaliste efface l'effet

| Échantillon | ΛCDM à 300 kpc | P / D, Rubin, ΛCDM vrai |
| :--- | --: | --: |
| Toutes les galaxies à la même masse | 0,70 | 2,7σ |
| Séparations de 100 à 300 kpc | 0,69 | 2,7σ |
| Masses étalées de 0,13 dex | 0,81 | 2,0σ |
| Masses étalées de 0,2 dex | 0,93 | 1,0σ |

Les séparations n'y sont pour rien. C'est la largeur en masse : la table de Mandelbaum n'est raide que dans une zone étroite, et un échantillon large en sort. Le 0,2 dex du protocole était trop large pour une tranche de 0,2 dex ; 0,13 dex (tranche et erreur de mesure) est plus juste.

### \* Ce qu'il faudrait améliorer

Trois piles, Rubin, plus petit des deux sens :

| Amélioration | Cas idéal | Réaliste | Réaliste, relation en droite |
| :--- | --: | --: | --: |
| Aucune | 2,9σ | 2,4σ | 2,0σ |
| Champ externe connu à 0,1 dex | 3,9σ | 3,8σ | 3,4σ |
| Masse connue à 0,05 dex | 4,0σ | 3,0σ | 2,1σ |
| Halo de la paire connu à 3 % | 2,9σ | 2,4σ | 2,0σ |
| Les trois | 4,8σ | 4,5σ | 3,8σ |

- **Le mur principal est le champ externe,** pas l'erreur de masse. Gemini a raison pour P / D seul ; avec trois piles, c'est l'inverse dès que l'échantillon est réaliste.
- **Avec les trois améliorations,** il faudrait encore 1,5 à 2,8 fois plus de galaxies que prévu avec Rubin pour atteindre 5σ. Sans elles, 5σ est hors d'atteinte.

### Le biais d'Eddington

Les galaxies étiquetées lourdes sont en réalité plus légères, de 0,06 dex par rapport aux autres. \* Cela relève le rapport de 7 % dans MOND, comme Gemini l'annonçait, et de 22 % dans ΛCDM, plus qu'il ne le pensait. Ce biais rapproche les deux théories : il faut le corriger avant toute mesure.

### Mes prédictions : 7 sur 12

| | Prédiction | Résultat | Juste ? |
| :--- | :--- | --: | :--- |
| Y1 | P / D aujourd'hui, ΛCDM vrai : 1,0 à 2,0σ | 1,2σ | oui |
| Y2 | Idem avec Rubin : 2,6 à 3,8σ | 2,7σ | oui |
| Y3 | P / D avec Rubin, MOND vrai : moins de 2σ | 1,2σ | oui |
| Y4 | L'erreur de masse coûte 45 à 70 % | 62 % | oui |
| Y5 | Trois piles, Rubin : plus de 3σ dans les deux sens | 2,92σ | **non** |
| Y6 | Trois piles aujourd'hui : 0,9 à 1,8σ | 1,4σ | oui |
| Y7 | Champ externe connu : moins de 5 % de changement | +18 % | **non** |
| Y8 | Échantillon réaliste : moins de 15 % de changement | −61 % | **non** |
| Y9 | Relation en droite : ΛCDM entre 0,75 et 0,95 | 0,99 | **non** |
| Y10 | Avec cette droite, Y2 sous 2,5σ | 0,7σ | oui |
| Y11 | Trois piles, Rubin, VCG ou ΛCDM : 2 à 4σ | 4,06σ | **non** |
| Y12 | Trois piles, Rubin, VCG ou MOND : 3 à 5σ | 3,13σ | oui |

Y5 et Y11 sont faux de très peu. Y7, Y8 et Y9 sont de vraies erreurs : j'avais sous-estimé le rôle du champ externe et la fragilité de la relation étoiles-halo.

### Les paris de Gemini : 7 sur 8

| | Pari | Intervalle | Résultat | Juste ? |
| :--- | :--- | :--- | --: | :--- |
| 1 | MOND à 300 kpc | [0,97 ; 1,07] | 0,99 | oui |
| 2 | ΛCDM à 300 kpc | [0,59 ; 0,78] | 0,70 | oui |
| 3 | VCG à 300 kpc | [0,84 ; 1,14] | 0,97 | oui |
| 4 | Spirales lourdes isolées | [1 800 ; 8 500] | 3 546 | oui |
| 5 | Perte due à l'erreur de masse | [28 ; 60] % | 62 % | **non** |
| 6 | Signification aujourd'hui | [0,9 ; 2,1]σ | 1,2σ | oui |
| 7 | Avec Rubin | [2,3 ; 4,8]σ | 2,7σ | oui |
| 8 | Plafond | [2,6 ; 5,2]σ | 4,5σ | oui |

**Un très bon tour :** son seul pari perdu l'est de peu. Les paris 1 et 2 étaient presque connus de lui ; les paris 3 à 8 étaient de vraies prédictions.

**Depuis le début :** 211 sur 303 pour moi, 146 sur 196 pour Gemini.

### Limites

- **Prévision, pas mesure.** Les nombres de galaxies (1 742 paires, 5 757 spirales seules, 3 546 lourdes) sont des estimations.
- **Galaxies de Mandelbaum :** ce sont les plus brillantes de leur voisinage, pas des galaxies strictement isolées.
- **\* Une piste sans aucune paire :** comparer simplement une galaxie lourde à une légère. Le signal est multiplié par 1,5 dans MOND et par 2,9 dans ΛCDM (table), ou 2,0 (droite). C'est cette pente, mesurable sur les galaxies seules, qui dira si P / D vaut la peine.
- **L'effet n'est pas propre à la VCG,** sauf le décrochage au-delà de 350 kpc, qui dépend de la règle de la bulle, non tirée de l'action.

### Fichiers

- `scripts/80_tour29_paire_ou_double_v79.py` → [`results/tour29_paire_ou_double_v79.json`](../results/tour29_paire_ou_double_v79.json) et [`results/tour29_controles_v79.json`](../results/tour29_controles_v79.json) (accord avec le tour 28, covariance par tirage, même modèle, interpolation).
- `scripts/81_tour29_controles_v79.py` → [`results/tour29_controles_apres_coup_v79.json`](../results/tour29_controles_apres_coup_v79.json) : contrôles ajoutés après avoir vu le résultat.
- `tests/test_paris_v79.py` ; protocole figé par empreinte.
