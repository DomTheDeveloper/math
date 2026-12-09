# Exact N-to-index lookup for the prime-pair sawtooth

**Dom the Developer**

Research note, 9 December 2026

## Result and scope

A complete bounded implementation now maps every integer `0 <= N < 2**20`
to its exact global sawtooth index, or reports that the integer has no point in
this graph. All 1,048,576 inputs in this range were independently checked,
including 219,587 products of two distinct primes. There were zero mismatches.

The 20-bit inverse array occupies exactly 4 MiB. On the recorded run, median
construction took 58.125246 milliseconds. The checked Python lookup averaged
0.24128707 microseconds per input in the median timed batch after setup.

This is a standard reverse-index construction with measured costs. It is not a
new general factoring algorithm, and it does not establish efficient indexing
for arbitrary-size N. Its table grows exponentially with the input bit width.

## 1. Definition of the original graph

Let P_j be the j-th prime, starting with P_1 = 2. Each point is a product

    N = P_s * P_r,  1 <= s < r.

Rows increase in r, the rank of the larger prime. Inside each row, columns
increase in s, the rank of the smaller prime. This is the ordering of
[OEIS A339116](https://oeis.org/A339116), reindexed here so the first product,
6, has index 1. OEIS itself uses offset 2.

The graph therefore includes only products of two distinct primes. The inputs
121 = 11^2, 127, and 30 = 2*3*5 have no index in this graph. The implementation
returns `None` for such integers inside its declared range; it raises a range
error outside the supported range.

## 2. Exact index formula and proof

For p = P_s < q = P_r,

    i(p*q) = (r-1)*(r-2)/2 + s.

The preceding rows have lengths 1, 2, ..., r-2. Their total is
(r-1)*(r-2)/2. Adding the column number s gives the formula.

In prime-counting notation,

    i(N) = (pi(q)-1)*(pi(q)-2)/2 + pi(p),  N = p*q, p < q.

For 119 = 7*17, the ranks are s = 4 and r = 7, so

    i(119) = 6*5/2 + 4 = 19.

The formula is exact, but knowing it does not supply the unknown factors or
their ranks from an arbitrary N.

## 3. Construction and correctness of the bounded inverse

Fix B = 2^b - 1. Allocate an array R[0..B], initially all zero.

1. Sieve every prime through floor(B/2), recording its global rank.
2. For each larger prime q = P_r, traverse smaller primes p = P_s while pq <= B.
3. Assign R[pq] = (r-1)*(r-2)/2 + s.
4. Query N by reading R[N]; zero represents no point in the graph.

Every eligible product is covered: its smaller factor is at least 2, so its
larger factor is at most B/2. Every written entry is eligible by construction.
Uniqueness of prime factorization prevents different prime pairs from writing
conflicting entries. All other entries remain zero. This proves the bounded
inverse is exact, independently of the measured tests.

The ranks remain global. Skipping products above B must not renumber the
remaining points. For example, 218 maps to 379 even though the index exceeds
the input value.

### Complexity

The sieve takes O(B log log B) standard RAM operations. Pair traversal writes
each eligible product once and uses at most one stopping check per row, so it
takes O(B) additional operations. The complete build is therefore
O(B log log B) RAM operations with O(B) words of storage.

Each subsequent query uses a bounds check, one array read, and interpretation
of the zero sentinel. This is O(1) word-RAM work within a fixed supported range.
It is not constant bit complexity for unbounded inputs: input reading, index
width, memory addressing, preprocessing, and storage all have costs.

For a generic growing bound, an index has O(log B) bits, so the dense layout
uses O(B log B) bits. Substituting B approximately 2^b gives exponentially many
entries. The delivered implementation caps b at 20 and explicitly checks that
32-bit entries can hold the global indices.

## 4. Recorded measurements

| Input bits | Maximum N | Valid distinct-prime products | Median build | Median time per checked query | Inverse-array payload |
|---:|---:|---:|---:|---:|---:|
| 12 | 4,095 | 1,106 | 0.235315 ms | 0.14612813 us | 16 KiB |
| 16 | 65,535 | 15,604 | 3.913754 ms | 0.14998203 us | 256 KiB |
| 20 | 1,048,575 | 219,587 | 58.125246 ms | 0.24128707 us | 4 MiB |

At 20 bits, the separately retained prime array uses another 173,560 bytes.
The maximum stored global index is 941,280,967. Memory figures above are exact
array payloads, excluding Python object overhead and temporary construction or
validation arrays.

Environment: Python 3.12.16, x86-64 Linux. Each range was built three times; the
table reports the median. Query timing uses five batches of 100,000 fixed-seed
uniformly sampled inputs, including values that have no matching point. The
timed work includes the Python loop, the public method's type/range checks,
lookup, sentinel interpretation, and a checksum. It excludes table building,
independent validation, input generation, one complete warm-up, and file I/O.
These are measurements on this runtime, not guaranteed latencies on other
machines or measurements for large cryptographic inputs.

### Independent verification

The constructor enumerates pairs of primes. The verifier instead builds a
smallest-prime-factor sieve, independently classifies every integer, derives
prime ranks, and checks all entries. For every nonzero entry it also decodes
the triangular row and column and checks that their primes multiply back to N.

| Range | All inputs checked | Incorrect entries | Verification time |
|---|---:|---:|---:|
| 0 through 4,095 | 4,096 | 0 | 1.567634 ms |
| 0 through 65,535 | 65,536 | 0 | 27.542506 ms |
| 0 through 1,048,575 | 1,048,576 | 0 | 524.398177 ms |

Full timing samples, checksums, example outputs, and the exact source SHA-256
are in the accompanying benchmark JSON.

## 5. Why the rightmost reflection does not select the answer

The correct sample for N = 119 is (i, N) = (19, 119). Extend the same graph
through the row whose larger prime is 61. The horizontal line at 119 has 23
distinct crossings with the interpolated polyline. The rightmost lies between

    (121, 118) and (122, 177),

in the q = 59 row. Its exact coordinate is

    i_right = 121 + (119-118)/(177-118)
            = 121 + 1/59
            = 7140/59
            approximately 121.01694915254237.

Later rows begin at 2q >= 122, so this is also the rightmost crossing in the
infinite graph. It is not the correct integer sample i = 19. This calculation
uses exact rational interpolation; it is not a rendering artifact.

The inverse also fails monotonicity:

| N | Factors | Exact i |
|---:|---|---:|
| 118 | 2*59 | 121 |
| 119 | 7*17 | 19 |
| 218 | 2*109 | 379 |
| 219 | 3*73 | 192 |
| 221 | 13*17 | 21 |

These examples refute the proposed rightmost-crossing selection rule and a
simple monotone inverse. They do not prove that all fast inverse algorithms
are impossible.

A mirror placed at (i(N), N) reflects a horizontal beam downward to i(N).
The bounded table now supplies that location automatically for its supported
inputs. In this implementation the table performs the selection; the optical
reflection displays the selected answer.

## 6. Decoding the index and accounting for prime ranks

For i >= 1, exact integer arithmetic gives

    r = (3 + isqrt(8*i - 7)) // 2
    s = i - (r-1)*(r-2)//2.

These ranks satisfy 1 <= s < r and recover the unique triangular row and
column. Integer square root and the remaining arithmetic take polynomial bit
work in the length of i.

Converting s and r to the actual primes P_s and P_r is a separate operation.
The small demonstration already stores those primes. For large inputs this
prime-unranking step must be charged. Likewise, starting from known factors
still requires their exact prime ranks to calculate this particular index.
The [primecount project](https://github.com/kimwalisch/primecount) documents
prime counting and sieving as substantive work in its nth-prime implementation.

The formulas therefore justify the relationships

    factors + exact prime ranks -> index,
    index + prime unranking -> factors.

They do not by themselves prove an unconditional polynomial-time equivalence
between factoring and this exact indexing problem.

## 7. A precise research target for arbitrary-size inputs

Let C_N(t) equal 1 exactly when N occurs among the first t discrete samples of
the original sawtooth, and 0 otherwise. For a valid product this predicate
changes from 0 to 1 exactly at t = i(N). It is monotone even though the product
heights themselves are not monotone.

If C_N(t) could be evaluated from N and t with polynomial bit work, including
setup and storage, then binary search would compute i(N) efficiently. The
index satisfies i < N^2, so a search bracket of at most 2^(2b) positions is
enough for a b-bit N, requiring at most 2b predicate evaluations. In particular,
this conditional query count would be at most 4,096 for a 2,048-bit N.

That count is not a measured runtime or a completed large-input algorithm.
Computing C_N(t) efficiently is the missing result. Enumerating the first t
samples, factoring N in advance, or consulting an exponentially large table
does not prove the required cost bound. The supplied table can answer C_N(t)
quickly only because it already contains i(N).

## 8. Use the supplied code

The program requires only the Python standard library. From the publication
directory:

```bash
python3 code/bounded_sawtooth_index.py --bits 20 --query 119 118 218 219 221 121 30
python3 code/bounded_sawtooth_index.py --benchmark --output fresh_results.json
```

Or, with `code/` on the Python module path, import it:

```python
from bounded_sawtooth_index import build_index

lookup = build_index(bits=20)  # Charge this setup once.
print(lookup.index(119))        # 19
print(lookup.index(218))        # 379
print(lookup.index(121))        # None: no point in this graph.
```

## Paths forward

**Proved:** exact global indexing, triangular rank decoding, and correctness
of the bounded inverse table.

**Measured:** complete correctness through 20 input bits and submicrosecond
warm query times in this runtime after explicitly measured preprocessing.

**Open:** an exact N-only selector whose total cost remains manageable as the
bit length grows. No 2,048-, 4,096-, or 8,192-bit fast-recovery claim follows
from the bounded result or from the conditional binary-search formulation.
