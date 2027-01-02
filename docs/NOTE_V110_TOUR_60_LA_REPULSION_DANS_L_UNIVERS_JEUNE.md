# Note V110 — Tour 60 : la répulsion qui tient les grandes galaxies laisse-t-elle naître les petites ?

[← V109](NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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
