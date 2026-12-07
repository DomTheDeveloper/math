#!/usr/bin/env python3
"""Replay the proof using an existing Lean 4.19.0 and Mathlib cache.

Author: Dom the Developer
The supplied environment is read only; the receipt and log are written here.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--lean", required=True, type=Path)
parser.add_argument("--mathlib", required=True, type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parent
source = root / "FactorSum.lean"
mathlib = args.mathlib.resolve()
paths = [mathlib / ".lake/build/lib/lean"]
paths.extend(sorted((mathlib / ".lake/packages").glob("*/.lake/build/lib/lean")))
env = os.environ.copy()
env["LEAN_PATH"] = os.pathsep.join(map(str, paths))
version = subprocess.check_output([str(args.lean), "--version"], text=True).strip()
result = subprocess.run([str(args.lean), source.name], cwd=root, env=env,
                        capture_output=True, text=True)
log = result.stdout + result.stderr
(root / "verification.log").write_text(log)
text = source.read_text()
forbidden = bool(re.search(r"\b(sorry|admit|axiom)\b", text)) or "sorryAx" in log
imports = re.findall(r"^import (.+)$", text, re.M)
dependencies = {}
for module in imports:
    file = mathlib / (module.replace(".", "/") + ".lean")
    dependencies[module] = hashlib.sha256(file.read_bytes()).hexdigest()
receipt = {
    "author": "Dom the Developer",
    "lean_version": version,
    "requested_mathlib_release": "v4.19.0",
    "dependency_source_sha256": dependencies,
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "exit_code": result.returncode,
    "verified": result.returncode == 0 and not forbidden,
    "named_theorems": re.findall(r"^theorem (\w+)", text, re.M),
    "numeric_examples": len(re.findall(r"^example\s", text, re.M)),
    "axiom_audit": result.stdout.strip().splitlines(),
    "scope": "Exact identities, counting equivalence, and conditional decoding; no efficiency theorem.",
}
(root / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(log, end="")
print(json.dumps({k: receipt[k] for k in ("verified", "exit_code", "numeric_examples")}))
sys.exit(0 if receipt["verified"] else 1)
