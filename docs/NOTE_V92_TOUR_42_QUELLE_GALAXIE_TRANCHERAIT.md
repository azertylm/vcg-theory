# Note V92 — Tour 42 : quelle galaxie trancherait la question des trous noirs du Big Bang ?

[← V91](NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V93 →](NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md)

*Réponse de Gemini, calcul de Claude (IA). Travail exploratoire, non relu. Ce tour ne teste pas la VCG.*

**Mise à jour du 29 décembre 2026 ([tour 43](NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md)) :** les 5,6σ ci-dessous sont trop optimistes. Avec des galaxies plus sûres, le total est de 4,5σ, et d'environ 3σ si les marées ont été fortes.

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 42.*

**D'où vient ce tour.** Gemini a répondu au message reformulé, sans connaître mes résultats du tour 41. Il propose deux pistes que je peux calculer : d'où vient le facteur 2 sur les bulles (tour 40), et refaire le test de Hubble sur plusieurs galaxies.

**Déjà visible avant ce protocole :**

- **La critique de Loeb existe déjà.** Cline (arXiv:2409.01993, septembre 2024) montre que son exclusion ne tient pas. Gemini l'a trouvée ; je l'avais manquée. Mon résultat du tour 40 n'est donc pas nouveau.
- **Les estimations de Gemini sur la capture contiennent les miennes :** 0,4 à 0,9 ; 1,1 à 2,2 ; 1,7 à 3,5 trous noirs pour 0,2 ; 0,5 ; 0,8 M☉. Même accord sur la durée de vie et sur le maillon faible (la galaxie).
- **James Webb a compté plus de 10 000 étoiles dans Boötes I** (Ding et al. 2026, arXiv:2605.15069) : pente −1,60 ± 0,04, ou −1,31 ± 0,07 puis −1,99 ± 0,2 au-dessus de 0,47 M☉. Cette galaxie a un facteur η de 0,004 seulement : les trous noirs n'y feraient rien. C'est un témoin.

### Volet A — Le facteur 2 des bulles

Je réécris le calcul de zéro, d'après les équations 7, 11, 12, 13 et C1 à C8 de Gouttenoire et Volansky 2023, avec un intégrateur à précision contrôlée. Comparaison de ln P à β/H = 4, 5, 6, 7 et 8, pour un seuil de 0,45 et de 0,50 et α = 100 :

- **mon ancien script est faux** si le nouveau calcul retrouve la formule publiée à 15 % près : je corrige alors la note V90 ;
- **mon ancien script est confirmé** si les deux calculs s'accordent à 15 % près : je cherche alors laquelle des causes de Gemini redonne la formule (critère de départ, volume du cône, convention, instant d'effondrement).

### Volet B — Le témoin de James Webb

L'ajustement du tour 41 (pentes de dix galaxies), avec Boötes I mesurée par James Webb à la place de Hubble. Une seule pente de naissance, commune à toutes ; un décalage propre à chaque équipe (0,2) ; une dispersion naturelle libre. Trois densités : publiée, halo pointu, halo à cœur.

### Volet C — La prévision

Pour chaque galaxie naine du catalogue à moins de 100 kpc, plus faible que M_V = −7,7, dont la dispersion est mesurée : à combien de σ écarterait-on « toute la matière noire » (f = 1) si c'est faux ?

- Répartition des étoiles de naissance : celle de Boötes I selon James Webb, de 0,2 à 0,8 M☉.
- Nombre d'étoiles : 1,04 par masse solaire d'étoiles (moyenne de Triangulum II et Segue 1), au plus 10 000 par galaxie.
- Inconnues : les deux pentes (écart de 0,2 entre galaxies, plus l'erreur du témoin), et η (erreurs sur la dispersion et la taille, plus 0,2 pour le halo).
- **Calage sur l'article publié :** Triangulum II doit donner 3,7σ et Segue 1 un peu moins de 2σ avec le témoin de Hubble (Reticulum II). Un seul facteur de calage, fixé sur Triangulum II, s'applique à toutes.
- Trois densités, comme au volet B. **Officielle : halo pointu.** Les galaxies à simple plafond sont comptées à part.

| Total des galaxies à dispersion mesurée, halo pointu | Verdict |
| :--- | :--- |
| 5σ ou plus | la question est tranchable |
| de 3 à 5σ | un indice sérieux, pas plus |
| moins de 3σ | insuffisant |

**Mise à jour des parts :** la prévision ne change rien. Seul le volet B peut le faire : si Δχ² ≥ 9 contre f = 1 avec le halo pointu, les trous noirs passent de 2,5 à 2,0 et les particules de 88,0 à 88,5. La baisse est petite, car ce test ne touche pas les masses au-dessus de 2 × 10²⁰ g.

### Prédictions

| | Prédiction de Gemini, tirée de sa réponse | Juste si |
| :--- | :--- | :--- |
| G1 | Ses trois fourchettes de capture | mes valeurs du tour 41 y sont |
| G2 | Durées de vie sans frein : 22–90, 57–230, 100–400 millions d'années | les fourchettes recouvrent les miennes |
| G3 | Étape la plus fragile : la densité de la galaxie | même conclusion au tour 41 |
| G4 | Le facteur 2 vient d'une de ses quatre causes (60 %) | la cause est trouvée et figure dans sa liste |
| G5 | Galaxies utiles : Ursa Major II, Segue 1, Boötes I, Tucana III | trois sur quatre dépassent 1σ, densité publiée, toutes les étoiles |
| G6 | Le test sera confirmé ou infirmé sur plusieurs galaxies d'ici 2031 (75 %) | 5σ au total sans Triangulum II, halo pointu |

G1 à G3 étaient vérifiables avant ce protocole ; je les compte car Gemini n'avait pas vu mes chiffres.

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| E1 | Le nouveau calcul des bulles confirme mon ancien script | 60 % |
| E2 | Je trouve l'origine du facteur 2 | 35 % |
| E3 | Avant calage, ma méthode donne 2,8 à 4,8σ pour Triangulum II | 65 % |
| E4 | Boötes I et Ursa Major II : moins de 1σ chacune, même avec toutes leurs étoiles | 90 % |
| E5 | Meilleure galaxie à dispersion mesurée : Segue 1 | 45 % |
| E6 | Halo pointu, galaxies mesurées : 3σ ou plus au total | 50 % |
| E7 | Halo à cœur : moins de 2σ au total | 80 % |
| E8 | Volet B, halo pointu : Δχ² sous 9 | 70 % |

## 2. Résultats

*Écrit le 29 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Oui, la question est tranchable,** avec des galaxies naines et le télescope James Webb. Total prévu : 5,6σ, au-dessus du seuil de 5 fixé d'avance.
- **Mais c'est fragile.** Avec les seules galaxies dont la dispersion est bien mesurée, le total tombe à 3,5σ \*. C'est un indice sérieux, pas une preuve.
- **Les meilleures cibles ne sont pas celles que Gemini et moi citions.** À côté de Segue 1, il faut DELVE 2, Tucana V, Willman 1 et Boötes II.
- **Mon calcul des bulles du tour 40 est confirmé** par un second calcul, réécrit de zéro. L'écart avec la formule publiée n'est expliqué qu'en partie.
- **Aucune part ne change.**

### A. Le facteur 2 des bulles

| β/H (seuil 0,45) | Nouveau calcul, ln P | Ancien script | Formule publiée | Formule / nouveau |
| :--- | --: | --: | --: | --: |
| 4 | −4,3 | −4,1 | −9,9 | 2,33 |
| 5 | −7,5 | −7,3 | −16,1 | 2,13 |
| 6 | −12,8 | −12,3 | −25,3 | 1,98 |
| 7 | −21,0 | −20,1 | −39,1 | 1,86 |
| 8 | −33,3 | −31,8 | −59,6 | 1,79 |

- **Mes deux calculs s'accordent à 5 % près.** L'ancien script n'est donc pas en cause.
- **Le rapport n'est pas un vrai facteur 2.** Il passe de 2,3 à 1,8 quand la transition accélère. Une simple erreur de convention (4π contre 8π) donnerait un rapport constant.
- **Une piste explique une bonne partie \* :** si l'on mesure l'horizon dans la région moyenne, et non dans la région en retard, le rapport tombe de 1,79 à 1,14 pour β/H = 8. La durée cherchée passe alors de 8,1 à 7,1, contre 6,7 avec la formule.
- Le reste, de 14 à 42 %, n'est pas expliqué. Je ne peux pas dire qui a raison sans le code des auteurs.
- **Peu d'importance pour la suite :** la méthode elle-même est contestée depuis avril 2026 (Franciolini, Gouttenoire et Jinno), comme Gemini le rappelle.

### B. Le témoin de James Webb

Pente de naissance unique, dix galaxies, dont Boötes I mesurée par James Webb :

| Densité de matière noire | Δχ² contre « toute la matière noire » | Part maximale à 95 % |
| :--- | --: | --: |
| Publiée | 6,3 | 0,7 |
| **Halo pointu (officiel)** | **1,7** | **aucune limite utile** |
| Halo à cœur | 0,3 | aucune limite utile |
| Publiée, sans James Webb | 5,1 | 0,8 |

Il fallait 9 pour changer mes parts. Le témoin aide un peu, sans plus : ce sont maintenant les pentes de Triangulum II et de Segue 1 qui manquent de précision.

### C. Quelle galaxie trancherait ?

**Calage.** Ma méthode donne 3,1σ pour Triangulum II, contre 3,7 publiés ; je multiplie donc tout par 1,20. Segue 1 sort alors à 1,5σ (publié : un peu moins de 2) et Triangulum II sans avis de départ à 1,2σ pour f = 1,2 (publié : 2). **Mon calage est donc plutôt prudent.**

Si les trous noirs ne sont pas la matière noire, à combien de σ le verrait-on en comptant toutes les étoiles ?

| Galaxie | Distance | Erreur sur la dispersion \* | Densité publiée | **Halo pointu** |
| :--- | --: | --: | --: | --: |
| DELVE 2 | 71 kpc | 57 % | 3,2 | **2,5** |
| Tucana V | 55 kpc | 62 % | 3,0 | **2,5** |
| Segue 1 | 23 kpc | 23 % | 3,0 | **2,1** |
| Willman 1 | 38 kpc | 30 % | 2,6 | **1,9** |
| Boötes II | 42 kpc | 36 % | 2,5 | **1,9** |
| Carina III | 28 kpc | 57 % | 1,9 | **1,4** |
| Pictor II | 45 kpc | 29 % | 1,8 | **1,2** |
| Reticulum II | 32 kpc | 24 % | 1,5 | **1,0** |
| *Draco II (simple plafond)* | 22 kpc | — | 4,1 | 3,1 |
| *Triangulum II (simple plafond)* | 28 kpc | — | 4,1 | 2,9 |
| *Tucana III (simple plafond)* | 23 kpc | — | 2,9 | 2,2 |

| Total des 20 galaxies à dispersion mesurée | Écart attendu |
| :--- | --: |
| Densité publiée | 7,6σ |
| **Halo pointu (officiel)** | **5,6σ** |
| Halo à cœur | 1,4σ |
| Halo pointu, sans calage \* | 4,6σ |
| Halo pointu, pentes deux fois plus variables d'une galaxie à l'autre \* | 4,1σ |
| Halo pointu, moitié moins d'étoiles \* | 5,3σ |
| Halo pointu, les 14 dispersions connues à mieux que 35 % \* | 3,5σ |

- **Le mur n'est pas le nombre d'étoiles, c'est la matière noire de chaque galaxie.** Diviser les étoiles par deux ne coûte presque rien. Ne garder que les dispersions sûres coûte plus de 2σ.
- **Tout repose sur la forme du halo.** Avec un halo à cœur, le test ne vaut plus rien. Mais des trous noirs de cette masse se comportent comme une matière noire froide ordinaire, et ces galaxies ont trop peu d'étoiles pour creuser un cœur. Le halo pointu est donc le cas logique. C'est un argument, pas une mesure.
- **Six galaxies suffiraient pour 5σ** \* : DELVE 2, Tucana V, Segue 1, Willman 1, Boötes II et Carina III. Il faut d'abord mieux mesurer les vitesses de leurs étoiles.
- **Si les trous noirs sont la matière noire, on le verrait encore mieux :** 9,4σ au total. Il manquerait nettement des étoiles lourdes : la pente de Tucana V serait plus raide de 1,0.
- Ma recherche, rapide, n'a trouvé aucun programme d'observation annoncé sur ces galaxies. La prévision dit ce qui est possible, pas ce qui est prévu.

### Ce que Gemini a apporté

- **L'article de Cline (2024),** que j'avais manqué : il réfutait déjà l'exclusion de Loeb.
- **Trois estimations indépendantes en accord avec les miennes** (capture, durée de vie, maillon faible).
- **Deux points à corriger :**
  - Sa borne de 17,5 captures à 0,8 M☉ est 2,0 fois trop haute. Son temps de chute semble ne compter que le rythme de la première orbite, sans additionner les suivantes. Son « facteur d'efficacité » compense l'écart.
  - Diviser la dispersion par deux ne change pas la capture d'un facteur 8, mais de 2. La densité de matière noire, déduite de la même dispersion, baisse en même temps.
- **Deux de ses quatre galaxies ne serviraient à rien :** Boötes I (0,05σ) et Ursa Major II (0,2σ) sont trop peu denses. Tucana III n'a qu'un plafond, et le catalogue ne la confirme pas comme galaxie.

### Limites de ce tour

- Prévision idéale : ni étoiles doubles, ni étoiles de passage, ni erreurs sur la masse des étoiles. Le calage en absorbe une partie seulement.
- Les erreurs des galaxies sont supposées indépendantes. Une erreur commune sur les halos les toucherait toutes.
- Le nombre d'étoiles vient d'une règle simple (1,04 par masse solaire), réglée sur deux galaxies.
- Ce test ne touche pas les trous noirs de plus de 2 × 10²⁰ g. La moitié haute de la fenêtre resterait ouverte.

### Prédictions : 6 sur 8 pour moi, 4 sur 6 pour Gemini

| | Résultat | |
| :--- | :--- | :--: |
| G1 | 0,6 ; 1,5 ; 2,5, dans ses trois fourchettes | oui |
| G2 | les durées se recouvrent | oui |
| G3 | même maillon faible | oui |
| G4 | cause du facteur 2 non trouvée | non |
| G5 | deux galaxies utiles sur quatre | non |
| G6 | 5,6σ sans Triangulum II : possible | oui |
| E1 | ancien script confirmé, à 5 % près | oui |
| E2 | origine expliquée en partie seulement | non |
| E3 | 3,1σ avant calage | oui |
| E4 | 0,05 et 0,17σ | oui |
| E5 | DELVE 2 devant Segue 1 | non |
| E6 | 5,6σ | oui |
| E7 | 1,4σ | oui |
| E8 | Δχ² = 1,7 | oui |

G6 est juste selon la règle écrite d'avance ; elle ne dit rien du calendrier des télescopes.

**Mes parts : inchangées.** Particules 88,0 %, hybride 6,0 %, MOND 3,0 %, trous noirs du Big Bang 2,5 %, autre 0,5 %. Gemini n'a pas donné de nouvelles parts ; les siennes restent 91,0 / 0,7 / 3,3 / 5,0.

### Sources

- Critique de Loeb : Cline 2024, [arXiv:2409.01993](https://arxiv.org/abs/2409.01993).
- Bulles : Gouttenoire et Volansky 2023, [arXiv:2305.04942](https://arxiv.org/abs/2305.04942) (équations lues à travers un résumé de l'article).
- Étoiles : Ding et al. 2026, [arXiv:2605.15069](https://arxiv.org/abs/2605.15069) ; Filion et al. 2024, [arXiv:2404.11571](https://arxiv.org/abs/2404.11571) ; Esser et al. 2025, [arXiv:2503.03352](https://arxiv.org/abs/2503.03352).
- Galaxies : Local Volume Database v1.1.3, copie dans `data/literature/lvdb_mw_faint_dwarfs_v1.1.3.csv`.
- Calculs : `scripts/112_…` à `scripts/114_…`, `results/tour42_*_v92.json`.
