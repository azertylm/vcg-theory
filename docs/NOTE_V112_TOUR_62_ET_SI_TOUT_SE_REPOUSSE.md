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

*À venir. Le protocole ci-dessus est gelé par empreinte avant le calcul.*
