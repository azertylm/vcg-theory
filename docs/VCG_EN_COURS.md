# La VCG en cours

[← Accueil](../README.md) · [Le bilan](BILAN.md) · [Toutes les notes](README.md) · [Synthèse V38.3](SYNTHESE_V38.3_FR.md)

*Page vivante, mise à jour à chaque tour. Dernière mise à jour : 2 janvier 2027, après le [tour 62](NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md). Travail exploratoire, non relu par des pairs.*

![Schéma de la VCG : un seul champ de temps, deux comportements](img/vcg_idee_fr.svg)

## La théorie en trois phrases

1. L'Univers a un temps privilégié, porté par un champ : le **khronon**.
2. Quand ce champ s'écoule, il pèse et se comporte comme une **matière noire** froide.
3. Quand il est au repos autour d'une galaxie, il **renforce la gravité** des étoiles et du gaz.

## L'état de chaque pièce

| Pièce | État | Pourquoi |
| :--- | :--- | :--- |
| La loi de gravité des galaxies, μ₂D | ✅ tient | Dispersion de 0,057 dex sur 145 galaxies, contre 0,0568 pour la meilleure loi connue ([synthèse](SYNTHESE_V38.3_FR.md)). Elle est ajustée, pas démontrée. |
| Le filtre qui protège le Système solaire | ✅ tient | Il lisse la gravité sur 40 parsecs. Sans filtre, Cassini exclut la loi ([V45](NOTE_V45_CASSINI_Q2.md)). Il se branche aussi sur la version à un seul champ ([V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md)). |
| La stabilité de cette loi | 🟡 à corriger | Elle devient instable là où la gravité dépasse 2,9 × 10⁻¹⁰ m/s². Une loi voisine, stable, décrit aussi bien les galaxies ([V42](NOTE_V42_ACTION_SELLE1.md)). |
| Le khronon dans l'Univers jeune | 🟡 permis | Son effet sur l'expansion doit rester petit : c₂ < 5,8 × 10⁻³ ([V61](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)). Dans la version à un seul champ, il doit même être presque nul, sous 1,1 × 10⁻⁸ ([V103](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md)). |
| L'énergie noire | ➖ pas expliquée | Elle est ajoutée à la main, comme dans le modèle standard ([V43](NOTE_V43_MATIERE_ENERGIE_NOIRES.md)). Est-elle vraiment constante ? Personne ne peut encore le dire ([V109](NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md)). |
| La règle qui dit où le champ s'écoule et où il est au repos | ❌ échoue | Avec un seul champ, ce serait la profondeur du puits de gravité. Testée sur 32 groupes et elliptiques, elle fait moins bien qu'une réponse uniforme ([V98](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md)). |
| Les deux phases, φ = 0 et φ = 1 | ❌ abandonné | La poussière devait être chassée des galaxies. La poussée disponible atteint au mieux 48 % de sa pression ([V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md)). |

## L'équation, pièce par pièce

La version V38.3, celle qui est bloquée :

```math
S=\int d^4x\,\sqrt{-g}\left\{\frac{M_{\rm Pl}^2}{2}\left[R-2\Lambda-c_2\,\tilde\theta^2\right]+\mathcal L_0(\varphi,\Phi_0)+\varphi\,\mathcal L_{\rm pol}[a_\mu]+\mathcal L_{\rm mat}\right\}
```

| Terme | Ce qu'il fait |
| :--- | :--- |
| R | La gravité d'Einstein |
| Λ | L'énergie noire, mise à la main |
| c₂ θ̃² | L'effet du champ de temps sur l'expansion |
| L₀ | La poussière, qui joue la matière noire (φ = 0) |
| φ L_pol | La gravité renforcée des galaxies (φ = 1) |
| L_mat | Les étoiles, le gaz, la lumière |

**Le défaut est dans φ.** Cet interrupteur est ajouté de l'extérieur, et rien dans l'équation ne sait l'actionner.

## La version à un seul champ, close au tour 54

> **Cette version ne marche pas telle quelle.** Les tours 47 à 54 l'ont suivie pas à pas. Il lui faut un frein sans cause connue, et même avec ce frein, galaxies et cartes du ciel ne passent pas ensemble ([V104](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md)). Elle ne sera rouverte que si un fait nouveau apparaît.

On supprime l'interrupteur. Le même khronon fait les deux métiers, selon son état :

```math
S=\frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,\big[R-2\mathcal J(\mathcal Y)+2\mathcal K(\mathcal Q)\big]+S_{\rm matière}
```

- **K(Q)** est l'énergie du temps qui s'écoule : c'est la poussière.
- **J(Y)** est la loi de gravité des galaxies.

Des physiciens professionnels ont déjà écrit des équations de ce type : Skordis et Złośnik en 2021, Blanchet et Skordis en 2024. Nous partons de leur travail, nous ne l'avons pas inventé.

**Ce que le tour 47 a trouvé :** la quantité de poussière au repos ne dépend que de la profondeur du puits de gravité. Dans un puits peu profond, elle reste diffuse et la gravité est renforcée. Dans un puits profond, elle s'effondre et joue la matière noire. La règle n'est plus ajoutée à la main ; il reste à choisir la fonction K.

![Profondeur des puits de gravité de 175 galaxies et de 12 amas](img/puits_fr.png)

*Les spirales et les amas de nos listes sont bien séparés.*

**Ce que le tour 48 a trouvé :**

- **Une bonne et une mauvaise nouvelle.** La bonne : une fonction K en escalier garde les galaxies sans poussière, même il y a 11 milliards d'années, et laisse grandir les structures. Elle est faite à la main ; personne ne lui connaît de raison physique. *(Écartée au tour 49, voir plus bas.)*
- La mauvaise : **la règle de la profondeur échoue** entre les spirales et les amas. Des elliptiques peu profondes ont de la masse manquante, et quelques groupes profonds n'en ont pas.

![La règle de la profondeur face à 32 groupes et elliptiques](img/galerie/08_profondeur_fr.png)

*À gauche de la ligne verticale, la règle prévoit que la matière visible suffit ; à droite, qu'il manque de la masse. Détails et réserves dans la [note V98](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md).*

**Ce que le tour 49 a trouvé :**

- **L'escalier ne tient pas.** Avec de vraies structures, il les freine trop : 83 % de leur taille normale au mieux, pour un but de 90 %. Gemini l'avait prévu.
- **Les fonctions lisses s'en sortent mieux que prévu.** Refait sans simplifier, mon calcul en laisse passer 11 au lieu de 3, et 2 gardent les galaxies propres depuis 5 milliards d'années. *(Nuancé au tour 50 : ma simulation est trop clémente.)*
- **L'équation passe le test du fond cosmologique**, la première lumière de l'Univers, avec les mêmes réglages. Les deux exemples de l'article d'origine, eux, ne passent pas dans mon calcul.
- **Le filtre du Système solaire est récupéré.** Il reste à choisir sa longueur, entre 0,7 et 6,5 parsecs.

*Simulation à une seule dimension. Détails dans la [note V99](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md).*

**Ce que le tour 50 a trouvé :**

- **Une fonction lisse réussit quatre épreuves sur cinq.** Elle laisse grandir les structures, garde les galaxies propres depuis 10 milliards d'années, n'entasse rien autour, et s'accorde avec la première lumière de l'Univers.
- **Elle rate la cinquième :** des nuages de gaz vieux de plus de 11 milliards d'années. Aucun des 911 réglages essayés ne réussit tout.
- **Ma simulation est trop clémente.** Elle n'a qu'une dimension, et cela cache une partie du retard des structures. La première épreuve est donc à refaire en trois dimensions.
- **Le mouvement du Système solaire ne trahit pas le khronon.** L'effet est au moins 579 fois sous les limites (4,6 fois dans la comparaison la plus sévère). Un calcul plus complet reste à faire.

*Détails dans la [note V100](NOTE_V100_TOUR_50_FONCTION_LISSE.md).*

**Ce que le tour 51 a trouvé :**

- **Une fonction de Gemini réussit les cinq épreuves.** C'est la première. La croissance est mesurée cette fois dans une simulation à trois dimensions : 90,9 % de la taille normale, pour un but de 90.
- *J'ajoutais qu'il restait trop de vieille poussière autour des galaxies. C'était une erreur, corrigée au tour 52.*

*Détails dans la [note V101](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md).*

**Ce que le tour 52 a trouvé :**

- **La gravité modifiée est faite de poussière.** Autour d'une galaxie, c'est la poussière du khronon, bien rangée, qui renforce la gravité. Elle doit donc être là, et au repos.
- **Or elle ne se range pas toute seule.** Suivies depuis le Big Bang, 175 galaxies ne reçoivent que 41 % de la gravité de MOND. La poussière tombe, prend de la vitesse, puis s'échappe.
- **Les cartes de matière du ciel (DES et KiDS) rejettent la fonction de Gemini,** pour la même raison : les halos se vident.
- **Une piste nette :** si la poussière se calmait en trois milliards d'années, la bonne gravité apparaîtrait. Il manque un frottement. Ce contrôle a été ajouté après coup.

![La gravité des galaxies, suivie depuis le Big Bang](img/galerie/09_poussiere_fr.png)

*Simulation à symétrie sphérique. Détails et réserves dans la [note V102](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md).*

**Ce que le tour 53 a trouvé :**

- **Rien, dans l'équation, ne calme la poussière.** Le terme c₂ la rend même instable.
- **Des collisions ne marchent pas non plus.** Les petites galaxies perdent leur poussière, et dans les grandes elle s'effondre au centre.
- **Le bon frein est connu, pas sa cause :** lent, environ 3 milliards d'années, et au même rythme partout. Avec lui, la bonne gravité apparaît à 96 %. Ce contrôle a été ajouté après coup.
- **Les cartes de matière du ciel restent le plus gros obstacle.** Ce frein ne répare que la moitié de l'écart.

![Avec des collisions, c'est tout ou rien](img/tour53_tout_ou_rien_fr.png)

*Détails et réserves dans la [note V103](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md).*

**Ce que le tour 54 a trouvé :**

- **Aucune date de départ ne convient.** Si la poussière quitte les halos tôt, les galaxies vont bien et les cartes du ciel disent non. Si elle part tard, c'est l'inverse.
- **L'échec n'est pas énorme :** au mieux, il manque 7 points de gravité dans les galaxies.
- **Changer de théorie ne suffit pas forcément.** La théorie publiée à deux champs, AeST, suit la même équation que la nôtre quand la poussière bouge. Ce calcul n'est relu par personne.

![Trop tôt pour le ciel, trop tard pour les galaxies](img/tour54_dates_fr.png)

*Détails et réserves dans la [note V104](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md).*

**Ce que le tour 55 a trouvé :**

- **Il ne reste qu'un coin possible pour AeST,** avec un second champ très fort.
- **Les pulsars ferment ce coin,** si mon calcul est juste. Aucun article trouvé ne fait ce calcul : il faut l'avis d'un spécialiste.
- **Planck n'exclut pas un petit Q₀,** contrairement à ce que disait Gemini.

![La dernière porte : il en reste un coin, et les pulsars le ferment](img/tour55_porte_fr.png)

*Détails et réserves dans la [note V105](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md).*

**Ce que le tour 56 a trouvé :**

- **Une cause connue de calme existe.** Une matière noire superfluide se calme dans les galaxies et pas dans les amas, avec une particule de 1,3 à 8,0 eV. Cette théorie n'est pas la nôtre : elle est de Berezhiani et Khoury (2015).
- **Les étoiles et la lumière passent** pour 53 réglages sur 208, sans ajuster chaque galaxie.
- **Il semblait manquer de l'énergie** pour former le cœur. Le tour 57 a corrigé ce point.
- **Un halo ordinaire passe aussi le test des étoiles.** Il faut un test qui les sépare.

![Une matière noire superfluide peut marcher, mais pas toute seule](img/tour56_energie_fr.png)

*Détails et réserves dans la [note V106](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md).*

**Ce que le tour 57 a trouvé :**

- **Le cœur superfluide se forme,** sans apport d'énergie : 28 à 31 kpc en médiane, en 10 milliards d'années, dans une simulation simple, en boule.
- **Il est presque assez grand.** Il contient le dernier rayon mesuré dans 94 % des 175 galaxies dans un scénario, 88 % dans l'autre. Il en fallait 90.
- **C'est le calme qui manquait à toutes les versions de la VCG.** Il vient d'une cause connue, et il épargne les amas. *(Corrigé au tour 62 : avec la loi complète, pas à ce réglage.)*
- **Mais la force est mal faite.** La lumière ne la sent pas, et elle empêche de supposer que le condensat se conserve plus d'un milliard d'années environ, selon une formule publiée.
- **Une future VCG devrait se condenser comme ce fluide, avec une force que la lumière sent aussi et qui conserve le condensat.**

![Sans gagner ni perdre d'énergie, le cœur superfluide se forme](img/tour57_coeur_fr.png)

*Détails et réserves dans la [note V107](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md).*

**Ce que le tour 58 a trouvé :**

- **Pas de verdict.** Cinq galaxies spirales qui font loupe peuvent être pesées deux fois, par la lumière et par le gaz. Mais il y a trop peu de mesures publiées : le test n'aurait vu la réponse que dans 42 % des cas.
- **À titre indicatif,** les données penchent contre une force à pleine puissance que la lumière ne sentirait pas. La moitié de ce penchant vient d'une seule galaxie.
- **On sait ce qui trancherait :** une dizaine de ces galaxies, avec des cartes complètes de vitesse.

![La lumière et le gaz : les données penchent, sans trancher](img/tour58_lumiere_gaz_fr.png)

*Détails et réserves dans la [note V108](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md).*

**Ce que le tour 60 a trouvé :**

- **La répulsion qui tient les grandes galaxies empêche les petites de naître,** si elle est constante. Dans l'Univers jeune, bien plus dense, elle était bien trop forte.
- **La loi publiée pour l'affaiblir ne suffit pas,** si la matière noire existait déjà, avec cette pression, avant z = 15 000. Il manque alors un facteur 100 000 environ.
- **Il faut donc un interrupteur.** Cela rappelle la bascule de la VCG, qui attend elle aussi sa cause.

![La répulsion ne s'éteint pas assez dans l'Univers jeune](img/tour60_repulsion_fr.png)

*Détails et réserves dans la [note V110](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md).*

**Ce que le tour 61 a trouvé :**

- **La loi publiée pour éteindre la répulsion par le froid ne tient pas.** À l'équilibre, le désordre de la matière noire deviendrait négatif, ce qui est impossible. Hors équilibre, la loi n'a plus de sens défini.
- **Des lois plus raides restent sans verdict ferme.** Mais la température est un mauvais candidat pour l'interrupteur cherché.

![Éteindre la répulsion par le froid : la loi publiée échoue](img/tour61_entropie_fr.png)

*Détails et réserves dans la [note V111](NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md).*

**Ce que le tour 62 a trouvé :**

- **Toute la matière noire se repousse, pas seulement la partie condensée.** C'est ce que disent les équations des auteurs, et je l'avais oublié au tour 57.
- **Les grandes galaxies s'en portent mieux :** le cœur grandit, et 97 % d'entre elles passent. Douze amas proches le tolèrent de justesse, avec une répulsion presque trois fois plus faible.
- **Un interrupteur lié au temps est « à la limite » :** il se serait allumé il y a 2 à 5 milliards d'années.
- **Mais il viderait aussi les galaxies naines,** ce qui ne colle pas aux mesures. Il doit donc sans doute dépendre aussi du lieu.

![Et si toute la matière noire se repousse ? À la limite](img/tour62_tout_se_repousse_fr.png)

*Détails et réserves dans la [note V112](NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md).*

Cinq conditions, écrites avant le calcul, disent si cette version mérite de devenir la nouvelle VCG. J'en ai ajouté une sixième, oubliée au départ :

| | Condition | V38.3 | Un seul champ | En bref |
| :-: | :--- | :-: | :-: | :--- |
| 1 | Donner la bonne gravité sur toute la courbe des galaxies | ✅ | ❌ | Oui si la poussière est au repos. Mais elle ne se met pas au repos toute seule : 41 % de la gravité voulue. Ni c₂ ni des collisions n'y changent rien |
| 2 | Donner assez de matière noire jusqu'au bord des amas | 🟡 | 🟡 | Dans 12 amas suivis depuis le Big Bang, la gravité à R₅₀₀ est bonne à 6 % près. Dans les groupes, plus petits, le tri échoue |
| 3 | Ne pas s'emballer dans les vides de l'Univers | ❌ | ✅ | Plus de paroi, plus d'emballement |
| 4 | Avoir un bilan d'énergie positif | ❌ | 🟡 | Plus rien à expulser ; deux instabilités à surveiller |
| 5 | Dire où se trouve la poussière à chaque instant | ❌ | ❌ | La règle de la profondeur devait le dire ; elle a échoué |
| 6 | Respecter le Système solaire | ✅ | 🟡 | Le filtre s'y branche, et les deux paramètres vérifiés passent. Reste à choisir sa longueur et à finir un calcul |

**Bilan : mieux que la V38.3 là où elle bloquait, mais pas une nouvelle VCG.** Le conflit de fond tient en une phrase : pour que les galaxies se forment, la poussière doit tomber et s'agiter ; pour que la loi des galaxies marche, elle doit y être au repos.

**La dernière porte, AeST avec un petit Q₀, se ferme au tour 55** ([V105](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md)), sous réserve d'un calcul à faire vérifier.

**La suite :** il faut une cause connue qui calme la poussière. La condensation en est une : un fluide assez froid et assez dense devient superfluide et s'ordonne tout seul. Cette théorie est publiée depuis 2015 (Berezhiani et Khoury). Elle ressemble à la VCG d'origine, et elle a des difficultés connues avec le lentillage. **Testée au tour 56** ([V106](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md)) : elle calme bien la matière noire. **Au tour 57** ([V107](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md)), une simulation montre que le cœur se forme, à énergie conservée. Les points faibles sont la lumière, qui ne sent pas sa force, et la conservation du condensat. Le [tour 58](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md) a cherché à trancher le premier, sans y arriver faute de mesures. **Le [tour 60](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md) ferme les deux versions simples du superfluide :** sa répulsion ne s'éteint pas assez dans l'Univers jeune. Il reste à trouver ce qui l'allumerait tard, après z = 8 à 25. Le [tour 61](NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md) montre que la loi de température publiée ne convient pas. Le [tour 62](NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md) montre qu'une date d'allumage ne suffit sans doute pas non plus : il faut épargner les galaxies naines.

## Ce qui réfuterait la VCG

- Un excès de gravité confirmé dans les étoiles doubles très écartées, si la borne de Saturne tient.
- Une matière noire détectée en laboratoire, qui rendrait le champ inutile.
- La preuve qu'aucune fonction K ne peut à la fois faire grandir les structures et garder les galaxies sans poussière. Gemini a cru l'avoir au tour 48. Mon contre-exemple, l'escalier, est tombé au tour 49. Au tour 51, une fonction lisse y arrive, à condition que la poussière soit au repos. Au tour 52, elle ne s'y met pas toute seule. La question est devenue : qu'est-ce qui calme la poussière ? Au tour 53, ni le terme c₂ ni des collisions n'y arrivent. Au tour 54, même avec un frein ajouté à la main, aucune date ne passe toutes les épreuves.
- La preuve que rien, dans l'équation, ne peut calmer la poussière en quelques milliards d'années.
- Des groupes ou des elliptiques qui contredisent la règle de la profondeur. **C'est arrivé au tour 48.** La version à un seul champ, avec cette règle, ne tient donc pas en l'état. Il reste à voir si une autre règle sort de l'équation.

Le tour 25 a fait le calcul pour les télescopes à venir : sans doute [pas avant 2035](NOTE_V75_TOUR_25_VCG_REFUTABLE.md).

## Journal de la VCG

| Date | Changement |
| :--- | :--- |
| 14 décembre 2026 | V11.1 : première construction, arrêtée par la croissance des structures ([archive](../archive/v11.1/)) |
| 16 décembre | V38.3 : deux phases, loi μ₂D, filtre de 40 parsecs |
| 18 décembre | V40.2 : dernière extension numérotée ; plusieurs anciennes affirmations retirées |
| 18 décembre | V42 : la loi μ₂D a une action, mais elle est instable aux fortes gravités |
| 24 décembre | Tour 11 : la limite sur c₂ est calculée avec les données de 2026 |
| 27 décembre | Tour 26 : le déclin de 18 % du lentillage est abandonné |
| 28 décembre | Tour 36 : la bascule entre les deux phases est impossible telle qu'écrite |
| 29 décembre | Début de la reconstruction avec un seul champ |
| 30 décembre | [Tour 47](NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md) : la profondeur du puits remplace l'interrupteur. Fenêtre étroite, passé des galaxies non résolu |
| 30 décembre | [Tour 48](NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md) : le passé des galaxies a une solution, artificielle. La règle de la profondeur échoue sur les groupes et les elliptiques |
| 30 décembre | [Tour 49](NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md) : l'escalier est écarté, les fonctions lisses reviennent, le filtre du Système solaire est récupéré, l'équation passe le test du fond cosmologique |
| 31 décembre | [Tour 50](NOTE_V100_TOUR_50_FONCTION_LISSE.md) : une fonction lisse réussit quatre épreuves sur cinq, aucune les cinq. La simulation à une dimension est trop clémente |
| 31 décembre | [Tour 51](NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md) : une fonction de Gemini réussit les cinq épreuves, en trois dimensions. Mais la poussière tombée avant z = 2,4 ne sort qu'à moitié des galaxies |
| 1er janvier 2027 | [Tour 52](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md) : la gravité modifiée ne se forme pas toute seule, et le lentillage faible rejette la fonction de Gemini. Un frottement de la poussière réglerait le premier point |
| 1er janvier 2027 | [Tour 53](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md) : le terme c₂ et les collisions ne calment pas la poussière. Un frein lent et égal partout le ferait, mais le lentillage faible ne passe pas, même avec lui |
| 1er janvier 2027 | [Tour 54](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md) : aucune date de départ ne passe à la fois les galaxies et le lentillage. La version à un seul champ est close. AeST suit la même équation quand la poussière bouge |
| 1er janvier 2027 | [Tour 55](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md) : AeST avec un petit Q₀. Un seul coin reste possible, et les pulsars le ferment (calcul à vérifier) |
| 1er janvier 2027 | [Tour 56](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md) : la matière noire superfluide. Elle se calme au bon endroit, mais il manque l'énergie pour former le cœur |
| 2 janvier 2027 | [Tour 57](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md) : un halo qui se condense, à énergie conservée. Le cœur se forme, mais la force des phonons reste un problème |
| 2 janvier 2027 | [Tour 58](NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md) : la lumière et le gaz dans cinq spirales qui font loupe. Pas de verdict, les mesures publiées sont trop peu nombreuses |
| 2 janvier 2027 | [Tour 59](NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md) : l'énergie noire est-elle constante (idée de Valentin) ? 2027 ne suffira sans doute pas. Un pari est gelé pour les données complètes de DESI. Ce tour ne teste pas la VCG |
| 2 janvier 2027 | [Tour 60](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md) : la répulsion d'un superfluide dans l'Univers jeune. Constante, elle est fermée ; la loi publiée qui l'affaiblit ne suffit pas non plus |
| 2 janvier 2027 | [Tour 61](NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md) : la loi publiée pour éteindre la répulsion par le froid est impossible à l'équilibre. Pas de verdict ferme pour des lois plus raides |
| 2 janvier 2027 | [Tour 62](NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md) : si toute la matière noire se repousse, un interrupteur lié au temps est « à la limite » pour les galaxies et les amas, mais il viderait les naines |
