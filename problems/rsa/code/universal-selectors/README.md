# Universal selector experiments

**Dom the Developer - December 6, 2026**

[Paper and figures](../../papers/universal-selectors/) · [Complete report](../../papers/universal-selectors/REPORT.md) · [Recorded results](../../artifacts/universal-selectors/)

These programs reproduce fixed small examples for the N-only integral
selector. They do not establish a fast general factorization algorithm.
The helper functions enforce a small-input cap of 4096; the experiment
runs only the fixed examples described in the paper.

## Reproduce

Use Python 3.12 and the package versions in requirements.txt. From this
directory, run the following commands separately:

~~~sh
python toy_quadrature_audit.py
python certified_toy_integrals.py
python retry_3599.py
python make_figures.py
python build_report.py
~~~

The repository copies resolve their data paths independently of the
working directory. Numerical receipts are written to the sibling RSA
artifacts/universal-selectors directory; figures and REPORT.md go to
papers/universal-selectors. Replays overwrite those outputs, so preserve
the original records before comparing timings.

The SciPy script includes an explicitly enumerated divisibility oracle
for a decoder-only check. The Arb script performs actual integral
comparisons and uses divisibility only after the search to validate
small answers. The retry script runs exactly N=3599 with a larger bounded
per-query budget and preserves the first inconclusive run's receipt.

The O(N n^(3/2)) high-order scheme is a paper-level construction and is
not the adaptive Arb implementation used in these measurements. New
analytic theorems have not yet been formalized in Lean.

## Build the paper

From ../../papers/universal-selectors, run:

~~~sh
tectonic paper.tex
~~~

The [self-contained archive](../../papers/universal-selectors/research.zip)
also includes the original standalone programs and all their inputs.
