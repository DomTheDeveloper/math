"""Replay the four fixed diagnostics without modifying saved evidence.

Dom the Developer. No target or user-chosen input is accepted.
"""
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


VARIABLE_FIELDS = {
    "T_import_seconds", "T_setup_seconds", "T_online_seconds",
    "T_partition_and_budget_verify_seconds", "T_post_verify_seconds",
    "T_verify_seconds", "S_peak_process_RSS_KiB",
    "S_peak_process_RSS_KiB_at_end",
}


def stable(value):
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k not in VARIABLE_FIELDS}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python replay_profiles.py (no arguments)")
    root = Path(__file__).resolve().parent
    names = ["bounded_centered_profiles.py", "bounded_centered_profiles_results.json",
             "profile_exact_checks.py", "profile_exact_checks_results.json"]
    before = {name: sha256((root / name).read_bytes()).hexdigest() for name in names}
    expected = json.loads((root / names[1]).read_text())
    expected_checks = json.loads((root / names[3]).read_text())
    with tempfile.TemporaryDirectory(prefix="bounded-moment-profiles-") as temp:
        directory = Path(temp)
        for name in (names[0], names[2]):
            shutil.copy2(root / name, directory / name)
        subprocess.run([sys.executable, str(directory / names[0])], cwd=directory,
                       capture_output=True, text=True, check=True)
        fresh = json.loads((directory / names[1]).read_text())
        if stable(fresh) != stable(expected):
            raise ArithmeticError("Non-timing/non-RSS diagnostic data differ")
        subprocess.run([sys.executable, str(directory / names[2])], cwd=directory,
                       capture_output=True, text=True, check=True)
        fresh_checks = json.loads((directory / names[3]).read_text())
        expected_checks.pop("source_record_sha256")
        fresh_checks.pop("source_record_sha256")
        if fresh_checks != expected_checks:
            raise ArithmeticError("Exact endpoint-check data differ")
    after = {name: sha256((root / name).read_bytes()).hexdigest() for name in names}
    if after != before:
        raise ArithmeticError("A saved evidence file changed")
    result = {
        "status": "PASS", "author": "Dom the Developer",
        "fixed_inputs": [15, 35, 77, 143],
        "fixture_count": len(expected["results"]),
        "non_timing_non_RSS_fields_match": True,
        "exact_check_count": fresh_checks["exact_check_count"],
        "exact_check_fields_match_except_input_record_hash": True,
        "stable_record_sha256": digest(stable(expected)),
        "excluded_variable_fields": sorted(VARIABLE_FIELDS),
        "frozen_inputs_preserved": True,
        "frozen_input_sha256": before,
        "large_modulus_trials": 0,
        "formal_verification": False,
    }
    (root / "bounded_centered_profiles_replay.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "fixture_count", "exact_check_count",
                                           "non_timing_non_RSS_fields_match", "frozen_inputs_preserved")}))


if __name__ == "__main__":
    main()
