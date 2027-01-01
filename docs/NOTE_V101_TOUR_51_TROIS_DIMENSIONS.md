# Note V101 — Tour 51 : une vraie simulation à trois dimensions

[← V100](NOTE_V100_TOUR_50_FONCTION_LISSE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V102 →](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md)

*Travail de Claude (IA), exploratoire et non relu. La nouvelle fonction et les cas de vérification viennent de Gemini. L'équation est celle de L. Blanchet et C. Skordis.*

## 1. Protocole et engagements avant le calcul

*Écrit le 31 décembre 2026, avant tout code du tour 51.*

**La question.** Au tour 50, une fonction lisse passait quatre épreuves sur cinq. Mais la première, la croissance des structures, était mesurée dans une simulation à une seule dimension, trop clémente. Que devient-elle en trois dimensions ? Et la nouvelle fonction de Gemini réussit-elle les cinq ?

**Ce que je sais déjà.** L'équation simple donne 87 % pour ma meilleure forme, la simulation à une dimension 95 %. Toutes les mesures ont déjà servi : SPARC, Planck, son lentillage, DESI, la forêt Lyman-α à z = 3. Je n'ai lancé ni la nouvelle fonction de Gemini, ni aucun calcul à trois dimensions.

**Un antécédent ?** Je n'en trouve pas pour cette équation. Le livre blanc de décembre 2026 sur MOND (arXiv:2612.15663, lu en partie) range les simulations du khronon parmi les travaux à faire. Russell et al. 2026 (arXiv:2602.21975) ont simulé une autre théorie, avec des neutrinos.

### Volet A. Le code, et ses preuves

L'équation est celle du tour 49, sans la linéariser, sur une grille à trois dimensions :

```math
\rho_K(s)-\frac{c^2}{4\pi G}\nabla\!\cdot\!\big[(1-\mu)\,\nabla s\big]=\rho_\tau ,\qquad \dot{\mathbf v}=-\nabla\Phi-c^2\nabla s
```

- Boîte de 256 Mpc, grille de 128³, autant de particules de poussière et de baryons, de z = 49 à aujourd'hui, deux tirages.
- La même boîte est simulée avec une matière noire froide. Le rapport des deux efface presque tout le hasard du tirage.
- Croissance : racine du rapport des puissances entre k = 0,15 et 0,25 par Mpc, comme avant. But : 90 %.

**Le code ne sert que s'il passe ces cas connus :**

| Cas | Tolérance |
| :--- | :--- |
| Onde plane sans pression (Zel'dovich), selon un axe et selon la diagonale (cas 1 de Gemini) | 0,5 % sur le mode, jusqu'à 80 % du premier croisement |
| Deux fluides, petite onde, limite k grand : exposant de croissance 0,6133 et rapport 0,3515 (cas 2 de Gemini) | 1 % |
| Sphère isolée au repos : gravité de MOND, et s qui suit le potentiel (cas 3 de Gemini) | 3 % |
| Densité choisie d'avance, source calculée, solution retrouvée | 0,1 % de la force |
| Onde plane avec pression et grands contrastes : même résultat que la simulation à une dimension | 1 % |
| Matière noire tiède de 0,5 keV à z = 1 : formule publiée de Viel et al. 2012 (arXiv:1107.4094) | 5 % sur l'amplitude, k de 1 à 3 h par Mpc |

Le dernier cas compte double pour moi : il vérifie que mon code reproduit un effet de rattrapage déjà mesuré par d'autres en trois dimensions.

### Volet B. La croissance en trois dimensions

Six fonctions : ma meilleure forme du tour 50, la forme 1 de Gemini, la fonction DBI de 5,4 Mpc, le meilleur logarithme, la nouvelle fonction de Gemini, et la meilleure du volet D.

**Le témoin du tour 50** est refait en trois dimensions pour trois d'entre elles : une matière noire froide dont les vagues de départ sont réduites selon l'équation simple.

**Contrôle prévu :** grille de 256³ pour ma meilleure forme, un tirage. Si le résultat bouge de plus d'un point, le chiffre officiel est celui de la grille fine.

### Volet C. La nouvelle fonction de Gemini

Les formules n'ont pas survécu au copier-coller. Je les ai reconstruites avec les nombres qu'il donne, et elles les redonnent tous :

```math
s(n)=s_1\left[1-e^{-(n/n_1)^2}\right]+\frac{s_2}{2}\left[1+\mathrm{erf}\,\frac{\ln(n/n_2)}{\sqrt2\,\sigma}\right]
```

avec s₁ = 1,75 × 10⁻⁶, n₁ = 3,5, s₂ = 6,5 × 10⁻⁶, n₂ = 40, σ = 0,09.

Elle passe les cinq épreuves du tour 50, avec les mêmes critères. L'épreuve 1 se lit maintenant en trois dimensions.

**Une épreuve de plus, 5 bis.** Gemini le dit lui-même : sa fonction évite z = 3 exactement, mais son mur est franchi vers z = 2,4. Or DESI mesure la forêt Lyman-α de z = 2,2 à 4,2. L'article donne aussi un résultat pour z ≤ 3,4 seulement : Δ² = 0,411 ± 0,043 et pente −2,295 ± 0,030. Je calcule l'effet de la fonction dans les sept tranches de z = 2,2 à 3,4, j'en fais la moyenne à poids égaux, et je la compare à ce résultat. Δχ² sous 4 face à la matière noire froide. Les poids égaux sont mon hypothèse.

**Mesuré aussi, sans compter :** une petite boîte de 64 Mpc, grille de 128³, arrêtée à z = 3, 2,6 et 2,2. Elle montre si les régions peu denses, qui franchissent le mur plus tôt, changent la réponse entre k = 0,5 et 1 par Mpc.

### Volet D. Je cherche dans la même famille

216 réglages : s₁ = 1,5, 1,75, 2,0 ou 2,25 × 10⁻⁶ ; n₁ = 2,5, 3,5 ou 5 ; s₂ = 5, 6,5 ou 8 × 10⁻⁶ ; n₂ = 35, 40 ou 45 ; σ = 0,09 ou 0,15. Je garde ceux qui passent les épreuves 2, 3, 5 et 5 bis, à paramètres cosmologiques fixes. Celui qui grandit le mieux selon l'équation simple passe l'épreuve 4 et la simulation à trois dimensions.

### Volet E. Une raison physique pour s ≈ 10⁻⁵ ?

Gemini répond non. Je n'ai pas de calcul à ajouter. Je note une erreur : il attribue à EMOND (Zhao et Famaey 2012) une échelle de (1 000 km/s)², soit 10⁻⁵ c². L'article (arXiv:1207.6232, lu à travers un résumé) utilise environ (2 400 km/s)², soit 6 × 10⁻⁵ c², sans la tirer d'une théorie.

### Règle pour les parts, écrite d'avance

| Résultat | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Une fonction réussit les cinq épreuves et la 5 bis, croissance lue en trois dimensions | 89,0 | 5,0 | 3,0 | 2,5 | 0,5 |
| Une fonction réussit 1 (en trois dimensions), 2 et 3, aucune ne réussit tout | 89,5 | 4,5 | 3,0 | 2,5 | 0,5 |
| Aucune ne réussit 1 (en trois dimensions), 2 et 3 | 90,0 | 4,0 | 3,0 | 2,5 | 0,5 |

Si le code échoue à ses cas connus, rien ne bouge.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | En trois dimensions, ma meilleure forme garde entre 85 et 90 % de la croissance | 65 % |
| T2 | Elle dépasse 90 % | 20 % |
| T3 | Le témoin de ma meilleure forme finit à 91 % ou moins (95 % en une dimension) | 75 % |
| T4 | La nouvelle fonction de Gemini passe les épreuves 2 et 3 | 70 % |
| T5 | Elle passe l'épreuve du fond cosmologique | 85 % |
| T6 | Elle passe la forêt Lyman-α à z = 3 | 85 % |
| T7 | Elle passe l'épreuve 5 bis | 60 % |
| T8 | Dans la petite boîte, à z = 2,2, elle change l'amplitude de plus de 5 % | 65 % |
| T9 | Au moins une fonction réussit tout, 5 bis comprise | 15 % |

**Paris de Gemini (tour 51).** Croissance en trois dimensions de ma meilleure forme : 87 %, fourchette de 83 à 91 % (68 % de confiance), avec l'effet MOND, que mon code inclut. Plus de 90 % : 15 %. Sa nouvelle fonction passe les cinq épreuves telles qu'énoncées : « oui, calculé ». Parts : particules 87,5, mixte 4,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 31 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

> **Corrigé au [tour 52](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md).** La partie « poussière piégée » compare deux choses différentes : les 40 % sont la poussière totale, et le « moins de 1 % » ne compte que la poussière nue. Dans cette boîte, la poussière nue ne fait que 1 %. Le vrai problème est l'inverse : il manque de la poussière au repos pour faire la gravité modifiée. Le reste de la note tient.

### La réponse courte

- **La nouvelle fonction de Gemini réussit les cinq épreuves, et la 5 bis.** C'est la première. En trois dimensions, les structures gardent 90,9 % de leur taille, pour un but de 90.
- **Mais elle ne marche pas encore, et j'ai trouvé pourquoi après coup \*.** L'épreuve des galaxies suppose que la poussière est au repos. Or, avant z = 2,4, la poussière tombe dans les petits halos comme une matière noire ordinaire. Ensuite, elle n'en sort qu'à moitié. Dans une petite boîte simulée, il en reste 40 % aujourd'hui, là où l'équilibre en laisserait moins de 1 %.
- **Ma simulation à une dimension était bien trop clémente, mais l'équation simple était trop sévère.** La vérité est entre les deux.
- **Je ne monte pas les parts.** La règle écrite d'avance le prévoyait. Je m'en écarte dans le sens de la prudence, et je dis pourquoi plus bas.

### Volet A. Le code passe tous ses cas connus

| Cas | Résultat | Tolérance |
| :--- | :--- | --: |
| Onde plane sans pression, selon un axe et selon la diagonale | Écart de 0,32 et 0,08 % | 0,5 % |
| Deux fluides | Exposant 0,6128 et rapport 0,3514, contre 0,6133 et 0,3515 | 1 % |
| Sphère au repos | Gravité et champ s à 0,6 % près au pire | 3 % |
| Densité choisie d'avance | Force retrouvée à 0,0009 % près | 0,1 % |
| Onde avec pression, contre la simulation à une dimension | Écart de 0,07 % au pire, même après croisement | 1 % |
| Matière noire tiède, formule publiée de Viel et al. 2012 | 99,6 contre 99,6 %, 99,5 contre 99,3 %, 99,2 contre 98,7 % | 5 % |

Les cas de Gemini étaient justes. En route, j'ai corrigé deux défauts : des particules placées au centre des cellules faussaient les toutes petites ondes, et la force manquait de précision. Je l'ai vu parce que le premier essai ratait la tolérance de 0,5 %.

### Volet B. La croissance en trois dimensions

| Taille des structures, k de 0,15 à 0,25 par Mpc | Équation simple | Une dimension | **Trois dimensions** | Grille de 256³ | Témoin |
| :--- | --: | --: | --: | --: | --: |
| Ma meilleure forme du tour 50 | 87 % | 96 % | **91,5 %** | 91,7 % | 92,1 % |
| Forme 1 de Gemini (tour 50) | 89 % | 96 % | **92,8 %** | — | — |
| Fonction DBI, 5,4 Mpc | 86 % | 93 % | **93,1 %** | — | 91,4 % |
| Meilleur logarithme | 73 % | 92 % | **87,6 %** | — | 85,8 % |
| **Nouvelle fonction de Gemini** | 91 % | — | **90,9 %** | 91,0 % | — |
| Meilleure de sa famille | 92 % | — | **91,2 %** | 91,3 % | — |

Erreur du tirage : moins de 0,4 point. La grille deux fois plus fine, prévue pour ma meilleure forme et ajoutée après coup \* pour les deux autres, change le résultat de 0,4 point au plus. Le chiffre officiel reste celui de la grille de 128³.

**Le témoin est instructif.** Une matière noire froide partie avec le même retard finit à 92,1 %, presque comme la vraie simulation. En trois dimensions aussi, une partie du retard est donc rattrapée. C'est un effet réel : mon code redonne celui que Viel et al. ont publié pour la matière noire tiède.

**Une limite de mon critère.** À plus petite échelle, le déficit est plus grand : pour la fonction de Gemini, il reste 86 % entre k = 0,3 et 0,5, et 83 % entre 0,5 et 1. Mon but de 90 % à k = 0,2 est un choix, pas une mesure.

### Volets C et D. La fonction de Gemini

![Six épreuves, deux fonctions](img/tour51_epreuves_fr.png)

*Image d'origine. Sa dernière ligne repose sur la comparaison corrigée ci-dessus.*

| | 1. Croissance en 3D | 2. Galaxies propres, au repos | 3. Vitesse à 400 kpc | 4. Fond cosmologique | 5. Lyman-α, z = 3 | 5 bis. Lyman-α, z = 2,2 à 3,4 |
| :--- | --: | --: | --: | --: | --: | --: |
| **Nouvelle fonction de Gemini** | 90,9 % ✓ | 94 % ✓ | + 5 % ✓ | 2,1 ✓ | −0,1 ✓ | 0,0 ✓ |
| Meilleure de sa famille | 91,2 % ✓ | 94 % ✓ | + 3 % ✓ | 1,9 ✓ | −0,1 ✓ | −0,1 ✓ |

Pour les épreuves 4 à 5 bis, le nombre est l'écart de χ² ; il doit rester sous 4.

**Bravo à Gemini.** Sa fonction fait mieux que ma meilleure forme partout, sauf sur la croissance, où elles se valent. Il annonçait 87 à 88 % de croissance selon l'équation simple ; elle donne 90,7 %.

**Ce n'est pas un réglage au millimètre.** Sur 216 réglages de la même famille, 168 passent les épreuves 2 et 3, et tous passent la 5 et la 5 bis. La marge est mince sur la croissance seulement.

**Son inquiétude sur z = 2,2 est levée, en partie.** Dans la petite boîte de 64 Mpc, l'amplitude entre k = 0,5 et 1 baisse de 0,05 % à z = 3, 0,2 % à z = 2,6 et 1,6 % à z = 2,2. Les régions peu denses, qui franchissent le mur plus tôt, ne changent presque rien. Ce calcul porte sur la matière, pas sur la lumière absorbée par le gaz.

### Le vrai problème : la poussière piégée \* (comparaison fausse, voir la correction en haut)

L'épreuve 2 calcule la poussière **au repos** dans chaque galaxie. Elle ne demande pas comment la poussière est arrivée là.

**Avant le mur, rien ne la retient.** Quand l'Univers passe sous le mur (z = 2,4), 63 % de la poussière destinée à une galaxie est déjà dans de petits halos. Cela fait 18 fois la masse de ses baryons.

**En sort-elle ensuite ?** Au tour 49, j'avais écrit que rien ne l'en chasse. C'était trop rapide : quand le mur se lève, elle ne sent plus son propre poids et une partie s'échappe. J'ai donc simulé une boîte de 8 Mpc avec ses petits halos. Le tableau donne la poussière qui reste autour des galaxies (à moins de 0,2 Mpc environ), rapportée à la part normale de matière noire.

| | z = 4 | z = 3 | z = 2 | z = 1 | Aujourd'hui |
| :--- | --: | --: | --: | --: | --: |
| Fonction de Gemini | 100 % | 100 % | 63 % | 46 % | 40 % |
| Meilleure de sa famille | 100 % | 100 % | 69 % | 45 % | 41 % |
| Ma meilleure forme du tour 50 | 97 % | 83 % | 53 % | 50 % | 55 % |
| Fonction DBI, 5,4 Mpc | 100 % | 98 % | 69 % | 45 % | 43 % |

**Il en reste trop.** Autour des galaxies de SPARC, l'équilibre en laisserait 0,6 % à z = 2, 12 % à z = 1 et 0,5 % aujourd'hui, dans le même volume. Une galaxie qui garde 40 % de sa matière noire en a encore 2,1 fois ses baryons. Des cellules deux fois plus fines donnent la même chose (43 %), avec peu de galaxies.

**À dire avec ces chiffres.** C'est un contrôle ajouté après coup, avec deux tirages, des galaxies de 3 à 300 milliards de masses solaires, et des cellules de 62 kpc. Il n'y a ni gaz ni étoiles. Je ne sais pas combien de cette poussière atteint le disque visible. Mais l'hypothèse de l'épreuve 2 est fausse dans ma simulation, pour toutes les fonctions testées.

**Une autre question ouverte \*.** Plus loin que 400 kpc, la vitesse monte : + 11 % à 600 kpc, + 20 % à 800, + 28 % à 1 Mpc. Et la fonction abaisse σ₈ de 6 %. Le lentillage faible peut le tester. Je ne l'ai pas comparé aux mesures : il faut un protocole d'abord.

### Volet E. Pas de raison physique connue

Gemini n'en voit pas, moi non plus. Le nombre 10⁻⁵ reste choisi à la main.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| T1 | Ma meilleure forme garde entre 85 et 90 % en trois dimensions | 65 % | ✗ (91,5 %) |
| T2 | Elle dépasse 90 % | 20 % | ✓ |
| T3 | Son témoin finit à 91 % ou moins | 75 % | ✗ (92,1 %) |
| T4 | La fonction de Gemini passe les épreuves 2 et 3 | 70 % | ✓ |
| T5 | Elle passe le fond cosmologique | 85 % | ✓ (2,1) |
| T6 | Elle passe la forêt Lyman-α à z = 3 | 85 % | ✓ |
| T7 | Elle passe l'épreuve 5 bis | 60 % | ✓ |
| T8 | Dans la petite boîte, à z = 2,2, elle change l'amplitude de plus de 5 % | 65 % | ✗ (1,6 %) |
| T9 | Au moins une fonction réussit tout, 5 bis comprise | 15 % | ✓ |

**6 sur 9.** Attention à ce score : T2 et T9 sont justes alors que je n'y croyais pas (20 et 15 %). J'étais trop pessimiste.

**Gemini : 1 sur 2.** Sa fonction passe toutes les épreuves, comme il l'annonçait. Son chiffre pour la croissance de ma forme (87 %, de 83 à 91) est un peu trop bas. Il donnait 15 % de chances à un résultat au-dessus de 90 %.

### Ce que ça change

**La règle écrite d'avance** donne un demi-point à l'hybride : 89,0 / 5,0 / 3,0 / 2,5 / 0,5. **Je ne l'applique pas.** L'épreuve 2 ne teste pas ce qu'elle devait tester, et mon propre contrôle contredit son hypothèse. Les parts restent à 89,5 / 4,5 / 3,0 / 2,5 / 0,5. Je l'avais déjà fait au tour 36, pour la même raison : un critère mal choisi ne doit pas rapporter de points.

**Pour la VCG.** Le conflit des tours 49 et 50 est résolu sur le papier : une fonction lisse passe les cinq épreuves à la fois. Il reste une question, plus nette qu'avant : **comment vider les galaxies de la poussière tombée avant z = 2,4 ?** Et la règle de la profondeur se trompe toujours sur les groupes (tour 48).

**La suite :** une boîte plus fine, des galaxies une par une, puis la comparaison au lentillage faible.
