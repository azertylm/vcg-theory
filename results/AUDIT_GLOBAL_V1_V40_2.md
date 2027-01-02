# Audit global V1 → V40.2 + statut V41

Calculs assistés par IA, non relus par des pairs. Rapport généré par `scripts/audit_all_v1_v40_2.py` ; données brutes dans `results/audit_global_v1_v40_2.json`.

- Commit audité : `010bf03309c387d6db517c40bf59dee698b3e4ef` (branche `tour-57`).
- Étapes exécutées : 15 ; réussies : 15 ; en échec : 0.
- `pytest` : {'passed': 330}.

## 0. Inventaire vérifié

| Élément | Présent |
| :--- | :--- |
| `archive/v11.1` | oui |
| `archive/v11.1/TAG_LEGACY_COMMIT.md` | oui |
| `data/sparc` | oui |
| `CORPUS_INTEGRAL_V1_V40_2.md` | oui |
| `HISTORY_V1_V40_2.md` | oui |
| `constants.yaml` | oui |
| `vcg_suite_v40_2.py` | oui |
| `scripts/08_sparc_sigma0_sio_v40_2.py` | oui |
| `scripts/09_sparc_ml_gradient_v40_3.py` | oui |
| `run_all.py` | oui |
| `docs/PROTOCOL_INDEPENDENT_V41.md` | oui |
| `docs/REGISTRE_CORRECTIONS_V30_V38.3.md` | oui |
| `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` | oui |
| `archive/notes_historiques/DEDUPLICATION_LOG.md` | oui |
| `archive/notes_historiques/README.md` | oui |
| `V41_SHA256SUMS.txt` | oui |
| `docs/PREPRINT_VCG_SYNTHESIS.md` | oui |
| `notes/reflexions_v41/README.md` | oui |
| `notes/reflexions_v41/note_vcg_khronon_mecanisme.pdf` | oui |
| `notes/reflexions_v41/note_vcg_caustiques_pression_quantique.pdf` | oui |
| `notes/reflexions_v41/note_vcg_origine_a0_horizon.pdf` | oui |
| `notes/reflexions_v41/note_vcg_04_lentillage_faible.pdf` | oui |
| `notes/reflexions_v41/note_vcg_05_stabilite_trous_noirs.pdf` | oui |
| `notes/reflexions_v41/note_vcg_06_contraintes_locales_ppn.pdf` | oui |
| `notes/reflexions_v41/note_vcg_07_audit_interne_action_sigma_mu.pdf` | oui |
| `notes/reflexions_v41/note_vcg_08_preprint_unique_nettoyage.pdf` | oui |
| `scripts/verify_notes_v41.py` | oui |
| `docs/NOTE_V42_ACTION_SELLE1.md` | oui |
| `scripts/13_action_selle1_v42.py` | oui |
| `tests/test_action_selle1_v42.py` | oui |
| `V41B_SHA256SUMS.txt` | oui |
| `results/V41B_SOURCES_LOG.csv` | oui |
| `docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md` | oui |
| `scripts/15_dark_sector_v43.py` | oui |
| `tests/test_dark_sector_v43.py` | oui |
| `data/literature/dark_sector_2026.yaml` | oui |
| `docs/NOTE_V44_PARIS_CHIFFRES.md` | oui |
| `docs/TOURS_EN.md` | oui |
| `scripts/notes_tours.py` | oui |
| `docs/NOTE_V51_TOUR_01_PARIS_DE_DEPART.md` | oui |
| `docs/NOTE_V52_TOUR_02_HALOS_DC14.md` | oui |
| `docs/NOTE_V53_TOUR_03_AUDIT_DC14.md` | oui |
| `docs/NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md` | oui |
| `docs/NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md` | oui |
| `docs/NOTE_V56_TOUR_06_GNFW.md` | oui |
| `docs/NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md` | oui |
| `docs/NOTE_V58_TOUR_08_CALIBRATION.md` | oui |
| `docs/NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md` | oui |
| `docs/NOTE_V60_TOUR_10_CLOTURE_SPARC.md` | oui |
| `docs/NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md` | oui |
| `docs/NOTE_V62_TOUR_12_NEUTRINOS_AL_W0WA.md` | oui |
| `docs/NOTE_V63_TOUR_13_TAU_KIDS.md` | oui |
| `docs/NOTE_V64_TOUR_14_NAINES_SPHEROIDALES.md` | oui |
| `docs/NOTE_V65_TOUR_15_REGLE_DE_PHASE.md` | oui |
| `docs/NOTE_V66_TOUR_16_NAINES_ISOLEES.md` | oui |
| `docs/NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md` | oui |
| `docs/NOTE_V68_TOUR_18_BINAIRES_GAIA.md` | oui |
| `docs/NOTE_V69_TOUR_19_ROUGES_BLEUES.md` | oui |
| `docs/NOTE_V70_TOUR_20_TROUS_NOIRS_COUPLES.md` | oui |
| `docs/NOTE_V71_TOUR_21_PROFILS_BRUTS.md` | oui |
| `docs/NOTE_V72_TOUR_22_TROIS_ENVIRONNEMENTS.md` | oui |
| `docs/NOTE_V73_TOUR_23_QUELLE_PARTICULE.md` | oui |
| `docs/NOTE_V74_TOUR_24_HORIZON_2035.md` | oui |
| `docs/NOTE_V75_TOUR_25_VCG_REFUTABLE.md` | oui |
| `docs/NOTE_V76_TOUR_26_BORD_DE_LA_BULLE.md` | oui |
| `docs/NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md` | oui |
| `docs/NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md` | oui |
| `docs/NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md` | oui |
| `docs/NOTE_V80_TOUR_30_REGLE_K141_NAINES.md` | oui |
| `docs/NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md` | oui |
| `docs/NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md` | oui |
| `docs/NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md` | oui |
| `docs/NOTE_V84_TOUR_34_BLEUES_SEULES.md` | oui |
| `docs/NOTE_V85_TOUR_35_UNIVERS_SIMULE.md` | oui |
| `docs/NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md` | oui |
| `docs/NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md` | oui |
| `docs/NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md` | oui |
| `docs/NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md` | oui |
| `docs/NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md` | oui |
| `docs/NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md` | oui |
| `docs/NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md` | oui |
| `docs/NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md` | oui |
| `docs/NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md` | oui |
| `docs/NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md` | oui |
| `README_EN.md` | oui |
| `docs/GALERIE.md` | oui |
| `docs/GALLERY_EN.md` | oui |
| `scripts/galerie.py` | oui |
| `docs/README.md` | oui |
| `docs/BILAN.md` | oui |
| `docs/VCG_EN_COURS.md` | oui |
| `docs/DETAILS_TECHNIQUES.md` | oui |
| `scripts/index_notes.py` | oui |
| `scripts/figures_accueil.py` | oui |
| `docs/img/vcg_idee_fr.svg` | oui |
| `docs/img/vcg_idee_en.svg` | oui |
| `docs/img/sparc_loi_fr.png` | oui |
| `docs/img/sparc_loi_en.png` | oui |
| `docs/NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md` | oui |
| `docs/NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md` | oui |
| `docs/NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md` | oui |
| `docs/NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md` | oui |
| `docs/NOTE_V100_TOUR_50_FONCTION_LISSE.md` | oui |
| `docs/NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md` | oui |
| `docs/NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md` | oui |
| `docs/NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md` | oui |
| `docs/NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md` | oui |
| `docs/NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md` | oui |
| `docs/NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md` | oui |
| `docs/NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md` | oui |
| `docs/img/groupes_v98_fr.png` | oui |
| `docs/img/puits_fr.png` | oui |
| `docs/img/puits_en.png` | oui |
| `scripts/16_lcdm_halos_sparc_v44.py` | oui |
| `scripts/17_lambda_anthropique_v44.py` | oui |
| `tests/test_paris_v44.py` | oui |
| `data/literature/paris_v44.yaml` | oui |
| `scripts/18_tour2_dc14_v44.py` | oui |
| `scripts/19_tour3_audit_v44.py` | oui |
| `results/tour3_audit_v44.json` | oui |
| `scripts/20_tour3_domaine_v44.py` | oui |
| `results/tour3_domaine_v44.json` | oui |
| `scripts/21_nested_complet_v44.py` | oui |
| `results/tour3_nested_complet_v44.json` | oui |
| `scripts/22_tour4_efe_corenfw_v44.py` | oui |
| `results/tour4_efe_corenfw_v44.json` | oui |
| `results/tour4_premier_passage_a0_non_converge.json` | oui |
| `scripts/23_tour5_sidm_cein_v44.py` | oui |
| `scripts/sidm_ren2019.c` | oui |
| `results/tour5_sidm_cein_v44.json` | oui |
| `scripts/24_tour5_sidm_importance_v44.py` | oui |
| `results/tour5_sidm_importance_v44.json` | oui |
| `scripts/25_tour6_gnfw_dc14libre_v44.py` | oui |
| `results/tour6_gnfw_dc14libre_v44.json` | oui |
| `scripts/26_tour6_controle_tau_v44.py` | oui |
| `results/tour6_controle_tau_v44.json` | oui |
| `scripts/27_tour7_yang_diversite_v44.py` | oui |
| `results/tour7_yang_diversite_v44.json` | oui |
| `scripts/28_tour8_calibration_v44.py` | oui |
| `results/tour8_calibration_v44.json` | oui |
| `scripts/29_tour9_systematiques_dc14_v44.py` | oui |
| `results/tour9_systematiques_dc14_v44.json` | oui |
| `scripts/30_tour9_filtre_xi_v44.py` | oui |
| `results/tour9_filtre_xi_v44.json` | oui |
| `scripts/31_tour10_recalibre_coupe_v44.py` | oui |
| `results/tour10_recalibre_coupe_v44.json` | oui |
| `scripts/32_tour10_filtre_amas_v44.py` | oui |
| `results/tour10_filtre_amas_v44.json` | oui |
| `patches/README.md` | oui |
| `patches/class_v3.4.5_c2_khronon.patch` | oui |
| `scripts/tour11_likelihoods.py` | oui |
| `results/tour11_vraisemblances_v44.json` | oui |
| `scripts/33_tour11_validation_c2_v44.py` | oui |
| `results/tour11_validation_c2_v44.json` | oui |
| `scripts/34_tour11_entrainement_c2_v44.py` | oui |
| `scripts/35_tour11_contraintes_c2_v44.py` | oui |
| `results/tour11_contraintes_c2_v44.json` | oui |
| `scripts/36_tour11_robustesse_c2_v44.py` | oui |
| `results/tour11_robustesse_c2_v44.json` | oui |
| `scripts/tour12_likelihoods.py` | oui |
| `scripts/37_tour12_entrainement_v44.py` | oui |
| `scripts/38_tour12_croissance_v44.py` | oui |
| `results/tour12_croissance_v44.json` | oui |
| `scripts/39_tour12_duel_v44.py` | oui |
| `results/tour12_duel_v44.json` | oui |
| `scripts/40_tour12_robustesse_v44.py` | oui |
| `results/tour12_robustesse_v44.json` | oui |
| `scripts/41_tour13_entrainement_v44.py` | oui |
| `data/literature/mistele2024_vc.csv` | oui |
| `scripts/42_tour13_kids_v44.py` | oui |
| `results/tour13_kids_v44.json` | oui |
| `scripts/43_tour13_tau_v44.py` | oui |
| `results/tour13_tau_v44.json` | oui |
| `scripts/44_tour14_naines_v44.py` | oui |
| `results/tour14_naines_v44.json` | oui |
| `data/literature/lvdb_dsph_v1.1.3.csv` | oui |
| `scripts/45_tour14_kids_concentration_v44.py` | oui |
| `results/tour14_kids_v44.json` | oui |
| `scripts/46_tour15_regles_v44.py` | oui |
| `results/tour15_calage_v44.json` | oui |
| `data/literature/lvdb_gc_harris_v1.1.3.csv` | oui |
| `scripts/47_tour15_andromede_v44.py` | oui |
| `results/tour15_andromede_v44.json` | oui |
| `data/literature/lvdb_m31_v1.1.3.csv` | oui |
| `scripts/48_tour15_controles_v44.py` | oui |
| `results/tour15_controles_v44.json` | oui |
| `scripts/49_tour16_puissance_v44.py` | oui |
| `results/tour16_puissance_v44.json` | oui |
| `data/literature/lvdb_isolated_blind_v1.1.3.csv` | oui |
| `scripts/50_tour16_naines_isolees_v44.py` | oui |
| `results/tour16_naines_isolees_v44.json` | oui |
| `data/literature/lvdb_isolated_v1.1.3.csv` | oui |
| `scripts/51_tour16_marees_v44.py` | oui |
| `results/tour16_marees_v44.json` | oui |
| `scripts/52_tour16_controles_v44.py` | oui |
| `results/tour16_controles_v44.json` | oui |
| `scripts/53_tour17_modeles_v44.py` | oui |
| `results/tour17_temoins_v44.json` | oui |
| `data/literature/lvdb_mw_satellites_blind_v1.1.3.csv` | oui |
| `scripts/54_tour17_duel_v44.py` | oui |
| `results/tour17_duel_v44.json` | oui |
| `data/literature/lvdb_mw_satellites_v1.1.3.csv` | oui |
| `scripts/55_tour17_controles_v44.py` | oui |
| `results/tour17_controles_v44.json` | oui |
| `scripts/wb_templates.c` | oui |
| `scripts/56_tour18_binaires_modele_v44.py` | oui |
| `results/tour18_temoins_v44.json` | oui |
| `data/literature/kadlec2026_gaia_dr4_pairs.npz` | oui |
| `scripts/57_tour18_catalogue_dr3_v44.py` | oui |
| `results/tour18_catalogue_dr3_v44.json` | oui |
| `data/literature/elbadry2021_dr3_pairs.npz` | oui |
| `scripts/58_tour18_binaires_mesure_v44.py` | oui |
| `results/tour18_binaires_v44.json` | oui |
| `scripts/59_tour18_controles_v44.py` | oui |
| `results/tour18_controles_v44.json` | oui |
| `scripts/60_tour19_rouges_bleues_v44.py` | oui |
| `results/tour19_temoins_v44.json` | oui |
| `results/tour19_rouges_bleues_v44.json` | oui |
| `scripts/61_tour20_trous_noirs_couples_v44.py` | oui |
| `results/tour20_trous_noirs_v44.json` | oui |
| `scripts/62_tour19_controles_v44.py` | oui |
| `results/tour19_controles_v44.json` | oui |
| `scripts/63_tour21_profils_bruts_v44.py` | oui |
| `results/tour21_temoins_v44.json` | oui |
| `results/tour21_profils_bruts_v44.json` | oui |
| `data/literature/brouwer2021_types.npz` | oui |
| `data/literature/li2026_delta_sigma.npz` | oui |
| `scripts/64_tour21_controles_v44.py` | oui |
| `results/tour21_controles_v44.json` | oui |
| `scripts/65_tour21_covariance_v44.py` | oui |
| `results/tour21_covariance_v44.json` | oui |
| `data/literature/brouwer2021_cov.npz` | oui |
| `scripts/66_tour22_champ_externe_v44.py` | oui |
| `scripts/67_tour22_controles_v44.py` | oui |
| `data/literature/li2026_cross_correlation.npz` | oui |
| `results/tour22_champ_externe_v44.json` | oui |
| `results/tour22_temoins_v44.json` | oui |
| `results/tour22_controles_v44.json` | oui |
| `scripts/68_tour23_particules_v44.py` | oui |
| `scripts/69_tour23_controles_v44.py` | oui |
| `data/literature/particles_2026.npz` | oui |
| `results/tour23_particules_v44.json` | oui |
| `results/tour23_controles_v44.json` | oui |
| `scripts/70_tour24_projections_v44.py` | oui |
| `scripts/71_tour24_controles_v44.py` | oui |
| `data/literature/projections_2035.npz` | oui |
| `data/literature/projections_later.npz` | oui |
| `results/tour24_projections_v44.json` | oui |
| `results/tour24_controles_v44.json` | oui |
| `results/tour25_controles_v44.json` | oui |
| `results/tour25_puissance_v44.json` | oui |
| `results/tour25_controles_apres_coup_v44.json` | oui |
| `results/tour26_controles_v44.json` | oui |
| `results/tour26_bulle_v44.json` | oui |
| `results/tour26_controles_apres_coup_v44.json` | oui |
| `results/tour27_controles_v44.json` | oui |
| `results/tour27_energie_bulle_v44.json` | oui |
| `results/tour27_controles_apres_coup_v44.json` | oui |
| `results/tour28_controles_v78.json` | oui |
| `results/tour28_paires_v78.json` | oui |
| `results/tour28_controles_apres_coup_v78.json` | oui |
| `scripts/78_tour28_paires_v78.py` | oui |
| `scripts/79_tour28_controles_v78.py` | oui |
| `tests/test_paris_v78.py` | oui |
| `results/tour29_controles_v79.json` | oui |
| `results/tour29_paire_ou_double_v79.json` | oui |
| `results/tour29_controles_apres_coup_v79.json` | oui |
| `scripts/80_tour29_paire_ou_double_v79.py` | oui |
| `scripts/81_tour29_controles_v79.py` | oui |
| `tests/test_paris_v79.py` | oui |
| `results/tour30_controles_v80.json` | oui |
| `results/tour30_phases_v80.json` | oui |
| `results/tour30_verdict_v80.json` | oui |
| `results/tour30_controles_apres_coup_v80.json` | oui |
| `scripts/82_tour30_phases_v80.py` | oui |
| `scripts/83_tour30_verdict_v80.py` | oui |
| `scripts/84_tour30_controles_v80.py` | oui |
| `tests/test_paris_v80.py` | oui |
| `results/tour31_controles_v81.json` | oui |
| `results/tour31_kids_v81.json` | oui |
| `results/tour31_desi_v81.json` | oui |
| `results/tour31_controles_apres_coup_v81.json` | oui |
| `data/literature/shao2026_desi.npz` | oui |
| `data/literature/halo_abundance_tinker.npz` | oui |
| `scripts/85_tour31_pente_v81.py` | oui |
| `scripts/86_tour31_controles_v81.py` | oui |
| `tests/test_paris_v81.py` | oui |
| `results/tour32_controles_v82.json` | oui |
| `results/tour32_gaz_chaud_v82.json` | oui |
| `results/tour32_controles_apres_coup_v82.json` | oui |
| `scripts/87_tour32_gaz_chaud_v82.py` | oui |
| `scripts/88_tour32_controles_v82.py` | oui |
| `tests/test_paris_v82.py` | oui |
| `results/tour33_controles_v83.json` | oui |
| `results/tour33_concentration_v83.json` | oui |
| `results/tour33_controles_apres_coup_v83.json` | oui |
| `scripts/89_tour33_concentration_v83.py` | oui |
| `scripts/90_tour33_controles_v83.py` | oui |
| `tests/test_paris_v83.py` | oui |
| `results/tour34_controles_v84.json` | oui |
| `results/tour34_bleues_v84.json` | oui |
| `results/tour34_controles_apres_coup_v84.json` | oui |
| `scripts/91_tour34_bleues_v84.py` | oui |
| `scripts/92_tour34_controles_v84.py` | oui |
| `tests/test_paris_v84.py` | oui |
| `data/literature/mice2_isolated.npz` | oui |
| `results/tour35_controles_v85.json` | oui |
| `results/tour35_mice_v85.json` | oui |
| `results/tour35_controles_apres_coup_v85.json` | oui |
| `scripts/93_tour35_mice_v85.py` | oui |
| `scripts/94_tour35_controles_v85.py` | oui |
| `tests/test_paris_v85.py` | oui |
| `results/tour36_controles_v86.json` | oui |
| `results/tour36_regle_action_v86.json` | oui |
| `results/tour36_controles_apres_coup_v86.json` | oui |
| `scripts/95_tour36_regle_action_v86.py` | oui |
| `scripts/96_tour36_controles_v86.py` | oui |
| `scripts/piston_v86.c` | oui |
| `tests/test_paris_v86.py` | oui |
| `results/tour37_controles_v87.json` | oui |
| `results/tour37_elan_v87.json` | oui |
| `results/tour37_controles_apres_coup_v87.json` | oui |
| `scripts/97_tour37_elan_v87.py` | oui |
| `scripts/98_tour37_controles_v87.py` | oui |
| `tests/test_paris_v87.py` | oui |
| `data/literature/highz_a0.npz` | oui |
| `results/tour38_controles_v88.json` | oui |
| `results/tour38_inertie_v88.json` | oui |
| `results/tour38_controles_apres_coup_v88.json` | oui |
| `scripts/99_tour38_inertie_v88.py` | oui |
| `scripts/100_tour38_controles_v88.py` | oui |
| `tests/test_paris_v88.py` | oui |
| `results/tour39_vide_v89.json` | oui |
| `results/tour39_vide_checks_v89.json` | oui |
| `results/tour39_sparc_v89.json` | oui |
| `results/tour39_sparc_checks_v89.json` | oui |
| `results/tour39_trous_noirs_v89.json` | oui |
| `results/tour39_trous_noirs_checks_v89.json` | oui |
| `results/tour39_controles_v89.json` | oui |
| `scripts/101_tour39_vide_v89.py` | oui |
| `scripts/102_tour39_sparc_v89.py` | oui |
| `scripts/103_tour39_trous_noirs_v89.py` | oui |
| `scripts/104_tour39_controles_v89.py` | oui |
| `tests/test_paris_v89.py` | oui |
| `data/literature/spi_nfw_2022.npz` | oui |
| `results/tour40_bords_v90.json` | oui |
| `results/tour40_bords_checks_v90.json` | oui |
| `results/tour40_mars_v90.json` | oui |
| `results/tour40_mars_checks_v90.json` | oui |
| `results/tour40_bulles_v90.json` | oui |
| `results/tour40_bulles_checks_v90.json` | oui |
| `results/tour40_controles_v90.json` | oui |
| `scripts/105_tour40_hawking_subaru_v90.py` | oui |
| `scripts/106_tour40_mars_v90.py` | oui |
| `scripts/107_tour40_bulles_reliques_v90.py` | oui |
| `scripts/108_tour40_controles_v90.py` | oui |
| `tests/test_paris_v90.py` | oui |
| `results/tour41_capture_v91.json` | oui |
| `results/tour41_capture_checks_v91.json` | oui |
| `results/tour41_naines_v91.json` | oui |
| `results/tour41_naines_checks_v91.json` | oui |
| `results/tour41_controles_v91.json` | oui |
| `scripts/109_tour41_capture_v91.py` | oui |
| `scripts/110_tour41_naines_v91.py` | oui |
| `scripts/111_tour41_controles_v91.py` | oui |
| `tests/test_paris_v91.py` | oui |
| `data/literature/lvdb_mw_faint_dwarfs_v1.1.3.csv` | oui |
| `results/tour42_bulles_v92.json` | oui |
| `results/tour42_bulles_checks_v92.json` | oui |
| `results/tour42_galaxies_v92.json` | oui |
| `results/tour42_galaxies_checks_v92.json` | oui |
| `results/tour42_controles_v92.json` | oui |
| `scripts/112_tour42_bulles_v92.py` | oui |
| `scripts/113_tour42_galaxies_v92.py` | oui |
| `scripts/114_tour42_controles_v92.py` | oui |
| `tests/test_paris_v92.py` | oui |
| `results/tour43_naines_v93.json` | oui |
| `results/tour43_naines_checks_v93.json` | oui |
| `results/tour43_rayons_x_v93.json` | oui |
| `results/tour43_rayons_x_checks_v93.json` | oui |
| `results/tour43_controles_v93.json` | oui |
| `scripts/115_tour43_naines_marees_v93.py` | oui |
| `scripts/116_tour43_rayons_x_v93.py` | oui |
| `scripts/117_tour43_controles_v93.py` | oui |
| `tests/test_paris_v93.py` | oui |
| `data/literature/fermi_dsph_2026.npz` | oui |
| `results/tour44_fermi_v94.json` | oui |
| `results/tour44_fermi_checks_v94.json` | oui |
| `results/tour44_controles_fermi_v94.json` | oui |
| `results/tour44_nicer_sdb_v94.json` | oui |
| `results/tour44_nicer_sdb_checks_v94.json` | oui |
| `results/tour44_controles_v94.json` | oui |
| `scripts/118_tour44_fermi_v94.py` | oui |
| `scripts/119_tour44_controles_fermi_v94.py` | oui |
| `scripts/120_tour44_nicer_sdb_v94.py` | oui |
| `scripts/121_tour44_controles_v94.py` | oui |
| `tests/test_paris_v94.py` | oui |
| `results/tour45_facteurs_j_v95.json` | oui |
| `results/tour45_facteurs_j_checks_v95.json` | oui |
| `results/tour45_catalogue_fermi_v95.json` | oui |
| `results/tour45_sursauts_v95.json` | oui |
| `results/tour45_sursauts_checks_v95.json` | oui |
| `results/tour45_controles_v95.json` | oui |
| `scripts/122_tour45_facteurs_j_v95.py` | oui |
| `scripts/123_tour45_catalogue_fermi_v95.py` | oui |
| `scripts/124_tour45_sursauts_v95.py` | oui |
| `scripts/125_tour45_controles_v95.py` | oui |
| `tests/test_paris_v95.py` | oui |
| `data/literature/marani1999_fig2.csv` | oui |
| `results/tour46_ulysses_v96.json` | oui |
| `results/tour46_ulysses_checks_v96.json` | oui |
| `results/tour46_figure_v96.json` | oui |
| `results/tour46_controles_v96.json` | oui |
| `scripts/126_tour46_ulysses_v96.py` | oui |
| `scripts/127_tour46_figure_v96.py` | oui |
| `scripts/128_tour46_controles_v96.py` | oui |
| `tests/test_paris_v96.py` | oui |
| `scripts/129_tour47_un_champ_v97.py` | oui |
| `scripts/130_tour47_controles_v97.py` | oui |
| `tests/test_paris_v97.py` | oui |
| `scripts/131_tour48_escalier_v98.py` | oui |
| `scripts/132_tour48_profondeur_v98.py` | oui |
| `scripts/133_tour48_controles_v98.py` | oui |
| `tests/test_paris_v98.py` | oui |
| `scripts/134_tour49_nappes_v99.py` | oui |
| `scripts/nappes_v99.c` | oui |
| `scripts/135_tour49_filtre_v99.py` | oui |
| `scripts/136_tour49_masses_v99.py` | oui |
| `scripts/137_tour49_controles_v99.py` | oui |
| `scripts/138_tour49_exemples_publies_v99.py` | oui |
| `scripts/139_tour49_dbi_sans_lineariser_v99.py` | oui |
| `scripts/140_tour49_cmb_khronon_v99.py` | oui |
| `patches/class_v3.4.5_khronon_dbi.patch` | oui |
| `tests/test_paris_v99.py` | oui |
| `scripts/141_tour50_formes_v100.py` | oui |
| `scripts/142_tour50_cosmologie_v100.py` | oui |
| `scripts/143_tour50_controles_v100.py` | oui |
| `scripts/144_tour50_saturation_v100.py` | oui |
| `scripts/145_tour50_recherche_elargie_v100.py` | oui |
| `tests/test_paris_v100.py` | oui |
| `scripts/146_tour51_fonctions_v101.py` | oui |
| `scripts/147_tour51_simulation_v101.py` | oui |
| `scripts/khronon3d_v101.c` | oui |
| `scripts/148_tour51_controles_v101.py` | oui |
| `tests/test_paris_v101.py` | oui |
| `scripts/149_tour52_boites_v102.py` | oui |
| `scripts/150_tour52_coquilles_v102.py` | oui |
| `scripts/shells_v102.c` | oui |
| `scripts/151_tour52_lentillage_v102.py` | oui |
| `scripts/152_tour52_marche_v102.py` | oui |
| `tests/test_paris_v102.py` | oui |
| `scripts/153_tour53_collisions_v103.py` | oui |
| `scripts/shells_v103.c` | oui |
| `scripts/154_tour53_terme_c2_v103.py` | oui |
| `scripts/155_tour53_lentillage_v103.py` | oui |
| `scripts/brake_v103.c` | oui |
| `scripts/156_tour53_figure_v103.py` | oui |
| `tests/test_paris_v103.py` | oui |
| `scripts/157_tour54_dates_v104.py` | oui |
| `scripts/158_tour54_aest_v104.py` | oui |
| `scripts/159_tour54_figure_v104.py` | oui |
| `tests/test_paris_v104.py` | oui |
| `scripts/160_tour55_petit_q0_v105.py` | oui |
| `scripts/161_tour55_figure_v105.py` | oui |
| `tests/test_paris_v105.py` | oui |
| `scripts/162_tour56_superfluide_v106.py` | oui |
| `scripts/163_tour56_controles_v106.py` | oui |
| `scripts/164_tour56_figure_v106.py` | oui |
| `tests/test_paris_v106.py` | oui |
| `scripts/condense_v107.c` | oui |
| `scripts/165_tour57_condensation_v107.py` | oui |
| `scripts/166_tour57_controles_v107.py` | oui |
| `scripts/167_tour57_figure_v107.py` | oui |
| `tests/test_paris_v107.py` | oui |

- PDF du dépôt : 119 = 111 historiques V1–V40.2 (`archive/notes_historiques/`) + 8 notes de réflexion post-V41 (`notes/reflexions_v41/`) ; empreintes SHA-256 distinctes : 119, doublons : 0.
- Fichiers `*_rotmod.dat` dans `data/sparc/` : 175 (SPARC complet : 175 galaxies ; 145 retenues après coupes, 2 696 points).
- Tag `v11.1-legacy` : **absent de GitHub** (proxy HTTP 403) ; hash cible conservé dans `archive/v11.1/TAG_LEGACY_COMMIT.md`. Non tenté ici.

## (i) Contrôles numériques exécutés

| Étape | Commande | Code | Durée (s) | SHA-256 de la sortie |
| :--- | :--- | :-: | -: | :--- |
| verify_nogo_bounds | `scripts/verify_nogo_bounds.py` | 0 | 0.1 | `737ad727d54905ab…` |
| verify_notes_v41 | `scripts/verify_notes_v41.py` | 0 | 0.1 | `3b63b88334e24c57…` |
| action du Selle 1 (V42) | `scripts/13_action_selle1_v42.py` | 0 | 31.3 | `d0529ffeede742ed…` |
| secteur sombre et couloir de c2 (V43) | `scripts/15_dark_sector_v43.py` | 0 | 0.5 | `5e04d69235598472…` |
| halos LCDM sur SPARC (V51) | `scripts/16_lcdm_halos_sparc_v44.py` | 0 | 6.0 | `88bb2af48a22018a…` |
| Lambda anthropique (V51) | `scripts/17_lambda_anthropique_v44.py` | 0 | 0.9 | `c36ad4033ccc9cc5…` |
| tour 2 : DC14 et nuisances (V52) | `scripts/18_tour2_dc14_v44.py` | 0 | 113.5 | `508d16f30545bc52…` |
| amendement B : contrôle (comparaison, sans écriture) | `scripts/14_run_v41b.py --control` | 0 | 1.9 | `ec09ffac8eb06d48…` |
| vcg_suite_v40_2 | `vcg_suite_v40_2.py` | 0 | 1.0 | `d4cdfcd8dae929ec…` |
| audit SPARC Σ₀/S_io (V40.2) | `scripts/08_sparc_sigma0_sio_v40_2.py` | 0 | 2.0 | `d1bb8442f4b2934e…` |
| audit M/L (V40.3) | `scripts/09_sparc_ml_gradient_v40_3.py` | 0 | 45.8 | `b403bb2598d5608f…` |
| vérif. V38.3 | `scripts/08_verification_v38_3.py` | 0 | 0.1 | `24893de34d5f6de7…` |
| vérif. V40.2 | `scripts/09_verification_v40_2.py` | 0 | 0.1 | `7acc9b8b1c0428b0…` |
| run_all | `run_all.py` | 0 | 174.5 | `83d2dc778a30dc47…` |
| pytest | `-m pytest -v --tb=short -p no:cacheprovider` | 0 | 284.2 | `6332e65dfcdf3299…` |

Périmètre numérique (lu dans les JSON régénérés) :

- **SPARC V40.2 réel** : 145 galaxies, 2696 points (a₀ = 0,77e-10).
  - Σ₀ `all_galaxies` / `all_points` : N = 145, pente +0.031 ± 0.026 dex/dex (+1.1σ vs μ₂D, +4.2σ vs ΛCDM).
  - Σ₀ `all_galaxies` / `deep_gbar_lt_3e-11` : N = 125, pente +0.026 ± 0.028 dex/dex (+0.8σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.70` / `all_points` : N = 30, pente +0.103 ± 0.062 dex/dex (+1.6σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.70` / `deep_gbar_lt_3e-11` : N = 30, pente +0.107 ± 0.062 dex/dex (+1.7σ vs μ₂D, +3.7σ vs ΛCDM).
  - Σ₀ `gas_gt_0.75` / `all_points` : N = 26, pente +0.021 ± 0.078 dex/dex (+0.2σ vs μ₂D, +1.9σ vs ΛCDM).
  - Σ₀ `gas_gt_0.75` / `deep_gbar_lt_3e-11` : N = 26, pente +0.021 ± 0.077 dex/dex (+0.2σ vs μ₂D, +1.9σ vs ΛCDM).
  - Σ₀ `precise_distance_TRGB_Cepheid` / `all_points` : N = 37, pente +0.109 ± 0.042 dex/dex (+2.5σ vs μ₂D, +4.4σ vs ΛCDM).
  - Σ₀ `precise_distance_TRGB_Cepheid` / `deep_gbar_lt_3e-11` : N = 32, pente +0.089 ± 0.037 dex/dex (+2.3σ vs μ₂D, +4.5σ vs ΛCDM).
- **V40.3 (gradient M/L)** : 145 galaxies, 2696 points ; sélection C corrigée `max`.
  - M1 : RMS 0.1327 dex ; pente Σ₀ globale +0.031 ± 0.026 ; TRGB/Cépheides +0.109 ± 0.041 (N = 37).
  - M2a : RMS 0.1343 dex ; pente Σ₀ globale -0.029 ± 0.023 ; TRGB/Cépheides +0.047 ± 0.040 (N = 37).
  - M2b : RMS 0.1355 dex ; pente Σ₀ globale -0.014 ± 0.024 ; TRGB/Cépheides +0.069 ± 0.041 (N = 37).
  - M3 : RMS 0.0852 dex ; pente Σ₀ globale +0.039 ± 0.017 ; TRGB/Cépheides +0.089 ± 0.028 (N = 37).
- **Notes 5, 6, 7 (réflexions V41)** : 33/33 chiffres imprimés dans les notes reproduits par `scripts/verify_notes_v41.py` ; cH₀/6 = 1.42 × a₀(dépôt). Les Notes 1–4 et 8 n'ont aucun calcul recalculé.
- **Note V42 (action du Selle 1)** : seuil d'instabilité de μ₂D (plongement khronométrique) x = 2 + √3, g = 2.87e-10 m/s² ; 458 points SPARC sur 2696 au-delà. Loi stable retenue `mcgaugh_stabilisee_stricte` : Δ(−2 ln L) = +0.16 face à McGaugh (μ₂D : +4.21) ; ξ min 5.10 kau (Cassini) et 8.24 kau (Saturne). Choix fait sur SPARC : pas un test.
- **Amendement B (V41), contrôle SPARC de H_B** (gelé, `V41B_SHA256SUMS.txt`) : σ_int 0.1211 (M1) et 0.1225 (M2a) ; μ₂D − H_B = -9.8 (M1) et +6.9 (M2a) : le classement s'inverse avec le M/L. Aucun jeu indépendant scoré.
- Contrôle V41 M1 / MOND_MLS_1.20 : 62 galaxies, 1543 points, biais +0.009 ± 0.013, RMS 0.128.
- Contrôle V41 M1 / MOND_simple_1.20 : 62 galaxies, 1543 points, biais +0.004 ± 0.014, RMS 0.127.
- Contrôle V41 M1 / McGaugh_1.062 : 62 galaxies, 1543 points, biais +0.028 ± 0.014, RMS 0.131.
- Contrôle V41 M1 / mu2D_0.77 : 62 galaxies, 1543 points, biais +0.026 ± 0.014, RMS 0.130.
- Contrôle V41 M2a / MOND_MLS_1.20 : 62 galaxies, 1543 points, biais -0.016 ± 0.014, RMS 0.133.
- Contrôle V41 M2a / MOND_simple_1.20 : 62 galaxies, 1543 points, biais -0.021 ± 0.015, RMS 0.135.
- Contrôle V41 M2a / McGaugh_1.062 : 62 galaxies, 1543 points, biais +0.004 ± 0.015, RMS 0.132.
- Contrôle V41 M2a / mu2D_0.77 : 62 galaxies, 1543 points, biais +0.001 ± 0.015, RMS 0.132.

Réserves :
- La pente Σ₀ de `mu2d_sparc.py` est un estimateur grossier (Υ★ fixes) ; ce n'est pas le test à 4,7σ.
- Le contrôle SPARC V41 (62 galaxies, 1 543 points) est lu depuis `results/v41_independent_results.json`, non relancé.

## (ii) Rétractations et errata archivés

Synthèse factuelle ; les fiches complètes restent dans `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `HISTORY_V1_V40_2.md` (non réécrits).

| Élément | Correction | Statut de vérification |
| :--- | :--- | :--- |
| Q₂ en ξ⁻⁷ (V30.0) | Remplacé par ξ⁻³ | Recalculé (`vcg_checks.py`, bloc B2) |
| Facteur 1/6 de Q₂ (V38.0) | Facteur 1/15 | Recalculé (B2, scripts 08/09) |
| Branche B (3,1–4,1 kau) | Exclue (Cassini) | Recalculé (B2) ; Gaia DR4 : analyse préliminaire non relue |
| a₀ = 0,875e-10 | a₀ = 0,77e-10 m/s² (SPARC) ; accord 1,4 % avec cH_Λ/(2π) retiré | Ajustement recalculé (B5) |
| Quench en 9 Myr | Suspendu ; ≈ 2 Gyr | Non recalculé |
| ln B de V35.2 | Retiré (aucune vraisemblance) | Sans objet |
| Sélection C (V40.3) | `min` → `max` (erratum 18/12/2026) | Corrigé et testé (`tests/test_vcg_v40_3.py`) |
| Notes V38.1 et V38.3 | Absentes du dépôt | Résultats 300–302 et 307–310 **non vérifiés** |

## (iii) 10 no-go théoriques

Catalogue d'obstructions (pas une preuve formelle). Les notes V38.4 → V40.1 ne sont pas dans le dépôt : sauf le n° 10, les nombres sont rapportés, **non recalculés**. Détail et empreintes : `results/nogo_bounds_check.json` (`scripts/verify_nogo_bounds.py`).

- **Recalculé numériquement** : 1 (n° 10).
- **Vérifié par borne ou ratio versionné** (`bound_in_repo`) : 3 (n° 3, 6, 8). Contrôle d'arithmétique sur des nombres déjà rapportés ; la physique de la note n'est pas reproduite.
- **`documentary_only`** : 6 (n° 1, 2, 4, 5, 7, 9). Seule la présence de la fiche est vérifiée.
- Contrôles réussis : 10/10.

| N° | Classe | Obstruction rapportée | Statut | Détail |
| :-: | :--- | :--- | :--- | :--- |
| 1 | VCG expulsion (V38.4) | R_pol = 0,21, énergie 5 fois trop faible | `documentary_only` | non recalculé |
| 2 | VCG-SF une métrique (V38.5) | Double comptage de +0,43 à +0,55 dex | `documentary_only` | non recalculé |
| 3 | VCG-SF disforme (V38.7) | GW170817 ⇒ |α₂| = 3,35e-6, soit 1 675 fois la borne | borne/ratio versionné | implied_bound_alpha2 = 2e-09 (dérivé) |
| 4 | VCG-Uni / AeST-K(Q) (V38.8) | Ly-α : c_s² ≤ 3e-10 ⇒ densité statique ≥ 60 000 fois celle de la Voie lactée | `documentary_only` | non recalculé |
| 5 | Dipolaire BLT/BH (V39.0) | Fantôme, instabilité UV −k²ξ² | `documentary_only` | non recalculé |
| 6 | Verlinde / non-local DEW (V39.1) | Saturne 8,4e6 fois la borne ; z_eq = 545 < z_CMB | borne/ratio versionné | implied_density_g_cm3 = 9.24e-14 (dérivé) |
| 7 | Inertie modifiée (V39.2) | Déficit de lentillage 3,8 fois à 30 kpc, 30,3 fois à 300 kpc | `documentary_only` | non recalculé |
| 8 | Couplage baryon–matière noire (V39.4) | σ/m ≥ 0,126 cm²/g, 126 fois les limites CMB/Ly-α | borne/ratio versionné | implied_limit_cm2_g = 0.001 (dérivé) |
| 9 | Horndeski c_T = c et Palatini (V40.0) | Invariance conforme de Maxwell 4D ; vide Palatini = RG | `documentary_only` | non recalculé |
| 10 | f(T), f(Q), bimétrique (V40.1) | |Q_FLRW(0)| / |Q_gal(a₀)| = 217 fois (**recalculé : 217,0**) | **recalculé** | 217.0 (cible 217.0, tol. 1.0) |

Réserve Lyman-α : en φ = 0 la croissance est newtonienne, donc les bornes Ly-α dérivées en gravité newtonienne s'y appliquent. Points analytiques non recoupés : décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité, verrou A'.

## (iv) Blocage externe V41

Verdict mécanique du protocole gelé : **non concluant** pour LITTLE THINGS et THINGS, faute de profils baryoniques admissibles.

- Oh+2015 (VizieR J/AJ/149/180) : pas de Vgas(r) ni V★(r) ; seulement courbes totales/DM en unités normalisées et masses intégrées.
- de Blok+2008 (J/AJ/136/2648) : absent de VizieR (seul Walter+2008, sans courbes).
- Zenodo 21768240 : Vgas/Vdisk/Vbul uniquement pour SPARC.
- 24 galaxies exclues (18 LITTLE THINGS + 6 THINGS), motif `baryonic_tables_unavailable` (`results/EXCLUSIONS_LOG_V41.csv`).
- Contrôle SPARC (62 galaxies) exécuté ; aucun score sur données indépendantes.
- Test indépendant réel : nécessite une autre source et un amendement B écrit avant tout calcul.
- Amendement B : journal des sources `results/V41B_SOURCES_LOG.csv` (sources examinées, aucune admissible à ce jour).

## (v) Secteur sombre (Note V43)

- La VCG ajoute Λ à la main : w = −1 ; l'énergie de polarisation n'est pas de l'énergie noire (`results/dark_sector_v43.json`).
- Couloir de c₂ : bornes cosmologiques publiées transposées au coin α = β = 0 du khronon ; c₂ canonique en tension. Valeurs publiées : `data/literature/dark_sector_2026.yaml`.


Intégrité des fichiers gelés (SHA-256 avant / après l'audit) :

| Fichier | Inchangé |
| :--- | :-: |
| `docs/PROTOCOL_INDEPENDENT_V41.md` | oui |
| `scripts/11_run_v41_independent.py` | oui |
| `tests/test_v41_protocol.py` | oui |
| `results/EXCLUSIONS_LOG_V41.csv` | oui |
| `results/ZENODO_21768240_INSPECTION.md` | oui |
| `results/V41_INDEPENDENT_REPORT.md` | oui |
| `results/v41_independent_results.json` | oui |
| `docs/PROTOCOL_V41_AMENDMENT_B.md` | oui |
| `scripts/14_run_v41b.py` | oui |
| `tests/test_v41b_protocol.py` | oui |
| `results/v41b_control.json` | oui |
| `results/V41B_CONTROL_REPORT.md` | oui |

## Exclusions et limites

- Scripts V41 10, 11, 12 non relancés (ils réécrivent des fichiers gelés). Le script 14 (amendement B) n'est relancé qu'en mode comparaison : il refuse d'écraser son contrôle gelé.
- Tag `v11.1-legacy` non poussé.
- Les prévisions SNR/Euclid/Gaia restent « non recalculées » ; pour les no-go, seul le n° 10 est recalculé.
