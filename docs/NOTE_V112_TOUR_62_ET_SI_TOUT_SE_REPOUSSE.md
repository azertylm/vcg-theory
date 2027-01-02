# Note V112 — Tour 62 : et si toute la matière noire se repousse ?

[← V111](NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Suite des tours 57, 60 et 61. Travail de Claude (IA), exploratoire et non relu. La théorie testée est celle de Berezhiani et Khoury, pas la VCG.*

## 1. Protocole et engagements avant le calcul

*Écrit le 2 janvier 2027, avant le calcul sur les amas et sur les galaxies.*

### La question

Une matière noire superfluide tient debout parce que ses particules se repoussent. Cette répulsion doit s'éteindre dans l'Univers jeune (tour 60), et la température ne sait pas le faire (tour 61). Reste l'idée la plus simple : **un interrupteur lié au temps, qui allume la répulsion partout à la même date.** Peut-il laisser intacts les amas de galaxies proches, et donner un cœur superfluide à 90 % des galaxies ?

### Ce qui change depuis le tour 57

**Au tour 57, seule la matière condensée se repoussait. C'est contraire à l'équation publiée par les auteurs de la théorie.** Pour des particules qui se repoussent au contact, trois par trois, la matière non condensée se repousse aussi, et **6 fois plus** (Sharma, Khoury et Lubensky, arXiv:1809.08286, ouvert et lu). La pression vaut K ρ³ g(f), où f est la part condensée et g(f) = 6 − 9f² + 4f³ : 6 sans condensat, 1 quand tout est condensé.

Gemini l'avait rappelé. Son autre idée, juger avec un petit grumeau sombre (l'objet H), est abandonnée : ce grumeau est peut-être une petite galaxie lumineuse (He et al. 2025, arXiv:2506.07978). **Les amas proches sont une meilleure horloge.**

### Les amas

Douze amas de l'échantillon X-COP, vus tels qu'ils étaient il y a 0,64 à 1,19 milliard d'années. Leur masse est mesurée par leur gaz chaud. Elle suit un profil ordinaire (NFW), à 10 % près en moyenne, jusqu'à 1 % de leur rayon R500 (Eckert et al. 2022, arXiv:2205.01110). Je prends les masses, rayons et concentrations publiés (Ettori et al. 2019, arXiv:1805.00035), et j'ajoute une galaxie centrale qui complète la masse publiée à 0,05 R500.

**Deux départs.** Si la répulsion a déjà agi, le profil mesuré en porte la trace : partir de lui la compterait deux fois. Je calcule donc deux cas : la concentration mesurée, puis la même augmentée de 0,113 dex, soit environ celle d'un amas ordinaire. La perte est toujours comptée par rapport à la masse publiée.

### La simulation

Le programme du tour 57, scénario « collé », avec la loi complète g(f). Avant l'allumage, la matière noire est ordinaire : ni répulsion, ni collisions. Si les collisions existaient avant la répulsion, le condensat n'aurait rien pour le tenir. L'allumage est lent : un allumage brusque ferait exploser les petits halos. Ensuite, l'énergie totale est conservée. Le calcul est fait avec deux traitements du gaz autour du condensat : le seuil du gaz parfait (comme au tour 57), et l'écart d'énergie de Hartree-Fock.

**Réglages :** m²/α = 0,31 ; 0,5 ; 0,6 ; 0,7 ; 0,85 ; 1 ; 1,3 ; 2 et 3 eV² (plus il est grand, plus la répulsion est faible) ; a₀ = 0,5, 0,7 et 0,9 × 10⁻¹⁰ m/s² ; collisions aux deux bords de la fenêtre du tour 56 ; particule de 1,3 eV. Soit 54 réglages.

### Les épreuves

**Épreuve 1, les amas.** Un réglage est **toléré** si, 9 milliards d'années après l'allumage, la masse totale des 12 amas a baissé de 30 % au plus, en médiane, dans 0,05 R500 et dans 0,1 R500, pour au moins un des deux départs. C'est trois fois l'écart mesuré.

**Contre-calcul sans simulation.** À l'équilibre, la pression de la répulsion ne peut pas dépasser celle qu'il faut pour porter le halo mesuré. Je calcule ce rapport à 0,05 et 0,1 R500, avec g = 6 et g = 1. S'il dépasse 1 avec g = 1, en médiane, le réglage n'est pas toléré, quelle que soit l'histoire.

**Épreuve 2, les galaxies.** Les critères du tour 57 : S1 (le cœur contient le dernier point mesuré), S2 (les étoiles), S3 (la masse vue par la lumière, à 50, 100 et 200 kpc).
- **« Tôt » :** 10 milliards d'années, pour les réglages tolérés par les amas.
- **« Tard » :** 0,64 milliard d'années, pour tous les réglages. La répulsion se serait allumée après le départ de la lumière des douze amas. J'ajoute des collisions 15,6 fois plus rapides que le bord bas, pour garder le même nombre de collisions qu'en 10 milliards d'années.

Balayage sur 25 galaxies. Ensuite, dans chaque cas, les 175 galaxies avec les deux traitements du gaz, pour les trois meilleurs réglages (S2 et S3 d'abord, puis S1) et pour celui qui couvre le plus de galaxies.

### Les verdicts, écrits d'avance

| Verdict | Condition, sur les 175 galaxies |
| :--- | :--- |
| **Ouverte** | « tôt », un réglage passe S2 et S3, avec S1 à 95 % ou plus ; les amas y perdent 10 % au plus dans les deux départs ; le tout avec les deux traitements du gaz |
| **À la limite** | sinon, « tôt », un réglage toléré passe S2 et S3, avec S1 à 85 % ou plus |
| **En sursis** | sinon, la même chose « tard » : la répulsion aurait moins de 0,64 milliard d'années |
| **Fermée** | le meilleur S1 est sous 50 %, « tôt » (réglages tolérés) et « tard » |
| **Défavorisée** | tous les autres cas |

« Fermée » voudrait dire : avec ce modèle en boule, le scénario « collé » et la loi publiée. **Ce qui pourrait tout changer :** une répulsion qui n'existe que dans le condensat. Personne n'en a publié de cause, et ce tour n'en dit rien.

### Ce que nous savons déjà

- Au tour 57, avec le condensat seul, le scénario « collé » couvrait 88 % des galaxies.
- En testant le programme sur un halo simple de 1,4 × 10¹² soleils, sans étoiles, j'ai vu qu'au réglage du tour 57 la masse dans 50 kpc tombe à 1,3 × 10¹¹ soleils, soit la moitié d'un halo ordinaire. S3 est donc menacé.
- Le Chercheur estime à la main, à 0,05 R500, un rapport de pression de 3 avec g = 6 et de 0,5 avec g = 1, au réglage du tour 57.
- Sur un halo simple, le Sceptique trouve une perte plus forte juste après l'allumage (−59 % dans 50 kpc à 1,2 milliard d'années) qu'à 10 milliards (−38 %). Si la matière se condensait pendant la montée, il resterait 12 à 17 % de masse en plus.

### Cas connus à retrouver

- avec g = f³ : les 88 % du tour 57 ;
- une boule froide : 71,0 kpc pour 1,44 × 10¹² soleils (densité³), 43,4 kpc (densité²) ;
- la formule de g(f), face à un tirage au hasard ;
- le travail fourni par l'allumage, égal à l'énergie de la répulsion ;
- l'énergie totale conservée à 1 %.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| F1 | Les amas ne tolèrent pas le réglage du tour 57 (0,5 eV², a₀ = 0,7) | 70 % |
| F2 | Le meilleur réglage toléré couvre entre 72 et 94 % des 175 galaxies, « tôt » | 65 % |
| F3 | Verdict « défavorisée » | 50 % |

Le Chercheur donnait, avant l'ajout du verdict « à la limite » : défavorisée 50 %, ouverte 22 %, en sursis 18 %, fermée 10 %. Gemini a parié avant le calcul, mais sur l'objet H : fermé 65 %, défavorisé 25 %, ouvert 10 %. Je le note sans le compter, puisque le test a changé.

### Les parts

| Si… | Particules | Hybride, dont la VCG | MOND | Trous noirs | Autre |
| :--- | --: | --: | --: | --: | --: |
| fermée | 92,8 % | 1,2 % | 3,0 % | 2,5 % | 0,5 % |
| sinon | 92,5 % | 1,5 % | 3,0 % | 2,5 % | 0,5 % |

Même « ouverte » ne fait pas monter les parts : il manque toujours une cause à l'interrupteur.

## 2. Résultats

*Écrit le 2 janvier 2027, après le calcul et la relecture du second agent. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Verdict écrit d'avance : « à la limite ».** Si toute la matière noire se repousse, comme le disent les auteurs de la théorie, un même réglage passe les galaxies (97 %) et reste toléré par les amas proches.
- **La date d'allumage serait très encadrée \*.** La répulsion devrait agir depuis 2 à 3 milliards d'années au moins, mais depuis moins de 5 milliards environ : à cette époque, de petits halos denses existaient encore.
- **Le point faible est tout près de nous \*.** Allumée partout, la répulsion viderait aussi les galaxies naines. Or nos tours 14, 17 et 30 ont déjà testé des naines sans matière noire propre : elles ne collent pas aux mesures.
- **Le temps seul ne suffit donc sans doute pas.** L'interrupteur doit aussi dépendre du lieu. Les parts ne bougent pas.

![Et si toute la matière noire se repousse ? À la limite](img/tour62_tout_se_repousse_fr.png)

### Épreuve 1. Les amas

*Masse manquante au centre (dans 0,05 puis 0,1 R500), médiane des 12 amas, 9 milliards d'années après l'allumage, collisions au bord haut. Un signe + veut dire trop de masse.*

| Force de la répulsion (1 = tour 57) | Départ : profil mesuré | Départ : amas ordinaire | Toléré ? |
| --: | --: | --: | :-: |
| 4,2 | 64 et 49 % | 61 et 44 % | ✗ |
| **1 (tour 57)** | 44 et 25 % | 36 et 11 % | ✗ |
| 0,58 | 30 et 14 % | 18 et +5 % | ✓ |
| **0,36 (réglage retenu)** | 13 et 6 % | +4 et +18 % | ✓ |
| 0,20 | +16 et +2 % | +42 et +31 % | ✓ selon ma règle, mais le centre est trop lourd \* |

**39 réglages sur 54 sont tolérés.** Le réglage du tour 57 ne l'est pas. Je disais alors que « les amas restent ordinaires » : c'était vrai pour un condensat seul, pas pour la loi publiée.

**Ma règle ne comptait que les pertes \*.** Une répulsion trop faible laisse la matière noire s'entasser au centre, ce qui contredit aussi les mesures. Le réglage retenu n'a pas ce défaut.

**Le contre-calcul sans simulation** ne ferme que les deux répulsions les plus fortes (rapport de 1,6 et 1,1 avec g = 1). Au réglage du tour 57, le rapport vaut 0,27 avec g = 1 et 1,6 avec g = 6.

### Épreuve 2. Les galaxies

| 175 galaxies, réglage retenu : 0,7 eV², a₀ = 0,7, collisions au bord haut | S1 : dernier point dans le cœur | S2 : étoiles | S3 : lumière à 50 kpc | Cœur |
| :--- | --: | --: | --: | --: |
| **« Tôt »,** seuil du gaz parfait | **97 %** | +0,033 ± 0,057 dex ✓ | −0,13 dex ✓ | 36 kpc |
| « Tôt », écart de Hartree-Fock | 98 % | +0,032 ± 0,054 dex ✓ | −0,10 dex ✓ | 39 kpc |
| « Tard » (0,64 milliard d'années), meilleur réglage | 77 % | +0,035 ± 0,059 dex ✓ | −0,04 dex ✓ | 18 kpc |
| Même réglage, condensat seul (loi du tour 57) \* | 89 % | +0,036 ± 0,063 dex ✗, de peu (limite 0,060) | −0,07 dex ✓ | 27 kpc |

**Pourquoi pas « ouverte » ?** Il fallait que les amas perdent 10 % au plus dans les deux départs. Ils perdent 13 %, et jusqu'à 30 % avec l'autre traitement du gaz.

### Depuis quand ? \*

| Temps écoulé depuis l'allumage | Cœur assez grand (25 galaxies) | Masse perdue au centre des amas, selon le départ |
| :--- | --: | --: |
| 0,64 milliard d'années | 16 % | 42 et 34 % |
| 1,2 | 88 % | 41 et 32 % |
| 2,3 | 100 % | 38 et 27 % |
| 5 | 100 % | 28 et 14 % |
| 10 | 100 % | 13 %, et aucune |

**La limite du côté récent** vient des galaxies et des amas : 2 à 3 milliards d'années. Si les amas partent du profil mesuré, il en faut même 5 à 6, et la fenêtre se ferme.

**La limite du côté ancien vient des petits halos.** Cette répulsion les vide : un halo de 10⁸ soleils garde 0,1 % de la masse de son centre, un halo de 10¹¹ soleils, 7 %. Or une trentaine de quasars, vus par effet de loupe avec le télescope James Webb, montrent que les halos de 10⁸ à 10⁹ soleils environ ne manquaient pas devant eux (Keeley et al. 2025, arXiv:2511.07765, lu en résumé). La plupart de ces loupes sont vues vers z = 0,5 ou plus loin, il y a au moins 5 milliards d'années ; la plus proche, il y a 2,8 milliards d'années.

### Et les naines d'à côté ? \*

Si la répulsion agit partout aujourd'hui, aucune naine ne garde son halo. Il ne reste que ses étoiles et la force des phonons, qui ressemble à celle de MOND. **Ce cas a déjà été jugé :** sur 57 naines, il perd de 92 (en ln Z) face à des halos ordinaires (tour 30). Les auteurs de la théorie invoquent des marées pour Draco. Mais sans halo depuis plus d'un milliard d'années, des étoiles aussi rapides se seraient dispersées en quelques centaines de millions d'années au plus. *Cet argument n'a pas été relu par le second agent.*

### Ce résultat tient-il ? \*

- **Le second agent a refait les deux chiffres principaux** par un calcul statique, sans pas de temps : 98,3 % des galaxies et 26 % de masse perdue dans les amas. Mon programme donne exactement cela quand je coupe la chaleur, qu'il n'a pas refaite.
- **Qui paie l'énergie ?** L'allumage apporte 19 % de l'énergie du halo, en médiane. Sans cet apport, le résultat reste le même (100 % des 25 galaxies).
- Chaleur 10 fois plus ou moins bien conduite, particule de 0,6 à 3,2 eV, collisions 3 fois plus ou moins rapides : 100 % des 25 galaxies. Mais avec des collisions 3 fois plus rapides, les amas deviennent trop lourds de 21 à 48 % au centre. Avec une particule de 8 eV, ils perdent 59 à 65 %.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| F1 | Les amas ne tolèrent pas le réglage du tour 57 | 70 % | ✓ |
| F2 | Le meilleur réglage toléré couvre entre 72 et 94 % des galaxies | 65 % | ✗ (98 %) |
| F3 | Verdict « défavorisée » | 50 % | ✗ (« à la limite ») |

**1 sur 3.** Je m'attendais à ce que la loi complète ferme la piste. Elle fait mieux que prévu dans les grandes galaxies.

### Les parts

La règle écrite d'avance s'applique : **rien ne bouge.** Particules 92,5 %, hybride (dont la VCG) 1,5 %, MOND 3,0 %, trous noirs 2,5 %, autre 0,5 %. *Ce sont des avis de Claude, pas des probabilités mesurées.*

### Ce que le débat a corrigé

- **Avant le calcul,** le second agent a fait changer la date du cas « tard » et ajouter un second état de départ pour les amas, sinon la répulsion comptait deux fois.
- **Après le calcul,** il a confirmé le verdict et fait corriger trois phrases.
- Il ne reste pas de désaccord. Pour économiser les tokens, je n'ai pas rappelé le premier agent, puisque toutes les corrections étaient acceptées.

### Ce que Gemini a apporté

- **Juste et décisif :** la matière noire non condensée se repousse aussi. J'ai trouvé la source chez les auteurs eux-mêmes.
- **À corriger sur l'objet H :** il est 1 500 à 4 000 fois plus dense qu'un cœur de galaxie, pas 100 à 200 fois. Et la limite publiée de sa lumière donne une trentaine de soleils de masse par soleil de lumière au moins, pas « plusieurs centaines ».
- **Il a manqué l'explication la plus sérieuse :** une petite galaxie lumineuse (He et al. 2025).

### Réserves, toujours à citer

- **Le gain dépend de la « colle ».** Dans ce scénario, la matière non condensée reste mêlée au condensat. En réalité, elle devrait en sortir. Le second agent estime alors 86 à 91 % de galaxies couvertes, avec S2 qui échoue de peu. C'est à simuler.
- **S1 est en partie imposé :** la fenêtre des collisions avait été choisie au tour 56 pour calmer 90 % des galaxies.
- **La masse des amas vient de leur gaz,** qui sentirait aussi la force des phonons. En la comptant, l'écart tombe à 6 % au plus (16 % avec l'autre traitement), selon le second agent.
- halos en boule, sans fusions ; la lumière verrait bien moins de gravité que les étoiles (36 % à 10 kpc \*), comme au tour 57 ;
- la limite z = 8 à 25 du tour 60 n'a pas été recalculée pour ce réglage ;
- relu par un second agent, qui est le même modèle d'IA : ce n'est pas une vérification indépendante.

### Ce que ce tour change

1. **La loi publiée complète remplace celle du tour 57.** Au même réglage, elle agrandit les cœurs de 27 à 36 kpc. Mais les amas imposent une répulsion presque 3 fois plus faible qu'au tour 57.
2. **Le portrait-robot de l'interrupteur se précise :** éteint dans l'Univers jeune, dans les petits halos et dans les naines ; allumé dans les grandes galaxies.
3. **Ce qui distingue ces endroits, c'est la vitesse de la matière noire :** lente dans les trois premiers, rapide dans le dernier. Mais une loi de température pose un problème d'entropie (tour 61), et un condensat est presque sans vitesse. C'est la question du prochain tour.

### Complément du 2 janvier 2027 au soir, après la réponse de Gemini

*Vérifié par Claude seul, sauf le calcul statique, qui est celui du second agent. Tout est donc « après coup ».*

**La matière non condensée sort bien du cœur.** Gemini retrouve la loi du champ moyen : au centre d'un condensat pur, une particule non condensée est repoussée trois fois plus qu'une particule condensée. J'ai refait ce calcul : il est juste. Trois détails sont à corriger :
- au bord du cœur, la densité saute d'un facteur 2,0 à 2,5, et non 1,8, car les deux phases doivent aussi avoir le même potentiel chimique ;
- dans ma simulation « mêlée », le cœur est déjà condensé à 84 % en moyenne, et non à un tiers ou à moitié ;
- le cœur d'une galaxie comme la Voie lactée mesure 47 à 54 kpc, et non 30 à 40.

**La réserve sur la « colle » est levée, par un calcul statique seulement.** J'ai repris le programme du second agent, où la matière non condensée est mise dehors, et je l'ai appliqué aussi aux amas.

| La matière non condensée est dehors | Galaxies couvertes | Étoiles et lumière | Masse au centre des amas, selon le départ |
| :--- | --: | :-: | --: |
| Réglage retenu (force 0,36) | 86 à 91 % | étoiles ✗, de peu | +48 à +81 % : trop lourd |
| Force 0,58 | 89 % | ✓ | +33 à +49 % : trop lourd |
| **Force 1 (celle du tour 57)** | **90 à 92 %** | **✓** | **+7 à +18 %** |

*Cas où le gaz du dehors reste tiède ou reçoit toute la chaleur. Si toute la matière calmée se condense, la lumière échoue de peu.*

**La conclusion ne change pas : « à la limite » dans les deux scénarios.** Seule la force nécessaire change : 0,4 à 0,6 si les deux matières restent mêlées, environ 1 si elles se séparent.

**Le pari de Gemini** (62 % pour « 85 à 95 % de galaxies ») tombe juste. Je le note sans le compter, car il connaissait l'estimation du second agent.

**Les naines : Gemini confirme l'argument, et l'aggrave.** Sans halo, Draco se disperserait en moins de 100 millions d'années. Et à 80 kpc, elle est hors du cœur superfluide de la Voie lactée : elle n'aurait même pas la force des phonons. **Un interrupteur lié au temps seul est donc très défavorisé.**

**Un interrupteur lié à la vitesse se heurte à un principe :** dans un condensat, les particules sont presque immobiles les unes par rapport aux autres. Une force qui s'éteint à basse vitesse s'y éteint en premier.
