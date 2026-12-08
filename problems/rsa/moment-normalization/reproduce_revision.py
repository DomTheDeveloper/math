"""Replay the fixed revision-2 constants without changing saved evidence.

Dom the Developer. No target or numerical-integration input is accepted.
"""
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python reproduce_revision.py (no arguments)")
    root = Path(__file__).resolve().parent
    source = root / "code" / "bit2048_constants_check.py"
    record = root / "data" / "bit2048_constants_results.json"
    before = {p: sha256(p.read_bytes()).hexdigest() for p in (source, record)}
    with tempfile.TemporaryDirectory(prefix="moment-normalization-r2-") as temp:
        copy = Path(temp) / source.name
        shutil.copy2(source, copy)
        subprocess.run([sys.executable, str(copy)], cwd=temp,
                       check=True, capture_output=True, text=True)
        fresh = (Path(temp) / record.name).read_bytes()
        if fresh != record.read_bytes():
            raise ArithmeticError("Revision constants replay differs from frozen record")
    if any(sha256(p.read_bytes()).hexdigest() != h for p, h in before.items()):
        raise ArithmeticError("A frozen revision input changed")
    print(json.dumps({"status": "PASS", "exact_check_count": 13,
                      "record_matches_byte_for_byte": True,
                      "frozen_inputs_preserved": True,
                      "moduli_constructed_or_tested": 0,
                      "integral_evaluations": 0,
                      "formal_verification": False}, indent=2))


if __name__ == "__main__":
    main()
