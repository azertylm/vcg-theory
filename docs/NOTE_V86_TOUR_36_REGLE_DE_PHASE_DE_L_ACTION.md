# Note V86 — Tour 36 : la règle de phase que l'action contient déjà

[← V85](NOTE_V85_TOUR_35_UNIVERS_SIMULE.md) · [Sommaire](NOTE_V44_PARIS_CHIFFRES.md)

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
