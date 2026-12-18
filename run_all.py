"""
run_all.py
----------
Reproducibility runner for VCG:
  1. V11.1 archive suite (scripts 01-06): 4 figures and results/summary_v11.1.json
  2. V38.3 suite (scripts 07-08, constants.yaml): results/summary_v38.3.json
  3. V40.2 extension (script 09): results/summary_v40.2.json
  4. Automated tests
"""
import importlib.util
import json
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")
ARCHIVE_SCRIPTS_DIR = os.path.join(BASE_DIR, "archive", "v11.1", "scripts")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

for _d in (SCRIPTS_DIR, ARCHIVE_SCRIPTS_DIR):
    if _d not in sys.path:
        sys.path.insert(0, _d)

# (module, takes make_plot)
SUITES = [
    ("summary_v11.1.json", {"version": "VCG V11.1", "date": "2026-12-14"}, [
        ("01_high_branch_and_dark_energy", True),
        ("02_form_s_khronon_relativity", True),
        ("03_growth_and_dynamical_khronon", True),
        ("04_obstructions_catalog", False),
        ("05_lcdm_euclid_erosita_forecast", True),
        ("06_sparc_fit", False),
    ]),
    ("summary_v38.3.json", {"version": "VCG V38.3", "date": "2026-12-16"}, [
        ("07_audit_v38", False),
        ("08_verification_v38_3", False),
    ]),
    ("summary_v40.2.json", {"version": "VCG V40.2 (extension)", "date": "2026-12-17"}, [
        ("09_verification_v40_2", False),
    ]),
]
TESTS = [os.path.join(ARCHIVE_SCRIPTS_DIR, "test_suite.py"), os.path.join(SCRIPTS_DIR, "test_suite_v38.py")]


def load_module(name):
    path = os.path.join(SCRIPTS_DIR, f"{name}.py")
    if not os.path.exists(path):
        path = os.path.join(ARCHIVE_SCRIPTS_DIR, f"{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    os.makedirs(os.path.join(BASE_DIR, "archive", "v11.1", "figures"), exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    for filename, summary, modules in SUITES:
        print(f"\n=== {summary['version']} ===")
        for mod_name, has_plot in modules:
            print(f"\n>>> Running {mod_name}.py ...")
            mod = load_module(mod_name)
            res = mod.run_and_return(make_plot=True) if has_plot else mod.run_and_return()
            summary[mod_name] = res
            for k, v in res.items():
                print(f"    {k:<42}: {v}")
        path = os.path.join(RESULTS_DIR, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        print(f"\n>>> Saved machine-readable summary: {path}")

    for test in TESTS:
        print(f"\n>>> Running automated tests ({os.path.basename(test)}) ...")
        subprocess.run([sys.executable, test], check=True)

    print("\n" + "=" * 72)
    print("VCG: V11.1 ARCHIVE SUITE AND V38.3 SUITE PASSED.")
    print("=" * 72)


if __name__ == "__main__":
    main()
