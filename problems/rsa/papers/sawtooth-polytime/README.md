# Locating the Sawtooth: The Polynomial-Time Question

**Dom the Developer — December 6, 2026**

[Reading page](index.html) · [IEEE-style PDF](paper.pdf) · [LaTeX](paper.tex) · [Complete research bundle](research.zip)

This eight-page follow-up investigates the evaluation step left open by
[Universal Selectors from N](../universal-selectors/). It gives complete
paper-level results for smaller penalties, necessary kernel scales,
complex and hypercomplex projection, geometry, spectral representations,
exact quotient grouping, certificates, and factor-sum localization.
**A uniform polynomial-time classical factorization evaluator has not been
established.**

## Seven-page continuation: Four Routes to Efficient Evaluation

[Continuation PDF](next-steps.pdf) · [Continuation TeX](next-steps.tex)

The separate continuation investigates all four proposed directions. Its
main gains are a powered Fourier filter of degree O(B log B), a matching
degree bound within an explicit uniform suppression model, a bounded
Boolean product with a constant gap, and stable Ramanujan extraction of
Lambert coefficients. It also classifies linear parabola probes and gives
exact ratio, logarithmic, hypotenuse, and factor-gap conditioning formulas.

The fourth-root Boolean batching connection is credited to prior work and
the existing factorial audit. No new best factoring exponent or uniform
polynomial-time evaluator is claimed.

- [Complete spectral extension](spectral-extension.md)
- [Boolean and geometric extension](boolean-parabola.md)
- [Bounded reproduction programs](../../code/sawtooth-polytime/)
- [Preserved records and continuation review](../../artifacts/sawtooth-polytime/)

The combined harness checked 36,668 valid prefixes for every N=2,...,4096,
using B in {2,3,5,8,13,21,34,55,64} whenever B<=N, with zero mismatches
in the powered sum, Boolean
product, and exact rational Ramanujan identity. Filter computations use
binary64, not interval certificates. An independent exact implementation
checked 16,128 pairs; the check sets overlap. All five earlier highlighted
integral examples pass the first Fermat square, limiting what their timings
demonstrate about factor gaps.

Rebuild with `tectonic -X compile next-steps.tex --keep-logs`. Supplied
figures use explicit formulas and bounded data.

## Eight-page paper: completed results

Let n be the bit length of N and d* its least divisor at least two.

- If d* <= U, the sufficient penalty lambda = N²U preserves decoding.
- For odd N >= 7, the original no-divisor integral bound requires
  beta >= N²(5 ln N + ln 2)/(10 pi²).
- The natural complex energy exceeds its real projection by at least
  (pi² - 1/16) times the squared imaginary norm. The same result holds
  for one quaternionic or octonionic variable.
- An exact quotient-block calculation evaluates one triangular-area
  prefix in O(min(B,sqrt(N)) n²) schoolbook bit operations. Independent
  prefix searches and repeated extraction cost O(sqrt(N) n³).
- Lambert-series interior values admit compressed evaluation; distant
  coefficient extraction has separate conditioning and aliasing costs.
- A finite Fourier sum approximates the divisor count to constant
  sufficient accuracy; its outer sum still requires an efficient evaluator.
- Boolean prefix decisions and full factorial-gcd evaluation have precise
  polynomial-time reductions to and from factorization.
- A certified polynomial-width interval containing a nontrivial factor
  sum permits polynomial recovery; constructing the interval remains open.

Neither the quotient-block bound nor the preceding smooth-integral bound
is a new best general factoring result. See the related
[Exact Recovery, Explicit Costs](../factorial-audit/) audit for classical
batching and broader benchmarks. Parameter restrictions and spectral
bounds here apply to specified objectives or representations, not to
arbitrary factoring algorithms.

## Complete proofs and review

- [Kernel scales and the smaller sufficient penalty](kernel-parameters.md)
- [Geometry, algebra, parabolas, quotient blocks, and factorial gcd](geometry-and-algebra.md)
- [Lambert and Fourier compression, conditioning, and representation bounds](spectral-compression.md)
- [Global certificates, reductions, and factor-sum promises](global-certificates.md)
- [Mathematical and visual review](research-review.md)
- [Original final build log](paper-build.log)
- [Publication manifest](publication-manifest.json)

## Figures and preceding papers

The reading page displays the exact published figures for both rotations,
the energy and its derivatives, and a shaded local integral. They are
served from the preceding edition and retain its scope.

- [Coordinates, four guides, and rotations](../locating-sawtooth/)
- [Universal selectors, calculus, and execution records](../universal-selectors/)
- [Five-page visual calculus companion](../sawtooth-calculus/)
- [Hypotenuse and constant-accuracy recovery](../sawtooth-hypotenuse/)
- [Original coordinate paper's separate Lean project](../../lean/projects/locating-sawtooth/)

No new numerical factoring experiment was run for this follow-up. The
preceding certified demonstration remains 4087 = 61 × 67, a 12-bit input.
No cryptographic-size recovery was performed. These new results have
paper-level proofs and do not extend the original coordinate paper's
39-theorem Lean artifact.

## Rebuild and integrity

Run `tectonic -X compile paper.tex --keep-logs` in this directory. The
included IEEEtran.cls supplies the class. The reviewed manuscript is eight
pages. Source and PDF bytes are preserved from the completed research note;
only their publication filenames changed.

Source SHA-256:
`a10051f4fffe91b9bffd5bb01aaa6d7637ce3c10a38fb87ce1416732c78992b1`

PDF SHA-256:
`34dda18a21a88bdb05a1ef19a1b14cb8dede666114ec26c9b76098ee09928344`

The bundle preserves the repository's papers, code, and artifacts layout
and contains both PDFs, their TeX, class, proof notes, figures, programs,
records, reviews, build logs, and reading pages. Manifest paths are
repository-relative. The manifest excludes itself and the ZIP
to avoid self-referential hashes. Rebuilding a PDF can change its binary
metadata even when the mathematical content agrees.

This is a research preprint in IEEE style, without a claim of IEEE
acceptance, external journal peer review, or novelty over all literature.

## Paths forward

1. Evaluate only the Boolean prefix decision when a complete count is unnecessary.
2. Compress the reciprocal-phase Fourier sum with constant certified error.
3. Exploit arithmetic structure in Lambert coefficient extraction while charging conditioning and setup.
4. Construct a certified factor-sum interval of polynomial width from N.

Every proposed acceleration must charge construction, setup, online work,
verification, index storage, and peak memory. A polynomial-time uniform
Boolean evaluator would supply the missing step; this paper does not
provide one.
