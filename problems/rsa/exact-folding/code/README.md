# Exact rational tent folding

Public byline: **Dom the Developer**.

This standard-library Python implementation evaluates

\[
T^{\circ k}(a/d),\qquad T(x)=1-|2x-1|,
\]

exactly for integers `d > 0`, `0 <= a <= d`, and `k >= 0`. It evaluates a
recursive folding function directly. It does not invert the prime-product
sawtooth ordering or recover unknown factors or cryptographic keys.

## Formula and scope of the efficiency claim

Put `r = (2**k * a) mod (2*d)`. Then the unreduced result is

\[
T^{\circ k}(a/d)=\frac{d-|d-r|}{d}.
\]

The implementation uses modular exponentiation, so it never constructs
`2**k` or enumerates the `2**k` branches of the iterated map. If `d` has `b`
bits and `k` has `L` bits, ordinary binary modular exponentiation establishes
a conservative **O(b²(1 + L))** schoolbook bit-operation bound. This is a
uniform bound for every valid input, including even denominators. It is not
a promise of a particular elapsed time for all inputs. Input depth matters:
`k = 2**b + 1` has `b + 1` bits, giving O(b³) under that bound.

For completeness, define `R(u) = 1 - abs(1 - (u mod 2))`. Its periodicity
and symmetry give `T(R(u)) = R(2*u)`, and `R(x) = x` on `[0,1]`. Induction
therefore gives `T**k(x) = R(2**k*x)`; substitution of `x = a/d` proves the
formula. `k = 0`, both endpoints, and denominator 1 are included.

## API and command line

```python
from exact_tent import tent_fold, tent_fold_numerator

assert tent_fold_numerator(3, 10, 10**12) == 8
assert str(tent_fold(3, 10, 10**12)) == "4/5"
```

From this package's root (the directory containing `code/` and `experiments/`):

```sh
python code/exact_tent.py --numerator 3 --denominator 10 --depth 1000000000000
python code/test_exact_tent.py --report experiments/test_results.json
python code/benchmark_folds.py --bits 2048 --output-prefix experiments/folds_2048
python code/benchmark_folds.py --bits 4096 --output-prefix experiments/folds_4096
python code/benchmark_folds.py --bits 8192 --output-prefix experiments/folds_8192
```

The CLI accepts decimal integers or explicitly prefixed hexadecimal, octal,
and binary integers. It emits exact hexadecimal integers in JSON. Inputs
must be integers; Python booleans and floating-point values are rejected by
the API. The returned numerator uses the original denominator unless the
`Fraction` wrapper is requested.

The optional public 2048-bit example from earlier work can be included with
`--known-factor-json experiments/public_known_factor_2048.json`. Both factors
were already published; the program checks their product and uses it only
as an arithmetic input. This optional fixture is not a recovery target.

## Verification and benchmark design

The test suite independently applies the defining recurrence using exact
`Fraction` arithmetic over 70,752 small cases. It also covers invalid domains,
zero depth, both endpoints, even denominators, known giant-depth values,
composition, CLI behavior, and 24,960 odd-denominator gcd-invariant checks.

At each requested bit length the benchmark uses eight exact-bit denominators:
the lowest and highest endpoints and their neighbors, alternating bits, and
three reproducible SHAKE-256-derived integers with controlled parity. The
three depths are `b`, `10**12`, and `2**b + 1`. Each main input is `a = 1` and
has three separately timed online calls by default.

Every benchmark case is checked with an independent binary exponentiation
implementation using the equivalent expression

\[
\frac{2\min(s,d-s)}d,\qquad
s=(2^{k-1}a)\bmod d\quad(k\ge1).
\]

This reference uses modulus `d` and exponent `k - 1`, rather than the
production modulus `2*d` and exponent `k`. Further checks compare a literal
17-step prefix followed by direct evaluation, and verify input numerators
`0`, `d`, `d//2`, and `d-1` against that independent reference.

The JSON records exact inputs, exact outputs, raw timing samples, verification
results, deterministic generation rules, and SHA-256 hashes of the code.
The CSV contains one row per timed online call. Construction, setup, online
evaluation, and verification times are separate. The operation counts refer
to the reference binary algorithm, not to CPython's internal `pow` routine.
Peak memory was not measured. No answer index is precomputed.

## Limits of the result

The proof covers all valid rational inputs; a benchmark samples their runtime.
Neither statement proves an efficient prime-product index inverse. In
particular, for an odd denominator `d`, folding preserves
`gcd(output_numerator, d) = gcd(a, d)`. The direct fold at `a = 1` therefore
does not reveal a nontrivial factor by taking that gcd.

## Paths forward

**Proved:** exact direct evaluation and its bit-complexity bound.

**Measured:** runtime and exact verification for the recorded inputs only.

**Open:** an efficient arithmetic identity that maps an unknown prime product
to its sawtooth index, or aggregates candidate divisor information without
performing the candidate search. No such inverse is implemented here.
