# Bounded verification of HILO block-product identities

**Author: Dom the Developer**

This is a reproducibility harness for fixed, small arithmetic examples. It
contains every distinct pair of the 17 primes at most 59: 136 semiprimes, with
largest product `3127 = 53 * 59`. It accepts no input number, reads no target
list, accesses no network, and does not test cryptographic keys or challenges.

## Reproduce

The recorded run used Python 3.12.16 and `python-flint` 0.9.0. Install the pinned
dependency from `requirements.txt` in a suitable Python environment, then run:

```bash
python verify_toy_identities.py
```

The script can also be invoked by its path from another working directory. It
writes `results.json` and `timing.csv` beside itself. Fixtures, arithmetic, and
check counts are deterministic; elapsed times depend on the machine and run.
Arguments are rejected, and no packages are downloaded by the script.

## Exact identities checked

Let `N = p*q`, where the fixture labels satisfy `q < p` and both are prime, and
let `S = isqrt(N)`. For **every** integer `B` from 0 through `S`, the harness
checks the floor-difference detector

\[
D_N(B)=\sum_{d=2}^{B}
\left(\left\lfloor N/d\right\rfloor-
      \left\lfloor(N-1)/d\right\rfloor\right)
=\mathbf 1[q\le B].
\]

Each summand is exactly the divisibility indicator for `d`. The prefix product
`2 * 3 * ... * B`, reduced modulo `N`, therefore has gcd `q` with `N` precisely
when `q <= B`; otherwise its gcd is 1. Empty products have value 1.

For the suffix product over `B+1,...,S`, the gcd is `q` exactly when that
interval contains **any multiple** of `q`:

\[
g=\gcd\!\left(N,\prod_{d=B+1}^{S}d\right),\qquad
g=q\iff\lfloor S/q\rfloor>\lfloor B/q\rfloor.
\]

The correct suffix threshold rule, for `B >= 1`, is

\[
\boxed{D_N(B)=\mathbf 1[g\le B].}
\]

Indeed `g` is either 1 or `q`, because `p > S`. If `q > B`, the suffix contains
`q` itself and `g = q > B`. If `q <= B`, either possible gcd is at most `B`.
Testing `g == 1` instead would be wrong: for `N = 39`, `B = 4`, the suffix
`5 * 6` has gcd 3 although the threshold bit is 1. This example is an explicit
regression fixture.

The selector evaluates the shorter interval: `[2,B]` or `[B+1,S]`. Its length
is exactly `min(B-1, S-B)` for `B >= 1`. Thresholds `B = 0`, `B = 1`, and `B = S`
return their promised Boolean endpoints without an interval product. The
constant endpoint bit at `B = S` is **not a recovered factor**; the separate
factor-bearing gcd identities are checked independently.

### Upper-half certificate

For every one of the 136 fixtures the harness also verifies

\[
\gcd\!\left(N,\prod_{d=\lfloor S/2\rfloor+1}^{S}d\right)=q.
\]

Write `a = floor(S/2)`. If `q > a`, the interval contains `q`. If `q <= a`, its
length `S-a` is at least `q`, so it contains a multiple of `q`. None of its
entries is divisible by `p > S`. This proof explains the identity independently
of the finite checks.

The top third is not a universal substitute: `N = 95`, `S = 9`, and the interval
`7,...,9` give gcd 1. That is the second explicit regression fixture. The
upper-half observation changes the interval length by a constant factor and
does not change the theoretical exponent.

## Block polynomial and actual tree implementation

For an interval `[low,high]` of length `L > 0`, set

\[
m=\lceil\sqrt L\rceil,\quad h=\lfloor L/m\rfloor,\quad
F(X)=\prod_{j=1}^{m}(X+j).
\]

The interval product is exactly

\[
\left(\prod_{i=0}^{h-1}F(low-1+im)\right)
\left(\prod_{d=low+hm}^{high}d\right)\pmod N.
\]

The second product is the tail and may be empty. The script builds `F` with a
balanced product tree, builds a second product tree with factors `X-x_i`, and
propagates polynomial remainders down that tree. Polynomial multiplication and
division are performed by `python-flint`'s `nmod_poly` backend. Every divisor in
the remainder tree is monic, so no inverse of a difference between points is
needed.

The harness compares each full interval residue with direct modular
multiplication, and checks individual block values independently. Four further
stress fixtures use composite moduli, repeated points, and nonunit differences
between points; their 24 output values are checked by independent scalar Horner
evaluation. This avoids relying only on a final product that might already be
zero modulo a factor.

`nmod_poly` uses word-size moduli. This fixed toy harness is not an
arbitrary-precision implementation. Its tree structure illustrates the
mathematical construction; tiny-instance wall times do not establish a fast
asymptotic multiplication bound or a scaling advantage.

## Transcript check

For each known row `r = 2,...,17`, a reference binary search over those 16 rows
uses `b = int(r > midpoint)` and never exits early on equality. The four-bit
word is verified to represent exactly `r-2`, and consecutive midpoint changes
are verified to be the signed powers of two prescribed by binary search.
These are **known-row reference labels**, not a new factor-free HILO oracle.

The arithmetic predicate and block-product routines receive only `N` and the
queried threshold or interval. Known factor labels appear only in fixture
generation and expected-value checks.

## Recorded result

The recorded run passed every check:

| Check | Count |
|---|---:|
| Distinct prime-pair fixtures | 136 |
| Thresholds, including every `B = 0,...,isqrt(N)` | 3,045 |
| Prefix/suffix interval residue and gcd checks | 6,090 |
| Individual block values checked | 16,728 |
| Upper-half factor certificates | 136 |
| Boolean endpoint checks | 408 |
| Composite and repeated-point stress fixtures | 4 |
| Stress-point values | 24 |
| Specific regression fixtures | 2 |
| Binary-search rows / bits | 16 / 64 |

The instrumented verification pass took 0.192696794 seconds in the recorded
environment. This is a description of that run, not a performance guarantee.
The phase totals in `timing.csv` include repeated computations required by
cross-checking; they are not a fair head-to-head algorithm benchmark. Timings
also exclude interpreter startup and final output serialization.

Actual operation counts include 35,840 polynomial multiplications, 35,432
monic remainders, 33,487 scalar modular multiplications in block aggregation,
86,529 scalar modular multiplications in direct references, 8,866 gcd calls,
and 82,130 integer divisions in the floor-difference references. Polynomial
operations are counted as calls, not equated with single machine operations.
`results.json` contains the full fixture inventory, phase measurements,
regressions, and all 16 transcript records.

These checks establish reproducibility for the stated fixtures. General
identities rely on their proofs, and theoretical complexity bounds rely on the
specified arithmetic model rather than these toy timings.

## Supplement: odd intervals and scoped cutoff sharpness

This is a **separate** verification run. Its script and recorded data are
`verify_interval_refinements.py` and `refinement_results.json`; it does not
replace the original script, results, timings, or counts above. Run it with:

```bash
python verify_interval_refinements.py
```

For an odd distinct-prime semiprime, put `a = floor(S/3)`. Then

\[
\boxed{\gcd\!\left(N,
  \prod_{\substack{a<d\le S\\d\text{ odd}}}d\right)=q.}
\]

If `q > a`, the product includes `q`. If `q <= a`, the interval contains
`S-a >= 2a >= 2q` consecutive integers, so it includes an integer congruent to
`q` modulo `2q`, which is an odd multiple of `q`. No entry is divisible by
`p > S`. The count of odd factors is

\[
\left\lfloor\frac{S+1}{2}\right\rfloor-
\left\lfloor\frac{a+1}{2}\right\rfloor
\le\left\lceil\frac S3\right\rceil.
\]

The even case is handled separately by `gcd(N,2)`. This is a constant reduction
in the product length, not an improvement to the asymptotic exponent.

The supplementary implementation actually evaluates the stride-two block
polynomial

\[
F(X)=\prod_{j=0}^{m-1}(X+2j)
\]

at `first + 2*m*i` with product and monic remainder trees, then multiplies the
remaining tail. It reuses the original tree helpers without running or changing
the original harness. Every interval residue and every block value is checked
against an independent direct product.

The supplementary run passed 120 odd prime-pair certificates, all 16 even
prime-pair checks, and six exact rational-cutoff regressions. Including those
regressions, it independently checked 255 individual block values. Across the
120 odd fixtures, the refined intervals contain 958 factors; the all-integer
upper halves for those same fixtures contain 1,434 factors. Those counts do
not imply a wall-time speedup. This separate instrumented run took
0.002737682 seconds; its phase measurements are in `refinement_results.json`.

### What the cutoff optimality claim does and does not cover

For all-integer intervals of the form `(floor(c*S), S]`, no fixed `c > 1/2`
preserves the certificate for every distinct-prime semiprime. For odd-only
intervals of the same form, no fixed `c > 1/3` preserves it for every odd
distinct-prime semiprime. These are statements about these particular interval
families, not lower bounds for general factorization algorithms or other
choices of subsets.

Here is a floor-compatible proof. Let `k` be 2 for all integers or 3 for odd
integers, and first suppose `1/k < c < 1`. Choose a constant
`c^(-2) < lambda < k^2`. For arbitrarily large odd primes `q`, unconditional
prime distribution supplies a prime `p` with `lambda*q < p < k^2*q`. Take `q`
large enough that `q*(c*sqrt(lambda)-1) >= c`. Then

\[
S\ge\sqrt\lambda\,q-1,\qquad
\lfloor cS\rfloor\ge q,\qquad S<kq.
\]

For `k = 2`, the interval contains no multiple of `q`. For `k = 3`, it contains
no odd multiple of `q`, since the intervening multiple `2q` is even. In both
cases `p > S`, so the product gcd is 1. Values `c >= 1` give an empty interval
and fail immediately.

The prime-distribution input can be taken explicitly from Pierre Dusart,
*Estimates of Some Functions Over Primes without R.H.*, Proposition 6.8,
printed page 8 ([arXiv:1002.0442v1](https://arxiv.org/pdf/1002.0442)). It provides
a prime between `x` and `x*(1 + 1/(25*(ln x)^2))` for `x > 396738`. At
`x = lambda*q`, the upper multiplier is eventually less than `k^2/lambda`,
which supplies the required `p`. No unproved hypothesis is needed.

The six small regressions illustrate failure above the respective constants;
the infinite-family statement relies on the proof, not these six observations:

| Product type | `N` | `c` | `S` | Retained integers | Gcd |
|---|---:|---:|---:|---|---:|
| All integers | 473 | 21/40 | 21 | 12 through 21 | 1 |
| All integers | 611 | 11/20 | 24 | 14 through 24 | 1 |
| All integers | 95 | 3/5 | 9 | 6 through 9 | 1 |
| Odd only | 413 | 7/20 | 20 | 9, 11, 13, 15, 17, 19 | 1 |
| Odd only | 215 | 5/14 | 14 | 7, 9, 11, 13 | 1 |
| Odd only | 69 | 3/8 | 8 | 5, 7 | 1 |
