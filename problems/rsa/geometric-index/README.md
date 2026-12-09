# The Sawtooth Index as a Geometric Boundary Difference

**Dom the Developer · 9 December 2026**

[Publication](https://domthedeveloper.com/math/problems/rsa/geometric-index/) ·
[Paper](paper.pdf) · [TeX source](paper.tex) · [Complete source archive](source.zip) ·
[Verification](verification.md) · [Code guide](code/README.md)

## Result

Let \(P_j\) be the \(j\)-th prime, and enumerate products \(P_sP_r\), \(s<r\),
by increasing larger-prime rank and then increasing smaller-prime rank. The
first product, 6, has index 1. The label of a pair is

\[
w(r,s)=\binom{r-1}{2}+s.
\]

Define the weighted count beneath the prime-product boundary by

\[
W(X)=\sum_{\substack{s<r\\P_sP_r\le X}}w(r,s).
\]

Then **\(I(N)=W(N)-W(N-1)\)** returns the original sawtooth index for a product
of two distinct primes, and zero for integers outside this graph. Moving the
hyperbola from product cutoff \(N-1\) to \(N\) adds exactly the point whose
product is \(N\), when such a point exists.

Whole columns can be summed without enumerating their points. With
\(R_s(X)=\pi(\lfloor X/P_s\rfloor)\),

\[
W(X)=\sum_{s=1}^{\pi(\lfloor\sqrt X\rfloor)}
\left[\binom{R_s(X)}3-\binom s3+s(R_s(X)-s)\right].
\]

For the illustrated example, \(W(118)=1061\), \(W(119)=1080\), and
\(I(119)=19\). The mirror line in equally scaled original plot coordinates is
\(x+y=N+I(N)\), giving \(x+y=138\) for this example.

![The product boundary at 118 and 119, and the weighted-count difference of 19](figures/geometric_identity_119.svg)

## What the follow-up analysis establishes

- **Cancel before evaluating.** The paired sums reduce to a divisor-column
  selector. This avoids repeated prime-count requests, but finding the
  surviving column still requires work. The current bounded implementation
  tests smaller primes until it finds a divisor or exhausts the range.
- **Raw quotient grouping does not compress this range.** The values
  \(\lfloor N/d\rfloor\) are distinct for integer \(d\le\lfloor\sqrt N\rfloor\).
  Equal prime-count values can nevertheless occur, and a supplied block of
  such columns has an exact closed sum. Discovering the blocks must be charged.
- **The smooth envelope is provable.** Writing
  \(\mathcal P_3=\sum_{p\text{ prime}}p^{-3}\), the paper proves
  \(W(X)\sim\mathcal P_3X^3/(6\log^3 X)\). It also proves that taking the
  finite difference of this leading envelope fails to recover the index along
  the family of products of consecutive primes.
- **Exactness requires local error control.** If \(A(X)=W(X)+E(X)\), rounding
  \(A(N)-A(N-1)\) to the true integer is guaranteed when
  \(|E(N)-E(N-1)|<1/2\). A small relative error for the cumulative count does
  not establish this condition.

These are proofs about the identities and specific evaluation approaches.
They do not prove that every geometric inverse is slow. A fast exact evaluator
for arbitrary-size inputs remains open in this work; no RSA-size recovery
claim is made.

## Evidence

The [boundary audit](experiments/boundary_audit.json) records:

| Check | Cases | Mismatches |
|---|---:|---:|
| Weighted counts, cutoffs 0 through 65,535 | 65,536 | 0 |
| Positive boundary differences | 65,535 | 0 |
| Cancelled-index evaluations | 65,535 | 0 |
| Grouped weighted counts | 65,536 | 0 |
| Supplied equal-rank block identities | 4,960 | 0 |

The 16-bit reference table was independently classified using a
smallest-prime-factor sieve. It contains 15,604 valid products of two distinct
primes. The checks above overlap and must not be added as counts of distinct
inputs.

The preserved [lookup benchmark](experiments/benchmark_results.json) describes
a separate table method. Its 20-bit table uses 4 MiB for index entries, takes
58.125246 ms to build in the median recorded run, and averages 0.24128707 μs per
checked query in the median timed batch after setup. All 1,048,576 inputs were
verified. These timings belong to a precomputed bounded lookup; they are not
measurements of a scalable evaluator for the geometric identity.

See [verification.md](verification.md) for methodology, numerical qualifications,
and reproduction commands. The [Lean status](lean/README.md) explicitly records
that this release has paper proofs and finite checks, without new Lean kernel
verification.

## Files

- [paper.pdf](paper.pdf) and [paper.tex](paper.tex): complete mathematical treatment.
- [source.zip](source.zip): source, evidence, figures, and documentation.
- [code/](code/): bounded demonstrations and independent checks.
- [experiments/boundary_audit.json](experiments/boundary_audit.json): follow-up results.
- [experiments/benchmark_results.json](experiments/benchmark_results.json): preserved lookup timings.
- [geometric_identity_note.md](geometric_identity_note.md): original identity note.
- [sawtooth_inverse_findings.md](sawtooth_inverse_findings.md): original bounded-lookup report.

## Paths forward

**Proved:** the weighted-boundary identity, column and supplied-block sums,
the cancellation reduction, the envelope asymptotic and its stated failure
family, and the error-difference condition.

**Verified and measured:** the bounded identities and operation counts above,
plus the separately preserved lookup benchmark.

**Open:** compute the exact boundary difference with a total cost that remains
small as input bit length grows. A proposed evaluator must account for setup,
storage, precision, prime counting, and locating the columns or blocks it uses.
