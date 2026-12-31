# Note V99 — Tour 49 : l'escalier dans un Univers réel, et le filtre du Système solaire

[← V98](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V100 →](NOTE_V100_TOUR_50_FONCTION_LISSE.md)

*Travail de Claude (IA), exploratoire et non relu. Les objections contre l'escalier viennent de Gemini.*

## 1. Protocole et engagements avant le calcul

*Écrit le 30 décembre 2026, avant tout code du tour 49.*

**La question.** Au tour 48, j'ai trouvé une fonction K en escalier qui garde les galaxies sans poussière. Gemini répond que mon calcul est trop simple : il suppose un Univers presque uniforme. Dans le vrai, une région 41 % plus dense que la moyenne touche déjà la marche suivante. A-t-il raison ? Et peut-on remettre le filtre qui protège le Système solaire ?

### Volet A. L'escalier avec de vraies structures

**L'objection.** Dès qu'une région dépasse la marche suivante, la pression annule le poids de sa poussière, et plus seulement « un court instant ». Mon chiffre de 97,5 % de croissance ne vaudrait que pour des contrastes minuscules.

**Une correction à faire d'abord.** Le terme J de l'équation se lit sur l'accélération du khronon, pas sur la gravité ambiante. Pour une poussière en chute libre, cette accélération est nulle, donc J_Y = −1, même dans l'Univers jeune. Gemini et moi avions tous deux pris la gravité moyenne de l'Univers. Dans le calcul qui suit, J se lit au bon endroit.

**Le calcul.** Une simulation à une dimension, avec des nappes de poussière et de baryons, de z = 49 à aujourd'hui. À chaque pas, je résous l'équation complète, sans la linéariser :

```math
\rho_K(s)-\frac{c^2}{4\pi G}\nabla\!\cdot\!\big[(1-\mu)\,\nabla s\big]=\rho_\tau ,\qquad \dot{\mathbf v}=-\nabla\Phi-c^2\nabla s
```

- Boîte de 400 Mpc, 2 048 cellules, deux nappes par cellule et par espèce, 6 tirages.
- Même puissance par échelle que dans l'Univers réel (σ₈ de Planck), jusqu'à k = 2 par Mpc.
- Loi μ₂D, prolongée de façon stable au-delà de 3,73 a₀ (Note V42).
- **T_nl(k)** : racine du rapport des puissances, avec escalier et avec une matière noire froide, pour les mêmes tirages, aujourd'hui.

Je teste les 14 escaliers retenus au tour 48 (5 avec des marches jusqu'à z = 2, 9 jusqu'à z = 10).

**La poussière déjà tombée.** Avant la première marche, rien n'empêche la poussière de s'effondrer dans de petits halos. Une fois dedans, elle est trop dense pour sentir les marches, et rien ne l'en chasse. Je calcule la part de la masse d'un halo de galaxie déjà prise dans des halos plus petits (plus de 10⁷ M☉) à cette époque, avec la formule d'arbres de fusion de Lacey et Cole (1993). Je la compare aux baryons des 175 galaxies.

| Verdict | Condition |
| :--- | :--- |
| **L'escalier survit** | Au moins un escalier garde T_nl ≥ 0,90 entre k = 0,15 et 0,25 par Mpc, et sa poussière déjà tombée reste sous 20 % des baryons (galaxie médiane) |
| **Affaibli** | Au moins un passe le premier critère, aucun les deux |
| **Écarté** | Aucun ne garde T_nl ≥ 0,90 |

**Validation du code avant usage :** contrastes minuscules, retrouver la croissance linéaire du script 131 à 2 % près ; escalier de hauteur nulle, T = 1 ; onde seule sans pression, solution exacte de Zel'dovich. **Contrôles prévus :** deux fois plus de cellules ; k entre 0,03 et 0,07 et vers 1 ; une surdensité sphérique isolée.

**Limite connue :** une dimension n'est pas trois. Les nappes ne font ni filaments ni halos.

### Volet B. Un disque froid et un objet chaud

Gemini répond non : à densité égale, l'équation ne voit le mouvement de la matière qu'à l'ordre v²/c². C'est aussi mon avis. Je calcule seulement la taille de ces termes pour une spirale, une elliptique et un amas, et je ferme cette piste. **Le moratoire sur les règles de phase s'applique :** pas de règle « chaud contre froid ».

### Volet C. Le filtre

**Ce que propose Gemini :** un champ auxiliaire B, sans dérivée dans le temps, qui lisse seulement la partie « gravité modifiée » sur 40 parsecs.

**Ce que nous avions déjà.** La Note V42 a dérivé d'une action un filtre proche, avec deux champs auxiliaires, et une loi stable. Il agit sur l'accélération du khronon. L'équation à un seul champ utilise la même accélération : le filtre peut donc s'y brancher tel quel. Personne ne l'avait fait dans ce dépôt.

Le filtre est dit **disponible** si les quatre conditions sont remplies, avec la loi stable H_B de la Note V42 :

1. l'énergie de B est convexe, pour toute accélération de 10⁻³ à 10³ a₀ ;
2. le quadrupôle Q₂ à 40 pc est au moins 1 000 fois plus petit que l'erreur de Cassini (1,8 × 10⁻²⁷ s⁻², Park et al. 2026) ;
3. la croissance des structures change de moins de 0,1 % ;
4. sur les points de SPARC, la gravité change de moins de 1 % (disque exponentiel d'échelle verticale 300 pc).

Je dirai aussi ce que ce filtre fait à μ₂D, et aux galaxies ultra-faibles plus petites que lui.

### Volet D. Quatre masses plus récentes

NGC 720, NGC 533, NGC 5129 et RGH 80 pesaient dans l'échec de la règle de la profondeur. Je remplace leurs masses par des mesures plus récentes : Humphrey et al. 2011 (arXiv:1010.6078) pour NGC 720, Sun et al. 2009 (arXiv:0805.2320) pour les groupes, si elles y sont. Même règle, même seuil, mêmes baryons, sauf le gaz s'il est mesuré à nouveau. Un objet absent garde son ancienne masse. **Je n'ai lu aucune de ces nouvelles masses.** Je sais que Milgrom (2012) trouve que MOND suffit pour NGC 720.

### Règle des paris

| Résultat | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- |
| Escalier écarté | 89,5 / 4,5 / 3,0 / 2,5 / 0,5 |
| Escalier affaibli | inchangé : 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |
| L'escalier survit | 88,5 / 5,5 / 3,0 / 2,5 / 0,5 |

Si le volet D change le verdict du tour 48, l'hybride reprend 0,5 aux particules. Le filtre seul ne change rien : il était déjà acquis pour la V38.3.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| O1 | Aucun escalier ne garde T_nl ≥ 0,90 vers k = 0,2 : Gemini a raison | 80 % |
| O2 | Le meilleur T_nl vers k = 0,2 est entre 0,6 et 0,9 | 60 % |
| O3 | Entre k = 0,03 et 0,07, au moins un escalier garde T_nl ≥ 0,90 | 60 % |
| O4 | Avec des marches jusqu'à z = 10, la poussière déjà tombée dépasse 20 % des baryons | 50 % |
| O5 | Le filtre est disponible | 85 % |
| O6 | NGC 720 passe sous R = 1,5 avec les données de 2011 | 65 % |
| O7 | Le verdict du tour 48 sur la règle de la profondeur ne change pas | 90 % |

**Les paris de Gemini :** l'équation distingue un disque froid d'un objet chaud, 5 % ; un filtre stable de 40 parsecs existe, 70 %. Ses parts : 85,0 / 6,5 / 2,5 / 4,5 / 1,5.

## 2. Résultats

*Écrit le 30 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Gemini a raison : l'escalier ne tient pas.** Avec de vraies structures, aucun des 14 escaliers ne garde 90 % de leur taille. Le meilleur en garde 83 %. Verdict gelé : **écarté.**
- **Une surprise aide pourtant la VCG \*.** Pour des fonctions lisses, c'est l'inverse : l'équation simplifiée exagérait le frein. La fenêtre du tour 47 passe de 3 à 11 réglages sur 435. J'avais écrit qu'aucun ne gardait les galaxies propres depuis 5 milliards d'années : 2 y arrivent. Aucun n'y arrive depuis 8 milliards.
- **Le filtre du Système solaire se branche sur la version à un seul champ.** À 40 parsecs, il rate une de mes quatre conditions, de peu. Entre 0,7 et 6,5 parsecs \*, il les remplit toutes.
- **Des masses plus récentes ne sauvent pas la règle de la profondeur** : 18 objets bien classés sur 25, contre 22 pour la réponse uniforme.

### Volet A. L'escalier est écarté

![Meilleure fonction lisse et meilleur escalier face aux deux exigences](img/tour49_passe_fr.png)

| | Marches jusqu'à z = 2 | Marches jusqu'à z = 10 |
| :--- | --: | --: |
| Escaliers testés | 5 | 9 |
| Taille des structures, calcul linéaire du tour 48 | 92 à 98 % | 91 à 96 % |
| **Taille des structures, vraie simulation (k de 0,15 à 0,25 par Mpc)** | **79 à 83 %** | **64 à 83 %** |
| Très grandes structures (k de 0,03 à 0,07) | 83 à 90 % | 76 à 94 % |
| Petites structures (k de 0,8 à 1,2) | 66 à 74 % | 73 à 88 % |
| Poussière déjà prise dans de petits halos avant la première marche, par rapport aux baryons | 18 à 20 fois | 47 à 78 % |

**Pourquoi le calcul linéaire se trompait.** Il faisait franchir chaque marche à tout l'Univers en même temps, très vite. En réalité, chaque région la franchit à son heure. Il y a donc presque toujours des endroits où la poussière bute contre une marche, et la largeur de la marche ne compte presque plus.

**La seconde ligne d'arrêt.** Même un escalier qui aurait passé ce test échouerait sur la dernière ligne du tableau : avant la première marche, trop de poussière est déjà tombée dans de petits halos. *(Nuancé au [tour 51](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md) : une partie de cette poussière ressort ensuite, contrairement à ce que je supposais.)* Avec des marches jusqu'à z = 2, c'est même près de vingt fois la masse des baryons.

**Ce qui n'est pas juste chez Gemini.** Son calcul du choc sur chaque marche prend J_Y = 0. Pour une poussière en chute libre, c'est −1 : le choc est plus faible. Son argument de la barrière, lui, est le bon.

**Contrôles**

| | Résultat |
| :--- | :--- |
| Deux fois plus de cellules (prévu), trois meilleurs escaliers | Écart de 0,02 % au plus |
| Deux fois plus de pas de temps \* | Écart de 0,001 % au plus |
| Bosse sphérique isolée (prévu), contraste linéaire de 1 | Il reste 85 à 94 % du contraste au bord, 67 à 85 % à mi-rayon |

**La réserve la plus importante.** Ma simulation n'a qu'une dimension, et la bosse sphérique est moins sévère : au bord, 7 escaliers sur 14 y gardent plus de 90 %. À mi-rayon, aucun n'y arrive. Une vraie simulation à trois dimensions pourrait donc donner un déficit plus petit que le mien. Personne n'en a publié pour cette équation, à ma connaissance.

### Une correction du tour 47 \*

L'équation 4.31 de Blanchet et Skordis ne vaut qu'à l'ordre linéaire, à grande échelle. Leur article le dit. Au tour 47, je l'ai poussée jusqu'à aujourd'hui à k = 0,2 par Mpc, là où les contrastes ne sont plus petits. J'ai donc refait le calcul sans linéariser. *(Nuancé au [tour 50](NOTE_V100_TOUR_50_FONCTION_LISSE.md) : la simulation à une dimension cache une partie du retard. Le vrai résultat est sans doute entre les deux colonnes.)*

| | Équation 4.31 | Sans linéariser |
| :--- | --: | --: |
| Exemple publié 1/μ = 223 kpc, λ = 30, depuis z = 49 | 67 % | **86 %** |
| Réglages du tour 47 qui laissent grandir les structures et gardent les galaxies propres aujourd'hui | 3 sur 435 | **11 sur 435** |
| … dont les abords restent propres aussi (vitesse à 400 kpc relevée de 10 % au plus) | 3 | 7 |
| … et propres depuis 5 milliards d'années (z = 0,5) | 0 | **2** |
| … et depuis 8 milliards d'années (z = 1) | 0 | 0 |

**Ce que j'avais écrit et qui est faux :** que la fenêtre se ferme si les galaxies sont calmes depuis z = 0,5. Elle se ferme quand on remonte à z = 1. Là, le meilleur réglage garde 76 % des galaxies propres, pour des structures à 92 %.

**Ce qui coince encore.** Les 4 réglages où 1/μ est le plus petit (moins de 2 Mpc) gardent les galaxies propres jusqu'à z = 2, mais ils entassent la poussière en couronne : à 400 kpc, la vitesse est 1,7 à 2,8 fois trop grande. Dans les 12 amas, la poussière s'effondre pour les 11 réglages, comme il le faut ; je ne sais toujours pas calculer où elle s'arrête.

**Les deux exemples publiés.** À grande échelle (k = 0,05 par Mpc), là où l'équation 4.31 s'applique, mon calcul à deux fluides donne encore 28 % (1/μ = 22,3 Mpc, λ = 1) et 35 % (223 kpc, λ = 30) de la croissance normale. Pour le second, la perte se fait surtout avant z = 49. Je ne sais pas si c'est réel ou si mon calcul, sans photons, oublie quelque chose. *(Tranché le soir même avec un code complet : section 4.)* Les facteurs 11 et 42 du tour 47 sont retirés : ils venaient d'un mauvais choix pour J_Y.

**Contrôles de cette surprise :** sur des ondes minuscules, la simulation retrouve l'équation 4.31 à 0,02 % près ; avec deux fois plus de cellules, le résultat bouge de 0,04 %. Mêmes réserves que pour l'escalier : une seule dimension, et trois tirages.

### Volet B. Le mouvement ne compte pas

À densité égale, l'équation voit le mouvement de la matière à l'ordre v²/c² : 5,4 × 10⁻⁷ pour une spirale, 7,0 × 10⁻⁷ pour une elliptique, 1,1 × 10⁻⁵ pour un amas. C'est cent mille à deux millions de fois plus petit que l'effet principal. **Je ferme la piste « froid contre chaud ».**

### Volet C. Le filtre

| Condition, loi stable H_B, filtre de 40 pc | Résultat | |
| :--- | :--- | :-: |
| Énergie convexe de 10⁻³ à 10³ a₀ | Oui ; pente de 1,0 × 10⁻⁵ à 0,998 | ✓ |
| Q₂ mille fois sous l'erreur de Cassini | 9,5 × 10⁻³⁶ s⁻², 190 millions de fois sous l'erreur | ✓ |
| Croissance changée de moins de 0,1 % | 0,0044 % | ✓ |
| Gravité de SPARC changée de moins de 1 % | Non : 158 points sur 3389 dépassent | ✗ |

**Verdict gelé : non disponible à 40 parsecs.** Il faut dire à quel point c'est peu \* : les 158 points sont tous à moins de 1,1 kpc du centre, et la vitesse n'y change jamais de plus de 0,4 fois son erreur de mesure. Avec un filtre de 0,7 à 6,5 parsecs, les quatre conditions sont remplies.

**Le filtre efface presque toute gravité modifiée dans les galaxies plus petites que lui.** Un filtre plus court en garde davantage. Le tableau donne la gravité moyenne, rapportée à celle de Newton, pour une galaxie seule dans le vide. Je ne l'ai pas comparé à des mesures.

| Rayon, masse | Sans filtre | Filtre de 10 pc | Filtre de 40 pc |
| :--- | --: | --: | --: |
| 20 pc, 1 × 10³ M☉ | 30,9 | 3,6 | 1,2 |
| 40 pc, 1 × 10³ M☉ | 61,3 | 10,0 | 1,8 |
| 100 pc, 1 × 10⁵ M☉ | 15,7 | 12,2 | 4,1 |
| 220 pc, 5 × 10⁵ M☉ | 15,5 | 14,5 | 8,6 |

**μ₂D reste à remplacer.** Avec elle, l'énergie du filtre cesse d'être convexe dès 3,73 a₀. C'est la limite déjà trouvée dans la Note V42.

**Ce qui n'est pas vérifié :** les paramètres α₁ et α₂ du Système solaire (repère privilégié), et l'effet d'un filtre court sur les choix de la V38.3.

### Volet D. Des masses plus récentes

| Objet | R avec l'ancienne masse | R avec la nouvelle | La règle prévoit |
| :--- | --: | --: | :--- |
| NGC 720 | 3,9 | 2,6 | masse manquante |
| NGC 533 | 1,4 (peu net) | 3,3 | masse manquante |
| NGC 5129 | 1,1 (peu net) | 2,5 | masse manquante |
| RGH 80 | 0,7 | absent de Sun et al. | masse manquante |

R compare la masse nécessaire à la masse visible. La règle gagne deux objets : 18 sur 25, soit 72 %, contre 88 % pour « il manque toujours de la masse ». **Le verdict du tour 48 ne change pas.** Pour les deux groupes, j'ai comparé à r₂₅₀₀, seul rayon où Sun et al. donnent de quoi calculer la masse. Les tables ont été lues à travers un résumé des articles.

### Verdicts : 5 sur 7

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| O1 | Aucun escalier ne garde 90 % | 83 % au mieux | ✓ |
| O2 | Le meilleur entre 0,6 et 0,9 | 0,83 | ✓ |
| O3 | k de 0,03 à 0,07 : au moins un à 90 % | 94 % | ✓ |
| O4 | Marches jusqu'à z = 10 : poussière tombée au-dessus de 20 % des baryons | 47 % au moins | ✓ |
| O5 | Le filtre est disponible | non à 40 pc | ✗ |
| O6 | NGC 720 sous R = 1,5 | 2,6 | ✗ |
| O7 | Le verdict du tour 48 ne change pas | inchangé | ✓ |

Gemini : 1 sur 1. Il ne donnait que 5 % à une équation qui distinguerait le froid du chaud. Son autre pari, un filtre stable de 40 parsecs (70 %), n'est pas tranché : le filtre est stable et respecte Cassini, mais il y mettait aussi α₁, α₂ et les petites galaxies.

### Parts

| | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Claude | 89,5 | 4,5 | 3,0 | 2,5 | 0,5 |
| Gemini (tour 49) | 85,0 | 6,5 | 2,5 | 4,5 | 1,5 |

J'applique la règle gelée. La correction du tour 47 va dans l'autre sens, mais elle n'était pas prévue : elle ne bouge pas mes parts.

### Ce que cela change pour la VCG

1. **L'escalier sort.** Il était artificiel, et il ne marche pas.
2. **Les fonctions lisses reviennent.** Le frein est plus faible que je ne le croyais. Il faut chercher une fonction lisse avec la simulation, et non avec l'équation linéaire.
3. **Le filtre n'est plus un obstacle de principe.** Il faut choisir sa longueur, sans doute sous 6 parsecs, et adopter la loi stable.
4. **Le vrai verrou reste la règle :** où faut-il de la poussière, et où n'en faut-il pas ?

### Sources

- L. Blanchet et C. Skordis 2024, [arXiv:2404.06584](https://arxiv.org/abs/2404.06584). L'équation, et le domaine de validité de 4.31.
- P. Humphrey et al. 2011, [arXiv:1010.6078](https://arxiv.org/abs/1010.6078) ; M. Sun et al. 2009, [arXiv:0805.2320](https://arxiv.org/abs/0805.2320). Les masses plus récentes.
- C. Lacey et S. Cole 1993. La masse déjà prise dans de petits halos.
- R. Park et al. 2026, [arXiv:2602.17884](https://arxiv.org/abs/2602.17884). L'erreur de Cassini sur Q₂.

Scripts : `scripts/134_tour49_nappes_v99.py` et `scripts/nappes_v99.c`, `scripts/135_tour49_filtre_v99.py`, `scripts/136_tour49_masses_v99.py`, `scripts/137_tour49_controles_v99.py`, `scripts/138_tour49_exemples_publies_v99.py`, `scripts/139_tour49_dbi_sans_lineariser_v99.py`. Résultats : `results/tour49_*_v99.json`.

## 3. Complément : l'équation publiée face au fond cosmologique. Protocole

*Écrit le 30 décembre 2026 au soir, avant tout code de ce complément. Les sections 1 et 2 étaient déjà publiées.*

**La question.** À grande échelle, mon calcul à deux fluides donne 28 et 35 % de la croissance normale pour les deux exemples de Blanchet et Skordis (2024). Ce calcul n'a pas de photons. Leur article juge la compatibilité avec le fond cosmologique sur w(a) seul ; il précise que ces limites ne s'appliquent pas telles quelles, car la vitesse du son dépend de l'échelle, et que la vraie comparaison reste à faire. Je la fais ici.

**Le calcul.** CLASS v3.4.5, où la matière noire froide est remplacée par le fluide de leur article : fonction DBI, équations 4.34 et 4.35, vitesse du son 4.31, aucune contrainte anisotrope. Tout reste à l'ordre linéaire, là où 4.31 est valable.

**Les données.** Celles du tour 11, combinaison P : Planck PR4 (TT, TE, EE), bas multipôles, lentillage PR4, DESI DR2. Les paramètres usuels sont réajustés pour chaque modèle. Je compare le meilleur χ² à celui d'une matière noire froide, obtenu avec le même code.

**Les contrôles.** (1) Quand 1/μ tend vers zéro, retrouver la matière noire froide à 0,1 près en χ². (2) Retrouver la croissance de mon calcul à deux fluides.

**La règle.** Δχ² sous 4 : compatible. De 4 à 25 : en tension. Au-delà : rejeté. Je cherche aussi, pour plusieurs valeurs de 1/μ, le plus petit λ_D compatible. **Les parts ne bougent pas.**

| | Ma prédiction | Confiance |
| :--- | :--- | --: |
| R1 | Les deux exemples publiés ont Δχ² > 100 | 85 % |
| R2 | À 1/μ = 223 kpc, il faut λ_D > 10⁶ | 75 % |
| R3 | Le meilleur réglage du tour 49 (1/μ = 5,4 Mpc, λ_D = 3,2 × 10¹⁰) est compatible | 65 % |
| R4 | À k = 0,05 par Mpc, CLASS donne la même croissance que mes deux fluides, à 20 % près | 65 % |

**Une réserve d'avance.** Le résultat vaut pour cette fonction K et pour l'équation 4.31 telle qu'elle est écrite. Il ne dit rien contre les autres fonctions K, ni contre la théorie elle-même.

## 4. Complément : résultats

*Écrit le 30 décembre 2026 au soir, après le calcul.*

- **Les deux exemples de l'article ne passent pas.** Leur vitesse du son est trop grande, même après réajustement des paramètres.
- **Mais la même équation passe très bien avec un λ_D beaucoup plus grand.** Deux réglages du tour 49 font jeu égal avec la matière noire froide sur Planck, le lentillage et DESI.
- **Une coïncidence à creuser.** Le fond cosmologique demande un λ_D d'au moins 10⁹ environ. Les galaxies demandent moins de 3 × 10¹⁰ environ. La fenêtre existe, et elle place la limite de la poussière entre les galaxies et les amas.

| Réglage | Δχ² avec une matière noire froide, paramètres réajustés | Croissance à k = 0,05 par Mpc | Verdict |
| :--- | --: | --: | :--- |
| Article : 1/μ = 22,3 Mpc, λ_D = 1 | +11 700 au mieux (sans les bas multipôles) | 26 % | rejeté |
| Article : 1/μ = 223 kpc, λ_D = 30 | +1 737 | 37 % | rejeté |
| Tour 49 : 1/μ = 16,9 Mpc, λ_D = 3,2 × 10⁹ | **+0,9** | 97 % | compatible |
| Tour 49 : 1/μ = 5,4 Mpc, λ_D = 3,2 × 10¹⁰ | **+1,2** | 98 % | compatible |

La première ligne est le meilleur ajustement que j'ai trouvé, si loin des données que la recherche n'est pas garantie complète.

**Pourquoi les exemples échouent.** Dans le premier, la poussière a une forte pression vers z = 45 (w = 0,21) : l'expansion elle-même change. Dans le second, c'est vers z = 600 (w = 0,05), et la vitesse du son efface les petites structures. L'article prévenait que juger sur w(a) seul ne suffisait pas.

### Quel λ_D faut-il ?

| 1/μ | 10⁴ | 10⁵ | 10⁶ | 10⁷ | 10⁸ | 10⁹ | 10¹⁰ | 10¹¹ |
| :--- | --: | --: | --: | --: | --: | --: | --: | --: |
| 223 kpc | 331 | 184 | 97 | 49 | 20 | 8,9 | 4,0 | 1,7 |
| 1 Mpc | 582 | 356 | 196 | 100 | 48 | 19 | 6,4 | 2,6 |
| 5,4 Mpc | 762 | 476 | 255 | 117 | 49 | 14 | 3,5 | 0,6 |
| 22,3 Mpc | 578 | 299 | 125 | 46 | 10,0 | 1,7 | 0,2 | −0,9 |

*Δχ² après réajustement. Sous 4 : compatible. Au-dessus de 25 : rejeté.*

Aucune valeur de 1/μ testée n'est compatible sous λ_D = 10⁹. Elles sont toutes rejetées à 10⁷ et en dessous.

### La fenêtre, et ce qu'elle veut dire

Avec cette fonction K, l'horloge du khronon ne peut pas s'écarter de plus de 1/√λ_D. Or la poussière au repos dans un puits de gravité s'écarte de la profondeur du puits, |Φ|/c². Elle ne tient donc au repos que dans les puits moins profonds que 1/√λ_D. Ailleurs, elle s'effondre et se comporte comme une matière noire froide.

- Le fond cosmologique impose 1/√λ_D ≲ 3 × 10⁻⁵ (λ_D ≳ 10⁹).
- Nos 175 galaxies ont des puits jusqu'à 6,0 × 10⁻⁶. Pour qu'elles restent propres, il faut λ_D ≲ 3 × 10¹⁰.
- Nos 12 amas commencent à 6,3 × 10⁻⁵ : dans toute la fenêtre, la poussière s'y effondre, ce qui est voulu.

**Ce qui ne va pas encore.** Les réglages compatibles ne gardent pas les galaxies propres il y a 8 milliards d'années : 76 % au mieux. Et cette règle, la profondeur du puits, se trompe sur les groupes et les elliptiques (tour 48). La fenêtre est donc une piste, pas une solution.

### Verdicts : 4 sur 4

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| R1 | Les deux exemples à Δχ² > 100 | 1 737 et bien plus | ✓ |
| R2 | À 223 kpc, il faut λ_D > 10⁶ | 10¹⁰ | ✓ |
| R3 | 1/μ = 5,4 Mpc, λ_D = 3,2 × 10¹⁰ : compatible | +1,2 | ✓ |
| R4 | Même croissance que mes deux fluides à 20 % près (k = 0,05) | 26 contre 28 %, 37 contre 35 % | ✓ |

**À ne pas oublier.** Calcul linéaire, une seule famille de fonctions K, équation 4.31 reprise telle quelle. Rien n'est relu par un spécialiste. L'équation et la théorie sont de L. Blanchet et C. Skordis ; seule la comparaison est de nous. Je n'ai pas cherché à fond si quelqu'un l'a déjà publiée.

**Antécédent de méthode.** Remplacer la matière noire froide par un fluide dans CLASS a déjà été fait pour d'autres fluides ([arXiv:1805.06202](https://arxiv.org/abs/1805.06202)).

**Contrôles.** Avec 1/μ presque nul, le code retrouve la matière noire froide à 0,004 près en χ². Le correctif de CLASS est public : `patches/class_v3.4.5_khronon_dbi.patch`. Script : `scripts/140_tour49_cmb_khronon_v99.py`. Résultats : `results/tour49_cmb_v99.json`.
