# Reproducing the fixed evidence

**Dom the Developer · December 8, 2026**

Run from the publication directory with Python 3.10 or later. No external Python packages are required.

```sh
python3 code/verify.py --check
```

To regenerate the three data files, run `python3 code/verify.py --write`, followed by the check command. The script accepts no arbitrary modulus or search-size parameter. Its fixed cohort consists of all 300 distinct pairs among the first 25 primes, from 2 through 97. The products have 3–14 bits; the largest is 8633. The inputs are generated from known small factors.

## Exact arithmetic evidence

The 300-row [CSV](../data/coordinate-checks.csv) records each input, supplied factors, divisor-selector result, both coordinate formulas, and both decoders. All 10,300 literal divisor-indicator summands are checked against exact divisibility. Each row verifies:

- the unique smaller divisor selected in `2..isqrt(N)`;
- the original prime-pair plotting coordinate and its **prime-rank** decoder;
- the alternative all-integer-pair coordinate `J` and its **integer-factor** decoder;
- the decoded product and `J < N²/8`.

The [exact summary](../data/exact-checks.json) records counts, cohort limits, the prime-count table size, and the `N=221` example (`i=21`, `J=117`). No floating arithmetic is used for these checks. The script constructs a small prime-count table through 4316; that precomputation is not treated as free in a scaling claim.

## Floating illustrations

The separate [physics observations](../data/physics-observations.json) record the positive stationary well at `sqrt(221)` and fixed optical examples at `N=11111` and `N=26671`. Phase residues are reduced by exact integer arithmetic before evaluating trigonometric functions. The reported energies, curvature, and intensities use binary64 arithmetic and are rounded to 12 decimal places. These are numerical illustrations, not rigorous interval certificates or physical measurements. The check permits absolute variation up to `1e-10` in these observations to accommodate platform math libraries; all discrete metadata must match exactly.

The stationary-point and curvature arguments are proved in the manuscript. Numerical values do not substitute for those proofs. The phase model evaluates already specified candidates and does not demonstrate uniform factor retrieval.

## Scope and costs

No unknown 2048-bit factor-recovery trial, hardware experiment, performance benchmark, or Lean kernel check is performed. Literal evaluation of the displayed divisor sums visits `isqrt(N)-1` terms; the finite implementation is evidence for the identities, not an efficient general evaluator. A complete retrieval claim must include construction, setup, online evaluation, verification, retained index storage, and peak workspace.

## Paths forward

Establish an efficient N-only coordinate evaluator with a proved error and cost bound, or a physical construction with complete setup and readout costs. Keep that open task separate from the fixed checks packaged here.
