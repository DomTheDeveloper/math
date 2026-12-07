# Universal selector proof and computation records

**Dom the Developer - December 6, 2026**

[Reading page](../../papers/universal-selectors/) · [IEEE paper](../../papers/universal-selectors/paper.pdf) · [Code](../../code/universal-selectors/) · [Full report](../../papers/universal-selectors/REPORT.md)

The mathematical notes prove the global-minimum selector, finite prefix
gap, triangular area reduction, complex-domain distinctions, and a
sufficient O(N n^(3/2)) quadrature bound. final-review.md and
cost-final-review.md are independent paper-level reviews, not Lean
verification or external journal peer review.

certified-toy-results.json records actual Arb enclosures, including the
original inconclusive N=3599 query. certified-toy-retry.json records its
single bounded successful retry. environment-and-cost-receipt.json
includes the cost of both attempts. toy-quadrature-results.json keeps
ordinary quadrature failures and labels its separate decoder-only oracle.

The universal mathematical specification covers every integer N>=2;
the numerical implementation and measurements are bounded toy examples.
The new analytic results do not extend the original Lean theorem count.

paper-build-receipt.json records the source and PDF hashes, ten-page
build, visual review, and formalization status; paper.log is its compiler
log. The public source and PDF use the repository's canonical paper.tex
and paper.pdf filenames while retaining their verified content.

## Expanded edition

- [Fresh 4087 execution](certified-4087-result.json): original twelve-query,
  957135-callback result, with recovered factors 61 and 67.
- [Calculus and cost supplement](calculus-and-cost.md): analytic derivatives,
  shaded-area identities, matching prescribed-mesh sample count, explicit
  conservative bit costs, and state-of-the-art comparison.
- [Figure inputs](revision-figure-data.json): local plotting choices and
  measured trace data, kept distinct from interval certification.
- [Revision proof review](revision-math-audit.md): scope of the new analysis.

The `*-v1` build and publication audit files are historical records for
the first five-page release. The unsuffixed build receipt and publication
audit describe the current expanded edition.
