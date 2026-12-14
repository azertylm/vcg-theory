"""
run_all.py
----------
Master reproducibility runner for VCG V11.1:
  1. Executes all 6 scientific calculation modules
  2. Regenerates all 4 publication figures in figures/
  3. Writes machine-readable summary to results/summary_v11.1.json
  4. Runs automated unit tests in scripts/test_suite.py
"""
import importlib.util
import json
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")
RESULTS_PATH = os.path.join(BASE_DIR, "results", "summary_v11.1.json")

if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

MODULES = [
    ("01_high_branch_and_dark_energy", True),
    ("02_form_s_khronon_relativity", True),
    ("03_growth_and_dynamical_khronon", True),
    ("04_obstructions_catalog", False),
    ("05_lcdm_euclid_erosita_forecast", True),
    ("06_sparc_fit", False),
]

def load_module(name):
    path = os.path.join(SCRIPTS_DIR, f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main():
    os.makedirs(os.path.join(BASE_DIR, "figures"), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "results"), exist_ok=True)

    summary = {"version": "VCG V11.1", "date": "2026-12-14"}
    for mod_name, has_plot in MODULES:
        print(f"\n>>> Running {mod_name}.py ...")
        mod = load_module(mod_name)
        res = mod.run_and_return(make_plot=True) if has_plot else mod.run_and_return()
        summary[mod_name] = res
        for k, v in res.items():
            print(f"    {k:<42}: {v}")

    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(f"\n>>> Saved machine-readable summary: {RESULTS_PATH}")

    print("\n>>> Running automated verification tests (scripts/test_suite.py) ...")
    subprocess.run([sys.executable, os.path.join(SCRIPTS_DIR, "test_suite.py")], check=True)

    print("\n" + "=" * 72)
    print("VCG V11.1 FULL SUITE PASSED: 6 SCRIPTS, 4 FIGURES, JSON SUMMARY, 7 TESTS.")
    print("=" * 72)

if __name__ == "__main__":
    main()
