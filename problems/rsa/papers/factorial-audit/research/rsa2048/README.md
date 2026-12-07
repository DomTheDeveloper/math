# RSA-2048: size, separation, and the cost that remains

By **Dom the Developer** · December 6, 2026

## Outcome

**No new factoring record was established.** We generated 100 disposable
2048-bit RSA fixtures, checked the relevant numerical size and separation
conditions, and calculated structural costs using public modulus information.
The factors were retained as checking witnesses from generation. They were
not recovered from the public moduli.

The [verification receipt](rsa2048-cost-verification.json) contains **3,104
passing exact integer assertions, zero failures**. The tighter public interval
is correct, but its dense-batch size remains approximately `2^509` to `2^510`
in this sample. Neither selector products nor search iterations were executed.

Files:

- [Complete generated experiment report](rsa2048-cost-report.md).
- [Pinned structural verifier](verify_cost_shapes.py).
- [Disposable public fixtures and generation record](disposable-rsa2048-fixtures.json).
- [Separate fixture generator](generate_fixtures.py).

## 1. What the numerical family means

Use the prime-size and separation conditions in [FIPS 186-5, Appendix A.1.1][nist]
as a concrete baseline. Set

\[
k=1024,\quad
A=\left\lceil\sqrt{2^{2047}}\right\rceil,\quad
P=2^{1024}-1,\quad G=2^{924},\quad g=G+2.
\]

The promised primes satisfy `A<=q<p<=P` and `Delta=p-q>G`. Since the difference
of odd primes is even, `Delta>=g`. The fixtures also check the public exponent
and canonical private-exponent arithmetic. The library supplies generation-based
primality evidence, not formal primality certificates.

These numerical checks do not certify a FIPS-validated implementation or all
generation requirements. Specially arranging factors near a public endpoint
would also not make a representative random-key benchmark. Here a standard
cryptographic generator produced 100 candidate key pairs, all accepted, with
zero discarded key pairs or retries by our checking harness. Internal prime
candidate screening by the cryptographic library is not counted here.
Published witnesses make the fixtures unsuitable for actual cryptographic use.

## 2. The earlier small-defect shortcut is excluded on this family

Let `D=P^2-N`. The exact identity

\[
D-P\Delta=(P-p)(P+q)\ge0
\]

implies

\[
D\ge P\Delta>PG>\frac{N}{2^{100}}.
\]

Also `P^2<2A^2<=2N`, so `D<N`. Thus the growing mathematical family with the
gap parameter 100 fixed satisfies

\[
\boxed{2^{-100}N<D<N.}
\]

In particular, `D=Theta(N)` on this numerical family. The earlier sufficient
promise `D=O(N^(19/20-eta))` cannot hold uniformly along an unbounded family
with these constraints for fixed `eta>0` and a fixed big-O constant.

At exactly 2048 bits, a sharper comparison is

\[
\frac D{N^{19/20}}>
\frac G{P^{9/10}}>2^{2.4}>5.27.
\]

The verifier checks the weaker coefficient-one statement `D^20>N^19` using
exact integers. A finite numerical comparison is not a calibrated runtime
comparison and cannot resolve unspecified big-O constants.

This rules out that particular small-`D` regime. It is not a lower bound on
all factoring algorithms or on every other localization rule.

## 3. A tighter public interval that incorporates separation

Define

\[
L=\max\left(A,\left\lceil\frac NP\right\rceil\right),\qquad
r=\frac{\sqrt{g^2+4N}-g}{2},\qquad U=\lfloor r\rfloor.
\]

The integer endpoint is computed exactly as

\[
U=\left\lfloor\frac{\operatorname{isqrt}(g^2+4N)-g}{2}\right\rfloor.
\]

**Theorem.** `L<=q<=U<p`. Consequently the odd interval product over `[L,U]`
has gcd exactly `q` with `N`.

**Proof.** The lower endpoint follows from `q>=A` and `q=N/p>=N/P`.
For the upper endpoint, `q(q+g)<=q(q+Delta)=N`. The function `t(t+g)` is
strictly increasing for positive `t`, so `q<=r` and hence `q<=U`. Finally
`r<sqrt(N)<p`. The product includes `q` and contains no multiple of `p`.
The verifier constructs these endpoints from `N,k` alone; witnesses enter
only afterward to check them.

### Exactness in a limited model

For a positive real number `t` and `p=N/t`, the numerical conditions

\[
A\le t\le p\le P,\qquad p-t\ge g
\]

hold exactly when

\[
\max(A,N/P)\le t\le r.
\]

Thus this is the complete feasible interval for the continuous relaxation of
the public size and gap inequalities. Integrality, divisibility, and primality
are additional information. This limited-model exactness is not a general
computational lower bound.

The real width is maximized at `N=AP`, where it equals

\[
\frac{\sqrt{g^2+4AP}-g}{2}-A.
\]

Below `AP` the lower endpoint is constant and the width increases. Above
`AP` its derivative is `1/(2r+g)-1/P<0`. Since `A/P` tends to `1/sqrt(2)`
and `g/P` tends to `2^-100`, the maximum remains a positive constant times
`sqrt(N)`. Actual prime families with wide intervals can be obtained in fixed
separated proportional subintervals, using the prime number theorem.

## 4. Restricted boundary promises remain possible

The gap rule rules out small `D`, but the correct boundary residuals are

\[
E=P(P-g)-N,\qquad F=N-A(A+g).
\]

Both are nonnegative. Since `r(r+g)=N`,

\[
E=(P-g-r)(P+r),\qquad F=(r-A)(r+A+g).
\]

Therefore the real interval width satisfies

\[
r-\max(A,N/P)
=\min\left(\frac{F}{r+A+g},\frac{rE}{P(P+r)}\right)
\le\min\left(\frac F{2A+g},\frac E{2P}\right).
\]

Combining this with the previously checked [Harvey–Hittmeir interval theorem][hh]
gives the boundary-sensitive bound

\[
O\!\left[
\left(1+\frac{\min(E,F)}{N^{3/4}}\right)
(\log N)^{9+\kappa}\right],\qquad\kappa>0.
\]

This is a conditional application of existing extraction theory. A suitably
small boundary residual could help on a restricted family, even while the
minimum gap is satisfied. Nothing here proves such localization for ordinary
random keys, its frequency, or a new general complexity exponent. The
independent mathematical review covered this argument; the fixture program
checks `E>=0` and the exact endpoints, not a lattice implementation.

## 5. What the 2048-bit experiment calculated

For the improved endpoint, let

\[
H=\left\lfloor\frac{U+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor.
\]

| Quantity | Minimum | Median | Maximum |
| --- | ---: | ---: | ---: |
| `log2(sqrt(H))`, dense-batch size model | 508.992203 | 509.829184 | 510.047352 |
| `log2(1+(U-L)/N^(1/4))`, interval-extraction model | 507.203540 | 508.787882 | 509.219968 |
| `log2` of witness-derived consecutive Fermat increments | 997.325843 | 1014.266594 | 1017.375730 |

The first two rows suppress arithmetic overhead and polynomial factors. They
are not observed factorization runtimes or security-strength estimates. The
last row is the logarithm of an exact count for one specified search procedure,
computed using the retained checking witnesses; no search was run.

The new upper endpoint removes only `2.955e-30` to `1.276e-29` of the odd terms
remaining after the stronger public lower bound is used. Exact integer
differences and high-precision decimal division preserve this reduction;
ordinary displayed floating logarithms cannot show it.

For consecutive unfiltered Fermat search, the general proof gives at least
`2^821+1` candidate tests on the stated numerical family. Indeed, with
`a_F=(p+q)/2`,

\[
a_F-\sqrt N=\frac{\Delta^2}{4(a_F+\sqrt N)}>2^{821}.
\]

The exact increment count is the floor of this expression. This statement
does not bound other factoring methods. A width-`2048^2` terminal product
window also misses the factor on all fixtures, as certified from endpoints.

### Cost-accounting scope

The actual computation generated witnesses and checked formulas. It built no
factoring index, allocated no dense selector polynomial, and performed no
factor-recovery evaluation. Generation and verification timings appear in the
receipt with those labels. A first-answer factoring runtime, solver peak
memory, or amortized factoring rate was not measured and is not claimed.

## 6. Literature status correction

The earlier audit uses the established one-fifth deterministic algorithm and
standard heuristic GNFS as comparisons. It should not be read as an exhaustive
claim about the newest announced bounds. Further checking found:

- [Rudich–Rousseau, October 2026][rudich]: a preprint claiming deterministic
  `N^o(1)` factoring with a public Lean development. We have not rebuilt or
  audited that development.
- [Cogentic deterministic preprint, November 2026][cog-d]: a claimed
  unconditional bound `O(exp(3*(ln N)^(3/4)))`; the README describes its full
  formalization as forthcoming.
- [Cogentic randomized preprint][cog-r]: a claimed unconditional Las Vegas
  bound `L_N[1/3,105]`; 105 is one hundred five. Its formalization is also
  described as forthcoming. We have not independently verified either proof.

None is an RSA-2048 factorization accomplished by this work. For practical
record context, [Cognition's RSA-260 announcement][rsa260] and
[Stephen Weis's RSA-896 announcement][rsa896] publish factorizations completed
in September 2026. The published products and bit lengths were checked here;
the factors' primality was not independently certified. RSA-896 is 896 bits,
the largest primary-announced RSA challenge factorization verified in this
search. Both announcements describe GNFS computations, not a polynomial-time
factoring breakthrough.

## Paths forward

The numerical size-and-gap constraints have now been fully converted into
their real feasible interval. A further general improvement needs additional
information or an evaluator with a better charged cost. Any proposal must
prove coverage on the intended input family and account for construction,
preprocessing, evaluation, verification, and storage. Fixed-fixture structural
checks remain useful for rejecting errors; they cannot establish a factoring
record.

[nist]: https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf
[hh]: https://doi.org/10.1007/s40993-022-00387-w
[rudich]: https://hexagonmath.org/2610.00600v1
[cog-d]: https://github.com/google-research/google-research/blob/master/cogentic_research_papers/deterministic_factoring_l34/README.md
[cog-r]: https://github.com/google-research/google-research/blob/master/cogentic_research_papers/integer_factorization/README.md
[rsa260]: https://cognition.com/blog/factoring-rsa-260
[rsa896]: https://saweis.net/posts/rsa-896
