# Note V98 — Tour 48 : une preuve d'impossibilité, et la règle de la profondeur face aux groupes

[← V97](NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V99 →](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini a proposé la preuve et les données.*

> **Corrigé au tour 49 ([V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md)).** Les escaliers du volet A ne tiennent pas avec de vraies structures : au mieux 83 % de leur taille, pas 97,5 %. Le verdict sur la règle de la profondeur ne change pas avec des masses plus récentes.

## 1. Protocole et engagements avant le calcul

*Écrit le 30 décembre 2026, avant tout code du tour 48.*

**Deux questions.** Gemini dit avoir démontré qu'aucune fonction K ne peut sauver la VCG à un seul champ. Est-ce vrai ? Et la règle de la profondeur classe-t-elle bien des objets qu'elle n'a jamais vus, les groupes de galaxies et les elliptiques ?

### Volet A. La preuve de Gemini

Son argument, en trois lignes :

1. La densité de poussière croît avec s. Descendre dans un puits de gravité ou remonter dans le passé, c'est donc aller dans le même sens.
2. Pour garder 90 % de la croissance à k = 0,2 par Mpc, il faudrait K″ ≥ 2 (1+z)² k_req² **à toute époque**, avec k_req de 0,4 à 0,6 par Mpc. Alors s ne bouge que de 4,8 × 10⁻⁷ entre z = 2 et aujourd'hui, et une galaxie se remplit.
3. Une fonction avec une seule marche peut tenir une galaxie, mais elle entasse la poussière à 400 kpc.

**Le point faible que je vois.** « À toute époque » est trop fort. La croissance s'additionne sur des milliards d'années : elle supporte une interruption brève. Le meilleur modèle du tour 47 le montre peut-être déjà.

**Mon contre-exemple candidat : l'escalier.** Au lieu d'une marche, plusieurs, serrées les unes contre les autres. Entre deux marches, la poussière n'a presque pas de pression et les structures grandissent. Sur une marche, la croissance s'arrête, mais très peu de temps. À chaque époque, la marche suivante empêche la poussière de se tasser dans les galaxies au-delà de quelques fois la densité moyenne.

```math
s(\rho)=s_{\rm base}(\rho)+\sum_{j=0}^{N}\frac{d}{1+(X^{\,j+1/2}\bar\rho_0/\rho)^{4/w}}
```

Grille : espacement X de 1,2, 1,5, 2 et 3 ; hauteur d de 3 × 10⁻⁶, 6 × 10⁻⁶, 10⁻⁵ et 3 × 10⁻⁵ ; largeur w de 0,01, 0,03, 0,1 et 0,3. Les marches s'arrêtent à la densité de z = 2, plus une.

**Les critères sont ceux que Gemini demande, et rien de plus :**

| | Critère |
| :--- | :--- |
| **Croissance** | T ≥ 0,9 à k = 0,2 par Mpc, T ≥ 0,5 à k = 1, densité à moins de 2 % de a⁻³ |
| **Galaxies, aujourd'hui et avant** | À z = 0, 0,5, 1 et 2, la poussière change la gravité de 10 % au plus au dernier point mesuré, dans au moins 90 % des 175 galaxies |
| **Loin des galaxies** | À 400 kpc, vitesse au plus 1,10 fois celle des baryons seuls (médiane, étoiles de 3 à 10 × 10¹⁰ M☉), à z = 0 et 0,25 |

**Ce que dirait une réussite :** la preuve est fausse, une telle fonction existe. Pas qu'elle est naturelle : dix marches réglées à la main ne sont pas une théorie. **Contrôles prévus :** J_Y = 0 et −1 ; des marches jusqu'à z = 10.

### Volet B. La règle de la profondeur, sur des objets nouveaux

**La règle, sans aucun réglage nouveau.** Dans le meilleur modèle du tour 47, la poussière tient au repos dans un puits d'au plus **5,1 × 10⁻⁶ c²**. Au-delà, elle s'effondre : l'objet doit montrer une masse invisible que la loi μ₂D n'explique pas. En deçà, μ₂D doit suffire.

**Les objets (32) :**

| Jeu | Objets | Source |
| :--- | :--- | :--- |
| Groupes | Les 16 groupes de Gastaldello et al. 2007 | arXiv:astro-ph/0610134 |
| Elliptiques en rayons X | NGC 720, NGC 4125, NGC 4261, NGC 6482 | Humphrey et al. 2006, arXiv:astro-ph/0601301 |
| Elliptiques et lenticulaires, amas globulaires | Les 12 de Bílek et al. 2019 qui ne sont pas dans un amas de galaxies | arXiv:1903.05659 |

Les 5 galaxies d'amas de Bílek sont hors score : il faudrait la profondeur de leur amas. NGC 1407, 4472 et 4649 de Humphrey servent de contrôle.

**La profondeur** est calculée avec les baryons seuls et μ₂D, du centre à 5 Mpc, avec le même champ externe qu'au tour 47. Étoiles : profil de Hernquist, Υ_K = 0,8 en bande K, ou le bas de la fourchette de Bílek en bande B (IMF de Kroupa). Groupes : autant d'étoiles dans les autres galaxies que dans la centrale, réparties comme le gaz ; gaz en loi de puissance, d'exposant 1,4 si l'article ne donne pas de rayon intermédiaire.

**La mesure.** Au rayon r_m, je calcule

```math
R=\frac{g\,\mu_{2D}(g/a_0)}{g_{\rm baryons}}
```

R = 1 : μ₂D suffit. R > 1,5 : il manque de la masse. Rayon r_m : r_out pour les groupes, 10 rayons effectifs pour les elliptiques en rayons X, la moitié du rayon du dernier amas globulaire pour Bílek. Erreur sur ln R : 0,23 pour les étoiles et 15 % sur la masse totale, propagés. Un objet est **décidé** si R s'écarte de 1,5 de plus d'une erreur.

**L'ordre des opérations.** Les phases prédites sont poussées sur GitHub avant que je calcule un seul R.

| Résultat | Condition (objets décidés, au moins 12) | Particules / hybride / MOND / trous noirs du Big Bang / autre |
| :--- | :--- | :--- |
| **Réussite** | Au moins 80 % bien classés, au moins 60 % dans chaque classe, et mieux que « tout en φ = 0 » et « tout en φ = 1 » | 87,0 / 7,0 / 3,0 / 2,5 / 0,5 |
| **Échec** | Moins de 65 % bien classés, ou pas mieux que la meilleure des deux réponses uniformes | 89,0 / 5,0 / 3,0 / 2,5 / 0,5 |
| **Indécis** | Le reste | inchangé : 88,0 / 6,0 / 3,0 / 2,5 / 0,5 |

**Contrôles prévus :** Υ × 0,75 et × 1,5 ; exposant du gaz 1,1 et 1,7 ; pas d'étoiles hors de la galaxie centrale, ou trois fois plus ; loi de McGaugh ; tous les objets, même indécis. Et une question sans seuil : la profondeur **range**-t-elle mieux les objets que la masse de baryons seule ? (aire sous la courbe, 0,5 = hasard, 1 = parfait).

### Volet C. Les filaments

Gemini objecte que les grandes structures ont des puits plus profonds (10⁻⁵ c²) que ceux des galaxies. Deux galaxies identiques auraient alors des phases différentes selon leur adresse.

**Mon idée :** la poussière ne ressent un grand puits que si sa pression l'y équilibre. Sinon elle y tombe, et s ne change pas. La part ressentie est le rapport r du tour 47, pression sur poids. Je calcule donc le décalage typique de s, r(k) |Φ(k)|, sommé sur les échelles de 0,003 à 0,3 par Mpc, et je le compare aux 5,1 × 10⁻⁶ que la poussière peut tenir.

### Ce que je sais déjà

- Angus, Famaey et Buote (2008, arXiv:0709.0108) ont montré qu'il manque de la masse à MOND dans des groupes, dont la plupart des miens. Milgrom (2012, arXiv:1205.1308) a montré que NGC 720 et NGC 1521 suivent MOND.
- J'ai estimé les profondeurs à la main : groupes vers 10⁻⁵ c², petites elliptiques vers 4 × 10⁻⁶, grandes elliptiques isolées de 6 à 10 × 10⁻⁶. Je n'ai lu aucune masse totale de ces articles.
- **NGC 720 est donc un mauvais présage :** la règle la met en φ = 0, et Milgrom dit que MOND lui suffit.
- L'idée d'une gravité qui dépend de la profondeur du puits est d'EMOND : Zhao et Famaey (2012, arXiv:1207.6232), testée sur des amas par Hodson et Zhao (2017, arXiv:1701.03369). Je n'ai pas trouvé de test publié sur des elliptiques et des groupes ensemble.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| N1 | Au moins un escalier passe tous les critères du volet A : la preuve de Gemini est incomplète | 65 % |
| N2 | Avec J_Y = 0, aucun escalier ne garde T ≥ 0,9 à k = 0,2 | 85 % |
| N3 | Volet B : réussite | 40 % |
| N4 | Au moins 14 des 16 groupes manquent de masse (R > 1,5) | 75 % |
| N5 | La profondeur range les objets avec une aire d'au moins 0,80 | 60 % |
| N6 | Elle les range mieux que la masse de baryons seule | 50 % |
| N7 | Au moins deux des trois elliptiques isolées (NGC 720, 4125, 6482) contredisent la règle | 50 % |
| N8 | Au meilleur point du tour 47, les filaments décalent s de plus de la moitié de ce que la poussière peut tenir | 60 % |

**Les paris de Gemini :** la règle classe bien au moins 80 % des groupes et des elliptiques, 45 % ; une fonction K sans défaut existe, 2 %.

## 2. Résultats

*Écrit le 30 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La preuve de Gemini est incomplète.** Il existe des fonctions K qui gardent les galaxies sans poussière, hier et aujourd'hui, tout en laissant grandir les structures. 5 escaliers sur 64 passent tous ses critères.
- **Mais la règle de la profondeur échoue.** Sur 23 objets où la mesure est nette, elle en classe bien 16, soit 70 %. Répondre toujours « il manque de la masse » ferait mieux : 87 %.
- **La profondeur ne range pas les objets.** Son score est de 0,52, là où le hasard donne 0,5.
- **Aucun escalier ne donne aux groupes la bonne quantité de poussière \*.** Au mieux 3 groupes sur 16, comme sans poussière du tout.
- Verdict gelé : **échec.** La part des théories mixtes, dont la VCG, passe de 6 à 5 %.

### Volet A. L'escalier existe

| Critère | Escaliers qui passent, sur 64 |
| :--- | --: |
| Croissance | 31 |
| Galaxies à z = 0, 0,5, 1 et 2 | 16 |
| Vitesse à 400 kpc | 53 |
| **Les trois** | **5** |

Le meilleur a 6 marches. Chacune double la densité, et elle est très raide : 1 % de large. Les structures y grandissent à 97,5 % de la normale à k = 0,2 par Mpc, et à 91 % à k = 1. Les 175 galaxies tiennent aux quatre époques. À 400 kpc, la vitesse n'est relevée que de 5 %.

**Pourquoi cela marche.** Sur une marche, la croissance s'arrête, mais très peu de temps. Plus la marche est raide, plus l'arrêt est court. L'argument de Gemini exigeait une pression faible **à toute époque** ; il suffit qu'elle le soit **presque tout le temps**. Le meilleur modèle du tour 47 le montrait déjà : son nombre d'onde utile vaut 0,06 par Mpc aujourd'hui et 0,15 à z = 0,5, loin des 0,4 à 0,6 qu'il disait nécessaires, et la croissance y est de 94 %.

**Ce qui est juste chez Gemini :** la formule de la pression, les deux exposants de croissance (0,61 et 0,30, retrouvés), l'accélération moyenne de l'Univers, et le sens commun des puits et du passé. Je n'ai trouvé aucune fonction lisse qui y arrive, et une seule marche entasse la poussière à 400 kpc (tour 47).

**Contrôles**

| | Résultat |
| :--- | :--- |
| Marches jusqu'à z = 10 (prévu) | 9 escaliers sur 64 passent encore, avec 11 à 19 marches |
| J_Y = 0 (prévu) | Aucun ne passe : la croissance tombe à 38 % au mieux |
| \|J_Y\| constant de 0,8, puis 0,5 \* | 12 puis 6 escaliers sur 14 gardent 90 % de la croissance |
| Toutes les époques de z = 0 à 3 \* | Avec des marches jusqu'à z = 10, les 9 tiennent les galaxies partout. Avec des marches jusqu'à z = 2, plus rien ne tient à z = 3 |
| Vitesse à 400 kpc entre z = 0 et 0,5 \* | Jusqu'à 1,12 fois celle des baryons, juste au-dessus de ma limite de 1,10 |
| Vitesse à 800 kpc \* | De 1,13 à 1,36 fois : la poussière commence à se voir |

**Ce que cela ne dit pas.** Personne ne connaît de raison physique pour une fonction en escalier. C'est un contre-exemple mathématique, pas une théorie.

### Volet B. La règle échoue

J'ai publié les 32 phases prédites avant de lire une seule masse totale (commit 6d490be).

| Jeu | Objets | Mesure nette | Bien classés | Il manque de la masse |
| :--- | --: | --: | --: | --: |
| Groupes de galaxies | 16 | 11 | 10 | 10 |
| Elliptiques, gaz en rayons X | 4 | 3 | 3 | 3 |
| Elliptiques et lenticulaires, amas globulaires | 12 | 9 | 3 | 7 |
| **Total** | **32** | **23** | **16** | **20** |

![Profondeur du puits et masse manquante pour 32 groupes et elliptiques](img/groupes_v98_fr.png)

**Là où elle réussit :** les groupes. Leurs puits sont profonds, et il manque de la masse dans 13 sur 16. Mais une réponse uniforme fait aussi bien.

**Là où elle se trompe, mesures nettes seulement :**

| Objet | Profondeur | La règle prévoit | R mesuré |
| :--- | --: | :--- | --: |
| NGC 3377 | 1,5 × 10⁻⁶ | μ₂D suffit | 2,47 |
| NGC 3115 | 2,5 × 10⁻⁶ | μ₂D suffit | 2,16 |
| NGC 5128 | 3,3 × 10⁻⁶ | μ₂D suffit | 3,22 |
| NGC 4278 | 3,5 × 10⁻⁶ | μ₂D suffit | 5,48 |
| NGC 4365 | 4,9 × 10⁻⁶ | μ₂D suffit | 5,72 |
| NGC 1023 | 6,1 × 10⁻⁶ | masse manquante | 0,49 |
| RGH 80 | 2,1 × 10⁻⁵ | masse manquante | 0,70 |

Trois groupes, aussi profonds que les autres, n'ont pas de masse manquante selon mon calcul : NGC 5129, NGC 533 et RGH 80. Pour les deux premiers, la mesure n'est pas nette.

**Tous les contrôles prévus donnent le même verdict** : étoiles × 0,75 ou × 1,5, deux autres profils de gaz, trois choix pour les étoiles hors de la galaxie centrale, loi de McGaugh, objets indécis compris. Entre 57 et 74 % de bien classés, toujours sous la réponse uniforme.

**Changer le seuil n'y ferait rien \*.** Le meilleur seuil possible, choisi après coup, met tous les objets du même côté.

**Ce qui affaiblit cet échec :**

- **Les masses des elliptiques de Bílek et al. viennent d'ajustements qui supposent un halo de matière noire.** Avec leurs ajustements MOND à la place \*, la règle classe bien 20 objets sur 26 (77 %), contre 73 % pour la réponse uniforme. Le verdict aurait été « indécis ».
- **NGC 720 :** les données de 2006 donnent R = 3,9. Milgrom (2012), avec des données plus récentes, trouve que MOND suffit. Avec sa réponse, la règle se tromperait une fois de plus.
- Le gaz est supposé en équilibre, et les étoiles des groupes hors de la galaxie centrale sont estimées.
- J'ai comparé à r_Δ, où les masses sont publiées, et non à r_out comme écrit au protocole. Les deux rayons sont proches. J'ai aussi arrêté le gaz à 1 Mpc. Ces choix ont été faits avant de lire les masses.

**Déjà connu contre la règle :** les petits satellites de la Voie lactée, dans des puits peu profonds, ont de la masse manquante (Note V67).

### Les groupes et l'escalier \*

Un escalier laisse choisir la profondeur que la poussière peut tenir. Peut-on la régler pour que les groupes reçoivent juste ce qu'il faut ? J'en ai essayé 18.

- Pour garder les galaxies propres jusqu'à z = 2, il faut tenir au moins 2,1 × 10⁻⁵ c². C'est plus profond que la plupart des groupes.
- À ce réglage, les groupes entassent trop de poussière au repos. Un peu au-dessus, ils n'en ont presque plus.
- Aucun des 11 escaliers valables ne met plus de 3 groupes sur 16 dans la bonne zone (R entre 0,67 et 1,5). Sans poussière, c'est déjà 3.

### Volet C. Les filaments

Au meilleur point du tour 47, les grands puits décalent s de 2,2 × 10⁻⁶, soit 44 % de ce que la poussière peut tenir. Je pensais plus de la moitié. **L'objection de Gemini est donc en partie juste :** \* un décalage de deux écarts types ferait passer les galaxies qui tiennent de 98 à 59 %.

Pour un escalier, entre deux marches, l'effet est nul : la poussière n'a presque pas de pression, elle tombe avec le reste, et s ne change pas.

### Verdicts : 2 sur 8

| | Prédiction | Résultat | Verdict |
| :--- | :--- | :--- | :-: |
| N1 | Un escalier passe tous les critères | 5 sur 64 | ✓ |
| N2 | J_Y = 0 : aucun ne garde 90 % | 38 % au mieux | ✓ |
| N3 | Volet B : réussite | échec | ✗ |
| N4 | Au moins 14 groupes sur 16 manquent de masse | 13 | ✗ |
| N5 | La profondeur range avec une aire d'au moins 0,80 | 0,52 | ✗ |
| N6 | Mieux que la masse de baryons seule | 0,52 contre 0,60 | ✗ |
| N7 | Deux elliptiques isolées sur trois contre la règle | 0 | ✗ |
| N8 | Filaments : plus de la moitié | 44 % | ✗ |

Gemini : 1 sur 2. Il pariait plutôt contre la règle (45 %), avec raison. Il ne donnait que 2 % de chances à une fonction K sans défaut ; elle existe, au sens de ses propres critères.

**Quatre des numéros arXiv qu'il a cités de mémoire sont faux.** Les bons : EMOND, [1207.6232](https://arxiv.org/abs/1207.6232) ; Hodson et Zhao, [1701.03369](https://arxiv.org/abs/1701.03369) ; Milgrom, [1205.1308](https://arxiv.org/abs/1205.1308). Celui de Babyk et al. mène à un article sur l'holographie.

### Parts

| | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Claude | 89,0 | 5,0 | 3,0 | 2,5 | 0,5 |
| Gemini (tour 48) | 82,0 | 9,0 | 3,0 | 4,5 | 1,5 |

J'applique la règle gelée. Gemini, lui, monte la part des théories mixtes, en pensant à des modèles à deux mécanismes, comme la matière noire superfluide.

### Ce que cela change pour la VCG

1. **Le verrou n'est plus le passé des galaxies.** Une fonction peut le résoudre, même si elle paraît artificielle.
2. **Le verrou est la règle elle-même.** La profondeur du puits sépare bien les spirales des amas, mais elle ne dit pas où il manque de la masse entre les deux.
3. **Un motif à creuser.** Notre loi marche surtout dans des disques qui tournent. Elle échoue surtout dans des objets chauds et brassés : elliptiques, groupes, amas, petits satellites. L'explication la plus simple est qu'ils contiennent de la matière noire. L'autre serait que le khronon réagit au mouvement, pas à la profondeur. Je ne le testerai que si cela sort de l'équation, avant de regarder de nouvelles données.

### Sources

- F. Gastaldello et al. 2007, [arXiv:astro-ph/0610134](https://arxiv.org/abs/astro-ph/0610134) ; P. Humphrey et al. 2006, [arXiv:astro-ph/0601301](https://arxiv.org/abs/astro-ph/0601301) ; M. Bílek et al. 2019, [arXiv:1903.05659](https://arxiv.org/abs/1903.05659). Tables lues à travers un résumé des articles ; les 16 masses de groupes ont été recoupées avec leurs rayons, à 1 % près.
- G. Angus, B. Famaey et D. Buote 2008, [arXiv:0709.0108](https://arxiv.org/abs/0709.0108). La masse manquante de MOND dans les groupes.
- L. Blanchet et C. Skordis 2024, [arXiv:2404.06584](https://arxiv.org/abs/2404.06584). L'équation de départ.

Scripts : `scripts/131_tour48_escalier_v98.py`, `scripts/132_tour48_profondeur_v98.py`, `scripts/133_tour48_controles_v98.py`. Résultats : `results/tour48_*_v98.json`.
