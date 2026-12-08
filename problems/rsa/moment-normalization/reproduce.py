"""Replay four fixed research fixtures without changing their frozen records.

Publication helper by Dom the Developer. No target arguments are accepted.
"""
from pathlib import Path
from hashlib import sha256
import json
import shutil
import subprocess
import sys
import tempfile

PAIRS = (
    ("normalizer_constants_check.py", "normalizer_constants_results.json"),
    ("block_fixture.py", "block_fixture_results.json"),
    ("rational_counterexample.py", "rational_counterexample_results.json"),
    ("single_integral_fixture.py", "single_integral_fixture_results.json"),
)


def mathematical_fields(value):
    if isinstance(value, dict):
        return {key: mathematical_fields(item) for key, item in value.items()
                if not key.endswith("_seconds")
                and key not in {"python_version", "S_peak_process_RSS_KiB"}}
    if isinstance(value, list):
        return [mathematical_fields(item) for item in value]
    return value


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python reproduce.py (no target arguments)")
    root = Path(__file__).resolve().parent
    code = root / "code" if (root / "code").is_dir() else root
    data = root / "data" if (root / "data").is_dir() else root
    before = {path: sha256(path.read_bytes()).hexdigest()
              for source, record in PAIRS
              for path in (code / source, data / record)}
    reports = []
    with tempfile.TemporaryDirectory(prefix="moment-normalization-replay-") as temp:
        work = Path(temp)
        for source, record in PAIRS:
            shutil.copy2(code / source, work / source)
            subprocess.run([sys.executable, str(work / source)], cwd=work,
                           check=True, capture_output=True, text=True)
            frozen = json.loads((data / record).read_text())
            fresh = json.loads((work / record).read_text())
            if mathematical_fields(fresh) != mathematical_fields(frozen):
                raise ArithmeticError(f"Non-timing replay mismatch: {source}")
            reports.append({"source": source, "all_non_timing_non_RSS_fields_match": True})
    for path, digest in before.items():
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ArithmeticError(f"Frozen input changed: {path.name}")
    print(json.dumps({"status": "PASS", "scope": "Four predeclared bounded research fixtures only",
                      "replays": reports, "frozen_inputs_preserved": True,
                      "large_modulus_trials": 0,
                      "trust_boundary": "Single-integral fixture uses experimental mpmath.iv; other three fixtures use exact integer/rational arithmetic. No formal verification."}, indent=2))


if __name__ == "__main__":
    main()
