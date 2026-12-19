#!/usr/bin/env python3
"""Package the recorded release; do not rerun or alter its experiments."""

from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FILES = (
    'README.md', 'CITATION.cff', 'halver.py', 'validate.py', 'benchmark.py',
    'build_report.py', 'package_release.py', 'paper_template.md', 'paper.md',
    'paper.tex', 'Halver_Affine.pdf', 'results/validation.json',
    'results/benchmark.json', 'results/benchmark.csv',
    'results/benchmark_summary.csv', 'figures/scaling.pdf', 'figures/scaling.png',
)


def main() -> None:
    contents = {name: (ROOT / name).read_bytes() for name in sorted(FILES)}
    manifest = ''.join(
        f'{hashlib.sha256(data).hexdigest()}  {name}\n'
        for name, data in contents.items()
    )
    (ROOT / 'MANIFEST.sha256').write_text(manifest)
    contents['MANIFEST.sha256'] = manifest.encode()
    archive = ROOT / 'Halver_Affine_Source.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in sorted(contents.items()):
            info = zipfile.ZipInfo(f'halver-affine/{name}', (2026, 12, 19, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for name, data in contents.items():
            assert z.read(f'halver-affine/{name}') == data, name
    print(f'Packaged and verified {len(contents)} files: {archive.name} ({archive.stat().st_size:,} bytes)')


if __name__ == '__main__':
    main()
