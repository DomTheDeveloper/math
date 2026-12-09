# Verification record

**Dom the Developer · 9 December 2026**

This record separates mathematical proofs, bounded exact checks, numerical
illustrations, and preserved timing measurements. It supports
[The Sawtooth Index as a Geometric Boundary Difference](paper.pdf).

## Mathematical scope

The paper proves the weighted-boundary identity, the complete-column sum,
cancellation to a divisor-column selector, distinctness of raw floor quotients
through the square-root range, and the closed sum of a supplied equal-rank
block. It also establishes the cumulative asymptotic

\[
W(X)\sim\frac{\mathcal P_3X^3}{6\log^3X},\qquad
\mathcal P_3=\sum_{p\text{ prime}}p^{-3},
\]

and the failure of finite differencing that leading smooth envelope to recover
indices on the consecutive-prime product family. The local error condition
\(|E(N)-E(N-1)|<1/2\) guarantees correct integer rounding when an approximation
is written as \(A=W+E\).

These claims are paper proofs. [Formalization status](lean/README.md) records
the unavailable local Lean/Lake compiler; no new kernel verification is claimed.
No universal lower bound for all geometric algorithms is asserted.

## Exact follow-up audit

Source: [code/boundary_audit.py](code/boundary_audit.py).

Record: [experiments/boundary_audit.json](experiments/boundary_audit.json).

| Comparison | Declared range or scope | Cases | Mismatches |
|---|---|---:|---:|
| Weighted count versus cumulative original labels | Cutoffs 0 through 65,535 | 65,536 | 0 |
| Boundary difference versus original index | Inputs 1 through 65,535 | 65,535 | 0 |
| Cancelled selector versus original index | Inputs 1 through 65,535 | 65,535 | 0 |
| Grouped count versus explicit column count | Cutoffs 0 through 65,535 | 65,536 | 0 |
| Closed block sum versus explicit supplied block | Ranks 1 through 30 and every permitted block | 4,960 | 0 |

These are overlapping checks of several representations, not a combined count
of distinct tested inputs. The reference 16-bit inverse table was independently
classified using a smallest-prime-factor sieve: all 65,536 entries matched,
including 15,604 valid products of two distinct primes. Nonmembers of the
graph, including prime squares, were required to return zero.

The audit also checks grouping at four fixed cutoffs:

| Cutoff | Prime columns | Distinct raw floor quotients | Equal prime-count blocks |
|---:|---:|---:|---:|
| 255 | 6 | 6 | 6 |
| 4,095 | 18 | 18 | 17 |
| 65,535 | 54 | 54 | 49 |
| 1,048,575 | 172 | 172 | 157 |

The examples show that repeated prime counts can permit aggregation even
though the raw quotients are distinct. They do not establish a small general
bound on the number of blocks or a fast method for locating their endpoints.

### Operation accounting

The exhaustive cancellation audit records 438,513 candidate tests and 15,604
final prime-count requests. For \(N=119\), direct evaluation of the paired
column sums requests eight prime counts; the cancelled selector uses four
prime-candidate tests, one cofactor primality check, and one final prime count.

These are logical operation counts with precomputed bounded prime data. They
are not unrestricted prime-count complexity bounds and are not timing speedups.
Cancellation removes redundant requests while retaining the column search.

### Numerical scope

The record encloses \(\mathcal P_3\) between

    0.17476263929931047540742019845849024464834130618522
    0.17476263930112947174987981122673719139027793284548

using 50-digit directed Decimal arithmetic through prime cutoff 524,287 and
the explicit tail bound \(\sum_{n>B}n^{-3}<1/(2B^2)\).

Displayed finite differences of the smooth envelope use ordinary
floating-point arithmetic. They are illustrative computations, separate from
the paper's asymptotic failure proof. For example, the exact index at
\(N=64,507=251\cdot257\) is 1,485, while the displayed smooth-envelope
difference is approximately 243,528.687. The numerical examples make no
large-input accuracy claim.

## Original geometric demonstration

[experiments/geometric_identity_checks.json](experiments/geometric_identity_checks.json)
preserves the initial checks for all 4,096 cutoffs from 0 through 4,095. It
records \(W(118)=1061\), \(W(119)=1080\), and \(I(119)=19\). The larger audit
extends the bounded comparison; the earlier record remains available for
provenance.

## Preserved lookup benchmark

[experiments/benchmark_results.json](experiments/benchmark_results.json) is the
original run of [code/bounded_sawtooth_index.py](code/bounded_sawtooth_index.py).
It measures a separate precomputed inverse table, not the new geometric
boundary evaluator.

| Input bits | Maximum N | Median construction | Per-query average in the median batch | Index-array payload |
|---:|---:|---:|---:|---:|
| 12 | 4,095 | 0.235315 ms | 0.14612813 μs | 16 KiB |
| 16 | 65,535 | 3.913754 ms | 0.14998203 μs | 256 KiB |
| 20 | 1,048,575 | 58.125246 ms | 0.24128707 μs | 4 MiB |

The 20-bit table's 1,048,576 entries were independently checked, including
219,587 valid products, with zero incorrect entries. A retained prime array
adds 173,560 bytes. Payload figures exclude Python object overhead and temporary
construction or validation arrays.

The run used Python 3.12.16 on x86-64 Linux, three complete builds per range,
and five timed batches of 100,000 fixed-seed uniformly sampled queries,
including inputs outside the graph's domain. Query timing includes the Python
loop, public method checks, array lookup, sentinel handling, and checksum.
It excludes building, validation, input generation, warm-up, and file I/O.
The constant-time word-RAM lookup follows exponentially growing preprocessing
and storage as input bit width increases.

## Reproduce and identify the sources

From the project directory:

```bash
python3 code/boundary_audit.py
python3 code/bounded_sawtooth_index.py --benchmark --output fresh_benchmark_results.json
```

The first command regenerates the follow-up JSON. The second creates a fresh
timing record without overwriting the preserved benchmark. Exact measured
latencies can vary by run and machine. The follow-up JSON records SHA-256
digests for all three program sources and checks that the original lookup
source still matches its preserved benchmark digest. See the
[code guide](code/README.md) for figure reproduction and output locations.

## Paths forward

The remaining objective is an exact arbitrary-size boundary evaluator with a
proved small total cost. No such evaluator or RSA-size factor recovery was
demonstrated in these checks. Any improvement must account for locating useful
columns or blocks, prime counting, preparation, memory, and precision.
