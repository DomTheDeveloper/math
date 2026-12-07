"""Replay the preserved mathematical audit and compare exact fields.

Author: Dom the Developer. No external targets or network calls.
Run from any directory: python replay.py [--families]
The optional family replay requires python-flint.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import verify_framework

RSA = Path(__file__).resolve().parents[2]
ARTIFACTS = RSA / "artifacts" / "factor-recovery"
ORIGINAL = ARTIFACTS / "original"


def save(name: str, value: dict) -> None:
    (ARTIFACTS / name).write_text(json.dumps(value, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--families", action="store_true")
    args = parser.parse_args()
    manifest = json.loads((ORIGINAL / "manifest.json").read_text())
    for entry in manifest["files"]:
        data = (ORIGINAL / entry["name"]).read_bytes()
        assert len(data) == entry["bytes"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"]
    actual = verify_framework.run()
    expected = json.loads((ORIGINAL / "verification-results.json").read_text())
    exact_fields = ["domain", "checks", "failures", "observations", "lifting",
                    "counterexamples", "source_sha256"]
    for field in exact_fields:
        assert actual[field] == expected[field], field
    assert actual["failures"] == []
    save("verification-results.json", actual)
    summary = {
        "author": "Dom the Developer",
        "scope": "Bounded mathematical replay; no general factoring speed claim",
        "original_manifest_files_verified": len(manifest["files"]),
        "exact_fields_matching_original": exact_fields,
        "semiprimes": actual["domain"]["semiprimes"],
        "assertion_count": sum(actual["checks"].values()),
        "failure_count": len(actual["failures"]),
        "runtime_seconds": actual["runtime_seconds"],
        "timing_scope": "Whole cached identity audit, not per-input factoring",
    }
    if args.families:
        import promised_family_examples
        current = promised_family_examples.run()
        old = json.loads((ORIGINAL / "promised-family-results.json").read_text())
        for new_row, old_row in zip(current["rows"], old["rows"], strict=True):
            for key in old_row:
                if not key.endswith("seconds"):
                    assert new_row[key] == old_row[key], key
        save("promised-family-results.json", current)
        summary["generated_family_examples"] = len(current["rows"])
        summary["generated_family_bits"] = [r["bits"] for r in current["rows"]]
        summary["all_first_fermat_checks_succeed"] = all(
            r["first_fermat_square_check_also_recovers"] for r in current["rows"])
    save("replay-summary.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
