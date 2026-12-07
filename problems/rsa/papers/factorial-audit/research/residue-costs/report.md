# Fixed residue-count verification

Author: Dom the Developer

**Status: PASS.** 31,852 exact assertions passed;
0 failed. Run completed at 2026-12-07T08:00:11.873049+00:00.

## Scope

This is a bounded mathematical verifier. It accepts no input arguments and uses
only the Python standard library. It contains no search for factors, recovery of
factors, or cryptographic target. The parameter `a` is a nonzero residue in a
fixed small finite field, or a unit residue in a fixed small residue ring.

All assertions use exact integers, exact rational cross-multiplication, or exact
finite sets. Floating-point logarithms occur only in CSV columns marked
`illustrative`; they do not determine any pass/fail result.

The finite computations support the identities below on their stated fixed
cases. They are not a machine-checked proof for all primes or moduli, a runtime
benchmark, or a claim of a new factoring method.

## Finite fields

Every nonzero `a` was checked for every odd prime at most 47:
3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47.
This gives **312 field-parameter cases**,
9,824 ordered unit-pair instances,
10,136 discriminant positions, and
9,824 involution elements.

The verifier independently enumerates the solutions to `xy = a` in each field.
Both coordinate projections contain every unit. It compares their sum image to
`x + a/x`, and to the residues `s` for which `s^2 - 4a` is a square, **including
zero**. With `chi(a)` the Legendre symbol, the exact trace count is
`(ell + chi(a))/2`. The map `x -> a/x` is an involution with `1 + chi(a)` fixed
points; its orbits are exactly the fibres of the trace map.

The mechanism has an elementary general proof: a trace determines the roots of
`X^2 - sX + a`; the involution exchanges the two roots, while fixed points solve
`X^2 = a`. Counting the one- and two-element orbits gives the stated formula.
This explanation and the bounded checks have distinct scopes.

## Fixed small CRT cases

For each listed modulus, every unit parameter `a` was checked. Direct trace
images, direct discriminant-square sets, and CRT combinations of local trace
sets agree. All moduli have their small prime factors declared in the source;
there is no factorization routine. The largest enumerated modulus is 1155.

| Modulus | Unit parameters | Minimum class count | Maximum class count |
|---:|---:|---:|---:|
| 3 | 2 | 1 | 2 |
| 5 | 4 | 2 | 3 |
| 7 | 6 | 3 | 4 |
| 11 | 10 | 5 | 6 |
| 15 | 8 | 2 | 6 |
| 21 | 12 | 3 | 8 |
| 33 | 20 | 5 | 12 |
| 35 | 24 | 6 | 12 |
| 55 | 40 | 10 | 18 |
| 77 | 60 | 15 | 24 |
| 105 | 48 | 6 | 24 |
| 165 | 80 | 10 | 36 |
| 231 | 120 | 15 | 48 |
| 385 | 240 | 30 | 72 |
| 1155 | 480 | 30 | 144 |

Total: **1,154 CRT-parameter cases** and
54,207 enumerated CRT tuples. This fixed list does not
claim to exhaust every odd squarefree integer below 1155.

For `t` distinct odd primes and `R` complete-period trace classes, the verifier
checks the following with integer arithmetic in every small CRT case:

- `R >= t!`.
- `R * 2^t * (t+1) >= M`.
- `R * 2^(t+1) <= M * (t+2)`.

The last two inequalities are exactly
`1/[2^t(t+1)] <= R/M <= (t+2)/2^(t+1)`.
They concern complete-period densities and explicit class counts. They do not
bound the work of every implicit representation or a specific short interval.

## Short-window counterexample

For `a = 1` and `M = 15`, the allowed residues are exactly
`{2, 5, 7, 8, 10, 13}`. The complete-period density is `6/15 = 2/5`.

| Inclusive window | Integer width | Allowed count |
|---|---:|---:|
| `[3, 4]` | 2 | 0 |
| `[7, 8]` | 2 | 2 |

Thus the global density does not determine a particular short-window count.

## Formula-derived scale data

`scale-data.csv` has 32 rows for the first `t = 1, ..., 32` odd primes, ending
at 137. Each row is obtained **only by multiplying local class counts**:
minimum `product((ell-1)/2)`, maximum `product((ell+1)/2)`.
No large CRT residue set is enumerated. The extrema are attainable across unit
parameters: CRT permits independently choosing local square or nonsquare
parameters. All displayed densities are also supplied as exact reduced
numerator/denominator pairs. Both extrema pass the integer bounds above.

At `t = 32`, the exact data are:

- Period `M = 36023908815105000242838968099460216033691851270505155`.
- Minimum class count `1881684171988896874276083291940454400000000`.
- Maximum class count `30340861124654022053557978756150198272000000`.
- `32! = 263130836933693530167218012160000000`.

These scale rows use the mathematical cardinality formula; they are not an
exhaustive enumeration at their large moduli. The script separately verifies
that its 32 listed odd primes form the complete list through 137, using a fixed
bounded prime sieve.

## Source and provenance

The trace-set formula, CRT identity, and odd-modulus discriminant equivalence
are established results: Markus Hittmeir, *Integer factorization as subset-sum
problem*, Lemmas 3.4, 3.6, and 4.2,
[primary manuscript](https://arxiv.org/pdf/2205.10074),
[publication and version information](https://arxiv.org/abs/2205.10074).
This report claims verification of the listed finite cases, not novelty of
those identities.

Runtime: Python 3.12.16
(CPython); standard library only.

- Verifier SHA-256: `99ff91d2097c5116e26f82689e74572d1c44b9ff8fc228c7c081ff80d3063ff8`.
- Scale CSV SHA-256: `b5379db83f9bc3c8a99bd296bf339eb739507ca29a703fe02177de7e5e167449`.
- `verification.json` records assertion counts, failures, fixed case coverage,
  the counterexample, scale metadata, and hashes of the script, CSV, and report.

To reproduce these same fixed cases, run `python verify_residue_counts.py` from
this directory. It regenerates the three companion files and exits nonzero if
an exact assertion fails. No arguments are accepted.
