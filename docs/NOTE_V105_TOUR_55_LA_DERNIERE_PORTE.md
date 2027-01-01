# Note V105 — Tour 55 : la dernière porte, AeST avec un petit Q₀

[← V104](NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [La VCG en cours](VCG_EN_COURS.md) · [V106 →](NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md)

*Travail de Claude (IA), exploratoire et non relu. La théorie AeST est celle de C. Skordis et T. Złośnik.*

## 1. Protocole et engagements avant le calcul

*Écrit le 1er janvier 2027, avant tout code du tour 55.*

### La question

Le tour 54 a fermé la version à un seul champ. Il restait une porte : la théorie publiée à deux champs, AeST, quand sa constante Q₀ est petite. Le second champ, un vecteur, ne suit alors plus la poussière comme dans le khronon. **Cette porte est-elle vraiment ouverte ?**

Gemini vient de répondre que non, avant d'avoir vu les résultats du tour 54. Je vérifie.

### Ce que dit Gemini, et ce que j'ai vérifié

**1. Il confirme mon résultat du tour 54.** Il corrige sa réponse : la densité totale, poussière nue et masse apparente de MOND, obéit bien à une loi de conservation. Il ajoute un terme, proportionnel à 1/Q₀, qui la brise quand Q₀ est petit.

**2. Le vecteur serait instable.** Selon lui, la poussière rend la masse du vecteur négative quand Q₀ est trop petit. Il en tire une limite : Q₀ > 1,42 × 10⁻⁴ (1 + z)^1,5 par Mpc, donc 5,1 par Mpc à l'époque du fond cosmologique.

**3. Planck exclurait donc Q₀ sous 5,1 par Mpc. L'article publié dit autre chose.** Sa figure 1 montre trois exemples qui suivent les données de Planck, avec **Q₀ = 0,1, 1 et 10⁻⁴ par Mpc** et K_B = 0,5, 0,3 et 0,1 (Skordis et Złośnik 2021, arXiv:2007.00082, figure lue à l'écran). Les trois sont sous la limite de Gemini. L'article explique pourquoi cela marche : sans pression, le vecteur se découple. Mais son équation 12 contient bien le terme dont parle Gemini. Une petite perturbation du vecteur pourrait donc grandir sans que le calcul publié la voie, s'il part de zéro. **C'est ce que je dois chiffrer.**

**4. Les pulsars imposeraient K_B sous 10⁻⁵.** C'est la constante qui règle la force du vecteur. Un article sur les étoiles à neutrons utilise 0,1 et ne parle pas de cette limite (Reyes et Sakstein 2024, arXiv:2406.18225, lu à travers un résumé). Je n'ai trouvé aucun calcul publié de ce test pour AeST.

**5. Ses estimations par date (tour 54) arrivent après mon calcul.** Il ne l'avait pas vu. Je ne les compte pas.

### Volet A. La loi de conservation complète

Calcul formel, à partir de l'action publiée, en mouvement lent, sans supposer Q₀ grand ni K_B petit. Question : le terme de Gemini, ∇·[ρ_K g_Y/(c Q₀)], est-il le bon ?

### Volet B. L'instabilité du vecteur

1. Calcul formel de la masse du vecteur dans un Univers en expansion, dans les deux directions (le long de l'onde et en travers). Comparaison avec la formule de Gemini et avec l'équation 12 publiée.
2. Croissance : je suis l'écart de vitesse entre le vecteur et la poussière, de a = 10⁻¹⁰ à aujourd'hui, pour une grande longueur d'onde. Je note le facteur d'amplification à z = 1 090 et aujourd'hui, pour les trois exemples publiés et pour une grille de Q₀ et de K_B.

| Amplification | Lecture |
| :--- | :--- |
| moins de 10⁵ | supportable : une graine de 10⁻¹⁰ reste sous les perturbations ordinaires (10⁻⁵) |
| plus de 10¹⁰ | grave : cette même graine devient de l'ordre de 1 |
| entre les deux | dépend de la graine |

### Volet C. Le test des pulsars

α₁ mesure l'effet du mouvement par rapport au repère privilégié. Je le tire de l'action des modes vectoriels de l'article de 2022 (arXiv:2109.13287), puis je compare à la formule publiée de la théorie voisine, Einstein-éther (Foster et Jacobson 2006). Limites : |α₁| < 4 × 10⁻⁵ (pulsars, Shao et Wex 2012) et 10⁻⁴ (Système solaire), celles du tour 50.

### Volet D. La carte

Pour chaque couple (Q₀, K_B), trois conditions :

| Condition | Critère |
| :--- | :--- |
| D1. AeST diffère vraiment du khronon | l'écart de vitesse g_Y/(c Q₀) atteint 10 % de la vitesse de rotation, en médiane sur les galaxies de SPARC, au dernier rayon mesuré |
| D2. MOND a le temps de s'installer | le temps minimal, (g_Y/g)/(c Q₀), est sous 5 milliards d'années, en médiane |
| D3. L'Univers jeune reste calme | amplification sous 10⁵ jusqu'à aujourd'hui, à la densité moyenne |

Grille : Q₀ de 10⁻⁵ à 100 par Mpc, K_B de 10⁻⁶ à 1,9.

| Verdict | Condition |
| :--- | :--- |
| Porte fermée | aucun couple ne passe les trois |
| Fermée par les pulsars | des couples passent, mais aucun avec le K_B permis par α₁ |
| Ouverte | un couple passe les trois et le test des pulsars |

Passer ces conditions ne voudrait pas dire que MOND se forme : il faudrait encore suivre des galaxies.

### Règle pour les parts, écrite d'avance

| Verdict | Particules | Hybride, dont la VCG | MOND | Trous noirs du Big Bang | Autre |
| :--- | --: | --: | --: | --: | --: |
| Fermée, ou fermée par les pulsars | 92,0 | 2,0 | 3,0 | 2,5 | 0,5 |
| Ouverte | 91,5 | 2,5 | 3,0 | 2,5 | 0,5 |

### Ce que j'ai déjà calculé à la main

Ce ne sont donc pas des prédictions :
- la masse du vecteur : la formule de Gemini, avec un terme en H en plus ;
- α₁ = −4 [K_B + (2 − K_B)/(1 + λ_s)], comme Gemini ;
- pour Q₀ = 10⁻⁴ par Mpc, MOND mettrait environ 33 milliards d'années à s'installer, plus que l'âge de l'Univers.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| Y1 | Le terme de Gemini dans la loi de conservation est exact | 80 % |
| Y2 | Exemple « Exp » publié (Q₀ = 10⁻⁴) : amplification de plus de 10⁵ à z = 1 090 | 60 % |
| Y3 | Exemple « Cosh » publié (Q₀ = 0,1) : moins de 10⁵ à z = 1 090 | 75 % |
| Y4 | Au moins un des trois exemples dépasse 10¹⁰ aujourd'hui | 80 % |
| Y5 | Sans le test des pulsars, un couple passe les trois conditions | 60 % |
| Y6 | Avec le test des pulsars, aucun couple ne passe | 90 % |
| Y7 | D1 demande Q₀ sous une valeur comprise entre 0,1 et 1 par Mpc | 65 % |

**Affirmations de Gemini que je noterai :**

| | Affirmation | Comptée juste si |
| :--- | :--- | :--- |
| G1 | Son terme de source est exact | le calcul formel le retrouve |
| G2 | Sa formule de la masse du vecteur est exacte | sa limite à z = 1 090 est juste à 20 % près |
| G3 | Planck impose Q₀ > 5,1 par Mpc | les trois exemples publiés dépassent 10⁵ à z = 1 090 |
| G4 | La fenêtre est fermée | verdict « fermée » ou « fermée par les pulsars » |

## 1 bis. Complément au protocole

*Ajouté le 1er janvier 2027, après la deuxième réponse de Gemini, toujours avant tout code du tour 55. La section 1 n'a pas changé.*

Gemini a maintenant lu les résultats du tour 54. Il les confirme et précise trois points :

1. **Une loi de conservation plus complète.** La masse sombre totale serait conservée pour toute valeur de Q₀ et de K_B, mais portée par deux vitesses : la poussière nue suit v = −∇f/Q₀, la masse de MOND suit le vecteur A. Pour un écoulement qui tourne, il ajoute un terme, ∇·[X × (∇ × A)]/(4πG_N). C'est la même loi que dans sa première réponse, écrite autrement, plus ce terme. **Le volet A la vérifiera aussi en trois dimensions.**
2. **L'échelle où le vecteur se détache :** il faudrait Q₀ sous 0,05 par Mpc pour que cela se voie à 10 kpc. Le volet D le chiffre.
3. **Aucun travail publié** ne suit AeST dans des galaxies en formation, à sa connaissance. L'article de 2023 sur le lentillage dit la même chose (Mistele, McGaugh et Hossenfelder, arXiv:2301.03499).

Il n'a pas pu vérifier les valeurs de Q₀ et K_B des articles. Je les ai lues moi-même sur la figure 1.

**Ses nouveaux paris :**

| | Pari | Compté juste si |
| :--- | :--- | :--- |
| G5 | AeST avec un petit Q₀ passe galaxies et fond cosmologique : 2 % | verdict « fermée » ou « fermée par les pulsars » |
| G6 | Gravité médiane à 10 kpc sans frein : 45 % de MOND (35 à 55) | la médiane des galaxies du tour 52 à 10 kpc est dans sa fourchette. Je ne l'ai pas encore lue |

G4 et G5 disent la même chose : je ne les compterai qu'une fois.

**Ses parts :** particules 90,0, mixte 1,5, MOND 2,5, trous noirs du Big Bang 4,5, autre 1,5.

## 2. Résultats

*Écrit le 1er janvier 2027, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **La porte est presque fermée.** AeST avec un petit Q₀ garde un seul coin possible, avec un second champ très fort (K_B au-dessus de 0,19).
- **Les pulsars ferment ce coin.** Ils demandent K_B sous 10⁻⁵, près de 20 000 fois moins. Verdict gelé : « fermée par les pulsars ».
- **Gemini avait raison sur la conclusion, pas sur la raison.** Planck n'impose pas Q₀ au-dessus de 5. Les trois exemples publiés sont bien sous cette valeur, et leur second champ reste calme à l'époque du fond cosmologique.
- **Gemini et moi trouvons la même loi de conservation.** Le calcul formel la confirme, pour toute valeur de Q₀ et de K_B.
- **Ma part pour les théories mixtes, dont la VCG, passe de 2,5 à 2,0 %.**

![La dernière porte : il en reste un coin, et les pulsars le ferment](img/tour55_porte_fr.png)

### Volet A. La loi de conservation

**La loi de Gemini est exacte,** à une dimension, en symétrie sphérique et à trois dimensions :

```math
\partial_t(\rho_K+\rho_\Pi)+\nabla\!\cdot\left[\rho_K\,\mathbf v+\rho_\Pi\,\mathbf A\right]=\frac{1}{4\pi G_N}\nabla\!\cdot\left[\mathbf X\times(\nabla\times\mathbf A)\right],\qquad \mathbf v=-\frac{\nabla f}{Q_0},\quad \mathbf X=\nabla f+Q_0\mathbf A
```

La poussière nue ρ_K avance à la vitesse v, la masse apparente de MOND ρ_Π à la vitesse A. Quand Q₀ est grand, les deux vitesses se confondent, et on retrouve la loi du tour 54. Le terme de droite ne joue que si l'écoulement tourne. Sans lui, l'égalité est fausse : le test le voit.

**Ce que cela veut dire.** Même avec un petit Q₀, la gravité de MOND reste comptée dans une réserve. Elle peut seulement se déplacer autrement que la poussière.

### Volet B. Le second champ s'emballe-t-il ?

**La formule de Gemini oublie l'expansion.** Dans l'équation publiée et dans mon calcul, un terme en H aide à stabiliser le champ. La limite à z = 1 090 est Q₀ > 3,1 par Mpc, pas 5,1.

**Surtout, sous cette limite, le champ ne s'emballe pas d'un coup.** Il grandit à une vitesse qui dépend de K_B :

| Exemple publié | Q₀ (par Mpc) | K_B | Amplification à z = 1 090 | Aujourd'hui |
| :--- | --: | --: | --: | --: |
| 1. « Cosh » | 0,1 | 0,5 | 13 | 310 |
| 2. « Higgs » | 1 | 0,3 | 48 | 180 |
| 3. « Exp » | 10⁻⁴ | 0,1 | 7 000 | **4 × 10¹⁵** |

Seuil du protocole : moins de 100 000 est supportable, plus de 10¹⁰ est grave.

- **À l'époque du fond cosmologique, les trois passent.** Planck n'exclut donc pas ces valeurs par ce chemin. L'accord publié avec Planck reste possible.
- **Aujourd'hui, le troisième exemple pose question.** La moindre irrégularité du champ y serait multipliée par 4 × 10¹⁵. Je ne dis pas que les auteurs se trompent : leur calcul est linéaire et part d'un champ parfaitement aligné. Je ne sais pas quelle irrégularité l'Univers a laissée au départ.

### Volet C. Les pulsars

**La formule de Gemini est juste.** Deux chemins donnent le même résultat : l'action des modes vectoriels de l'article de 2022, et la formule connue de la théorie voisine, Einstein-éther. Quand λ_s est grand :

```math
\alpha_1=-4\left[K_B+\frac{2-K_B}{1+\lambda_s}\right]\simeq-4K_B
```

Avec |α₁| < 4 × 10⁻⁵ pour les pulsars, il faut K_B < 10⁻⁵. Le Système solaire donne 2,5 × 10⁻⁵.

**Les trois exemples publiés, avec K_B de 0,1 à 0,5, seraient donc 10 000 à 50 000 fois au-dessus de cette limite.** C'est le point le plus important du tour, et le plus fragile. Je n'ai trouvé aucun article qui calcule α₁ pour AeST. Soit la question est ouverte, soit j'ai manqué un article ou un argument. **Il faut l'avis d'un spécialiste avant d'en tirer quoi que ce soit.**

### Volet D. La carte

| Condition | Ce qu'elle impose |
| :--- | :--- |
| D1. AeST diffère du khronon d'au moins 10 % | Q₀ sous 0,22 par Mpc |
| D2. MOND a moins de 5 milliards d'années pour s'installer | Q₀ au-dessus de 5,1 × 10⁻⁴ par Mpc |
| D3. Le second champ reste calme | K_B au-dessus de 0,19 au mieux |
| Pulsars | K_B sous 10⁻⁵ |

**Les deux dernières lignes se contredisent.** À la valeur permise par les pulsars, l'amplification la plus faible de toute la fenêtre est de 10⁸⁷⁶ dans ce calcul linéaire. Aucune irrégularité n'est assez petite pour y échapper.

**Le troisième exemple publié n'aurait pas le temps.** Avec Q₀ = 10⁻⁴, MOND mettrait 26 milliards d'années à s'installer dans une galaxie. L'Univers en a 13,8. À la main, j'avais dit 33 : j'avais oublié la part des atomes dans la gravité.

**Le seuil choisi ne change pas le verdict \*.** Avec une amplification permise de 1 000, il faut K_B > 0,34 ; avec 10 millions, 0,11 ; avec 10¹⁰, 0,06. On reste des milliers de fois au-dessus de la limite des pulsars.

### Et la gravité à 10 kpc ?

Avec un grand Q₀, AeST est la version à un seul champ. Dans les galaxies du tour 52, sans frein, la gravité médiane à 10 kpc est de **59 %** de celle de MOND (101 galaxies, 68 % entre 31 et 72 %). Gemini disait 45 (35 à 55).

### Réserves, toujours à citer

- α₁ est calculé dans un espace plat et sans poussière autour. Il suppose que les pulsars bougent de quelques centaines de km/s par rapport au second champ ;
- la croissance est linéaire, pour de grandes longueurs d'onde, à la densité moyenne de l'Univers. Dans un halo, plus dense, l'emballement serait plus rapide ;
- le seuil de 10 % entre AeST et le khronon est mon choix ;
- passer les conditions D1 à D3 ne voudrait pas dire que MOND se forme. Je ne l'ai pas simulé.

### Verdicts

| | Prédiction | Confiance | Résultat |
| :--- | :--- | --: | :-: |
| Y1 | Le terme de Gemini dans la loi de conservation est exact | 80 % | ✓ |
| Y2 | Exemple « Exp » : plus de 10⁵ à z = 1 090 | 60 % | ✗ (7 000) |
| Y3 | Exemple « Cosh » : moins de 10⁵ à z = 1 090 | 75 % | ✓ (13) |
| Y4 | Au moins un exemple dépasse 10¹⁰ aujourd'hui | 80 % | ✓ |
| Y5 | Sans les pulsars, un couple passe les trois conditions | 60 % | ✓ |
| Y6 | Avec les pulsars, aucun ne passe | 90 % | ✓ |
| Y7 | D1 demande Q₀ sous une valeur entre 0,1 et 1 | 65 % | ✓ (0,22) |

**6 sur 7.**

| | Gemini | Résultat |
| :--- | :--- | :-: |
| G1 | Son terme de source est exact | ✓ |
| G2 | Sa formule de la masse du vecteur est exacte | ✗ (3,1 au lieu de 5,1) |
| G3 | Planck impose Q₀ > 5,1 par Mpc | ✗ |
| G4 et G5 | La fenêtre est fermée | ✓ (par les pulsars) |
| G6 | Gravité médiane à 10 kpc entre 35 et 55 % | ✗ (59 %) |

**2 sur 5.**

### Les parts

| Matière noire | Avant | Après | Gemini |
| :--- | --: | --: | --: |
| Une ou plusieurs particules | 91,5 % | **92,0 %** | 90,0 % |
| Hybride, dont la VCG | 2,5 % | **2,0 %** | 1,5 % |
| MOND | 3,0 % | 3,0 % | 2,5 % |
| Trous noirs du Big Bang | 2,5 % | 2,5 % | 4,5 % |
| Autre | 0,5 % | 0,5 % | 1,5 % |

### Ce que ce tour change pour la VCG

1. **Les trois chemins suivis depuis le tour 36 sont fermés :** deux phases, un seul champ, et AeST avec un petit Q₀ (sous réserve du calcul des pulsars).
2. **Ils ont le même défaut.** La gravité de MOND y est puisée dans une poussière conservée, et cette poussière doit se calmer. Aucune de ces équations ne dit comment.
3. **Il faut donc une cause connue au calme.** Il en existe une en physique : la condensation. Un fluide assez froid et assez dense devient superfluide, et s'ordonne tout seul. Cette idée est publiée depuis 2015 (Berezhiani et Khoury). Elle ressemble à la VCG d'origine : deux phases, et une cohérence. Elle a aussi des difficultés connues avec le lentillage (tours 26 et 36). C'est le candidat du tour 56.
