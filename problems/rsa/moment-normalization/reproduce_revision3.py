"""Replay revision-3 fixed research records in an isolated temporary layout.

Dom the Developer. No arguments, general targets, prime generation, or
Jacobian-weighted numerical implementation are provided.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


CODE = (
    "global_constants_check.py", "cost_constants_check.py",
    "global_refinements_audit_check.py", "bounded_centered_profiles.py",
    "profile_exact_checks.py", "replay_profiles.py",
    "cancellation_free_profiles.py", "compare_profile_forms.py",
)
DATA = (
    "global_constants_results.json", "cost_constants_results.json",
    "global_refinements_audit_results.json",
    "bounded_centered_profiles_results.json", "profile_exact_checks_results.json",
    "cancellation_free_profiles_results.json", "profile_forms_comparison.json",
)
RUNS = (
    ("global_constants_check.py", "data/global_constants_results.json"),
    ("cost_constants_check.py", "data/cost_constants_results.json"),
    ("global_refinements_audit_check.py", "data/global_refinements_audit_results.json"),
    ("replay_profiles.py", "audits/bounded_centered_profiles_replay.json"),
    ("compare_profile_forms.py", "data/profile_forms_comparison.json"),
)


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python reproduce_revision3.py (no arguments)")
    root = Path(__file__).resolve().parent
    sources = [root / "code" / name for name in CODE]
    records = [root / "data" / name for name in DATA]
    records.append(root / "audits" / "bounded_centered_profiles_replay.json")
    proof = root / "proofs" / "global-moment-refinements.md"
    paths = sources + records + [proof]
    before = {path: sha256(path.read_bytes()).hexdigest() for path in paths}
    audit = json.loads((root / "data" / "global_refinements_audit_results.json").read_text())
    if before[proof] != audit["audited_source_sha256"]:
        raise ArithmeticError("The reviewed mathematical source hash differs")
    reports = []
    with tempfile.TemporaryDirectory(prefix="moment-normalization-r3-") as temp:
        work = Path(temp)
        for path in sources + records:
            shutil.copy2(path, work / path.name)
        for source, relative_record in RUNS:
            subprocess.run([sys.executable, str(work / source)], cwd=work,
                           check=True, capture_output=True, text=True)
            expected = root / relative_record
            if (work / expected.name).read_bytes() != expected.read_bytes():
                raise ArithmeticError(f"Replay record differs: {expected.name}")
            reports.append({"source": source, "record_byte_identical": True})
    if any(sha256(path.read_bytes()).hexdigest() != value
           for path, value in before.items()):
        raise ArithmeticError("A frozen publication input changed")
    margin = Fraction(127, 5000) - Fraction(13, 512) - Fraction(3, 820000)
    if margin != Fraction(3, 524800) or margin <= 0:
        raise ArithmeticError("Conditional numerical-bound margin failed")
    print(json.dumps({
        "status": "PASS", "author": "Dom the Developer",
        "fixed_inputs": [15, 35, 77, 143], "largest_input_bits": 8,
        "three_additional_unique_inputs": [35, 77, 143],
        "original_form_runs": 4, "separate_ablation_runs": 4,
        "global_constant_checks": 30, "cost_constant_checks": 12,
        "independent_refinement_constant_checks": 17,
        "main_endpoint_checks": 48, "ablation_comparison_checks": 47,
        "replays": reports, "frozen_inputs_preserved": True,
        "conditional_2048_numerical_margin": "3/524800 > 0",
        "large_modulus_trials": 0, "factor_search": False,
        "Jacobian_weight_implemented": False, "formal_verification": False,
        "trust_boundary": "Experimental mpmath.iv and written analytic proofs remain trusted; finite checks do not establish general evaluation cost."
    }, indent=2))


if __name__ == "__main__":
    main()
