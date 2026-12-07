# Verification and claim scope

by Dom the Developer · December 7, 2026

## Proved statement

For all integers N > 0, 0 <= a <= N, and k >= 0, the exact tent-map iterate is

    T^k(a/N) = (N - abs(N-r))/N,  r = (2^k * a) mod (2N).

The paper supplies a mathematical proof for all such inputs. It also proves a uniform schoolbook bit-complexity bound O(b²(1+ell)), where b = bitlength(N) and ell = bitlength(k). At k = 2^b + 1, the bound is O(b³).

The proof concerns arbitrary finite depth. An infinite-iteration limit is not asserted.
The proof is a written mathematical proof; no Lean kernel verification is claimed for this publication.
The publication PDF was compiled from the supplied LaTeX with Tectonic and visually checked.

## Implementation and independent review

The production evaluator uses exact integer modular exponentiation. It accepts every integer denominator in the proved domain, including even denominators, N=1, endpoints, and depth zero.

A separate review of the evaluator and its focused tests found no arithmetic defect. It checked domain/type gates, the ordering of endpoint and depth-zero returns, output representation, and the separation between the arithmetic kernel and CLI conversion.

The CLI reports whether fraction reduction was performed. The unreduced-by-policy output can already happen to be in lowest terms.

The operation-count theorem uses an explicitly stated binary reference algorithm. Its counts are not claimed as instrumentation of the built-in Python power function, which can use a different multiplication schedule.

## Focused tests

The checked test receipt records:

- 7 unit tests, with zero failures or errors;
- 70,752 exact comparisons against independent iteration using Fraction arithmetic;
- 24,960 odd-denominator gcd-invariant checks;
- checks for invalid types and ranges, k=0, N=1, both endpoints, composition, giant finite depths, and CLI behavior.

See experiments/test_results.json. Independent recurrence checks establish finite implementation evidence; the paper proof establishes the universal identity.

## Large-width measurements

The benchmark contains 75 cases across 25 distinct denominators:

- eight standard denominator fixtures at each of 2048, 4096, and 8192 bits;
- an additional optional public-prime product at 2048 bits;
- three depths per denominator: b, 10^12, and 2^b + 1.

Every case records three individually timed online evaluations. There are 225 timed calls, 525 large correctness checks, and 150 repeat-output comparisons.

The standard inputs include a power of two, lower/upper boundary values, an alternating-bit input, and three deterministic SHAKE-derived inputs with controlled parity. No primality claim is made for the generic fixtures.

The independent large reference computes a residue modulo N using exponent k-1 and the equivalent numerator 2 min(s,N-s), whereas production computes a residue modulo 2N using exponent k. Further checks cover composition with a literal small prefix, endpoint inputs, and representative interior numerators.

All raw inputs and outputs are hexadecimal integers. All benchmark files are marked complete. Source hashes and CSV/JSON consistency were checked.

## Costs recorded and omitted

Every benchmark case separates fixture construction, per-case setup, the repeated online calls, and verification. A first-answer accounting field includes construction, setup, the first call, and the recorded verification. Formatting and serialization are outside that field.

The same fixture can be reused, so its setup cost can be amortized across queries. No answer index, factor table, or expanded geometric graph was precomputed.

Peak memory was not measured. The paper's O(b+ell) working-space statement is an algorithmic bound, not a profiler result.

The bit-complexity theorem assumes integer inputs in binary representation. Decimal CLI parsing and conversion are separate setup/output operations. Hexadecimal CLI inputs and outputs avoid decimal-string length limits at large sizes.

Measured call times apply to these fixtures and this runtime. The largest measured case median is not a worst-case wall-clock theorem for all denominators.

## Preserved initial experiment

The initial-2048 directory preserves the earlier program, exact results, and small-index CSV.
That earlier run verified all 2,016 distinct pairs among the first 64 primes, 234,698 folded-divisibility indicator comparisons, and 53,550 gcd-invariant cases. It also produced the original public-known-factor 2048-bit demonstration.

Those are separate historical checks with their original timings. They are not added to the new benchmark counts or represented as a fresh rerun.

The initial toy selector is explicitly bounded by sqrt(N) <= 20,000. It is not an arbitrary-size factorization service.

## Scope of the index connection

The identity T({N/d})=0 exactly encodes d dividing N. A divisor-indicator sum therefore recovers the smaller factor of a distinct-prime semiprime, and exact prime ranks give the one-based A339116-style index.

The literal selector still has O(sqrt(N)) candidate terms. The prime-rank conversion has its own exact prime-counting costs. A fast interval aggregate or an independent direct index decoder is not supplied.

The gcd identity gcd(A,N)=gcd(2^k a,N) proves that folding can remove powers of two from a reduced denominator but preserves its odd part. This is a restriction on this particular fold and cancellation test, not a general lower bound against other algorithms.

## Paths forward

**Proved:** universal exact fold evaluation, polynomial bit complexity in the encoded inputs, parity-sensitive denominator behavior, and exact divisor/index expressions.

**Measured:** the finite implementation checks and large-width arithmetic described above.

**Open:** efficient unknown prime-pair index selection and general factor recovery from N alone. No unknown RSA factors or improvement to a general factoring algorithm is claimed.
