"""Replay the fixed published fixtures without changing frozen evidence.

Publication helper by Dom the Developer. Scientific programs are copied
unchanged into an isolated temporary directory. No target input is accepted.
"""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python code/reproduce.py (no target arguments)")
    root = Path(__file__).resolve().parents[1]
    frozen_sampling = json.loads((root / "data/sampling_results.json").read_text())
    with tempfile.TemporaryDirectory(prefix="moment-fixture-replay-") as temp:
        work = Path(temp)
        for name in ("toy_interval_moment.py", "verify_replay.py", "sampling_audit.py"):
            shutil.copy2(root / "code" / name, work / name)
        shutil.copy2(root / "data/toy_interval_results.json", work / "toy_interval_results.json")
        for script in ("verify_replay.py", "sampling_audit.py"):
            subprocess.run([sys.executable, str(work / script)], cwd=work,
                           check=True, capture_output=True, text=True)
        replay = json.loads((work / "verification.json").read_text())
        sampling = json.loads((work / "sampling_results.json").read_text())
        for key in ("status", "scope", "arithmetic_caveat", "fixture",
                    "outward_interval_display", "deductions", "checks_passed"):
            if sampling[key] != frozen_sampling[key]:
                raise ArithmeticError(f"Sampling replay mismatch: {key}")
        cost_keys = ("energy_node_evaluations", "sine_calls_for_node_energies",
                     "additional_dynamics_trigonometric_calls", "true_integral_evaluations",
                     "numerical_discrete_moment_evaluations",
                     "interval_inequalities_and_structural_checks")
        for key in cost_keys:
            if sampling["cost"][key] != frozen_sampling["cost"][key]:
                raise ArithmeticError(f"Sampling replay cost mismatch: {key}")
        summary = {
            "status": "PASS",
            "fixed_interval_fixtures": replay["fixed_fixture_count"],
            "maximum_input_bit_length": replay["maximum_input_bit_length"],
            "interval_enclosures_and_counts_match_frozen_records": True,
            "unique_sum_and_exact_Q_checks": replay["results"],
            "sampling_interval_and_structural_checks": len(sampling["checks_passed"]),
            "sampling_records_match_except_environment_and_timings": True,
            "frozen_files_modified": False,
            "large_modulus_trials": 0,
            "arithmetic_trust_boundary": replay["interval_backend"],
        }
        print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
