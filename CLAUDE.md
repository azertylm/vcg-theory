# CLAUDE.md — Briefing Technique & Scientifique pour Claude Code

## 1. Autorisations et rôle de Claude Code
- **Permissions d'écriture autorisées :** tu es explicitement autorisé à créer, modifier, éditer et réorganiser tous les fichiers de ce dépôt, exécuter les scripts Python de vérification (`run_all.py`, `scripts/test_suite.py`), initialiser Git, créer des commits propres et pousser le dépôt sur GitHub (`https://github.com/azertylm/vcg-theory.git`).
- **Auteur du projet :** Valentin Richaud (`contact@alphabette.fr` · GitHub : `azertylm`).
- **Version actuelle du programme :** **VCG V40.2** (18 décembre 2026), extension de la base V38.3 (16 décembre 2026). La V11.1 (14 décembre 2026) est conservée comme archive (`archive/v11.1/`, tag `v11.1-legacy`). Historique : `HISTORY_V1_V40_2.md`. Ne pas utiliser `python -I`.

---

## 2. Comprendre le projet en 2 minutes

Le programme **Vide à Cohérence Gravitationnelle (VCG)**, ou Gravité Khronométrique Variable, ajoute à la Relativité générale un champ de temps, le khronon τ. Un paramètre d'ordre φ distingue ses deux phases :

- **Selle 0 (φ = 0) :** une poussière qui joue le rôle de la matière noire froide (cosmos jeune, amas, grandes elliptiques).
- **Selle 1 (φ = 1) :** dans les galaxies calmes, la loi fermée μ₂D(x) = 1 − (1 + √(2x)) e^(−√(2x)), filtrée sur la longueur de cohérence ξ.

L'état à jour est dans `docs/SYNTHESE_V38.3_FR.md`. Les valeurs sont dans `constants.yaml`.

### Ce qui tient (recalculé par `scripts/07_audit_v38.py`)
1. **SPARC :** a₀ = (0,77 ± 0,02) × 10⁻¹⁰ m/s², dispersion 0,0570 dex, Δ(−2 ln L) = +4,2 face à McGaugh. Presque jeu égal, pas mieux.
2. **Système solaire :** Q₂ ≃ GM☉ x_e μ′(x_e) / (15 ξ³). Bornes : 5,2 kau (Cassini 2026, 2σ) et 8,3 kau (densité à Saturne). La Branche A (ξ = 40 pc) passe avec une large marge.
3. **Grand Nuage de Magellan :** avec la vitesse de recul, il n'éteint pas la phase φ = 1 de la Voie lactée.

### Ce qui reste ouvert
- L'action complète de la bascule φ : 0 → 1, avec l'expulsion de la poussière (environ 2 milliards d'années).
- **La règle de phase :** R_pol est suspendu (V38.4), rien ne le remplace. Aucune loi ne dit d'avance où φ = 1 s'applique (Note V44, section 28). Quatre règles simples testées au tour 15 : aucune n'est utile (section 31). R1 sur des naines isolées au tour 16 : pas de verdict, trop peu de naines sans gaz (section 33). Au tour 17, un modèle de matière noire sans phase fait mieux que R1 sur ces mêmes naines (section 35, contrôle après coup).
- La poussière à un seul flot n'explique pas l'Amas du Boulet. Un champ complexe est proposé, mais rien n'est simulé.
- Le déclin de 18 % de V_c prévu entre 250 et 800 kpc : 1,5σ sur les spirales de KiDS (tour 13), ni réfuté ni soutenu. Le calcul d'origine (V29.1) manque.
- Le choix de ξ : Branche A (40 pc), ou fenêtre 8,3–14 kau, en tension avec Palomar 14 et défavorisée par les binaires de Gaia DR4 (tour 18, section 37), sans être fermée.
- Les obstructions n° 1, 8 et 9 du catalogue V11.1 visaient des mécanismes voisins du Selle 0 : montrer pourquoi la V38.3 y échappe, effet sur S₈ compris.
- **Énergie noire et c₂ (Note V43) :** la VCG met Λ à la main (w = −1) et n'explique pas l'énergie noire. En cosmologie, c'est le coin α = β = 0 du khronon, où G_cos/G_N = 1/(1 + 3c₂/2). Les bornes publiées (CMB, lentillage, supernovas), transposées, donnaient c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³. **Recalculé au tour 11 (Note V44, section 23)** avec CLASS modifié : c₂ < 5,8 × 10⁻³ à 95 % (PR4 + lentillage + DESI DR2) ; 2 × 10⁻³ est permis. c₂ > 0 est préféré à 2,8σ, à cause de l'écart CMB–DESI ; ce n'est pas propre à la VCG. Neutrinos libres (tour 12, section 25) : 2,2σ seulement.
- **Stabilité du Selle 1 (Note V42) :** dans un plongement khronométrique, μ₂D est instable là où l'accélération filtrée dépasse (2 + √3) a₀ (critère (xμ)′ ≤ 1 de Flanagan 2023 ; 17 % des points SPARC). Une loi stable de type McGaugh fait jeu égal sur SPARC (Δ = +0,16) et garde les bornes locales. Le choix de la loi revient à l'auteur et demande un test indépendant.

### Archive V11.1
La V11.1 est une autre construction : branche haute 1D, Forme S, catalogue de 23 obstructions. Elle butait sur la croissance des structures à 10–50 Mpc. Elle garde ses scripts (01 à 06), ses figures et ses quatre documents. Ne pas mélanger ses valeurs (a₀ = 1,20 × 10⁻¹⁰, c₂, c₁₄) avec celles de la V38.3.

---

## 3. Règles strictes d'honnêteté scientifique (À NE JAMAIS ENFREINDRE)

Si tu modifies des documents ou rédiges de nouvelles analyses, tu DOIS respecter ces règles.

**Issues de l'audit V11.1 :**
1. **Ne jamais réintroduire d'affirmations obsolètes ou sur-vendues :** consulter `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` avant toute rédaction.
2. **Parler de « Catalogue de 23 obstructions »** (pas de « Théorème de la Grande Dichotomie » comme preuve formelle absolue).
3. **Maintenir la réserve Lyman-$\alpha$ :** les fermetures de la V11.1 reposant sur la forêt Lyman-$\alpha$ (fermions, désintégrations tardives, matière noire floue, $a_0(z)$) utilisent des bornes dérivées en gravité newtonienne et devront être recalculées avec croissance MOND. En V38.3, la croissance en φ = 0 est newtonienne : ces bornes s'y appliquent.
4. **Ne pas affirmer que les neutrinos stériles de $11\text{ eV}$ ($\nu$HDM) sont exclus par SPARC :** le calcul Pauli à saturation maximale est trop sévère ; selon Wittenburg et al. (2023), ils s'accumulent peu dans les galaxies, mais échouent sur la croissance cosmique (Russell et al. 2026 et `scripts/03_growth_and_dynamical_khronon.py`).
5. **RC100 est un indice modeste ($\sim 1{,}2$–$1{,}4\sigma$), pas une confirmation.**
6. **$\xi \approx 79\,100\text{ UA} = (l_0 R_H^2)^{1/3}$ est une coïncidence dimensionnelle**, pas une dérivation ; garder $\xi$ libre dans $[8\,200\text{ UA},\ 90\text{ pc}]$ (sinon Saturne, $Q_2$ et Gaia deviennent inobservables).
7. **Signaler explicitement les points analytiques non recoupés indépendamment :** décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité (Résultat 43), Verrou A'.

**Issues de l'audit V38.3 :**

8. **Une seule source de constantes :** `constants.yaml` pour les scripts 07 et 08. Ne jamais écrire ces valeurs dans un script. Garder le `+` des grands exposants (`1.1e+12`), sinon PyYAML lit du texte.
9. **Un chiffre publié = un script :** tout nombre nouveau du README ou de la synthèse doit sortir de `results/summary_v38.3.json`, ou porter la mention « non recalculé ».
10. **Ne pas réintroduire :** la loi en ξ⁻⁷, le facteur 1/6 de Q₂, la Branche B à 3,1–4,1 kau, a₀ = 0,875, l'accord à 1,4 % avec cH_Λ/(2π), la bascule en 9 millions d'années, les facteurs de Bayes de la V35.2.
11. **La masse du boson du Selle 0 est indéterminée** (au moins 2,3 × 10⁻²⁰ eV). La valeur 1,6 × 10⁻²⁵ eV est ħc/ξ, une échelle de filtre.
12. **Les notes V38.1 et V38.3 ne sont pas dans le dépôt :** ne pas présenter les Résultats 300–302 et 307–310 comme vérifiés.

13. **V40.2 :** les nombres des 10 classes fermées (hors ratio 217) et les prévisions SNR/Euclid/Gaia sont « non recalculés ». La pente Σ₀ de `mu2d_sparc.py` est un estimateur grossier (Υ\* fixes) : ne pas la présenter comme le test à 4,7σ.
14. **V42 :** μ₂D a une action explicite (Note V42), mais ce n'est pas une dérivation. Ne pas présenter μ₂D comme stable dans un plongement khronométrique au-delà de x = 2 + √3. Une loi choisie sur SPARC n'est pas un test indépendant. Ne plus réutiliser c_s = 0,0724 c (formule hors BPS, a₀ retiré) ni le dictionnaire α = φ(μ⁻¹ − 1)K_ξ² du Résultat 279. Citer Blanchet et Marsat (2011), Flanagan (2023) et Blanchet et Skordis (2024) comme antécédents. **Amendement B :** ne jamais modifier les fichiers listés dans `V41B_SHA256SUMS.txt` ; ne jamais lire de profils indépendants avant d'avoir consigné la source dans `results/V41B_SOURCES_LOG.csv` ; un convertisseur n'importe aucune loi ; un jeu n'est scoré qu'une fois.
15. **V43 :** ne jamais présenter la VCG comme une explication de l'énergie noire : Λ est ajouté à la main. L'énergie de polarisation (0,20 ρ_Λc² à saturation) n'est que la coïncidence a₀ ~ c√Λ ; sa moyenne cosmique est d'au plus 4,4 × 10⁻⁶ ρ_Λc². Les valeurs publiées vont dans `data/literature/dark_sector_2026.yaml`, avec leur source. Le c₂ canonique (2 × 10⁻³) reste dans `constants.yaml`. C'est un paramètre libre : aucune équation ne le fixe. Ne plus le dire « en tension » (Note V43) : le calcul direct du tour 11 le permet (c₂ < 5,8 × 10⁻³ à 95 %).
16. **V44 :** la Note V44 est un avis de Claude (des paris), pas un résultat de la VCG. Ses sections 1 et 2 sont gelées : leur empreinte est dans `tests/test_paris_v44.py`. Le calcul 1 n'inclut pas la rétroaction des baryons : ne pas le présenter comme une réfutation du ΛCDM. Sur SPARC, μ₂D à un paramètre par galaxie fait jeu égal avec McGaugh, mais ce n'est pas un test (a₀ y a été ajusté). **Tour 2 (script 18) :** avec Υ, distance et inclinaison en nuisance pour tous et l'évidence de Laplace, les halos DC14 (ΛCDM avec rétroaction) l'emportent sur μ₂D d'environ 1 000 en −2 ln Z sur les 62 galaxies du contrôle (11 sur 62 pour μ₂D). Ne plus citer le « +464 à +811 à armes égales » du tour 1 sans cette correction. **Tour 3 (script 19, 10 à 30 min, hors audit) :** l'échantillonnage emboîté confirme Laplace (0,6 %) ; avec des résidus corrélés, Δ = −429 (k = 1 R_d) et −331 (k = 2 R_d), intervalles à 95 % sous 0 : citer la fourchette −330 à −1 000 selon le modèle de bruit. La variante NFW au-dessus de X = −1,3 du script 19 (−822,9) est fausse, car l'optimiseur s'arrête sur la discontinuité : citer le script 20 (+18,6 ; Δ = −986,9). Pour 2 ou 3 galaxies à deux modes (NGC 2955, NGC 6674), ni Laplace ni l'échantillonnage emboîté ne sont sûrs à mieux que 10 à 30 près. **Tour 4 (script 22, ≈ 15 min, hors audit) :** avec le bulbe séparé, a₀ libre et l'effet de champ externe (a priori N(−1,5 ; 0,5)), DC14 bat toujours μ₂D (−319, IC95 [−592 ; −72], dont −211 portés par 5 galaxies, surtout F571-8, D631-7 et UGC 731) et McGaugh (−308), mais NFW et coreNFW font jeu égal avec les lois de type MOND (intervalles qui contiennent 0) : ne pas écrire que « les halos ΛCDM » battent MOND sur SPARC, seulement DC14. Dans ce cadre, l'a₀ de μ₂D vaut 0,89 × 10⁻¹⁰ m/s² sans EFE et 1,22 × 10⁻¹⁰ avec : ne pas présenter 0,77 comme indépendant des nuisances et du modèle de bruit. **Tour 5 (scripts 23 et 24, 35 min et 2 h, hors audit ; solveur C `scripts/sidm_ren2019.c`) :** core-Einasto (Lazar 2020) face à μ₂D : −124, IC95 [−396 ; +98] ; SIDM (Ren 2019) : −186, IC95 [−471 ; +64], par échantillonnage d'importance. Le Laplace de SIDM (+189) est faux, car le maximum touche le bord de la région de raccord : ne jamais le citer. Sans les 5 galaxies extrêmes, aucun halo ne bat μ₂D avec un intervalle sous 0 ; seul DC14 le fait sur les 53 galaxies les plus propres (−152). La montée de a₀ avec l'EFE ne vient pas des unités de l'a priori. **Tour 6 (scripts 25 et 26, 20 et 10 min, hors audit) :** par échantillonnage emboîté, gNFW (pente centrale libre, a priori ΛCDM) bat μ₂D sur les 62 (−283, IC95 [−524 ; −85]) et sur les 53 propres (−141, IC95 [−240 ; −37]), mais au τ de μ₂D l'intervalle sur les 53 contient 0 (−48) : citer les deux. DC14 à X libre fait au moins aussi bien que DC14 (−35) : l'avance de DC14 tient à sa famille de formes, pas à la relation MaGICC. Laplace est faux pour gNFW et DC14 à X libre (bornes, plusieurs modes). **Tour 7 (script 27, 30 min, hors audit) :** au (σ, τ) de μ₂D, sur les 53 propres, aucun halo (gNFW, DC14, DC14 à X libre, SIDM de Yang) n'a d'intervalle sous 0 (−48 à −69) ; sur les 62, tous restent sous 0 (−267 à −321). SIDM de Yang (Contracted β4 seul, σ/m = 3 cm²/g fixé, sans paramètre de forme par galaxie) fait jeu égal avec DC14 et bat μ₂D à τ libre (−331 sur 62, −163 sur 53) ; le modèle Cored-DZ n'est pas implémenté. La corrélation entre γ et SBdisk (+0,21) est reproduite par le témoin μ₂D (+0,23) et disparaît à V_max fixé : ne pas la présenter comme une preuve de la physique des halos. Le contrôle D (gNFW perd face à μ₂D de 151 à 205 quand μ₂D est vrai) n'était pas prévu et ne vaut que sous le modèle de bruit gaussien corrélé : ne pas le présenter comme un test pré-enregistré. **Tour 8 (script 28, ≈ 1 h 30, hors audit) :** calibration par simulations. Sur 20 témoins où μ₂D est vrai (10 purs, 10 avec mouvements non circulaires et gradient de M/L aux amplitudes proposées par Gemini, τ réglé à 0,042), gNFW perd toujours face à μ₂D (Δ ≥ +123) ; les vraies données sont sous tous les tirages (−286 sur 62, −48 sur 53 au τ de μ₂D). Sur 6 témoins où SIDM de Yang est vrai, Δ ressemble aux données (−229 et −64), et l'écart de τ entre μ₂D et les halos y est le même. Ne pas en conclure que μ₂D est exclue : les systématiques testées (celles de Gemini, sans gauchissement, faisceau ni pression) et le nombre de témoins sont limités. Le Laplace de SIDM au τ de μ₂D sur les 53 (−1,8) est peu sûr (−59,3 par échantillonnage emboîté). **Tour 9 (scripts 29 et 30, ≈ 1 h 25 et 30 s, hors audit) :** des systématiques fortes et asymétriques (pression, gauchissement, faisceau de 0,3 à 0,7 R_d, mouvements non circulaires doublés) effacent l'avance de gNFW sur leurs témoins μ₂D (+4,7 sur 62, −13,4 sur 53 au τ de μ₂D), mais laissent τ ≈ 0,11 pour μ₂D, près de trois fois les données : le réglage du bruit a échoué, ne pas présenter ces témoins comme réalistes. Les données restent à −12,4 écarts-types sur les 62, à −1,9 sur les 53 au τ de μ₂D. Filtre ξ : le filtre de la V38.3 donne en QUMOND 1,55 fois le Q₂ AQUAL (2,03 × 10⁻²⁷ à 8,3 kau), sous la borne Cassini ; les filtres locaux S(r)(ν − 1) passent Cassini dès 11,8 kau (p = 2) ou 8,1 kau (p = 4), mais avec α_DR4 de 0,32 à 0,42, au-dessus de la valeur DR4 publique (0,138, non relue) : le premier ordre du gain des binaires est une approximation. **Tour 10 (scripts 31 et 32, ≈ 2 h 30 et 30 s, hors audit), dernier tour sur SPARC :** systématiques recalibrées pour que μ₂D retrouve τ ≈ 0,042 (λ = 0,29 avec τ_base = 0,0225, 10 témoins ; λ = 0,39 sans bruit de fond, 6 témoins) : gNFW perd sur les 16 témoins (Δ ≥ +20), et les données en restent loin (z = −10,4 et −3,4 sur les 53 au τ de μ₂D). Ne pas écrire que μ₂D est exclue par SPARC : formes et amplitudes des systématiques non vérifiées, bruit gaussien, peu de témoins. Coupe radiale (−2 ln L au maximum) : l'avance de gNFW au centre (−145) est aussi celle des témoins μ₂D (−133 ± 37) ; c'est l'extérieur qui sépare (−55 contre +79 ± 19), constat descriptif, non pré-enregistré comme test. Filtre de la V38.3 en QUMOND : ξ minimal Cassini 6,01 kau (5,74 à g_ext = 2,32 × 10⁻¹⁰), α_DR4 = 0,176 (0,136) à 9,5 kau ; `constants.yaml` garde 5,2 kau, valeur AQUAL. Amas (sphère de Plummer isotrope) : de 8,3 à 14 kau, Palomar 14 est à +5,4σ (+0,5σ seulement avec masse basse et étoile 15) et NGC 2419 à +3,4σ ; à 40 pc les deux passent ; Segue 1 échoue dans les deux branches. SPARC ne modifie plus les paris, sauf erreur de code. **Tour 11 (scripts 33 à 36, environ 3 h, hors audit ; `patches/README.md`) :** c₂ avec CLASS v3.4.5 modifié. P (PR4 + lentillage + DESI DR2) : (3,64 ± 1,30) × 10⁻³, 2,8σ, Δχ² = 7,1, borne à 95 % 5,8 × 10⁻³. S (avec ACT et SPT) : 3,05σ mais Δχ² = 8,5 : ne pas l'appeler « 3σ », la règle écrite d'avance exige Δχ² ≥ 9. Sans BAO : 1,4σ. Ne pas présenter c₂ > 0 comme une preuve de la VCG (Hořava et cuscuton prédisent la même chose) ni comme une explication de l'énergie noire. Le test 2 de Gemini (ζ à 10⁻⁵) échoue à la lettre à z = 0, pour une raison physique (dérive en c₂ (k/aH)²). Les données (CMB, lentillage, BAO) ne sont pas dans le dépôt : sources et empreintes dans `paris_v44.yaml`, bloc `round11`. **Tour 12 (scripts 37 à 40, environ 2 h 45, hors audit) :** Σm_ν ≥ 0 : c₂ à 2,2σ dans P, Δχ² = 3,0 (exact 3,3) ; toujours citer ce chiffre avec le 2,8σ du tour 11. Borne sur Σm_ν : 0,069 eV (ΛCDM), 0,175 eV (c₂ ≥ 0 libre), 0,182 eV (w₀wₐ) : effet commun aux khronons, pas une prédiction de la VCG. A_L fait jeu égal avec c₂ dans S (7,44 contre 7,43), pas dans P (3,8 contre 6,4) : ne pas dire que c₂ a une signature propre. Duel c₂ − w₀wₐ sur P + croissance : +1,5 (DESI) ou +0,7 (SDSS) ; avec DES-Dovekie : +7,1 pour w₀wₐ. Ne jamais citer l'égalité sans les supernovas. fσ₈ de c₂ est plus **haut** que celui de w₀wₐ (5 à 7 % entre z = 0,2 et 0,6) : le signe annoncé par Gemini et par N13 était faux. La vraisemblance ShapeFit de DESI ne suit les chaînes publiques que si Lyα est exclue (résidu 1,2 à 1,7, contre 2,0 à 2,3) : donner aussi la version SDSS. **Tour 13 (scripts 41 à 43 ; 42 : 20 s ; 41 et 43 : environ 2 h, hors audit) :** sans polarisation à grande échelle, c₂ garde Δχ² = 2,3 dans P et 0,6 dans S. Toujours comparer moyenne / écart-type à 1,47, la valeur obtenue quand c₂ = 0 est vrai (troncature c₂ ≥ 0). Ne pas dire que c₂ n'est qu'une question de τ, ni l'inverse sans citer S. Les 18 % portent sur V_c. Sur les spirales isolées de KiDS : 1,5σ (b_eff par tranche dans [0 ; 1,5]), 2,5σ sans terme à deux halos ; le test ne pouvait pas atteindre 3σ, la courbe plate fait un peu mieux. Ne pas appliquer à la bulle les 4,5σ de l'échantillon complet : il contient les elliptiques, en φ = 0 dans la VCG. Le rejet de ΛCDM par KiDS dépend de la concentration des halos et de deux points sous 50 kpc : ne pas le présenter comme une réfutation. Volet B non aveugle. **Tour 14 (scripts 44 et 45 : 30 s et 4 min, hors audit) :** six naines sphéroïdales en φ = 1 avec le champ externe : χ² = 89,8 pour cinq naines (8,6σ), Draco 6,8σ, Ursa Minor 6,3σ, Sextans 4,1σ ; Fornax et Sculptor passent. McGaugh échoue aussi (74,6) : ne pas présenter cet échec comme propre à la VCG, ni comme une découverte (connu depuis 2008). Ne jamais attribuer une phase à un objet après avoir vu sa dispersion ; ne pas dire que la VCG « prédit » φ = 0 pour ces naines. Le filtre de 40 pc abaisse Draco de 6,3 % : il n'est pas transparent dans la Branche A. KiDS et ΛCDM : avec un décalage commun de concentration (a priori 0,15 dex) et un mélange de masses de 0,20 dex, l'écart avec la courbe plate est de 7,1 (39 à concentration fixe) : ΛCDM n'est pas rejeté, mais il lui faut c × 0,49, non expliqué. **Tour 15 (scripts 46 à 48 : 30 s, 45 s et 1 min 20, hors audit) :** quatre règles de phase à deux seuils, calées puis testées une fois sur 34 satellites d'Andromède : aucune n'est utile. R1 (gaz et isolement) passe le calage à 99 % mais met tous les satellites en φ = 0 : ni confirmée ni réfutée ; ne pas la présenter comme la loi de phase de la VCG (elle apprend surtout « ressemble à SPARC »). μ₂D en φ = 1 : χ²/N = 5,02 ; φ = 0 sans marées ni cœurs : 4,19, mauvais aussi. Toujours citer les deux. Écart d'évidence +15,1 (dispersion publiée) et +50,4 (0,4 dex) pour φ = 0 ; McGaugh : −1,8 et +33,5. Le tri choisi après coup (oracle) n'est pas un indice. Le rapport g_int/g_ext n'a de sens qu'avec sa définition. Les satellites d'Andromède ne sont plus un test caché : ne plus y caler ni y valider de règle. **Tour 16 (scripts 49 à 52, moins de 2 min en tout, hors audit ; écarts en ln Z, pas en −2 ln Z) :** R1, seuils figés, sur 13 naines isolées sans hôte dans le catalogue (10 avec gaz, 3 sans). Puissance de 98 à 99 %. R1 bat tout φ = 0 (+8,9) et tout φ = 1 (+3,6), mais grâce à Andromeda XVIII seule, déjà vue au tour 15 ; sans elle, −4,6 : aucune mise à jour. Avec Eridanus II, R1 passe devant sans dépendre d'une seule naine : toujours dire que le choix de l'échantillon décide du verdict. μ₂D décrit bien huit des dix naines à gaz (échecs : Phoenix 2,9σ, IC 1613 3,7σ) ; ne jamais le citer sans dire qu'un halo à cœur (contrôle après coup) fait aussi bien (−1,8) et bat R1 sans règle de phase. Ne pas dire que R1 est confirmée ni réfutée ; ni Claude ni Gemini ne voient de mécanisme. Andromède avec marées (Peñarrubia 2010, Han 2016) : χ²/N = 2,07 au lieu de 4,19, gain de 36,5 et avance de 44,1 sur φ = 1 ; le modèle reste imparfait (1 tirage sur 1 000 aussi mauvais). Le halo à cœur (1,43) est un diagnostic. Les naines isolées ne sont plus un test caché. **Tour 17 (scripts 53 à 55 : 30 s, 4 min et 30 s, hors audit ; écarts en ln Z) :** modèle A (Moster, Dutton-Macciò, forme de Di Cintio 2014, marées de Peñarrubia 2010 et Han 2016, sans réglage) contre μ₂D avec champ externe, sur 11 satellites de la Voie lactée (L_V ≥ 10⁴ L☉). A gagne de 38,1 ; χ²/N = 2,09 contre 9,57 (McGaugh 8,07, donc pas propre à μ₂D). Les marées portent le gain (24), pas le cœur (−0,4). A reste imparfait (2,7 % des témoins font pire). Échantillon étendu à 31 : +99,8. Contrôle après coup : A sans marées bat μ₂D sur les naines isolées à gaz (5,4, porté par Phoenix et IC 1613 ; égalité sur les huit autres) et bat R1 (8,5) : ne plus citer l'avance de 8,9 du tour 16 sans cette correction. Ne pas dire que la VCG est réfutée par les satellites : elle peut les mettre en φ = 0. Test non aveugle. Andromeda XVIII est à la fois dans le jeu d'Andromède et dans celui des naines isolées : ne pas additionner les écarts. Ne jamais citer de mémoire une dispersion publiée : lire le catalogue. **Tour 18 (scripts 56 à 59, environ 2 h 30, hors audit, gcc et emcee ; gabarits en cache dans `WB_CACHE`) :** étoiles binaires écartées, Gaia DR4 (liste publique de Kadlec, non relue) et DR3 (El-Badry 2021). α est dans la convention de Banik (0 = Newton, 1 = QUMOND simple, proportionnel à l'excès de vitesse) : 0,176 n'est pas un excès de 18 %. DR4 officiel : α = −0,22 ± 0,09 (2,6σ sous Newton), MOND complet exclu à 14,6σ, VCG à 9,5 kau rejetée à 5,1σ. **Ne pas écrire que la fenêtre 8,3–14 kau est fermée :** l'échantillon DR3 l'accepte (0,2σ), le modèle décrit mal les couples rapides de DR4 entre 5 et 20 kau (tri possible de la liste), et les analyses DR4 publiées (Kupferberg, Devine, Eckert, non relues) l'acceptent à moins de 2σ. Dire « défavorisée ». Aucune ligne des règles ne couvrait ce cas : aucune mise à jour. La branche à 40 pc n'est ni touchée ni soutenue. L'archive Gaia n'est pas accessible depuis l'espace de travail. **Tour 19 (scripts 60 et 62 ; 60 : 12 min, 62 : 20 s, hors audit) :** lentillage de Mistele 2024, rouges contre bleues à masse baryonique égale (couleur u − r, pas la forme), 50 à 800 kpc. Écarts en ln Z : MOND devant la VCG de 11,5 et devant ΛCDM de 16,8 ; la VCG bat ΛCDM de 5,4. Relâcher masses, concentration et terme à deux halos ne sauve pas ΛCDM. Tout se joue sur les rouges : bleues seules, la VCG est à 1,5 de MOND ; μ₂D pour les deux types sans déclin fait 8,1 de mieux que « rouge = φ 0, bleu = φ 1 ». Toujours citer la coupe à 50 kpc : avec les deux points internes, l'avance tombe à 1,8 et 4,8 et les trois modèles échouent. Ne pas présenter ce tour comme une réfutation de ΛCDM (halo NFW simple, covariance reconstruite, isolement des rouges peu sûr, test non aveugle, résultat en partie connu), ni comme une confirmation de la VCG. Chez Mistele, M★ des rouges n'est pas M_bar (gaz chaud, 0,13 à 0,21 dex) et leurs masses sont déjà multipliées par 1,4. **Tour 20 (script 61, environ 3 min, hors audit, CLASS et DESI DR2 hors dépôt) :** trous noirs de masse ∝ a^k comme énergie noire (idée de Valentin, publiée par Farrah 2023). Expansion : jeu égal avec Λ (−2,1 à +2,4 en χ², CMB compressé) ; le calcul complet est celui de DESI (Ahlen 2025). Budget : 26 à 56 % des baryons convertis. Vieux trous noirs : k < 0,85 à 95 % si aucun ne naît sous 2,2 M☉, mais 2,8 avec 0,1 M☉ : toujours citer l'hypothèse de masse minimale. L'histoire S3 est une reconstruction, pas la courbe de Trinca. Pour θ★, couper la réionisation dans CLASS (sinon H₀ est décalé de 1). Ce tour ne teste pas la VCG et ne concerne pas la matière noire. Sections 3 à 40 de la note gelées par empreinte.

17. **V45 :** le test Cassini (script 27) porte sur μ₂D en QUMOND **non filtré** (ξ → 0) : verdict EXCLU, Q₂ = 3,6 × 10⁻²⁶ s⁻² (g_ext = 2,32 × 10⁻¹⁰, a₀ gelé), soit 19σ de la borne de Park et al. (2026). Ne pas le présenter comme un résultat sur le cadre filtré de la V38.3 (ξ ≥ 5,2 kau, non recalculé ici), ni comme propre à μ₂D : la loi RAR/McGaugh donne un excès comparable. La queue exponentielle de μ₂D protège Saturne (déviation radiale nulle) mais pas Q₂, fixé par la zone de transition. Sections 1 à 8 de la Note V45 gelées par empreinte.

---

## 4. Architecture du dépôt

```text
vcg-theory/
├── CLAUDE.md                                   # Ce briefing (lu automatiquement par Claude Code)
├── README.md                                   # Vitrine scientifique internationale (anglais)
├── CITATION.cff                                # Métadonnées de citation GitHub/académique
├── LICENSE                                     # Licence MIT (Valentin Richaud, 2026)
├── constants.yaml                              # Source unique des constantes V38.3
├── requirements.txt                            # numpy, scipy, matplotlib, pyyaml
├── run_all.py                                  # Suite V11.1, suite V38.3, tests, export JSON
├── .github/workflows/ci.yml                    # Intégration continue GitHub Actions
├── docs/
│   ├── SYNTHESE_V38.3_FR.md                    # Synthèse actuelle (français)
│   ├── REGISTRE_CORRECTIONS_V30_V38.3.md       # Errata V30.0 -> V38.3
│   ├── notes/                                  # Archive des notes V36.1 -> V38.2 (PDF) et leur statut
├── archive/v11.1/                              # scripts 01-05, vcg_constants, test_suite, docs V11.1, figures
├── data/sparc/                                 # copie vérifiée de SPARC (rotmod + table 1)
├── notes/reflexions_v41/                       # 8 notes de réflexion théorique post-V41 (exploratoires)
├── vcg_suite_v40_2.py                          # Point d'entrée V40.2 (blocs B1 à B6, evaluate_sparc_directory)
├── tests/test_vcg_v40_2.py, test_repo_integrity.py  # pytest : calculs, SPARC réel, doublons, liens
├── HISTORY_V1_V40_2.md                         # chronologie, errata, 10 classes fermées
├── V41_SHA256SUMS.txt                          # Empreintes SHA-256 des fichiers gelés V41 (protocole, script 11, test)
├── V41B_SHA256SUMS.txt                         # Empreintes de l'amendement B (texte, script 14, test, contrôle gelé)
├── docs/PROTOCOL_V41_AMENDMENT_B.md            # Amendement B : loi stable H_B gelée, sources élargies, règle de décision
├── docs/PREPRINT_VCG_SYNTHESIS.md              # Ébauche du préprint unique (6 sections de la Note 8)
├── docs/NOTE_V42_ACTION_SELLE1.md              # Note V42 : action du Selle 1, dictionnaire khronométrique, stabilité, lois stables
├── docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md     # Note V43 : matière et énergie noires fin 2026, place de la VCG, couloir de c₂
├── data/literature/dark_sector_2026.yaml      # Valeurs publiées (avec source, non recalculées) lues par le script 15
├── docs/NOTE_V44_PARIS_CHIFFRES.md            # Note V44 : paris de Claude (avis), prédictions horodatées (e412c4c), calculs 16 et 17
├── docs/recueils/                              # Recueil des Notes V46-V50 (PDF archivé tel quel, non recalculé) et sa liste de corrections
├── docs/NOTE_V45_CASSINI_Q2.md                 # Note V45 : test pré-enregistré de μ₂D contre Cassini (sections 1-8 gelées par empreinte), verdict EXCLU en QUMOND non filtré
├── patches/                                    # Correctif de CLASS v3.4.5 pour c₂ (tour 11) et mode d'emploi
├── data/literature/paris_v44.yaml             # Moster 2013, Dutton et Macciò 2014, Planck 2018 (σ₈, n_s), DESI : lus par 16 et 17
├── archive/notes_historiques/                  # 111 PDF historiques V1-V40.2 (ne pas lire en entrée)
├── results/AUDIT_GLOBAL_V1_V40_2.md            # Bilan global (lanceur : scripts/audit_all_v1_v40_2.py)
├── scripts/
│   ├── 07_audit_v38.py                         # Équation filtrée : Q2, binaires, SPARC, poussière, quench, trou noir
│   ├── 08_verification_v38_3.py                # Formules fermées, recoupées avec 07
│   ├── 09_verification_v40_2.py, vcg_checks.py # Extension V40.2 (Q2 avec le facteur 1/15)
│   ├── verify_notes_v41.py                     # Recalcule les 33 chiffres des Notes 5-7 -> results/notes_v41_checks.json
│   ├── 13_action_selle1_v42.py                 # Note V42 (≈ 1 min) -> results/action_selle1_v42.json ; tests/test_action_selle1_v42.py
│   ├── 15_dark_sector_v43.py                   # Note V43 (< 10 s) -> results/dark_sector_v43.json ; tests/test_dark_sector_v43.py
│   ├── 16_lcdm_halos_sparc_v44.py              # Note V44 (≈ 10 s) : halos ΛCDM vs lois MOND sur les 62 galaxies du contrôle
│   ├── 17_lambda_anthropique_v44.py            # Note V44 (< 5 s, colossus) : Λ anthropique, mise à l'échelle DESI ; tests/test_paris_v44.py
│   ├── 18_tour2_dc14_v44.py                    # Note V44, tour 2 (≈ 3 min) : DC14, nuisances complètes, évidence de Laplace ; Q qui varie
│   ├── 19_tour3_audit_v44.py                   # Note V44, tour 3 (10-30 min, dynesty, hors audit) : concentration, domaine DC14, échantillonnage emboîté, résidus corrélés
│   ├── 20_tour3_domaine_v44.py                 # Tour 3, section B refaite (≈ 20 min, hors audit) : variante NFW au-dessus de −1,3, évidence par échantillonnage emboîté
│   ├── 21_nested_complet_v44.py                # Tour 3 (≈ 35 min, hors audit) : μ₂D par échantillonnage emboîté sur les 62 galaxies, comparaison sans Laplace
│   ├── 22_tour4_efe_corenfw_v44.py             # Tour 4 (≈ 15 min, hors audit) : EFE, a₀ libre, bulbe séparé, coreNFW et NFW, contrôles à (σ, τ) commun
│   ├── 23_tour5_sidm_cein_v44.py               # Tour 5 (≈ 35 min, hors audit) : SIDM (solveur C sidm_ren2019.c), core-Einasto, a priori EFE en unités de a₀, sous-ensembles
│   ├── 24_tour5_sidm_importance_v44.py         # Tour 5 (≈ 2 h, hors audit) : évidence de SIDM par échantillonnage d'importance, vérifiée sur NFW
│   ├── 25_tour6_gnfw_dc14libre_v44.py          # Tour 6 (≈ 20 min, hors audit) : gNFW, DC14 à X libre, DC14 par échantillonnage emboîté, biais du poids nul de SIDM
│   ├── 26_tour6_controle_tau_v44.py            # Tour 6 (≈ 10 min, hors audit) : gNFW au τ de μ₂D (contrôle ajouté après coup)
│   ├── 27_cassini_q2_qumond_v45.py             # Note V45 (≈ 10 s) : Q2 de μ₂D en QUMOND face à Cassini ; tests/test_cassini_q2.py -> results/cassini_q2_v45.json
│   ├── 27_tour7_yang_diversite_v44.py          # Tour 7 (≈ 30 min, hors audit) : DC14 au τ de μ₂D, SIDM de Yang 2024, diversité, témoin μ₂D
│   ├── 28_tour8_calibration_v44.py             # Tour 8 (≈ 1 h 30, hors audit) : témoins μ₂D purs, avec systématiques, SIDM vrai ; k < 1, σ/m
│   ├── 29_tour9_systematiques_dc14_v44.py      # Tour 9 (≈ 1 h 25, hors audit) : témoins μ₂D + systématiques fortes, témoins DC14 vrai
│   ├── 30_tour9_filtre_xi_v44.py               # Tour 9 (≈ 30 s) : filtre ξ de la V38.3 en QUMOND, filtres locaux F1 et F2, Cassini et α_DR4
│   ├── 31_tour10_recalibre_coupe_v44.py        # Tour 10 (≈ 2 h 30, hors audit) : systématiques recalibrées à τ = 0,042, coupe radiale à 2 R_d
│   ├── 32_tour10_filtre_amas_v44.py            # Tour 10 (≈ 30 s) : ξ minimal et α(s) en QUMOND, Palomar 14, NGC 2419, Segue 1
│   ├── 33_tour11_validation_c2_v44.py          # Tour 11 (≈ 1 min, hors audit, CLASS modifié) : quatre tests du module c₂
│   ├── 34_tour11_entrainement_c2_v44.py        # Tour 11 (≈ 45 min, hors audit) : 321 calculs exacts pour l'émulateur
│   ├── 35_tour11_contraintes_c2_v44.py         # Tour 11 (≈ 1 h 30, hors audit) : chaînes, bornes sur c₂, repondération exacte
│   ├── 36_tour11_robustesse_c2_v44.py          # Tour 11 (≈ 10 min, hors audit) : Δχ² exact, supernovas DES-Dovekie
│   ├── 37_tour12_entrainement_v44.py           # Tour 12 (≈ 1 h 45, hors audit) : 717 calculs exacts, familles (c₂, A_L, Σm_ν) et (w₀, wₐ, Σm_ν)
│   ├── 38_tour12_croissance_v44.py             # Tour 12 (≈ 5 min, hors audit) : ShapeFit de DESI validé contre les chaînes publiques
│   ├── 39_tour12_duel_v44.py                   # Tour 12 (≈ 40 min, hors audit) : neutrinos libres, contrôle A_L, duel c₂ contre w₀wₐ
│   ├── 40_tour12_robustesse_v44.py             # Tour 12 (≈ 5 min, hors audit) : fσ₈ par deux méthodes, bord Σm_ν = 0
│   ├── 41_tour13_entrainement_v44.py           # Tour 13 (≈ 1 h 40, hors audit) : 718 calculs exacts avec τ entre 0,01 et 0,15
│   ├── 42_tour13_kids_v44.py                   # Tour 13 (≈ 20 s) : déclin de 18 % de V_c face au lentillage KiDS, contrôle ΛCDM
│   ├── 43_tour13_tau_v44.py                    # Tour 13 (≈ 25 min, hors audit) : c₂, A_L et w₀wₐ sans polarisation à grande échelle
│   ├── 44_tour14_naines_v44.py                 # Tour 14 (≈ 30 s, hors audit) : six naines sphéroïdales en φ = 1, champ externe, McGaugh, halos φ = 0
│   ├── 45_tour14_kids_concentration_v44.py     # Tour 14 (≈ 4 min, hors audit) : ΛCDM face à KiDS, concentration en nuisance, mélange de masses
│   ├── 46_tour15_regles_v44.py                 # Tour 15 (≈ 30 s, hors audit) : calage des quatre règles de phase, seuils figés
│   ├── 47_tour15_andromede_v44.py              # Tour 15 (≈ 45 s, hors audit) : règles figées appliquées à 34 satellites d'Andromède, évidences φ = 1 et φ = 0
│   ├── 48_tour15_controles_v44.py              # Tour 15 (≈ 1 min 20, hors audit) : contrôles après coup, témoins, calage sans amas globulaires
│   ├── 49_tour16_puissance_v44.py              # Tour 16 (≈ 30 s, hors audit) : puissance du test de R1 sur les naines isolées, dispersions masquées
│   ├── 50_tour16_naines_isolees_v44.py         # Tour 16 (≈ 30 s, hors audit) : R1 à seuils figés sur 13 naines isolées, retrait d'une naine à la fois
│   ├── 51_tour16_marees_v44.py                 # Tour 16 (≈ 20 s, hors audit) : Andromède avec marées dans φ = 0
│   ├── 52_tour16_controles_v44.py              # Tour 16 (≈ 30 s, hors audit) : contrôles après coup, halo à cœur, qualité absolue
│   ├── 53_tour17_modeles_v44.py                # Tour 17 (≈ 30 s, hors audit) : matière noire complète et μ₂D sur la Voie lactée, témoins, dispersions masquées
│   ├── 54_tour17_duel_v44.py                   # Tour 17 (≈ 4 min, hors audit) : le duel, variantes, péricentres, échantillon étendu
│   ├── 55_tour17_controles_v44.py              # Tour 17 (≈ 30 s, hors audit) : contrôles après coup, modèle A sur Andromède et les naines isolées
│   ├── 56_tour18_binaires_modele_v44.py       # Tour 18 (≈ 30 min, hors audit) : modèle des binaires écartées, témoins, vitesses non lues ; code C wb_templates.c
│   ├── 57_tour18_catalogue_dr3_v44.py          # Tour 18 (≈ 10 s, hors audit) : échantillon DR3 tiré du catalogue d'El-Badry (1,4 Go, hors dépôt)
│   ├── 58_tour18_binaires_mesure_v44.py        # Tour 18 (≈ 50 min, hors audit) : mesure sur DR4 et DR3, balayage de ξ, excès par tranche
│   ├── 59_tour18_controles_v44.py              # Tour 18 (≈ 30 min, hors audit) : contrôles après coup, qualité de l'ajustement, analyses publiées
│   ├── 60_tour19_rouges_bleues_v44.py          # Tour 19 (≈ 12 min, hors audit) : lentillage, rouges contre bleues, trois modèles, témoins (option mocks)
│   ├── 61_tour20_trous_noirs_couples_v44.py    # Tour 20 (≈ 3 min, hors audit, CLASS et DESI DR2) : trous noirs couplés, budget, expansion, vieux trous noirs
│   ├── 62_tour19_controles_v44.py              # Tour 19 (≈ 20 s, hors audit) : contrôles après coup, ΛCDM relâché, bleues ou rouges seules
│   ├── tour12_likelihoods.py                   # Tour 12 : croissance (DESI, SDSS) et supernovas DES-Dovekie
│   ├── tour11_likelihoods.py                   # Tour 11 : vraisemblances CMB, lentillage, BAO en numpy, et leurs contrôles
│   ├── 14_run_v41b.py                          # Amendement B (gelé) : --control (n'écrase jamais), --status, --independent DIR --label NOM
│   ├── verify_nogo_bounds.py                   # 10 no-go : recalculé / borne versionnée / documentary_only -> results/nogo_bounds_check.json
│   ├── 08_sparc_sigma0_sio_v40_2.py            # Mesure réelle Sigma_0, S_io, R_d (bootstrap) -> results/sparc_v40_2_real_audit.json
│   ├── 09_sparc_ml_gradient_v40_3.py           # Test V40.3 : gradient de M/L (M1, M2a, M2b, M3) -> results/sparc_v40_3_ml_audit.json
│   ├── mu2d_sparc.py                           # Ajustement mu_2D et pente Sigma_0 sur data/sparc/
│   ├── test_suite_v38.py                       # Tests des nombres V38.3
│   └── 06_sparc_fit.py                         # Ajustement SPARC, utilisé aussi par 07
└── results/
    ├── summary_v38.3.json                      # Résultats des scripts 07 et 08
    └── summary_v11.1.json                      # Résultats des scripts 01 à 06
```

---

## 5. Procédure de vérification et de publication GitHub

```bash
# 1. Vérifier : régénère figures et JSON, puis lance les tests (environ 3 minutes)
pip install -r requirements.txt
python run_all.py

# 2. Publier : une branche, une pull request, puis fusion quand la CI est verte
git checkout -b ma-branche
git add -A
git commit -m "Message clair"
git push -u origin ma-branche
```

## 6. Prochains chantiers scientifiques (si l'utilisateur demande d'aller plus loin)
0. **Trancher la loi du Selle 1 (Note V42) :** l'amendement B (gelé) fixe la règle. Prochaine étape : chercher une source de profils baryoniques séparés hors SPARC (procédure du §6 de l'amendement B), la consigner dans `results/V41B_SOURCES_LOG.csv`, écrire un convertisseur sans calcul de résidu, puis scorer une seule fois. Ensuite seulement, recalculer les chiffres V38.3 qui dépendent de a₀ et de c_s.
1. **Écrire la règle de phase, puis la bascule complète :** un critère calculable sans connaître les vitesses observées, le lagrangien du couple (φ, Φ₀), le terme d'expulsion, la vitesse de la paroi. C'est la priorité depuis le tour 14. Tour 15 : aucune règle à deux seuils n'est utile. Tour 16 : R1 sur 13 naines isolées, sans verdict. Il faut d'autres naines isolées sans gaz, et surtout un mécanisme.
2. **Simuler l'Amas du Boulet** avec le champ complexe, et définir le temps privilégié là où Φ₀ = 0.
3. **Refaire les fusions de galaxies et les satellites** avec a₀ = 0,77 × 10⁻¹⁰ m/s² et une poussière qui met 1,5 à 2,2 milliards d'années à retomber.
4. **Phase des galaxies rouges (tour 19) :** le lentillage préfère φ = 1 pour les rouges isolées aussi, contre l'hypothèse de calage des tours 15 et 16. À trancher par l'auteur. **Déclin de 18 % face à KiDS :** chiffré au tour 13 (Note V44, section 27), sans verdict. Suite : écrire le bord de la bulle depuis l'action, et refaire le contrôle ΛCDM avec la concentration en nuisance.
5. **Tester la fenêtre 8,3–14 kau** sur les données de Gaia DR4, et recalculer Palomar 14. Fait au tour 18 avec une liste publique : fenêtre défavorisée. Suite : refaire le tri des couples depuis l'archive Gaia (accès réseau à demander).
6. **Vérifier la croissance des structures** en φ = 0 : la partie linéaire et c₂ sont faites (tour 11, CLASS modifié). Neutrinos libres, A_L et w₀wₐ : faits au tour 12. Reste une simulation.
7. **Halos ΛCDM avec rétroaction :** fait au tour 2 de la Note V44 (DC14 l'emporte). Suite : ajouter l'effet de champ externe aux lois de type MOND et à μ₂D, laisser a₀ libre, puis refaire la comparaison sur des données hors SPARC (amendement B).
