# CLAUDE.md — Briefing Technique & Scientifique pour Claude Code

## 1. Autorisations et rôle de Claude Code
- **Permissions d'écriture autorisées :** tu es explicitement autorisé à créer, modifier, éditer et réorganiser tous les fichiers de ce dépôt, exécuter les scripts Python de vérification (`run_all.py`, `scripts/test_suite.py`), initialiser Git, créer des commits propres et pousser le dépôt sur GitHub (`https://github.com/azertylm/vcg-theory.git`).
- **Auteur du projet :** Valentin Richaud (`contact@alphabette.fr` · GitHub : `azertylm`).
- **Version actuelle du programme :** **VCG V11.1** (14 décembre 2026) — consolidation complète et corrigée de V1.0 à V11.1.

---

## 2. Comprendre le projet en 2 minutes

Le programme **Vide à Cohérence Gravitationnelle (VCG)** explore si la dynamique galactique attribuée à la matière noire (loi de Milgrom / RAR, $a_0 \approx 1{,}20 \times 10^{-10}\text{ m/s}^2$) et l'énergie noire ($\Omega_\Lambda = 0{,}685$, $w = -1$) peuvent émerger d'un milieu quantique hors équilibre remplissant le vide.

### Ce qui tient scientifiquement (socle constructif)
1. **Verrous thermodynamiques (A–D) & Branche haute 1D :** tout milieu à l'équilibre à $T > 0$ ekrante la gravité ($F''(Y) = -\mathrm{Var}(W)/T \le 0$). En revanche, des modes quantiques à deux niveaux suivant adiabatiquement leur **branche haute** (croisements évités de Landau–Zener) produisent un lagrangien convexe. La loi de Tully-Fisher baryonique impose une singularité de van Hove 1D ($\rho(\Delta) \propto \Delta^{-1/2}$). Un ensemble de chaînes 1D ($k=3{,}18, p=4{,}28$) ajuste 2 696 points SPARC (145 galaxies) au même niveau que McGaugh (dispersion résiduelle $0{,}057\text{ dex}$, intrinsèque $0{,}036\text{ dex}$ ; $\Delta\mathrm{AIC}=+2{,}8$, $\Delta\mathrm{BIC}=+14{,}6$ : aucun avantage ; `scripts/06_sparc_fit.py`).
2. **Cohérence spatiale (Forme S khronométrique) :** toute théorie locale ($\xi = 0$) est exclue à $> 20\sigma$ par le quadrupôle solaire $Q_2$ (DE440). En filtrant la 4-accélération sur $\xi \in [8\,200\text{ UA},\ 90\text{ pc}]$ par contrainte elliptique khronométrique $(1 - \xi^2 D_\perp^2)\chi = \ln N$, avec $c_1 + c_3 = 0$ (GW170817, $\eta = 1$) et un petit terme d'éther nu $\alpha_{\rm nu} \le 3 \times 10^{-9}$ (PPN pulsars $|\alpha_2| < 1{,}6 \times 10^{-9}$), la théorie passe le Système solaire, repousse le couplage fort UV ($E_{\rm sc} \sim 3 \times 10^{15}\text{ GeV}$, $p_{\rm sc} \sim 2 \times 10^{12}\text{ GeV}$), protège la branche haute dans les fusions d'astres compacts (GW170817), est techniquement naturelle à 1 boucle pour $c_{14}(0) = 2$, et échappe à Eöt-Wash/Casimir à $l_0 = 88{,}1\,\mu\text{m}$.
3. **Énergie noire ($w = -1$) :** l'énergie de seuil stockée dans le vide donne $\varepsilon_{\rm vac} = (a_0^2 / 8\pi G)\,M_1$ ($M_1 = 61{,}19$ pour $\Omega_\Lambda = 0{,}685$ à $a_0 = 1{,}20 \times 10^{-10}\text{ m/s}^2$). Seul l'ordre de grandeur émerge sans réglage ($0{,}12$–$0{,}28$ selon la forme lisse ; $0{,}685$ par ajout d'une sous-bande UV $\sim 0{,}06$–$0{,}2\%$ à $250\,a_0$).
4. **Vitesse du khronon réconciliée (Correction #6) :** la formule exacte de Blas et al. (2011) $c_s^2 = c_2(2 - c_{14}) / [c_{14}(2 + 3 c_2)]$ avec $c_{14} = 2(1 - \mu)$ donne un khronon **subluminique** aux échelles cosmologiques ($c_s \approx 0{,}01\,c$), et supraluminique dans l'UV ($k\xi \gg 1$, $c_s \sim 1\,400\,c$). La VCG relève donc de la branche $c_s < 1$ de Wen et al. (2026) pour DESI DR2 ($G_{\rm cosmo}/G_N = 0{,}9920 \pm 0{,}0025$) : c'est un indice qualitatif compatible avec $w = -1$, **pas** une mesure directe de $c_2$.

### Ce qui reste ouvert (verrou cosmologique)
- **Catalogue de 23 obstructions (et non un « théorème formel ») :** aucune des 23 pistes testées ne parvient à concilier simultanément SPARC/KiDS, le CMB, les amas/Boulet et la croissance linéaire $(\sigma_8, f\sigma_8)$.
- **Le verrou central est la croissance des structures sur $10$–$50\text{ Mpc}$ :** même avec la dynamique exacte du khronon sur FLRW (qui coupe MOND aux échelles Gpc), l'amplitude sur la bande $\sigma_8$ dépasse $\Lambda$CDM d'un facteur $\sim 1{,}5$–$2{,}2\times$ (baryons DBI) ou $\sim 5$–$12\times$ ($\nu$HDM $11\text{ eV}$).

---

## 3. Règles strictes d'honnêteté scientifique (À NE JAMAIS ENFREINDRE)

Si tu modifies des documents ou rédiges de nouvelles analyses, tu DOIS respecter ces 6 règles issues de l'audit V11.1 :
1. **Ne jamais réintroduire d'affirmations obsolètes ou sur-vendues :** consulter `docs/REGISTRE_CORRECTIONS_V1_V11.1.md` avant toute rédaction.
2. **Parler de « Catalogue de 23 obstructions »** (pas de « Théorème de la Grande Dichotomie » comme preuve formelle absolue).
3. **Maintenir la réserve Lyman-$\alpha$ :** les fermetures reposant sur la forêt Lyman-$\alpha$ (fermions, désintégrations tardives, matière noire floue, $a_0(z)$) utilisent des bornes dérivées en gravité newtonienne et devront être recalculées avec croissance MOND.
4. **Ne pas affirmer que les neutrinos stériles de $11\text{ eV}$ ($\nu$HDM) sont exclus par SPARC :** le calcul Pauli à saturation maximale est trop sévère ; selon Wittenburg et al. (2023), ils s'accumulent peu dans les galaxies, mais échouent sur la croissance cosmique (Russell et al. 2026 et `scripts/03_growth_and_dynamical_khronon.py`).
5. **RC100 est un indice modeste ($\sim 1{,}2$–$1{,}4\sigma$), pas une confirmation.**
6. **$\xi \approx 79\,100\text{ UA} = (l_0 R_H^2)^{1/3}$ est une coïncidence dimensionnelle**, pas une dérivation ; garder $\xi$ libre dans $[8\,200\text{ UA},\ 90\text{ pc}]$ (sinon Saturne, $Q_2$ et Gaia deviennent inobservables).
7. **Signaler explicitement les points analytiques non recoupés indépendamment :** décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité (Résultat 43), Verrou A'.

---

## 4. Architecture du dépôt

```text
vcg-theory/
├── CLAUDE.md                                   # Ce briefing (lu automatiquement par Claude Code)
├── README.md                                   # Vitrine scientifique internationale (anglais)
├── CITATION.cff                                # Métadonnées de citation GitHub/académique
├── LICENSE                                     # Licence MIT (Valentin Richaud, 2026)
├── requirements.txt                            # numpy, scipy, matplotlib
├── run_all.py                                  # Exécute les 5 scripts + tests + export JSON
├── .github/workflows/ci.yml                    # Intégration continue GitHub Actions
├── docs/
│   ├── SYNTHESE_SCIENTIFIQUE_V11.1_FR.md       # Synthèse consolidée V1.0 -> V11.1 (français)
│   ├── LETTER_GREAT_DICHOTOMY_EN.md            # Preprint court révisé V11.1 (anglais)
│   ├── REGISTRE_CORRECTIONS_V1_V11.1.md        # Journal complet des errata V1 -> V11.1
│   └── CATALOGUE_OBSTRUCTIONS_23.md            # Tableau exhaustif des 23 mécanismes testés
├── scripts/
│   ├── vcg_constants.py                        # Constantes physiques & Planck 2018
│   ├── 01_high_branch_and_dark_energy.py       # Spectre 1D, M_1=61.19, RC100 -> fig01
│   ├── 02_form_s_khronon_relativity.py         # Forme S, c_s(k), E_sc/p_sc, 1-loop -> fig02
│   ├── 03_growth_and_dynamical_khronon.py      # Croissance, z_t, a_0(z), khronon FLRW -> fig03
│   ├── 04_obstructions_catalog.py              # Vérification chiffrée des obstructions clés
│   ├── 05_lcdm_euclid_erosita_forecast.py      # LCDM (NFW+2h) vs VCG+eROSITA -> fig04
│   ├── 06_sparc_fit.py                         # Ajustement SPARC galaxie par galaxie
│   └── test_suite.py                           # Tests automatisés vérifiant les invariants V11.1
├── figures/                                    # 4 figures PNG haute résolution générées par run_all.py
└── results/
    └── summary_v11.1.json                      # Résumé numérique structuré généré automatiquement
```

---

## 5. Procédure de vérification et de publication GitHub

```bash
# 1. Vérifier l'environnement et régénérer figures + JSON + tests
pip install -r requirements.txt
python run_all.py

# 2. Initialiser et pousser sur GitHub (compte azertylm)
git init
git add .
git commit -m "Release V11.1: VCG scientific synthesis, reproducibility suite, and CI"
git branch -M main
# Créer le dépôt public vcg-theory si inexistant (via gh CLI ou interface GitHub) :
gh repo create azertylm/vcg-theory --public --source=. --remote=origin --push
# OU si le dépôt existe déjà :
# git remote add origin https://github.com/azertylm/vcg-theory.git
# git push -u origin main
```

## 6. Prochains chantiers scientifiques (si l'utilisateur demande d'aller plus loin)
1. **Recalcul Boltzmann complet (CLASS / EFTCAMB)** de la branche $c_s < 1$ de la Forme S face à Planck + ACT + SPT + DESI DR2.
2. **SPARC (fait, `scripts/06_sparc_fit.py`) :** reste à tester un échantillonnage MCMC complet à la place de l'approximation de Laplace.
3. **Simulation hydrodynamique / Lyman-$\alpha$ sous croissance MOND** pour trancher proprement les 4 familles avec réserve Lyman-$\alpha$.
4. **Analyse du verrou de croissance sur $10$–$50\text{ Mpc}$** (simulation N-corps AQUAL et exploration d'un couplage non linéaire de freinage du khronon).
