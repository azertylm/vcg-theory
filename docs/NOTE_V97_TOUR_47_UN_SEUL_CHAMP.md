# Note V97 — Tour 47 : la VCG avec un seul champ

[← V96](NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V98 →](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini a relu les équations de départ avant ce protocole.*

> **Corrigé au tour 49 ([V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md)).** Ce tour utilisait une équation linéaire jusqu'à aujourd'hui, hors de son domaine. Sans linéariser, 11 réglages passent au lieu de 3, et 2 gardent les galaxies propres depuis z = 0,5. Les facteurs 11 et 42 des exemples publiés sont retirés.

## 1. Protocole et engagements avant le calcul

*Écrit le 29 décembre 2026, avant tout code du tour 47.*

**La question.** La VCG à deux phases est bloquée (Note V86). Peut-on la remplacer par un seul champ de temps, sans interrupteur ? Je teste l'équation la plus simple de ce type contre les cinq conditions fixées au tour 36.

### L'équation

C'est celle de Blanchet et Skordis (2024, arXiv:2404.06584 ; 2025, arXiv:2507.00912). Elle n'est pas de nous.

```math
S=\frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,\big[R-2\mathcal J(\mathcal Y)+2\mathcal K(\mathcal Q)\big]+S_{\rm matière}
```

- **Q** dit à quelle vitesse le temps du khronon s'écoule. **K(Q)** est son énergie : c'est elle qui fait la poussière.
- **Y** mesure l'accélération du khronon. **J(Y)** fait la loi de gravité des galaxies. Je garde μ₂D, avec a₀ = 0,77 × 10⁻¹⁰ m/s².

Je note s = Q − 1 et f(s) = dK/dQ. Trois conséquences suffisent :

1. **Dans l'Univers,** f = I₀/a³, avec I₀ = 3 Ω_d H₀²/c². La poussière se dilue comme de la matière.
2. **Autour d'une galaxie au repos,** s = q − Φ/c², où Φ est le potentiel. La densité de poussière vaut c² f(s)/(8πG).
3. **Pour les petites ondulations,** la vitesse du son est celle de leur équation 4.31 :

```math
c_s^2=c_{\rm ad}^2\left[1+\frac{c_{\rm ad}^2k^2}{4\pi Ga^2\rho(1+w)}\right]^{-1}
```

### Ce que cela change pour la VCG

**La règle de phase sort de l'équation, sans rien ajouter.** Le point 2 dit que la quantité de poussière ne dépend que d'une chose : **la profondeur du puits de gravité.** Puits peu profond (une galaxie) : presque pas de poussière, la loi de type MOND domine. Puits profond (un amas) : beaucoup de poussière. Le moratoire du tour 31 l'autorise, car rien n'est choisi à la main.

L'idée d'une gravité qui dépend de la profondeur du puits existe déjà : EMOND (Zhao et Famaey 2012 ; Hodson et Zhao 2017). Des équations voisines ont été testées sur le lentillage (Mistele et al. 2023) et sur des amas simplifiés (Durakovic et Skordis 2023).

### Le point qui m'inquiète

Quand k est grand, la formule 4.31 donne c_s² k²/a² → 4πGρ. **La pression annule alors exactement le poids de la poussière sur elle-même : elle cesse de s'agglomérer.** En général, avec |J_Y| compris entre 0 (forte gravité) et 1 (faible gravité) :

```math
r=\frac{\text{pression}}{\text{poids}}=\frac{k^2}{a^2\mu_{\rm eff}^2+|\mathcal J_{\mathcal Y}|\,k^2},\qquad \mu_{\rm eff}^2=\tfrac12\,\mathcal K''
```

Pour que les galaxies et les amas se forment, il faut r petit. Donc K″ grand. Or K″ grand met beaucoup de poussière dans les galaxies. **Les deux exigences se heurtent.** Les auteurs écrivent qu'ils laissent la comparaison complète aux données pour plus tard. Je n'ai pas trouvé ce calcul publié.

### Ce que je calcule

**A. La fonction K.** Officielle : celle des auteurs, dite DBI, à deux nombres :

```math
\mathcal K=\frac{2\mu^2}{\lambda}\left[1-\sqrt{1-\lambda(\mathcal Q-1)^2}\right]
```

1/μ est une longueur, et s_max = 1/√λ est la profondeur au-delà de laquelle la poussière ne peut plus tenir au repos. Grille : 1/μ de 10 kpc à 30 Mpc, s_max de 10⁻⁷ à 1. Contrôles prévus : une loi de puissance f ∝ (1 + d/d₀)ⁿ, et une « marche », la forme la plus favorable que j'imagine.

**B. La croissance des structures.** Deux fluides, poussière et baryons, de a = 3 × 10⁻⁵ à aujourd'hui, comparés à une matière noire froide dans le même calcul. T(k) est le rapport des amplitudes aujourd'hui. J_Y suit l'accélération moyenne de l'Univers à chaque époque ; contrôles avec J_Y = −1 et J_Y = 0.

**C. Les galaxies.** Les 145 galaxies de SPARC, avec Υ = 0,5 et 0,7. La poussière forme une atmosphère au repos. Sa masse est limitée à celle du halo que la galaxie aurait dans ΛCDM (Moster 2013). Champ externe de 0,03 × 1,2 × 10⁻¹⁰ m/s², comme au tour 15.

**D. Les amas.** Les 12 amas X-COP du tour 15. Même atmosphère, comparée à la masse qui manque à la loi μ₂D à R₅₀₀ et à 0,2 R₅₀₀.

**E. Les deux exemples des auteurs :** 1/μ = 22,3 Mpc avec λ = 1, et 1/μ = 223 kpc avec λ = 30.

**F. Les nombres de Gemini :** pour 1/μ = 1 Mpc et une galaxie à 150 km/s, un effet d'au plus 1 % à 20 kpc et de 15 à 50 % à 100 kpc.

### Les critères

| | Critère |
| :--- | :--- |
| **Galaxies** | La poussière change la gravité de 10 % au plus au dernier point mesuré, dans au moins 90 % des galaxies |
| **Croissance, grande échelle** | T ≥ 0,9 à k = 0,2 par Mpc, et une densité de poussière qui ne s'écarte pas de a⁻³ de plus de 2 % depuis a = 10⁻³ |
| **Croissance, petite échelle** | T ≥ 0,5 à k = 1 par Mpc |
| **Amas** | L'atmosphère au repos fournit de 70 à 150 % de la masse manquante à R₅₀₀, dans au moins 10 amas sur 12 |

### Le verdict

| Résultat | Condition | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- | :--- |
| **Fenêtre large** | Au moins trois points voisins de la grille passent les quatre critères | 85,0 / 9,0 / 3,0 / 2,5 / 0,5 |
| **Fenêtre étroite** | Au moins un point passe « galaxies » et « grande échelle », mais pas de fenêtre large | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |
| **Pas de fenêtre** | Aucun point ne passe les deux | 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |

**Ce que dirait un échec :** cette famille de fonctions, avec une poussière au repos, ne suffit pas. Pas que toute théorie à un seul champ est fausse. **Ce que dirait une réussite :** la VCG a une nouvelle base de travail, empruntée à des équations déjà publiées. Pas qu'elle est vraie.

Les cinq conditions du tour 36 seront notées une par une, au meilleur point de la grille : celui qui passe « galaxies » et a le plus grand T à k = 0,2 par Mpc.

### Ce que je sais déjà

J'ai fait des estimations à la main avant d'écrire ces lignes. Elles donnent une fenêtre très étroite, ou nulle, vers 1/μ = 200 kpc et s_max = 4 × 10⁻⁶. Pour les deux exemples des auteurs, elles donnent une croissance bien trop faible. Mes prédictions ne sont donc pas naïves.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| M1 | Les deux exemples des auteurs : T < 0,3 à k = 0,2 par Mpc | 80 % |
| M2 | Au moins un point DBI passe « galaxies » et « grande échelle » | 60 % |
| M3 | Aucun point DBI ne passe « galaxies » et « petite échelle » | 75 % |
| M4 | Aucun point ne passe « galaxies » et « amas » | 65 % |
| M5 | La marche passe « galaxies » et « petite échelle » | 50 % |
| M6 | Verdict : fenêtre étroite | 55 % |
| M7 | Gemini : l'effet à 20 kpc est bien sous 1 % | 80 % |
| M8 | Gemini : l'effet à 100 kpc est entre 15 et 50 % de la masse des baryons | 55 % |

## 2. Résultats

*Écrit le 30 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Une fenêtre existe, mais elle est étroite.** Sur 435 versions testées, 3 passent les galaxies et la croissance à grande échelle. Aucune ne passe les quatre critères. Verdict gelé : **fenêtre étroite**, parts inchangées.
- **Pour la première fois, la règle de phase sort de l'équation : c'est la profondeur du puits de gravité.** Les 175 galaxies et les 12 amas de nos listes se séparent d'un facteur 11 sur ce seul nombre \*.
- **Mais la fenêtre ne tient que pour aujourd'hui.** \* Il y a 8 milliards d'années (z = 1), le meilleur modèle ne tient plus la poussière au repos que dans 15 % des galaxies. Elle y serait donc tombée, et elle y serait encore.
- **Les deux exemples donnés par les auteurs de l'équation** laissent grandir les structures 11 et 42 fois trop peu dans mon calcul. Leur article laisse cette comparaison pour plus tard.
- **J'avais oublié une condition : le Système solaire.** Cette équation n'a pas de filtre, et sans filtre la loi μ₂D est exclue par Cassini (Note V45).

### Les quatre critères

| Critère | Versions qui passent, sur 435 |
| :--- | --: |
| Galaxies | 169 |
| Croissance, grande échelle | 126 |
| Croissance, petite échelle | 132 |
| Amas au repos | 1 |
| Galaxies **et** grande échelle | **3** |
| Galaxies et petite échelle | 18 |
| Galaxies et amas | 1 |
| Les quatre | 0 |

Le meilleur point : 1/μ = 30 Mpc et s_max = 1,8 × 10⁻⁵. La poussière y change la gravité de moins de 10 % dans 98 % des galaxies, et les structures grandissent à 94 % de la normale à k = 0,2 par Mpc, 82 % à k = 1. Dans les 12 amas, la poussière ne peut pas tenir au repos : elle s'effondre.

Le seul point qui passe « galaxies » et « amas » (1/μ = 3 Mpc, s_max = 10⁻⁴) ne laisse grandir les structures qu'à 46 %, et il ne fournit que 2 % de la masse manquante au centre des amas.

**Ce que cela veut dire.** Dans un puits peu profond, la pression du khronon porte la poussière, qui reste diffuse : la loi de type MOND règne. Dans un puits trop profond pour elle, plus rien ne la porte : elle coule et se comporte comme une matière noire. C'est le partage que la VCG cherchait depuis le tour 14. EMOND reposait déjà sur une idée voisine.

### La profondeur des puits \*

![Profondeur des puits de gravité de 175 galaxies et de 12 amas](img/puits_fr.png)

- La galaxie la plus profonde est à 6,0 × 10⁻⁶ c², l'amas le moins profond à 6,3 × 10⁻⁵ c².
- **Ce n'est pas un test réussi.** Les groupes de galaxies et les grandes elliptiques tombent entre les deux, et ils ne sont pas dans ces listes.
- **Un point contre la règle est déjà connu.** Les petits satellites de la Voie lactée sont dans un puits peu profond. La règle leur donne la loi μ₂D, qui échoue sur eux (Note V67).

### Le problème du passé \*

Quand l'Univers était plus dense, la poussière était déjà presque au maximum de ce que la pression peut porter. La profondeur tenue était alors bien plus petite.

| Les galaxies tiennent la poussière au repos depuis… | Versions à moins de 10 % de perte de croissance | Meilleure croissance à k = 0,2 |
| :--- | --: | --: |
| aujourd'hui seulement | 147 | 96,0 % |
| 5 milliards d'années (z = 0,5) | 0 | 89,6 % |
| 8 milliards d'années (z = 1) | 0 | 83,5 % |
| 10 milliards d'années (z = 2) | 0 | 76,5 % |

Je suppose les mêmes étoiles et le même gaz à chaque époque. La grille est ici plus large et plus fine (3 577 versions, jusqu'à 1/μ = 3 000 Mpc). **La fenêtre se ferme dès que l'on demande aux galaxies d'avoir été calmes il y a 5 milliards d'années.** Or les grandes spirales sont plus vieilles que cela.

### Une autre fonction K : la marche

La forme « marche » était prévue au protocole. La poussière n'y a presque pas de pression, sauf à une densité précise, où elle refuse de se comprimer davantage. Elle passe les galaxies et les deux critères de croissance (3 cas sur 15). La loi de puissance n'y arrive jamais (0 sur 27).

\* Avec des marches plus douces (densité 10 à 100 fois la moyenne, profondeur 2 × 10⁻⁵), 100 % des galaxies passent, et elles tiennent depuis z = 2 au moins. **Mais la poussière doit bien aller quelque part :** elle s'accumule autour des galaxies, sous la loi MOND. La vitesse à 400 kpc devient 1,36 à 2,41 fois celle des baryons seuls. Le lentillage mesure des vitesses à peu près plates à ces distances. Je ne l'ai pas ajusté ici, mais c'est mal parti.

**La leçon commune :** pour que les structures grandissent, la poussière doit s'agglomérer. Pour que MOND règne dans les galaxies, elle ne doit pas s'y agglomérer. Une seule fonction K peut déplacer ce conflit, pas le supprimer.

### Les deux exemples publiés

| | 1/μ = 22,3 Mpc, λ = 1 | 1/μ = 223 kpc, λ = 30 |
| :--- | --: | --: |
| Croissance à k = 0,2 par Mpc | 8,7 % | 2,4 % |
| La même, en supposant J_Y = −1 partout | 22 % | 14 % |
| Densité de poussière à z = 1 100, rapportée à aujourd'hui, une fois la dilution retirée \* | 2,00 | 1,16 |
| Pression maximale, w \* | 0,21 vers z = 45 | 0,05 vers z = 602 |

**À prendre avec prudence.** Mon calcul est simplifié : deux fluides, sans photons, sans rayonnement fossile. Il utilise la formule 4.31 de l'article telle quelle. Un code complet pourrait changer les nombres, sans doute pas un facteur 10. L'article dit lui-même que la comparaison complète reste à faire.

### Les cinq conditions du tour 36, plus une

| | Condition | V38.3 | Un seul champ | Pourquoi |
| :-: | :--- | :-: | :-: | :--- |
| 1 | Bonne gravité sur toute la courbe des galaxies | ✅ | 🟡 | Vrai aujourd'hui, faux dans le passé, sauf avec une fonction K faite exprès |
| 2 | Assez de matière noire dans les amas | 🟡 | 🟡 | La poussière y coule, comme il faut. Mais un fluide à un seul flot forme des plis, et rien ne dit ce qui suit |
| 3 | Pas d'emballement dans les vides | ❌ | ✅ | Il n'y a plus de paroi qui puisse avancer |
| 4 | Bilan d'énergie positif | ❌ | 🟡 | Plus d'expulsion à payer. Restent une instabilité aux échelles plus grandes que 1/μ, jugée sans danger par les auteurs, et celle de μ₂D (Note V42) |
| 5 | Savoir où est la poussière | ❌ | ❌ | Dans les galaxies, ou en couronne autour : les deux gênent |
| 6 | Respecter le Système solaire | ✅ | ❌ | Il faut remettre un filtre dans l'équation |

**C'est mieux que la V38.3 sur les points qui la bloquaient, mais ce n'est pas une nouvelle VCG.** C'est une base de travail, empruntée à des équations publiées.

### Solidité du calcul \*

- Pas de temps et de rayon doublés : aucun changement (0,941 et 97,7 %).
- Champ externe trois fois plus faible : 96,6 % des galaxies au lieu de 97,7 %. L'un des trois points passe alors sous 90 %.
- **Le point fragile est J_Y.** Avec J_Y = 0, la croissance du meilleur point tombe de 94 % à 82 %, et la fenêtre disparaît. Ma valeur suit l'accélération moyenne de l'Univers ; c'est une approximation.
- Les galaxies sont les 175 du tour 27, et non 145 comme je l'avais écrit dans le protocole.

### Les nombres de Gemini

Pour 1/μ = 1 Mpc et 150 km/s, poussière rapportée aux baryons :

| | Gemini | Mon calcul | Sans le poids de la poussière sur elle-même \* |
| :--- | --: | --: | --: |
| À 20 kpc | 1 % au plus | 1,6 % | 0,1 % |
| À 100 kpc | 15 à 50 % | 195 % | 8 % |

À cette valeur de μ, la poussière pèse assez pour creuser son propre puits, ce qui multiplie l'effet. Son autre point est juste : avec une fonction K simple, l'Univers jeune demande μ bien plus grand que 40 par Mpc. L'article donne même environ 4 500 par Mpc.

### Verdicts : 4 sur 8

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| M1 | Exemples publiés : T < 0,3 | 0,087 et 0,024 | ✓ |
| M2 | Un point DBI passe galaxies et grande échelle | 3 points | ✓ |
| M3 | Aucun ne passe galaxies et petite échelle | 18 points | ✗ |
| M4 | Aucun ne passe galaxies et amas | 1 point | ✗ |
| M5 | La marche passe galaxies et petite échelle | 3 cas sur 15 | ✓ |
| M6 | Fenêtre étroite | fenêtre étroite | ✓ |
| M7 | Effet à 20 kpc bien sous 1 % | 1,6 % | ✗ |
| M8 | Effet à 100 kpc entre 15 et 50 % | 195 % | ✗ |

Gemini : 1 sur 3 (la contrainte sur μ). J'avais mal situé la fenêtre : je l'attendais vers 1/μ = 200 kpc, elle est au-delà de 9 Mpc.

### Parts

| | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Claude | 88,0 | 6,0 | 3,0 | 2,5 | 0,5 |
| Gemini (tour 45) | 91,0 | 0,7 | 3,0 | 5,3 | — |

La règle gelée dit « inchangé ». Je l'applique, même si le contrôle sur le passé des galaxies me rend plus prudent.

### La suite

1. **Tester la règle de la profondeur là où elle peut échouer :** groupes de galaxies, grandes elliptiques, satellites. Le protocole devra être écrit avant de regarder leurs vitesses.
2. **Chercher ce qui peut vider une galaxie de sa poussière entre z = 2 et aujourd'hui,** ou montrer que c'est impossible pour toute fonction K.
3. **Remettre un filtre** pour le Système solaire.

### Sources

- L. Blanchet et C. Skordis 2024, [arXiv:2404.06584](https://arxiv.org/abs/2404.06584) ; 2025, [arXiv:2507.00912](https://arxiv.org/abs/2507.00912). L'action, l'équation statique et la vitesse du son.
- T. Mistele, S. McGaugh et S. Hossenfelder 2023, [arXiv:2301.03499](https://arxiv.org/abs/2301.03499). Une équation voisine face au lentillage.
- A. Durakovic et C. Skordis 2023, [arXiv:2312.00889](https://arxiv.org/abs/2312.00889). La même face à des amas simplifiés.
- A. Hodson et H. Zhao 2017, [arXiv:1703.03463](https://arxiv.org/abs/1703.03463). EMOND, une loi qui dépend de la profondeur du puits.

Scripts : `scripts/129_tour47_un_champ_v97.py`, `scripts/130_tour47_controles_v97.py`. Résultats : `results/tour47_*_v97.json`.
