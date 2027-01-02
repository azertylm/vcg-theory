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
- **La bascule φ : 0 → 1 est bloquée (Note V86, tour 36) :** telle que l'action est écrite, la polarisation n'a pas la force de chasser la poussière des galaxies. Il faut changer l'action. Piste conseillée : un seul champ, sans expulsion (Skordis et Złośnik 2021, Blanchet et Skordis 2024). **Testée au tour 47 (Note V97) :** fenêtre étroite, passé des galaxies non résolu, filtre à remettre.
- **La règle de phase :** R_pol est suspendu (V38.4), rien ne le remplace. Aucune loi ne dit d'avance où φ = 1 s'applique (Note V64, section 28). Quatre règles simples testées au tour 15 : aucune n'est utile (section 31). R1 sur des naines isolées au tour 16 : pas de verdict, trop peu de naines sans gaz (section 33). Au tour 17, un modèle de matière noire sans phase fait mieux que R1 sur ces mêmes naines (section 35, contrôle après coup).
- La poussière à un seul flot n'explique pas l'Amas du Boulet. Un champ complexe est proposé, mais rien n'est simulé.
- **Le rayon de la bulle φ = 1.** Le déclin de 18 % de V_c entre 250 et 800 kpc est abandonné (tour 26, section 55) : une fois la poussière conservée, aucune règle testée ne le donne. À la place, une bosse puis un creux de lentillage, testables vers 2035 seulement si le rayon de la bulle est tiré de l'action.
- Le choix de ξ : Branche A (40 pc), ou fenêtre 8,3–14 kau, en tension avec Palomar 14 et défavorisée par les binaires de Gaia DR4 (tour 18, section 37), sans être fermée.
- Les obstructions n° 1, 8 et 9 du catalogue V11.1 visaient des mécanismes voisins du Selle 0 : montrer pourquoi la V38.3 y échappe, effet sur S₈ compris.
- **Énergie noire et c₂ (Note V43) :** la VCG met Λ à la main (w = −1) et n'explique pas l'énergie noire. En cosmologie, c'est le coin α = β = 0 du khronon, où G_cos/G_N = 1/(1 + 3c₂/2). Les bornes publiées (CMB, lentillage, supernovas), transposées, donnaient c₂ ≲ 6,3 × 10⁻⁴ à 2,9 × 10⁻³. **Recalculé au tour 11 (Note V61, section 23)** avec CLASS modifié : c₂ < 5,8 × 10⁻³ à 95 % (PR4 + lentillage + DESI DR2) ; 2 × 10⁻³ est permis. c₂ > 0 est préféré à 2,8σ, à cause de l'écart CMB–DESI ; ce n'est pas propre à la VCG. Neutrinos libres (tour 12, section 25) : 2,2σ seulement.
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
16. **V44, V51 et suivantes : une note par tour, V(50 + tour).** La V44 n'est plus qu'un sommaire ; V51 (tour 1) à V77 (tour 27) contiennent le texte d'origine, inchangé, avec ses numéros de section (1 à 57). Ce sont des avis de Claude (des paris), pas des résultats de la VCG.
    - **Ne jamais modifier le texte des notes V51 à V77** sous le repère : `scripts/notes_tours.py` et `tests/test_paris_v44.py` vérifient leurs empreintes. V45 est le test Cassini, V46 à V50 le recueil de Valentin : ne pas réutiliser ces numéros.
    - **Nouveau tour = nouvelle note :** `docs/NOTE_V113_TOUR_63_SUJET.md` pour le tour 63, avec ses propres sections (1. Protocole, 2. Résultats). Le protocole est poussé et gelé par empreinte avant tout calcul. Ajouter ensuite une ligne au sommaire V44 et à `docs/TOURS_EN.md`, et la fiche du tour dans `docs/claude/FICHES_TOURS.md`. Ne plus rien écrire d'autre dans la V44. **À chaque tour, mettre aussi à jour :** `docs/VCG_EN_COURS.md` (état des pièces, conditions, journal, date), `docs/BILAN.md` si une conclusion change (et ses nombres : prédictions justes, parts), `scripts/index_notes.py` (numéro du tour dans THEMES, puis relancer) et `scripts/galerie.py` (relancer : il relit les scores, les parts et les six conditions ; aucun nombre n'y est tapé à la main). `README.md` et `README_EN.md` restent courts et sans jargon : une phrase au plus par tour, et seulement si l'état de la VCG change.
    - **Les scripts et résultats des tours 1 à 27 gardent leur suffixe `_v44` ;** à partir du tour 28, utiliser le numéro de la note (`_v78`).
    - **⚠️ Les fiches de tous les tours (V51 et suivantes) sont dans `docs/claude/FICHES_TOURS.md`** : résultats, « toujours dire », « ne plus citer », scripts et durées. Ces interdits restent obligatoires. **Avant de citer un tour, de réutiliser son résultat ou de relancer son script, lire sa fiche :** `grep -n "tour 47 " docs/claude/FICHES_TOURS.md`. Ne pas lire le fichier entier.
    - **Où chercher, par sujet :** courbes de rotation SPARC : tours 1 à 10 · c₂, neutrinos, cosmologie : 11 à 13 · naines et satellites : 14, 16, 17, 30 · règles de phase : 15, 27, 30, 36, 47, 48 · étoiles doubles de Gaia : 18 · lentillage KiDS et DESI : 13, 14, 19, 21, 22, 31 à 35 · paires de galaxies : 28, 29 · particules : 23, 24, 44, 45 · réfutabilité, bulle : 25, 26 · trous noirs : 20, 38 à 46 · énergie noire, élan, inertie : 37 à 39 · un seul champ : 47 à 54 · AeST : 54, 55 · superfluide : 56, 57, 60, 61, 62 · lumière contre gaz, spirales qui font loupe : 58 · énergie noire constante ou non, supernovas, DESI : 59.
    - **Interdits qui reviennent souvent :** pas de nouvelle règle de phase sans mécanisme tiré de l'action (moratoire, V81) ; ne plus proposer le bilan d'énergie de la bulle (V80), ni une théorie qui change seulement l'inertie (V89), ni l'expulsion de la poussière comme acquise (V86) ; comparer les modèles sur ΔΣ brut (V71) ; lire une dispersion dans le catalogue, jamais de mémoire (V67) ; vérifier chaque numéro arXiv donné par Gemini (V98) et lui demander un antécédent publié avant d'annoncer une piste comme nouvelle (V96) ; un halo ordinaire passe aussi le critère des étoiles (V106) ; ne plus dire qu'un halo ne se condense pas tout seul (V107).
    - **À la fin d'un tour :** ajouter sa fiche à la fin de `docs/claude/FICHES_TOURS.md`, ses fichiers à `docs/claude/CARTE_DU_DEPOT.md`, et son numéro dans la ligne « par sujet ». **Ne plus ajouter de fiche dans `CLAUDE.md`.**

17. **V45 :** le test Cassini (script 27) porte sur μ₂D en QUMOND **non filtré** (ξ → 0) : verdict EXCLU, Q₂ = 3,6 × 10⁻²⁶ s⁻² (g_ext = 2,32 × 10⁻¹⁰, a₀ gelé), soit 19σ de la borne de Park et al. (2026). Ne pas le présenter comme un résultat sur le cadre filtré de la V38.3 (ξ ≥ 5,2 kau, non recalculé ici), ni comme propre à μ₂D : la loi RAR/McGaugh donne un excès comparable. La queue exponentielle de μ₂D protège Saturne (déviation radiale nulle) mais pas Q₂, fixé par la zone de transition. Sections 1 à 8 de la Note V45 gelées par empreinte.

---

## 4. Architecture du dépôt

Liste complète, fichier par fichier : `docs/claude/CARTE_DU_DEPOT.md` (chercher avec `grep`, ne pas le lire en entier).

- `.claude/agents/` : le Chercheur et le Sceptique (section 5 bis). `docs/claude/` : fiches, carte, débats, message pour Gemini.
- `docs/` : une note par tour (`NOTE_V…`), `VCG_EN_COURS.md` (page vivante), `BILAN.md`, `TOURS_EN.md`, `SYNTHESE_V38.3_FR.md`, galerie et images.
- `scripts/` : un numéro par script, suffixe = note (`_v106`) ; codes C des simulations ; `index_notes.py`, `galerie.py`, `notes_tours.py`.
- `tests/` : pytest ; `test_paris_vNN.py` fige le protocole de chaque tour. `results/` : sorties JSON.
- `data/sparc/`, `data/literature/` : données et valeurs publiées avec leur source. `constants.yaml` : constantes V38.3.
- `patches/` : correctifs de CLASS. `archive/` : V11.1 et PDF historiques (ne pas lire en entrée).
- `V41_SHA256SUMS.txt`, `V41B_SHA256SUMS.txt` : fichiers gelés, à ne jamais modifier.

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

**Règle de publication (1er janvier 2027) : `main` ne reçoit que du travail complet, avec les tests au vert.**
- **Jamais de push direct sur `main`.** Un tour = une branche (`tour-63`). Le protocole gelé, les résultats bruts et les étapes intermédiaires y sont poussés au fur et à mesure : la branche est publique, donc la date du protocole reste vérifiable.
- **Ouvrir la pull request quand le tour est complet** (note, résultats JSON, tests, sommaires). La CI ne tourne que sur les pull requests et sur `main` : les étapes intermédiaires n'envoient donc pas de mail d'échec.
- **Fusionner seulement quand la CI est verte**, avec un commit de fusion (`merge`), jamais `squash` ni `rebase` : ils effaceraient l'ordre « protocole avant calcul ».
- **Nouvelle bibliothèque importée = l'ajouter à `requirements.txt` dans le même commit.** L'oubli de `sympy` au tour 54 a fait échouer toutes les vérifications jusqu'à sa correction.
- **Ne pas relancer un ancien run en échec :** il rejoue l'ancien commit et échouera encore. Corriger, puis pousser.
- Une seule vérification : `.github/workflows/ci.yml`. Ne pas en créer une deuxième qui refait les mêmes tests.

---

## 5 bis. Travailler sans attendre (règle de Valentin, 1er janvier 2027)

**N'attendre personne :** ni Gemini, ni un chercheur, ni Valentin. S'il manque un avis, prendre l'hypothèse la plus prudente, l'écrire dans la note et continuer. Ne s'arrêter que pour une dépense, un mail à envoyer, une suppression ou un accès manquant.

**Deux tours au plus par session** (règle de Valentin, 2 janvier 2027, pour économiser les tokens), l'un après l'autre, chacun sur sa branche créée depuis `main` à jour. Mieux vaut un tour solide que deux tours bâclés : s'arrêter avant si le second n'apporte rien.
- **Ordre :** d'abord la suite du halo superfluide (tours 57, 58, 60 à 62), ensuite une piste nouvelle ou une idée de Valentin, et de temps en temps un sujet choisi par les deux agents.

**Deux agents discutent à chaque tour :** `vcg-chercheur` et `vcg-sceptique` (`.claude/agents/`). Ils ne se parlent pas directement : la session principale transmet chaque message **mot pour mot**, sans le résumer, et garde l'échange dans `docs/claude/debats/TOUR_NN.md`.
1. **Débat 1, avant le calcul :** choisir la question et le test. Puis écrire, pousser et geler le protocole.
2. **Test rapide** de moins de 15 minutes. Échec clair : le publier et passer au tour suivant. Sinon, calcul complet.
3. **Débat 2, après le calcul :** le Sceptique refait le chiffre principal par un autre chemin. Une objection BLOQUANTE se corrige avant de conclure.
4. **Trois échanges au plus par débat** (un message de chacun = un échange). S'ils ne sont pas d'accord, garder la conclusion **la plus prudente**, noter le désaccord dans la note et le soumettre à Gemini.

**L'accord des deux agents n'est pas une preuve :** c'est le même modèle. Écrire « relu par un second agent », jamais « vérifié de façon indépendante ».

**Gemini, le matin :** à la fin de la session, réécrire `docs/claude/POUR_GEMINI.md` : un seul message, compréhensible sans contexte, avec les résultats, les désaccords et 5 questions numérotées au plus.
- Sa réponse est un avis à vérifier, pas une consigne. Une erreur confirmée se corrige dans une note datée ; le protocole gelé ne change jamais.
- Une prédiction de Gemini ne compte dans les scores que si elle a été donnée avant le résultat.

**Calculs longs :** ne pas terminer la réponse tant qu'un calcul tourne, car il peut être arrêté. Enregistrer des résultats intermédiaires.

**Fin de session :** 10 lignes simples par tour (ce qui est montré, ce qui ne l'est pas, la suite), puis le message pour Gemini.

## 6. Prochains chantiers scientifiques (si l'utilisateur demande d'aller plus loin)
0. **Trancher la loi du Selle 1 (Note V42) :** l'amendement B (gelé) fixe la règle. Prochaine étape : chercher une source de profils baryoniques séparés hors SPARC (procédure du §6 de l'amendement B), la consigner dans `results/V41B_SOURCES_LOG.csv`, écrire un convertisseur sans calcul de résidu, puis scorer une seule fois. Ensuite seulement, recalculer les chiffres V38.3 qui dépendent de a₀ et de c_s.
1. **Changer l'action (priorité depuis le tour 36, Note V86).** Toute proposition doit passer ces conditions : φ = 1 sur toute la courbe de SPARC, φ = 0 jusqu'à R₅₀₀ dans les amas, aucune bulle qui s'emballe dans les vides, un bilan d'énergie positif, et une poussière dont on sait où elle va. **Historique des essais (tours 14 à 62) :** en tête de `docs/claude/FICHES_TOURS.md`. **Tour 57 (V107) :** simulé à énergie conservée, le cœur superfluide se forme, mais il n'est assez grand que dans un scénario sur deux (« partielle »), et la force des phonons empêche de supposer le condensat conservé plus de 1 milliard d'années environ. **Tour 58 (V108) :** le test de la lumière sur cinq spirales qui font loupe n'a pas de verdict, faute de mesures (puissance de 42 %) ; ne le refaire qu'avec des cartes complètes de vitesse. **Tour 60 (V110) :** la répulsion constante (pression en densité² ou densité³) est fermée par l'Univers jeune, et la loi publiée en (T/T_c)^(1/4) aussi, à condition que la matière noire existe déjà, avec cette pression, avant z = 15 000 environ. À faire : chercher une cause, tirée d'une action, qui allumerait la répulsion tard (après z = 8 à 25) et la laisserait éteinte avant ; sans cause, ne pas proposer de loi (moratoire V81). Une bascule qui ne regarde que la densité échoue pour les cœurs de 10¹² soleils (complément V110) ; **Tour 61 (V111) :** la loi de température publiée est impossible à l'équilibre (entropie négative), comme toute loi sous p = 0,62 ; au-dessus, pas de verdict ferme. Chercher plutôt un interrupteur qui n'est pas la température. **Tour 62 (V112) :** si toute la matière noire se repousse (loi des auteurs, 6 fois plus hors du condensat), un interrupteur lié au temps est « à la limite » pour les galaxies et les amas, mais il viderait les naines. L'interrupteur doit être éteint dans l'Univers jeune, les petits halos et les naines, et allumé dans les grandes galaxies. À faire : simuler le cas où la matière non condensée sort du condensat (`run_loose` avec la loi complète), et un interrupteur lié à la vitesse de la matière noire, tiré d'une action.
   - **Énergie noire constante ou non (idée de Valentin, tour 59, V109) :** fait. Un pari est gelé. **Quand DESI publiera ses distances de cinq ans (attendues en 2027), le noter une seule fois** avec `scripts/170_tour59_energie_noire_v109.py` et les seuils de la note (9,9 et 6,3), puis appliquer les parts écrites d'avance. Regarder alors quel catalogue de supernovas est utilisé. La VCG n'explique pas l'énergie noire (règle 15).
2. **Simuler l'Amas du Boulet** avec le champ complexe, et définir le temps privilégié là où Φ₀ = 0.
3. **Refaire les fusions de galaxies et les satellites** avec a₀ = 0,77 × 10⁻¹⁰ m/s² et une poussière qui met 1,5 à 2,2 milliards d'années à retomber.
4. **Lentillage par couleur et par masse :** toujours aucun jeu public en table (tour 31). **Phase des galaxies rouges :** la préférence du tour 19 pour φ = 1 ne tient pas sur les profils bruts (tour 21). L'avance de MOND du tour 19 venait surtout de la déprojection des vitesses (section 45). Reste à obtenir les profils bruts par tranche de masse et par type à la fois. **Déclin de 18 % face à KiDS :** chiffré au tour 13 (Note V63, section 27), sans verdict. Abandonné au tour 26 (section 55). Suite : tirer de l'action le rayon de la bulle et ce qui retient la poussière dehors, puis chercher la bosse et le creux dans les profils de lentillage des bleues isolées.
5. **Tester la fenêtre 8,3–14 kau** sur les données de Gaia DR4, et recalculer Palomar 14. Fait au tour 18 avec une liste publique : fenêtre défavorisée. Suite : refaire le tri des couples depuis l'archive Gaia (accès réseau à demander).
6. **Vérifier la croissance des structures** en φ = 0 : la partie linéaire et c₂ sont faites (tour 11, CLASS modifié). Neutrinos libres, A_L et w₀wₐ : faits au tour 12. Reste une simulation.
7. **Halos ΛCDM avec rétroaction :** fait au tour 2 (Note V52) (DC14 l'emporte). Suite : ajouter l'effet de champ externe aux lois de type MOND et à μ₂D, laisser a₀ libre, puis refaire la comparaison sur des données hors SPARC (amendement B).
