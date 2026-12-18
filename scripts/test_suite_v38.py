"""
test_suite_v38.py
-----------------
Automated checks of the VCG V38.3 numbers. They test calculations, not the physical validity of the theory.
Run `python run_all.py` first: it writes results/summary_v38.3.json.
"""
import importlib.util
import json
import os
import unittest

import yaml

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPTS_DIR)
SUMMARY_PATH = os.path.join(BASE_DIR, "results", "summary_v38.3.json")


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(SCRIPTS_DIR, f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestVCGV383(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert os.path.exists(SUMMARY_PATH), "Missing results/summary_v38.3.json (run python run_all.py first)"
        with open(SUMMARY_PATH, encoding="utf-8") as f:
            data = json.load(f)
        cls.audit, cls.check = data["07_audit_v38"], data["08_verification_v38_3"]
        with open(os.path.join(BASE_DIR, "constants.yaml"), encoding="utf-8") as f:
            cls.constants = yaml.safe_load(f)
        cls.m07, cls.m08 = load_module("07_audit_v38"), load_module("08_verification_v38_3")

    def test_01_constants_are_numbers(self):
        def walk(node, path):
            for key, value in node.items():
                if isinstance(value, dict):
                    walk(value, f"{path}/{key}")
                else:
                    self.assertTrue(value is None or isinstance(value, (int, float)), f"{path}/{key} is not a number")
        walk(self.constants["fundamental_constants"], "fundamental_constants")
        walk(self.constants["reference_systems"], "reference_systems")

    def test_02_quadrupole_follows_xi_minus_3_with_prefactor_15(self):
        m, kau = self.m07, self.m07.KAU
        q10, q20 = m.quadrupole(10 * kau)[0], m.quadrupole(20 * kau)[0]
        self.assertAlmostEqual(q10 / q20, 8.0, delta=0.2)
        closed = self.m08.q2_perturbative_xi3(20 * kau, m.G_MW, m.A0)
        self.assertAlmostEqual(closed / q20, 1.0, delta=0.10)
        self.assertGreater(closed * 15 / 6 / q20, 2.0)          # the 1/6 of note V38.0 is off by more than 2

    def test_03_two_independent_methods_agree(self):
        kernels, grid = self.audit["R297_check_QUMOND_kernels_vs_grid"]
        self.assertAlmostEqual(kernels / grid, 1.0, delta=0.01)

    def test_04_old_branch_b_is_excluded_and_bounds_match_constants(self):
        self.assertGreater(self.audit["R297_Q2"]["3.1 kau"]["sigma_vs_Park2026"], 5.0)
        self.assertGreater(self.audit["R297_Q2"]["4.1 kau"]["sigma_vs_Park2026"], 3.0)
        fund, xi = self.constants["fundamental_constants"], self.audit["R298_xi_min_kau"]
        self.assertAlmostEqual(xi["Cassini_2026_2sigma"], fund["xi_cassini_min_2sigma_kau"], delta=0.2)
        self.assertAlmostEqual(xi["Saturn_density"], fund["xi_saturn_bound_kau"], delta=0.2)

    def test_05_bounds_survive_the_measured_galactic_field(self):
        other = self.audit["sensitivity_if_g_MW_is_2.32e-10"]
        self.assertGreater(min(other["Cassini_sigma_3.1_and_4.1_kau"]), 3.0)
        self.assertAlmostEqual(other["xi_min_kau"]["Cassini_2026_2sigma"],
                               self.audit["R298_xi_min_kau"]["Cassini_2026_2sigma"], delta=0.2)
        self.assertGreater(other["xi_min_kau"]["Saturn_density"], 7.5)

    def test_06_sparc_a0(self):
        fund, fit = self.constants["fundamental_constants"], self.audit["R303_SPARC"]
        self.assertAlmostEqual(fit["mu2d_a0"], fund["a0_2d_si"], delta=fund["a0_2d_uncertainty_si"])
        self.assertGreater(fit["mu2d_delta_m2lnL"], 0.0)        # no better than McGaugh
        self.assertLess(fit["mu2d_delta_m2lnL"], 15.0)          # but close to it
        self.assertGreater(fit["mu2d_delta_at_0p875"], 10.0)    # the former value is disfavoured

    def test_07_dust_needs_gigayears(self):
        dust = self.audit["R304_dust_budget"]
        self.assertGreater(min(dust["evacuation_Gyr"].values()), 1.0)
        self.assertGreater(dust["kinetic_energy_at_0p0724c_over_Epol"], 1e3)
        self.assertGreater(dust["excess_dex"], 0.4)

    def test_08_magellanic_cloud_does_not_quench_the_milky_way(self):
        lmc = self.constants["reference_systems"]["lmc"]["separation_kpc"]
        self.assertGreater(self.audit["R304_quench"]["LMC_r_quench_without_recoil_kpc"], lmc)
        self.assertLess(self.audit["R304_quench"]["LMC_r_quench_kpc"], lmc)
        self.assertAlmostEqual(self.audit["R304_quench"]["LMC_r_quench_kpc"], self.check["r_quench_LMC_kpc"], delta=0.1)

    def test_09_boson_mass_allows_small_halos(self):
        mass = self.audit["R305_boson_mass"]
        self.assertGreaterEqual(self.constants["fundamental_constants"]["boson_mass_min_ev"],
                                mass["mass_for_50_per_Mpc_eV"])
        self.assertLess(mass["draft_half_mode_per_Mpc"], 1.0)   # 1.6e-25 eV would erase galactic halos

    def test_10_corrected_side_results(self):
        hole = self.audit["R306_black_hole_cs_0.0724"]
        self.assertAlmostEqual(hole["r_universal_horizon_over_rs"], 0.558, delta=0.005)
        self.assertAlmostEqual(hole["r_sonic_over_rs"], 3.99, delta=0.02)
        self.assertAlmostEqual(self.audit["R306_expansion_lock"]["z_where_ratio_is_1"], 4.2, delta=0.1)
        self.assertGreater(self.audit["R306_c_T_drift"], 1e-15)


class TestVCGV402(unittest.TestCase):
    """V40.2 extension: closed-form checks only (Sigma_0 slopes on samples are not recomputed)."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(BASE_DIR, "results", "summary_v40.2.json"), encoding="utf-8") as f:
            cls.res = json.load(f)["09_verification_v40_2"]
        with open(os.path.join(BASE_DIR, "constants.yaml"), encoding="utf-8") as f:
            cls.constants = yaml.safe_load(f)

    def test_11_sigma_m_and_nogo10_match_the_note(self):
        v = self.constants["v40_2"]
        self.assertAlmostEqual(self.res["Sigma_M_Msun_pc2"], v["sigma_m_msun_pc2"], delta=1.0)
        self.assertAlmostEqual(self.res["nogo10_Q_FLRW_over_Q_gal"], v["nogo10_target_ratio"], delta=1.0)

    def test_12_upsilon_bias_is_small_against_lcdm_signal(self):
        b = self.res["Sigma0_ML_bias_dex_per_dex"]
        self.assertAlmostEqual(b["sparc_36um"], -0.0037, delta=0.0002)
        self.assertAlmostEqual(b["wallaby_wise_w1"], -0.0063, delta=0.0002)
        self.assertLess(abs(b["gas_dominated"]), 0.002)
        self.assertLess(abs(b["wallaby_wise_w1"]), 0.1 * abs(self.constants["v40_2"]["sigma0_slope_lcdm_dex_per_dex"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
