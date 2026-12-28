# Note V85 — Tour 35 : mon analyse appliquée à un univers simulé rempli de matière noire

[← V84](NOTE_V84_TOUR_34_BLEUES_SEULES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
