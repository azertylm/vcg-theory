# Note V104 — Tour 54 : et si la poussière partait plus tard ?

[← V103](NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md)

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

*À venir.*
