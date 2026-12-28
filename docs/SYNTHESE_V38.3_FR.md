# VCG — Synthèse V38.3

**Auteur :** Valentin Richaud (`contact@alphabette.fr`) · **Date :** 16 décembre 2026

**Statut :** recherche exploratoire, non relue par des pairs, calculs assistés par IA. Ce document remplace la synthèse V11.1 et le manuscrit maître V37.1.

---

## 1. En bref

La VCG (Vide à Cohérence Gravitationnelle, ou Gravité Khronométrique Variable) ajoute à la Relativité générale un champ de temps, le khronon τ. Un paramètre d'ordre φ distingue ses deux phases.

- **Selle 0 (φ = 0)** : une poussière qui joue le rôle de la matière noire froide, dans le cosmos jeune, les amas et les grandes elliptiques.
- **Selle 1 (φ = 1)** : dans les galaxies calmes de masse moyenne, une gravité polarisée qui suit une loi fermée, sans matière noire locale.

Ce qui tient aujourd'hui : la loi fermée décrit les courbes de rotation SPARC presque aussi bien que la relation de McGaugh, et la Branche A (ξ = 40 pc) passe le Système solaire.

Ce qui manque : une description complète de la bascule entre les deux phases. La poussière doit sortir de la galaxie, et un champ à un seul flot ne suffit pas pour elle.

---

## 2. La théorie

```math
S=\int d^4x\,\sqrt{-g}\left\{\frac{M_{\rm Pl}^2}{2}\left[R-2\Lambda-c_2\,\tilde\theta^2\right]+\mathcal L_0(\varphi,\Phi_0)+\varphi\,\mathcal L_{\rm pol}[a_\mu]+\mathcal L_{\rm mat}\right\}
```

- **Pas de terme c₁ ni c₃**, donc des ondes gravitationnelles à la vitesse de la lumière.
- **Loi fermée du Selle 1** : μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)), avec x = g/a₀.
- **Filtre spatial** : O_ξ = (1 − ξ²Δ)⁻¹ lisse l'accélération sur la longueur de cohérence ξ. Il rétablit Newton aux petites échelles.
- **Selle 0** : un champ scalaire complexe, qui redonne la poussière P(X) = M_D⁴ (X − 1)² à grande échelle (Résultat 305) :

```math
\mathcal L_0=(1-\varphi)\left[-g^{\mu\nu}\partial_\mu\Phi_0^*\,\partial_\nu\Phi_0-m^2|\Phi_0|^2-\lambda|\Phi_0|^4\right],\qquad \lambda=\frac{m^4}{4M_D^4}
```

Cette action est **incomplète** : elle ne donne pas la dynamique propre de φ, ni l'expulsion de la poussière.

---

## 3. Paramètres

Toutes les valeurs sont dans [`constants.yaml`](../constants.yaml).

| Paramètre | Valeur | Origine |
| :--- | :--- | :--- |
| a₀ | (0,77 ± 0,02) × 10⁻¹⁰ m/s² | Ajustement sur SPARC |
| c₂ | 2 × 10⁻³, entre 2,5 × 10⁻⁴ et 0,38 | Notes V29–V30, paramètre libre ; borne cosmologique calculée : c₂ < 5,8 × 10⁻³ à 95 % (Note V61, section 23) |
| ξ | 40 pc (Branche A), ou fenêtre 8,3–14 kau | Cassini, Saturne, Palomar 14, Gaia DR4 |
| M_D | 274 eV à 5,8 × 10¹⁵ GeV | Petites structures, modes B |
| m (boson du Selle 0) | indéterminée, plus de 2,3 × 10⁻²⁰ eV | Même coupure que pour M_D |

1 kau = 1 000 unités astronomiques.

---

## 4. Résultats vérifiés

Recalculés par `scripts/07_audit_v38.py`.

| Sujet | Résultat | Portée |
| :--- | :--- | :--- |
| **SPARC** (2 696 points, 145 galaxies) | Dispersion 0,0570 dex, contre 0,0568 pour McGaugh ; Δ(−2 ln L) = +4,2 | Presque jeu égal, pas mieux |
| **Système solaire** | Q₂ ≃ GM☉ x_e μ′(x_e) / (15 ξ³). Cassini 2026 : ξ ≥ 5,2 kau à 2σ. Saturne : ξ ≥ 8,3 kau | L'ancienne Branche B (3,1–4,1 kau) est exclue |
| **Binaires larges** | Branche A : aucun écart à Newton. À ξ = 8,3 kau : +3 % à 10 kau, +10 à +13 % à 20 kau | Test ouvert avec Gaia DR4 |
| **Bascule φ : 0 → 1** | Sortie de la poussière en environ 2 milliards d'années ; travail de 0,33 à 1,3 fois l'énergie de polarisation. **Corrigé (Note V86) :** le gain réel est cinq fois plus petit, et ne paie que 15 à 57 % du travail | La bascule n'a pas l'énergie de se faire |
| **Grand Nuage de Magellan** | Avec la vitesse de recul, rayon de quench de 27 kpc, pour une distance de 50 kpc | La Voie lactée reste en φ = 1 |
| **Horizon de de Sitter** | a₀ vaut 0,89 fois cH_Λ/(2π) | Même ordre de grandeur, sans plus |

Les valeurs de ce tableau supposent un champ galactique local de 1,917 × 10⁻¹⁰ m/s². Gaia EDR3 mesure 2,32 ± 0,16 ([Klioner et al. 2021](https://arxiv.org/abs/2012.02036)). Avec cette valeur, les bornes bougent peu : 5,1 kau pour Cassini, 7,7 kau pour Saturne.

---

## 5. Points ouverts

1. **La bascule.** La charge de la poussière est conservée et sa densité est nulle en φ = 1 : elle doit donc sortir. Il manque l'équation de la paroi. Une trace est attendue : une coquille d'environ 1,3 × 10¹² M☉ vers 285 kpc, à chercher par lentillage faible.
2. **Les fusions de galaxies.** Au quench, la poussière met 1,5 à 2,2 milliards d'années à retomber. Les temps de fusion de la V30.3 sont à refaire.
3. **L'Amas du Boulet.** Il demande une poussière qui se traverse elle-même. Le champ complexe le permet en principe ; aucune simulation ne l'a montré. La définition du temps privilégié là où Φ₀ s'annule reste ouverte.
4. **Le lentillage à grande distance.** La VCG prévoit un déclin de 18 % entre 250 et 800 kpc. Les vitesses tirées de KiDS restent à peu près plates jusqu'à 1 Mpc, et sont sûres jusqu'à 300 kpc ([Mistele et al. 2024](https://arxiv.org/abs/2406.09685)). **Chiffré le 25 décembre 2026 (Note V63, section 27) :** sur les spirales isolées, la tension est de 1,5σ avec un terme à deux halos borné, 2,5σ sans. Ni réfuté, ni soutenu : une courbe plate fait un peu mieux, et le test ne pouvait pas atteindre 3σ. La note d'où vient le chiffre (V29.1) manque ; il ressemble à la chute ordinaire d'un halo ΛCDM. **Abandonné le 27 décembre 2026 (section 55) :** une fois la poussière conservée, aucune des six règles testées ne donne 18 %.
5. **Le choix de ξ.** La fenêtre 8,3–14 kau suit un léger excès vu dans Gaia DR4 (2,3σ, analyse non relue), mais prévoit une dispersion trop forte dans Palomar 14 (+5,4σ, ou +0,5σ dans la variante la plus favorable) et dans NGC 2419 (+3,4σ), recalculées par `scripts/32_tour10_filtre_amas_v44.py`. La Branche A fait l'inverse.
6. **La vitesse des ondes gravitationnelles.** Les corrections quantiques estimées demandent un réglage fin au 10⁻¹².
7. **La croissance des structures.** La V11.1 butait sur σ₈. Ici, la croissance reste celle de la matière noire froide tant que φ = 1 se limite aux galaxies récentes. Aucune simulation cosmologique ne l'a encore vérifié.
8. **Le catalogue V11.1.** Il fermait déjà des mécanismes voisins : la poussière quadratique (n° 1) et la substance sombre à deux phases (n° 8 et 9). La V38.3 rouvre cette voie parce que la poussière sort de la galaxie. Or le n° 9 chiffrait la dispersion d'un halo à 4,5 × 10⁵³ J, avec une chute de S₈ de 25 à 30 %. Le calcul présent donne 1,4 à 5,4 × 10⁵² J pour une sortie jusqu'à 285 kpc, et la V36.3 estime l'effet sur S₈ à −0,015. Cet écart reste à expliquer.

---

## 6. Ce qui réfuterait la théorie

- Un excès confirmé de plus de 10 % dans les binaires larges de moins de 15 kau, si la borne de Saturne tient.
- Des vitesses de lentillage plates à ±3 % jusqu'à 1 Mpc, sur des spirales vraiment isolées (critère des notes V29.1 et V35.1).
- Des galaxies naines de marée, à l'équilibre, sans aucun écart à Newton.
- Une énergie noire variable confirmée à plus de 5σ, pour la version à Λ constante.

---

## 7. Ce qui n'a pas été revérifié

Les démonstrations de stabilité et de causalité (Résultats 252, 255, 279, 280), les notes V12 à V29, les plans de satellites, les réseaux de pulsars, l'aube cosmique et le coût des simulations n'ont pas été recalculés. Les notes V38.1 et V38.3 n'ont pas été versées au dépôt.

**Mise à jour du 18 décembre 2026 ([Note V42](NOTE_V42_ACTION_SELLE1.md)).** Le terme φ L_pol est maintenant écrit en forme fermée ; son équation est celle de `scripts/07_audit_v38.py`. Le Résultat 279 (dictionnaire de Hořava-Lifshitz) et le Résultat 255B (dispersion réelle à tout k) sont corrigés : dans un plongement khronométrique, μ₂D est instable au-delà de (2 + √3) a₀. La vitesse c_s = 0,0724 c n'est pas celle du mode scalaire de Blas, Pujolàs et Sibiryakov.

**Mise à jour du 19 décembre 2026 ([Note V43](NOTE_V43_MATIERE_ENERGIE_NOIRES.md)).** La VCG ajoute Λ à la main (w = −1) : elle n'explique pas l'énergie noire. Le c₂ canonique (2 × 10⁻³) est en tension avec les bornes cosmologiques publiées, transposées au coin α = β = 0 du khronon (c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³) ; `constants.yaml` n'est pas modifié avant un calcul Boltzmann.

**Mise à jour du 24 décembre 2026 ([Note V61, section 23](NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md)).** Le calcul est fait, avec CLASS modifié et les données de 2026 (Planck PR4, lentillage, DESI DR2). La borne à 95 % est c₂ < 5,8 × 10⁻³ : la tension annoncée par la Note V43 n'est pas confirmée, et 2 × 10⁻³ reste permis. Les données préfèrent même c₂ = (3,6 ± 1,3) × 10⁻³, à 2,8σ. Cette préférence vient de l'écart entre le CMB et DESI, et ne distingue pas la VCG de la gravité de Hořava. Λ reste ajouté à la main.

**Neutrinos libres (tour 12, section 25).** La préférence tombe à 2,2σ, avec un gain en χ² de 3 seulement. Un simple paramètre A_L décrit aussi bien les données Planck + ACT + SPT. Sans supernovas, c₂ et une énergie noire variable sont à égalité ; avec DES-Dovekie, l'énergie noire variable gagne de 7. En revanche, c₂ ≥ 0 libre relâche la borne sur la masse des neutrinos, de 0,069 à 0,175 eV.

**Sans polarisation à grande échelle (tour 13, section 27).** La faible préférence pour c₂ reste dans Planck PR4 (gain en χ² de 2,3), mais disparaît quand ACT et SPT remplacent une partie de Planck (0,6).

**Naines sphéroïdales et frontière de phase (26 décembre 2026, Note V64, sections 28 et 29).** En phase φ = 1, avec le champ externe de la Voie lactée, μ₂D sous-estime Draco, Ursa Minor et Sextans (χ² = 89,8 pour cinq naines, soit 8,6σ) ; Fornax et Sculptor passent. La loi de McGaugh échoue aussi. Mettre ces naines en φ = 0 reste possible, mais **la VCG n'a actuellement aucune règle qui dise d'avance où φ = 1 s'applique** : R_pol est suspendu depuis la V38.4.

**Une règle de phase ? (26 décembre 2026, Note V65, sections 30 et 31).** Quatre règles simples, sans vitesses, ont été calées sur 375 objets puis testées une seule fois sur 34 satellites d'Andromède. Aucune n'est utile. La meilleure (φ = 1 demande du gaz et de l'isolement) classe bien 99 % du jeu de calage, mais met tous les satellites en φ = 0 : elle n'est pas mise à l'épreuve. En φ = 1, μ₂D échoue sur ces satellites (χ²/N = 5,02) ; un halo ΛCDM simple, sans marées, fait mieux mais reste mauvais (4,19).

**La règle R1 sur des naines isolées, et les marées à Andromède (26 décembre 2026, Note V66, sections 32 et 33).** Sur 13 naines isolées, la règle « gaz et isolement → φ = 1 » bat les deux phases pures (+8,9 et +3,6 en ln Z), mais une seule naine, Andromeda XVIII, fait la différence : pas de verdict. μ₂D décrit bien huit des dix naines à gaz, sans réglage ; un halo de matière noire à cœur fait aussi bien. À Andromède, ajouter des marées publiées au halo ΛCDM fait passer χ²/N de 4,19 à 2,07, avec 44 en ln Z d'avance sur φ = 1.

**Matière noire complète contre μ₂D, satellites de la Voie lactée (26 décembre 2026, Note V67, sections 34 et 35).** Un modèle ΛCDM sans réglage (cœurs et marées publiés) bat μ₂D de 38 en ln Z sur onze satellites : χ²/N = 2,09 contre 9,57. Il reste imparfait. Appliqué sans changement aux naines isolées à gaz, il efface l'avance de μ₂D du tour 16 (contrôle après coup). Cela ne réfute pas la VCG, qui peut mettre ces satellites en φ = 0, mais la phase φ = 1 n'y est pas utile.

**Étoiles binaires écartées, Gaia DR4 (26 décembre 2026, Note V68, sections 36 et 37).** Sur 17 289 couples d'une liste publique de DR4, la gravité suit Newton à 2 % près entre 7 et 20 kau. MOND complet est exclu à 14,6σ. La VCG à ξ = 9,5 kau est rejetée à 5,1σ, mais un échantillon DR3 l'accepte et le tri de la liste DR4 n'est pas vérifiable : la fenêtre 8,3–14 kau est défavorisée, pas fermée. La branche à ξ = 40 pc, qui prédit Newton ici, n'est pas concernée.

**Lentillage faible, galaxies rouges contre bleues (26 décembre 2026, Note V69, sections 38 et 40).** À masse baryonique égale, entre 50 et 800 kpc, une loi unique de type MOND bat la VCG de 11,5 et ΛCDM de 16,8 en ln Z. La VCG bat ΛCDM de 5,4. Sur les bleues seules, la VCG fait presque jeu égal avec MOND ; elle perd sur les rouges, placées en φ = 0. Une loi μ₂D pour les deux types fait mieux que les deux phases, ce qui contredit l'hypothèse « rouge = φ 0 ». Le verdict faiblit si l'on ajoute les points sous 50 kpc, et le modèle ΛCDM utilisé est simple.

**Le même test sur les profils bruts (27 décembre 2026, Note V71, sections 42 et 43).** L'avance de MOND ne se retrouve pas : MOND et ΛCDM sont à égalité sur les profils de KiDS par type, et MOND n'y tient que si les galaxies rouges sont environ deux fois plus massives que publié. Avec un isolement spectroscopique (DESI, article non relu), ΛCDM passe devant de 5,9 en ln Z, mais de 1,1 seulement en environnement pauvre. La VCG est à égalité avec ΛCDM ou un peu derrière (−2,3), et l'hypothèse « rouge = φ 0 » redevient la meilleure : le paragraphe précédent est à lire avec cette correction. Un complément (section 45) montre que l'avance de MOND venait surtout de la déprojection des vitesses : les mêmes profils donnent 3,4 bruts et 8,5 déprojetés.

**Le champ externe dans trois environnements (27 décembre 2026, Note V72, sections 46 et 47).** Milieux pauvre, moyen et dense, ajustés ensemble : ΛCDM devance MOND de 6,0 et la VCG de 1,8 en ln Z. Les trois modèles restent compatibles avec les données. L'écart avec MOND vient de l'échantillon dense et dépend du terme de voisinage, que personne n'a calculé pour MOND. La VCG n'est ni aidée ni gênée.

**Quand la VCG sera-t-elle réfutable ? (27 décembre 2026, Note V75, sections 52 et 53).** Prévision de puissance pour 2035, pas une mesure. Avec un plancher de 5 %, si ΛCDM est vrai, le lentillage rejetterait la VCG à 3,5σ, et à 4,5σ avec les satellites. Si la VCG est vraie, MOND serait rejeté à 5,5σ, mais ΛCDM à 3,6σ seulement. La VCG se cache surtout derrière le champ externe : avec un champ typique, sa vitesse baisse de 29 % entre 250 et 800 kpc, contre 33 % pour ΛCDM. Le déclin de 18 % seul n'est donc pas une signature propre. Connaître ce champ à 0,1 dex près ferait passer le rejet à 5,2σ. Survivre sans être réfutée n'est pas un soutien.

**Le bord de la bulle (27 décembre 2026, Note V76, sections 54 et 55).** Si la phase φ = 1 chasse la poussière, cette masse se retrouve autour. Avec la règle testée (densité seuil de 50 fois la densité critique), la vitesse baisse de 38 % entre 250 et 800 kpc, contre 34 % pour ΛCDM. Le lentillage montre une bosse (× 1,49 vers 290 kpc), puis un creux (× 0,51 vers 420 kpc). Les données actuelles ne la voient pas et ne l'excluent pas. Vers 2035, une règle figée serait rejetée à 6,4σ si ΛCDM est vrai, mais à 2,2σ seulement si ses quatre réglages restent libres. Reste à tirer le rayon de la bulle de l'action, et à trouver l'énergie : 68 % de l'énergie de liaison du halo.

**Un bilan d'énergie pour la bulle, et la « masse inversée » (27 décembre 2026, Note V77, sections 56 et 57).** Fixer la bulle par un seul nombre, en comparant l'énergie du champ des baryons à la pression de la poussière, échoue : le meilleur score (67 %) est celui d'une règle qui met tout en φ = 0. Les elliptiques bloquent, car leurs baryons dominent au centre. L'idée de Valentin d'une « masse inversée » correspond à un effet connu des théories de type MOND (Milgrom 1986) : entre deux galaxies, une zone paraît avoir une masse négative, 8 % de leurs baryons à 500 kpc. La même cause fait que deux spirales voisines isolées pèsent 72 à 77 % de leur somme, un test possible par lentillage.

**Un et un font-ils deux ? (27 décembre 2026, Note V78).** L'idée de Valentin devient un test de lentillage : deux spirales voisines contre la somme de deux spirales seules. À 300 kpc, le rapport vaut 0,74 dans MOND, 0,92 dans ΛCDM avec un halo commun, et 0,87 dans la VCG, qui dessine en plus des anneaux. C'est une prévision, pas une mesure : 0,6σ avec les données actuelles, 2,1σ avec Rubin, car MOND peut se cacher derrière le champ externe. L'effet vaut pour toute théorie de type MOND. Une comparaison plus prometteuse, trouvée après coup et pas encore testée : la paire contre une seule galaxie deux fois plus lourde.

**Une paire, ou une seule galaxie deux fois plus lourde ? (27 décembre 2026, Note V79).** MOND prédit un rapport de 0,99 à 300 kpc. ΛCDM ne donne pas de chiffre sûr : 0,50, 0,70 ou 0,99 selon la relation étoiles-halo, ce qui corrige l'optimisme de la Note V78. Il faut comparer trois empilements à la fois : paires, galaxies seules, galaxies lourdes. Prévision avec Rubin : 2,9σ au mieux entre MOND et ΛCDM, 2,4σ dans un échantillon réaliste. La VCG se distinguerait en décrochant au-delà de 350 kpc (0,75 à 500 kpc), avec une règle de bulle qui n'est pas tirée de l'action.

**La règle k = 141 sur les naines (27 décembre 2026, Note V80).** Le bilan d'énergie du tour 27, avec k = 141 figé, est appliqué à 57 naines. Il échoue : −2,5 en ln Z face à « tout en φ = 0 », alors qu'il fallait +3. Une règle juste aurait réussi dans 75 % des tirages. Aucune valeur de k ne convient. Le mécanisme est abandonné, et aucune règle de phase n'est validée à ce jour : c'est la principale faiblesse de la VCG.

**La pente du lentillage avec la masse (27 décembre 2026, Note V81).** Deux jeux de données se contredisent. KiDS (galaxies isolées, déjà vu) met MOND devant ΛCDM de 5,6 en ln Z. DESI (galaxies centrales, à l'aveugle) met ΛCDM devant MOND de 10,2, à égalité avec la VCG. Le verdict de DESI vient des trois tranches les plus lourdes, surtout des centres de groupes ; aux masses de KiDS, il est de 0,4. Celui de KiDS disparaît si les halos peuvent être moins concentrés. La VCG n'est rejetée par aucun des deux, mais elle choisit sa phase selon la couleur, sans règle dérivée : ce n'est pas un soutien.

**Le gaz chaud mesuré (27 décembre 2026, Note V82).** Le gaz libre du tour précédent est remplacé par celui qu'eROSITA a mesuré autour des galaxies centrales, avec son profil étalé. Sur DESI, le retard de MOND sur ΛCDM passe de 20,7 à 12,0 en ln Z, et reste entre 8,0 et 12,2 pour tous les modèles de gaz essayés. Le gaz est trop étalé, et MOND en réclamerait 3,4 fois plus autour des galaxies les plus lourdes. La VCG reste à égalité avec ΛCDM (1,2 derrière), car ses galaxies rouges sont en φ = 0. Sur KiDS, le même gaz efface l'avance de MOND, et la VCG passe première de 2,2 (contrôle après coup). Ce n'est pas un soutien : la phase y est toujours choisie par la couleur, sans règle dérivée.

**La concentration des halos de KiDS (28 décembre 2026, Note V83).** Le tri des galaxies isolées de KiDS, fait avec des redshifts imprécis, laisse passer des galaxies qui ne le sont pas. Une fois cette fuite corrigée, les avances de MOND (Note V81) et de la VCG (Note V82) sur KiDS disparaissent, quelle que soit la forme de la correction : la VCG est à égalité avec ΛCDM, et MOND à 1,3 à 3,2 derrière ΛCDM en ln Z. L'écart de concentration de ΛCDM passe de −0,355 à −0,07 ± 0,08 dex avec la correction fixée d'avance, mais il reste −0,20 ± 0,06 dex si la forme de la fuite est laissée libre (contrôle après coup) : savoir s'il reste une anomalie n'est pas tranché.

**Les galaxies bleues seules (28 décembre 2026, Note V84).** C'est le seul endroit où la VCG (bleues en φ = 1) prédit autre chose que ΛCDM. Sur les bleues isolées de KiDS, elle est devant ΛCDM de 2,5 en ln Z, sous le seuil de 3 fixé d'avance : indécis. MOND fait presque aussi bien (2,2), donc ce n'est pas propre à la VCG. L'avance disparaît si la concentration des halos est plus libre. La fuite de l'isolement est additive (k = −0,02 ± 0,03), donc l'anomalie de concentration de ΛCDM revient : −0,21 ± 0,06 dex. Réserve principale : selon Brouwer et al. 2021, la simulation ΛCDM MICE, triée comme KiDS, reproduit ces données ; l'anomalie pourrait venir du modèle de halo simplifié.

**L'univers simulé (28 décembre 2026, Note V85).** La même analyse, appliquée à la simulation ΛCDM MICE, montre au-delà de 200 kpc la même concentration apparente que KiDS (−0,14 et −0,15 dex) : l'anomalie n'y dit rien contre ΛCDM. En dessous, la simulation est trop floue pour conclure. Les avances de quelques points obtenues sur KiDS aux tours 31 à 34 ne sont pas à citer.

**L'action ne peut pas chasser la poussière (28 décembre 2026, [Note V86](NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md)).** L'action du § 2 contient sa propre règle de phase. La poussée de la polarisation sur la paroi vaut W(g_N), l'aire entre la courbe de MOND et celle de Newton. Elle reste sous la moitié de la pression de la poussière dans les galaxies testées : aucune bulle φ = 1 ne se forme. Ajouter une constante Π trie les objets au rayon de test (97 %), mais pas ailleurs, et la bulle s'emballe alors dans tout l'Univers. Si la poussière n'est pas repoussée (l'action ne l'impose pas), elle reste et la gravité au bord des galaxies est 2,9 fois trop forte. **La V38.3 est donc bloquée en l'état : il faut changer l'action, pas ses réglages.** Dérivation non encore vérifiée par un tiers.

**Trous noirs couplés à l'expansion (26 décembre 2026, Note V70, sections 39 et 41).** Hypothèse extérieure à la VCG : des trous noirs dont la masse grandit comme a³ joueraient le rôle de l'énergie noire. L'expansion ne la rejette pas, mais il faut convertir 26 à 56 % des baryons, et les vieux trous noirs imposent k < 0,85 si aucun ne naît sous 2,2 M☉.

**Mise à jour du 19 décembre 2026, soir ([Note V52](NOTE_V52_TOUR_02_HALOS_DC14.md), tour 2).** Sur les 62 galaxies du contrôle, avec Υ, distance et inclinaison en nuisance pour tous les modèles et l'évidence de Laplace, des halos ΛCDM avec rétroaction (profil DC14) décrivent mieux les courbes de rotation que μ₂D : Δ(−2 ln Z) de −330 à −1 000 selon le modèle de bruit, intervalles à 95 % sur les galaxies toujours sous 0. L'audit du tour 3 confirme l'évidence de Laplace par échantillonnage emboîté et tient compte des résidus radiaux corrélés. μ₂D et McGaugh restent à égalité. Au tour 4, avec le bulbe séparé, a₀ libre et l'effet de champ externe, DC14 garde son avance (−319, intervalle [−592 ; −72]), mais NFW et coreNFW font jeu égal avec les lois de type MOND : l'avance ΛCDM tient au seul profil DC14. Dans ce cadre, l'a₀ de μ₂D vaut 0,89 × 10⁻¹⁰ m/s² sans effet de champ externe et 1,22 × 10⁻¹⁰ avec, et non 0,77. Au tour 5, SIDM (Ren et al. 2019) et core-Einasto (Lazar et al. 2020) font jeu égal avec μ₂D (−186 et −124, intervalles qui contiennent 0). Sans les 5 galaxies extrêmes, aucun halo ne bat μ₂D avec un intervalle sous 0, sauf DC14 sur les 53 galaxies les plus propres. Au tour 6, un halo à pente centrale libre (gNFW) bat aussi μ₂D (−283 sur 62 galaxies, −141 sur les 53 propres, mais −48 avec un intervalle qui contient 0 au τ de μ₂D), et DC14 à X libre fait au moins aussi bien que DC14 : ce qui gagne, c'est la liberté de forme au centre, pas la relation MaGICC. Au tour 7, avec le bruit corrélé de μ₂D pour tous, les halos (gNFW, DC14, DC14 à X libre, SIDM de Yang 2024) battent toujours μ₂D sur les 62 galaxies (−267 à −321), mais plus sur les 53 propres (intervalles qui contiennent 0). Le SIDM de Yang, avec une seule section efficace fixée et sans paramètre de forme par galaxie, fait jeu égal avec DC14. La corrélation entre γ et la brillance de surface est reproduite par des courbes simulées sous μ₂D : elle ne départage pas les modèles. Sur ces courbes simulées, μ₂D bat gNFW de 151 à 205 (contrôle ajouté, non prévu) : sur les vraies courbes, c'est l'inverse, ce qui veut dire que μ₂D est faux, ou que les données contiennent des structures que notre modèle de bruit ignore. Au tour 8, sur 20 courbes simulées où μ₂D est vrai, dont 10 avec des mouvements non circulaires et un gradient de M/L, gNFW perd toujours (Δ ≥ +123) ; sur 6 courbes simulées où le SIDM de Yang est vrai, Δ ressemble aux vraies données (−229 et −64, contre −286 et −48). Les systématiques testées restent limitées : ce n'est pas une exclusion de μ₂D. Au tour 9, des systématiques fortes et asymétriques (pression, gauchissement, faisceau, mouvements non circulaires doublés) effacent l'avance des halos sur les courbes simulées, mais laissent près de trois fois plus de résidus corrélés que les vraies courbes (τ ≈ 0,11 contre 0,042) ; les données restent à 12 écarts-types sur les 62 galaxies, et à 1,9 sur les 53 propres au τ de μ₂D. Le filtre ξ de la V38.3, recalculé en QUMOND, donne un quadrupôle 1,55 fois plus grand qu'en AQUAL, toujours sous la borne Cassini. Au tour 10, le dernier sur SPARC, les systématiques sont ramenées au niveau de bruit observé : sur les 16 témoins où μ₂D est vrai, gNFW perd toujours, et les vraies données restent à 10 écarts-types sur les 53 propres au τ de μ₂D (3,4 dans le cas le plus favorable à μ₂D). Ce n'est pas une exclusion : les formes des systématiques ne sont pas vérifiées et le bruit est supposé gaussien. En QUMOND, Cassini demande ξ ≥ 6,0 kau. La fenêtre 8,3–14 kau prédit des dispersions trop fortes pour Palomar 14 (+5,4σ, +0,5σ dans la variante la plus favorable) et NGC 2419 (+3,4σ) ; ξ = 40 pc passe les deux. L'argument « les galaxies préfèrent une loi de type MOND » n'est plus disponible tel quel dans ce dépôt.

Voir aussi le [registre des corrections](REGISTRE_CORRECTIONS_V30_V38.3.md) et l'[archive des notes](notes/README.md).
