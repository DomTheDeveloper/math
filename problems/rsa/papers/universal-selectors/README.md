# Locating the Sawtooth: Universal Selectors from N

**Dom the Developer**  
**Manuscript dated December 6, 2026**

This research companion gives three explicit N-only constructions for the least divisor of every integer N ≥ 2: a smooth global minimum, a finite prefix integral, and a continuous triangular divisor map. It proves their recovery guarantees, records bounded interval-certified computations, and includes an explicit sufficient evaluation-cost bound.

The strongest completed evaluator bound here is **N · poly(log N)**, still exponential in the number of input bits. A general polynomial-time classical factorization algorithm is not established.

## Read and reproduce

- [Publication page](https://domthedeveloper.com/math/problems/rsa/papers/universal-selectors/)
- [IEEE-style paper (PDF)](paper.pdf)
- [LaTeX source](paper.tex)
- [Complete research report and proof appendices](REPORT.md)
- [Research bundle, including code and receipts](research.zip)
- [Code and recorded results](../../code/universal-selectors/)
- [Original Locating the Sawtooth paper](../locating-sawtooth/)

The report and bundle include the detailed mathematical audits, independent reviews, numerical scripts, figures, raw enclosures, timings, and the original inconclusive run alongside its retry. Reproduction commands and the recorded environment are documented in the bundle.

## Claim status

| Result | Status |
|---|---|
| Least-divisor target for every integer N ≥ 2 | Exact definition; primes and prime powers included |
| Global-minimum recovery at absolute accuracy 1/4 | Paper-level proof |
| Finite prefix-integral decision gap and binary search | Paper-level proof |
| Triangular-map area recovery at absolute accuracy 1/8 | Paper-level proof |
| O(N n^(3/2)) sufficient quadrature samples, with n the input bit length | Paper-level cost analysis; this specific scheme was not implemented |
| Adaptive certified integration | Fixed small experiments, with retained numerical receipts |
| New analytic results in Lean | Not formalized; no new Lean theorem claim |
| Polynomial-time classical evaluation for all N | Not established |

The original paper’s separate 39-theorem Lean artifact is unchanged. This companion is an IEEE-style research preprint; its publication here does not imply IEEE acceptance or a claim of novelty over all prior literature.

## The universal target and the original coordinate

For an integer N ≥ 2, define

$$
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
$$

This is the least prime divisor, with d*(N) = N for prime inputs. Repeated extraction yields the full prime factorization. The input 1 has the empty factorization; negative inputs reduce to their sign and absolute value. Zero is outside this finite factorization specification.

The original prime-row map represents only products of two distinct primes. For such an input N = pq with p > q, the selected rotated left guide follows directly:

$$
q=d_*(N),\qquad p=\frac{N}{d_*(N)},\qquad u_L=-\frac{2N}{d_*(N)}.
$$

Prime ranks and neighboring primes, when required for other original-map coordinates, have additional computational costs.

## Three recovery guarantees

Put n = ⌊log₂N⌋ + 1 and

$$
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad t>0.
$$

**Global minimum.** For

$$
M_N=\min_{2\le t\le N}\{t+N^3E_N(t)\},
$$

the proved bound is

$$
d_*(N)-\frac1{16N^3}\le M_N\le d_*(N).
$$

A certified approximation with absolute error at most 1/4 rounds to the exact divisor. A local minimum does not satisfy the required global certificate.

**Finite prefix integral.** For integer 1 ≤ B ≤ N, let

$$
J_N(B)=\int_{3/2}^{B+1/2}e^{-4N^2nE_N(t)}\,dt.
$$

Without a divisor in [2,B], this integral is at most N⁻⁷; with one, it is at least 2N⁻⁷. Absolute error at most 1/(4N⁷) and threshold 3/(2N⁷) decide the predicate exactly. Binary search requires O(n) integral queries and O(n) accuracy bits. These are query and precision bounds; evaluation work remains to be charged.

**Triangular divisor map.** The indicator

$$
\delta_N(k)=\lfloor N/k\rfloor-\lfloor(N-1)/k\rfloor=[k\mid N]
$$

places a unit-height triangle on [k,k+1] precisely for divisors k ≥ 2. The full domain extends through N+1 so that prime inputs have a final tooth. For integer 1 ≤ B ≤ N,

$$
A_N(B)=\frac12\#\{d\in\mathbb Z:2\le d\le B,\ d\mid N\}.
$$

Absolute area error at most 1/8 and threshold 1/4 suffice for binary search. Efficient full area evaluation implies factorization. A reverse polynomial-time reduction for the full prefix divisor count is not asserted; its Boolean threshold has the immediate factorization equivalence.

The first peak is (d* + 1/2, 1) at 0° and (−1, d* + 1/2) after a 90° counterclockwise rotation. This universal map is a new enumeration, distinct from the original prime-row sawtooth.

![Universal divisor map for N = 45, its prefix area, and its 90-degree rotation](figures/universal-divisor-map.png)

## Strongest completed evaluation bound

The balanced coordinate z = t − N/t, a retained-interval construction, and a complex-strip estimate give a certified sufficient scheme with fewer than

$$
108N\lceil\sqrt n\rceil(4n+4)=O(Nn^{3/2})
$$

elementary-function samples, each at polynomial bit cost. The resulting **N · poly(n)** upper bound remains exponential in input length and is worse than elementary trial division. It is not a lower bound on other possible integrators.

This particular high-order scheme was not used in the recorded experiments. An input-specific prefix table can share the same sample order across all endpoints and requires O(Nn) stored bits. Its construction belongs in the first-answer runtime.

## Recorded certified experiments

The numerical implementation uses python-flint 0.9.0 and Arb’s adaptive interval integration. Decisions require finite returned enclosures strictly separated from the exact threshold. The integrator receives no divisor locations; completed small-input answers are validated afterward. Numerical helper inputs are capped at 4096.

All 11 fixed prefix queries were correctly certified. All 63 integral binary searches for N = 2,…,64 completed in about 1.06 seconds in the recorded environment.

| N | Bits | Least divisor | Queries | Callbacks | Seconds |
|---:|---:|---:|---:|---:|---:|
| 91 | 7 | 7 | 6 | 11,169 | 0.041 |
| 323 | 9 | 17 | 8 | 52,086 | 0.201 |
| 1147 | 11 | 31 | 10 | 222,601 | 0.864 |
| 3599 | 12 | 59 | 12 | 856,845 | 3.337 |

The table records completed searches. The original N = 3599 attempt was inconclusive at a 50,000-callback per-query budget. One retry at 250,000 per query succeeded. Both receipts are preserved; together those attempts used 906,848 callbacks and about 3.53 seconds. Timings are observations on one host, and callback counts are not bit-operation counts. Four observations do not establish a scaling law.

![Measured callback costs for four completed certified searches](figures/certified-evaluation-cost.png)

A separate 511-case decoder check used an explicit divisibility oracle and is not an integral experiment.

## Further routes and the open evaluation task

The report examines parabolas, derivatives, negative and complex coordinates, other geometries, factorial-gcd predicates, modular witnesses, graphs, and spectra. It records the missing data or computational work in each route, including the factor sum required by a factor-root parabola and nonreal cancellation zeros of the holomorphic energy.

The central remaining targets are a polynomial-time certified global minimum within 1/4, a direct fast decision of the prefix-integral threshold, or a compressed candidate search with a proved total bit-cost bound. The formulas and recovery guarantees are available for every N ≥ 2; a uniform fast classical evaluator remains unproved.
