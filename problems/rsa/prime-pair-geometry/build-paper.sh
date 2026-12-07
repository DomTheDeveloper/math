#!/usr/bin/env bash
set -euo pipefail
project_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
build_dir="$(mktemp -d "${TMPDIR:-/tmp}/prime-pair-geometry-tex.XXXXXX")"
trap 'rm -rf -- "$build_dir"' EXIT
# Some minimal TeX installations ship sources but no format or font database.
# Initialize those locally, without writing into the system TeX installation.
if ! kpsewhich --format=fmt pdflatex.fmt >/dev/null; then
  export TEXMF="$(kpsewhich -var-value=TEXMF | sed 's/!!//g')"
  export TEXFORMATS="$build_dir:"
  export TEXFONTMAPS="$build_dir:"
  (
    cd -- "$build_dir"
    if ! pdftex -ini -etex -jobname=pdflatex -interaction=nonstopmode \
        -halt-on-error '\input pdflatex.ini' >format-build.txt 2>&1; then
      tail -n 60 format-build.txt >&2
      exit 1
    fi
  )
  for map_name in lm.map cm.map symbols.map; do
    map_path="$(kpsewhich --format=map "$map_name")"
    cat -- "$map_path" >>"$build_dir/pdftex.map"
  done
fi
cd -- "$project_dir"
for pass in 1 2; do
  if ! pdflatex -interaction=nonstopmode -halt-on-error \
      -output-directory "$build_dir" paper.tex >"$build_dir/pass${pass}.txt"; then
    tail -n 60 "$build_dir/pass${pass}.txt" >&2
    exit 1
  fi
done
cp -- "$build_dir/paper.pdf" "$project_dir/paper.pdf"
printf 'Built %s\n' "$project_dir/paper.pdf"
