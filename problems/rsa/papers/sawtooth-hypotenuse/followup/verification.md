# Proof and verification scope

**Dom the Developer** · December 6, 2026

## Written general proofs

The paper and accompanying proof notes establish the same-row hypotenuse bound and its sharp constant, the gcd decoder, the extension to interpolated crossings from any sample anchor, the two-anchor corrected squared-distance identity and margins, and the three-anchor cancellation invariant. The finite-integral bridge explicitly relies on the threshold theorem in the accompanying calculus paper. These are written mathematical proofs. This follow-up contains no new Lean development.

## Exact finite checks

[verify_triangles.py](verify_triangles.py) constructs each target from an explicit pair of supplied primes. Its prime fixtures end at 97; 101 is used only as the next-prime sentinel. The largest supplied target is 8,633. The script accepts no arguments and implements no arbitrary-input factor solver.

The verifier uses only standard-library integers, `Fraction`, integer square roots, and gcd. All assertions use exact arithmetic. The published [verification.json](verification.json) records these successful checks:

| Check | Count |
| --- | ---: |
| Same-row chord checks across 300 supplied pairs, counting both orientations | 4,600 |
| Correct-row left crossings across 276 odd supplied pairs | 276 |
| Incorrect-row left crossings | 2,910 |
| All sample-anchor diagonals at these crossings | 54,266 |
| Three-anchor combinations, including incorrect anchor rows | 6,300 |

The exact counterexample records include the right-guide failure at 21, the literal middle row at 51, and the two-step lower-median trace at 143. The N=51 fixture has the unique candidate list `[11, 13, 17]`; the N=143 trace starts with `[13, 17, 19, 23, 29, 31, 37, 41, 43, 47]`.

The finite crossing checks use the condition `2*m <= N <= m*previous_prime(m)` over the fixed candidate primes. They are not a claim to enumerate the complete candidate domain for every supplied target. The two named midpoint examples separately check their full stated domains.

The sample-chord checks test both the `1/8` excess bound and the sharp bound algebraically. The interpolated crossing checks directly test the `1/8` bound, exact rounding, the gcd identity, and the squared-left-length membership test. The sharper `sqrt(26)-5` crossing bound follows from the written convex-extension proof.

## Figure precision and interpretation

Figure coordinates, squared lengths, and comparison values are derived from exact rational fixture data. Decimal labels and plotted coordinates are display approximations. Numerical coordinate lengths use `dx^2 + dy^2`; axes may be scaled differently for legibility. The original hypotenuse is a straight chord, not the bent sawtooth polyline. The actual-middle plot shows the true row only partially, as labeled.

## Runtime scope

The checks report no timings and support no scaling claim. A constant-accuracy distance decoder is conditional on obtaining the correct distance. A logarithmic number of higher/lower queries is conditional on evaluating each query and constructing any needed anchors at a justified cost. The finite-integral threshold has a known accuracy gap, but the previously prescribed sampling mesh remains exponential in input bit length.

## Reproduction

Run `python verify_triangles.py` from any working directory; the output is written beside the script. The figure scripts write their data and images beside themselves. The complete publication files and their SHA-256 hashes are listed in [publication_manifest.json](publication_manifest.json). The source ZIP contains those files and the manifest; it excludes itself and temporary build products.

## Paths forward

A future claim of fast selection needs a uniform evaluator, a certified error bound, and complete bit-cost accounting. The present record provides exact targets and counterexamples against the stated substitutions.
