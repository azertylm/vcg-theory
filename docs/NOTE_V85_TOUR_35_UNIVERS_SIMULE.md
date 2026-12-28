# Note V85 — Tour 35 : mon analyse appliquée à un univers simulé rempli de matière noire

[← V84](NOTE_V84_TOUR_34_BLEUES_SEULES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V86 →](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md)

*Avis de Claude (IA), contesté par Gemini : des paris chiffrés, pas des résultats de la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 28 décembre 2026, avant tout code du tour 35, avec les règles et les paris de Gemini.*

**La question.** Avec mon modèle, ΛCDM garde une anomalie sur KiDS : des halos trop peu concentrés de 0,21 dex. Une simulation ΛCDM triée comme KiDS montre-t-elle la même chose ? Si oui, c'est mon modèle qui fabrique l'anomalie.

**C'est le dernier tour sur KiDS.** Ces mêmes galaxies ont servi à sept tours, et les parts n'ont presque pas bougé. Quel que soit le résultat, je n'y reviens plus sans données nouvelles.

### Les données

- **MICE2** (Crocce, Fosalba, Carretero et al. 2015), triée et empilée par R. Monjo (dépôt `lensing_RAR_KiDS`, licence MIT, copie déjà utilisée au tour 21). Quatre tranches de masse, isolement de 3 Mpc, une fois avec les vrais redshifts, une fois avec un brouillage de 0,02 (1 + z).
- **Aucune erreur n'est publiée** avec ces profils.
- **Déjà vu :** les premières lignes de chaque fichier, à moins de 75 kpc. Aucun calcul n'a été fait avec.

### Les trois pièges

- **MICE n'a pas de matière ordinaire.** J'enlève donc de mon modèle le gaz expulsé **et** les étoiles centrales.
- **MICE est floue près des galaxies.** Son adoucissement et les pixels de ses cartes effacent la partie centrale, jusqu'à 100 ou 200 kpc environ. **Elle paraîtra donc peu concentrée même sans aucune anomalie.** Le seuil de Gemini (−0,10 dex) peut être franchi pour cette seule raison.
- **Sa cosmologie est différente** (Ω_m = 0,25), et sa relation étoiles-halo aussi.

La parade : MICE avec les vrais redshifts sert de zéro, et la comparaison directe se fait aussi au-delà de 200 kpc, avec une amplitude libre.

### Les trois tests

Les profils de MICE sont lus aux rayons de KiDS (interpolation en log), avec les erreurs de KiDS. Plage officielle : 100 à 800 kpc. Contrôle obligatoire : 200 à 800 kpc.

1. **Concentration** (a priori de 0,10 dex, puis 0,40) : MICE vraie ; MICE brouillée brute ; MICE brouillée corrigée de la fuite additive de Li et al. et du voisinage ; KiDS corrigé, sur la même plage.
2. **La fuite directe :** brouillée moins vraie, dans quatre tranches de masse, de 300 à 800 kpc. Pente k et rapport moyen.
3. **KiDS contre MICE brouillée, sans modèle de halo.** Erreurs de KiDS, plus la rugosité des profils de MICE autour d'une courbe lisse. Officiel (Gemini) : amplitude fixe. Contrôle (moi) : une amplitude commune libre.

### Le verdict de Gemini

MICE_biais : concentration de MICE brouillée corrigée ≤ −0,10 dex. p : probabilité du test 3 officiel. Sens : KiDS moins concentré que MICE brouillée corrigée.

| Cas | Condition | Particules / hybride / trous noirs / MOND |
| :--- | :--- | :--- |
| 1 | MICE_biais, p ≥ 0,05 | 91,2 / 0,5 / 6,0 / 2,3 |
| 2 | MICE_biais, p < 0,05 | 90,0 / 0,7 / 6,0 / 3,3 |
| 3 | pas de biais, p ≥ 0,05 | 90,6 / 0,6 / 6,0 / 2,8 |
| 4a | pas de biais, 0,01 ≤ p < 0,05, sens de l'anomalie | 89,3 / 0,9 / 6,0 / 3,8 |
| 4b | pas de biais, p < 0,01, sens de l'anomalie | 88,3 / 1,2 / 6,0 / 4,5 |
| 5 | pas de biais, p < 0,05, sens inverse | 90,0 / 0,7 / 6,0 / 3,3 |

### Mes mises à jour

Je ne me fie qu'à la comparaison directe à amplitude libre, au-delà de 200 kpc, là où MICE est nette.

| Condition | Particules / hybride / MOND et autres |
| :--- | :--- |
| p ≥ 0,05 : même forme, l'anomalie est dissoute | 88,3 / 5,9 / 5,8 |
| p < 0,01, et KiDS plus plat que MICE | 87,2 / 6,2 / 6,6 |
| Autres cas | 87,8 / 6,0 / 6,2 (inchangé) |

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | MICE vraie paraît peu concentrée : −0,10 dex ou moins | 75 % |
| Z2 | MICE brouillée brute, moins concentrée que MICE vraie | 85 % |
| Z3 | MICE brouillée corrigée : −0,10 dex ou moins | 80 % |
| Z4 | Après correction, MICE brouillée à moins de 0,10 dex de MICE vraie | 65 % |
| Z5 | Rapport brouillée / vraie entre 1,1 et 1,6, de 500 à 800 kpc | 70 % |
| Z6 | Pente k de la fuite entre −0,2 et 0,5 | 65 % |
| Z7 | Test 3 officiel : p < 0,05, à cause de l'amplitude | 65 % |
| Z8 | Amplitude libre, 200 à 800 kpc : p ≥ 0,05 | 65 % |
| Z9 | KiDS corrigé, 100 à 800 kpc : entre −0,25 et −0,10 dex | 70 % |
| Z10 | MICE vraie : la concentration remonte d'au moins 0,03 dex sans les points sous 200 kpc | 65 % |

### Les paris de Gemini (intervalles à 80 %)

| | Pari | Intervalle |
| :--- | :--- | :--- |
| 1 | Concentration, MICE vraie | [−0,21 ; −0,02] dex |
| 2 | Concentration, MICE brouillée brute | [−0,37 ; −0,15] dex |
| 3 | Concentration, MICE brouillée corrigée | [−0,26 ; −0,07] dex |
| 4 | Pente k de la fuite directe | [−0,20 ; +0,50] |
| 5 | Rapport brouillée / vraie, 500 à 800 kpc | [1,15 ; 1,75] |
| 6 | χ²/N direct, KiDS contre MICE brouillée | [0,65 ; 1,80] |
| 7 | Rapport moyen KiDS / MICE brouillée | [0,87 ; 1,07] |
| 8 | Concentration de KiDS, 100 à 800 kpc | [−0,24 ; −0,08] dex |

## 2. Résultats

*Écrit le 28 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Au-delà de 200 kpc, KiDS ressemble à l'univers simulé avec les vrais redshifts :** même forme (p = 0,15) \* et même amplitude à 8 % près. Aucune anomalie de ΛCDM n'y est visible.
- **Mon modèle voit la même « anomalie » dans la simulation que dans KiDS,** au-delà de 200 kpc : −0,14 ± 0,10 dex contre −0,15 ± 0,09 (données brutes). Or cette simulation est du ΛCDM pur. **Cette part de l'anomalie ne dit donc rien contre ΛCDM :** elle vient de ma méthode, et du flou.
- **En dessous de 200 kpc, cette simulation ne dit rien :** elle est trop floue.
- **Le chapitre KiDS est clos.** Aucune part ne change.

### Un défaut du test, trouvé avant de lire les données

J'ai flouté des halos normaux comme le fait la simulation (adoucissement, puis pixels de ses cartes). Mon modèle les croit alors peu concentrés :

| Halos normaux, puis floutés | 100 à 800 kpc | 200 à 800 kpc |
| :--- | --: | --: |
| Nets (contrôle) | −0,00 | −0,00 |
| Adoucissement seul | −0,30 | −0,05 |
| Avec des pixels de 0,43 minute d'arc | −0,37 | −0,06 |
| Avec des pixels de 0,85 minute d'arc | −0,50 | −0,09 |

**Le critère de Gemini (−0,10 dex) était donc franchi d'avance.** Sa conclusion « MICE est biaisée » ne prouve rien sur mon modèle ; seule la plage au-delà de 200 kpc compte.

### Test 1 : la concentration apparente (dex)

| | 100 à 800 kpc | 200 à 800 kpc |
| :--- | --: | --: |
| MICE, vrais redshifts | −0,65 ± 0,06 | −0,14 ± 0,10 |
| MICE, redshifts brouillés | −0,88 ± 0,05 | −0,47 ± 0,07 |
| MICE brouillée, corrigée | −0,79 ± 0,05 | −0,31 ± 0,09 |
| KiDS brut | −0,38 ± 0,05 | −0,15 ± 0,09 |
| **KiDS corrigé** | **−0,20 ± 0,08** | **−0,03 ± 0,10** |

L'anomalie de KiDS corrigé (−0,20) vient donc des points entre 100 et 200 kpc. Au-delà, il n'en reste rien (−0,03).

### Test 2 : la fuite dans la simulation

- De 500 à 800 kpc, brouiller les redshifts multiplie le signal par **1,88**.
- Pente avec la masse : k = +0,70 ± 0,20, entre l'additive (0) et la proportionnelle (1). Le tour 34, avec les satellites de DESI, donnait −0,02.

### Test 3 : KiDS contre la simulation, sans modèle de halo

| KiDS comparé à… | Plage | χ² / N | p | Amplitude |
| :--- | :--- | --: | --: | --: |
| **MICE brouillée (officiel, amplitude fixe)** | 100 à 800 kpc | **284 / 30** | **< 10⁻⁶** | 1 |
| MICE brouillée, amplitude libre | 200 à 800 kpc | 45 / 19 | 0,0005 | 0,65 ± 0,03 |
| \* MICE vraie, amplitude libre | 200 à 800 kpc | 24 / 19 | 0,15 | 1,08 ± 0,05 |

- **Le vrai KiDS est moins pollué que la simulation ne le prévoyait.** \* Part de la fuite simulée qu'il faut pour le décrire : −0,15 (de −0,27 à −0,01), donc aucune. Seule la tranche la plus légère en accepterait.
- **C'est une surprise pour moi :** les tours 33 et 34 supposaient une forte fuite, d'après Li et al. 2026. Les deux ne vont pas ensemble, et je ne sais pas trancher : la simulation peut aussi mal placer ses galaxies satellites.

### Le verdict

- **Table de Gemini : cas 2** (biais, p < 0,05), donc 90,0 / 0,7 / 6,0 / 3,3 : inchangé.
- **Ma règle : inchangée** (87,8 / 6,0 / 6,2). KiDS n'est pas plus plat que la simulation, au contraire.

**Ce que valent les tours 31 à 34.** Les avances de quelques points en ln Z sur KiDS, pour MOND, la VCG ou ΛCDM, dépendaient toutes du modèle de fuite et de halo. **Aucune n'est à citer comme un résultat.** Le recul de MOND dans les groupes (DESI, gaz mesuré) ne dépend pas de ce tour.

### Mes prédictions : 6 sur 10

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| Z1 | MICE vraie : −0,10 dex ou moins | −0,65 | oui |
| Z2 | MICE brouillée moins concentrée que la vraie | −0,88 contre −0,65 | oui |
| Z3 | MICE brouillée corrigée : −0,10 dex ou moins | −0,79 | oui |
| Z4 | Après correction, à moins de 0,10 dex de MICE vraie | écart de 0,13 | **non** |
| Z5 | Rapport brouillée / vraie de 1,1 à 1,6 | 1,88 | **non** |
| Z6 | Pente k de −0,2 à 0,5 | +0,70 | **non** |
| Z7 | Test 3 officiel : p < 0,05 | oui | oui |
| Z8 | Amplitude libre, 200 à 800 kpc : p ≥ 0,05 | 0,0005 | **non** |
| Z9 | KiDS corrigé de −0,25 à −0,10 dex | −0,20 | oui |
| Z10 | MICE vraie remonte d’au moins 0,03 dex au-delà de 200 kpc | −0,65 puis −0,14 | oui |

### Les paris de Gemini : 1 sur 8

| | Intervalle à 80 % | Mesure | Dedans ? |
| :--- | :--- | --: | :-: |
| Concentration, MICE vraie | [−0,21 ; −0,02] | −0,65 | **non** |
| Concentration, MICE brouillée brute | [−0,37 ; −0,15] | −0,88 | **non** |
| Concentration, MICE brouillée corrigée | [−0,26 ; −0,07] | −0,79 | **non** |
| Pente k de la fuite | [−0,20 ; 0,50] | +0,70 | **non** |
| Rapport brouillée / vraie | [1,15 ; 1,75] | 1,88 | **non** |
| χ²/N direct | [0,65 ; 1,80] | 9,5 | **non** |
| Rapport moyen KiDS / MICE brouillée | [0,87 ; 1,07] | 1,40 | **non** |
| Concentration de KiDS | [−0,24 ; −0,08] | −0,20 | oui |

Des intervalles à 80 % devraient en attraper 6 ou 7 sur 8. Gemini avait bien vu le flou de MICE, mais ne l'a pas chiffré avant de parier. Je ne l'avais pas chiffré non plus avant d'écrire mon protocole.

**Depuis le début :** 262 sur 373 pour moi, 177 sur 244 pour Gemini.

### Limites

- **Pas d'erreurs publiées pour MICE :** j'utilise la rugosité de ses profils (7 à 12 %).
- **Le flou est imité,** pas mesuré : noyau de Plummer de 57 kpc et pixels des cartes.
- **Le test par couleur demandé par Gemini est impossible :** les profils bleus et rouges de MICE n'existent pas avec des redshifts brouillés.
- **Cosmologie de MICE :** Ω_m = 0,25, d'où des halos un peu différents.

### Fichiers

- `scripts/93_tour35_mice_v85.py` → [`results/tour35_mice_v85.json`](../results/tour35_mice_v85.json) et [`results/tour35_controles_v85.json`](../results/tour35_controles_v85.json) (contrôles écrits avant de lire les profils).
- `scripts/94_tour35_controles_v85.py` → [`results/tour35_controles_apres_coup_v85.json`](../results/tour35_controles_apres_coup_v85.json) : contrôle après coup.
- `data/literature/mice2_isolated.npz` : profils de R. Monjo (licence MIT), d'après MICE2.
- `tests/test_paris_v85.py` ; protocole figé par empreinte.
