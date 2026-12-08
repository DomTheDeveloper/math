"""Package the publication with SHA-256 checksums.

Public byline: Dom the Developer.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent


def main():
    names = [
        ".gitignore", "README.md", "index.html", "paper.pdf", "paper.tex",
        "backward-folding-audit.md", "depth-comparison-proof.md",
        "verification.md", "render_figures.py", "verify_publication.py",
        "package_source.py", "code/README.md",
        "final_sections.tex", "rsa2048_fold_report.md", "fold_selection_theorems.md",
        "render_final_figures.py", "verify_final_results.py",
    ]
    for directory, patterns in (
        ("code", ("*.py",)),
        ("experiments", ("*.json", "*.csv", "*.tex")),
        ("figures", ("*.pdf", "*.svg", "*.png")),
    ):
        for pattern in patterns:
            names.extend(str(path.relative_to(ROOT)) for path in (ROOT / directory).rglob(pattern))
    names = sorted(set(names))
    manifest = {"author_label": "Dom the Developer", "files": []}
    for name in names:
        content = (ROOT / name).read_bytes()
        manifest["files"].append({
            "path": name, "bytes": len(content),
            "sha256": hashlib.sha256(content).hexdigest(),
        })
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    with zipfile.ZipFile(ROOT / "source.zip", "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9) as archive:
        for name in names + ["manifest.json"]:
            info = zipfile.ZipInfo("backward-folding/" + name, (2026, 12, 7, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (ROOT / name).read_bytes())
    with zipfile.ZipFile(ROOT / "source.zip") as archive:
        assert archive.testzip() is None
    print(json.dumps({"files": len(names) + 1, "archive_bytes": (ROOT / "source.zip").stat().st_size}))


if __name__ == "__main__":
    main()
