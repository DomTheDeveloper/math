#!/usr/bin/env python3
"""Replay the preserved implementation and compare every deterministic field.

By Dom the Developer. This verifier runs the 20 regression tests, then exactly
one full terminal window on the supplied synthetic 2048-bit semiprime. It uses
only the Python standard library and does not download or select other inputs.

Run this file from any working directory. Outputs default to the sibling RSA
artifact tree. Original sources, fixtures, and historical records are read-only.
Historical timing and fresh timing are recorded separately.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import inspect
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from math import isqrt
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ARTIFACTS = HERE.parents[2] / "artifacts" / "factor-recovery" / "implementation"

# These hashes were taken from the completed, original local deliverables
# before their publication copy was made. README is deliberately excluded:
# its publication instructions can change independently of executable code.
ORIGINAL_SOURCE_HASHES = {
    "factor_recovery.py": "178ba81da48db83c4c93b8caf7f8c2f9fba73c4ca2c61baee23f112095e6741c",
    "test_factor_recovery.py": "5353dacffc57ed69d8dae9cccccf4f890da05dacd6bc5426c637c60f9e56ce27",
    "run_examples.py": "5b4df9880275149e4184438366545783ca7969bf14c367d8f0331949ff29cdbc",
    "example_2048.txt": "797fd9ee9a10422f32293f1e84aa77c93a36afa46c5b986ad12046b1b16846b2",
    "example_close_2048.txt": "c1b8735a5c344159c7a1b533f8a447b6e251c9b01758ac8ef159dd152f4772fd",
}
ORIGINAL_ARTIFACT_HASHES = {
    "recorded-run.json": "b7b939afdc84269f83fb0edff77be9dfac4ee882bce3aeb67ef0eb4c9f382bab",
    "recorded-tests.log": "6ca95ad4690259a60c1a68fb6b9e1daf284318dd6f89a349dae50d263009ae0e",
    "original-bundle.zip": "68a02df994999c063b5bad80a18ebd10ee9c940255d80a1fc2f92004ad7d23fa",
}
IGNORED_METADATA = {"created_utc", "python", "platform"}
IGNORED_TIMINGS = {
    "elapsed_seconds", "T_build_seconds", "T_setup_seconds",
    "T_online_seconds", "T_verify_seconds", "T_total_seconds",
}
RESOURCE_PARAMETERS = {
    "exponent", "width", "max_terms", "batch_size", "exact_limit", "progress",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checked_hashes(directory: Path, expected: dict[str, str]) -> dict:
    result = {}
    for name, digest in expected.items():
        actual = sha256(directory / name)
        if actual != digest:
            raise AssertionError(f"Original file changed: {name}")
        result[name] = {"expected_sha256": digest, "actual_sha256": actual, "match": True}
    return result


def compare_deterministic(historical, fresh, path="$", ignored=None):
    """Return the number of compared scalar fields; reject every other change."""
    if ignored is None:
        ignored = []
    if type(historical) is not type(fresh):
        raise AssertionError(f"Type mismatch at {path}")
    if isinstance(historical, dict):
        if historical.keys() != fresh.keys():
            raise AssertionError(f"Field-set mismatch at {path}")
        count = 0
        for key in historical:
            child_path = f"{path}.{key}"
            if key in IGNORED_TIMINGS or (path == "$" and key in IGNORED_METADATA):
                ignored.append(child_path)
            else:
                count += compare_deterministic(historical[key], fresh[key], child_path, ignored)
        return count
    if isinstance(historical, list):
        if len(historical) != len(fresh):
            raise AssertionError(f"List-length mismatch at {path}")
        return sum(compare_deterministic(a, b, f"{path}[{i}]", ignored)
                   for i, (a, b) in enumerate(zip(historical, fresh)))
    if historical != fresh:
        raise AssertionError(f"Value mismatch at {path}")
    return 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ARTIFACTS / "replay.json")
    parser.add_argument("--test-log", type=Path, default=ARTIFACTS / "tests.log")
    args = parser.parse_args(argv)
    started = perf_counter()
    source_hashes = checked_hashes(HERE, ORIGINAL_SOURCE_HASHES)
    artifact_hashes = checked_hashes(ARTIFACTS, ORIGINAL_ARTIFACT_HASHES)
    historical = json.loads((ARTIFACTS / "recorded-run.json").read_text(encoding="utf-8"))
    if historical["full_window"] is not True:
        raise AssertionError("Historical record is not the full-window run")

    test_started = perf_counter()
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    test_run = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "-v", "test_factor_recovery.py"],
        cwd=HERE, env=environment, capture_output=True, text=True,
    )
    test_seconds = perf_counter() - test_started
    log = test_run.stdout + test_run.stderr
    args.test_log.parent.mkdir(parents=True, exist_ok=True)
    args.test_log.write_text(log, encoding="utf-8")
    match = re.search(r"Ran (\d+) tests in ([\d.]+)s", log)
    if test_run.returncode or match is None or int(match.group(1)) != 20:
        raise AssertionError("Expected all 20 regression tests to pass; see tests.log")

    import factor_recovery as framework
    import run_examples
    from test_factor_recovery import small_semiprimes

    signature = inspect.signature(framework.solve)
    if set(signature.parameters) != {"N"} | RESOURCE_PARAMETERS:
        raise AssertionError("Unexpected solver API parameters")
    parsed = ast.parse((HERE / "factor_recovery.py").read_text(encoding="utf-8"))
    imports = set()
    for node in ast.walk(parsed):
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    expected_imports = {"__future__", "argparse", "json", "sys", "math", "pathlib", "time", "typing"}
    if imports != expected_imports:
        raise AssertionError("Unexpected solver imports")

    calls = []
    original_solve = run_examples.solve

    def observed_solve(*positional, **keywords):
        if len(positional) != 1 or type(positional[0]) is not int:
            raise AssertionError("Driver must supply exactly one positional integer, N")
        if not set(keywords) <= RESOURCE_PARAMETERS:
            raise AssertionError("Driver passed an input other than N or resource controls")
        signature.bind(*positional, **keywords)
        calls.append({"input_bits": positional[0].bit_length(), "resource_options": keywords.copy()})
        return original_solve(*positional, **keywords)

    run_examples.solve = observed_solve
    replay_started = perf_counter()
    try:
        fresh = framework.json_safe(run_examples.run(full=True))
    finally:
        run_examples.solve = original_solve
    fresh_replay_seconds = perf_counter() - replay_started
    if len(calls) != 6:
        raise AssertionError("Expected exactly the six preserved example calls")
    ignored = []
    scalar_count = compare_deterministic(historical, fresh, ignored=ignored)

    # Check the fixture certificates independently of the example driver.
    certificates = []
    primes = []
    for k in (787423, 789223):
        candidate = (k << 1004) + 1
        valid = k > 0 and k % 2 == 1 and k < (1 << 1004)
        residue = pow(3, (candidate - 1) // 2, candidate)
        if not valid or residue != candidate - 1 or candidate.bit_length() != 1024:
            raise AssertionError("Synthetic Proth certificate failed")
        certificates.append({"k": k, "exponent": 1004, "witness": 3, "bits": 1024,
                             "proth_parameters_valid": True, "witness_residue_is_minus_one": True})
        primes.append(candidate)
    q, p = primes
    N = p * q
    B = isqrt(N)
    near_q = (3 << 1022) + 1
    near_N = near_q * (near_q + 2)
    if framework.parse_integer((HERE / "example_2048.txt").read_text()) != N:
        raise AssertionError("Semiprime input file differs from the certified fixture")
    if framework.parse_integer((HERE / "example_close_2048.txt").read_text()) != near_N:
        raise AssertionError("Near-square input file differs from the preserved construction")
    if not (N.bit_length() == 2048 and q <= B < 2 * q and B - q > 2048**2):
        raise AssertionError("Synthetic window-miss proof conditions failed")

    label = "2048_certified_semiprime_full_window"
    historical_full = next(case["result"] for case in historical["cases"] if case["label"] == label)
    fresh_full = next(case["result"] for case in fresh["cases"] if case["label"] == label)
    window = fresh_full["window"]
    if not (window["complete"] and window["terms"] == 4194305
            and window["product_gcd"] == 1 and fresh_full["status"] == "UNRESOLVED"):
        raise AssertionError("Fresh full-window result was not the documented complete miss")
    checked_hashes(HERE, ORIGINAL_SOURCE_HASHES)
    checked_hashes(ARTIFACTS, ORIGINAL_ARTIFACT_HASHES)
    semiprimes = list(small_semiprimes(4096))
    report = {
        "title": "Independent replay of the bounded factor-recovery implementation",
        "byline": "Dom the Developer",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "PASS",
        "source_hashes": source_hashes,
        "verifier_sha256": sha256(Path(__file__).resolve()),
        "historical_artifact_hashes": artifact_hashes,
        "immutable_files_unchanged_during_run": True,
        "tests": {"passed": 20, "returncode": 0, "log": "tests.log",
                  "unittest_reported_seconds": float(match.group(2)),
                  "fresh_subprocess_elapsed_seconds": test_seconds,
                  "semiprimes_through_4096": len(semiprimes),
                  "prime_squares": sum(p == q for _, p, q in semiprimes),
                  "balanced_cases": sum(p < 4 * q for _, p, q in semiprimes)},
        "deterministic_comparison": {
            "match": True, "compared_scalar_fields": scalar_count,
            "compared_case_count": len(fresh["cases"]), "ignored_fields": ignored,
            "rule": "All fields and list lengths must match; only recorded timing, date, Python and platform metadata are ignored.",
        },
        "input_boundary": {
            "solver_signature": str(signature), "observed_calls": calls,
            "factor_arguments_supplied": False, "solver_imports": sorted(imports),
            "scope": "Source/API review plus instrumentation of all six example calls; not a formal information-flow proof.",
        },
        "fixture_checks": {
            "synthetic": True, "modulus_bits": 2048, "proth_certificates": certificates,
            "input_files_match_constructed_values": True, "B_minus_q": str(B - q),
            "q_le_B_lt_2q": True, "B_minus_q_gt_quadratic_width": True,
            "near_square_factors_prime_certified": False,
        },
        "full_window_counts": {
            "full_window_evaluations_in_replay": 1,
            "width": window["width"], "required_terms": window["required_terms"],
            "modular_multiplications": window["terms"], "gcd_calls": window["gcd_calls"],
            "complete": window["complete"], "product_gcd": window["product_gcd"],
            "dyadic_terms": fresh_full["dyadic"]["total_indices"],
            "dyadic_evaluated": fresh_full["dyadic"]["evaluated"],
            "dyadic_skipped": fresh_full["dyadic"]["skipped"],
        },
        "timings": {
            "historical_full_window_total_seconds": historical_full["costs"]["T_total_seconds"],
            "fresh_full_window_total_seconds": fresh_full["costs"]["T_total_seconds"],
            "fresh_six_case_replay_seconds": fresh_replay_seconds,
            "fresh_verification_elapsed_seconds": perf_counter() - started,
            "interpretation": "Independent wall-clock measurements; no speedup or comparative benchmark is claimed.",
        },
        "fresh_results": fresh,
        "scope": "Exactly the preserved 20 tests and six example cases, including one full synthetic 2048-bit window. No other targets, factor hints, random-input study, or general fast-factoring claim.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(framework.json_safe(report), indent=2) + "\n", encoding="utf-8")
    print(f"PASS: 20 tests; {scalar_count} deterministic fields across six cases matched.")
    print(f"Full synthetic window: {window['terms']:,} terms; gcd={window['product_gcd']}; complete=True.")
    print(f"Historical total: {report['timings']['historical_full_window_total_seconds']:.6f}s.")
    print(f"Fresh total: {report['timings']['fresh_full_window_total_seconds']:.6f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
