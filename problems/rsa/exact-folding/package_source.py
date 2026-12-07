"""Make the publication manifest and ZIP. Public byline: Dom the Developer."""

from pathlib import Path
import hashlib
import json
import zipfile


ROOT = Path(__file__).resolve().parent
TOP = (
    ".gitignore", "README.md", "verification.md", "paper.tex", "paper.pdf",
    "index.html", "render_figures.py", "build_publication_assets.py",
    "package_source.py",
)
DIRECTORIES = ("code", "experiments", "figures", "initial-2048")
EXTENSIONS = {".py", ".md", ".json", ".csv", ".tex", ".pdf", ".svg", ".png"}


def main():
    paths = [ROOT / name for name in TOP]
    for directory in DIRECTORIES:
        paths.extend(p for p in (ROOT / directory).rglob("*")
                     if p.is_file() and p.suffix in EXTENSIONS
                     and "__pycache__" not in p.parts)
    paths.sort(key=lambda path: path.relative_to(ROOT).as_posix())
    assert all(path.is_file() for path in paths)
    manifest = {
        "title": "Exact Folding at Cryptographic Bit Lengths",
        "author": "Dom the Developer",
        "date": "2026-12-07",
        "claim_scope": "Uniform forward fold evaluation; efficient prime-pair inversion remains open.",
        "files": [{
            "path": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        } for path in paths],
    }
    target = ROOT / "manifest.json"
    target.write_text(json.dumps(manifest, indent=2) + "\n")
    with zipfile.ZipFile(ROOT / "source.zip", "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9) as archive:
        for path in paths + [target]:
            info = zipfile.ZipInfo(path.relative_to(ROOT).as_posix(), (2026, 12, 7, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Packaged {len(paths) + 1} files with SHA-256 manifest.")


if __name__ == "__main__":
    main()
