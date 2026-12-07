#!/usr/bin/env python3
"""Build the residue-count research note. By Dom the Developer."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import csv
import hashlib
import json
import math
import shutil
import subprocess
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pypdf import PdfReader

BASE = Path(__file__).resolve().parent
FIGURES = BASE / "figures"
FIGURES.mkdir(exist_ok=True)
evidence = json.loads((BASE / "verification.json").read_text())
if evidence["status"] != "PASS" or evidence["checks"]["failed"]:
    raise SystemExit("The fixed verification must pass before publication.")
for name, digest in evidence["artifact_sha256"].items():
    if hashlib.sha256((BASE / name).read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Verification artifact hash mismatch: {name}")

with (BASE / "scale-data.csv").open() as stream:
    rows = list(csv.DictReader(stream))
t = [int(row["t"]) for row in rows]
period = [int(row["modulus"]) for row in rows]
minimum = [int(row["minimum_class_count"]) for row in rows]
maximum = [int(row["maximum_class_count"]) for row in rows]
unit = [int(row["unit_pair_count"]) for row in rows]
log_period = [math.log2(x) for x in period]
log_minimum = [math.log2(x) for x in minimum]
log_maximum = [math.log2(x) for x in maximum]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.labelcolor": "#183B63", "text.color": "#183B63",
                     "axes.titleweight": "bold", "savefig.facecolor": "white"})
fig, axes = plt.subplots(2, 1, figsize=(7.0, 6.8), constrained_layout=True)
low_saving = [a-b for a,b in zip(log_period, log_maximum)]
high_saving = [a-b for a,b in zip(log_period, log_minimum)]
axes[0].fill_between(t, low_saving, high_saving, color="#10A6A0", alpha=.22,
                     label="Sum-sieve envelope")
axes[0].plot(t, low_saving, color="#078C85", linewidth=1.6)
axes[0].plot(t, high_saving, color="#078C85", linewidth=1.6)
axes[0].plot(t, [a-math.log2(b) for a,b in zip(log_period,unit)],
             color="#E17924", linewidth=2.2, label="Factor-unit wheel")
axes[0].set(title="A smaller fraction of the full period", ylabel=r"Density reduction: $-\log_2(\rho)$")
axes[0].legend(loc="upper left", frameon=False)
axes[1].fill_between(t, log_minimum, log_maximum, color="#10A6A0", alpha=.22,
                     label="Complete sum-residue list")
axes[1].plot(t, log_minimum, color="#078C85", linewidth=1.6)
axes[1].plot(t, log_maximum, color="#078C85", linewidth=1.6)
axes[1].plot(t, log_period, color="#66819B", linestyle="--", linewidth=1.7,
             label=r"Period size $M$")
axes[1].plot(t, [math.log2(math.factorial(n)) for n in t], color="#B34A68",
             linewidth=2, label=r"Proved lower bound $t!$")
axes[1].set(title="The complete residue list still grows", ylabel="Base-two logarithm of count",
            xlabel="Number of distinct odd-prime filters (first t odd primes)")
axes[1].legend(loc="upper left", frameon=False)
for ax in axes:
    ax.set_xlim(1,32)
    ax.set_ylim(bottom=0)
    ax.set_xticks([1,4,8,12,16,20,24,28,32])
    ax.grid(axis="both", alpha=.17)
fig.savefig(FIGURES / "residue-scales.pdf", metadata={"Author":"Dom the Developer",
            "Title":"Complete-period residue density and list growth"})
fig.savefig(FIGURES / "residue-scales.png", dpi=200)
plt.close(fig)

with tempfile.TemporaryDirectory(prefix="residue-costs-") as temp:
    result = subprocess.run(["tectonic", "-X", "compile", "paper.tex", "--keep-logs",
                             "--outdir", temp], cwd=BASE, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (BASE / "latex-build.log").write_text(result.stdout)
    if result.returncode:
        raise SystemExit(result.stdout[-8000:])
    shutil.copy2(Path(temp) / "paper.pdf", BASE / "paper.pdf")
    log = (Path(temp) / "paper.log").read_text(errors="replace")
    warnings = [line for line in log.splitlines()
                if "Overfull" in line or "undefined" in line or "LaTeX Warning" in line]
subprocess.run(["pandoc", "paper.tex", "--from=latex", "--to=markdown", "--standalone",
                "--wrap=none", "--output=paper.md"], cwd=BASE, check=True)
subprocess.run(["pandoc", "README.md", "--from=markdown+tex_math_single_backslash",
                "--to=html5", "--standalone", "--mathml", "--css=../../code/site.css",
                "--metadata=pagetitle:From Residues to Witnesses | Mathematics work",
                "--metadata=lang:en", "--output=index.html"], cwd=BASE, check=True)

class LocalLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("src", "href") and value:
                parts = urlsplit(value)
                if parts.path and not parts.scheme and not parts.netloc:
                    self.paths.append(unquote(parts.path))

links = LocalLinks()
links.feed((BASE / "index.html").read_text())
broken = [path for path in links.paths
          if path != "publication-build.json" and not (BASE / path).exists()]
pdf = PdfReader(BASE / "paper.pdf")
if broken or warnings or pdf.metadata.author != "Dom the Developer":
    raise SystemExit(json.dumps({"broken_links":broken, "warnings":warnings,
                                "author":pdf.metadata.author}))
files = ["paper.tex", "paper.pdf", "paper.md", "README.md", "index.html", "build.py",
         "verify_residue_counts.py", "verification.json", "report.md", "scale-data.csv",
         "figures/residue-scales.pdf", "figures/residue-scales.png"]
manifest = {"author":"Dom the Developer", "title":"From Residues to Witnesses",
            "publication_date":"2026-12-06", "status":"PASS", "pdf_pages":len(pdf.pages),
            "latex_warnings":warnings, "local_html_links_checked":len(links.paths),
            "broken_local_links":broken, "fixed_verification_assertions":evidence["checks"]["passed"],
            "fresh_lean_compile":False, "factor_recovery":False,
            "files":{name:{"sha256":hashlib.sha256((BASE/name).read_bytes()).hexdigest(),
                           "bytes":(BASE/name).stat().st_size} for name in files}}
(BASE / "publication-build.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps({key:manifest[key] for key in ["status","pdf_pages","latex_warnings",
                 "local_html_links_checked","fixed_verification_assertions"]},indent=2))
