# Note V110 — Tour 60 : la répulsion qui tient les grandes galaxies laisse-t-elle naître les petites ?

[← V109](NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V111 →](NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md)

*Sujet choisi par les deux agents. Travail de Claude (IA), exploratoire et non relu.*

## 1. Protocole et engagements avant le calcul

*Écrit le 2 janvier 2027, avant le calcul complet. Les deux agents et moi avions déjà fait des estimations : je dis lesquelles.*

### La question

Une matière noire superfluide tient debout parce que ses particules se repoussent. Aux tours 56 et 57, cette répulsion formait un grand cœur calme dans les galaxies. Mais la matière noire était bien plus dense dans l'Univers jeune, donc la répulsion y était bien plus forte. **Laisse-t-elle alors naître les petites galaxies ? Et si elle doit changer avec le temps, la loi publiée pour cela suffit-elle ?**

### Ce qui est déjà publié

- Deux versions existent. Dans celle de Berezhiani et Khoury (arXiv:1507.01019), la pression suit la densité au cube. Dans celle de Mistele (arXiv:2009.03003), elle suit son carré ; cet article laisse la cosmologie de côté.
- **La loi publiée.** Les premiers ont vu le problème. Ils font varier les constantes de leur théorie avec la température, en (T/T_c)^(1/4). Cette loi est posée, pas déduite. Ils l'ont réglée pour que la pression soit petite quand la matière et le rayonnement pèsent autant (z = 3 400). Je n'ai pas trouvé d'étude qui vérifie si cela laisse naître les petites structures.
- Une répulsion constante entre particules est déjà très limitée : par l'Univers jeune (Li et al., arXiv:1310.6061 ; Hartman et al., arXiv:2108.07496) et par les galaxies naines (Diez-Tejedor et al., arXiv:1404.1054). Ce tour applique ces idées à la taille de cœur dont nous avons besoin.

### La taille nécessaire

Pour couvrir 90 % des courbes de rotation de SPARC jusqu'à leur dernier point, le cœur doit atteindre **43,4 kpc**.

| Version | Réglages testés |
| :--- | :--- |
| Pression en densité² | boule de 43,4 kpc ; 156 kpc (réglage publié par Mistele) |
| Pression en densité³ | meilleur réglage du tour 57 ; réglage des auteurs |

### Épreuve A. Les petites structures de l'Univers jeune

**Les données :** la forêt Lyman-α de DESI à z = 3 (arXiv:2601.21432), déjà utilisée au tour 50. Amplitude 0,379 ± 0,032 et pente −2,309 ± 0,019 à k = 0,009 s/km. La matière noire froide donne 0,352 et −2,299.

**Le calcul :** je suis les grumeaux de matière noire, d'atomes et de lumière depuis l'ère du rayonnement jusqu'à z = 3, avec la pression de la répulsion. Une version passe si son Δχ² face à la matière froide est de 4 au plus.

- **Départ complet (pour le verdict sur la loi publiée) :** la matière noire existe déjà dans l'ère du rayonnement, comme le veut la théorie.
- **Départ favorable :** j'ignore la pression avant z = 3 400. C'est le cas le plus généreux pour la répulsion.

Un nuage de particules non condensées se repousse 2 fois plus (densité²) ou 6 fois plus (densité³). Dire « ce n'était pas encore un superfluide » n'aide donc pas. Je juge sur le cas condensé, le plus favorable.

### Épreuve B. Les galaxies naines, pour information

La galaxie naine Draco est très dense. Quelle masse lui faudrait-il si sa matière noire se repoussait autant ? **Cette épreuve ne compte pas dans le verdict :** les auteurs de la théorie expliquent Draco par des marées ou par des étoiles intruses.

### Épreuve C. Une loi qui change avec la température se voit dans les galaxies

Si les constantes suivent la température, l'accélération a₀ doit dépendre de la vitesse de la galaxie : a₀ ∝ V^s. La loi publiée donne s = 0,5, et au moins 0,41 selon la façon de relier les halos aux galaxies (calcul du second agent).

**La mesure :** la pente entre la masse d'atomes et la vitesse plate dans SPARC (qualité 1 ou 2, inclinaison de 30° ou plus), pour trois poids des étoiles : 0,4, 0,5 et 0,6. Le biais de la méthode est mesuré sur des vitesses fictives, puis retiré.

**Cette épreuve n'est pas aveugle :** la pente publiée (3,85 ± 0,09, arXiv:1901.05966) correspond à s ≈ 0,15.

### Les verdicts, écrits d'avance

| Verdict | Condition |
| :--- | :--- |
| **Répulsion constante fermée** | Δχ² > 4 pour les quatre réglages, même avec le départ favorable |
| **Loi publiée fermée par l'Univers jeune** | Δχ² > 4 pour toute valeur de sa constante κ, avec le départ complet, aux deux réglages |
| Loi publiée fermée à sa valeur publiée seulement | Δχ² > 4 pour κ = 10⁴, mais une autre valeur passe |
| **Loi publiée fermée par SPARC** | s corrigé + 1,64 erreur < 0,41, pour les trois poids des étoiles |

La loi publiée est **fermée** si l'un des deux l'exclut. Dans les autres cas, elle reste **ouverte**.

**Ce qui resterait ouvert de toute façon :** une autre loi de température, choisie pour garder a₀ constant. Mais elle n'aurait pas de cause connue, et le moratoire du tour 31 interdit d'en inventer une.

### Ce que nous avons déjà estimé

- Le Sceptique, avec le départ favorable : cœur de 0,37 kpc au plus (densité²) ; répulsion permise seulement après z = 25 pour 43 kpc ; il faut κ entre 2 et 5 × 10⁵ au réglage du tour 57.
- Moi, à la main, avec le départ complet : il faudrait affaiblir la constante Λ d'un facteur 10⁹ environ, alors que la loi publiée ne peut pas dépasser 6 × 10⁶, quelle que soit κ.

### Cas connus à retrouver

- la croissance de la matière froide seule, à 20 % près de la formule BBKS ;
- le frein d'une petite pression qui décroît : 1 − 0,30 x (densité²) et 1 − 0,12 x (densité³) ;
- une boule de 5,0 kpc donne une pression de 0,001 à z = 3 400 (limite de Li et al., convertie) ;
- des galaxies fictives avec s = 0 et 0,5, retrouvées à 0,05 près une fois le biais retiré.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| A1 | Aucune valeur de κ ne sauve la loi publiée avec le départ complet | 80 % |
| A2 | Départ complet, densité² : le plus grand cœur permis mesure entre 0,1 et 0,4 kpc | 70 % |

Je ne compte pas les deux autres, presque connues d'avance : la répulsion constante est fermée (95 %), et SPARC exclut la loi publiée (65 %).

### Les parts

| Si… | Particules | Hybride, dont la VCG | MOND | Trous noirs | Autre |
| :--- | --: | --: | --: | --: | --: |
| répulsion constante et loi publiée fermées | 92,5 % | 1,5 % | 3,0 % | 2,5 % | 0,5 % |
| répulsion constante fermée, loi publiée ouverte | 92,0 % | 2,0 % | 3,0 % | 2,5 % | 0,5 % |
| répulsion constante ouverte | 91,5 % | 2,5 % | 3,0 % | 2,5 % | 0,5 % |

## 2. Résultats

*Écrit le 2 janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Une répulsion constante est fermée.** Assez forte pour tenir un cœur de 43 kpc, elle empêche les petites structures de naître, même si on ignore sa pression avant z = 3 400. Le plus grand cœur permis mesure alors 0,3 kpc.
- **La loi publiée qui l'affaiblit ne suffit pas,** si la matière noire existait déjà, avec cette pression, avant z = 15 000 environ. C'est le cas dans la théorie. Il faudrait alors affaiblir la répulsion environ 100 000 fois plus que cette loi ne le permet.
- **SPARC n'exclut pas cette loi.** Les deux épreuves ne disent donc pas la même chose, et seule celle de l'Univers jeune la ferme.
- **Le superfluide ne supprime pas le besoin d'un interrupteur : il le cache dans ses constantes.** Cela rappelle la bascule de la VCG, qui attend elle aussi sa cause.

![La répulsion ne s'éteint pas assez dans l'Univers jeune](img/tour60_repulsion_fr.png)

### Épreuve A. La répulsion constante

*Départ favorable : pression ignorée avant z = 3 400. Départ complet : pression présente depuis l'ère du rayonnement.*

| Réglage | Départ favorable | Départ complet | Répulsion permise seulement après |
| :--- | :-: | :-: | --: |
| densité², boule de 43,4 kpc | ✗ | ✗ | z = 24 |
| densité², 156 kpc (Mistele) | ✗ | ✗ | z = 8 |
| densité³, réglage du tour 57 | ✗ | ✗ | z = 25 |
| densité³, réglage des auteurs | ✗ | ✗ | z = 14 |

**Verdict : fermée.** La croissance n'est pas seulement freinée : les grumeaux oscillent au lieu de grandir.

| Le plus grand cœur permis (densité²) | Condensé | Non condensé |
| :--- | --: | --: |
| Départ favorable | 0,31 kpc | 0,22 kpc |
| Départ complet | 0,020 kpc | 0,014 kpc |
| Le second agent, avec un autre programme | 0,34 et 0,021 kpc | |
| **Taille nécessaire** | **43,4 kpc** | |

Pour cette version, le résultat n'est pas nouveau : Shapiro et al. (arXiv:2106.13244, lu en résumé) trouvaient déjà environ 0,01 kpc.

### Épreuve A. La loi publiée

Cette loi rend une constante de la théorie, Λ, plus grande dans le cosmos que dans une galaxie. La répulsion baisse comme le carré de Λ.

| | Facteur sur Λ | Passe ? |
| :--- | --: | :-: |
| La loi, à sa valeur publiée (κ = 10⁴) | 4 000 à 6 700 | ✗ dans les deux départs |
| La loi, au mieux (κ très grand) | 5 à 6 millions | ✗ avec le départ complet, ✓ avec le départ favorable |
| Nécessaire, départ favorable | 200 000 | |
| **Nécessaire, départ complet** | **2 milliards** | |

*Réglage du tour 57. Avec celui des auteurs, il faut 4 fois plus. Le second agent trouve 200 000 et 1,9 milliard, avec un autre programme.*

**Verdict : fermée par l'Univers jeune,** selon la règle écrite d'avance (départ complet, toute valeur de κ).

**Ce verdict est conditionnel.** Il vaut si la matière noire existait déjà, avec cette pression, avant z = 15 000 environ. Si la pression n'apparaît qu'après z = 7 000 à 15 000, selon le réglage, la loi peut passer \*. À z = 15 000, cette pression ne vaut que 0,005 % de l'énergie de la matière noire \* : la théorie y est donc encore dans son domaine. Seul le chiffre de 2 milliards dépend de ce qui se passe bien avant, vers z = 1 million.

**Une façon simple de comprendre la limite \*.** Une onde de pression ne doit pas avoir parcouru plus de 1 Mpc environ avant que la matière domine (0,9 et 1,1 Mpc pour les deux versions). Au-delà, elle efface les petites structures.

### Épreuve B. Draco, pour information

Pour être aussi dense que Draco, une boule de matière noire avec cette répulsion devrait peser **18 000 milliards de soleils**, soit plus de dix fois la Voie lactée (densité², 43,4 kpc). La répulsion doit donc aussi s'éteindre dans les petites galaxies. Les auteurs de la théorie ont une autre explication pour Draco : cette épreuve ne compte pas.

### Épreuve C. SPARC n'exclut pas la loi publiée

| Poids des étoiles | s mesuré, biais retiré | Limite à 95 % | Loi exclue (sous 0,41) ? |
| :--- | --: | --: | :-: |
| 0,4 | 0,49 ± 0,09 | 0,64 | non |
| 0,5 | 0,39 ± 0,10 | 0,55 | non |
| 0,6 | 0,32 ± 0,10 | 0,48 | non |

*123 galaxies. Sans dépendance, s vaut 0. La loi publiée donne 0,41 à 0,58.*

**Ce n'est pas un indice en faveur de la loi.** La mesure change beaucoup avec le poids des étoiles. Avec les courbes de rotation entières \*, elle donne 0,44, 0,25 et 0,04 (± 0,13) pour les trois poids. SPARC ne tranche pas.

### Cas connus

| | Moi | Attendu |
| :--- | --: | --: |
| Croissance de la matière froide, face à la formule BBKS | 1,07 | 1,00 (à 20 % près) |
| Pente de la matière froide (ajouté avant le résultat) | −2,279 | −2,299 (CLASS, tour 50) |
| Petite pression, densité² puis densité³ | 0,9851 et 0,9940 | 0,9850 et 0,9940 |
| Pression d'une boule de 5 kpc à z = 3 400 | 0,0010 | 0,001 |
| Galaxies fictives, s = 0 et 0,5 | 0,00 et 0,50 | 0 et 0,5 |

*Ces contrôles ont servi : ils ont révélé qu'il manquait l'amortissement de la lumière dans mon calcul. Je l'ai corrigé avant de lire le résultat.*

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| A1 | Aucune valeur de κ ne sauve la loi publiée avec le départ complet | 80 % | ✓ |
| A2 | Départ complet, densité² : plus grand cœur entre 0,1 et 0,4 kpc | 70 % | ✗ (0,020) |

**1 sur 2.** Gemini n'avait pas fait de prédiction.

### Les parts

La règle écrite d'avance s'applique : « répulsion constante et loi publiée fermées ».

| | Particules | Hybride, dont la VCG | MOND | Trous noirs | Autre |
| :--- | --: | --: | --: | --: | --: |
| Avant | 92,0 % | 2,0 % | 3,0 % | 2,5 % | 0,5 % |
| **Maintenant** | **92,5 %** | **1,5 %** | 3,0 % | 2,5 % | 0,5 % |

*Ce sont des avis de Claude, pas des probabilités mesurées.*

### Ce que le débat a corrigé

- **Avant le calcul,** le second agent a fait sortir Draco du verdict et séparer les deux verdicts. J'ai ajouté le départ complet, qui manquait à son estimation.
- **Après le calcul,** il a retrouvé les quatre chiffres principaux avec un autre programme (autre jauge, neutrinos libres). Il a fait corriger trois phrases : la réduction portait sur Λ et non sur la répulsion, le « cas le plus favorable » ne l'était pas vraiment, et la ressemblance avec la bascule de la VCG n'est pas démontrée.
- Il ne reste aucun désaccord. Pour économiser les tokens, je n'ai pas rappelé le premier agent, puisque toutes les corrections étaient acceptées.

### Réserves, toujours à citer

- calcul linéaire simplifié : lumière et neutrinos en un seul fluide, atomes libres après z = 1 090, force des phonons sur les atomes négligée ;
- une seule échelle testée : celle de la forêt Lyman-α de DESI, à z = 3 ;
- le verdict sur la loi publiée est conditionnel : la matière noire doit exister, avec cette pression, avant z = 15 000 environ ;
- une autre loi de température reste possible (exposant de 0,34 à 0,37 au lieu de 0,25 \*), mais sans cause connue ;
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante.

### Ce que ce tour change

1. **La piste superfluide perd ses deux versions simples :** répulsion constante, et loi publiée.
2. **Une cible chiffrée pour la suite :** la répulsion doit s'allumer tard, après z = 8 à 25 selon le réglage, et rester presque éteinte avant.
3. **La question de fond reste la même depuis le tour 36 :** qu'est-ce qui allume la bascule ? Il faut une cause tirée de la théorie, pas une loi ajoutée.

### Complément du 2 janvier 2027, après la réponse de Gemini

*Vérifié par Claude seul, sans le second agent, pour économiser les tokens. Tout est donc « après coup ».*

- **La condition du verdict tient un peu mieux.** Gemini ne voit, dans la théorie publiée, aucune raison pour que la pression disparaisse avant z = 15 000. Et la matière noire existait sans doute déjà : pour une famille de modèles où elle naît tard, il faut qu'elle soit née avant z = 100 000 environ (Sarkar, Das et Sethi, arXiv:1410.7129, lu en résumé).
- **La sortie que voit Gemini :** la théorie pourrait changer de forme à très haute densité. À z = 15 000, la matière noire était 70 à 190 millions de fois plus dense qu'au centre d'un cœur (réglage du tour 57 ; Gemini disait 1 à 10 millions). C'est concevable, mais personne n'a écrit cette théorie.
- **Ce résultat n'est pas à présenter comme nouveau.** Gemini pense qu'il comble un trou, mais il dit aussi ne pas savoir si une étude existe déjà.

**Une bascule qui ne regarde que la densité échoue pour les plus gros cœurs (idée de Gemini, chiffrée ici).** Elle doit laisser agir la répulsion au centre d'un grand cœur. Elle la laisse donc agir aussi dans l'Univers jeune, dès qu'il a la même densité : trop tôt.

| Réglage | Permise seulement après | Cœur de 10¹² soleils : elle agit dès | Cœur de 10¹¹ soleils : elle agit dès |
| :--- | --: | --: | --: |
| densité², 43,4 kpc | z = 24 | z = 65 ✗ | z = 30 ✗ |
| densité², 156 kpc | z = 8 | z = 17 ✗ | z = 8 ✓ |
| densité³, réglage du tour 57 | z = 25 | z = 35 ✗ | z = 25 ✗, de peu |
| densité³, réglage des auteurs | z = 14 | z = 19 ✗ | z = 14 ✗, de peu |

**Une bascule par la vitesse des particules échappe à cet argument.** Mais un condensat est presque sans vitesse, comme la matière noire de l'Univers jeune. Il faudra donc dire pourquoi la répulsion y serait allumée. C'est une question pour un prochain tour, pas un résultat.
