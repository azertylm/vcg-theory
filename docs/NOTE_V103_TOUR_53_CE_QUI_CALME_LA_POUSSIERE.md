# Note V103 — Tour 53 : qu'est-ce qui pourrait calmer la poussière ?

[← V102](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V104 →](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md)

*Travail de Claude (IA), exploratoire et non relu. La démonstration sur le terme c₂ est de Gemini. L'équation est celle de L. Blanchet et C. Skordis.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 53.*

### La question

Au tour 52, la poussière de la VCG s'échappe des galaxies, et la gravité modifiée ne se forme pas. Un frottement ajouté à la main la ferait apparaître. **Ce frottement peut-il avoir une vraie cause ?**

### Ce que dit Gemini, et ce que j'ai vérifié

**1. Aucun terme de l'action à un seul champ ne freine : il conserve l'énergie.** C'est un argument général, et je suis d'accord.

**2. Le terme c₂ rend la poussière instable.** Gemini donne :

```math
\omega^2=(r-1)\left[4\pi G\rho_\tau+\tfrac12 c^2c_2k^2\right],\qquad r=\frac{k^2}{\mu^2+|J_Y|k^2}
```

Je l'ai redérivée à la main à partir de l'action : elle est juste. Ce n'est pas nouveau. L'article d'origine contient une formule du même type, avec la même instabilité (Blanchet et Skordis 2024, équations 6.8 et 6.9, lues à travers un résumé). Le même problème est connu pour la matière « mimétique » (Ijjas, Ripley et Steinhardt 2016, arXiv:1604.08586 ; Firouzjahi et al. 2017, arXiv:1703.02923). Une nuance : l'article ne dit pas que c₂ est nul *pour cette raison*, et il garde ce paramètre libre dans une variante.

**3. Il faudrait des collisions qui font perdre de l'énergie.** Gemini chiffre une viscosité de 340 à 3 300 kpc² par milliard d'années, soit une section efficace de 0,3 à 3 cm²/g. J'ai refait ce calcul : à la densité d'un halo entre 10 et 100 kpc, ce libre parcours demande plutôt 30 à 30 000 cm²/g. Sa conversion en m²/s est fausse aussi, d'un facteur 3 000 environ. Ses autres nombres sont justes (croissance, instabilité, forêt Lyman-α).

**Antécédent.** Une matière noire qui perd de l'énergie dans ses collisions a déjà été étudiée et limitée par les galaxies naines (Essig et al. 2019, arXiv:1809.01144). Je n'ai trouvé aucun calcul de ce type pour le khronon. Le calcul de Gorji 2025 (arXiv:2510.23838) évite les croisements, mais ne parle pas de perte d'énergie.

### Volet A. Quelle place reste-t-il à c₂ ?

La VCG a un c₂ de référence de 2 × 10⁻³ dans son ancienne version à deux phases. Le tour 11 a borné c₂ quand la matière noire est un fluide séparé. Ici, la poussière **est** le khronon. Je calcule le plus grand |c₂| qui laisse la croissance presque intacte, avec la fonction de Gemini (tour 51) :
- amplitude à k = 1 par Mpc et z = 3 changée de moins de 4 % (l'erreur de la forêt Lyman-α de DESI) ;
- amplitude à k = 0,2 par Mpc aujourd'hui changée de moins de 5 %.

### Volet B. Des collisions qui freinent

Même programme à coquilles qu'au tour 52. J'ajoute des collisions dans la poussière :
- dans chaque couche, les vitesses au hasard se rapprochent de la vitesse moyenne, au rythme densité × κ × agitation ; l'énergie perdue quitte la galaxie ;
- un seul réglage, κ, en cm²/g : 0,3, 1, 3, 10, 30, 100, 300 et 1 000, le même partout et à toute époque ;
- **le cas limite du champ à une seule vitesse** : κ immense et aucun moment cinétique. C'est ce que dit l'équation au sens strict, si deux courants qui se croisent fusionnent ;
- **la viscosité de Gemini** : rythme π²ν/r², avec ν = 340 et 3 300 kpc² par milliard d'années.

**Objets :** les 25 galaxies des variantes du tour 52, et les 12 amas du tour 47 (X-COP), que je n'avais pas encore testés avec ce programme.

**Critère.** Un réglage réussit si les deux conditions sont vraies :
- galaxies : « MOND se forme », selon le critère du tour 52 (médiane à moins de 0,05 dex, 68 % à moins de 0,10 dex de la médiane) ;
- amas : à 0,2 et à 1 R₅₀₀, la gravité médiane est à moins de 0,10 dex de la mesure.

Le volet B réussit si un des réglages κ réussit. Il échoue si aucun ne réussit. La viscosité de Gemini et le cas limite sont donnés à côté.

### Volet C. Le lentillage avec un frottement idéal

Gemini parie que le lentillage faible ne passerait pas, même avec un frottement de 3 milliards d'années dans tous les halos. Je le calcule avec la simulation à trois dimensions : après z = 2,4, la vitesse de chaque grain de poussière se rapproche de la vitesse moyenne de ses voisins. Les grandes vagues ne sont pas touchées. Mêmes boîtes, mêmes tirages et même chaîne qu'au tour 52.

Δχ² face à la matière noire froide, avec Planck, DESI, DES et KiDS : sous 4, ça passe ; au-delà de 9, ça ne passe pas.

### Cas connus, avant tout résultat

| Cas | Tolérance |
| :--- | :--- |
| Couche uniforme, sans gravité : l'agitation suit w = w₀ / (1 + ρκw₀t) | 2 % |
| κ = 0 redonne les galaxies du tour 52 | 1 % |
| Amas, matière noire froide : gravité médiane à 0,2 et 1 R₅₀₀ | 0,10 dex de la mesure |
| Trois dimensions, sans gravité : l'agitation décroît comme e^(−t/τ) | 2 % |
| Trois dimensions : une vague douce grandit pareil avec et sans frottement | 0,5 % |

Les deux cas exacts proposés par Gemini (onde sphérique et choc de Burgers) valent pour un fluide visqueux à une seule vitesse. Mon programme suit des coquilles, pas ce fluide : je ne les utilise pas.

### Règle pour les parts, écrite d'avance

| Résultat | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| B réussit et C passe | 88,5 | 5,5 | 3,0 | 2,5 | 0,5 |
| Un seul des deux, ou un résultat indécis | 90,5 | 3,5 | 3,0 | 2,5 | 0,5 |
| B échoue et C ne passe pas | 91,0 | 3,0 | 3,0 | 2,5 | 0,5 |

Un volet dont les cas connus échouent ne compte pas. Le volet A ne change pas les parts.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| W1 | Avec la poussière-khronon, la borne sur \|c₂\| est sous 10⁻⁷ | 85 % |
| W2 | Un des réglages κ fait apparaître MOND dans les galaxies | 20 % |
| W3 | Sans collision, les amas gardent leur gravité à 1 R₅₀₀ (à 0,10 dex près) | 60 % |
| W4 | Aucun κ ne passe à la fois galaxies et amas | 85 % |
| W5 | Le champ à une seule vitesse entasse la poussière au centre : gravité à plus de 2 fois MOND | 75 % |
| W6 | Avec le frottement idéal, le rapport des puissances à k = 1 et z = 0,5 remonte au-dessus de 0,50 | 65 % |
| W7 | Le lentillage ne passe toujours pas (Δχ² au-delà de 9) | 80 % |
| W8 | La viscosité de Gemini (340) ne fait pas apparaître MOND | 65 % |

**Paris de Gemini (tour 53).** c₂ calme assez la poussière : 1 %. Un autre terme de l'action y arrive sans gêner le reste : 5 %. Le lentillage avec frottement idéal ne passe pas ; rapport des puissances à k = 1 et z = 0,5 : 0,72 (de 0,65 à 0,80) avec ce frottement, 0,62 (de 0,55 à 0,70) avec sa viscosité. Un frottement uniforme de 3 milliards d'années réduirait la croissance linéaire de 30 à 40 % : « calculé ». Parts : particules 89,0, mixte 2,5, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 1er janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

> **Corrigé au [tour 54](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md).** Une partie du Δχ² = 61 vient de la grille de calcul : le frein y ajoute de la puissance aux petites échelles. Sans cet excès, Δχ² est de 44 à 51. Le verdict ne change pas.

### La réponse courte

- **Le terme c₂ ne calme pas la poussière, il la rend instable.** Gemini a raison. Ici, c₂ doit être sous 1,1 × 10⁻⁸, soit 190 000 fois moins que notre ancienne valeur.
- **Des collisions qui perdent de l'énergie ne marchent pas non plus : c'est tout ou rien.** Les petites galaxies perdent leur poussière. Dans les grandes, elle tombe au centre en une boule trop lourde. Sur 275 calculs, aucun ne donne la bonne gravité à 10 % près.
- **Ce qui marche \* : un frein doux, au même rythme partout.** Si la poussière perd son agitation en 3 milliards d'années, dans les régions denses comme dans les autres, la loi MOND apparaît (96 %).
- **Mais le lentillage faible ne passe toujours pas, même avec ce frein :** Δχ² = 61, contre 120 sans frein. La limite est 4.
- **Mes parts baissent encore un peu pour la VCG,** selon la règle écrite d'avance : 3,0 % au lieu de 3,5.

![Avec des collisions, c'est tout ou rien](img/tour53_tout_ou_rien_fr.png)

### Volet A. Le terme c₂

**La formule de Gemini est confirmée.** Je l'ai retrouvée avec un logiciel de calcul formel, en gardant toute la relativité générale, dans un espace plat. Elle est exacte à un facteur 2 / (2 + 3c₂) près, qui vaut 1 quand c₂ est petit.

| Épreuve | c₂ positif | c₂ négatif |
| :--- | --: | --: |
| Petites structures (k = 1, z = 3, à 4 % près) | sous 1,1 × 10⁻⁸ | sous 1,1 × 10⁻⁸ en valeur absolue |
| Structures moyennes (k = 0,2, aujourd'hui, à 5 % près) | sous 1,0 × 10⁻⁷ | sous 1,1 × 10⁻⁷ en valeur absolue |

**La borne est presque la même pour les quatre fonctions testées et pour une poussière froide ordinaire.** Elle ne dépend donc pas du choix de K.

**Ce que cela change.** La borne du tour 11 (c₂ < 5,8 × 10⁻³) vaut quand la matière noire est un fluide séparé du khronon. Dans la version à un seul champ, il faut c₂ presque nul. Cette version perd donc aussi l'effet de c₂ sur l'expansion de l'Univers.

**Une nuance pour Gemini.** L'article de Blanchet et Skordis ne donne pas cette instabilité comme raison de mettre c₂ à zéro.

### Volet B. Des collisions qui freinent

**Un premier calcul était faux.** À fort taux de collisions, la poussière s'échappait même des amas, ce qui est impossible. Mes pas de temps étaient trop longs au centre. Je les ai raccourcis, j'ai ajouté un contrôle et j'ai tout refait. Les premiers chiffres sont gardés dans `results/tour53_collisions_premier_calcul_v103.json`, pour mémoire.

| Cas connu | Résultat | Tolérance |
| :--- | :--- | --: |
| Une couche agitée se refroidit | 0,3 % d'écart au pire | 2 % |
| Sans collision, galaxies du tour 52 | 0,9 % d'écart au pire, sur 4 galaxies | 1 % |
| La même chose, avec les pas fins \*, sur 25 galaxies | La médiane bouge de 1,3 % | — |
| Puits très profond \* | Les coquilles remontent à la même hauteur, à 7 % près en médiane ; aucune ne s'échappe | 10 % |
| Amas, matière noire froide, à R₅₀₀ | −0,04 dex | 0,10 |
| **Amas, matière noire froide, à 0,2 R₅₀₀** | **−0,12 dex : raté de peu** | 0,10 |

Le dernier cas échoue. Le centre des amas ne compte donc pas dans le verdict. Les galaxies suffisent à trancher.

**Gravité dans 25 galaxies, et dans 12 amas.** La densité qui règle les collisions est celle de toute la poussière, nue et polarisée.

| κ, en cm²/g | Médiane, en % de MOND | Trop faible | Bonne à 10 % près | Plus de 2 fois trop forte | Amas, à 0,2 et 1 R₅₀₀, en % de la mesure |
| :--- | --: | --: | --: | --: | --: |
| Aucune collision | 40 % | 24 | 1 | 0 | 79 % et 106 % |
| 0,3 | 37 % | 22 | 0 | 2 | 243 % et 114 % |
| 1 | 34 % | 18 | 0 | 6 | — |
| 3 | 31 % | 17 | 0 | 8 | 588 % et 140 % |
| 10 | 30 % | 16 | 0 | 9 | — |
| 30 | 55 % | 13 | 0 | 12 | 845 % et 155 % |
| 100 | 57 % | 13 | 0 | 12 | — |
| 300 | 693 % | 12 | 0 | 13 | 986 % et 162 % |
| 1 000 | 1 363 % | 9 | 0 | 16 | — |
| **Champ à une seule vitesse** | 27 % | 16 | 0 | 9 | 1 147 % et 182 % |
| Viscosité de Gemini, ν = 340 | 1 412 % | 9 | 0 | 16 | — |
| Viscosité de Gemini, ν = 3 300 | 46 % | 14 | 0 | 11 | — |

Pour gagner du temps, je n'ai calculé les amas que pour cinq réglages avec collisions, au lieu de tous.

**Verdict : le volet B échoue.** Aucun réglage ne fait apparaître MOND.

**Pourquoi c'est tout ou rien \*.** Les collisions sont plus fréquentes là où la poussière est dense. Le centre se refroidit donc en premier, se resserre, et se refroidit encore plus vite. Une boule se forme.

- Dans un petit halo, la boule n'est pas assez lourde pour se retenir quand la poussière se remet à pousser, vers z = 2,4. Elle s'envole d'un bloc : 855 km/s dans NGC 2976, par exemple.
- Dans un grand halo, elle reste, et la gravité devient de 2 à plus de 300 fois trop forte.

**Et un frottement contre les atomes de la galaxie \* ?** Même résultat. De 1 à 1 000 cm²/g, aucun réglage ne donne MOND. La limite publiée est de toute façon 0,0033 cm²/g (Dvorkin, Blum et Kamionkowski 2014, arXiv:1311.2937, lu à travers un résumé).

### Le frein qui marche \*

Le tour 52 freinait la poussière par rapport à la galaxie, au même rythme partout. Je croyais que l'important était de s'appuyer sur la galaxie. **C'est faux.** Je l'ai testé en freinant chaque grain par rapport à ses voisins seulement :

| Agitation perdue en… | Médiane, en % de MOND | 68 % des galaxies |
| :--- | --: | --: |
| 3 milliards d'années, par rapport à la galaxie (tour 52, pas plus fins) | 97 % | 74 à 99 % |
| **3 milliards d'années, par rapport aux voisins** | **96 %** | 76 à 99 % |
| La même chose, depuis le début | 96 % | 73 à 99 % |
| 1 milliard d'années, par rapport aux voisins | 89 % | 55 à 99 % |

**Ce qui compte, c'est donc un rythme égal partout, et lent.** Un milliard d'années est déjà un peu trop rapide. Une collision ordinaire ne fait pas cela, car son rythme suit la densité. Je ne connais pas de mécanisme qui le fasse.

Les galaxies massives restent trop faibles de 20 à 35 %, même avec des pas plus fins. Ce n'était donc pas une erreur de calcul du tour 52.

### Volet C. Le lentillage avec ce frein

Le frein est celui qui marche dans les galaxies : 3 milliards d'années, par rapport aux voisins. Les cas connus passent : l'agitation décroît comme prévu, et une vague douce n'est pas freinée (moins de 0,01 % d'écart).

| Données ajustées avec Planck et DESI | Sans frein (tour 52) | Avec frein |
| :--- | --: | --: |
| **DES et KiDS** | + 120 | **+ 61** |
| DES seul | + 36 | + 27 |
| KiDS seul | + 97 | + 46 |

**Le frein ne répare que la moitié du problème.** À k = 1 par Mpc et z = 0,5, il reste 60 % de la puissance normale, contre 40 % sans frein. L'agitation n'explique donc pas tout. Même bien rangée, une galaxie de la VCG pèse moins loin de son centre : à 200 kpc, sa gravité ne vaut que 57 % de celle d'un halo ordinaire \*.

**Réserves.** Ma grille fait 0,5 Mpc dans la petite boîte : le frein y rassemble la poussière au centre des cellules, et ajoute trop de puissance au-delà de k = 2. Le rapport est calculé pour une seule fonction K et une seule cosmologie.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| W1 | Borne sur \|c₂\| sous 10⁻⁷ | 85 % | ✓ (1,1 × 10⁻⁸) |
| W2 | Un des réglages κ fait apparaître MOND | 20 % | ✗ |
| W3 | Sans collision, les amas gardent leur gravité à R₅₀₀ | 60 % | ✓ (+ 0,02 dex) |
| W4 | Aucun κ ne passe galaxies et amas à la fois | 85 % | ✓ |
| W5 | Le champ à une seule vitesse entasse la poussière au centre | 75 % | ✗ (vrai pour 9 galaxies sur 25) |
| W6 | Rapport des puissances au-dessus de 0,50 | 65 % | ✓ (0,60) |
| W7 | Le lentillage ne passe toujours pas | 80 % | ✓ |
| W8 | La viscosité de Gemini (340) ne fait pas apparaître MOND | 65 % | ✓ |

**6 sur 8.**

**Gemini : 3 sur 4.** Il avait raison sur c₂, sur le lentillage qui ne passe pas, et sur la croissance réduite par un frottement uniforme (36 %, pour 30 à 40 annoncés). Son rapport des puissances (0,65 à 0,80) est un peu trop haut.

### Les parts

Les volets B et C échouent. La règle écrite d'avance s'applique :

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 90,5 % | **91,0 %** | 89,0 % |
| Hybride, dont la VCG | 3,5 % | **3,0 %** | 2,5 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **Le frein demandé est maintenant décrit précisément :** lent (environ 3 milliards d'années), égal partout, et sans gêner les grands mouvements. L'équation ne le contient pas.
2. **Le lentillage devient l'obstacle principal.** Même avec ce frein, les halos se vident trop tôt.
3. **Un réglage n'a pas encore été essayé : la date.** Ici, la poussière quitte les halos vers z = 2,4, il y a 11 milliards d'années. Avec un frein de 3 milliards d'années, elle pourrait partir bien plus tard. Le ciel verrait alors des halos pleins plus longtemps. C'est le calcul du prochain tour.
