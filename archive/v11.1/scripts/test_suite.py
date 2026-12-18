"""
test_suite.py
-------------
Automated verification tests checking all key numerical invariants of VCG V11.1
and confirming that all figures and JSON summaries are generated cleanly.
"""
import json
import os
import unittest

ARCHIVE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_DIR = os.path.dirname(os.path.dirname(ARCHIVE_DIR))
SUMMARY_PATH = os.path.join(BASE_DIR, "results", "summary_v11.1.json")
FIGURES_DIR = os.path.join(ARCHIVE_DIR, "figures")

class TestVCGV111(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert os.path.exists(SUMMARY_PATH), "Missing results/summary_v11.1.json (run python run_all.py first)"
        with open(SUMMARY_PATH, "r", encoding="utf-8") as f:
            cls.data = json.load(f)

    def test_01_dark_energy_and_rc100(self):
        s1 = self.data["01_high_branch_and_dark_energy"]
        self.assertAlmostEqual(s1["M1_required_for_OmegaL_0p685"], 61.19, delta=0.2)
        self.assertGreater(s1["RC100_combined_preference_sigma"], 1.0)
        self.assertLess(s1["RC100_combined_preference_sigma"], 1.6)

    def test_02_form_s_khronon_subluminal_cosmo_superluminal_uv(self):
        s2 = self.data["02_form_s_khronon_relativity"]
        self.assertLess(s2["cs_cosmo_over_c"], 0.05)
        self.assertGreater(s2["cs_UV_over_c"], 100.0)
        self.assertLess(s2["abs_alpha2_PPN"], 1.6e-9)
        self.assertLess(s2["delta_c14_1loop"], 1.5e-2)
        self.assertLess(s2["EotWash_suppression_88um"], 1e-70)

    def test_03_growth_bottleneck(self):
        s3 = self.data["03_growth_and_dynamical_khronon"]
        self.assertGreater(s3["QUMOND_zt20_ratio"], 1.8)
        self.assertGreater(s3["AQUAL_EFE_zt20_ratio"], 1.3)
        self.assertGreater(s3["Result61_a0z_AQUAL_fsigma8_0"], 0.60)
        self.assertGreater(s3["DynamicalKhronon_nuHDM_k0p20"], 5.0)

    def test_04_obstructions(self):
        s4 = self.data["04_obstructions_catalog"]
        self.assertGreater(s4["Result57_DBI_cluster_vs_KiDS_gap"], 500.0)
        self.assertLess(s4["Result58_DBI2_z1_barrier_over_PhiGal"], 1.0)
        self.assertGreater(s4["Result65A_DDM_dipole_d_over_r_at_1Mpc"], 10.0)
        self.assertLess(s4["Result71_CompactBaryons_max_Rc_over_RE"], 0.5)
        self.assertGreater(s4["Result75_sigma8_over_KiDS_MW_acc_ratio"], 15.0)

    def test_05_euclid_erosita_and_quadrupole_sign(self):
        s5 = self.data["05_lcdm_euclid_erosita_forecast"]
        self.assertGreater(s5["DeltaSigma_deficit_LCDM_iso_1Mpc"], 2.0)
        self.assertGreater(s5["Quadrupole_e2_EFE_A1p5"], 0.0)
        self.assertLess(s5["Quadrupole_e2_Mach_M0p5"], 0.0)

    def test_06_figures_generated(self):
        expected = [
            "fig01_mu_high_branch.png",
            "fig02_khronon_speed.png",
            "fig03_dynamical_khronon_growth.png",
            "fig04_euclid_erosita_lensing.png",
        ]
        for fname in expected:
            path = os.path.join(FIGURES_DIR, fname)
            self.assertTrue(os.path.exists(path), f"Missing figure: {fname}")
            self.assertGreater(os.path.getsize(path), 10000, f"Empty figure: {fname}")

    def test_07_sparc_fit(self):
        s6 = self.data["06_sparc_fit"]
        self.assertEqual(s6["n_points"], 2696)
        for name in ("mcgaugh", "ensemble"):
            self.assertLess(s6[name]["rms_dex"], 0.065)
        # No decisive preference between the ensemble and McGaugh (AIC); BIC favours McGaugh.
        self.assertLess(abs(s6["ensemble"]["delta_AIC"]), 10.0)
        self.assertGreater(s6["ensemble"]["delta_BIC"], 0.0)
        self.assertGreater(s6["single_band"]["delta_AIC"], 100.0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
