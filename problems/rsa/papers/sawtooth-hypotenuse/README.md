# An Almost-Integer Hypotenuse

**Selecting the Sawtooth — by Dom the Developer**

December 6, 2026

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Complete source](source.zip) · [Publication page](index.html) · [Calculus companion](../sawtooth-calculus/)

For distinct primes p > q, put N = pq. The right triangle formed by the left cavity, the selected product vertex, and the horizontal N line has legs a = pi(q) − 1 and b = N − 2p. Its hypotenuse H satisfies the sharp bound

    0 < H − (N − 2p) <= sqrt(26) − 5 < 0.1

for odd N, with equality in the first upper bound only at N = 15. Consequently floor(H) = round(H) = N − 2p.

A certified estimate of H with absolute error at most 1/4 recovers the factors by rounding. Finding that constant-accuracy estimate is polynomial-time equivalent to factoring the promised distinct-prime semiprime. The paper proves the equivalence; it does not construct an efficient evaluator using N alone. The even case has a degenerate triangle and p = N/2.

![The triangle and its nearly integer hypotenuse](figures/overview.png)

## Contents

- `paper.pdf`, `paper.tex`: the four-page paper and editable source.
- `figures/overview.png`: the original two-panel graphic.
- `figures/triangle.pdf`, `figures/gap.pdf`: vector figures used in the paper, with PNG previews.
- `code/make_overview.py`: source for the original graphic.
- `code/make_print_figures.py`: source for the print figures.
- `data/illustrative_pairs.json`: all 276 supplied pairs of distinct odd primes at most 97.
- `requirements.txt`: versions used for the numerical illustrations.

## Reproduce

The figure PDFs are included. Compile the manuscript from this directory using `tectonic paper.tex`, or run `pdflatex paper.tex` twice with a complete TeX installation.

To regenerate figures:

```sh
python -m pip install -r requirements.txt
python code/make_overview.py
python code/make_print_figures.py
```

The plotting programs use supplied small factors. They are illustrations, not factorization programs or performance benchmarks. Distances use the numerical Euclidean metric; the displayed coordinate axes have unequal scales. The diagonal is a straight chord rather than the bent sawtooth path.

## Paths forward

The remaining target is a certified quarter-unit hypotenuse approximation from N alone, with polynomial total work in the input bit length. An alternative is a squared-length estimate with error at most N/12, followed by a certified square root. The cost accounting must include preprocessing, precision and verification. The smooth fixed-q hyperbola families do not yet provide a fast rule for selecting the correct family.

[Mathematics work — by Dom the Developer](https://domthedeveloper.com)
