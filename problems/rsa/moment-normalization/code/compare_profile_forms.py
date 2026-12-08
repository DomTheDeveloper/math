"""Finite exact comparisons and replay for the cancellation-free ablation.

Dom the Developer. Only the four already recorded tiny fixtures are used.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

from replay_profiles import stable, digest


def endpoint(row, name, side):
    return F(*map(int, row[name][side + "_ratio"]))


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This fixed ablation checker accepts no arguments.")
    root = Path(__file__).resolve().parent
    base_path = root / "bounded_centered_profiles_results.json"
    new_path = root / "cancellation_free_profiles_results.json"
    code_path = root / "cancellation_free_profiles.py"
    original = json.loads(base_path.read_text())
    changed = json.loads(new_path.read_text())
    before = {p.name: sha256(p.read_bytes()).hexdigest() for p in (base_path, new_path, code_path)}
    checks = {}

    def require(name, condition):
        if condition is not True:
            raise ArithmeticError(name)
        checks[name] = True

    require("four_fixed_inputs_only", changed["predeclared_inputs"] == [15, 35, 77, 143])
    require("actual_record_inputs_match", [r["N"] for r in changed["results"]]
            == [r["N"] for r in original["results"]] == [15, 35, 77, 143])
    require("same_interval_precision", changed["arithmetic"] == original["arithmetic"])
    require("same_limits", changed["resource_limits_per_input"] == original["resource_limits_per_input"])
    require("no_large_inputs", changed["large_modulus_trials"] == 0)
    summaries = []
    for old, new in zip(original["results"], changed["results"]):
        prefix = f"N{old['N']}_"
        require(prefix + "same_input", old["N"] == new["N"])
        require(prefix + "both_enclosed", old["status"] == new["status"] == "enclosed")
        require(prefix + "same_panel_count", old["final_panels"] == new["final_panels"])
        require(prefix + "same_evaluation_count", old["interval_panel_evaluations"] == new["interval_panel_evaluations"])
        require(prefix + "same_dyadic_partition", old["dyadic_leaves"] == new["dyadic_leaves"])
        for name in ("S0", "Q_total"):
            ol, ou = endpoint(old, name, "lower"), endpoint(old, name, "upper")
            nl, nu = endpoint(new, name, "lower"), endpoint(new, name, "upper")
            require(prefix + name + "_enclosure_is_nested", ol <= nl <= nu <= ou)
        old_radius = F(*map(int, old["Q_radius_ratio"]))
        new_radius = F(*map(int, new["Q_radius_ratio"]))
        require(prefix + "radius_budget", new_radius < F(1, 16))
        require(prefix + "positive_roundoff_sized_radius_reduction", 0 < old_radius - new_radius < F(1, 10**40))
        require(prefix + "known_value_exact_postcheck", new["post_verification"]["Q_containment_checked_by_exact_rational_squaring"] is True)
        summaries.append({"N": new["N"], "panels": new["final_panels"],
                          "evaluations": new["interval_panel_evaluations"],
                          "partition_unchanged": True,
                          "radius_reduction_positive_and_below_1e_minus_40": True})
    with tempfile.TemporaryDirectory(prefix="cancellation-free-profile-replay-") as temp:
        target = Path(temp) / code_path.name
        shutil.copy2(code_path, target)
        subprocess.run([sys.executable, str(target)], cwd=temp, check=True,
                       capture_output=True, text=True)
        fresh = json.loads((Path(temp) / new_path.name).read_text())
        require("ablation_replay_matches_non_timing_non_RSS_fields", stable(fresh) == stable(changed))
    require("saved_evidence_preserved",
            before == {p.name: sha256(p.read_bytes()).hexdigest() for p in (base_path, new_path, code_path)})
    result = {
        "status": "PASS", "author": "Dom the Developer",
        "exact_check_count": len(checks), "exact_checks": checks,
        "fixed_inputs": [15, 35, 77, 143], "summaries": summaries,
        "stable_ablation_record_sha256": digest(stable(changed)),
        "source_sha256": before,
        "conclusion": "Cancellation-free forms slightly tighten roundoff enclosures but do not reduce any partition or evaluation count in these four fixed examples.",
        "scope": "Finite experiment only; no scaling or runtime-speedup claim. Experimental mpmath.iv and the written analytic theorem remain trust inputs.",
        "formal_verification": False, "large_modulus_trials": 0,
    }
    (root / "profile_forms_comparison.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "checks": len(checks),
                      "all_four_partitions_unchanged": True,
                      "ablation_replay_passed": True}))


if __name__ == "__main__":
    main()
