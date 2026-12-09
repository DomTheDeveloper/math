# Verification scope

**Author:** Dom the Developer

**Date:** December 8, 2026; revised December 9, 2026

## Written proofs

The manuscript supplies complete written arguments for the original row index, floor-difference divisor selector, integer-pair coordinate and inverse, polynomial equivalence of selected-J evaluation and promised factor retrieval, prescribed-time motion transformations, a stable nonfactor equilibrium at sqrt(221), ideal interference selectivity, and a near-factor contrast bound.

The December 9 revision adds four results: recovery from a certified coordinate interval of width at most isqrt(N); a compressed-prefix reduction with explicit 4096-bit precision budgets; a bound trading interval width for candidate count; and an exact integer classification of the symmetry equilibrium's curvature for every positive integer N. The motion readout bounds are relaxed using the interval theorem. The written proofs and their numerical constants were independently audited, including closed endpoints and the balanced-factor assumptions.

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

## Certified constructed products through 4096 bits

~~~sh
python3 code/verify_large.py --check
~~~

The [public fixtures](data/large-fixtures.json) contain two products at each of 128, 256, 512, 1024, 2048, and 4096 bits. Their 24 factors have exact Proth primality certificates, and each product's actual bit length is checked. Fixed public seeds and a bounded candidate schedule determine the fixtures without selecting them for coordinate or curvature outcomes.

The [large exact evidence](data/large-exact-checks.json) verifies every certificate, complete-coordinate round trip, supplied-prefix round trip, product, bin width, row count, parity result, and bit budget. It also records the N-only curvature classification, rational enclosures of the fractional square root, and 72 large row endpoints.

| Check | Result |
|---|---:|
| Constructed prime products | 12 / 12 |
| Prime certificates | 24 / 24 |
| Actual maximum product width | 4096 bits |
| Factor widths in both maximum-size cases | 2048 and 2048 bits |
| Full J width in both maximum-size cases | 4095 bits |
| Discarded low coordinate bits | 2047 |
| Retained prefix in both maximum-size cases | 2048 bits |
| Raw candidate counts, maximum-size cases | 2 and 1 |
| Odd candidate counts | 1 and 1 |
| Small integer-pair round trips | 4,851 |
| Row-boundary values of p | 510 |
| Interval checks | 33,957 |
| Small odd-product prefix decodes | 1,176 |

The interval checks include widths 0, s−1, s, and s+1, where s = isqrt(N), together with centered intervals and dyadic bins. Width s+1 is tested with the wider three-row bound. The named N = 323 case tests a bin crossing rows 19 and 20. At N = 15, the interval [3,7] contains the selected J = 5 and meets three raw rows, showing why the two-row guarantee is not automatically valid at width s+1.

An additional 12 discarded bits leave prefixes of 2036 bits in the two 4096-bit cases. The observed raw candidate counts are 2408 and 2107, within the proved bound of 4097; the known factor is contained. Only membership and the bound are checked for this wider prefix. A full candidate scan is not claimed.

Both 4096-bit fixtures have positive symmetry curvature. The complete fixed cohort includes both signs. These classifications follow the integer theorem, without floating trigonometric evaluation at large inputs.

**Evidence limit:** the generating factors are retained and used to prepare every coordinate prefix. These are exact conditional decoding checks, not unknown-factor retrieval experiments.

## Measured software operations

The [benchmark record](data/large-benchmark-observations.json) uses medians of 101 repetitions for prefix preparation from known factors, conditional prefix decoding, N-only curvature classification, and product verification. Prime-certificate verification uses three repetitions. Clock overhead is retained, and these measurements are observations in the recorded Python environment rather than universal speed guarantees.

| Operation on 4096-bit fixtures | Case 1 | Case 2 |
|---|---:|---:|
| Prefix preparation from known factors | 11.847 µs | 11.858 µs |
| Supplied-prefix decoding | 38.638 µs | 39.500 µs |
| N-only curvature classification | 9.594 µs | 9.354 µs |
| Product verification | 3.686 µs | 3.696 µs |
| Both prime certificates | 39.0843 ms | 39.2342 ms |

The [construction record](data/large-generation-observations.json) reports 6.695138169 seconds total for discovery of the 24 fixture primes. This is construction of public known-factor inputs, not construction of an N-only retrieval index.

Each 4096-bit prefix contains 256 payload bytes. Peak additional traced Python allocation during its decoding is 3,564 bytes, measured separately from timing. This excludes preallocated inputs, interpreter resident memory, and shared libraries. The records distinguish no lookup-table entries from the nonzero supplied-prefix information.

The unimplemented N-only prefix constructor prevents a complete first-answer or amortized unknown-factor runtime. Both are explicitly unresolved in the data. The exact checks also pass with Python optimization enabled; checks use explicit requirements rather than removable assertions.

## Floating illustrations

The potential and optical data use Python binary64 trigonometric functions. Phases are reduced with exact modular arithmetic before trigonometric evaluation. The stored observations have 12 decimal places and are compared with absolute tolerance 1e-10. They are not certified numerical intervals.

At N=221, the observations are energy 0.333665983834 and curvature 25.990660074577 at sqrt(N). An exact integer check confirms 89/6 < sqrt(221) < 15; the manuscript uses this bracket to prove positive curvature.

At N=11111, the nonfactor 101 has intensities 0.953490132143, 0.625903432722, and 0.220174547550 for quadratic four-term, cubic four-term, and cubic eight-term sums. Factor 41 gives intensity one in each fixed case. The additional N=26671 resonance has exact residues [0,1,1] for d=127, M=3, j=7 and intensity 0.999456184984. The largest optical example is 15 bits.

The four original figures show known finite inputs and sampled mathematical curves. They are not hardware experiments. Their source is figures.py. The fifth figure, generated by large_figures.py, shows exact coordinate rows and a proved bit budget; it is not a numerical dynamics simulation.

## Publication checks

The PDF is compiled from paper.tex with Tectonic and uses the author metadata Dom the Developer. The revised manuscript's pages and all five figures were rendered and visually inspected. The page count, final TeX log status, reproduction outcomes, local-link check, and artifact hashes are recorded in verification.json.

The reading page uses responsive CSS and local figure assets. Its internal file links were checked programmatically; no live browser rendering is claimed.

The first attempted local latexmk build could not find pdflatex.fmt. Tectonic successfully built the same TeX source. A complete TeX Live installation can also use latexmk. This environmental fallback does not change the manuscript.

## Resource and 4096-bit status

No unknown 2048- or 4096-bit factor recovery is performed. No general fast selected-coordinate or selected-prefix evaluator, complete sixth-root algorithm, new polynomial-time classical factoring algorithm, or physical timing result is established.

The resource model records reusable construction, per-input setup, online evaluation, verification, index storage, and peak workspace. The small verifier reports exact work counts and table sizes. The large verifier adds measured operation costs with the supplied-prefix dependency explicit. Neither dataset assigns a finite runtime to the missing N-only evaluator.

The negative examples concern particular motion and interference models. They are not general lower bounds on factorization or physical computation.

## Paths forward

1. Build a fast N-only prefix evaluator or a certified coordinate interval of width at most isqrt(N), with complete costs.
2. Use the exact symmetry-curvature diagnostic while proving global dynamics and readout guarantees.
3. Establish uniform optical discrimination while charging every physical resource.
