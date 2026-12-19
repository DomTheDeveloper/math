#!/bin/sh
set -eu

pending_root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

for paper_dir in binary-restoration parity-hyperbola-hulls prime-product-polytopes restricted-product-observations
do
    (cd "$pending_root/$paper_dir" && tectonic paper.tex)
done
