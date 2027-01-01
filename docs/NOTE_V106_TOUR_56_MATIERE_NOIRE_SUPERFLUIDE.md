# Note V106 — Tour 56 : un champ qui se condense, la matière noire superfluide

[← V105](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V107 →](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md)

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

> **Corrigé au tour 57 ([V107](NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md)).** J'avais négligé l'attraction entre les phonons et les atomes : le manque d'énergie est de 9 %, pas de 24 %. Et dans une simulation où l'énergie est conservée, le cœur se forme. Ne plus citer cette note pour dire qu'un halo ne se condense pas tout seul. Le texte ci-dessous est celui d'origine.

*Écrit le 1er janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Pour la première fois, une cause connue de calme passe.** Un fluide de particules légères peut se calmer dans les galaxies, rester ordinaire dans les amas, et respecter l'Amas du Boulet.
- **Les étoiles et la lumière passent aussi, sans réglage par galaxie,** pour 53 réglages sur 208. Mais pas avec les valeurs choisies par les auteurs.
- **Mais, dans mon calcul, le halo ne se condense pas tout seul.** Il faut lui apporter de l'énergie : environ 24 % de la sienne pour que les étoiles sentent la force de type MOND.
- **Un halo ordinaire, sans superfluide, passe lui aussi mon critère des étoiles \*.** Ce succès ne prouve donc pas que le superfluide existe.
- **Verdict gelé : « partielle ».** Les parts ne changent pas.

![Une matière noire superfluide peut marcher, mais pas toute seule](img/tour56_energie_fr.png)

### Cas connus

| | Moi | Publié |
| :--- | --: | --: |
| Rayon calmé d'un amas de 10¹⁵ M☉ | 172 kpc | 163 kpc |
| Cœur de IC 2574 | 38 kpc, 50 % de la masse | 40 kpc, 55 % |
| Cœur de UGC 2953 | 71 kpc, 20 % de la masse | 76 kpc, 22 % |
| Masse limite de Gemini | 16,3 eV | 16,3 eV |

Les deux galaxies publiées ont été ajoutées pendant la mise au point, avant le balayage. Elles ont aussi servi à choisir entre deux raccords possibles, un petit cœur et un grand : les auteurs utilisent le petit. Ma première version coupait le cœur trop tôt et perdait jusqu'à 15 % de la masse. C'est corrigé.

### Volet A. Le halo se calme-t-il ? Oui

| Condition | Résultat |
| :--- | :--- |
| A1. Les galaxies se calment | S au-dessus de 7,4 × 10⁻⁵ |
| A2. Les amas restent ordinaires | S sous 6,1 × 10⁻⁴ |
| A3. L'Amas du Boulet | S sous 10⁻² : respecté |

**Il reste une fenêtre d'un facteur 8.** Avec la définition des auteurs (temps de chute au lieu de 10 milliards d'années) \*, elle existe aussi : de 1,0 × 10⁻³ à 10⁻².

**La masse de la particule.** Pour que les ondes se recouvrent dans 90 % des galaxies et pas dans 90 % des amas, il faut entre 1,3 et 8,0 eV. Gemini disait 1 à 5 eV : c'est le bon ordre de grandeur.

### Volet B. Étoiles, lumière, énergie

| Réglage | m²/α (eV²) | a₀ (10⁻¹⁰) | Cœur | Étoiles, face à MOND | Lumière à 50 kpc | Énergie à apporter |
| :--- | --: | --: | --: | --: | --: | --: |
| Valeurs des auteurs | 0,18 | 0,87 | 47 kpc | +0,03 ± 0,03 dex | **−0,21 dex** | **33 %** |
| Étoiles dans le cœur \* | 0,31 | 0,90 | 32 kpc | +0,05 ± 0,04 dex | −0,10 dex | **24 %** |
| Le moins coûteux \* | 3,0 | 1,0 | 4 kpc | +0,02 ± 0,07 dex | 0,00 dex | 2 % |
| Halo ordinaire, sans superfluide \* | | | aucun | +0,01 ± 0,08 dex | 0 | 0 |

Limites gelées : 0,05 ± 0,10 dex pour les étoiles, 0,15 dex pour la lumière, et une énergie plus basse dans 90 % des galaxies.

**Les étoiles.** La théorie donne de bonnes vitesses sans rien ajuster. Elle serre mieux la loi MOND qu'un halo ordinaire (0,04 dex contre 0,08). Mais le halo ordinaire passe aussi. **Mon critère B1 était trop large pour les séparer.**

**La lumière.** À 100 et 200 kpc, tout passe. À 50 kpc, les valeurs des auteurs laissent le halo trop léger de 38 %. Une équipe publiée trouve déjà une tension avec le lentillage (Mistele 2023). Mon critère est plus souple que le sien : il compare à un halo ordinaire, pas aux mesures.

**L'énergie. Aucun des 208 réglages ne passe.** Le cœur superfluide est gonflé par sa propre pression. Il occupe plus de place que la matière qu'il remplace, et la gravité du halo y perd. Deux cas se dessinent :

- **un grand cœur,** où les étoiles sentent la force MOND : il faut 24 à 30 % de l'énergie du halo ;
- **un petit cœur,** presque gratuit : mais les étoiles sont presque toutes dehors, et la théorie redevient une matière noire ordinaire.

### Ce résultat tient-il ? Contrôles après coup \*

- **Une enveloppe qui se resserre.** Mon critère gardait la même concentration avant et après. C'était peut-être trop sévère. Avec une enveloppe jusqu'à 4 fois plus concentrée, il manque encore 28 % avec les valeurs des auteurs, et 15 % quand les étoiles sont dans le cœur.
- **Sans compter la pression du cœur :** encore 25 % et 17 %.
- **L'énergie des phonons,** que je néglige, vaut environ 5 % (1 à 11 %). C'est trop peu dans la plupart des galaxies.
- **Autre version de la théorie** (β = 1,5 ou 2,5) et **halos tirés au hasard :** même conclusion sur l'énergie.
- **Le morcellement.** Avec le petit cœur, la zone calmée est 7 à 10 fois plus grande que lui. Le reste se casserait en gouttes. Avec le grand cœur, elle fait 0,9 à 1,4 fois sa taille : le risque est plus faible.

**D'où l'énergie pourrait-elle venir ?** Des explosions d'étoiles. Toutes les supernovas d'une galaxie en ont assez : il en faudrait **12 %** en médiane (7 à 30 %). Ce n'est pas absurde, mais rien ne montre que cette énergie irait à la matière noire, ni au bon moment.

### Réserves, toujours à citer

- je compare deux états, avant et après. Je ne simule pas le passage de l'un à l'autre. Un vrai halo grandit peu à peu, et pourrait prendre un autre chemin ;
- les auteurs disent eux-mêmes que la formation du superfluide n'a pas encore été vérifiée par simulation (synthèse de 2025, section 3.2). Je n'y ai pas trouvé de bilan d'énergie comme celui-ci, mais je n'en ai lu qu'une partie. **Il est à faire vérifier, et n'est pas une réfutation ;**
- l'état condensé est supposé complet. Un mélange de superfluide et de particules chaudes coûterait peut-être moins ;
- halos en boule, sans dispersion, sans histoire ; énergie comptée jusqu'à r₂₀₀ ;
- je n'ai pas testé le Système solaire, les mouvements verticaux des étoiles, ni les galaxies satellites. Les auteurs y signalent des difficultés.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| Z1 | Une valeur de S passe A1, A2 et A3 | 40 % | ✓ |
| Z2 | Aux valeurs des auteurs, les étoiles sentent plus de 115 % de la loi MOND | 60 % | ✗ (108 %) |
| Z3 | Au moins un réglage passe B1 | 50 % | ✓ |
| Z4 | Au moins un réglage passe B1 et B2 | 40 % | ✓ (53) |
| Z5 | Aux valeurs des auteurs, la condensation libère de l'énergie dans la majorité des galaxies | 45 % | ✗ (aucune) |
| Z6 | Verdict « fermée » | 60 % | ✗ (partielle) |
| Z7 | Une masse condense les galaxies et laisse les amas ordinaires | 70 % | ✓ |

**4 sur 7.** J'étais trop pessimiste sur la théorie, et trop optimiste sur l'énergie.

| | Gemini | Résultat |
| :--- | :--- | :-: |
| H1 | Entre 1 et 5 eV, les galaxies se condensent et pas les amas | ✓ (à partir de 1,3 eV) |
| H2 | Un halo se condense tout seul : 35 % | ✓ (il ne le fait pas) |
| H3 | La théorie passe tout : 8 % | ✓ (elle ne passe pas tout) |
| H4 | Elle règle le manque de masse à 200 kpc | ✓ |

**4 sur 4.** H4 est un succès facile : si loin, le halo superfluide est un halo ordinaire.

### Les parts

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 92,0 % | 92,0 % | 90,5 % |
| Hybride, dont la VCG | 2,0 % | 2,0 % | 1,0 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **La condensation répond à la bonne question.** Elle calme la matière noire dans les galaxies et pas dans les amas, sans règle ajoutée à la main. Aucune version de la VCG n'y arrivait.
2. **Le problème change de nature.** Il ne s'agit plus de trouver ce qui calme la poussière, mais ce qui paie l'énergie du cœur.
3. **Il faut un meilleur juge.** Un halo ordinaire passe mon critère des étoiles. Le prochain test doit chercher ce qui distingue vraiment les deux.
4. **Suite :** simuler un halo en boule qui se calme, avec sa chaleur et sa pression, et voir quel cœur il forme avec l'énergie qu'il a.
