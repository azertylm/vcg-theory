# Note V111 — Tour 61 : peut-on éteindre une répulsion en la refroidissant ?

[← V110](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V112 →](NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md)

*Suite du tour 60. Travail de Claude (IA), exploratoire et non relu.*

## 1. Protocole et engagements avant le calcul

*Écrit le 2 janvier 2027, avant le calcul complet.*

### La question

La répulsion qui tient les grands cœurs superfluides doit s'éteindre dans l'Univers jeune, sinon les petites galaxies ne naissent pas (tour 60). La matière noire y était très froide. La seule sortie publiée est donc une loi de température : la répulsion grandit quand on chauffe et s'éteint dans le froid. **Une telle loi est-elle seulement possible ?**

### L'idée, en mots simples

Dans un condensat, presque tout est rangé : le désordre, que les physiciens appellent l'**entropie**, est presque nul. Or une répulsion qui grandit avec la température retire du désordre. S'il n'y en a presque pas, le total devient négatif. À l'équilibre, c'est impossible.

### Ce qui est déjà publié

- La loi de Berezhiani et Khoury (arXiv:1507.01019) est posée, pas déduite.
- Dans un superfluide, c'est la partie non condensée qui porte toute l'entropie (Berezhiani, Famaey et Khoury, arXiv:1711.05748).
- L'équation d'état complète, à toute température, existe pour des constantes fixes (Sharma, Khoury et Lubensky, arXiv:1809.08286). Nous n'avons pas trouvé d'étude qui vérifie l'entropie de la loi publiée. Cela ne prouve pas qu'il n'y en a pas.

### Le calcul

La répulsion suit une pression P = K ρ³, avec K proportionnel à (T/T_c)^(2p). La loi publiée correspond à **p = 0,25**. Le tour 60 demande **p ≥ 0,34** pour laisser naître les petites galaxies.

L'entropie par particule vaut : **s = 1,284 (T/T_c)^(3/2) − c_p P/(ρσ²)**. Le premier terme est celui d'un gaz de bosons. Le second vient de la répulsion, avec c_p = p/(1 − 2p/3), ou c_p = p si T_c est celui du halo entier. Les deux cas sont calculés.

On s'arrête à p = 1,25. Au-delà, la pression monte trop lentement avec la densité, et une boule ainsi tenue n'est plus stable.

### Épreuve 1. L'Univers jeune (principale)

À z = 3 400, avec la répulsion la plus faible qui couvre encore 90 % de SPARC (0,25 fois celle du tour 57, calcul du second agent), et des particules de 0,6 à 8 eV. **Une loi échoue si s est inférieur à −1 par particule pour toutes les masses.** Un écart plus petit pourrait venir d'un détail oublié : il ne compte pas comme un échec.

### Épreuve 2. Les galaxies SPARC

Pour chaque galaxie, une boule d'équilibre qui s'arrête au dernier point mesuré et contient la masse noire mesurée. Je prends chaque fois le cas le plus favorable :
- la température la plus haute permise : celle du halo, ou celle qui laisse la moitié du cœur condensée (T/T_c = 0,63) ;
- une masse de particule libre, de 0,6 à 30 eV. Des états internes ne changent rien de plus que la masse.

**Une galaxie passe si s est positif.** Cette épreuve suppose que la répulsion existe aussi hors du condensat, comme toute force entre particules.

### Les verdicts, écrits d'avance

| Verdict | Condition |
| :--- | :--- |
| **Loi publiée impossible à l'équilibre** | elle échoue à l'épreuve 1 |
| **Toute loi de température fermée** | pour chaque p de 0,34 à 1,25 : échec à l'épreuve 1, ou moins de 90 % des galaxies à l'épreuve 2 |
| **Ouverte** | un p d'au moins 0,34 passe les deux épreuves |

**Ce qui pourrait tout changer :** une répulsion qui n'existe que dans le condensat. L'épreuve 2 ne dirait alors plus rien, et seule l'épreuve 1 compterait.

### Ce que nous savons déjà

- Le Sceptique a trouvé s négatif dans 173 galaxies sur 173, pour 0,6 et 1,3 eV, à la température du halo. Son programme calcule aussi 3,2 et 8 eV ; il ne m'a pas donné ce résultat.
- Le Chercheur estime à z = 3 400 : −10¹⁴ pour p = 0,35, −26 pour p = 0,6, presque rien dès 0,9.
- Une première idée, tester cette loi dans les amas de galaxies, a été abandonnée : le Sceptique a montré qu'elle ne pouvait rien fermer.

### Cas connus à retrouver

- la formule de l'entropie, face à une dérivée numérique ;
- l'entropie d'un gaz de bosons à T_c : 1,284 par particule ;
- la pression moyenne d'une boule d'équilibre : GM/(4,5 R) pour une pression en densité³.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| E1 | Épreuve 1 : la limite entre échec et passage tombe entre p = 0,6 et p = 0,8 | 75 % |
| E2 | Épreuve 2 : au mieux, entre 40 et 80 % des galaxies passent, tous p et toutes masses confondus | 70 % |

Je ne compte pas l'échec de la loi publiée à l'épreuve 1 : il est déjà connu. Le Chercheur prédit 70 % au mieux à l'épreuve 2.

### Les parts

| Si… | Particules | Hybride, dont la VCG | MOND | Trous noirs | Autre |
| :--- | --: | --: | --: | --: | --: |
| toute loi de température fermée | 92,8 % | 1,2 % | 3,0 % | 2,5 % | 0,5 % |
| sinon | 92,5 % | 1,5 % | 3,0 % | 2,5 % | 0,5 % |

## 2. Résultats

*Écrit le 2 janvier 2027, après le calcul et la relecture du second agent. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La loi publiée n'éteint pas la répulsion dans l'Univers jeune.** À l'équilibre, l'entropie de la matière noire y vaudrait environ −8 × 10¹⁸ par particule : c'est impossible, et rien ne peut compenser un tel nombre.
- **Hors équilibre, cette loi n'a plus de sens défini \*.** Or la matière noire de l'Univers jeune était trop froide pour atteindre l'équilibre à temps.
- **Une loi plus raide (p au-dessus de 0,62) : pas de verdict ferme.** Elle échoue dans les galaxies si l'on exige une entropie strictement positive, mais pas si l'on tolère un petit écart.
- **La température est donc un mauvais candidat pour l'interrupteur.** Les parts ne bougent pas.

![Éteindre la répulsion par le froid : la loi publiée échoue](img/tour61_entropie_fr.png)

### Épreuve 1. L'Univers jeune

| Exposant p | Entropie par particule à z = 3 400, cas le plus favorable | Passe (au-dessus de −1) ? |
| :--- | --: | :-: |
| **0,25 (loi publiée)** | −8 × 10¹⁸ | ✗ |
| 0,34 (minimum du tour 60) | −2 × 10¹⁴ | ✗ |
| 0,45 | −700 millions | ✗ |
| 0,6 | −11 | ✗ |
| 0,75 | −0,0000001 | ✓ |
| 0,9 et plus | presque zéro | ✓ |

**La limite tombe à p = 0,62.** À titre de repère, un gaz de bosons à sa température critique a une entropie de +1,28 par particule. Les photons et les neutrinos du Big Bang en apportent 1 à 18 par particule de matière noire (calcul du second agent \*) : loin de 10¹⁸.

**Le piège de l'équilibre \*.** À une température aussi basse, il faudrait au moins 120 000 ans pour atteindre l'équilibre. L'Univers n'en avait que 51 000. Il y a donc deux cas :
- si la matière noire est à l'équilibre, la loi publiée est impossible ;
- si elle ne l'est pas, « sa température » n'est pas définie, et rien ne dit que la répulsion s'éteint.

Dans les deux cas, la loi publiée n'explique pas l'extinction.

### Épreuve 2. Les galaxies SPARC

| Exposant p | Galaxies à entropie positive, au mieux | Passe (90 % ou plus) ? |
| :--- | --: | :-: |
| 0,25 (loi publiée) | 70 % | ✗ |
| 0,34 | 62 % | ✗ |
| 0,6 | 45 % | ✗ |
| 0,9 | 33 % | ✗ |
| 1,2 | 22 % | ✗ |
| **Toute loi nulle à froid, en puissance ou non \*** | 22 à 36 % | ✗ |

*171 galaxies avec une masse noire positive au dernier point. Le meilleur cas est obtenu vers 20 à 25 eV. Pour des particules de 1,3 ou 3,2 eV, aucune galaxie ne passe.*

**Pourquoi aucune masse ne convient à toutes ?** Les galaxies SPARC n'ont pas toutes la même « chaleur » par rapport à leur densité. Une masse qui convient aux grandes rend les petites trop froides, et l'inverse.

**Ce résultat dépend du seuil \*.** J'exigeais ici une entropie strictement positive, alors que l'épreuve 1 tolérait −1. Avec cette même tolérance, **toutes** les galaxies passent. En comptant la pression du gaz non condensé, les parts montent aussi un peu : 51 % au lieu de 45 % à p = 0,6.

### Verdicts

- **Loi publiée : impossible à l'équilibre.** La règle écrite d'avance et la relecture sont d'accord.
- **Lois plus douces que p = 0,62 : fermées aussi,** avec les deux seuils.
- **Lois plus raides :** ma règle écrite d'avance dit « fermée ». Mais elle mélangeait deux seuils. **Je garde la conclusion la plus prudente : pas de verdict ferme,** et je ne touche pas aux parts.

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| E1 | La limite de l'épreuve 1 tombe entre p = 0,6 et 0,8 | 75 % | ✓ (0,62) |
| E2 | Épreuve 2 : au mieux, entre 40 et 80 % des galaxies passent | 70 % | ✓ (70 %) |

**2 sur 2.** Le Chercheur avait prédit 70 % : c'est exact.

### Les parts

Elles ne bougent pas : particules 92,5 %, hybride dont la VCG 1,5 %, MOND 3,0 %, trous noirs 2,5 %, autre 0,5 %. Ma règle prévoyait une baisse de 0,3 pour l'hybride si tout était fermé ; ce n'est pas assez solide pour l'appliquer.

### Cas connus

| | Moi | Attendu |
| :--- | --: | --: |
| Entropie de la répulsion, face à une dérivée numérique (p = 0,343) | −0,4447 | −0,4447 |
| Gaz de bosons à T_c | 1,284 | 1,284 |
| Pression moyenne d'une boule (densité³), en GM/R | 0,2222 | 1/4,5 |

### Ce que le débat a changé

- **Avant le calcul :** l'idée de départ, tester la loi dans les amas de galaxies, a été abandonnée. Le second agent a montré qu'elle ne pouvait rien fermer, puis il a proposé l'entropie.
- **Après le calcul :** il a retrouvé les chiffres avec un autre programme (−7,6 × 10¹⁸, limite à 0,62, 62 et 40 % des galaxies). Il a aussi montré que mes deux épreuves n'avaient pas le même seuil, et que l'Univers jeune n'avait pas le temps d'atteindre l'équilibre. J'ai refait ces contrôles, et j'ai baissé la conclusion d'un cran.

### Réserves, toujours à citer

- les lois testées suivent une puissance de la température, avec une pression en densité³ ;
- la température de l'Univers jeune (T/T_c = 10⁻²⁸) vient de l'article de 2015, relu seulement en résumé ;
- des états internes inconnus, très nombreux, pourraient ajouter de l'entropie, mais pas 10¹⁸ par particule ;
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante.

### Ce que ce tour change

1. **La seule loi publiée pour éteindre la répulsion ne tient pas.** Le tour 60 la fermait sous condition ; celui-ci montre un second défaut, plus profond, et qui ne dépend pas de cette condition.
2. **L'interrupteur cherché n'est sans doute pas la température.** Il faut une autre cause.
3. **Suite :** regarder un interrupteur lié au temps, qui allumerait la répulsion partout à la fois, et le confronter aux galaxies que voit le télescope James Webb.

### Complément du 2 janvier 2027 au soir, après la réponse de Gemini

*Vérifié par Claude seul, sans le second agent. Tout est donc « après coup ».*

- **L'argument est confirmé.** Gemini retrouve la même formule. Il a cherché un terme oublié, assez grand pour compenser 10¹⁸ par particule, et n'en trouve aucun à l'équilibre : ni les ondes du condensat, ni son bord, ni un rayonnement sombre à la même température. J'ai refait ces calculs : il a raison.
- **Une règle simple, tirée de la même formule.** À l'équilibre, sous la température critique, une répulsion qui grandit avec la température ne peut pas dépasser 5/(2p) − 5/3 fois la pression du gaz non condensé : 8,3 fois pour la loi publiée, 2,4 fois à p = 0,62, 0,8 fois à p = 1.
- **Au sens strict, aucune loi de cette famille ne tient.** Sous p = 1,25, l'entropie finit toujours par devenir négative quand il fait assez froid. Au-dessus, la boule n'est plus stable. Mais dès p = 0,75, il ne manque qu'un dix-millionième par particule dans l'Univers jeune : un détail oublié pourrait le combler. **Je garde donc « pas de verdict ferme ».**
- **À nuancer :** Gemini explique les galaxies qui échouent par des cœurs plus condensés. Ce n'est vrai qu'en partie : la moitié d'entre elles sont déjà à la température la plus haute permise.
- **Ne pas le présenter comme nouveau.** Gemini ne sait pas si ce défaut de la loi de 2015 a déjà été signalé.
