# Reproducing the fixed evidence

**Dom the Developer · December 8, 2026 · Revised December 9, 2026**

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

## Fixed large products and prime certificates

The separate large verifier uses only the Python standard library:

~~~sh
python3 code/verify_large.py --check
~~~

It checks two constructed products at each of 128, 256, 512, 1024, 2048, and 4096 product bits. Both factors have half the product's bit length. The [fixture file](../data/large-fixtures.json) retains the public generating factors, fixed seeds, and Proth certificates. For each factor P = k × 2^e + 1, exact checks verify that k is positive and odd, k < 2^e, and 3^((P−1)/2) is −1 modulo P. The manuscript proves why this certifies primality.

The prefix is computed from these known factors. Given the prefix and N, the decoder reconstructs its coordinate bin, decodes its endpoint rows, keeps admissible larger-factor rows, filters by odd parity, and verifies exact division. This is conditional recovery from a supplied prefix. There is no N-only prefix evaluator or arbitrary-input factor-search command.

The [large exact record](../data/large-exact-checks.json) includes 12 full-coordinate and prefix round trips, 24 primality certificates, 72 large row endpoints, and the integer-only symmetry-curvature classification. Each 4096-bit case drops 2047 lower coordinate bits and retains a 2048-bit prefix.

Small boundary checks cover 4,851 integer-pair round trips, 510 row-boundary values, 33,957 containing intervals, and 1,176 odd-product prefix decodes. The named N = 323 case checks a bin crossing two rows. A separate N = 15 case shows that a width s+1 interval can contain the correct coordinate and meet three raw rows. The additional 12-bit compression check verifies interval membership and the candidate-count bound; it does not scan the full wider candidate interval.

To regenerate the fixed public fixtures and exact evidence:

~~~sh
python3 code/verify_large.py --write
python3 code/verify_large.py --check
~~~

Discovery uses a bounded deterministic schedule, small-prime filtering, and the exact witness test. It is for these public arithmetic fixtures and makes no secure-key-generation claim. The generation observations are measured separately.

## Operation measurements

~~~sh
python3 code/verify_large.py --benchmark
~~~

This verifies the fixed cohort and writes the [benchmark observations](../data/large-benchmark-observations.json). Each inexpensive operation uses the median of 101 repetitions; pairwise prime-certificate verification uses three. The operations are prefix encoding from known factors, supplied-prefix decoding, an N-only curvature sign, and exact product verification. The recorded clock is perf_counter_ns and its overhead is not subtracted.

Memory is measured in a separate run using tracemalloc. It records peak new Python allocations during an operation, excluding preallocated inputs, interpreter resident memory, and shared libraries. The prefix payload is explicitly counted as input-specific information. No lookup table is used.

First-answer and amortized factor retrieval from N alone are recorded as unresolved. The repeated measurements do not include a missing N-only prefix constructor, and must not be presented as its runtime. Re-running the benchmark changes observed timings while leaving exact evidence unchanged.

## Floating illustrations

The separate [physics observations](../data/physics-observations.json) record the positive stationary well at `sqrt(221)` and fixed optical examples at `N=11111` and `N=26671`. Phase residues are reduced by exact integer arithmetic before evaluating trigonometric functions. The reported energies, curvature, and intensities use binary64 arithmetic and are rounded to 12 decimal places. These are numerical illustrations, not rigorous interval certificates or physical measurements. The check permits absolute variation up to `1e-10` in these observations to accommodate platform math libraries; all discrete metadata must match exactly.

The stationary-point and curvature arguments are proved in the manuscript. Numerical values do not substitute for those proofs. The phase model evaluates already specified candidates and does not demonstrate uniform factor retrieval.

## Scope and costs

No unknown 2048- or 4096-bit factor-recovery trial, hardware experiment, or Lean kernel check is performed. The software benchmarks cover only the conditional operations described above. Literal evaluation of the displayed divisor sums visits `isqrt(N)-1` terms; the finite implementation is evidence for the identities, not an efficient general evaluator. A complete retrieval claim must include construction, setup, online evaluation, verification, retained index storage, and peak workspace.

## Paths forward

Establish an efficient N-only prefix evaluator or certified coordinate interval of width at most isqrt(N), with a proved cost bound, or a physical construction with complete setup and readout costs. Keep that open task separate from the fixed checks packaged here.
