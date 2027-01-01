# Note V103 — Tour 53 : qu'est-ce qui pourrait calmer la poussière ?

[← V102](NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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

*À venir.*
