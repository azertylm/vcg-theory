# Note V111 — Tour 61 : peut-on éteindre une répulsion en la refroidissant ?

[← V110](NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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
