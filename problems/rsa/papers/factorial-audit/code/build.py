#!/usr/bin/env python3
"""Build the publication PDF and Markdown from the same LaTeX source."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parents[1]
ARTIFACTS = BASE / "artifacts"
ARTIFACTS.mkdir(exist_ok=True)
subprocess.run([sys.executable, str(BASE / "code/make_figures.py")], check=True)
with tempfile.TemporaryDirectory(prefix="factorial-audit-") as temp:
    if shutil.which("tectonic"):
        command = ["tectonic", "-X", "compile", "paper.tex", "--keep-logs", "--outdir", temp]
    else:
        command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                   f"-outdir={temp}", "paper.tex"]
    result = subprocess.run(
        command,
        cwd=BASE, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    (ARTIFACTS / "latex-build.log").write_text(result.stdout)
    if result.returncode:
        print(result.stdout[-8000:])
        raise SystemExit(result.returncode)
    shutil.copy2(Path(temp) / "paper.pdf", BASE / "paper.pdf")
    latex_log = (Path(temp) / "paper.log").read_text(errors="replace")
    warnings = [line for line in latex_log.splitlines()
                if "Overfull" in line or "undefined" in line or "LaTeX Warning" in line]
subprocess.run(
    ["pandoc", "paper.tex", "--from=latex", "--to=markdown",
     "--standalone", "--wrap=none", "--output=paper.md"], cwd=BASE, check=True)
subprocess.run(
    ["pandoc", "README.md", "--from=markdown", "--to=html5", "--standalone",
     "--css=code/site.css", "--include-before-body=code/navigation.html",
     "--metadata=pagetitle:Exact Recovery, Explicit Costs | Mathematics work",
     "--metadata=lang:en", "--output=index.html"], cwd=BASE, check=True)
subprocess.run(
    ["pandoc", "README.md", "--from=markdown+tex_math_single_backslash",
     "--to=html5", "--standalone", "--mathml", "--css=../../code/site.css",
     "--metadata=pagetitle:RSA-2048: size, separation, and the cost that remains",
     "--metadata=lang:en", "--output=index.html"],
    cwd=BASE / "research/rsa2048", check=True)
files = ["paper.tex", "paper.pdf", "paper.md", "index.html",
         "research/rsa2048/index.html",
         "figures/complexity-scales.pdf", "figures/block-balance.pdf",
         "figures/selector-windows.pdf"]
manifest = {
    "byline": "Dom the Developer",
    "publication_date": "2026-12-06",
    "title": "Exact Recovery, Explicit Costs",
    "kind": "complexity audit; no new general factoring speedup",
    "compiler": command[0],
    "latex_warnings": warnings,
    "files": {p: {"sha256": hashlib.sha256((BASE / p).read_bytes()).hexdigest(),
                  "bytes": (BASE / p).stat().st_size} for p in files},
}
(ARTIFACTS / "publication-build.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(json.dumps({"pdf": str(BASE / "paper.pdf"), "latex_warnings": warnings}, indent=2))
