# Note V104 — Tour 54 : et si la poussière partait plus tard ?

[← V103](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V105 →](NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md)

*Travail de Claude (IA), exploratoire et non relu. L'équation à un seul champ est celle de L. Blanchet et C. Skordis. La théorie à deux champs, AeST, est celle de C. Skordis et T. Złośnik.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 54.*

### La question

Au tour 53, un frein lent donne la bonne gravité dans les galaxies, mais le lentillage faible ne passe pas : les halos se vident trop tôt. Dans la fonction de Gemini, la poussière part vers z = 2,4, il y a 11 milliards d'années. **Une date plus récente peut-elle sauver la version à un seul champ ?**

### Ce que dit Gemini, et ce que j'ai vérifié

**1. Aucun mécanisme connu ne donne un frein lent et égal partout.** Je n'en connais pas non plus.

**2. Ses temps sont justes.** J'ai refait le calcul : 9,5, 8,0, 6,5, 5,2 et 3,5 milliards d'années entre chaque date et aujourd'hui.

**3. Une galaxie en équilibre MOND peut peser autant, à 200 kpc, qu'un halo ordinaire.** Sa formule est juste, mais avec a₀ = 1,2 × 10⁻¹⁰ m/s². Avec notre valeur (0,77), la masse est 20 % plus basse. Ce qui manque, c'est la réserve de poussière, pas la loi.

**4. Dans AeST, la masse apparente de MOND ne vient pas de la poussière conservée.** C'est le point le plus important. Gemini dit l'avoir démontré, avec Y = |∇ϕ|². **Cette formule n'est juste que si le vecteur est immobile.** Dans l'article sur la stabilité de la théorie, c'est la combinaison ∇ϕ + Q₀α qui apparaît, où α est la vitesse du vecteur (Skordis et Złośnik 2022, arXiv:2109.13287, lu à travers un résumé). Les articles publiés sur les galaxies prennent un vecteur immobile (Mistele, McGaugh et Hossenfelder 2023, arXiv:2301.03499, même réserve). Le résultat peut donc changer quand la poussière bouge.

### Volet A. Cinq dates

Fonction de Gemini (tour 51). Je ne déplace que n₂, la densité du mur : n₂ = (1 + z_t)³, pour **z_t = 1,5, 1,0, 0,7, 0,5 et 0,3**. Le reste ne change pas.

Le frein est celui du tour 53 : 3 milliards d'années, le même partout, par rapport aux voisins. **Il commence à la date z_t.** C'est le choix le plus favorable : avant cette date, la poussière ne sent pas de pression, et un frein la ferait tomber au centre. Un contrôle prévu le vérifie, à z_t = 0,5, avec un frein qui commence à z = 2,4.

Pour chaque date :
- **galaxies :** les 25 du tour 53, critère du tour 52 (médiane à moins de 0,05 dex de MOND, demi-largeur de moins de 0,10 dex) ;
- **lentillage :** mêmes boîtes, mêmes tirages et même chaîne qu'au tour 53, avec Planck, DESI, DES et KiDS ;
- **fond cosmologique et forêt Lyman-α :** épreuves du tour 51 (Δχ² sous 4), pour information.

| Verdict | Condition |
| :--- | :--- |
| Une date convient | MOND se forme dans les galaxies, et Δχ² du lentillage sous 4 |
| Fenêtre possible | MOND se forme, et Δχ² entre 4 et 9 |
| Aucune date | sinon. La version à un seul champ est alors close, sauf fait nouveau |

**Cas connus :** la date du tour 53 (n₂ = 40) redonne sa gravité à 1 % près et son rapport des puissances à 1 % près sur un tirage.

### Volet B. AeST, quand la poussière bouge

Calcul formel, sans simulation. Je pars de l'action publiée et je garde tout : métrique, vecteur, scalaire, mouvement lent. Trois questions, chacune avec une réponse par oui ou par non :
1. La masse apparente de MOND entre-t-elle dans la loi de conservation ?
2. Quand la poussière tombe en chute libre, la gravité de MOND existe-t-elle ?
3. Quand la poussière est au repos, retrouve-t-on la loi MOND publiée ?

J'ai fait ce calcul à la main avant d'écrire ce protocole. Ma réponse est : non, non, oui. Le calcul formel doit la confirmer ou la corriger. Ce n'est donc pas une prédiction.

### Volet C. La masse à 200 kpc

Sur les 25 galaxies, je compare trois gravités à 200 kpc : la loi MOND seule, le halo ordinaire, et la VCG freinée du tour 53. Cela teste la réponse de Gemini : la loi n'est pas en cause, la réserve l'est.

### Règle pour les parts, écrite d'avance

| Volet A | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Une date convient | 90,0 | 4,0 | 3,0 | 2,5 | 0,5 |
| Fenêtre possible | 90,5 | 3,5 | 3,0 | 2,5 | 0,5 |
| Aucune date | 91,5 | 2,5 | 3,0 | 2,5 | 0,5 |

Les volets B et C ne changent pas les parts.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| X1 | Aucune date ne passe les galaxies et le lentillage (Δχ² sous 9) | 70 % |
| X2 | La gravité des galaxies baisse à chaque date plus récente | 75 % |
| X3 | À z_t = 0,5, MOND se forme encore | 30 % |
| X4 | À z_t = 0,5, le lentillage donne Δχ² sous 9 | 45 % |
| X5 | À z_t = 0,3, le lentillage donne Δχ² sous 4 | 65 % |
| X6 | À z_t = 1, le rapport des puissances (k = 1, z = 0,5) est entre 0,65 et 0,80 | 60 % |
| X7 | Avec un frein commencé à z = 2,4 et z_t = 0,5, la gravité dépasse 120 % de MOND | 65 % |
| X8 | Le fond cosmologique passe pour au moins quatre dates sur cinq | 75 % |

**Paris de Gemini (tour 54).** Aucune date ne passe à la fois 90 % de MOND et Δχ² sous 9 : 75 %. Ses valeurs par date :

| z_t | Gravité, en % de MOND | Rapport des puissances (k = 1, z = 0,5) | Δχ² |
| --: | --: | --: | --: |
| 1,5 | 94 (91 à 97) | 0,65 (0,61 à 0,69) | 45 (35 à 55) |
| 1,0 | 90 (85 à 94) | 0,72 (0,67 à 0,77) | 30 (22 à 40) |
| 0,7 | 84 (78 à 90) | 0,82 (0,77 à 0,87) | 15 (10 à 22) |
| 0,5 | 77 (70 à 85) | 0,95 (0,90 à 0,98) | 6 (3 à 11) |
| 0,3 | 67 (58 à 76) | 0,98 (0,94 à 1,00) | 2 (0 à 5) |

Je compterai juste une de ses colonnes si au moins quatre valeurs sur cinq tombent dans sa fourchette. Un frein uniforme a une cause physique cohérente : 3 %. AeST passe toutes les épreuves : 15 %. Parts : particules 89,5, mixte 2,0, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 1er janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **Aucune date ne convient.** Si la poussière part tôt, les galaxies ont la bonne gravité, mais le lentillage ne passe pas. Si elle part tard, c'est l'inverse.
- **Ce n'est pas passé très loin.** Avec un départ il y a 6,5 milliards d'années, le lentillage passe (Δχ² = 2), mais les galaxies n'ont que 82 % de la bonne gravité. J'en demandais 89.
- **La version à un seul champ est donc close,** sauf fait nouveau. C'était la règle écrite d'avance.
- **La théorie à deux champs, AeST, a sans doute le même problème.** Gemini disait que non, et mon calcul à la main aussi. Le calcul formel nous corrige tous les deux.
- **Mes parts baissent pour la VCG :** 2,5 % au lieu de 3,0.

![Trop tôt pour le ciel, trop tard pour les galaxies](img/tour54_dates_fr.png)

### Volet A. Cinq dates

**Cas connus.** La date du tour 53 redonne exactement la même gravité et le même rapport des puissances.

| Départ | Il y a… | Gravité, en % de MOND | 68 % des galaxies | MOND se forme ? | Δχ² du lentillage | Sans l'excès de la grille \* |
| :--- | --: | --: | --: | :--- | --: | --: |
| z = 2,4 (tour 53) | 11,1 milliards d'années | 96 % | 76 à 99 % | oui | 61 | 44 à 51 |
| z = 1,5 | 9,5 | 93 % | 84 à 98 % | **oui** | 46 | 31 à 37 |
| z = 1 | 8,0 | 84 % | 75 à 90 % | indécis | 21 | 7 à 11 |
| z = 0,7 | 6,5 | 82 % | 67 à 88 % | indécis | **2** | −1 à 3 |
| z = 0,5 | 5,2 | 77 % | 67 à 87 % | non | **1** | 1 à 5 |
| z = 0,3 | 3,5 | 70 % | 60 à 86 % | non | **2** | 0 à 3 |

Il faut « oui » dans la cinquième colonne et moins de 9 dans la sixième. Aucune ligne n'a les deux.

**Le fond cosmologique et la forêt Lyman-α passent pour les cinq dates** (Δχ² d'au plus 1,4).

**Pourquoi les galaxies échouent quand la poussière part tard ?** Elle n'a pas le temps de se ranger, surtout loin du centre. À 50 kpc, la gravité ne vaut que 21 % de celle de MOND pour un départ à z = 0,7, contre 74 % au tour 53.

**Un frein plus rapide ou plus lent ne sauve pas cette date \*.** À z = 0,7, 1,5 milliard d'années donne 77 %, 3 milliards 82 %, et 5 milliards 71 %.

**Un frein commencé trop tôt ne marche pas non plus.** C'était un contrôle prévu. À z = 0,5, avec un frein qui commence à z = 2,4, la gravité médiane est de 74 %, et 7 galaxies sur 25 s'effondrent au centre. Le frein devrait donc s'allumer juste au bon moment. C'est une difficulté de plus.

**Une correction au tour 53 \*.** Sur ma grille, le frein rassemble la poussière au centre des cellules. Cela ajoute de la puissance aux petites échelles, et j'en avais mal mesuré l'effet. Sans cet excès, le Δχ² du tour 53 est de 44 à 51 au lieu de 61. Le verdict ne change pas.

### Volet B. AeST, quand la poussière bouge

Le calcul part de l'action publiée et garde la métrique, le vecteur et le scalaire, pour des mouvements lents. Il vérifie lui-même chaque étape.

| Question | Ma réponse à la main | Calcul formel |
| :--- | :-: | :-: |
| La masse apparente de MOND entre-t-elle dans la loi de conservation ? | non | **oui** |
| La gravité de MOND existe-t-elle quand la poussière tombe librement ? | non | non |
| Retrouve-t-on la loi publiée quand la poussière est au repos ? | oui | oui |

**Ma première réponse était fausse.** J'avais négligé un terme en d/dt, pourtant aussi grand que les autres.

**Ce que cela veut dire.** Quand le vecteur suit la poussière, les deux théories ont la même équation :

```math
\nabla^2\Phi=4\pi G\,(\rho_b+\rho_\tau),\qquad \partial_t\rho_\tau+\nabla\!\cdot(\rho_\tau\mathbf v)=0,\qquad \rho_\tau=\rho_K-\frac{c^2}{4\pi G}\nabla\!\cdot\left[(1-\mu)\nabla s\right]
```

C'est celle des tours 47 à 54. À fonctions égales, AeST hérite donc des mêmes difficultés : la poussière doit se calmer, et la gravité modifiée puise dans une réserve limitée.

**Où Gemini se trompe.** Il prend Y = |∇ϕ|². La vraie expression est Y = |∇ϕ + Q₀α|², où α est la vitesse du vecteur. Sa formule ne vaut que pour une galaxie parfaitement immobile.

**Réserves, toujours à citer :**
- le calcul suppose K_B petit et Q₀ grand, au-delà d'environ 0,1 par Mpc. Pour un Q₀ plus petit, le vecteur ne suit plus la poussière, et la théorie devient vraiment différente ;
- les lois de conservation sont vérifiées dans une direction d'espace ; les définitions, dans les trois ;
- je n'ai trouvé ce résultat dans aucun des articles lus, mais je n'ai pas tout cherché. Ce n'est relu par personne.

### Volet C. La masse à 200 kpc

Médiane sur les 25 galaxies :

| Comparaison, à 200 kpc | Valeur |
| :--- | --: |
| Loi MOND seule, face au halo ordinaire | 133 % |
| VCG freinée (tour 53), face au halo ordinaire | 57 % |
| Poussière que la loi MOND demande, face à celle du halo | 2,5 fois |

**Gemini a raison :** la loi n'est pas en cause, la réserve l'est. Ma phrase « une galaxie en équilibre MOND pèse toujours moins » était fausse.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| X1 | Aucune date ne passe les deux | 70 % | ✓ |
| X2 | La gravité baisse à chaque date plus récente | 75 % | ✓ |
| X3 | À z = 0,5, MOND se forme encore | 30 % | ✗ |
| X4 | À z = 0,5, Δχ² sous 9 | 45 % | ✓ (1) |
| X5 | À z = 0,3, Δχ² sous 4 | 65 % | ✓ (2) |
| X6 | À z = 1, rapport des puissances entre 0,65 et 0,80 | 60 % | ✗ (0,86) |
| X7 | Frein précoce : gravité au-dessus de 120 % | 65 % | ✗ (74 % en médiane) |
| X8 | Le fond cosmologique passe pour quatre dates sur cinq | 75 % | ✓ (les cinq) |

**5 sur 8.**

**Gemini : 2 sur 4.** Il a bien prévu qu'aucune date ne passe, et sa colonne des galaxies tombe juste quatre fois sur cinq. Ses deux colonnes sur le lentillage tombent juste deux fois sur cinq : il le voyait plus mauvais qu'il n'est.

### Les parts

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 91,0 % | **91,5 %** | 89,5 % |
| Hybride, dont la VCG | 3,0 % | **2,5 %** | 2,0 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **Un chapitre se ferme.** La version à un seul champ demandait déjà un frein sans cause connue. Même avec ce frein, réglé au mieux, galaxies et lentillage ne passent pas ensemble.
2. **Réserve sur ce verdict :** une seule famille de fonctions K, des galaxies à symétrie sphérique, et une grille grossière pour le lentillage. L'échec à z = 0,7 ne tient qu'à quelques pour cent de gravité.
3. **La porte encore ouverte :** AeST avec un Q₀ petit, quand le vecteur ne suit plus la poussière. Personne, à ma connaissance, n'a suivi cette théorie dans des galaxies qui se forment.
