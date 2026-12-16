# CLAUDE.md — Briefing Technique & Scientifique pour Claude Code

## 1. Autorisations et rôle de Claude Code
- **Permissions d'écriture autorisées :** tu es explicitement autorisé à créer, modifier, éditer et réorganiser tous les fichiers de ce dépôt, exécuter les scripts Python de vérification (`run_all.py`, `scripts/test_suite.py`), initialiser Git, créer des commits propres et pousser le dépôt sur GitHub (`https://github.com/azertylm/vcg-theory.git`).
- **Auteur du projet :** Valentin Richaud (`contact@alphabette.fr` · GitHub : `azertylm`).
- **Version actuelle du programme :** **VCG V38.3** (16 décembre 2026). La V11.1 (14 décembre 2026) est conservée comme archive.

---

## 2. Comprendre le projet en 2 minutes

Le programme **Vide à Cohérence Gravitationnelle (VCG)**, ou Gravité Khronométrique Variable, ajoute à la Relativité générale un champ de temps, le khronon $\tau$. Un paramètre d'ordre $\varphi$ distingue ses deux phases :

- **Selle 0 ($\varphi = 0$) :** une poussière qui joue le rôle de la matière noire froide (cosmos jeune, amas, grandes elliptiques).
- **Selle 1 ($\varphi = 1$) :** dans les galaxies calmes, la loi fermée $\mu_{2D}(x) = 1 - (1+\sqrt{2x})\,e^{-\sqrt{2x}}$, filtrée sur la longueur de cohérence $\xi$.

L'état à jour est dans `docs/SYNTHESE_V38.3_FR.md`. Les valeurs sont dans `constants.yaml`.

### Ce qui tient (recalculé par `scripts/07_audit_v38.py`)
1. **SPARC :** $a_0 = (0{,}77 \pm 0{,}02) \times 10^{-10}\text{ m/s}^2$, dispersion $0{,}0570\text{ dex}$, $\Delta(-2\ln L) = +4{,}2$ face à McGaugh. Presque jeu égal, pas mieux.
2. **Système solaire :** $Q_2 \simeq GM_\odot\, x_e \mu'(x_e) / (15\,\xi^3)$. Bornes : $5{,}2\text{ kau}$ (Cassini 2026, $2\sigma$) et $8{,}3\text{ kau}$ (densité à Saturne). La Branche A ($\xi = 40\text{ pc}$) passe avec une large marge.
3. **Grand Nuage de Magellan :** avec la vitesse de recul, il n'éteint pas la phase $\varphi = 1$ de la Voie lactée.

### Ce qui reste ouvert
- L'action complète de la bascule $\varphi : 0 \to 1$, avec l'expulsion de la poussière (environ 2 milliards d'années).
- La poussière à un seul flot n'explique pas l'Amas du Boulet. Un champ complexe est proposé, mais rien n'est simulé.
- Le déclin de 18 % du lentillage prévu entre 250 et 800 kpc, face à des données KiDS à peu près plates.
- Le choix de $\xi$ : Branche A (40 pc), ou fenêtre $8{,}3$–$14\text{ kau}$, en tension avec Palomar 14.
- Les obstructions n° 1, 8 et 9 du catalogue V11.1 visaient des mécanismes voisins du Selle 0 : montrer pourquoi la V38.3 y échappe, effet sur $S_8$ compris.

### Archive V11.1
La V11.1 est une autre construction : branche haute 1D, Forme S, catalogue de 23 obstructions. Elle butait sur la croissance des structures à $10$–$50\text{ Mpc}$. Elle garde ses scripts (01 à 06), ses figures et ses quatre documents. Ne pas mélanger ses valeurs ($a_0 = 1{,}20 \times 10^{-10}$, $c_2$, $c_{14}$) avec celles de la V38.3.

---

## 3. Règles strictes d'honnêteté scientifique (À NE JAMAIS ENFREINDRE)

Si tu modifies des documents ou rédiges de nouvelles analyses, tu DOIS respecter ces règles.

**Issues de l'audit V11.1 :**
1. **Ne jamais réintroduire d'affirmations obsolètes ou sur-vendues :** consulter `docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` avant toute rédaction.
2. **Parler de « Catalogue de 23 obstructions »** (pas de « Théorème de la Grande Dichotomie » comme preuve formelle absolue).
3. **Maintenir la réserve Lyman-$\alpha$ :** les fermetures de la V11.1 reposant sur la forêt Lyman-$\alpha$ (fermions, désintégrations tardives, matière noire floue, $a_0(z)$) utilisent des bornes dérivées en gravité newtonienne et devront être recalculées avec croissance MOND. En V38.3, la croissance en $\varphi = 0$ est newtonienne : ces bornes s'y appliquent.
4. **Ne pas affirmer que les neutrinos stériles de $11\text{ eV}$ ($\nu$HDM) sont exclus par SPARC :** le calcul Pauli à saturation maximale est trop sévère ; selon Wittenburg et al. (2023), ils s'accumulent peu dans les galaxies, mais échouent sur la croissance cosmique (Russell et al. 2026 et `scripts/03_growth_and_dynamical_khronon.py`).
5. **RC100 est un indice modeste ($\sim 1{,}2$–$1{,}4\sigma$), pas une confirmation.**
6. **$\xi \approx 79\,100\text{ UA} = (l_0 R_H^2)^{1/3}$ est une coïncidence dimensionnelle**, pas une dérivation ; garder $\xi$ libre dans $[8\,200\text{ UA},\ 90\text{ pc}]$ (sinon Saturne, $Q_2$ et Gaia deviennent inobservables).
7. **Signaler explicitement les points analytiques non recoupés indépendamment :** décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité (Résultat 43), Verrou A'.

**Issues de l'audit V38.3 :**

8. **Une seule source de constantes :** `constants.yaml` pour les scripts 07 et 08. Ne jamais écrire ces valeurs dans un script. Garder le `+` des grands exposants (`1.1e+12`), sinon PyYAML lit du texte.
9. **Un chiffre publié = un script :** tout nombre nouveau du README ou de la synthèse doit sortir de `results/summary_v38.3.json`, ou porter la mention « non recalculé ».
10. **Ne pas réintroduire :** la loi en $\xi^{-7}$, le facteur $1/6$ de $Q_2$, la Branche B à $3{,}1$–$4{,}1\text{ kau}$, $a_0 = 0{,}875$, l'accord à $1{,}4\,\%$ avec $cH_\Lambda/2\pi$, la bascule en 9 millions d'années, les facteurs de Bayes de la V35.2.
11. **La masse du boson du Selle 0 est indéterminée** ($m \ge 2{,}3 \times 10^{-20}\text{ eV}$). La valeur $1{,}6 \times 10^{-25}\text{ eV}$ est $\hbar c/\xi$, une échelle de filtre.
12. **Les notes V38.1 et V38.3 ne sont pas dans le dépôt :** ne pas présenter les Résultats 300–302 et 307–310 comme vérifiés.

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
│   ├── SYNTHESE_SCIENTIFIQUE_V11.1_FR.md       # Archive V11.1
│   ├── LETTER_GREAT_DICHOTOMY_EN.md            # Archive V11.1 (anglais)
│   ├── REGISTRE_CORRECTIONS_V1_V11.1.md        # Errata V1 -> V11.1
│   └── CATALOGUE_OBSTRUCTIONS_23.md            # Archive V11.1
├── scripts/
│   ├── 07_audit_v38.py                         # Équation filtrée : Q2, binaires, SPARC, poussière, quench, trou noir
│   ├── 08_verification_v38_3.py                # Formules fermées, recoupées avec 07
│   ├── test_suite_v38.py                       # Tests des nombres V38.3
│   ├── vcg_constants.py, 01 à 05, test_suite.py  # Archive V11.1
│   └── 06_sparc_fit.py                         # Ajustement SPARC, utilisé aussi par 07
├── figures/                                    # 4 figures de l'archive V11.1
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
1. **Écrire la bascule complète :** lagrangien du couple $(\varphi, \Phi_0)$, terme d'expulsion, vitesse de la paroi.
2. **Simuler l'Amas du Boulet** avec le champ complexe, et définir le temps privilégié là où $\Phi_0 = 0$.
3. **Refaire les fusions de galaxies et les satellites** avec $a_0 = 0{,}77$ et une poussière qui met 1,5 à 2,2 milliards d'années à retomber.
4. **Chiffrer la tension avec KiDS** sur le déclin de 18 %.
5. **Tester la fenêtre $8{,}3$–$14\text{ kau}$** sur les données de Gaia DR4, et recalculer Palomar 14.
6. **Vérifier la croissance des structures** en $\varphi = 0$ avec un code de Boltzmann (CLASS / EFTCAMB), puis une simulation.
