#!/usr/bin/env python3
"""Check release integrity and the provenance of the recorded evidence.

Dom the Developer. Standard library only. This checks packaging, not proofs;
run code/boundary_audit.py separately to repeat the finite mathematical audit.
"""

import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.h1_count = 0
        self.external_scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.h1_count += 1
        if "id" in attrs:
            require(attrs["id"] not in self.ids, "duplicate HTML id")
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])
        if tag == "script" and "src" in attrs:
            self.external_scripts.append(attrs["src"])


def verify():
    manifest = read_json("manifest.json")
    require(manifest["author"] == "Dom the Developer", "unexpected author")
    names = set()
    for entry in manifest["files"]:
        name = entry["path"]
        parts = PurePosixPath(name)
        require(not parts.is_absolute() and ".." not in parts.parts, "unsafe manifest path")
        require(name not in names, "duplicate manifest path")
        names.add(name)
        data = (ROOT / name).read_bytes()
        require(len(data) == entry["bytes"], "size mismatch: " + name)
        require(hashlib.sha256(data).hexdigest() == entry["sha256"], "hash mismatch: " + name)

    audit = read_json("experiments/boundary_audit.json")
    for name, digest in audit["source_sha256"].items():
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest,
                "audit source changed: " + name)
    benchmark = read_json("experiments/benchmark_results.json")
    require(benchmark["source_sha256"] == audit["source_sha256"]["code/bounded_sawtooth_index.py"],
            "original benchmark source changed")
    expected = {"weighted_count_cutoffs_checked": 65536,
                "positive_boundary_differences_checked": 65535,
                "cancelled_indices_checked": 65535,
                "grouped_counts_checked": 65536,
                "supplied_equal_rank_blocks_checked": 4960,
                "mismatches": 0}
    for key, count in expected.items():
        require(audit[key] == count, "unexpected audit count: " + key)
    independent = audit["independent_16_bit_classification"]
    require(independent["all_inputs_checked"] == 65536 and
            independent["valid_products_checked"] == 15604 and
            independent["incorrect_entries"] == 0, "independent classification differs")

    page = PageLinks()
    page.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    require(page.h1_count == 1, "expected one page heading")
    require(not page.external_scripts, "unexpected external script")
    local_links = 0
    for link in page.links:
        parts = urlsplit(link)
        if parts.scheme or parts.netloc:
            continue
        path = unquote(parts.path)
        if not path:
            require(not parts.fragment or parts.fragment in page.ids,
                    "missing page anchor: " + link)
            continue
        # Parent navigation belongs to the containing website, not this archive.
        if path.startswith("../"):
            continue
        target = ROOT / path
        require(target.exists(), "missing local page target: " + link)
        local_links += 1

    pdf = (ROOT / "paper.pdf").read_bytes()
    require(pdf.startswith(b"%PDF-") and pdf.rstrip().endswith(b"%%EOF"), "invalid PDF container")
    archive_path = ROOT / "source.zip"
    archive_checked = archive_path.exists()
    if archive_checked:
        with zipfile.ZipFile(archive_path) as archive:
            require(archive.testzip() is None, "archive CRC failure")
            expected_entries = {"geometric-index/" + name for name in names | {"manifest.json"}}
            require(set(archive.namelist()) == expected_entries, "archive file set differs")
            require(len(archive.namelist()) == len(expected_entries), "duplicate archive entry")
            for name in names | {"manifest.json"}:
                require(archive.read("geometric-index/" + name) == (ROOT / name).read_bytes(),
                        "archive bytes differ: " + name)
    print(json.dumps({"status": "pass", "manifest_files_checked": len(names),
                      "local_page_links_checked": local_links,
                      "recorded_source_hashes_checked": len(audit["source_sha256"]),
                      "archive_checked": archive_checked,
                      "scope": "Release integrity; finite mathematical checks are recorded separately."}))


if __name__ == "__main__":
    verify()
