# Note V42 — L'action du Selle 1 : forme explicite, dictionnaire khronométrique et stabilité

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Date :** 18 décembre 2026
**Statut :** travail exploratoire, calculs assistés par IA, non relu par des pairs.
**Reproductibilité :** tous les chiffres viennent de `scripts/13_action_selle1_v42.py` (environ 50 s), qui écrit `results/action_selle1_v42.json`. Tests : `tests/test_action_selle1_v42.py`. Un chiffre sans source est marqué « non recalculé ».

---

## Résumé

1. **L'équation filtrée du dépôt dérive d'une action explicite.** Le terme de polarisation φ L_pol[a_μ] de la synthèse V38.3 n'était pas écrit. Il s'écrit en forme fermée, et son équation d'Euler-Lagrange est exactement l'équation doublement filtrée résolue par `scripts/07_audit_v38.py`. Le filtre appliqué deux fois est la signature de cette origine variationnelle : avec un seul filtre, il n'y a pas d'action.
2. **Le dictionnaire avec la théorie khronométrique est tensoriel.** Le coefficient α de Blas, Pujolàs et Sibiryakov (BPS) n'est pas φ(μ⁻¹ − 1)K_ξ² (Résultat 279, note V36.1). Il vaut 2φ(1 − μ)K_ξ² perpendiculairement au champ et 2φ(1 − (xμ)′)K_ξ² parallèlement. La vitesse du khronon c_s = 0,0724 c utilisée dans le dépôt ne suit pas de la formule de BPS.
3. **Résultat négatif principal.** Dans ce cadre, μ₂D est instable dès que l'accélération filtrée dépasse (2 + √3) a₀, soit 2,87 × 10⁻¹⁰ m/s². Le critère, (xμ)′ ≤ 1, est celui de Flanagan (2023). Le filtre ne change pas le signe. 17 % des points SPARC (38 galaxies sur 145) sont dans ce régime.
4. **Issue.** Le filtre lève l'obstruction de Flanagan, car le Système solaire ne voit jamais la queue de la loi. Une loi stable de type McGaugh fait jeu égal sur SPARC (Δ(−2 ln L) = +0,16 face à McGaugh) et laisse les bornes locales presque inchangées. Rendue stable, μ₂D perd 5,5 unités (+9,69 au lieu de +4,21).
5. **Prudence.** Ce choix est fait sur les données SPARC elles-mêmes : ce n'est pas un test. Seul un test indépendant (protocole V41, avec un amendement B écrit avant les données) peut trancher.

---

## 1. Point de départ

- La synthèse V38.3 écrit l'action S = ∫√−g {(M_Pl²/2)[R − 2Λ − c₂θ̃²] + L₀(φ, Φ₀) + φ L_pol[a_μ] + L_mat}, sans donner L_pol.
- `scripts/07_audit_v38.py` résout, pour le Système solaire et les binaires larges, l'équation ∇²ψ = 4πGρ + ∇·O_ξ[(μ − 1)A], avec A = O_ξ g et O_ξ = (1 − ξ²Δ)⁻¹.
- La note V36.1 (Résultat 279) relie la VCG à la gravité de Hořava-Lifshitz par α_HL(k) = φ(μ₂D⁻¹ − 1)K_ξ(k)², avec K_ξ(k) = (1 + k²ξ²)⁻¹. La synthèse (§7) range ce résultat parmi ceux qui n'ont pas été revérifiés.

## 2. L'action du Selle 1 (Résultat V42-1)

À la limite newtonienne, avec x = |O_ξ∇Φ|/a₀ :

```math
\mathcal L=-\frac{1}{8\pi G}\Big[\,|\nabla\Phi|^2-a_0^2\,H\!\left(\frac{|O_\xi\nabla\Phi|^2}{a_0^2}\right)\Big]-\rho\,\Phi,
\qquad H(z)=\int_0^z\big[1-\mu_{2D}(\sqrt{z'})\big]\,dz'
```

La primitive est fermée. Avec s = √(2x) :

H = 30 − e^(−s) (s⁴ + 5s³ + 15s² + 30s + 30) = 30 P(5, s) + (s⁴/4) e^(−s),

où P est la fonction gamma incomplète régularisée. Vérifications (script, section A) :

- H′(z) = 1 − μ₂D ; écart à une intégration numérique de 6 × 10⁻¹⁵ ;
- H ≈ z − (2/3) z^(3/2) en régime profond, et H → 30 en régime newtonien ;
- l'équation reste elliptique partout : 0 < μ < 1 et d(xμ)/dx > 0.

**Équation d'Euler-Lagrange.** La variation donne ∇²Φ = 4πGρ + ∇·O_ξ[(1 − μ₂D) O_ξ∇Φ]. C'est l'équation de `07_audit_v38.py` (avec A = −O_ξ∇Φ). Le contrôle numérique (grille spectrale 48 × 48, accélérations filtrées de 0,03 à 3 a₀) donne :

| Contrôle | Filtre double (07) | Filtre simple |
| :--- | --: | --: |
| Dérivée directionnelle de l'action contre l'équation | 4 × 10⁻¹⁰ | — |
| Asymétrie du jacobien | 2 × 10⁻¹¹ | 2,4 × 10⁻² |

Un jacobien non symétrique n'est la hessienne d'aucune action : la double application du filtre n'est pas un choix technique.

**Forme covariante.** Avec a_μ = u^ν∇_ν u_μ, l'accélération du feuilletage du khronon :

φ L_pol = φ (M_Pl²/2) (2a₀²/c⁴) H(c⁴ |O_ξ a|² / a₀²).

Le filtre agit dans les feuilles τ = constante ; il est bien défini parce que le feuilletage est privilégié. On peut le rendre local avec deux champs vectoriels spatiaux sans dérivée temporelle, comme au Résultat 255 (note V30.1, non recalculé ici). Ces champs sont des contraintes : ils n'ajoutent aucun mode propagatif à l'ordre linéaire. L'absence de fantôme à l'ordre non linéaire n'est pas démontrée.

**Statut.** C'est une **réalisation**, pas une dérivation : H est choisie pour redonner μ₂D. La loi reste empirique ; ce qui change, c'est que son action est maintenant écrite et testée.

**Saturation.** H → 30 : la densité d'énergie du terme est bornée par 30 a₀²/(8πG) = 1,06 × 10⁻¹⁰ J/m³, soit 0,20 fois ρ_Λc². C'est la même coïncidence que a₀ ≈ cH_Λ/(2π), rien de plus. Comme chez Blanchet et Skordis (2024), le terme tend vers une constante à haute accélération (« relativité générale plus Λ »).

## 3. Dictionnaire khronométrique (correction du Résultat 279)

La théorie khronométrique de BPS (2011) s'écrit (M_Pl²/2)∫N√γ [K_ijK^ij − λK² + ⁽³⁾R + α a_ia^i]. Elle donne G_N = G/(1 − α/2), un mode scalaire ω² = (λ − 1)(2 − α)/((3λ − 1)α) k² et la condition de stabilité 0 < α < 2. Ici λ − 1 = c₂ et β = 0.

En développant L_pol au second ordre autour d'une accélération filtrée x̄ de direction n̂ :

α_ij(k) = φ K_ξ(k)² [α_⊥ (δ_ij − n_i n_j) + α_∥ n_i n_j], avec α_⊥ = 2(1 − μ) et α_∥ = 2(1 − (xμ)′).

Au voisinage solaire (x_e = g_MW/a₀ = 2,49) :

| Grandeur | Dictionnaire exact (V42) | Résultat 279 (V36.1) |
| :--- | --: | --: |
| α perpendiculaire / parallèle | 0,694 / 0,159 | 0,531 (isotrope) |
| G_eff/G perpendiculaire / parallèle | 1,531 (= 1/μ) / 1,087 (= 1/(xμ)′) | 1,362 |

La hessienne de H, calculée numériquement, redonne 0,159 et 0,694. Le dictionnaire du Résultat 279 ne redonne pas la limite statique de la VCG.

**Vitesse du khronon** (BPS, c₂ = 2 × 10⁻³, échelles plus grandes que ξ) : 0,043 c perpendiculairement au champ, 0,107 c parallèlement. La valeur 0,0724 c du dépôt (R304, R306, registre V30.2) vaut √(2c₂/c₄), avec c₄ = 2(1 − μ₂D) calculé pour a₀ = 0,875 × 10⁻¹⁰, valeur retirée (c₄ = 0,763). Cette formule n'est pas celle de BPS, qui donne 0,040 c avec le même c₄. Les lignes R304 (énergie cinétique à 0,0724 c) et R306 (trou noir) sont donc à refaire ; elles ne sont pas recalculées ici. Près d'un trou noir, le filtre rend de toute façon α très petit, et c_s grand.

## 4. Stabilité : le critère et le verdict sur μ₂D (Résultat V42-2)

**Critère.** Le mode scalaire est stable si 0 < α < 2 dans toutes les directions, donc si 0 < μ < 1 et 0 < (xμ)′ < 1. Les deux bornes inférieures sont l'ellipticité AQUAL. La borne nouvelle est **(xμ)′ ≤ 1**, soit dg/dg_N ≥ 1 : dans aucune direction la réponse linéaire ne doit être plus faible que celle de Newton. Si elle l'est, α_∥ < 0 et ω² < 0 : c'est une instabilité de gradient.

**Antécédent.** C'est la condition (54) de Flanagan (2023), f′ ≤ a f″ ≤ 0, réécrite avec μ. Flanagan remarque qu'elle ne peut pas tenir à toutes les accélérations si la théorie redonne la relativité générale à haute accélération. Ce qui suit est propre à la VCG.

**Verdict sur μ₂D.** (xμ)′ = 1 − (1 + s − s²/2) e^(−s) dépasse 1 dès que s > 1 + √3, soit **x > 2 + √3 ≈ 3,73** (g > 2,87 × 10⁻¹⁰ m/s² avec a₀ = 0,77 × 10⁻¹⁰).

- L'écart maximal vaut exactement 3e⁻⁴ ≈ 0,055, en x = 8. Là, α_∥ = −0,110 et α_⊥ = 0,183 : les modes situés à moins de 37,8° de la direction du champ sont instables.
- Le filtre multiplie α par K_ξ² > 0 : il ne change pas le signe. Le taux de croissance n'a pas de borne aux petites échelles (∝ k³ si θ n'est pas filtré, ∝ k s'il l'est, comme en V30.1) : le problème de Cauchy est mal posé.
- Temps de croissance en x = 8, Branche A, c₂ = 2 × 10⁻³ : 480 ans (k = 1/ξ) et 1 an (k = 10/ξ) si θ n'est pas filtré ; 960 et 97 ans s'il l'est. Pour c₂ entre 2,5 × 10⁻⁴ et 0,074 (couloir permis par la BBN, §6), on reste entre 0,2 an et 2 700 ans : très en dessous des temps galactiques.

**Où.** 458 points SPARC sur 2 696 (17 %), dans 38 galaxies sur 145, ont une accélération observée au-dessus du seuil (approximation : champ observé pris pour champ filtré). Le voisinage solaire (x_e = 2,49) est stable. Pour une vitesse circulaire de 220 km/s (hypothèse), la Voie lactée passe le seuil à l'intérieur de 5,5 kpc.

**D'autres lois.** La fonction de McGaugh viole le critère pour g_bar > 2,54 g†, la fonction « standard » pour x > 0,786. La fonction « simple » x/(1 + x) ne le viole jamais.

## 5. Ce que change le filtre : une issue (Résultat V42-3)

**L'obstruction de Flanagan.** Le critère impose que x(1 − μ) ne décroisse jamais, donc 1 − μ ≥ C/x. Alors H croît sans borne. Sans filtre, il reste dans le Système solaire une accélération anormale d'ordre C a₀, exclue par les éphémérides (constat qualitatif, non recalculé ici).

**Avec le filtre de la VCG,** le Système solaire ne voit que le champ filtré : le champ galactique (x_e ≈ 1,8 à 2,5 selon la loi), plus le champ solaire filtré, qui ajoute au plus GM☉/(2ξ²). Pour μ₂D, cela donne au plus x̄ = 3,05 à ξ = 8,3 kau et 2,49 sur la Branche A : sous le seuil. (Il serait franchi pour ξ < 5,6 kau, valeur déjà exclue par Saturne.) La queue de la loi à grand x n'est jamais sondée. Une loi stable redevient donc admissible.

**Coût sur SPARC** (même vraisemblance que 06 et 07 : 145 galaxies, 2 696 points, nuisances marginalisées) :

| Loi | a₀ (10⁻¹⁰ m/s²) | Δ(−2 ln L) face à McGaugh | Stable ? |
| :--- | --: | --: | :-: |
| McGaugh | 1,062 | 0 | non (au-delà de 2,54 g†) |
| μ₂D | 0,7675 | +4,21 | non (au-delà de 3,73 a₀) |
| μ₂D stabilisée : x(1 − μ) = 0,9065 au-delà du seuil | 0,782 | +9,69 | limite |
| McGaugh stabilisée : g = g_bar + 0,648 a₀ au-delà du seuil | 1,073 | −0,60 | limite |
| McGaugh stabilisée stricte (pente résiduelle ε = 0,01) | 1,071 | +0,16 | oui |
| Famille lisse stable μ_n (meilleur n = 2,82) | 1,102 | +10,79 | oui |
| Simple x/(1 + x) | 1,100 | +14,03 | oui |

Les « limites » ont α_∥ = 0 au-delà du seuil (khronon instantané dans cette direction) : stabilité marginale. La version stricte ajoute une pente ε choisie dans cette note, pas ajustée.

Lecture : les données ne réclament pas le dépassement de la réponse newtonienne. Une transition de type McGaugh rendue stable ne coûte rien. μ₂D rendue stable coûte 5,5 unités de plus qu'aujourd'hui.

**Système solaire** (solveur de `07_audit_v38.py` ; contrôle : μ₂D y redonne 5,20 et 8,31 kau, comme R298) :

| Loi | ξ min. Cassini 2026 (2σ) | ξ min. densité à Saturne | Q₂ à 40 pc |
| :--- | --: | --: | --: |
| μ₂D (a₀ = 0,77) | 5,20 kau | 8,31 kau | 1,34 × 10⁻³⁶ s⁻² |
| McGaugh stabilisée stricte (a₀ = 1,071) | 5,10 kau | 8,24 kau | 1,27 × 10⁻³⁶ s⁻² |

La Branche A passe toujours, avec la même marge.

**Constantes PPN locales.** Aux échelles r ≪ ξ, le coefficient effectif vaut α(x_e) K_ξ(1/r)². Cas le plus défavorable (ξ = 8,3 kau, échelle de Saturne) : α₁ à 1,2 × 10⁻⁷ de sa borne ; α₂ à moins de 4 × 10⁻⁴ de sa borne si θ n'est pas filtré, à 0,13 au plus s'il l'est. Sur la Branche A, tous les rapports restent sous 2 × 10⁻¹³. La limite cuscuton réclamée par la Note 6 devient automatique à petite échelle. (Bornes de pulsars citées par la Note 6, non recalculées.)

**Prudence.** La loi stable est choisie sur SPARC, les données mêmes qui ont servi à ajuster μ₂D : **ce n'est pas un test**. Le protocole V41 est gelé avec μ₂D. Changer de loi demande un amendement B écrit avant toute donnée indépendante, et un nouveau calcul des chiffres V38.3 qui dépendent de a₀ (rayons de quench, bilan de la poussière, binaires larges).

## 6. Conséquences annexes (chiffrées)

- **BBN.** Avec α local nul (filtre), G_cosmo/G_N = 1/(1 + 3c₂/2). D'où c₂ ≤ 0,035 (5 %), 0,074 (10 %) ou 0,100 (13 %). Au seuil de 10 %, le couloir [2,5 × 10⁻⁴ ; 0,38] du dépôt se réduit à [2,5 × 10⁻⁴ ; 0,074] (coin α = 0 de la Note 5).
- **Tcherenkov.** Si θ n'est pas filtré, le khronon devient plus rapide que la lumière pour kξ > 4,2 : seuls les modes de longueur d'onde supérieure à 60 pc (Branche A) peuvent être émis, et ils emportent une énergie négligeable (ordre de grandeur, non recalculé finement). Si θ est filtré (choix de la note V30.1), le khronon reste à 0,054 c à toutes les échelles ; la protection repose alors sur le seul facteur de forme, non recalculé ici.
- **Régime profond.** c_s ≈ c √(c₂x/2). Le khronon n'est plus lent que 200 km/s que pour g < 3,5 × 10⁻¹⁴ m/s² (c₂ = 2 × 10⁻³) ou 2,9 × 10⁻¹³ m/s² (c₂ = 2,5 × 10⁻⁴). C'est au-delà des courbes de rotation, mais dans le domaine du lentillage faible : à examiner, d'autant que Flanagan (2023) trouve des corrections d'ordre unité pour les systèmes non stationnaires.
- **Fond cosmologique.** Sur un fond homogène, x̄ = 0, donc α = 2 et G_eff est infini pour les perturbations. La phase polarisée ne peut pas exister sur ce fond : la phase cosmique doit être φ = 0. C'est une justification structurelle du Selle 0, cohérente avec l'architecture V38.3.

## 7. Ce qui reste ouvert

1. **Le choix de la loi du Selle 1** revient à l'auteur. Options : (a) une loi stable de type McGaugh, qui fait jeu égal sur SPARC et garde les bornes locales (conseillée comme loi de travail, en attendant un test indépendant) ; (b) μ₂D stabilisée, qui coûte 5,5 unités ; (c) sauver μ₂D par la dynamique de φ, dont le couplage pourrait ajouter une contribution positive à α_∥ (non chiffré ; lié au chantier n° 1, la bascule).
2. **Le filtrage de θ** (note V30.1). S'il est filtré, λ tend aussi vers 0 aux petites échelles : le couplage fort y est à étudier.
3. **La stabilité non linéaire** et la positivité de l'énergie ne sont pas établies.
4. **Position dans la littérature.** Le Selle 1 est une théorie khronométrique de MOND au sens de Blanchet et Marsat (2011), avec un filtre spatial et un paramètre de phase. Blanchet et Skordis (2024) obtiennent déjà MOND et une cosmologie compatible avec un seul khronon et un terme K(Q). L'apport propre de la VCG se réduit donc au filtre ξ (qui rend la relativité générale locale sans exiger H borné), aux deux phases et au champ de poussière séparé Φ₀.
5. **Les valeurs à c_s = 0,0724 c** (R304, R306) sont à refaire.

## Références

- L. Blanchet, S. Marsat, *Modified gravity approach based on a preferred time foliation*, Phys. Rev. D 84, 044056 (2011), arXiv:1107.5264.
- D. Blas, O. Pujolàs, S. Sibiryakov, *Models of non-relativistic quantum gravity: the good, the bad and the healthy*, JHEP 04 (2011) 018, arXiv:1007.3503.
- M. Bonetti, E. Barausse, *Post-Newtonian constraints on Lorentz-violating gravity theories with a MOND phenomenology*, Phys. Rev. D 91, 084053 (2015), arXiv:1502.05554.
- É. É. Flanagan, *Khronometric theories of modified Newtonian dynamics*, arXiv:2302.14846 (2023).
- L. Blanchet, C. Skordis, *Relativistic Khronon theory in agreement with modified Newtonian dynamics and large-scale cosmology*, arXiv:2404.06584 (2024).
- C. Skordis, T. Złośnik, *New relativistic theory for modified Newtonian dynamics*, Phys. Rev. Lett. 127, 161302 (2021).
