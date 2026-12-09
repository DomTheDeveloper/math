#!/usr/bin/env python3
"""Build the publication manifest and reproducible source archive.

Dom the Developer. Run from any directory with Python 3.10 or later.
The archive records the current publication files; it does not run benchmarks.
"""

import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
FIXED = (
    ".gitignore", "README.md", "index.html", "verification.md",
    "paper.tex", "research_extensions.tex", "paper.pdf",
    "geometric_identity_note.md", "sawtooth_inverse_findings.md",
    "render_publication_figures.py", "package_source.py",
    "verify_publication.py", "code/README.md", "lean/README.md",
)


def publication_files():
    names = set(FIXED)
    for pattern in ("code/*.py", "experiments/*.json", "figures/*.pdf",
                    "figures/*.png", "figures/*.svg"):
        names.update(p.relative_to(ROOT).as_posix() for p in ROOT.glob(pattern))
    for name in names:
        if not (ROOT / name).is_file():
            raise FileNotFoundError(name)
    return sorted(names)


def build():
    names = publication_files()
    entries = []
    for name in names:
        data = (ROOT / name).read_bytes()
        entries.append({"path": name, "bytes": len(data),
                        "sha256": hashlib.sha256(data).hexdigest()})
    manifest = {
        "title": "The Sawtooth Index as a Geometric Boundary Difference",
        "author": "Dom the Developer",
        "publication_date": "2026-12-09",
        "hash_algorithm": "SHA-256",
        "scope": "Publication contents; the manifest and source.zip exclude themselves from this list.",
        "files": entries,
    }
    (ROOT / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    destination = ROOT / "source.zip"
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9) as archive:
        for name in sorted(names + ["manifest.json"]):
            entry = zipfile.ZipInfo("geometric-index/" + name, (2026, 12, 9, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes(), compresslevel=9)
    print(json.dumps({"manifest_files": len(entries), "archive": destination.name,
                      "archive_bytes": destination.stat().st_size,
                      "archive_sha256": hashlib.sha256(destination.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    build()
