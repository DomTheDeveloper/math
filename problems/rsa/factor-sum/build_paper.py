#!/usr/bin/env python3
"""Rebuild the approved Markdown as LaTeX and PDF without editing its body.

Requires Python 3, Pandoc, and a TeX installation with pdfLaTeX, Latin Modern,
amsmath, mathtools, geometry, microtype, fancyhdr, titlesec, needspace, enumitem,
and hyperref. Temporary TeX files and a fallback format stay outside the repo.
"""
from __future__ import annotations

import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def run(args: list[str], *, cwd: Path, env: dict[str, str] | None = None) -> None:
    result = subprocess.run(args, cwd=cwd, env=env, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed:\n{result.stdout[-12000:]}\n{result.stderr[-4000:]}")


def main() -> None:
    run(
        [
            "pandoc", "paper.md",
            "--from=markdown+tex_math_single_backslash",
            "--to=latex", "--standalone",
            "--shift-heading-level-by=-1",
            "--template=paper-template.tex", "--output=paper.tex",
            "--wrap=none",
        ],
        cwd=ROOT,
    )
    # Keep each short worked example together; this is a layout change only.
    # No Markdown wording, punctuation, or mathematical source is rewritten.
    tex_path = ROOT / "paper.tex"
    tex = tex_path.read_text()
    for label in ("example-n77", "evaluate-it-for-77"):
        pattern = r"(\\subsection\{[^\n]*\\label\{" + label + r"\}\n)(.*?)(?=\\section\{)"
        tex, count = re.subn(
            pattern,
            lambda match: "\\par\\noindent\\begin{minipage}{\\linewidth}\n\\setlength{\\parskip}{0.3em}\n" + match.group(0) + "\\end{minipage}\\par\n\n",
            tex,
            count=1,
            flags=re.S,
        )
        if count != 1:
            raise RuntimeError(f"Could not locate the worked example {label!r} for layout.")
    tex_path.write_text(tex)
    env = os.environ.copy()
    # Some minimal installations have the files but no ls-R lookup database.
    # A process-local search path avoids altering the machine's shared config.
    trees = [
        Path("/usr/share/texmf"), Path("/usr/share/texlive/texmf-dist"),
        Path("/etc/texmf"), Path("/var/lib/texmf"),
    ]
    if shutil.which("kpsewhich"):
        check = subprocess.run(
            ["kpsewhich", "article.cls"], env=env, capture_output=True, text=True
        )
        if not check.stdout.strip():
            available = [str(p) for p in trees if p.is_dir()]
            if available:
                env["TEXMF"] = "{" + ",".join(available) + "}"
    with tempfile.TemporaryDirectory(prefix="factor-sum-tex-") as temporary:
        build = Path(temporary)
        fmt = subprocess.run(
            ["kpsewhich", "pdflatex.fmt"], env=env, capture_output=True, text=True
        )
        if not fmt.stdout.strip():
            run(
                ["pdftex", "-ini", "-etex", "-interaction=nonstopmode", "-halt-on-error",
                 "-jobname=pdflatex", "-progname=pdflatex", "pdflatex.ini"],
                cwd=build, env=env,
            )
            env["TEXFORMATS"] = str(build) + os.pathsep + env.get("TEXFORMATS", "")
        command = [
            "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
            "-output-directory", str(build), str(ROOT / "paper.tex"),
        ]
        run(command, cwd=ROOT, env=env)
        run(command, cwd=ROOT, env=env)
        log = (build / "paper.log").read_text(errors="replace")
        problems = [
            line for line in log.splitlines()
            if "Overfull" in line or "Missing character" in line
        ]
        if problems:
            raise RuntimeError("Layout warnings require review:\n" + "\n".join(problems))
        shutil.copyfile(build / "paper.pdf", ROOT / "paper.pdf")
    print("Built paper.tex and paper.pdf from paper.md.")


if __name__ == "__main__":
    main()
