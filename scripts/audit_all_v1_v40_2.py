"""Audit global V1 -> V40.2 + statut V41 : lanceur unique (ne pas utiliser python -I).

Exécute séquentiellement les contrôles disponibles, capture codes de sortie, durées et
empreintes SHA-256 des sorties, puis écrit :
  - results/audit_global_v1_v40_2.json  (données brutes)
  - results/AUDIT_GLOBAL_V1_V40_2.md    (rapport en quatre sections)

Ne modifie jamais les fichiers gelés V41 (protocole, EXCLUSIONS_LOG_V41.csv, inspection Zenodo) :
ils sont seulement lus et hachés. Les scripts 10, 11 et 12 (V41) ne sont PAS relancés.

Usage : python scripts/audit_all_v1_v40_2.py [--skip-run-all] [--skip-pytest]
"""
import argparse
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(BASE, "results")
PY = sys.executable

FROZEN = [
    "docs/PROTOCOL_INDEPENDENT_V41.md",
    "scripts/11_run_v41_independent.py",
    "tests/test_v41_protocol.py",
    "results/EXCLUSIONS_LOG_V41.csv",
    "results/ZENODO_21768240_INSPECTION.md",
    "results/V41_INDEPENDENT_REPORT.md",
    "results/v41_independent_results.json",
    "docs/PROTOCOL_V41_AMENDMENT_B.md",
    "scripts/14_run_v41b.py",
    "tests/test_v41b_protocol.py",
    "results/v41b_control.json",
    "results/V41B_CONTROL_REPORT.md",
]
REQUIRED = [
    "archive/v11.1", "archive/v11.1/TAG_LEGACY_COMMIT.md", "data/sparc", "CORPUS_INTEGRAL_V1_V40_2.md",
    "HISTORY_V1_V40_2.md", "constants.yaml", "vcg_suite_v40_2.py", "scripts/08_sparc_sigma0_sio_v40_2.py",
    "scripts/09_sparc_ml_gradient_v40_3.py", "run_all.py", "docs/PROTOCOL_INDEPENDENT_V41.md",
    "docs/REGISTRE_CORRECTIONS_V30_V38.3.md", "archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md",
    "archive/notes_historiques/DEDUPLICATION_LOG.md", "archive/notes_historiques/README.md", "V41_SHA256SUMS.txt", "docs/PREPRINT_VCG_SYNTHESIS.md", "notes/reflexions_v41/README.md", "notes/reflexions_v41/note_vcg_khronon_mecanisme.pdf",
    "notes/reflexions_v41/note_vcg_caustiques_pression_quantique.pdf", "notes/reflexions_v41/note_vcg_origine_a0_horizon.pdf",
    "notes/reflexions_v41/note_vcg_04_lentillage_faible.pdf", "notes/reflexions_v41/note_vcg_05_stabilite_trous_noirs.pdf",
    "notes/reflexions_v41/note_vcg_06_contraintes_locales_ppn.pdf", "notes/reflexions_v41/note_vcg_07_audit_interne_action_sigma_mu.pdf",
    "notes/reflexions_v41/note_vcg_08_preprint_unique_nettoyage.pdf", "scripts/verify_notes_v41.py",
    "docs/NOTE_V42_ACTION_SELLE1.md", "scripts/13_action_selle1_v42.py", "tests/test_action_selle1_v42.py",
    "V41B_SHA256SUMS.txt", "results/V41B_SOURCES_LOG.csv",
    "docs/NOTE_V43_MATIERE_ENERGIE_NOIRES.md", "scripts/15_dark_sector_v43.py", "tests/test_dark_sector_v43.py",
    "data/literature/dark_sector_2026.yaml",
    "docs/NOTE_V44_PARIS_CHIFFRES.md", "docs/TOURS_EN.md", "scripts/notes_tours.py",
    "docs/NOTE_V51_TOUR_01_PARIS_DE_DEPART.md",
    "docs/NOTE_V52_TOUR_02_HALOS_DC14.md",
    "docs/NOTE_V53_TOUR_03_AUDIT_DC14.md",
    "docs/NOTE_V54_TOUR_04_CHAMP_EXTERNE_SPARC.md",
    "docs/NOTE_V55_TOUR_05_SIDM_CORE_EINASTO.md",
    "docs/NOTE_V56_TOUR_06_GNFW.md",
    "docs/NOTE_V57_TOUR_07_SIDM_YANG_DIVERSITE.md",
    "docs/NOTE_V58_TOUR_08_CALIBRATION.md",
    "docs/NOTE_V59_TOUR_09_SYSTEMATIQUES_FILTRE.md",
    "docs/NOTE_V60_TOUR_10_CLOTURE_SPARC.md",
    "docs/NOTE_V61_TOUR_11_ENERGIE_NOIRE_C2.md",
    "docs/NOTE_V62_TOUR_12_NEUTRINOS_AL_W0WA.md",
    "docs/NOTE_V63_TOUR_13_TAU_KIDS.md",
    "docs/NOTE_V64_TOUR_14_NAINES_SPHEROIDALES.md",
    "docs/NOTE_V65_TOUR_15_REGLE_DE_PHASE.md",
    "docs/NOTE_V66_TOUR_16_NAINES_ISOLEES.md",
    "docs/NOTE_V67_TOUR_17_SATELLITES_VOIE_LACTEE.md",
    "docs/NOTE_V68_TOUR_18_BINAIRES_GAIA.md",
    "docs/NOTE_V69_TOUR_19_ROUGES_BLEUES.md",
    "docs/NOTE_V70_TOUR_20_TROUS_NOIRS_COUPLES.md",
    "docs/NOTE_V71_TOUR_21_PROFILS_BRUTS.md",
    "docs/NOTE_V72_TOUR_22_TROIS_ENVIRONNEMENTS.md",
    "docs/NOTE_V73_TOUR_23_QUELLE_PARTICULE.md",
    "docs/NOTE_V74_TOUR_24_HORIZON_2035.md",
    "docs/NOTE_V75_TOUR_25_VCG_REFUTABLE.md",
    "docs/NOTE_V76_TOUR_26_BORD_DE_LA_BULLE.md",
    "docs/NOTE_V77_TOUR_27_ENERGIE_MASSE_INVERSEE.md",
    "docs/NOTE_V78_TOUR_28_PAIRES_DE_GALAXIES.md",
    "docs/NOTE_V79_TOUR_29_PAIRE_OU_GALAXIE_DOUBLE.md",
    "docs/NOTE_V80_TOUR_30_REGLE_K141_NAINES.md",
    "docs/NOTE_V81_TOUR_31_PENTE_DU_LENTILLAGE.md",
    "docs/NOTE_V82_TOUR_32_GAZ_CHAUD_DES_GROUPES.md",
    "docs/NOTE_V83_TOUR_33_CONCENTRATION_DE_KIDS.md",
    "docs/NOTE_V84_TOUR_34_BLEUES_SEULES.md",
    "docs/NOTE_V85_TOUR_35_UNIVERS_SIMULE.md",
    "docs/NOTE_V86_TOUR_36_REGLE_DE_PHASE_DE_L_ACTION.md",
    "docs/NOTE_V87_TOUR_37_ELAN_DU_BIG_BANG.md",
    "docs/NOTE_V88_TOUR_38_INERTIE_ET_POIDS.md",
    "docs/NOTE_V89_TOUR_39_INERTIE_DU_VIDE_ET_TROUS_NOIRS.md",
    "docs/NOTE_V90_TOUR_40_TROUS_NOIRS_DEJA_TESTABLES.md",
    "docs/NOTE_V91_TOUR_41_LE_TEST_DE_HUBBLE.md",
    "docs/NOTE_V92_TOUR_42_QUELLE_GALAXIE_TRANCHERAIT.md",
    "docs/NOTE_V93_TOUR_43_GALAXIES_SURES_ET_RAYONS_X.md",
    "docs/NOTE_V94_TOUR_44_FERMI_ET_LES_PARTICULES.md",
    "docs/NOTE_V95_TOUR_45_WILLMAN_1_ET_SURSAUTS_GAMMA.md",
    "README_EN.md", "docs/GALERIE.md", "docs/GALLERY_EN.md", "scripts/galerie.py", "docs/README.md", "docs/BILAN.md", "docs/VCG_EN_COURS.md", "docs/DETAILS_TECHNIQUES.md", "scripts/index_notes.py", "scripts/figures_accueil.py", "docs/img/vcg_idee_fr.svg", "docs/img/vcg_idee_en.svg", "docs/img/sparc_loi_fr.png", "docs/img/sparc_loi_en.png",
    "docs/NOTE_V96_TOUR_46_ARCHIVES_DES_SONDES.md",
    "docs/NOTE_V97_TOUR_47_UN_SEUL_CHAMP.md", "docs/NOTE_V98_TOUR_48_PREUVE_ET_PROFONDEUR.md", "docs/NOTE_V99_TOUR_49_ESCALIER_REEL_ET_FILTRE.md", "docs/NOTE_V100_TOUR_50_FONCTION_LISSE.md", "docs/NOTE_V101_TOUR_51_TROIS_DIMENSIONS.md", "docs/NOTE_V102_TOUR_52_MOND_SE_FORME_T_IL.md", "docs/NOTE_V103_TOUR_53_CE_QUI_CALME_LA_POUSSIERE.md", "docs/NOTE_V104_TOUR_54_LA_DATE_DE_DEPART.md", "docs/NOTE_V105_TOUR_55_LA_DERNIERE_PORTE.md", "docs/NOTE_V106_TOUR_56_MATIERE_NOIRE_SUPERFLUIDE.md", "docs/NOTE_V107_TOUR_57_UN_HALO_QUI_SE_CONDENSE.md", "docs/NOTE_V108_TOUR_58_LA_LUMIERE_ET_LE_GAZ.md", "docs/NOTE_V109_TOUR_59_L_ENERGIE_NOIRE_EST_ELLE_CONSTANTE.md", "docs/NOTE_V110_TOUR_60_LA_REPULSION_DANS_L_UNIVERS_JEUNE.md", "docs/NOTE_V111_TOUR_61_ETEINDRE_LA_REPULSION_PAR_LE_FROID.md", "docs/NOTE_V112_TOUR_62_ET_SI_TOUT_SE_REPOUSSE.md", "docs/img/groupes_v98_fr.png", "docs/img/puits_fr.png", "docs/img/puits_en.png",
    "scripts/16_lcdm_halos_sparc_v44.py", "scripts/17_lambda_anthropique_v44.py",
    "tests/test_paris_v44.py", "data/literature/paris_v44.yaml", "scripts/18_tour2_dc14_v44.py",
    "scripts/19_tour3_audit_v44.py", "results/tour3_audit_v44.json",
    "scripts/20_tour3_domaine_v44.py", "results/tour3_domaine_v44.json", "scripts/21_nested_complet_v44.py",
    "results/tour3_nested_complet_v44.json", "scripts/22_tour4_efe_corenfw_v44.py", "results/tour4_efe_corenfw_v44.json",
    "results/tour4_premier_passage_a0_non_converge.json", "scripts/23_tour5_sidm_cein_v44.py", "scripts/sidm_ren2019.c",
    "results/tour5_sidm_cein_v44.json", "scripts/24_tour5_sidm_importance_v44.py", "results/tour5_sidm_importance_v44.json",
    "scripts/25_tour6_gnfw_dc14libre_v44.py", "results/tour6_gnfw_dc14libre_v44.json", "scripts/26_tour6_controle_tau_v44.py",
    "results/tour6_controle_tau_v44.json", "scripts/27_tour7_yang_diversite_v44.py", "results/tour7_yang_diversite_v44.json",
    "scripts/28_tour8_calibration_v44.py", "results/tour8_calibration_v44.json",
    "scripts/29_tour9_systematiques_dc14_v44.py", "results/tour9_systematiques_dc14_v44.json",
    "scripts/30_tour9_filtre_xi_v44.py", "results/tour9_filtre_xi_v44.json",
    "scripts/31_tour10_recalibre_coupe_v44.py", "results/tour10_recalibre_coupe_v44.json",
    "scripts/32_tour10_filtre_amas_v44.py", "results/tour10_filtre_amas_v44.json",
    "patches/README.md", "patches/class_v3.4.5_c2_khronon.patch", "scripts/tour11_likelihoods.py", "results/tour11_vraisemblances_v44.json",
    "scripts/33_tour11_validation_c2_v44.py", "results/tour11_validation_c2_v44.json", "scripts/34_tour11_entrainement_c2_v44.py",
    "scripts/35_tour11_contraintes_c2_v44.py", "results/tour11_contraintes_c2_v44.json",
    "scripts/36_tour11_robustesse_c2_v44.py", "results/tour11_robustesse_c2_v44.json",
    "scripts/tour12_likelihoods.py", "scripts/37_tour12_entrainement_v44.py",
    "scripts/38_tour12_croissance_v44.py", "results/tour12_croissance_v44.json",
    "scripts/39_tour12_duel_v44.py", "results/tour12_duel_v44.json",
    "scripts/40_tour12_robustesse_v44.py", "results/tour12_robustesse_v44.json",
    "scripts/41_tour13_entrainement_v44.py", "data/literature/mistele2024_vc.csv",
    "scripts/42_tour13_kids_v44.py", "results/tour13_kids_v44.json",
    "scripts/43_tour13_tau_v44.py", "results/tour13_tau_v44.json",
    "scripts/44_tour14_naines_v44.py", "results/tour14_naines_v44.json", "data/literature/lvdb_dsph_v1.1.3.csv",
    "scripts/45_tour14_kids_concentration_v44.py", "results/tour14_kids_v44.json",
    "scripts/46_tour15_regles_v44.py", "results/tour15_calage_v44.json", "data/literature/lvdb_gc_harris_v1.1.3.csv",
    "scripts/47_tour15_andromede_v44.py", "results/tour15_andromede_v44.json", "data/literature/lvdb_m31_v1.1.3.csv",
    "scripts/48_tour15_controles_v44.py", "results/tour15_controles_v44.json",
    "scripts/49_tour16_puissance_v44.py", "results/tour16_puissance_v44.json", "data/literature/lvdb_isolated_blind_v1.1.3.csv",
    "scripts/50_tour16_naines_isolees_v44.py", "results/tour16_naines_isolees_v44.json", "data/literature/lvdb_isolated_v1.1.3.csv",
    "scripts/51_tour16_marees_v44.py", "results/tour16_marees_v44.json",
    "scripts/52_tour16_controles_v44.py", "results/tour16_controles_v44.json",
    "scripts/53_tour17_modeles_v44.py", "results/tour17_temoins_v44.json", "data/literature/lvdb_mw_satellites_blind_v1.1.3.csv",
    "scripts/54_tour17_duel_v44.py", "results/tour17_duel_v44.json", "data/literature/lvdb_mw_satellites_v1.1.3.csv",
    "scripts/55_tour17_controles_v44.py", "results/tour17_controles_v44.json",
    "scripts/wb_templates.c", "scripts/56_tour18_binaires_modele_v44.py", "results/tour18_temoins_v44.json", "data/literature/kadlec2026_gaia_dr4_pairs.npz",
    "scripts/57_tour18_catalogue_dr3_v44.py", "results/tour18_catalogue_dr3_v44.json", "data/literature/elbadry2021_dr3_pairs.npz",
    "scripts/58_tour18_binaires_mesure_v44.py", "results/tour18_binaires_v44.json",
    "scripts/59_tour18_controles_v44.py", "results/tour18_controles_v44.json",
    "scripts/60_tour19_rouges_bleues_v44.py", "results/tour19_temoins_v44.json", "results/tour19_rouges_bleues_v44.json",
    "scripts/61_tour20_trous_noirs_couples_v44.py", "results/tour20_trous_noirs_v44.json",
    "scripts/62_tour19_controles_v44.py", "results/tour19_controles_v44.json",
    "scripts/63_tour21_profils_bruts_v44.py", "results/tour21_temoins_v44.json", "results/tour21_profils_bruts_v44.json",
    "data/literature/brouwer2021_types.npz", "data/literature/li2026_delta_sigma.npz",
    "scripts/64_tour21_controles_v44.py", "results/tour21_controles_v44.json",
    "scripts/65_tour21_covariance_v44.py", "results/tour21_covariance_v44.json", "data/literature/brouwer2021_cov.npz",
    "scripts/66_tour22_champ_externe_v44.py", "scripts/67_tour22_controles_v44.py", "data/literature/li2026_cross_correlation.npz",
    "results/tour22_champ_externe_v44.json", "results/tour22_temoins_v44.json", "results/tour22_controles_v44.json",
    "scripts/68_tour23_particules_v44.py", "scripts/69_tour23_controles_v44.py", "data/literature/particles_2026.npz",
    "results/tour23_particules_v44.json", "results/tour23_controles_v44.json",
    "scripts/70_tour24_projections_v44.py", "scripts/71_tour24_controles_v44.py", "data/literature/projections_2035.npz", "data/literature/projections_later.npz",
    "results/tour24_projections_v44.json", "results/tour24_controles_v44.json",
    "results/tour25_controles_v44.json", "results/tour25_puissance_v44.json", "results/tour25_controles_apres_coup_v44.json",
    "results/tour26_controles_v44.json", "results/tour26_bulle_v44.json", "results/tour26_controles_apres_coup_v44.json",
    "results/tour27_controles_v44.json", "results/tour27_energie_bulle_v44.json", "results/tour27_controles_apres_coup_v44.json",
    "results/tour28_controles_v78.json", "results/tour28_paires_v78.json", "results/tour28_controles_apres_coup_v78.json",
    "scripts/78_tour28_paires_v78.py", "scripts/79_tour28_controles_v78.py", "tests/test_paris_v78.py",
    "results/tour29_controles_v79.json", "results/tour29_paire_ou_double_v79.json", "results/tour29_controles_apres_coup_v79.json",
    "scripts/80_tour29_paire_ou_double_v79.py", "scripts/81_tour29_controles_v79.py", "tests/test_paris_v79.py",
    "results/tour30_controles_v80.json", "results/tour30_phases_v80.json", "results/tour30_verdict_v80.json", "results/tour30_controles_apres_coup_v80.json",
    "scripts/82_tour30_phases_v80.py", "scripts/83_tour30_verdict_v80.py", "scripts/84_tour30_controles_v80.py", "tests/test_paris_v80.py",
    "results/tour31_controles_v81.json", "results/tour31_kids_v81.json", "results/tour31_desi_v81.json", "results/tour31_controles_apres_coup_v81.json",
    "data/literature/shao2026_desi.npz", "data/literature/halo_abundance_tinker.npz",
    "scripts/85_tour31_pente_v81.py", "scripts/86_tour31_controles_v81.py", "tests/test_paris_v81.py",
    "results/tour32_controles_v82.json", "results/tour32_gaz_chaud_v82.json", "results/tour32_controles_apres_coup_v82.json",
    "scripts/87_tour32_gaz_chaud_v82.py", "scripts/88_tour32_controles_v82.py", "tests/test_paris_v82.py",
    "results/tour33_controles_v83.json", "results/tour33_concentration_v83.json", "results/tour33_controles_apres_coup_v83.json",
    "scripts/89_tour33_concentration_v83.py", "scripts/90_tour33_controles_v83.py", "tests/test_paris_v83.py",
    "results/tour34_controles_v84.json", "results/tour34_bleues_v84.json", "results/tour34_controles_apres_coup_v84.json",
    "scripts/91_tour34_bleues_v84.py", "scripts/92_tour34_controles_v84.py", "tests/test_paris_v84.py",
    "data/literature/mice2_isolated.npz", "results/tour35_controles_v85.json", "results/tour35_mice_v85.json", "results/tour35_controles_apres_coup_v85.json",
    "scripts/93_tour35_mice_v85.py", "scripts/94_tour35_controles_v85.py", "tests/test_paris_v85.py",
    "results/tour36_controles_v86.json", "results/tour36_regle_action_v86.json", "results/tour36_controles_apres_coup_v86.json",
    "scripts/95_tour36_regle_action_v86.py", "scripts/96_tour36_controles_v86.py", "scripts/piston_v86.c", "tests/test_paris_v86.py",
    "results/tour37_controles_v87.json", "results/tour37_elan_v87.json", "results/tour37_controles_apres_coup_v87.json",
    "scripts/97_tour37_elan_v87.py", "scripts/98_tour37_controles_v87.py", "tests/test_paris_v87.py",
    "data/literature/highz_a0.npz", "results/tour38_controles_v88.json", "results/tour38_inertie_v88.json", "results/tour38_controles_apres_coup_v88.json",
    "scripts/99_tour38_inertie_v88.py", "scripts/100_tour38_controles_v88.py", "tests/test_paris_v88.py",
    "results/tour39_vide_v89.json", "results/tour39_vide_checks_v89.json", "results/tour39_sparc_v89.json", "results/tour39_sparc_checks_v89.json",
    "results/tour39_trous_noirs_v89.json", "results/tour39_trous_noirs_checks_v89.json", "results/tour39_controles_v89.json",
    "scripts/101_tour39_vide_v89.py", "scripts/102_tour39_sparc_v89.py", "scripts/103_tour39_trous_noirs_v89.py", "scripts/104_tour39_controles_v89.py", "tests/test_paris_v89.py",
    "data/literature/spi_nfw_2022.npz", "results/tour40_bords_v90.json", "results/tour40_bords_checks_v90.json", "results/tour40_mars_v90.json", "results/tour40_mars_checks_v90.json",
    "results/tour40_bulles_v90.json", "results/tour40_bulles_checks_v90.json", "results/tour40_controles_v90.json",
    "scripts/105_tour40_hawking_subaru_v90.py", "scripts/106_tour40_mars_v90.py", "scripts/107_tour40_bulles_reliques_v90.py", "scripts/108_tour40_controles_v90.py", "tests/test_paris_v90.py",
    "results/tour41_capture_v91.json", "results/tour41_capture_checks_v91.json", "results/tour41_naines_v91.json", "results/tour41_naines_checks_v91.json", "results/tour41_controles_v91.json",
    "scripts/109_tour41_capture_v91.py", "scripts/110_tour41_naines_v91.py", "scripts/111_tour41_controles_v91.py", "tests/test_paris_v91.py",
    "data/literature/lvdb_mw_faint_dwarfs_v1.1.3.csv", "results/tour42_bulles_v92.json", "results/tour42_bulles_checks_v92.json", "results/tour42_galaxies_v92.json", "results/tour42_galaxies_checks_v92.json", "results/tour42_controles_v92.json",
    "scripts/112_tour42_bulles_v92.py", "scripts/113_tour42_galaxies_v92.py", "scripts/114_tour42_controles_v92.py", "tests/test_paris_v92.py",
    "results/tour43_naines_v93.json", "results/tour43_naines_checks_v93.json", "results/tour43_rayons_x_v93.json", "results/tour43_rayons_x_checks_v93.json", "results/tour43_controles_v93.json",
    "scripts/115_tour43_naines_marees_v93.py", "scripts/116_tour43_rayons_x_v93.py", "scripts/117_tour43_controles_v93.py", "tests/test_paris_v93.py",
    "data/literature/fermi_dsph_2026.npz", "results/tour44_fermi_v94.json", "results/tour44_fermi_checks_v94.json", "results/tour44_controles_fermi_v94.json",
    "results/tour44_nicer_sdb_v94.json", "results/tour44_nicer_sdb_checks_v94.json", "results/tour44_controles_v94.json",
    "scripts/118_tour44_fermi_v94.py", "scripts/119_tour44_controles_fermi_v94.py", "scripts/120_tour44_nicer_sdb_v94.py", "scripts/121_tour44_controles_v94.py", "tests/test_paris_v94.py",
    "results/tour45_facteurs_j_v95.json", "results/tour45_facteurs_j_checks_v95.json", "results/tour45_catalogue_fermi_v95.json", "results/tour45_sursauts_v95.json", "results/tour45_sursauts_checks_v95.json", "results/tour45_controles_v95.json",
    "scripts/122_tour45_facteurs_j_v95.py", "scripts/123_tour45_catalogue_fermi_v95.py", "scripts/124_tour45_sursauts_v95.py", "scripts/125_tour45_controles_v95.py", "tests/test_paris_v95.py",
    "data/literature/marani1999_fig2.csv", "results/tour46_ulysses_v96.json", "results/tour46_ulysses_checks_v96.json", "results/tour46_figure_v96.json", "results/tour46_controles_v96.json",
    "scripts/126_tour46_ulysses_v96.py", "scripts/127_tour46_figure_v96.py", "scripts/128_tour46_controles_v96.py", "tests/test_paris_v96.py", "scripts/129_tour47_un_champ_v97.py", "scripts/130_tour47_controles_v97.py", "tests/test_paris_v97.py",
    "scripts/131_tour48_escalier_v98.py", "scripts/132_tour48_profondeur_v98.py", "scripts/133_tour48_controles_v98.py", "tests/test_paris_v98.py",
    "scripts/134_tour49_nappes_v99.py", "scripts/nappes_v99.c", "scripts/135_tour49_filtre_v99.py", "scripts/136_tour49_masses_v99.py",
    "scripts/137_tour49_controles_v99.py", "scripts/138_tour49_exemples_publies_v99.py", "scripts/139_tour49_dbi_sans_lineariser_v99.py", "scripts/140_tour49_cmb_khronon_v99.py", "patches/class_v3.4.5_khronon_dbi.patch", "tests/test_paris_v99.py",
    "scripts/141_tour50_formes_v100.py", "scripts/142_tour50_cosmologie_v100.py", "scripts/143_tour50_controles_v100.py", "scripts/144_tour50_saturation_v100.py",
    "scripts/145_tour50_recherche_elargie_v100.py", "tests/test_paris_v100.py",
    "scripts/146_tour51_fonctions_v101.py", "scripts/147_tour51_simulation_v101.py", "scripts/khronon3d_v101.c", "scripts/148_tour51_controles_v101.py", "tests/test_paris_v101.py",
    "scripts/149_tour52_boites_v102.py", "scripts/150_tour52_coquilles_v102.py", "scripts/shells_v102.c", "scripts/151_tour52_lentillage_v102.py", "scripts/152_tour52_marche_v102.py", "tests/test_paris_v102.py",
    "scripts/153_tour53_collisions_v103.py", "scripts/shells_v103.c", "scripts/154_tour53_terme_c2_v103.py", "scripts/155_tour53_lentillage_v103.py", "scripts/brake_v103.c", "scripts/156_tour53_figure_v103.py", "tests/test_paris_v103.py",
    "scripts/157_tour54_dates_v104.py", "scripts/158_tour54_aest_v104.py", "scripts/159_tour54_figure_v104.py", "tests/test_paris_v104.py",
    "scripts/160_tour55_petit_q0_v105.py", "scripts/161_tour55_figure_v105.py", "tests/test_paris_v105.py",
    "scripts/162_tour56_superfluide_v106.py", "scripts/163_tour56_controles_v106.py", "scripts/164_tour56_figure_v106.py", "tests/test_paris_v106.py",
    "scripts/condense_v107.c", "scripts/165_tour57_condensation_v107.py", "scripts/166_tour57_controles_v107.py", "scripts/167_tour57_figure_v107.py", "tests/test_paris_v107.py",
    "scripts/168_tour58_loupes_v108.py", "scripts/169_tour58_figure_v108.py", "tests/test_paris_v108.py",
    "scripts/170_tour59_energie_noire_v109.py", "scripts/171_tour59_figure_v109.py", "tests/test_paris_v109.py",
    "scripts/172_tour60_repulsion_v110.py", "scripts/173_tour60_figure_v110.py", "tests/test_paris_v110.py",
    "scripts/174_tour61_entropie_v111.py", "scripts/175_tour61_figure_v111.py", "tests/test_paris_v111.py",
    "scripts/condense_v112.c", "scripts/176_tour62_tout_se_repousse_v112.py", "scripts/177_tour62_figure_v112.py", "tests/test_paris_v112.py",
]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sh(cmd):
    return subprocess.run(cmd, cwd=BASE, capture_output=True, text=True).stdout.strip()


def run(name, cmd, timeout=1800):
    t0 = time.time()
    p = subprocess.run(cmd, cwd=BASE, capture_output=True, text=True, timeout=timeout)
    out = p.stdout + p.stderr
    return {"name": name, "cmd": " ".join(cmd[1:] if cmd[0] == PY else cmd), "returncode": p.returncode,
            "seconds": round(time.time() - t0, 1), "stdout_sha256": hashlib.sha256(out.encode()).hexdigest(),
            "tail": out.strip().splitlines()[-6:]}


def inventory():
    inv = {"git_head": sh(["git", "rev-parse", "HEAD"]), "git_branch": sh(["git", "branch", "--show-current"]),
           "git_dirty_before": sh(["git", "status", "--short"]).splitlines(), "required": {}}
    for r in REQUIRED:
        inv["required"][r] = os.path.exists(os.path.join(BASE, r))
    pdfs = sorted(glob.glob(os.path.join(BASE, "archive", "notes_historiques", "**", "*.pdf"), recursive=True)
                  + glob.glob(os.path.join(BASE, "notes", "**", "*.pdf"), recursive=True))
    hashes = [sha(p) for p in pdfs]
    refl = os.path.join(BASE, "notes", "reflexions_v41")
    n_refl = sum(1 for p in pdfs if os.path.dirname(p) == refl)
    inv["pdf_count"] = len(pdfs)
    inv["pdf_historic_v1_v40_2"] = len(pdfs) - n_refl
    inv["pdf_reflexions_v41"] = n_refl
    inv["pdf_unique_sha256"] = len(set(hashes))
    inv["pdf_duplicates"] = len(hashes) - len(set(hashes))
    inv["sparc_rotmod_files"] = len(glob.glob(os.path.join(BASE, "data", "sparc", "*_rotmod.dat")))
    inv["frozen_sha256_before"] = {f: sha(os.path.join(BASE, f)) for f in FROZEN if os.path.exists(os.path.join(BASE, f))}
    return inv


def load(rel):
    with open(os.path.join(BASE, rel), encoding="utf-8") as f:
        return json.load(f)


def parse_pytest(tail):
    txt = " ".join(tail)
    m = {k: int(v) for v, k in re.findall(r"(\d+) (passed|failed|error|errors|skipped)", txt)}
    return m


def fmt(x, nd=3):
    return f"{x:+.{nd}f}"


def numeric_section():
    out = []
    try:
        r = load("results/sparc_v40_2_real_audit.json")["a0_main"]
        out.append(f"- **SPARC V40.2 réel** : {r['n_galaxies']} galaxies, {r['n_points']} points (a₀ = 0,77e-10).")
        for k, reg_d in r["sigma0_slopes"].items():
            for reg, b in reg_d.items():
                if b:
                    out.append(f"  - Σ₀ `{k}` / `{reg}` : N = {b['N']}, pente {fmt(b['slope'])} ± {b['se_boot']:.3f} dex/dex "
                               f"({b['sigma_vs_mu2d']:+.1f}σ vs μ₂D, {b['sigma_vs_lcdm']:+.1f}σ vs ΛCDM).")
    except Exception as e:  # noqa
        out.append(f"- SPARC V40.2 : lecture impossible ({e!r}).")
    try:
        m = load("results/sparc_v40_3_ml_audit.json")["audit"]
        out.append(f"- **V40.3 (gradient M/L)** : {m['n_galaxies']} galaxies, {m['n_points']} points ; sélection C corrigée `max`.")
        for name, mod in m["models"].items():
            g = mod["sigma0_slopes"].get("all_galaxies", {}).get("all_points")
            t = mod["sigma0_slopes"].get("precise_distance_TRGB_Cepheid", {})
            t = next(iter(t.values()), None) if t else None
            line = f"  - {name} : RMS {mod['rms_dex']:.4f} dex"
            if g:
                line += f" ; pente Σ₀ globale {fmt(g['slope'])} ± {g['se_boot']:.3f}"
            if t:
                line += f" ; TRGB/Cépheides {fmt(t['slope'])} ± {t['se_boot']:.3f} (N = {t['N']})"
            out.append(line + ".")
    except Exception as e:  # noqa
        out.append(f"- V40.3 : lecture impossible ({e!r}).")
    try:
        nv = load("results/notes_v41_checks.json")
        out.append(f"- **Notes 5, 6, 7 (réflexions V41)** : {nv['n_match']}/{nv['n_checks']} chiffres imprimés dans les notes reproduits par `scripts/verify_notes_v41.py` ; cH₀/6 = {nv['cH0_over_6_vs_a0_repo']:.2f} × a₀(dépôt). Les Notes 1–4 et 8 n'ont aucun calcul recalculé.")
    except Exception as e:  # noqa
        out.append(f"- Notes V41 : lecture impossible ({e!r}).")
    try:
        v = load("results/action_selle1_v42.json")
        d, e, f = v["D_stabilite"], v["E_sparc"], v["F_systeme_solaire"]["loi_stable_retenue"]
        out.append(f"- **Note V42 (action du Selle 1)** : seuil d'instabilité de μ₂D (plongement khronométrique) x = 2 + √3, "
                   f"g = {d['g_c_m_s2']:.3g} m/s² ; {d['sparc_points_above_g_c']} points SPARC sur {d['sparc_points_total']} au-delà. "
                   f"Loi stable retenue `{f['law']}` : Δ(−2 ln L) = {e[f['law']]['delta_m2lnL_vs_mcgaugh']:+.2f} face à McGaugh "
                   f"(μ₂D : {e['mu2d']['delta_m2lnL_vs_mcgaugh']:+.2f}) ; ξ min {f['xi_min_cassini_2026_2sigma_kau']:.2f} kau (Cassini) "
                   f"et {f['xi_min_saturn_density_kau']:.2f} kau (Saturne). Choix fait sur SPARC : pas un test.")
    except Exception as e:  # noqa
        out.append(f"- Note V42 : lecture impossible ({e!r}).")
    try:
        b = load("results/v41b_control.json")
        h1, h2 = b["M1"]["H_B"], b["M2a"]["H_B"]
        out.append(f"- **Amendement B (V41), contrôle SPARC de H_B** (gelé, `V41B_SHA256SUMS.txt`) : σ_int {h1['sigma_int']:.4f} (M1) et "
                   f"{h2['sigma_int']:.4f} (M2a) ; μ₂D − H_B = {-h1['delta_m2lnL_vs_mu2D_0.77']:+.1f} (M1) et {-h2['delta_m2lnL_vs_mu2D_0.77']:+.1f} (M2a) : "
                   "le classement s'inverse avec le M/L. Aucun jeu indépendant scoré.")
    except Exception as e:  # noqa
        out.append(f"- Amendement B : lecture impossible ({e!r}).")
    try:
        c = load("results/v41_independent_results.json")["control"]
        for mname in ("M1", "M2a"):
            for mod, d in c.get(mname, {}).items():
                out.append(f"- Contrôle V41 {mname} / {mod} : {d['n_gal']} galaxies, {d['n_pts']} points, biais {fmt(d['bias'])} ± {d['bias_err']:.3f}, RMS {d['rms']:.3f}.")
    except Exception as e:  # noqa
        out.append(f"- Contrôle V41 : lecture impossible ({e!r}).")
    return out


def write_report(inv, steps, final):
    pt = next((s for s in steps if s["name"] == "pytest"), None)
    pstat = parse_pytest(pt["tail"]) if pt else {}
    ok = [s for s in steps if s["returncode"] == 0]
    ko = [s for s in steps if s["returncode"] != 0]
    L = []
    L += ["# Audit global V1 → V40.2 + statut V41", "",
          "Calculs assistés par IA, non relus par des pairs. Rapport généré par `scripts/audit_all_v1_v40_2.py` ; données brutes dans `results/audit_global_v1_v40_2.json`.", "",
          f"- Commit audité : `{inv['git_head']}` (branche `{inv['git_branch']}`).",
          f"- Étapes exécutées : {len(steps)} ; réussies : {len(ok)} ; en échec : {len(ko)}.",
          f"- `pytest` : {pstat if pstat else 'non exécuté'}.", ""]
    L += ["## 0. Inventaire vérifié", "", "| Élément | Présent |", "| :--- | :--- |"]
    for k, v in inv["required"].items():
        L.append(f"| `{k}` | {'oui' if v else '**NON**'} |")
    L += ["", f"- PDF du dépôt : {inv['pdf_count']} = {inv['pdf_historic_v1_v40_2']} historiques V1–V40.2 (`archive/notes_historiques/`) + {inv['pdf_reflexions_v41']} notes de réflexion post-V41 (`notes/reflexions_v41/`) ; empreintes SHA-256 distinctes : {inv['pdf_unique_sha256']}, doublons : {inv['pdf_duplicates']}.",
          f"- Fichiers `*_rotmod.dat` dans `data/sparc/` : {inv['sparc_rotmod_files']} (SPARC complet : 175 galaxies ; 145 retenues après coupes, 2 696 points).",
          "- Tag `v11.1-legacy` : **absent de GitHub** (proxy HTTP 403) ; hash cible conservé dans `archive/v11.1/TAG_LEGACY_COMMIT.md`. Non tenté ici.", ""]
    L += ["## (i) Contrôles numériques exécutés", "", "| Étape | Commande | Code | Durée (s) | SHA-256 de la sortie |", "| :--- | :--- | :-: | -: | :--- |"]
    for s in steps:
        L.append(f"| {s['name']} | `{s['cmd']}` | {s['returncode']} | {s['seconds']} | `{s['stdout_sha256'][:16]}…` |")
    L += ["", "Périmètre numérique (lu dans les JSON régénérés) :", ""] + numeric_section()
    L += ["", "Réserves :", "- La pente Σ₀ de `mu2d_sparc.py` est un estimateur grossier (Υ★ fixes) ; ce n'est pas le test à 4,7σ.",
          "- Le contrôle SPARC V41 (62 galaxies, 1 543 points) est lu depuis `results/v41_independent_results.json`, non relancé.", ""]
    L += ["## (ii) Rétractations et errata archivés", "",
          "Synthèse factuelle ; les fiches complètes restent dans `docs/REGISTRE_CORRECTIONS_V30_V38.3.md`, `archive/v11.1/docs/REGISTRE_CORRECTIONS_V1_V11.1.md` et `HISTORY_V1_V40_2.md` (non réécrits).", "",
          "| Élément | Correction | Statut de vérification |", "| :--- | :--- | :--- |",
          "| Q₂ en ξ⁻⁷ (V30.0) | Remplacé par ξ⁻³ | Recalculé (`vcg_checks.py`, bloc B2) |",
          "| Facteur 1/6 de Q₂ (V38.0) | Facteur 1/15 | Recalculé (B2, scripts 08/09) |",
          "| Branche B (3,1–4,1 kau) | Exclue (Cassini) | Recalculé (B2) ; Gaia DR4 : analyse préliminaire non relue |",
          "| a₀ = 0,875e-10 | a₀ = 0,77e-10 m/s² (SPARC) ; accord 1,4 % avec cH_Λ/(2π) retiré | Ajustement recalculé (B5) |",
          "| Quench en 9 Myr | Suspendu ; ≈ 2 Gyr | Non recalculé |",
          "| ln B de V35.2 | Retiré (aucune vraisemblance) | Sans objet |",
          "| Sélection C (V40.3) | `min` → `max` (erratum 18/12/2026) | Corrigé et testé (`tests/test_vcg_v40_3.py`) |",
          "| Notes V38.1 et V38.3 | Absentes du dépôt | Résultats 300–302 et 307–310 **non vérifiés** |", ""]
    ng = load("results/nogo_bounds_check.json")
    c = ng["counts"]
    L += ["## (iii) 10 no-go théoriques", "",
          "Catalogue d'obstructions (pas une preuve formelle). Les notes V38.4 → V40.1 ne sont pas dans le dépôt : sauf le n° 10, les nombres sont rapportés, **non recalculés**. "
          "Détail et empreintes : `results/nogo_bounds_check.json` (`scripts/verify_nogo_bounds.py`).", "",
          f"- **Recalculé numériquement** : {c['recomputed']} (n° 10).",
          f"- **Vérifié par borne ou ratio versionné** (`bound_in_repo`) : {c['bound_in_repo']} (n° 3, 6, 8). Contrôle d'arithmétique sur des nombres déjà rapportés ; la physique de la note n'est pas reproduite.",
          f"- **`documentary_only`** : {c['documentary_only']} (n° 1, 2, 4, 5, 7, 9). Seule la présence de la fiche est vérifiée.",
          f"- Contrôles réussis : {sum(1 for d in ng['items'] if d['passed'])}/{ng['n_nogo']}.", "",
          "| N° | Classe | Obstruction rapportée | Statut | Détail |", "| :-: | :--- | :--- | :--- | :--- |"]
    for d in ng["items"]:
        if d["kind"] == "recomputed":
            st, det = "**recalculé**", f"{d['recomputed']} (cible {d['target_constants_yaml']}, tol. {d['tolerance']})"
        elif d["kind"] == "bound_in_repo":
            st = "borne/ratio versionné"
            dv = d.get("derived_not_independent", {})
            det = "; ".join(f"{k} = {v:.3g} (dérivé)" for k, v in dv.items() if v is not None) or "lecture vérifiée"
        else:
            st, det = "`documentary_only`", "non recalculé"
        L.append(f"| {d['n']} | {d['classe']} | {d['obstruction_rapportee']} | {st} | {det} |")
    L += ["", "Réserve Lyman-α : en φ = 0 la croissance est newtonienne, donc les bornes Ly-α dérivées en gravité newtonienne s'y appliquent. Points analytiques non recoupés : décompte de Dirac-Bergmann, horizon universel, bornes EHT/LIGO, théorème de rigidité, verrou A'.", ""]
    L += ["## (iv) Blocage externe V41", "",
          "Verdict mécanique du protocole gelé : **non concluant** pour LITTLE THINGS et THINGS, faute de profils baryoniques admissibles.", "",
          "- Oh+2015 (VizieR J/AJ/149/180) : pas de Vgas(r) ni V★(r) ; seulement courbes totales/DM en unités normalisées et masses intégrées.",
          "- de Blok+2008 (J/AJ/136/2648) : absent de VizieR (seul Walter+2008, sans courbes).",
          "- Zenodo 21768240 : Vgas/Vdisk/Vbul uniquement pour SPARC.",
          "- 24 galaxies exclues (18 LITTLE THINGS + 6 THINGS), motif `baryonic_tables_unavailable` (`results/EXCLUSIONS_LOG_V41.csv`).",
          "- Contrôle SPARC (62 galaxies) exécuté ; aucun score sur données indépendantes.",
          "- Test indépendant réel : nécessite une autre source et un amendement B écrit avant tout calcul.",
          "- Amendement B : journal des sources `results/V41B_SOURCES_LOG.csv` (sources examinées, aucune admissible à ce jour).", ""]
    L += ["## (v) Secteur sombre (Note V43)", "",
          "- La VCG ajoute Λ à la main : w = −1 ; l'énergie de polarisation n'est pas de l'énergie noire (`results/dark_sector_v43.json`).",
          "- Couloir de c₂ : bornes cosmologiques publiées transposées au coin α = β = 0 du khronon ; c₂ canonique en tension. Valeurs publiées : `data/literature/dark_sector_2026.yaml`.", ""]
    L += ["", "Intégrité des fichiers gelés (SHA-256 avant / après l'audit) :", "", "| Fichier | Inchangé |", "| :--- | :-: |"]
    for f, h in final["frozen_compare"].items():
        L.append(f"| `{f}` | {'oui' if h else '**NON**'} |")
    L += ["", "## Exclusions et limites", "",
          "- Scripts V41 10, 11, 12 non relancés (ils réécrivent des fichiers gelés). Le script 14 (amendement B) n'est relancé qu'en mode comparaison : il refuse d'écraser son contrôle gelé.",
          "- Tag `v11.1-legacy` non poussé.",
          "- Les prévisions SNR/Euclid/Gaia restent « non recalculées » ; pour les no-go, seul le n° 10 est recalculé."]
    if ko:
        L += ["", "### Étapes en échec", ""] + [f"- **{s['name']}** (code {s['returncode']}) : `{s['tail'][-1] if s['tail'] else ''}`" for s in ko]
    with open(os.path.join(RES, "AUDIT_GLOBAL_V1_V40_2.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-run-all", action="store_true")
    ap.add_argument("--skip-pytest", action="store_true")
    a = ap.parse_args()
    inv = inventory()
    steps = [run("verify_nogo_bounds", [PY, "scripts/verify_nogo_bounds.py"]),
             run("verify_notes_v41", [PY, "scripts/verify_notes_v41.py"]),
             run("action du Selle 1 (V42)", [PY, "scripts/13_action_selle1_v42.py"]),
             run("secteur sombre et couloir de c2 (V43)", [PY, "scripts/15_dark_sector_v43.py"]),
             run("halos LCDM sur SPARC (V51)", [PY, "scripts/16_lcdm_halos_sparc_v44.py"]),
             run("Lambda anthropique (V51)", [PY, "scripts/17_lambda_anthropique_v44.py"]),
             run("tour 2 : DC14 et nuisances (V52)", [PY, "scripts/18_tour2_dc14_v44.py"]),
             run("amendement B : contrôle (comparaison, sans écriture)", [PY, "scripts/14_run_v41b.py", "--control"]),
             run("vcg_suite_v40_2", [PY, "vcg_suite_v40_2.py"]),
             run("audit SPARC Σ₀/S_io (V40.2)", [PY, "scripts/08_sparc_sigma0_sio_v40_2.py"]),
             run("audit M/L (V40.3)", [PY, "scripts/09_sparc_ml_gradient_v40_3.py"]),
             run("vérif. V38.3", [PY, "scripts/08_verification_v38_3.py"]),
             run("vérif. V40.2", [PY, "scripts/09_verification_v40_2.py"])]
    if not a.skip_run_all:
        steps.append(run("run_all", [PY, "run_all.py"]))
    if not a.skip_pytest:
        steps.append(run("pytest", [PY, "-m", "pytest", "-v", "--tb=short", "-p", "no:cacheprovider"]))
    frozen_after = {f: sha(os.path.join(BASE, f)) for f in inv["frozen_sha256_before"]}
    final = {"frozen_compare": {f: frozen_after[f] == inv["frozen_sha256_before"][f] for f in frozen_after}}
    with open(os.path.join(RES, "audit_global_v1_v40_2.json"), "w", encoding="utf-8") as f:
        json.dump({"inventory": inv, "steps": steps, "frozen_unchanged": final["frozen_compare"]}, f, indent=2, ensure_ascii=False)
    write_report(inv, steps, final)
    bad = [s["name"] for s in steps if s["returncode"] != 0] + [f for f, ok in final["frozen_compare"].items() if not ok]
    missing = [k for k, v in inv["required"].items() if not v]
    print(f"étapes : {len(steps)}, échecs : {bad or 'aucun'}, manquants : {missing or 'aucun'}")
    sys.exit(1 if (bad or missing or inv["pdf_duplicates"] or inv["pdf_historic_v1_v40_2"] != 111 or inv["pdf_reflexions_v41"] != 8) else 0)


if __name__ == "__main__":
    main()
