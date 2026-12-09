# Verification scope

**Author:** Dom the Developer

**Date:** December 8, 2026

## Written proofs

The manuscript supplies complete written arguments for the original row index, floor-difference divisor selector, integer-pair coordinate and inverse, polynomial equivalence of selected-J evaluation and promised factor retrieval, prescribed-time motion transformations, a stable nonfactor equilibrium at sqrt(221), ideal interference selectivity, and a near-factor contrast bound.

The coordinate promise is N = pq with distinct primes p > q. The polynomial equivalence concerns the alternative J coordinate. Decoding the original index gives prime ranks and leaves the prime-value lookup cost separate.

The contrast bound concerns the specified equal-amplitude phase model and nonfactors with N = kd ± 1. The cubic sixth-root scale is a necessary component count under fixed contrast for candidates of order sqrt(N); it is not a sufficient rejection theorem for all nonfactors or a complete runtime bound.

These are written mathematical proofs, independently reviewed for this publication. There is no new Lean artifact or claimed Lean kernel compilation. Elementary ingredients are not asserted to be new discoveries.

## Exact finite checks

Run from this directory:

~~~sh
python3 code/verify.py --check
~~~

The standard-library verifier regenerates the fixed cohort and compares the complete CSV and exact JSON object with the packaged records. It constructs all 300 distinct pairs among the first 25 primes, 2 through 97.

| Check | Result |
|---|---:|
| Distinct prime pairs | 300 |
| Product bit lengths | 3–14 |
| Largest product | 8633 |
| Divisor-indicator terms | 10,300 |
| Original coordinate and rank decoder | 300 / 300 |
| Alternative coordinate and integer decoder | 300 / 300 |
| Exact decoded products | 300 / 300 |
| Coordinate bound J < N²/8 | 300 / 300 |
| Prime-count table | 4,317 entries, arguments 0–4316 |

For N=221 the original index is 21 and the alternative coordinate is 117. The inverse gives 17 and 13. The original-index and alternative-index formulas were also checked independently during mathematical review.

The tests use inputs constructed from known small primes as reference answers. They are an identity audit, not a cryptographic recovery experiment. This cohort is separate from the earlier Collision Geometry paper's 325-pair geometry audit.

## Floating illustrations

The potential and optical data use Python binary64 trigonometric functions. Phases are reduced with exact modular arithmetic before trigonometric evaluation. The stored observations have 12 decimal places and are compared with absolute tolerance 1e-10. They are not certified numerical intervals.

At N=221, the observations are energy 0.333665983834 and curvature 25.990660074577 at sqrt(N). An exact integer check confirms 89/6 < sqrt(221) < 15; the manuscript uses this bracket to prove positive curvature.

At N=11111, the nonfactor 101 has intensities 0.953490132143, 0.625903432722, and 0.220174547550 for quadratic four-term, cubic four-term, and cubic eight-term sums. Factor 41 gives intensity one in each fixed case. The additional N=26671 resonance has exact residues [0,1,1] for d=127, M=3, j=7 and intensity 0.999456184984. The largest optical example is 15 bits.

The four figures show known finite inputs and sampled mathematical curves. They are not hardware experiments. Their source is figures.py.

## Publication checks

The PDF is compiled from paper.tex with Tectonic and uses the author metadata Dom the Developer. The manuscript's eleven pages and all four figures were rendered and visually inspected. The final TeX log, reproduction outcome, local-link check, and artifact hashes are recorded in verification.json.

The reading page uses responsive CSS and local figure assets. Its internal file links were checked programmatically; no live browser rendering is claimed.

The first attempted local latexmk build could not find pdflatex.fmt. Tectonic successfully built the same TeX source. A complete TeX Live installation can also use latexmk. This environmental fallback does not change the manuscript.

## Resource and 2048-bit status

No unknown 2048-bit factor recovery is performed. No general fast selected-coordinate evaluator, complete sixth-root algorithm, new polynomial-time classical factoring algorithm, or physical timing result is established.

The resource model records reusable construction, per-input setup, online evaluation, verification, index storage, and peak workspace, with first-answer and amortized totals. The finite verifier reports exact work counts and table sizes, not fabricated time or memory benchmarks for an unimplemented solver.

The negative examples concern particular motion and interference models. They are not general lower bounds on factorization or physical computation.

## Paths forward

1. Build a fast N-only selected-coordinate evaluator with a certified error or exact output.
2. Prove global dynamics and readout guarantees rather than only factor-selective zeros.
3. Establish uniform optical discrimination while charging every physical resource.
