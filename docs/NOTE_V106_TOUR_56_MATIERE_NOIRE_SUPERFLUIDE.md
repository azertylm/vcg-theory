# Note V106 — Tour 56 : un champ qui se condense, la matière noire superfluide

[← V105](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

*Travail de Claude (IA), exploratoire et non relu. La théorie testée ici n'est pas la VCG : c'est celle de L. Berezhiani et J. Khoury (2015). Elle est publiée, et d'autres équipes l'ont déjà testée.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 56.*

### La question

Les trois chemins de la VCG ont le même défaut : il faut que la poussière se calme, et rien ne la calme. Un fluide de particules légères, lui, a une cause connue de calme : il se condense et devient superfluide. Ses ondes, les phonons, ajoutent une force de type MOND. **Cette matière noire peut-elle se condenser toute seule dans les galaxies, et donner la bonne gravité ?**

### Ce que dit Gemini, et ce que j'ai vérifié

**1. Le calcul des pulsars (tour 55).** Gemini ne trouve pas de faille. Il retrouve α₁ par un troisième chemin, en suivant un corps qui bouge. J'ai refait à la main la fin de son calcul : elle est juste. Je n'ai pas revérifié son point de départ. Il ne connaît pas non plus d'article qui fasse ce calcul. **Le résultat reste à faire vérifier par un spécialiste.**

**2. Ses tests 1 et 2 sont déjà publiés.**
- Étoiles : 169 galaxies de SPARC, ajustées une par une (Mistele, McGaugh et Hossenfelder 2022, arXiv:2201.07282). Les masses d'étoiles obtenues suivent une tendance peu naturelle avec la taille. Et les ajustements ne tombent pas dans le régime où la théorie ressemble à MOND.
- Lumière : la théorie est en tension avec le lentillage (mêmes auteurs, 2023, arXiv:2303.08560). Les auteurs précisent que leurs erreurs systématiques empêchent d'en faire une exclusion.

Je ne les refais pas. Je pose une question différente : **sans rien ajuster galaxie par galaxie, que prédit la théorie, et la condensation se fait-elle toute seule ?**

**3. L'Amas du Boulet.** Gemini dit que la limite sur les collisions n'est pas renforcée par l'effet de Bose. Les auteurs de la théorie disent le contraire : ils excluent toute la bande entre 10⁻² et 3 (m/eV)⁴ cm²/g (Berezhiani, Cintia et Khoury 2022, arXiv:2212.10577 ; synthèse de 2025, arXiv:2505.23900). Je prends leur limite.

**4. Le morcellement.** Les mêmes auteurs montrent qu'un halo qui se condense peut se casser en gouttes, que les marées détruisent ensuite. Leur calcul porte sur une version sans force de phonons.

Ces articles sont lus à travers des résumés de page.

### La simplification

Deux nombres suffisent, car les autres se regroupent :
- **S = (σ/m) / (m/eV)⁴**, en cm²/g, règle la vitesse à laquelle le halo se calme. Le rythme des collisions est Γ = (σ/m) 𝒩 v ρ, avec 𝒩 = (ρ/m)(2π/mv)³ (Berezhiani, Famaey et Khoury 2018, arXiv:1711.05748) ;
- **m²/α**, en eV², règle la masse du cœur superfluide, une fois a₀ choisi. Les auteurs prennent 0,18 eV² et a₀ = 0,87 × 10⁻¹⁰ m/s².

### Volet A. Le halo se calme-t-il ?

Halos ordinaires (NFW), 175 galaxies de SPARC et 12 amas, les mêmes qu'aux tours 47 et 52. Le rayon calmé R_T est celui où Γ × 10 milliards d'années = 1.

| Condition | Critère |
| :--- | :--- |
| A1. Les galaxies se calment | R_T dépasse le dernier rayon mesuré dans au moins 90 % des galaxies |
| A2. Les amas restent ordinaires | R_T reste sous 0,1 r₂₀₀ dans au moins 90 % des amas |
| A3. L'Amas du Boulet | S sous 10⁻², ou S au-dessus de 3 |

Pour information : la condition de condensation seule, sans le temps (m assez petite pour que les ondes se recouvrent), aux mêmes rayons et à R₅₀₀ pour les amas.

**Cas connu :** avec les valeurs des auteurs (m = 1 eV, σ/m = 0,01 cm²/g), un amas de 10¹⁵ M☉ doit donner un rayon calmé de 163 kpc, à 25 % près, avec leur définition (Γ × temps de chute = 1).

### Volet B. Que sentent les étoiles et la lumière ?

Pour chaque galaxie, je résous le cœur superfluide avec les atomes, à température finie (β = 2), puis je le raccorde à un halo ordinaire : même densité et même pression au raccord, même masse totale que le halo ordinaire. Les phonons n'agissent que dans le cœur. **Aucun réglage par galaxie.** Je balaie m²/α de 0,01 à 3 eV² et a₀ de 0,5 à 1,2 × 10⁻¹⁰ m/s².

| Condition | Critère |
| :--- | :--- |
| B1. Les étoiles | gravité totale face à la loi MOND du dépôt : médiane à moins de 0,05 dex, demi-largeur de moins de 0,10 dex (critère du tour 52) |
| B2. La lumière | gravité sans les phonons à moins de 0,15 dex de celle d'un halo ordinaire, à 50, 100 et 200 kpc, en médiane. Ce halo est celui que KiDS accepte (tour 35) |
| B3. L'énergie | l'énergie totale du halo condensé est plus basse que celle du halo ordinaire, dans au moins 90 % des galaxies. Sinon, la condensation demande un apport d'énergie, et ne se fait pas toute seule |

L'énergie compte la gravité, les mouvements de l'enveloppe et la pression du cœur. Elle néglige l'énergie des phonons : c'est une estimation.

**Cas connus :** la loi des phonons redonne √(a₀ a_b) quand le cœur est peu dense ; la masse totale est conservée à 1 % ; un halo sans cœur redonne le halo ordinaire.

### Verdict et parts, écrits d'avance

| Verdict | Condition | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | :--- | --: | --: | --: | --: | --: |
| Ouverte | une valeur de S passe A1 à A3, et un réglage passe B1 à B3 | 91,5 | 2,5 | 3,0 | 2,5 | 0,5 |
| Partielle | A1 à A3, B1 et B2 passent, pas B3 | 92,0 | 2,0 | 3,0 | 2,5 | 0,5 |
| Fermée | sinon | 92,5 | 1,5 | 3,0 | 2,5 | 0,5 |

« Fermée » voudrait dire : sous cette forme, avec mes halos et mes critères. Ce ne serait pas une réfutation de la théorie.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Z1 | Une valeur de S passe A1, A2 et A3 | 40 % |
| Z2 | Aux valeurs des auteurs, les étoiles sentent plus de 115 % de la loi MOND, en médiane | 60 % |
| Z3 | Au moins un réglage passe B1 | 50 % |
| Z4 | Au moins un réglage passe B1 et B2 | 40 % |
| Z5 | Aux valeurs des auteurs, la condensation libère de l'énergie dans la majorité des galaxies | 45 % |
| Z6 | Verdict « fermée » | 60 % |
| Z7 | Sans compter le temps, une masse m condense au moins 90 % des galaxies et laisse au moins 90 % des amas ordinaires à R₅₀₀ | 70 % |

**Affirmations et paris de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| H1 | Entre 1 et 5 eV, les galaxies se condensent et pas les amas | Z7 est vraie, avec m dans cet intervalle |
| H2 | Un halo ordinaire se condense tout seul avec des collisions permises : 35 % | aucune valeur de S ne passe A1 à A3, ou B3 échoue partout |
| H3 | La théorie passe galaxies, lentillage et amas : 8 % | aucun réglage ne passe tout |
| H4 | La théorie règle le manque de masse à 200 kpc | B2 passe à 200 kpc aux valeurs des auteurs |

**Ses parts :** particules 90,5, mixte 1,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*À venir.*
