# Vide à Cohérence Gravitationnelle (VCG) — Synthèse Scientifique Consolidée V11.1

> **Archive V11.1 (14 décembre 2026).** La version actuelle est la V38.3 : voir la [synthèse V38.3](SYNTHESE_V38.3_FR.md).

**Auteur :** Valentin Richaud (`contact@alphabette.fr`)  
**Date :** 14 décembre 2026  
**Statut :** Document exploratoire consolidé (V1.0 → V11.1), non évalué par des pairs. Calculs analytiques et numériques assistés par IA (Claude et Gemini) ; tous les points nécessitant une vérification indépendante ou une simulation complète sont explicitement signalés.

---

## 1. En bref

Le programme **VCG** cherche à dériver la phénoménologie galactique de Milgrom (relation d'accélération radiale RAR, $a_0 \approx 1{,}20 \times 10^{-10}\text{ m/s}^2$) à partir d'un milieu quantique remplissant le vide, tout en testant rigoureusement sa compatibilité avec le Système solaire, la relativité générale, l'énergie noire et la cosmologie.

- **Ce qui tient :** la VCG fournit une architecture relativiste cohérente, techniquement naturelle et falsifiable pour **les galaxies, le Système solaire, le champ fort et l'ordre de grandeur de l'énergie noire ($w = -1$)**.
- **Ce qui bloque :** la **croissance des structures cosmiques sur les échelles de $10$ à $50\text{ Mpc}$ ($\sigma_8$ et $f\sigma_8$)** est surproduite d'un facteur $\sim 1{,}5$–$2{,}2\times$ (baryons DBI) à $\sim 5$–$12\times$ ($\nu$HDM $11\text{ eV}$), même en incluant la dynamique complète du khronon sur FLRW. Ce verrou est commun à toutes les cosmologies de type MOND.
- **Ce qui a été corrigé :** toutes les sur-interprétations des versions antérieures ont été purgées (voir `docs/REGISTRE_CORRECTIONS_V1_V11.1.md`).

---

## 2. Socle constructif : verrous thermodynamiques, branche haute 1D et SPARC

Dans la formulation AQUAL ($Y = |\nabla\Phi|^2/a_0^2$, $\mu(\sqrt{Y}) = F'(Y)$), l'amplification MOND exige la convexité ($F''(Y) \ge 0$), l'asymptote profonde $F \approx \frac{2}{3}Y^{3/2}$ et le retour rapide à Newton dans le Système solaire.

1. **Verrous à l'équilibre (A à D) :**
   - *Verrou A :* pour tout hamiltonien affine $H(Y) = V + Y W$ à l'équilibre thermique ($T > 0$), l'identité de Duhamel impose $F''(Y) = -\mathrm{Var}(W)/T \le 0$ (écrantage gravitationnel, jamais d'amplification MOND).
   - *Verrou A' :* un couplage dipolaire linéaire échoue par parité ($\mu \propto g^2$) et viole Cassini d'un facteur $\sim 2 \times 10^4$ *(calcul Gemini non recoupé)*.
   - *Verrou B :* un superfluide $P(X)$ a $c_s^2 < 0$ sur la branche MOND.
   - *Verrous C–D :* tout mode de phase sans gap en régime newtonien laisse une force résiduelle exclue par les éphémérides planétaires.
2. **Théorème de la branche haute 1D :** la plus haute valeur propre $\lambda_{\max}(Y) = \max_\psi \langle\psi|V+YW|\psi\rangle$ est convexe par construction. Pour des modes à deux niveaux à croisements évités (Landau–Zener) de seuils $\Delta$ répartis selon $\rho(\Delta) \ge 0$, la normalisation $(8\pi G/a_0^2)w\int \rho\,d\Delta = 1$ identifie $\mu(\sqrt{Y}) = \int_0^{w S(Y)} \rho(\Delta)\,d\Delta$ à la fonction de répartition spectrale. La loi de Tully-Fisher ($v^4 = G M a_0$) impose la singularité de van Hove 1D $\rho(\Delta) \propto \Delta^{-1/2}$.
3. **Test sur 2 696 mesures SPARC (145 galaxies, `scripts/06_sparc_fit.py`) :** après marginalisation galaxie par galaxie sur les rapports $M/L$ (a priori $0{,}1\text{ dex}$), distances et inclinaisons (incertitudes SPARC), la dispersion résiduelle tombe de $0{,}13$ à **$0{,}057\text{ dex}$** (dispersion intrinsèque $0{,}036\text{ dex}$). L'ensemble de chaînes 1D ($k\approx 3{,}3$, $p\approx 4{,}2$) fait **jeu égal avec McGaugh** : $\Delta\mathrm{AIC} = +2{,}8$ (entre $-4{,}9$ et $+5{,}2$ selon les hypothèses), tandis que le BIC préfère McGaugh ($+14{,}6$ pour l'ensemble). La bande 1D unique est très fortement rejetée ($\Delta\mathrm{AIC} = +1\,366$) et la fonction « simple » est défavorisée ($\Delta\mathrm{AIC} = +14$).

---

## 3. Forme S khronométrique régularisée, Système solaire et stabilité quantique

Toute version locale ($\xi = 0$) est exclue à $> 20\sigma$ par le quadrupôle solaire $Q_2$ (DE440). Par rigidité *(analyse Gemini)*, le lissage sur une longueur de cohérence $\xi$ doit prendre la forme d'une contrainte elliptique khronométrique $(1 - \xi^2 D_\perp^2)\chi = \ln N$ sur les tranches orthogonales à l'éther $u_\mu = -c Q^{-1}\nabla_\mu\tau$ :

$$S_{\rm VCG} = \frac{M_{\rm Pl}^2}{2}\int d^4x\,\sqrt{-g}\,\Big[R - c_2\,\theta^2 + \alpha_{\rm nu}\,a_\mu a^\mu + c_{14}^{\rm VCG}(Y_{\rm liss\acute{e}})\,(K_\xi * a_\mu)^2\Big]$$

- **Fenêtre de cohérence $\xi$ :** l'anomalie radiale à Saturne ($\delta g_r < 4{,}4 \times 10^{-15}\text{ m/s}^2$, Pitjev & Pitjeva 2013) impose $\xi \ge 8\,200\text{ UA}$ en AQUAL ($9\,200\text{ UA}$ en QUMOND) ; les disques épais SPARC bornent $\xi \le 90\text{ pc}$ à $2\sigma$.
- **Relation croisée (Branche A) :** sans paramètre libre (QUMOND), les binaires larges Gaia transitent à $s_{1/2} \approx 2{,}7\,\xi \ge 25\,000\text{ UA}$ **indépendamment de la masse**, reliées à $\delta g_{\rm Saturne} \simeq Q_2 \times 21\text{ UA}$ et $Q_2 \simeq 5{,}2 \times 10^{-27}\text{ s}^{-2}(15\,800\text{ UA}/s_{1/2})^3$.
- **Régularisation UV ($\alpha_{\rm nu}$) et PPN :** sans terme nu, le lissage abaisse le couplage fort vers $\sim 1\text{ km}$. Avec $\alpha_{\rm nu} \in [10^{-10},\ 3 \times 10^{-9}]$, $|\alpha_2| \approx \alpha_{\rm nu}/2 \le 1{,}5 \times 10^{-9}$ (borne des pulsars : $1{,}6 \times 10^{-9}$), l'échelle d'énergie de couplage fort recule à $E_{\rm sc} = M_{\rm Pl}(\alpha_{\rm nu} c_2)^{1/4} \sim 2\text{--}4 \times 10^{15}\text{ GeV}$ et l'impulsion spatiale à $p_{\rm sc} = M_{\rm Pl}\alpha_{\rm nu}^{3/4} c_2^{-1/4} \sim 1{,}6\text{--}2{,}8 \times 10^{12}\text{ GeV}$.
- **Vitesse exacte du khronon (Correction #6 résolue) :** avec $c_1 + c_3 = 0$ et $c_{14}^{\rm eff}(k, Y) = \alpha_{\rm nu} + (1 + k^2\xi^2)^{-2}\,2(1 - \mu_0)$, la formule exacte de Blas et al. (2011) donne :
  $$c_s^2(k, Y) = \frac{c_2\,(2 - c_{14}^{\rm eff})}{c_{14}^{\rm eff}\,(2 + 3 c_2)}$$
  Dans l'UV ($k\xi \gg 1$), $c_s \approx \sqrt{c_2/\alpha_{\rm nu}}\,c \sim 770\text{--}2\,300\,c$ (zéro Cherenkov gravitationnel sous $\lambda \sim 7\,000\text{--}12\,000\text{ UA}$ pour $\xi = 8\,200\text{ UA}$). Aux échelles cosmologiques ($k\xi \ll 1$), $c_s \approx \sqrt{c_2\mu / [2(1-\mu)]}\,c \sim 0{,}004\text{--}0{,}012\,c$ (**régime subluminique**).
- **Stabilité quantique et laboratoire (Résultat 73) :** le *running* logarithmique à 1 boucle de $c_{14}(0) = 2$ est protégé par naturalité de 't Hooft ($\delta c_{14} \approx 0{,}69\,c_2 \le 3{,}6 \times 10^{-3} < 1{,}5 \times 10^{-2}$). À $l_0 = 88{,}1\,\mu\text{m}$, la déviation Eöt-Wash est supprimée par $(l_0/\xi)^4 = 2{,}7 \times 10^{-77}$ et Casimir EM n'est pas affecté. Lors d'une fusion d'étoiles à neutrons (GW170817), le quadrupôle lissé est supprimé par $(r_{\rm orb}/\xi)^2 = 6 \times 10^{-22}$, protégeant totalement la branche haute.

---

## 4. Énergie noire ($w = -1$) et statut exact de DESI DR2

Sous l'hypothèse que le niveau bas des modes définit le zéro d'énergie ($\lambda_{\max}(\infty) = 0$), chaque mode sur sa branche haute stocke son seuil $\Delta$ :

$$\varepsilon_{\rm vac} = \frac{a_0^2}{8\pi G}\,M_1, \qquad M_1 = \int_0^\infty 2x\,[1 - \mu(x)]\,dx, \qquad \Omega_{\rm VCG} = \frac{a_0^2}{3 c^2 H_0^2}\,M_1 \approx 0{,}01119\,M_1$$

- Atteindre $\Omega_\Lambda = 0{,}685$ pour $a_0 = 1{,}20 \times 10^{-10}\text{ m/s}^2$ exige exactement **$M_1 = 61{,}19$**. Un spectre lisse ajusté sur SPARC donne $\Omega_{\rm VCG} \approx 0{,}12$–$0{,}28$ ; une sous-bande UV ($\sim 0{,}06$–$0{,}2\%$ des modes vers $250\,a_0$) atteint $0{,}685$ sans dégrader SPARC. Seul l'ordre de grandeur de $\Lambda$ émerge naturellement.
- **Test RC100 ($z \approx 1$–$2$, Nestor Shachar et al. 2023) :** la baisse de la fraction sombre apparente ($0{,}38 \pm 0{,}23$ à $z\approx 1$, $0{,}27 \pm 0{,}18$ à $z\approx 2$) favorise $a_0$ constant ($w=-1$) par rapport à une dilution particulaire ($a_0 \propto (1+z)^{3/2}$) à seulement **$\sim 1{,}2$–$1{,}4\sigma$** (indice modeste, pas une preuve).
- **DESI DR2 (Wen, Hergt, Afshordi & Scott 2026) :** un déficit $G_{\rm cosmo}/G_N = 0{,}9920 \pm 0{,}0025$ ($3{,}3\sigma$) à $w = -1$ strict ajuste CMB + DESI DR2 aussi bien que $w_0 w_a$CDM. La VCG prédit bien $G_{\rm cosmo}/G_N = 1 - \frac{3}{2} c_2 < 1$, mais étant dans la branche $c_s < 1$ aux grandes échelles, la transposition en valeur de $c_2$ exige un calcul de Boltzmann dédié.

---

## 5. Le verrou cosmologique : croissance des structures et catalogue de 23 obstructions

Voir `docs/CATALOGUE_OBSTRUCTIONS_23.md` pour le tableau complet. Les résultats structurels clés sont :

1. **Poussière de khronon DBI (Résultats 57 & 58) :** le fluide DBI passe le CMB (poussière froide tôt) et KiDS (chaud tard pour $\mu^{-1} \ge 37\text{ Mpc}$), mais son équation d'état $P \propto \rho^2$ donne une surdensité linéaire $\rho/\bar{\rho} = 1 + |\Delta\Phi|/c_s^2$, créant un écart **$\times 565$** entre amas ($\delta \sim 700$ requis) et galaxies KiDS ($\delta \le 0{,}09$). Relâcher $\lambda_D$ fait effondrer toutes les galaxies dès $z = 1$.
2. **Neutrinos stériles de $11\text{ eV}$ ($\nu$HDM) :** contrairement à l'estimation Pauli à saturation (trop sévère), les simulations hydrodynamiques (Wittenburg et al. 2023) montrent qu'ils ne s'accumulent presque pas dans les galaxies SPARC, tout en expliquant le CMB, les amas et l'Amas du Boulet. Ils échouent toutefois massivement sur la **croissance des structures** (Russell et al. 2026 et `scripts/03_growth_and_dynamical_khronon.py`).
3. **Verrou dynamique de croissance (Résultats 61 & 77) :**
   - Même en retardant la transition DBI jusqu'à $z_t = 3$, les baryons surproduisent $\sigma_8$ d'un facteur $\times 1{,}44$ à $\times 1{,}75$.
   - Réduire $a_0(z) = a_{0,0}(H_0/H)^\gamma$ échoue simultanément sur $f\sigma_8(0) = 0{,}76\text{--}0{,}88$ (vs $0{,}42 \pm 0{,}03$), Lyman-$\alpha$ et $w < -1$ fantôme.
   - L'intégration dynamique exacte du khronon sur FLRW montre que la chute libre coupe bien MOND aux échelles Gpc ($k \lesssim 0{,}01\,h/\text{Mpc}$), mais laisse MOND actif sur la bande $\sigma_8$ ($k = 0{,}07\text{--}0{,}25\,h/\text{Mpc}$) : exiger la chute libre sur $\sigma_8$ ($c_2 \le 5 \times 10^{-5}$) contredit d'un facteur $\times 10$–$20$ la préservation subsonique de MOND dans les galaxies mobiles ($c_2 \ge 5 \times 10^{-4}$).

---

## 6. Discriminants expérimentaux (2026–2030)

1. **Euclid $\times$ eROSITA ($R = 50\text{--}1\,000\text{ kpc}$) :** autour de spirales isolées de type Voie lactée ($M_{\rm disk} = 6{,}5 \times 10^{10}\,M_\odot$, $M_{200} = 1{,}2 \times 10^{12}\,M_\odot$, dispersion SHMR $0{,}25\text{ dex}$), $\Lambda$CDM chute de $188$ à $142\text{ km/s}$ ($500\text{ kpc}$) puis $120\text{ km/s}$ ($1\text{ Mpc}$, déficit $\Delta\Sigma$ d'un facteur $\times 2{,}24$), alors que la VCG prédit un plateau plat remontant légèrement ($+7$ à $+11\%$) en corrélation avec la masse de gaz chaud CGM mesurée par eROSITA.
2. **Lentillage quadrupolaire directionnel (Euclid / Rubin) :** le cône de Mach du khronon produit une anisotropie $\kappa_\parallel / \kappa_\perp = A^{3/2}$ de **signe opposé** ($e_2 < 0$, halo aplati perpendiculairement à $\vec{v}_{\rm pec}$) à celle de l'EFE MOND standard ($e_2 > 0$, allongé selon $\vec{g}_{\rm ext}$).
3. **DESI DR3 & Euclid (cosmologie) :** $w = -1$ strict avec $G_{\rm cosmo} < G_N$ (une vraie évolution $w_a \ne 0$ à $G_{\rm cosmo} = G_N$ réfuterait le lien avec la branche haute).
4. **Gaia DR4 & éphémérides :** transition universelle des binaires larges vers $s_{1/2} \approx 2{,}7\text{--}3{,}1\,\xi \ge 25\,000\text{ UA}$ couplée à $Q_2$ et Saturne (testable si $\xi$ reste proche de $8\,200\text{--}15\,000\text{ UA}$).
