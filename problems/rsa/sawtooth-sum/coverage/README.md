# How many multipliers find a prime sum?

Dom the Developer · 14 December 2026 · Research preprint

[Interactive chart](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/coverage/) · [Companion paper](paper.pdf) · [Original manuscript](original.pdf) · [LaTeX](paper.tex) · [Reproduction package](checks.zip) · [Census](bands.csv)

The original 28-page manuscript describes the prime-pair sawtooth, four guides, factor sums and exact comparisons. The 15-page companion asks which pairs a weighted search can find before it runs out of candidates.

## What changed

- Two neighboring fractions suffice to measure the best weighted gap for a known ratio.
- For distinct primes in $[X,2X)$, testing the first $J$ heights at each multiplier up to $K$ gives a limiting success curve in $JK^{3/2}/X$. With $J=1$ and $K\sim X^{2/3}$, its limit is about 90.25%. The first budget covering every pair is asymptotic to $X/2$ for $J=1$.
- Section 10 proves a coverage bound for arbitrary fixed lists of multipliers and unequal numbers of initial heights. It leaves unrestricted choices from the product open.
- Section 11 classifies the noncardinal rational turns that give another lattice point at a rational width coefficient.
- Section 12 gives a factorial-free specialization of Lehman's method when the larger prime is less than twice the smaller one. It costs at most $1.515\lceil (N/5)^{1/3}\rceil$ candidate heights. The cost remains exponential in the input bit length.

## Counts and checks

| Bits per prime | Pairs | Multiplier for 90% | Multiplier for 100% |
| ---: | ---: | ---: | ---: |
| 14 | 379,756 | 420 | 3,192 |
| 18 | 57,765,126 | 2,585 | 57,840 |
| 22 | 9,847,026,280 | 16,171 | 985,056 |
| 24 | 131,947,697,778 | 40,602 | 4,014,012 |

The grouped census uses known primes. A separate product-only pass verifies one final witness for each band. For 281,133,345,319,999 the single-height rule first succeeds at multiplier 4,014,012. At multiplier 1 the second height already gives the sum 33,534,064. The variable-height pass recovered all 379,756 sums in the 14-bit prime band, with a maximum of 516 tests.

The original 120,500-case window sample was unspecified. The reproduction uses a disclosed 3,015,800-case grid. The preprint has no claim of peer review, formal verification or a general polynomial-time factoring algorithm.

## Reproduce

Run `sha256sum -c SHA256SUMS` in this directory, then unpack `checks.zip` and follow the included README. The census uses C++17. The other checks use Python 3.10 or later. Only quadrature requires NumPy. Compile `paper.tex` twice with XeLaTeX. The original PDF is preserved byte for byte.

[Parent study](../) · [256-bit follow-up](../256/) · [More research](../../)
