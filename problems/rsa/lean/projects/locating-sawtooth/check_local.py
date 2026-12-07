"""Compile with an existing compatible Lean/mathlib installation.

For a normal checkout use lake update, lake exe cache get, and lake build.
This helper only provides an offline route for an already populated cache.
"""
from pathlib import Path
import json
import os
import re
import subprocess
import time
import hashlib

root = Path(__file__).resolve().parent
lean_bin = Path(os.environ["LEAN_BIN"]).resolve()
mathlib_dir = Path(os.environ["MATHLIB_DIR"]).resolve()
paths = [root, mathlib_dir / ".lake/build/lib/lean"]
paths.extend(sorted((mathlib_dir / ".lake/packages").glob("*/.lake/build/lib/lean")))
env = os.environ.copy()
env["LEAN_PATH"] = ":".join(map(str, paths))
start = time.perf_counter()
version = subprocess.run([str(lean_bin), "--version"], text=True,
                         capture_output=True, check=True).stdout.strip()
cmd = [str(lean_bin), "-o", str(root / "LocatingSawtooth.olean"),
       str(root / "LocatingSawtooth.lean")]
run = subprocess.run(cmd, text=True, capture_output=True, cwd=root, env=env)
(root / "build.log").write_text(run.stdout + run.stderr)
source = (root / "LocatingSawtooth.lean").read_text()
names = re.findall(r"^theorem ([A-Za-z0-9_]+)", source, re.M)
audit_text = "import LocatingSawtooth\n\n" + "\n".join(
    "#print axioms LocatingSawtooth." + name for name in names
) + "\n"
(root / "AxiomAudit.lean").write_text(audit_text)
audit_code = None
audit_output = ""
if run.returncode == 0:
    audit = subprocess.run([str(lean_bin), str(root / "AxiomAudit.lean")],
                           text=True, capture_output=True, cwd=root, env=env)
    audit_code = audit.returncode
    audit_output = audit.stdout + audit.stderr
    (root / "axiom-audit.log").write_text(audit_output)
    if "sorryAx" in audit_output:
        raise RuntimeError("Unexpected sorryAx in audited theorem dependencies")
receipt = {
    "title": "Locating the Sawtooth",
    "byline": "Dom the Developer",
    "lean_version": version,
    "mathlib_release": "v4.19.0",
    "source": "LocatingSawtooth.lean",
    "exit_code": run.returncode,
    "axiom_audit_exit_code": audit_code,
    "theorem_count": len(names),
    "source_sha256": hashlib.sha256(source.encode()).hexdigest(),
    "theorems": names,
    "elapsed_seconds": round(time.perf_counter() - start, 6),
    "command": "LEAN_PATH=<project and mathlib library paths> lean -o LocatingSawtooth.olean LocatingSawtooth.lean",
}
(root / "build-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
print(run.stdout + run.stderr)
if audit_code not in [None, 0]:
    print(audit_output)
raise SystemExit(run.returncode or audit_code or 0)
