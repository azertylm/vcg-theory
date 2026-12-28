# Note V86 — Tour 36 : la règle de phase que l'action contient déjà

[← V85](NOTE_V85_TOUR_35_UNIVERS_SIMULE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md) · [V87 →](NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md)

*Travail de Claude (IA), exploratoire et non relu. Gemini n'a pas vu cette note : il refait la dérivation de son côté.*

## 1. Protocole et engagements avant le calcul

*Écrit le 28 décembre 2026, avant tout code du tour 36.*

**La question.** Depuis le tour 14, il manque à la VCG une loi qui dise où φ = 1 et où φ = 0. Nous en avons essayé plusieurs, choisies à la main. Aucune n'a tenu, et un moratoire interdit d'en proposer une nouvelle qui ne sorte pas de l'action.

Or l'action de la synthèse V38.3 est assez précise pour en donner une. Je la dérive ici, sans rien ajouter.

### Étape 1 — Le point de départ

Pour un champ faible et statique, l'action de la synthèse et de la Note V42 revient à minimiser

```math
F=\int d^3x\left\{\frac{1}{8\pi G}\Big[|\nabla\Phi|^2-\varphi\,a_0^2\,H\!\Big(\frac{|\nabla\Phi|^2}{a_0^2}\Big)\Big]+\rho\,\Phi+V(\varphi)+\frac Z2|\nabla\varphi|^2\right\}+F_{\rm poussière},\qquad H'(x^2)=1-\mu(x)
```

- Les termes V(φ) et Z manquent dans la synthèse. Je prends les plus simples ; ils sont libres.
- Le filtre ξ (40 pc) est négligé : il ne joue pas à l'échelle d'une galaxie.

### Étape 2 — La poussière n'entre pas dans l'équation de φ

En variant φ : Z∇²φ = V′(φ) − a₀²H/(8πG) + ⟨L₀⟩. Pour le champ complexe de la V38.3, L₀ moyennée sur une solution vaut λ|Φ₀|⁴ = ρ²c⁴/(16 M_D⁴). Avec M_D ≥ 274 eV, c'est environ un milliard de fois plus petit que a₀²/(8πG) dans un halo.

**La poussière n'agit donc que par sa pression sur la paroi**, pas par son énergie.

### Étape 3 — La poussée de la polarisation

Prenons une paroi sphérique : φ = 1 dedans, φ = 0 dehors. Le flux μg est continu : dedans, le champ g vérifie μ(g/a₀) g = g_N, où g_N est le champ newtonien des baryons ; dehors, il vaut g_N. La force par unité de surface qui pousse la paroi vers l'extérieur est le saut de f − g ∂f/∂g, soit

```math
W(g_N)=\frac{1}{8\pi G}\Big[a_0^2H\!\Big(\frac{g^2}{a_0^2}\Big)-(g-g_N)^2\Big]=\frac{1}{4\pi G}\int_0^{g_N}\big[g(y)-y\big]\,dy
```

La seconde forme vient de dW/dg_N = (g − g_N)/(4πG). **Elle ne dépend pas de la loi choisie :** pour μ₂D, McGaugh ou toute autre, W est l'aire entre la courbe de MOND et celle de Newton.

**Conséquence 1.** W **augmente** avec g_N. La polarisation pousse donc surtout là où les baryons attirent fort, c'est-à-dire au centre, où elle ne sert à rien. Aux bords des galaxies, où la VCG en a besoin, elle est presque nulle.

### Étape 4 — La poussière résiste

Sa charge est conservée et elle ne peut pas entrer dans φ = 1 : la paroi doit la repousser. À l'équilibre, avec Π = V(0) − V(1) et une tension de paroi σ :

```math
W(g_N)+\Pi=P_{\rm poussière}+\frac{2\sigma}{R}
```

**Conséquence 2.** Si le halo donne la courbe de rotation observée, le poids de la poussière balayée jusqu'à R vaut environ P = (g_obs² − g_N²)/(8πG). Loin du centre, g_obs² ≈ a₀ g_N, et

```math
\frac{W}{P}\simeq\frac43\sqrt{\frac{g_N}{a_0}}\;\longrightarrow\;0
```

**La polarisation ne peut pas vider une galaxie de sa poussière là où MOND est utile.** Sans Π, la bulle doit s'arrêter vers g_N ~ a₀.

### Étape 5 — Une constante Π peut-elle sauver la règle ?

La règle devient : φ = 1 si W(g_N) + Π ≥ P. Elle a un seul nombre libre, et deux propriétés gênantes :

- **elle met tous les vides cosmiques en φ = 1** dès que Π > 0, car la pression y est nulle ;
- **elle est monotone :** si un point de galaxie est en φ = 1, tout point d'amas où g_N est plus grand et P plus petite y est aussi. Cela vaut pour tout potentiel V et toute loi μ.

### Ce que je calcule

1. **Contrôle de l'étape 3 :** dérivée numérique de F par rapport au rayon de la paroi, pour trois lois.
2. **La règle sans réglage (Π = 0)** sur les objets du tour 27 : SPARC au dernier point mesuré (φ = 1 voulu), elliptiques au rayon de demi-lumière et 12 amas à 0,2 R₅₀₀ (φ = 0 voulu). P : équation de Jeans dans un halo NFW, avec les baryons. Loi μ₂D, a₀ = 0,77 × 10⁻¹⁰ m/s².
3. **Π libre**, de zéro à l'infini : meilleur score moyen des trois classes.
4. **Les paires interdites :** part des galaxies de SPARC dominées par au moins un point d'amas entre 0,1 et 1 R₅₀₀.
5. **La pression pendant le balayage :** simulation de coquilles sphériques sans collision, repoussées par une paroi lente. Elle dit si la pression de Jeans du halo d'origine est la bonne.

### Le verdict

Critères du tour 27, inchangés. **Réussite :** chaque classe à 90 % au moins. **Partiel :** moyenne d'au moins 75 % et chaque classe à 60 %. **Échec :** sinon.

| Résultat, avec le meilleur Π | Particules / hybride / MOND et autres |
| :--- | :--- |
| Réussite | 84,0 / 10,0 / 6,0 |
| Partiel | 87,3 / 6,6 / 6,1 |
| Échec | 88,8 / 4,8 / 6,4 |

**Ce que dirait un échec :** l'action **écrite aujourd'hui** ne peut pas produire les deux phases qu'elle postule. Pas que toute théorie à deux phases est fausse. L'hybride ne tombe donc pas à zéro.

### Mes prédictions

| | Prédiction | Confiance |
| :--- | :--- | --: |
| T1 | Π = 0 : moins de 10 % des galaxies de SPARC en φ = 1 au dernier point | 85 % |
| T2 | Π = 0 : plus de la moitié des elliptiques en φ = 1, donc le tri est à l'envers | 75 % |
| T3 | Bord de la bulle à Π = 0 : g_N médian entre 0,2 et 1,5 a₀ | 70 % |
| T4 | Π libre : échec | 80 % |
| T5 | Au moins la moitié des galaxies de SPARC dominées par un point d'amas | 65 % |
| T6 | Avec la loi de McGaugh, T1 reste sous 25 % | 80 % |
| T7 | Pression simulée entre 0,5 et 2 fois celle de Jeans, au bord de la bulle | 65 % |

## 2. Résultats

*Écrit le 28 décembre 2026, après le calcul. Les lignes marquées \* sont des contrôles ajoutés après coup.*

### La réponse courte

- **L'action contient bien une règle de phase,** et elle est exacte : φ = 1 là où W(g_N) + Π dépasse la pression de la poussière.
- **Sans la constante Π, aucune bulle ne se forme** dans les galaxies testées, avec des halos moyens. La poussée de la polarisation atteint au mieux 48 % de la pression de la poussière.
- **Avec Π, les trois familles se trient à 97 %, mais c'est un trompe-l'œil.** \* Le tri échoue dès qu'on change de rayon, et la bulle s'emballe : elle balaierait 5 millions de parsecs en 83 millions d'années.
- **Et si la poussière n'est pas repoussée du tout ?** \* L'action ne l'exige pas, contrairement à ce que je supposais. Alors elle reste, et la gravité prédite au bord des galaxies de SPARC est 2,9 fois trop forte.
- **Conclusion : l'action V38.3 ne peut pas chasser la poussière des galaxies.** Ce n'est pas un défaut de réglage. Il faut changer l'action.

### L'étape 3 est vérifiée

En minimisant l'énergie directement, couche par couche, la force sur la paroi redonne W à 0,02 % près, pour μ₂D, McGaugh et la loi « simple », de 3 à 300 kpc. La poussière, elle, pèse 1,5 × 10⁻¹⁰ fois a₀²/(8πG) dans l'équation de φ : elle n'y compte pas.

### Sans Π : aucune bulle

Une paroi balaie la poussière à 10 km/s (simulation de 100 000 coquilles). Poussée W divisée par la pression mesurée :

| Galaxie | Là où g_N = a₀ | g_N = 0,1 a₀ | g_N = 0,01 a₀ | Maximum au-delà de 3 kpc \* |
| :--- | --: | --: | --: | --: |
| Naine à gaz | 0,45 | 0,37 | 0,20 | 0,48 |
| Petite spirale | 0,32 | 0,34 | 0,21 | 0,44 |
| Type Voie lactée | 0,26 | 0,16 | 0,09 | 0,27 |
| Spirale géante | 0,07 | 0,02 | 0,01 | 0,09 |

Il faudrait 1 pour que la paroi tienne.

- **SPARC au dernier point : 0 % en φ = 1.** Même résultat avec la loi de McGaugh.
- **Sans aucun modèle de halo,** en prenant le poids de poussière qu'exige la courbe de rotation observée : W vaut 0,29 fois ce poids (médiane de 173 galaxies), et le dépasse dans 8 % d'entre elles.
- **La simulation confirme l'équation de Jeans :** la pression mesurée vaut de 0,7 à 1,9 fois celle de Jeans. \* Quatre fois plus de coquilles ne changent rien à plus de 8 % près.

### Avec Π : une réussite affichée, que je n'accepte pas

| | Score |
| :--- | --: |
| Meilleur Π | 5,7 × 10⁻¹² J/m³, soit 1,6 fois a₀²/(8πG) |
| SPARC en φ = 1, dernier point | 91 % |
| Elliptiques en φ = 0, rayon de demi-lumière | 100 % |
| Amas en φ = 0, 0,2 R₅₀₀ | 100 % |
| **Verdict du critère gelé** | **réussite** |

**J'ai fait une erreur en écrivant le critère.** Au tour 27, une pression constante donnait déjà 97 % au même endroit, et j'avais noté que c'était un faux succès. J'ai repris ces rayons sans m'en souvenir. \* Voici les mêmes objets, avec le même Π, ailleurs :

| | φ = 1 voulu | φ = 0 voulu |
| :--- | --: | --: |
| SPARC, toute la courbe mesurée | 10 % | |
| Elliptiques à 5 rayons | | 36 % |
| Amas à 0,5 R₅₀₀ | | 58 % |
| Amas à R₅₀₀ | | 0 % |

La règle trie des **rayons**, pas des objets : tout ce qui est loin d'un centre passe en φ = 1. \* Exigée sur toute la zone utile, le meilleur Π est zéro, avec 0 % de SPARC : **échec**.

### Le coup de grâce : la bulle s'emballe \*

Une fois sortie du halo, plus rien ne retient la paroi : la pression de la poussière tombe à zéro, Π reste.

| Π choisi pour… | Vitesse de la paroi | Pour balayer 5 Mpc |
| :--- | --: | --: |
| Le meilleur tri | 0,17 c | 83 millions d'années |
| La moitié seulement de SPARC | 0,05 c | 290 millions d'années |

Toute la matière noire de l'Univers proche serait balayée en feuilles. Pour que la paroi reste sous 100 km/s, il faut Π < 2,3 × 10⁻¹⁷ J/m³ : **2,5 × 10⁵ fois moins** que ce que demandent les galaxies.

**Une tension de paroi n'aide pas.** Une bulle de rayon R n'existe que si Π > 2σ/R. Une tension capable d'arrêter une grande bulle interdit toutes les petites, donc toutes les galaxies.

### Une faille dans mon protocole, trouvée en me relisant \*

J'ai repris de la synthèse que la poussière « doit sortir », parce que sa densité s'annule en φ = 1. **C'est vrai seulement si φ vaut exactement 1.** Avec s = 1 − φ, la densité de masse conservée ne change pas, et la poussière ne coûte que P₀/s, où P₀ est la petite énergie de l'étape 2. L'énergie totale est la plus basse pour

```math
s=\sqrt{\frac{8\pi G\,P_0}{a_0^2H}}\approx 1.5\times 10^{-5}\quad(g=a_0)
```

Le champ peut donc s'installer à φ ≈ 0,99999 **sans rien expulser**. La paroi ne repousse la poussière que si elle est plus fine que la longueur d'onde du boson, soit moins de 0,6 parsec à 150 km/s, ou moins encore si le boson est plus lourd.

| Cas | Ce qui arrive | Verdict |
| :--- | :--- | :--- |
| Paroi très fine : poussière repoussée | La poussée ne suffit pas, aucune bulle | Pas de phase φ = 1 |
| Paroi plus épaisse : la poussière reste | MOND s'ajoute au halo : g vaut 2,9 fois la valeur observée (médiane de 175 galaxies) | Exclu |

Pour comparer, le halo seul, sans MOND, donne 1,2 fois la valeur observée. **Les deux cas échouent :** la conclusion ne dépend pas de la réponse.

### Une correction à la synthèse V38.3 \*

La synthèse disait que la sortie de la poussière coûte 0,33 à 1,3 fois l'énergie de polarisation. Elle comptait a₀²H/(8πG), en oubliant le terme −(g − g_N)².

| Voie lactée, jusqu'à 285 kpc | Énergie |
| :--- | --: |
| Énergie de polarisation publiée | 4,1 × 10⁵² J |
| **Gain réel, somme de W** | **8,0 × 10⁵¹ J** |
| Coût publié de la sortie | 1,4 à 5,4 × 10⁵² J |

Le gain réel paie de 15 % à 57 % du coût. **Pour la Voie lactée, le bilan total est donc négatif aussi, pas seulement celui de la paroi.**

### Ce qui est montré, et ce qui ne l'est pas

**Montré, sous ces hypothèses :** action linéaire en φ, champ faible et statique, symétrie sphérique, poussière sans collision qui ne peut pas disparaître. La forme de V(φ) n'entre que par Π et par la tension de la paroi ; la loi μ et la masse de la poussière ne changent rien à la conclusion.

**Pas montré :**
- Que toute théorie à deux phases est impossible.
- Que mon calcul est nouveau. Je ne l'ai pas trouvé ailleurs, mais ma recherche a été courte.
- Que rien ne m'échappe : **personne d'autre n'a encore vérifié la dérivation.** C'est le travail demandé à Gemini.

### Les trois sorties possibles

1. **La poussière ne sort pas, elle est diluée.** Un seul champ joue les deux rôles, sans phases. C'est la voie de Skordis et Złośnik (2021) et de Blanchet et Skordis (2024). Le « condensat » y est négligeable près des galaxies et compte dans les amas. Aux très faibles accélérations, il imite même une masse négative (Durakovic et Skordis 2023), ce qui rejoint l'intuition de Valentin du 27 décembre. Problème connu : le lentillage (Mistele et al. 2023).
2. **La phase dépend de la température.** C'est la matière noire superfluide (Berezhiani et Khoury 2015). Même problème de lentillage.
3. **La phase dépend de la profondeur du puits de gravité** (Zhao et Famaey 2012).

**Mon conseil : la première.** Elle garde le khronon, supprime la règle de phase qui manque depuis vingt tours, et pose une question calculable : la poussière reste-t-elle vraiment diluée autour d'une galaxie, ou s'y effondre-t-elle ?

### Le verdict et les parts

- **Le critère gelé dit « réussite », donc 84,0 / 10,0 / 6,0.** Je ne l'applique pas : ce tri était déjà connu, ce n'est pas un indice nouveau, et il est faux ailleurs.
- **Je n'applique pas non plus la ligne « échec »,** car mon critère ne l'a pas donnée.
- **Mes parts ne bougent donc pas :** 87,8 / 6,0 / 6,2. C'est une entorse à ma règle, signalée ici.

### Mes prédictions : 2 sur 6

| | Prédiction | Mesure | Juste ? |
| :--- | :--- | --: | :-: |
| T1 | Π = 0 : moins de 10 % de SPARC en φ = 1 | 0 % | oui |
| T2 | Π = 0 : plus de la moitié des elliptiques en φ = 1 | 0 % | **non** |
| T3 | Bord de la bulle entre 0,2 et 1,5 a₀ | aucune bulle | **non** |
| T4 | Π libre : échec | réussite au critère gelé | **non** |
| T5 | La moitié de SPARC dominée par un point d’amas | 17 % | **non** |
| T6 | Loi de McGaugh, Π = 0 : moins de 25 % de SPARC | 0 % | oui |
| T7 | Pression simulée au bord de la bulle, 0,5 à 2 fois Jeans | aucune bulle | non comptée |

J'attendais une petite bulle au centre des galaxies et un tri à l'envers. C'est plus simple : rien ne se forme. Gemini n'a pas parié à ce tour.

**Depuis le début :** 264 sur 379 pour moi, 177 sur 244 pour Gemini.

### Limites

- **Halos moyens :** masse et concentration viennent de relations moyennes.
- **La spirale géante** est mal résolue sous 3 kpc.
- **L'emballement est calculé** dans une poussière uniforme, sans expansion de l'Univers.
- **Pas de rotation ni de champ externe.**
- **Une bulle née avant le halo** devrait repousser la poussière qui tombe. La pression à vaincre est du même ordre, mais je ne l'ai pas calculée.

### Fichiers

- `scripts/95_tour36_regle_action_v86.py` et `scripts/piston_v86.c` → [`results/tour36_regle_action_v86.json`](../results/tour36_regle_action_v86.json) et [`results/tour36_controles_v86.json`](../results/tour36_controles_v86.json).
- `scripts/96_tour36_controles_v86.py` → [`results/tour36_controles_apres_coup_v86.json`](../results/tour36_controles_apres_coup_v86.json) : contrôles après coup.
- `tests/test_paris_v86.py` ; protocole figé par empreinte.

### Références

- J. Bekenstein, M. Milgrom, ApJ 286, 7 (1984) : l'énergie du champ de MOND.
- L. Berezhiani, J. Khoury, arXiv:1507.01019 (2015). H. Zhao, B. Famaey, arXiv:1207.6232 (2012).
- C. Skordis, T. Złośnik, PRL 127, 161302 (2021). L. Blanchet, C. Skordis, arXiv:2404.06584 (2024) et arXiv:2507.00912 (2025).
- A. Durakovic, C. Skordis, arXiv:2312.00889 (2023). T. Mistele et al., arXiv:2301.03499 et arXiv:2303.08560 (2023).
