# VCG (Gravité Khronométrique Variable) — Résumé canonique (1 page)

**Auteur :** Valentin Richaud (amateur indépendant, hors académie)
**Statut :** Travail exploratoire assisté par IA, non relu par les pairs, aucune découverte revendiquée.
**Code et protocole publics :** [https://github.com/azertylm/vcg-theory](https://github.com/azertylm/vcg-theory)

---

## 1. Hypothèses et objectif
VCG explore l'hypothèse qu'un cadre khronométrique/scalaire puisse relier la dynamique galactique de type MOND et le comportement cosmologique de la matière noire, plutôt que de les opposer. Sur le plan empirique galactique, le travail teste une fonction d'interpolation phénoménologique (`μ2D`) face à la loi de McGaugh et aux profils de halos de matière noire.

## 2. Retraits définitifs et résultats négatifs (V37 – V40.2)
Une part centrale du projet consiste à documenter publiquement ce qui échoue :
- **Audit V37.0 :** retrait définitif d'une ancienne branche exclue par les contraintes Cassini du Système solaire, ainsi que de facteurs de Bayes annoncés sans calcul de vraisemblance complet.
- **Note V38.4 :** réfutation du mécanisme physique proposé (bascule `φ = 1`). La poussée du champ est environ cinq fois trop faible et `0/145` galaxies SPARC testées ne basculent. Ce mécanisme est définitivement abandonné : `μ2D` reste une loi d'ajustement empirique dont l'origine physique reste à établir.
- **Audit V40.2 :** retrait de la revendication SPARC V39, avec comptage corrigé à `139` galaxies.
- **Note V45 (Cassini / `Q2`, pré-enregistrée sur GitHub) :** verdict mécanique **EXCLU** pour `μ2D` prise comme loi QUMOND universelle non filtrée, à `a0 = 0,77 × 10⁻¹⁰ m/s²` gelé. Au champ externe Gaia nominal (`g_ext = 2,32 × 10⁻¹⁰ m/s²`), `Q2 = 3,64 × 10⁻²⁶ s⁻²`, soit `19,3 σ` au-dessus de la borne Cassini de Park (2026) (`13,7 σ` à `24,3 σ` sur `±25 %` de `g_ext` ; `7,8 σ` à `14,1 σ` face à Hees et al. 2014). La queue exponentielle de `μ2D` protège Saturne (déviation radiale nulle), mais `Q2` est fixé par la zone de transition autour de `~8 800 UA` : la loi RAR/McGaugh subit le même excès (`3,39 × 10⁻²⁶ s⁻²`). Ce test n'évalue pas le cadre filtré V38.3 (`ξ ≥ 5,2 kau`), non recalculé ici.

## 3. Méthode, protocole V41 et résultats SPARC, notes V52 à V60 (avec limites)
- **Protocole V41 (pré-enregistré sur GitHub, sans horodatage externe ni DOI) :** définit un test strict à paramètres gelés avant inspection pour les données hors SPARC (`a0 = 0,77 × 10⁻¹⁰ m/s²`, modèle principal `M1` avec `Υ_disk = 0,50` et `Υ_bul = 0,70`). *(État vérifié : les deux CI sont vertes sur `main`, `115` tests pytest réussis, `0` échoué ; la suite de tests gelés V41 est intacte.)*
- **Benchmark comparatif interne sur SPARC (Notes V52 à V60, `62` galaxies de référence — sous-échantillon distinct des comptages V38.4/V40.2) :** en bruit radial corrélé, avec priors `M/L` disque/bulbe séparés :
  - `NFW` et `coreNFW` font statistiquement jeu égal avec `μ2D` et la loi de McGaugh ;
  - `core-Einasto` et `SIDM` dominent en valeur centrale, mais leurs intervalles bootstrap à `95 %` traversent zéro ;
  - seul `DC14` conserve un intervalle à `95 %` entièrement en faveur des halos, concentré sur `5` galaxies extrêmes ;
  - l'ajout d'un effet de champ externe `1D` montre une forte dégénérescence avec `a0`.

## 4. Verdict hors SPARC : NON CONCLUANT
Le test hors SPARC à paramètres gelés (Protocole V41 / Amendement B) est maintenu **NON CONCLUANT**. Faute de profils baryoniques séparés natifs admissibles hors SPARC sans reconstruction fragile, les critères n'ont pas été relâchés. Des demandes de tables natives (`V_gas`, `V_disk`, `V_bulge`) ont été adressées aux auteurs (spirales super-massives 2023 ; échantillon `3,6 µm` / MIGHTEE-HI), avec engagement de consignation en aveugle avant toute lecture (voir `docs/REGISTRE_AMENDEMENT_B.md`).

## 5. Problèmes ouverts et tests de réfutation
- **Verrous théoriques ouverts :** dérivation covariante de `μ` après l'abandon de `φ = 1`, signe de `σ`, limite newtonienne/PPN, spectre CMB/BAO non calculés, amas de galaxies et Amas du Boulet non résolus.
- **Tests de réfutation prioritaires :** (1) limites PPN complètes (`γ, β, α1, α2`), `c_T` et spectre CMB/BAO, non calculables tant qu'aucune action covariante n'est établie (cahier des charges : section 8 de `docs/NOTE_V45_CASSINI_Q2.md`) ; Cassini / `Q2` en QUMOND non filtré est déjà tranché `EXCLU` (Note V45) ; (2) test pré-enregistré hors SPARC sur tables baryoniques natives (Amendement B) ; (3) contraintes empiriques de la courbe de rotation universelle (URC) ; (4) incertitudes du gaz moléculaire à `z ~ 1` (~`0,2 dex`, qui n'expliquent pas à elles seules une hausse de `a0`) .
