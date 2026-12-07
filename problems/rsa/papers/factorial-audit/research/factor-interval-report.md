# Public factor intervals: bounded exact audit

By Dom the Developer.

## Result

For products of two odd primes of the same known bit length, the public lower bound shortens the guaranteed factor interval. Every fixed test passed. The shortening improves the number of product terms; it does not establish an improved asymptotic exponent or a measured speedup.

## Recovery theorem

Let `N=pq`, `q<p`, with both primes of bit length `k`. Put `a=2^(k-1)`, `P=2^k-1`, `B=floor(sqrt(N))`, and `L=max(a,ceil(N/P))`. Then `p<=P` gives `q=N/p>=N/P`, and the known factor size gives `q>=a`. Thus `L<=q<=B<p`. The interval product contains `q` and no multiple of `p`; odd filtering retains `q`. Its gcd with `N` is exactly `q`. Prime squares are handled by an exact integer-square-root check before this comparison.

The existing balanced binomial selector also permits the product over `(floor(B/2),B]`: its denominator is coprime to `N`. Since `B<P<2a`, we have `floor(B/2)<a<=L`; the tightened interval lies inside that upper half.

## Exact term counts

Writing `m=floor(B/2)`, the counts are:

| Product | Exact number of terms |
| --- | ---: |
| Full factorial, including the harmless factor 1 | `B` |
| Full odd factorial, including 1 | `floor((B+1)/2)` |
| Upper-half numerator | `B-m` |
| Odd upper-half numerator | `floor((B+1)/2)-floor((m+1)/2)` |
| Tightened interval | `B-L+1` |
| Odd tightened interval | `floor((B+1)/2)-floor(L/2)` |

For a dense batch evaluation of a product with `H` terms, `sqrt(H)` is the leading size proxy. It suppresses polynomial factors in the input length, logarithmic overhead, constants, and memory effects. It is not an observed runtime.

## Bounded verification

Result: **PASS — 75,514 exact assertions, zero failures.** Floating square-root values appear only as illustrative model outputs; the non-improvement inequality is certified using exact positive integer counts and the square expansion described below.

The fixed domain contains 4,212 unordered equal-bit prime pairs for `k=3..10`. Of these, 170 squares pass the explicit square-root shortcut and 4,042 distinct pairs are checked against all six product variants. Known fixture factors are used only to verify expected answers. The program accepts no input modulus.

| Factor bits k | Distinct pairs | Largest odd tightened count | Median sqrt-count ratio versus full odd product | Maximum ratio |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 1 | 1 | 0.577350 | 0.577350 |
| 4 | 1 | 1 | 0.408248 | 0.408248 |
| 5 | 10 | 3 | 0.447214 | 0.522233 |
| 6 | 21 | 6 | 0.447214 | 0.522233 |
| 7 | 78 | 13 | 0.468781 | 0.537484 |
| 8 | 253 | 27 | 0.468521 | 0.544705 |
| 9 | 903 | 53 | 0.461380 | 0.541126 |
| 10 | 2775 | 106 | 0.465207 | 0.541126 |

A smaller ratio means a smaller structural proxy only. It must not be described as a benchmark speedup. The JSON separately summarizes products with exactly `2k` bits.

## What changes asymptotically

Let `r=a/P`. Since `max(a,N/P)>=sqrt(a*N/P)`, the interval bound implies `L>=sqrt(N)*sqrt(r)`. Hence the odd count `H` satisfies `H <= B*(1-sqrt(r))/2 + 1`. As `k` grows, `r` approaches 1/2. The limiting worst-envelope term fraction relative to `B` is `(1-1/sqrt(2))/2`, approximately 0.146447. Relative to the full odd product, the leading term fraction is at most `1-1/sqrt(2)`, approximately 0.292893, giving a square-root proxy ratio of approximately 0.541196. These are asymptotic envelope calculations with rounding terms; the finite table retains exact counts.

The count remains on the order of `sqrt(N)` whenever `B-L` is a fixed positive fraction of `sqrt(N)`. For example, take distinct primes in `[23a/16,3a/2]` for growing powers of two `a`. These products have exactly `2k` bits. For sufficiently large `a`, `B>=23a/16` and `L<=9a/8+1`, so `B-L>=5a/16-1` and the odd count is at least `5a/32-1`. The prime number theorem supplies distinct primes in such fixed relative intervals for sufficiently large `a`. Therefore the guaranteed worst-case dense-batch exponent remains `N^(1/4)` up to logarithmic factors. The improvement is in the input interval and constants, not a new general exponent.

## Dyadic splitting audit

The superficially short recurrence splits an arithmetic-progression product of `H` terms into its even-index and odd-index subsequences. The child counts are `ceil(H/2)` and `floor(H/2)`, summing exactly to `H`. At every depth the represented terms still total `H`; the fully expanded tree has `H` leaves and `2H-1` nodes, although its depth is only `ceil(log2(H))`.

Evaluating each child separately with the same dense-batch proxy gives `sqrt(ceil(H/2))+sqrt(floor(H/2))`, which is strictly greater than `sqrt(H)` for `H>=2`. At depth `j` with equal groups the total is `sqrt(2^j*H)`. Literal dyadic splitting therefore supplies no work reduction. A future algorithm sharing work between unequal evaluation points would require a different analysis; this audit is not a general lower bound against all compressed evaluators.

The verifier uses an exact certificate for this comparison: each child count `c_i` is a positive integer and their sum is `H`. Expanding the square gives `(sum sqrt(c_i))^2 = H + 2*sum_(i<j) sqrt(c_i*c_j) >= H`. Thus no floating-point comparison is counted as an exact assertion. Floating square roots in the JSON only illustrate the already established inequality.

The dyadic audit checked 109 fixed sizes, including every distinct tightened odd count observed in the prime-pair domain and additional examples through 1023 terms. All partition, depth, leaf, node, and proxy checks passed.

## Two fixed algebra counterexamples

**A composite modulus does not support the claimed finite-field character formula.** Set `N=187=11*17`, `d=3`, `K=(N-1)/d=62`, and `x=2`. The inverse-power residue is `u=2^(-62) mod 187=157`. Both `gcd(x,N)` and `gcd(u,N)` are 1, yet `u^3 mod 187=115`, not 1. Furthermore, `gcd(115-1,187)=1`. The facts that `d` divides `N-1` and `x` is invertible do not make `u` a d-th root of unity modulo a composite `N`. This refutes that specific transfer of finite-field character algebra; it does not rule out all character-based constructions.

**Cyclotomic divisibility of a product need not pass to either factor.** Define `Phi3(z)=z^2+z+1`. For `N=35=5*7` and `d=13`, `Phi3(35)=1261=13*97`, while `Phi3(5)=31` and `Phi3(7)=57` are both nonzero modulo 13. Also, `5^3-1` and `7^3-1` have respective remainders 7 and 4 modulo 13. Thus a divisor of `Phi3(p*q)` need not divide either factor's cyclotomic value or either `p^3-1` or `q^3-1`.

## Reproduction

Run `python3 verify_factor_intervals.py` without arguments. It writes `factor-interval-results.json` and this report. No timings, arbitrary-target factoring, or RSA-size recovery are performed.
