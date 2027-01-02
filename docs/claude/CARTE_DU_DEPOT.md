# Carte du dépôt, fichier par fichier

*Sortie de `CLAUDE.md` le 1er janvier 2027. À compléter à chaque tour.*

```text
vcg-theory/
├── docs/claude/                                # Fiches des tours et carte du dépôt, sorties de CLAUDE.md ; débats des agents ; message pour Gemini
├── .claude/agents/                             # vcg-chercheur et vcg-sceptique : les deux agents qui débattent à chaque tour
├── CLAUDE.md                                   # Ce briefing (lu automatiquement par Claude Code)
├── README.md, README_EN.md                     # Accueil : court, sans jargon, français puis anglais
├── docs/VCG_EN_COURS.md                        # Page vivante de la VCG : pièces, équation, cinq conditions, journal ; à mettre à jour à chaque tour
├── docs/BILAN.md                               # Bilan honnête de tout le travail ; à mettre à jour quand un résultat change
├── docs/README.md                              # Toutes les notes par thème, généré par scripts/index_notes.py
├── docs/DETAILS_TECHNIQUES.md                  # Ancien README (V40.2) : mesures, commandes, fichiers
├── docs/img/                                   # Images de l'accueil, dessinées par scripts/figures_accueil.py
├── docs/GALERIE.md, GALLERY_EN.md              # Le projet en 15 images (docs/img/galerie/), pages et images produites par scripts/galerie.py
├── CITATION.cff                                # Métadonnées de citation GitHub/académique
├── LICENSE                                     # Licence MIT (Valentin Richaud, 2026)
├── constants.yaml                              # Source unique des constantes V38.3
├── requirements.txt                            # numpy, scipy, matplotlib, pyyaml, colossus, dynesty, mpmath, sympy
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
├── docs/NOTE_V44_PARIS_CHIFFRES.md            # Sommaire des tours : paris en cours, une ligne par note
├── docs/NOTE_V51_TOUR_01_… à NOTE_V77_TOUR_27_… # Une note par tour, V(50 + tour) ; texte figé par empreinte
├── docs/NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md  # Note V78, tour 28 : deux spirales voisines contre leur somme
├── docs/NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md  # Note V79, tour 29 : une paire contre une galaxie deux fois plus lourde, test à trois piles
├── docs/NOTE_V80_TOUR_30_REGLE_K141_NAINES.md  # Note V80, tour 30 : la règle de phase k = 141 sur 57 naines, échec
├── docs/NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md  # Note V81, tour 31 : pente du lentillage avec la masse, KiDS et DESI
├── docs/NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md  # Note V82, tour 32 : le gaz chaud mesuré et MOND dans les groupes
├── docs/NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md  # Note V83, tour 33 : fuite de l'isolement photométrique et concentration des halos de KiDS
├── docs/NOTE_V84_TOUR_34_BLEUES_SEULES.md      # Note V84, tour 34 : forme de la fuite (satellites de DESI) et galaxies bleues seules
├── docs/NOTE_V85_TOUR_35_UNIVERS_SIMULE.md    # Note V85, tour 35 : l'analyse de KiDS sur l'univers simulé MICE, chapitre clos
├── docs/NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md  # Note V86, tour 36 : la règle de phase contenue dans l'action, expulsion impossible
├── docs/NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md  # Note V87, tour 37 : l'élan du Big Bang et les explosions face à l'énergie noire
├── docs/NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md  # Note V88, tour 38 : le poids de l'inertie et des trous noirs, a₀ contre H(z)
├── docs/NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md  # Note V89, tour 39 : l'inertie née du vide, les trous noirs nés du Big Bang
├── docs/NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md  # Note V90, tour 40 : les trous noirs du Big Bang face aux données publiques
├── docs/NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md  # Note V91, tour 41 : le test de Hubble sur Triangulum II, maillon par maillon
├── docs/NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md  # Note V92, tour 42 : les galaxies naines qui trancheraient, le témoin de James Webb, le facteur 2 des bulles
├── docs/NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md  # Note V93, tour 43 : prévision nettoyée, marées, éclairs de rayons X de SMC X-1, naines blanches
├── docs/NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md  # Note V94, tour 44 : rayons gamma des galaxies naines (Fermi), énigme de NICER, étoiles sdB
├── docs/NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md  # Note V95, tour 45 : l'indice de Fermi avec la matière noire refaite, sursauts gamma vus par deux satellites
├── docs/NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md  # Note V96, tour 46 : sursauts gamma vus par Ulysses et BATSE, données de 1999, blazars derrière deux galaxies
├── docs/NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md  # Note V97, tour 47 : la VCG à un seul champ, la profondeur du puits, les six conditions
├── docs/NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md  # Note V98, tour 48 : l'escalier contre la preuve de Gemini, la règle de la profondeur sur groupes et elliptiques
├── docs/NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md  # Note V99, tour 49 : l'escalier avec de vraies structures, le filtre du Système solaire, le tour 47 corrigé
├── docs/NOTE_V100_TOUR_50_FONCTION_LISSE.md  # Note V100, tour 50 : fonctions lisses à deux étages, forêt Lyman-α, repère privilégié, simulation trop clémente
├── docs/NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md  # Note V101, tour 51 : simulation à trois dimensions, la fonction de Gemini, la poussière piégée
├── docs/NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md  # Note V102, tour 52 : 175 galaxies suivies depuis le Big Bang, la poussière trop agitée, le lentillage faible
├── docs/NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md  # Note V103, tour 53 : terme c₂, collisions dissipatives, frein uniforme, lentillage avec frein
├── docs/NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md  # Note V104, tour 54 : cinq dates de départ, version à un seul champ close, AeST en mouvement lent
├── docs/NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md  # Note V105, tour 55 : AeST avec un petit Q₀, loi de conservation complète, test des pulsars
├── docs/NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md  # Note V106, tour 56 : matière noire superfluide, calme, étoiles, lumière, bilan d'énergie
├── docs/NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md  # Note V107, tour 57 : simulation d'un halo qui se condense, à énergie conservée
├── docs/NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md  # Note V108, tour 58 : la lumière et le gaz dans cinq spirales qui font loupe, pas de verdict
├── docs/NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md  # Note V109, tour 59 : l'énergie noire est-elle constante ? Pari gelé pour 2027, étalonnage des supernovas
├── docs/NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md  # Note V110, tour 60 : la répulsion d'un superfluide dans l'Univers jeune, répulsion constante et loi publiée fermées
├── docs/NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md  # Note V111, tour 61 : la loi de température publiée demande une entropie négative dans l'Univers jeune
├── docs/NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md  # Note V112, tour 62 : toute la matière noire se repousse ; un interrupteur lié au temps est « à la limite »
├── docs/TOURS_EN.md                            # Résumé anglais, une entrée par tour (sorti du README)
├── docs/recueils/                              # Recueil des Notes V46-V50 (PDF archivé tel quel, non recalculé) et sa liste de corrections
├── docs/NOTE_V45_CASSINI_Q2.md                 # Note V45 : test pré-enregistré de μ₂D contre Cassini (sections 1-8 gelées par empreinte), verdict EXCLU en QUMOND non filtré
├── patches/                                    # Correctifs de CLASS v3.4.5 : c₂ (tour 11) et fluide du khronon DBI (tour 49), mode d'emploi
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
│   ├── 16_lcdm_halos_sparc_v44.py              # Note V51, tour 1 (≈ 10 s) : halos ΛCDM vs lois MOND sur les 62 galaxies du contrôle
│   ├── 17_lambda_anthropique_v44.py            # Note V51, tour 1 (< 5 s, colossus) : Λ anthropique, mise à l'échelle DESI ; tests/test_paris_v44.py
│   ├── 18_tour2_dc14_v44.py                    # Note V52, tour 2 (≈ 3 min) : DC14, nuisances complètes, évidence de Laplace ; Q qui varie
│   ├── 19_tour3_audit_v44.py                   # Note V53, tour 3 (10-30 min, dynesty, hors audit) : concentration, domaine DC14, échantillonnage emboîté, résidus corrélés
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
│   ├── 63_tour21_profils_bruts_v44.py          # Tour 21 (≈ 1 min 30, hors audit) : ΔΣ bruts, KiDS par type et DESI spectroscopique (options convert et mocks)
│   ├── 64_tour21_controles_v44.py              # Tour 21 (≈ 5 min, hors audit) : contrôles après coup, dynesty, tableau de Li et al., masse des rouges
│   ├── 65_tour21_covariance_v44.py             # Tour 21, complément (≈ 3 min, hors audit) : covariance publiée de Brouwer 2021, effet de la déprojection (option convert)
│   ├── 66_tour22_champ_externe_v44.py          # Tour 22 (≈ 5 min, hors audit) : champ externe exact de QUMOND, trois environnements ajustés ensemble (options convert et mocks)
│   ├── 67_tour22_controles_v44.py              # Tour 22 (≈ 15 min, hors audit) : contrôles après coup, ordre des champs, tour 21 refait avec la formule exacte
│   ├── 68_tour23_particules_v44.py             # Tour 23 (≈ 3 s, hors audit) : quelle particule ? Part exclue de cinq familles, tirages au hasard (option convert)
│   ├── 69_tour23_controles_v44.py              # Tour 23 (≈ 2 s, hors audit) : contrôles après coup, partage égal, axion aussi testé que le WIMP
│   ├── 70_tour24_projections_v44.py            # Tour 24 (≈ 9 s, hors audit) : chance d'identifier la matière noire d'ici 2035, par famille et par expérience (option convert)
│   ├── 71_tour24_controles_v44.py              # Tour 24 (≈ 2 s, hors audit) : contrôles après coup, tous les projets sans limite de date (option convert)
│   ├── 72_tour25_puissance_v44.py              # Tour 25 (≈ 10 min, hors audit) : quand la VCG sera-t-elle réfutable ? Puissance de quatre signatures (option checks)
│   ├── 73_tour25_controles_v44.py              # Tour 25 (≈ 2 min, hors audit) : contrôles après coup, ce qui cache la VCG, lentillage et satellites ensemble
│   ├── 74_tour26_bulle_v44.py                  # Tour 26 (≈ 10 min, hors audit) : bord de la bulle φ = 1 avec poussière conservée, six règles, KiDS et Li et al., puissance 2035 (option checks)
│   ├── 75_tour26_controles_v44.py              # Tour 26 (≈ 1 min, hors audit) : contrôles après coup, bosse et creux, réglages libres un par un, énergie et temps de chute
│   ├── 76_tour27_energie_bulle_v44.py          # Tour 27 (≈ 6 s, hors audit) : bilan d'énergie de la bulle sur SPARC, elliptiques et amas ; masse apparente négative (option checks)
│   ├── 77_tour27_controles_v44.py              # Tour 27 (≈ 5 s, hors audit) : contrôles après coup, règle au rayon de test, « un et un ne font pas deux »
│   ├── 78_tour28_paires_v78.py                 # Tour 28 (≈ 15 s, hors audit) : lentillage d'une paire contre la somme, fausses paires, puissance (option checks) ; tests/test_paris_v78.py
│   ├── 79_tour28_controles_v78.py              # Tour 28 (≈ 2 min 30, hors audit) : contrôles après coup, échantillon réaliste, paire contre une galaxie deux fois plus lourde
│   ├── 80_tour29_paire_ou_double_v79.py        # Tour 29 (≈ 1 min 10, hors audit) : P / D et trois piles dans les deux sens, trois relations étoiles-halo (option checks) ; tests/test_paris_v79.py
│   ├── 81_tour29_controles_v79.py              # Tour 29 (≈ 4 min, hors audit) : contrôles après coup, largeur en masse, biais d'Eddington, ce qu'il faut améliorer
│   ├── 82_tour30_phases_v80.py                 # Tour 30 (≈ 5 s, hors audit) : phases des 57 naines, sans dispersion (option checks) ; tests/test_paris_v80.py
│   ├── 83_tour30_verdict_v80.py                # Tour 30 (≈ 2 min 10, hors audit) : comparaison aux dispersions, verdict, balayage de k
│   ├── 84_tour30_controles_v80.py              # Tour 30 (≈ 40 s, hors audit) : contrôles après coup, puissance du test, H₀
│   ├── 85_tour31_pente_v81.py                  # Tour 31 (5 et 15 min, hors audit) : pente du lentillage, KiDS puis DESI à l'aveugle (options convert, checks, kids, desi) ; tests/test_paris_v81.py
│   ├── 86_tour31_controles_v81.py              # Tour 31 (≈ 9 min, hors audit) : contrôles après coup, sous-ensembles de masse, gaz chaud, satellites, concentration (option bilan)
│   ├── 87_tour32_gaz_chaud_v82.py               # Tour 32 (≈ 6 min, hors audit) : DESI avec le gaz d'eROSITA et son profil, dix contrôles (option checks) ; tests/test_paris_v82.py
│   ├── 88_tour32_controles_v82.py              # Tour 32 (≈ 6 min, hors audit) : contrôles après coup, KiDS emboîté, gaz fixé, gaz réclamé par MOND
│   ├── 89_tour33_concentration_v83.py          # Tour 33 (≈ 8 min, hors audit) : trois corrections sur KiDS, duel, unité de DESI (option checks, colossus) ; tests/test_paris_v83.py
│   ├── 90_tour33_controles_v83.py              # Tour 33 (≈ 8 min, hors audit) : contrôles après coup, forme de la fuite, puissance
│   ├── 91_tour34_bleues_v84.py                 # Tour 34 (≈ 7 min, hors audit) : pente du signal des satellites, KiDS corrigé, bleues seules (option checks) ; tests/test_paris_v84.py
│   ├── 92_tour34_controles_v84.py              # Tour 34 (≈ 12 min, hors audit) : contrôles après coup, 40 univers fictifs par modèle, mélange de masses, concentration
│   ├── 93_tour35_mice_v85.py                   # Tour 35 (≈ 30 s, hors audit) : KiDS contre MICE2 (options convert et checks) ; tests/test_paris_v85.py
│   ├── 94_tour35_controles_v85.py              # Tour 35 (≈ 2 s, hors audit) : contrôle après coup, part de la fuite simulée dans KiDS
│   ├── 95_tour36_regle_action_v86.py           # Tour 36 (≈ 2 min, gcc, hors audit) : poussée de la polarisation contre pression de la poussière (option checks) ; tests/test_paris_v86.py
│   ├── 96_tour36_controles_v86.py              # Tour 36 (≈ 3 min, gcc, hors audit) : contrôles après coup, autres rayons, emballement, énergie, résolution
│   ├── piston_v86.c                            # Tour 36 : coquilles sphériques repoussées par une paroi
│   ├── 97_tour37_elan_v87.py                   # Tour 37 (≈ 10 s, hors audit) : élan, élan des vides et explosions contre DESI et DES (option checks) ; tests/test_paris_v87.py
│   ├── 98_tour37_controles_v87.py              # Tour 37 (≈ 5 s, hors audit) : contrôles après coup, distances transversales, part à convertir au début
│   ├── 99_tour38_inertie_v88.py                # Tour 38 (≈ 2 min, hors audit) : pesée de l'inertie, a₀ contre H(z) sur RC100, KROSS et MUSE-DARK (options convert et checks) ; tests/test_paris_v88.py
│   ├── 100_tour38_controles_v88.py             # Tour 38 (≈ 20 s, hors audit) : contrôles après coup, erreurs de masse, inertie venue du vide
│   ├── 101_tour39_vide_v89.py                  # Tour 39 (≈ 5 min, hors audit) : orbite exacte en de Sitter, Saturne, étoiles doubles, a₀(z), lumière (options checks et a0z) ; tests/test_paris_v89.py
│   ├── 102_tour39_sparc_v89.py                 # Tour 39 (≈ 8 min, hors audit) : lois du vide face à 149 galaxies de SPARC (option checks)
│   ├── 103_tour39_trous_noirs_v89.py           # Tour 39 (≈ 1 min 20, hors audit) : trous noirs du Big Bang, abondance, voisinage, ondes et LISA (option checks)
│   ├── 104_tour39_controles_v89.py             # Tour 39 (≈ 14 min, hors audit) : contrôles après coup, balayage fin, a_Λ libre, autre filtre
│   ├── 105_tour40_hawking_subaru_v90.py        # Tour 40 (≈ 40 s, hors audit) : lueur de Hawking contre SPI, éclairs de Subaru (options convert et checks) ; tests/test_paris_v90.py
│   ├── 106_tour40_mars_v90.py                  # Tour 40 (≈ 3 min 30, hors audit) : trous noirs et distance Terre–Mars, exclusion de Loeb (option checks)
│   ├── 107_tour40_bulles_reliques_v90.py       # Tour 40 (≈ 6 min 30, hors audit) : changement de phase, ondes et LISA, reliques de Planck (option checks)
│   ├── 108_tour40_controles_v90.py             # Tour 40 (quelques secondes, hors audit) : contrôles après coup
│   ├── 109_tour41_capture_v91.py               # Tour 41 (≈ 5 s, checks 1 min, hors audit) : capture des trous noirs par les étoiles, temps de destruction (option checks) ; tests/test_paris_v91.py
│   ├── 110_tour41_naines_v91.py                # Tour 41 (≈ 5 s, checks 20 s, hors audit) : matière noire de Triangulum II, halo d'Eddington, pentes de dix naines (option checks)
│   ├── 111_tour41_controles_v91.py             # Tour 41 (≈ 10 s, hors audit) : contrôles après coup
│   ├── 112_tour42_bulles_v92.py                # Tour 42 (≈ 15 s, hors audit) : bulles, calcul réécrit de zéro contre le script 107 et la formule publiée (option checks) ; tests/test_paris_v92.py
│   ├── 113_tour42_galaxies_v92.py              # Tour 42 (≈ 20 s, hors audit) : témoin de James Webb, prévision par galaxie naine (option checks)
│   ├── 114_tour42_controles_v92.py             # Tour 42 (≈ 20 s, hors audit) : contrôles après coup, arithmétique de Gemini
│   ├── 115_tour43_naines_marees_v93.py         # Tour 43 (≈ 5 s, hors audit) : galaxies plus sûres, galaxies peut-être vides, marées (option checks) ; tests/test_paris_v93.py
│   ├── 116_tour43_rayons_x_v93.py              # Tour 43 (≈ 10 s, hors audit) : microlentilles en rayons X vers SMC X-1, naines blanches, optique ondulatoire (option checks)
│   ├── 117_tour43_controles_v93.py             # Tour 43 (≈ 10 s, hors audit) : contrôles après coup
│   ├── 118_tour44_fermi_v94.py                 # Tour 44 (≈ 1 min, hors audit) : l'excès de Fermi suit-il la matière noire ? Limites (options convert et checks) ; tests/test_paris_v94.py
│   ├── 119_tour44_controles_fermi_v94.py       # Tour 44 (≈ 1 min, hors audit) : contrôles après coup, galaxies retirées, ciels simulés
│   ├── 120_tour44_nicer_sdb_v94.py             # Tour 44 (≈ 1 min, hors audit) : énigme de NICER, étoiles sdB du Petit Nuage de Magellan (option checks)
│   ├── 121_tour44_controles_v94.py             # Tour 44 (≈ 1 min, hors audit) : contrôles après coup, sensibilité officielle de Rubin, champ encombré
│   ├── 122_tour45_facteurs_j_v95.py            # Tour 45 (≈ 30 s, hors audit) : matière noire des naines faibles refaite, test du tour 44 rejoué (option checks) ; tests/test_paris_v95.py
│   ├── 123_tour45_catalogue_fermi_v95.py       # Tour 45 (hors audit, astropy, catalogues hors dépôt) : sources gamma connues autour de Willman 1 et Carina III
│   ├── 124_tour45_sursauts_v95.py              # Tour 45 (≈ 8 min, hors audit) : sursauts gamma vus par deux satellites (option checks)
│   ├── 125_tour45_controles_v95.py             # Tour 45 (≈ 2 min, hors audit) : contrôles après coup, changements de J au hasard, calibration, sondes lointaines
│   ├── 126_tour46_ulysses_v96.py               # Tour 46 (≈ 6 min, hors audit) : sursauts vus par Ulysses et BATSE, limites sur les trous noirs (option checks) ; tests/test_paris_v96.py
│   ├── 127_tour46_figure_v96.py                # Tour 46 (≈ 3 min, hors audit) : figure 2 de Marani et al. 1999, limite réelle
│   ├── 128_tour46_controles_v96.py             # Tour 46 (≈ 3 min, hors audit) : contrôles après coup, distances, tailles, trois détecteurs, blazars
│   ├── 129_tour47_un_champ_v97.py              # Tour 47 (≈ 8 min, hors audit) : un seul champ, croissance, galaxies au repos, amas (option checks) ; tests/test_paris_v97.py
│   ├── 130_tour47_controles_v97.py             # Tour 47 (≈ 5 min, hors audit) : contrôles après coup, passé des galaxies, marches, profondeur des puits
│   ├── 131_tour48_escalier_v98.py              # Tour 48 (≈ 7 min, hors audit) : fonctions K en escalier, croissance, galaxies à z = 0 à 2, filaments (option checks) ; tests/test_paris_v98.py
│   ├── 132_tour48_profondeur_v98.py            # Tour 48 (≈ 10 s, hors audit) : règle de la profondeur sur 16 groupes et 16 elliptiques (options checks et phases)
│   ├── 133_tour48_controles_v98.py             # Tour 48 (≈ 9 min, hors audit) : contrôles après coup, autres époques, J_Y, groupes avec escalier (option groupes)
│   ├── 134_tour49_nappes_v99.py                # Tour 49 (≈ 45 min, gcc, hors audit) : nappes à une dimension, équation complète, 14 escaliers (option checks) ; tests/test_paris_v99.py
│   ├── nappes_v99.c                            # Tour 49 : résolution de l'équation du khronon sur une grille périodique
│   ├── 135_tour49_filtre_v99.py                # Tour 49 (≈ 5 s, hors audit) : filtre du Système solaire, quatre conditions, petites galaxies
│   ├── 136_tour49_masses_v99.py                # Tour 49 (≈ 5 s, hors audit) : règle de la profondeur avec des masses plus récentes
│   ├── 137_tour49_controles_v99.py             # Tour 49 (≈ 15 min, hors audit) : résolution, bosse sphérique, longueur du filtre (options checks, filtre, tour47)
│   ├── 138_tour49_exemples_publies_v99.py      # Tour 49 (≈ 5 min, hors audit) : les deux exemples publiés sans linéariser (option checks)
│   ├── 139_tour49_dbi_sans_lineariser_v99.py   # Tour 49 (≈ 25 min, hors audit) : la fenêtre du tour 47 sans linéariser (option abords)
│   ├── 140_tour49_cmb_khronon_v99.py           # Tour 49, complément (≈ 2 h, hors audit, CLASS avec patches/class_v3.4.5_khronon_dbi.patch) : fonction DBI face à Planck, lentillage et DESI (options checks et loin)
│   ├── 141_tour50_formes_v100.py               # Tour 50 (≈ 5 min, `recherche` 20 min, hors audit) : fonctions à deux étages, croissance, galaxies, abords (options checks et recherche) ; tests/test_paris_v100.py
│   ├── 142_tour50_cosmologie_v100.py           # Tour 50 (≈ 40 min, hors audit, CLASS modifié) : fond cosmologique et forêt Lyman-α (option checks)
│   ├── 143_tour50_controles_v100.py            # Tour 50 (≈ 15 min, hors audit) : repère privilégié, contrôles, logarithmes (options repere, controles, logarithme)
│   ├── 144_tour50_saturation_v100.py           # Tour 50 (≈ 5 min, hors audit) : après coup, ce que la simulation à une dimension cache
│   ├── 145_tour50_recherche_elargie_v100.py    # Tour 50 (≈ 35 min, hors audit, CLASS modifié) : après coup, 480 autres réglages avec la forêt Lyman-α
│   ├── 146_tour51_fonctions_v101.py            # Tour 51 (≈ 40 min, hors audit, CLASS modifié) : fonction de Gemini et sa famille, épreuves 2 à 5 bis (options checks, recherche, fond) ; tests/test_paris_v101.py
│   ├── 147_tour51_simulation_v101.py           # Tour 51 (≈ 3 h en tout, hors audit, gcc OpenMP) : simulation à trois dimensions (options checks, croissance, petite, fine)
│   ├── khronon3d_v101.c                        # Tour 51 : multigrille non linéaire du khronon, particules (CIC)
│   ├── 148_tour51_controles_v101.py            # Tour 51 (≈ 1 h 30, hors audit) : après coup, poussière piégée avant le mur, abords, σ₈ (options calcul, boite, boite_4mpc, boite_dbi)
│   ├── 149_tour52_boites_v102.py               # Tour 52 (≈ 1 h 40, hors audit, gcc OpenMP) : boîte du tour 51 relue, rapport des puissances R(k, z) (options boite, rapport, fin) ; tests/test_paris_v102.py
│   ├── 150_tour52_coquilles_v102.py            # Tour 52 (≈ 3 h en tout, hors audit, gcc) : 175 galaxies à coquilles sphériques (options checks, variantes, gaz)
│   ├── shells_v102.c                           # Tour 52 : coquilles avec moment cinétique, champ du khronon par Newton
│   ├── 151_tour52_lentillage_v102.py           # Tour 52 (≈ 35 min, hors audit, CLASS, données de DES et KiDS) : lentillage faible (options prepare, checks, joint, controles)
│   ├── 152_tour52_marche_v102.py               # Tour 52 (≈ 10 min, hors audit, CLASS modifié) : hauteur permise de s avant z = 3
│   ├── 153_tour53_collisions_v103.py           # Tour 53 (≈ 4 h en tout, hors audit, gcc) : coquilles avec collisions, 25 galaxies et 12 amas (options checks, controles, uniforme, loin) ; tests/test_paris_v103.py
│   ├── shells_v103.c                           # Tour 53 : collisions dissipatives, frottement contre les atomes, frein uniforme (inclut shells_v102.c)
│   ├── 154_tour53_terme_c2_v103.py             # Tour 53 (≈ 10 s, hors audit, sympy) : instabilité du terme c₂, borne par la croissance
│   ├── 155_tour53_lentillage_v103.py           # Tour 53 (≈ 1 h, hors audit, gcc OpenMP, CLASS, données de DES et KiDS) : lentillage avec frein (options checks, rapport)
│   ├── brake_v103.c                            # Tour 53 : frein vers la vitesse moyenne locale, à trois dimensions
│   ├── 156_tour53_figure_v103.py               # Tour 53 (quelques secondes) : image « tout ou rien »
│   ├── 157_tour54_dates_v104.py                # Tour 54 (≈ 5 h en tout, hors audit, gcc, CLASS) : cinq dates, galaxies et lentillage (options checks, galaxies, rapport, fond, lentillage, freins, petites_echelles, masse) ; tests/test_paris_v104.py
│   ├── 158_tour54_aest_v104.py                 # Tour 54 (≈ 6 min, hors audit, sympy) : AeST en mouvement lent, loi de conservation
│   ├── 159_tour54_figure_v104.py               # Tour 54 (quelques secondes) : image « trop tôt ou trop tard »
│   ├── 160_tour55_petit_q0_v105.py             # Tour 55 (≈ 3 min, hors audit, sympy) : AeST avec un petit Q₀ (options formel et carte) ; tests/test_paris_v105.py
│   ├── 161_tour55_figure_v105.py               # Tour 55 (quelques secondes) : image « la dernière porte »
│   ├── 162_tour56_superfluide_v106.py          # Tour 56 (≈ 16 min, hors audit) : matière noire superfluide (options checks, calme, coeurs) ; tests/test_paris_v106.py
│   ├── 163_tour56_controles_v106.py            # Tour 56 (≈ 3 min, hors audit) : après coup, enveloppe resserrée, supernovas, morcellement, halo ordinaire
│   ├── 164_tour56_figure_v106.py               # Tour 56 (quelques secondes) : image « il faut un apport d'énergie »
│   ├── 165_tour57_condensation_v107.py         # Tour 57 (≈ 45 min en tout, hors audit, gcc) : bilan refait et simulation, deux scénarios (options checks, bilan, simule, complet) ; tests/test_paris_v107.py
│   ├── condense_v107.c                         # Tour 57 : couches en équilibre, condensation, conduction, énergie conservée
│   ├── 166_tour57_controles_v107.py            # Tour 57 (≈ 10 min, hors audit) : après coup, chaleur, durée, halos au hasard, amas, lumière contre étoiles
│   ├── 167_tour57_figure_v107.py               # Tour 57 (quelques secondes) : image « le cœur se forme »
│   ├── 168_tour58_loupes_v108.py               # Tour 58 (≈ 35 min en tout, hors audit) : loupes et rotation (options checks, puissance, puissance_reelle, ajuste, apres_coup) ; tests/test_paris_v108.py
│   ├── 169_tour58_figure_v108.py               # Tour 58 (quelques secondes) : image « pas de verdict »
│   ├── 170_tour59_energie_noire_v109.py        # Tour 59 (≈ 13 min en tout, hors audit, données CobayaSampler) : options checks, pari, marche, tableau, apres_coup, relecture, sachant ; tests/test_paris_v109.py
│   ├── 171_tour59_figure_v109.py               # Tour 59 (quelques secondes) : image « les mêmes supernovas, deux étalonnages »
│   ├── 172_tour60_repulsion_v110.py            # Tour 60 (≈ 1 min en tout, hors audit) : options checks, jeune, draco, pente, apres_coup ; tests/test_paris_v110.py
│   ├── 173_tour60_figure_v110.py               # Tour 60 (quelques secondes) : image « la répulsion ne s'éteint pas assez »
│   ├── 174_tour61_entropie_v111.py             # Tour 61 (quelques secondes, hors audit) : options checks, jeune, sparc, verdict ; tests/test_paris_v111.py
│   ├── 175_tour61_figure_v111.py               # Tour 61 (quelques secondes) : image « éteindre la répulsion par le froid »
│   ├── condense_v112.c                         # Tour 62 : simulation du tour 57 avec la loi complète (inclut condense_v107.c)
│   ├── 176_tour62_tout_se_repousse_v112.py     # Tour 62 (environ 15 min, hors audit, gcc) : options checks, amas, galaxies, verdict, apres, petits ; tests/test_paris_v112.py
│   ├── 177_tour62_figure_v112.py               # Tour 62 (quelques secondes) : image « et si toute la matière noire se repousse ? »
│   ├── notes_tours.py                          # Recolle les notes V51 à V77 et vérifie l'empreinte de l'ancienne V44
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
