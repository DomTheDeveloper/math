# Looking for a more efficient evaluator

By **Dom the Developer** · December 6, 2026

Research follow-up to [Exact Recovery, Explicit Costs](../paper.pdf), published
in [PR #383](https://github.com/DomTheDeveloper/math/pull/383).

**RSA-2048 follow-up:** [Size, separation, and the cost that remains](rsa2048/)
adds 100 generated 2048-bit fixtures, 3,104 exact structural checks, a tighter
public interval, and a literature-status correction. The small-`D` promise
below does not apply uniformly to the numerical family with the FIPS 186-5
prime-separation rule; the follow-up proves that limitation and derives the
correct boundary residuals. No factoring record is claimed.

**Residue-filter follow-up:** [From Residues to Witnesses](residue-costs/)
distinguishes factor-unit filtering from the known, stronger sum/discriminant
sieve. It proves a `t!` lower bound on the complete CRT class count, identifies
the limits of short-interval density estimates, and records 31,852 passing
exact finite-field assertions. The published hyperbolic-sieve improvement is
credited to prior work; no new general exponent or factor recovery is claimed.

## Result and status

We obtained a smaller, rigorously justified product for equal-size prime factors
and a sharper target for factor localization. The smaller product improves the
leading size constants of the current evaluator; its worst-case exponent remains
one quarter. Combining the interval with a known lattice method also gives a
useful bound on an explicitly restricted family. No new general factoring
speedup or RSA-2048 recovery has been established. These refinements are not
claimed as novel results in the literature.

The [fixed-fixture verifier](verify_factor_intervals.py),
[results](factor-interval-results.json), and
[experiment report](factor-interval-report.md) record **75,514 exact assertions,
zero failures**, over 4,042 distinct prime pairs and 170 square shortcuts, plus
recurrence checks and fixed algebraic counterexamples. Written arguments below
supply the general proofs. No new Lean compilation is claimed.

## 1. Shorten the product using public factor bounds

Assume `N=pq` for distinct odd primes `q<p`, with a public promise that both
factors have exactly `k` bits. Define

\[
a=2^{k-1},\quad P=2^k-1,\quad B=\lfloor\sqrt N\rfloor,\quad
L=\max\!\left(a,\left\lceil\frac NP\right\rceil\right).
\]

A `2k`-bit product by itself does not imply equal factor bit lengths. Prime
squares are handled first by exact integer square root.

**Recovery theorem.**

\[
\gcd\!\left(N,\prod_{\substack{L\le j\le B\\j\text{ odd}}}j\bmod N\right)=q.
\]

**Proof.** From `p<=P` and `q>=a`, we obtain `L<=q<=B<p`. The product includes
the odd prime `q` and no multiple of `p`, so its gcd with `pq` is exactly `q`.
All endpoints use only `N` and the public size promise. Endpoint construction
costs polynomial time in the input bit length.

The exact retained term count is

\[
H=\left\lfloor\frac{B+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor.
\]

Since `B<P<2a`, the new interval is inside the previous upper-half product.
For a `2k`-bit `N`, `L=ceil(N/P)` and, up to rounding, the unfiltered span is

\[
w_0=\sqrt N-\frac NP=\sqrt N\left(1-\frac{\sqrt N}{P}\right).
\]

Because `sqrt(N)/P>1/sqrt(2)`, this gives
`H <= (1-1/sqrt(2))*sqrt(N)/2 + O(1)`. The same asymptotic envelope holds for
all equal-bit products: `max(a,N/P)>=sqrt(aN/P)` and `a/P` tends to `1/2`.

Dense batching has leading size proportional to `sqrt(H)`, with arithmetic
and logarithmic overhead also charged. Applying the same odd filtering to
each reference product gives:

| Reference | Retained term fraction, envelope | Leading batch-size ratio |
| --- | ---: | ---: |
| Full odd factorial | `1-1/sqrt(2)` = 0.292893… | 0.541196… |
| Odd upper-half product | `2-sqrt(2)` = 0.585786… | 0.765367… |

These correspond to about 1.85-fold and 1.31-fold reductions in leading batch
size. They are analytical envelope ratios with rounding omitted, not measured
speedups. Some inputs allow more shortening.

The general exponent remains one quarter. Growing prime pairs with both factors
in `[1.45a,1.50a]` have `2k`-bit products and a span between `sqrt(N)` and `N/P`
that is a fixed positive fraction of `a`. The prime number theorem supplies
such pairs for sufficiently large `a`. Thus `H=Theta(sqrt(N))` on this family.
This concerns this interval and evaluator, not a lower bound against all
factoring algorithms.

## 2. A better extractor changes the research target

Harvey–Hittmeir [Proposition 3.2 (2022)][hh-interval], specialized to ordinary
divisors and a supplied interval `[T,T+W]` with `T=Theta(sqrt(N))`, yields

\[
O\!\left(\left(\frac W{N^{1/4}}+1\right)(\log N)^{9+\kappa}\right),
\qquad \kappa>0.
\]

The prerequisites hold for sufficiently large balanced inputs. Setup, lattice
reduction, roots, and candidate checks are included. The authors state polynomial
space, without detailing that analysis. This algorithm was not implemented here.

Our substitution uses `theta=log(T)/log(N)=1/2+O(1/log(N))`; the theorem's
`(W/T) N^(theta(1-theta))` becomes `O(W/N^(1/4))`.

| Certified width | Dense product batching | Lattice interval search |
| --- | --- | --- |
| `N^(1/2)` | `N^(1/4)` | `N^(1/4)` |
| `N^(9/20)` | `N^(9/40)` | `N^(1/5)` |
| `N^(2/5)` | `N^(1/5)` | `N^(3/20)` |
| `N^(1/4)` | `N^(1/8)` | Polynomial in `log(N)` |

The table suppresses powers of `log(N)` and assumes a valid interval has been
produced. It is a complexity comparison, not a benchmark.

### A public, restricted-family bound

For a `2k`-bit product with the same factor-size promise, put `D=P^2-N`.
This quantity is publicly computable. With `x=sqrt(N)`,

\[
w_0=\frac{Dx}{P(P+x)}\le\frac D{2P}.
\]

Endpoint rounding adds at most a constant, and `P=Theta(sqrt(N))`. Therefore
combining this public interval with the lattice extractor gives

\[
T(N)=O\!\left(\left(1+\frac D{N^{3/4}}\right)
(\log N)^{9+\kappa}\right).
\]

In particular, `D=O(N^(19/20-eta))` gives exponent at most `1/5-eta`, up to
logarithms, for any fixed `0<eta<1/5`. This is a genuine conditional-on-input-
family bound obtained from an existing theorem. It does not cover arbitrary
equal-bit prime pairs. For generic permitted `D=Theta(N)`, it returns to the
one-quarter exponent. It is not a claimed improvement over GNFS.

### Conditional total cost for a future general localization rule

Suppose a procedure takes `C(N)` bit operations and produces `K` intervals,
each starting within fixed positive constant factors of `sqrt(N)`, whose union
provably contains a proper divisor. Let `S` be their total width. Sequential
extraction gives

\[
T(N)=C(N)+O\!\left(\left(\frac S{N^{1/4}}+K\right)
(\log N)^{9+\kappa}\right).
\]

Intervals are clipped to `[2,N-1]`; singleton intervals use direct divisibility
checks. Construction, sorting if used, and preprocessing belong in `C(N)`.
Streaming can reduce interval storage,
but localization's own peak memory still needs a bound.

For fixed `0<eta<1/5`, sufficient targets to improve the one-fifth exponent are

\[
C(N),K=\widetilde O(N^{1/5-\eta}),\qquad
S=\widetilde O(N^{9/20-\eta}).
\]

Polynomial-time factoring would follow from polynomial `C(N)` and `K` in
`log(N)`, with `S <= N^(1/4) poly(log(N))`. These are conditional criteria,
not an achieved general localization theorem. Public size bounds remain too
wide in the worst case. A procedure that obtains factors while forming the
interval must charge that work.

## 3. Why the recent faster-factorial paper does not transfer directly

Tal's September 2026 [preprint][tal] studies known prime and prime-power moduli;
its composite discussion starts from a known factorization and uses CRT. It
does not directly supply our unknown-semiprime evaluator.

Two independently verified counterexamples expose the substitution problem:

- For `N=187=11*17`, `d=3`, `K=(N-1)/d=62`, let `u=2^(-62) mod N=157`.
  Both `2` and `u` are units, but `u^3 mod N=115`, not `1`, and
  `gcd(115-1,N)=1`. The intended character relation fails despite successful
  inversion, and its discrepancy does not reveal a factor.
- `13` divides `Phi_3(35)=1261` but divides neither `Phi_3(5)=31` nor
  `Phi_3(7)=57`, nor the group orders `5^3-1` and `7^3-1`. Cyclotomic divisibility
  at a composite does not give the required condition on its components.

There is also a parameter mismatch. The paper's split-case bound is
`d^c+sqrt(p/d)`, `c>=1`. Even a hypothetical substitution of `N` for `p`
optimizes at `d=N^(1/(2c+1))`, giving exponent `c/(2c+1)>=1/3`. This does not
beat the current `N^(1/4)` cost at index `B~sqrt(N)`. A useful extension needs
both correct composite-modulus algebra and an index-sensitive cost theorem.

## 4. Recursion depth is not total work

Splitting a product's even and odd positions produces child sizes `ceil(H/2)`
and `floor(H/2)`. Their sum remains `H`; the expanded tree has `H` leaves and
`2H-1` nodes, although depth is only `ceil(log2(H))`. Independent dense
evaluation gives

\[
\sqrt{\lceil H/2\rceil}+\sqrt{\lfloor H/2\rfloor}>\sqrt H\quad(H\ge2).
\]

Squaring proves the inequality: child sizes sum to `H` and the cross term is
positive. The verifier checks the exact partition and positive integer counts;
displayed square-root ratios are illustrative numerical values. Sharing new
algebraic work would need a different cost proof.

## 5. Existing improvements and restricted families

The established [Harvey–Hittmeir factoring method][hh-factoring] has rigorous
bit complexity

\[
O\!\left(\frac{N^{1/5}\log^{16/5}N}{(\log\log N)^{3/5}}\right).
\]

It already improves the factorial construction asymptotically. Implementing
prior work would not be a new record. The original audit separately compares
heuristic GNFS. Any fixed positive power of `N` remains exponential in input
bit length, so reducing that fixed power does not itself beat GNFS's
subexponential scaling.

For close odd primes, consecutive Fermat search is another known improvement
over a tiny terminal product window. Put `Delta=p-q` and `A=(p+q)/2`. It reaches
the solution after `J=A-ceil(sqrt(N))` increments from the initial test, with

\[
A-\sqrt N=\frac{\Delta^2}{4(A+\sqrt N)}.
\]

Balanced inputs therefore need `O(1+Delta^2/sqrt(N))` tests. The sufficient
condition `Delta <= N^(1/4) poly(log(N))` gives polynomial total work, charging
exact arithmetic. This covers a broader restricted family than a polynomial-
width terminal product window. Equal factor bit lengths alone do not give
that gap bound.

## Paths forward

1. **Prioritize certified localization.** Construct intervals from public inputs,
   prove coverage, and bound construction cost, interval count, total width,
   and peak memory. The formula above identifies what would improve the exponent.
2. **Retain the smaller interval as a baseline refinement.** Its proof is complete;
   it leaves the general asymptotic question unresolved.
3. **Require an index-sensitive composite theorem for factorial compression.**
   Prime-field identities, known-factor CRT, and short symbolic recurrences
   need valid hypotheses and complete charged costs.

[hh-interval]: https://doi.org/10.1007/s40993-022-00387-w
[hh-factoring]: https://arxiv.org/abs/2105.11105
[tal]: https://eccc.weizmann.ac.il/report/2026/211/
