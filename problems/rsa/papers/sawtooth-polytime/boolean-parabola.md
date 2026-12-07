# Boolean decisions and the conditioning of geometric measurements

**Dom the Developer — follow-up research note, December 2026**

## Scope and completed results

This note continues the Boolean-prefix and factor-sum directions of
*Locating the Sawtooth: The Polynomial-Time Question*. It adds an exact
classification of linear measurements of the factor-root parabola,
conditioning formulas for ratio and logarithmic coordinates, a quantified
close-factor promise, and a structural audit of the five highlighted
small numerical examples. It also connects the Boolean prefix directly
to the already published factorial audit.

The current repository already contains *Exact Recovery, Explicit Costs*
at problems/rsa/papers/factorial-audit/. Its source was inspected on the
current default branch, blob 76ada315a8da8e90eaccb7cd529ace0bd4e1d458.
That paper already establishes the classical soft-O(N^(1/4)) batching
bound and its scope. The connection below is a consolidation of that
result, not a new exponent, a new record, or the first such method in the
repository.

All new arguments here are paper-level proofs. No new Lean verification,
cryptographic-size factor recovery, or performance benchmark is claimed.
The finite examples have N <= 4096. A uniform polynomial-time classical
selector has not been established.

Write n = bitlength(N). For N >= 2, let d*(N) be its least divisor at least
two, including d*(N)=N when N is prime. For a specified nontrivial factor
pair, use N=pq, p>=q>=2, S=p+q, D=p-q. The pair need not consist of primes
unless a statement explicitly says semiprime.

## 1. A Boolean prefix only needs the smaller-factor half

For integer 1 <= B <= N define

\[
P_N(B)=[\exists d\in\mathbb Z:\ 2\le d\le B,\ d\mid N],
\qquad G_N(b)=\gcd(N,b!).
\]

**Proposition 1 (exact truncation).** If 1 <= B < N and
\(b=\min(B,\lfloor\sqrt N\rfloor)\), then

\[
\boxed{P_N(B)=[G_N(b)>1].}
\]

For B=N the predicate is true.

**Proof.** A prime input has no divisor between 2 and N-1, and both sides
are false. A composite input has least prime divisor at most floor(sqrt N):
otherwise a nontrivial pair would have both factors larger than sqrt N.
Thus clipping B at that endpoint cannot remove its least divisor.
Finally a prime divides b! precisely when it is at most b, so the gcd
threshold gives the same predicate. The convention 1!=1 covers b=1.
No separate primality oracle is needed. \(\square\)

This reduction matters because the Boolean task does not require the
entire triangular area or count. A long prefix in the original map can be
answered by a factorial-gcd query whose endpoint is at most sqrt N.

For a semiprime N=pq, q<=p, the already published separator is stronger:

\[
\gcd(N,\lfloor\sqrt N\rfloor!)=q.
\]

For distinct primes, q occurs in the factorial and p does not. For a prime
square, the endpoint is q and q! contains q once. This statement does
not extend unchanged to unrestricted composites: for N=30 the gcd at
floor(sqrt(30))=5 equals N, not its least prime factor.

## 2. Known batching supplies an explicit cost, not polynomial time

Let \(M_{\rm int}(u)\) denote the bit cost of multiplying u-bit integers,
with the usual monotonicity and superlinearity assumptions. Put
\(m=\lceil\sqrt b\rceil\), \(t=\lfloor b/m\rfloor\), and \(r=b-tm<m\).
The block polynomial

\[
F(X)=\prod_{j=1}^{m}(X+j)\pmod N
\]

encodes all complete block products as F(0), F(m), ..., F((t-1)m).
Multiplying those values and the r remaining integers gives b! modulo N.
Subproduct trees and multipoint evaluation compute the list together;
evaluating each polynomial value independently would lose the improvement.

This is classical Strassen batching, described explicitly in the primary
Bostan--Gaudry--Schost paper [1, pp. 1779--1780]. It works over the ring
Z/NZ. Generic product/remainder trees use monic divisors, so this baseline
does not assume that N is prime or that arbitrary residue differences are
invertible. Their sharper interpolation method has additional unit
conditions, which must not silently be transferred to this baseline.

For the generic construction, a sufficient bit bound is

\[
\boxed{
T_G(N,b)=
O\!\left(
M_{\rm int}(mn)\log(m+1)
+mM_{\rm int}(n)
+M_{\rm int}(n)\log(n+1)
\right).
}
\]

The first term charges polynomial construction and simultaneous
evaluation. The second charges accumulation and the incomplete block.
The last charges the final gcd. The polynomial coefficient encoding
uses O(n+log m)=O(n) bits per coefficient because b<=N. Storing all tree
levels uses O(m n log(m+1)) bits, in addition to the arithmetic workspace.
These are first-answer construction and evaluation costs; no prebuilt
N-dependent table is assumed.

With quasi-linear integer multiplication this is

\[
\widetilde O(\sqrt b\,n),
\]

where the soft-O suppresses logarithmic factors in the displayed size
parameters. Proposition 1 gives a uniform Boolean upper bound

\[
\widetilde O\!\left(
\sqrt{\min(B,\sqrt N)}\,n\right)
\ \le\ \widetilde O(N^{1/4}n).
\]

For a semiprime the one separator query already returns q. For general
inputs a nonunit block must be resolved, including the case where a block
gcd equals N. Product trees or bounded inspection of that block supply
the needed refinement; the classical complete-factorization theorem
must be used for its precise guarantee, not an assumption that every
nonunit gcd is already proper.

The literature improves logarithmic factors beyond this generic
construction [1,2]. Established deterministic one-fifth factoring methods
are asymptotically better still. The current December 1, 2026
Harvey--Hittmeir paper continues to describe that one-fifth benchmark [3].
Its removal of a lower-bound hypothesis on a group-order parameter does
not assert polynomial-time factoring.

**Remaining Boolean obligation.** The batching construction materializes
order sqrt b coefficients and values. To obtain polynomial time in n,
one needs another algorithm or a stronger representation that avoids
that growth, with construction, output, and verification charged.
The known method answers the evaluation question at an exponential cost;
it does not settle the stronger polynomial-time question.

## 3. Every linear probe of the parabola has one of two exact forms

For the selected factor pair, define

\[
Q_S(t)=t^2-St+N.
\]

Let \(\mathcal L\) be any linear functional on the real vector space
spanned by \(1,t,t^2\). Its coefficients may depend on N, provided they
are supplied or computed and their cost is included. Write

\[
\ell_0=\mathcal L(1),\quad
\ell_1=\mathcal L(t),\quad
\ell_2=\mathcal L(t^2).
\]

**Theorem 2 (linear-measurement classification).**

\[
\boxed{
\mathcal L(Q_S)=\ell_2+N\ell_0-S\ell_1.
}
\]

If \(\ell_1=0\), the measurement is independent of the selected factor
sum. If \(\ell_1\ne0\), then

\[
S=\frac{\ell_2+N\ell_0-\mathcal L(Q_S)}{\ell_1}.
\]

With exact coefficients, measurement error at most epsilon induces
sum error at most epsilon/abs(ell_1), before arithmetic rounding.

**Proof.** Apply linearity term by term. Subtract the two formulas for
the exact and approximated measurement and divide by ell_1. \(\square\)

This classifies point values, fixed-point derivatives, and integrals
against known weights:

| Measurement | Exact dependence on S | Consequence |
|---|---|---|
| Q_S(t0) | t0²+N-t0 S | Useful affine encoding if t0!=0 |
| Q'_S(t0) | 2t0-S | Unit sensitivity to S |
| Q''_S(t0) | 2 | Independent of S |
| Derivative order >=3 | 0 | Independent of S |
| Integral from a to b | (b³-a³)/3+N(b-a)-S(b²-a²)/2 | Sensitivity is abs(b²-a²)/2 |
| Integral against w(t) | known terms minus S times integral(t w(t)) | Zero first moment erases S |

In particular, every unweighted integral over [-a,a] loses the odd linear
term; an even weight has the same property. Shading such a symmetric signed integral of this polynomial cannot identify
which factor-root parabola was chosen. An asymmetric integral preserves
the information but still requires evaluating the parabola's unknown
coefficient. The curvature Q''=2 is identical for all members of the
family.

Multiplying the functional by a large constant changes both the signal
and the acceptable absolute measurement error. It does not provide the
missing evaluation procedure. The theorem does not classify nonlinear
measurements, absolute areas, or integrals with unknown factor-dependent
limits; those must be considered separately.

## 4. Quantitative conversion of geometric measurements

The factor identities give

\[
S^2-D^2=4N,\qquad
p=(S+D)/2,\quad q=(S-D)/2.
\]

Once an integer S is supplied, a nonnegative-square test for S²-4N and a
parity check verify the pair. Once an integer D is supplied, the analogous
test uses D²+4N. After reconstruction require p>=q>=2 and verify pq=N;
for a supplied difference also require D>=0. These range checks reject
trivial and out-of-domain pairs. Invalid measurements can therefore be rejected exactly.
Construction of a valid measurement remains a separate problem.

The table gives sufficient certified accuracies with explicit room for
rounding. It concerns the specified nontrivial pair.

| Target measurement | Decoding relation | A sufficient input accuracy |
|---|---|---|
| Sum S | Round S | Absolute error <=1/4 |
| Vertex abscissa X | S=2X | Absolute error <=1/8 |
| Difference D | Round D, then S=sqrt(D²+4N) | Absolute error <=1/4 |
| Vertex ordinate Y | D²=-4Y | Absolute error <=1/16; round -4Y |
| Root-bounded area A | D³=6A | Absolute error <=1/24; round 6A |
| Factor-leg hypotenuse H | S=sqrt(H²+2N) | Error <=1/8 plus <=1/8 decoding error |
| Normalized sum sigma=S/sqrt N | S=sqrt N sigma | Error <=1/(8sqrt N) plus <=1/8 decoding error |
| Normalized hypotenuse h=H/sqrt N | S=sqrt N sqrt(h²+2) | Error <=1/(8sqrt N) plus <=1/8 decoding error |

The vertex ordinate is -D²/4. The bounded area follows by integrating
(p-t)(t-q) from q to p, giving D³/6. Taking exact integer square or cube
roots after rounding verifies the proposed measurements.

**Proposition 3 (hypotenuse conditioning).** For the right triangle
whose legs are p and q,

\[
H=\sqrt{p^2+q^2},\qquad
S=\sqrt{H^2+2N}.
\]

On H>=0 the latter map is 1-Lipschitz, since its derivative is
H/sqrt(H²+2N)<=1. Thus an interval [H_-,H_+] of width W containing H
and having nonnegative endpoints induces a sum interval of width at most W.
The normalized map has derivative at most sqrt N.

This H is the hypotenuse of the factor-leg triangle. It is not asserted
to equal a hypotenuse formed from the original sawtooth's prime-row or
rank coordinates. Such a triangle needs its own coordinate formula.

The required normalized accuracy uses O(n) fractional bits. Exponentially
small error in a numeric scale is not exponentially many accuracy bits.
The unresolved issue is a uniform fast computation of the certified
measurement, rather than the number of bits in its answer.

## 5. Exact ratio intervals and the benefit of the sum coordinate near balance

Let r=q/p=q²/N, so 0<r<=1. Then

\[
q=\sqrt{Nr},\qquad p=\sqrt{N/r},\qquad
S=\sqrt N\,f(r),\quad
f(r)=\sqrt r+\frac1{\sqrt r}.
\]

**Proposition 4 (interval transfer).** Suppose a certified interval
0<a<=r<=b<=1 is available. Then

\[
q\in[\sqrt{Na},\sqrt{Nb}],\quad
W_q=\frac{\sqrt N(b-a)}{\sqrt a+\sqrt b},
\]

and

\[
S\in[\sqrt N f(b),\sqrt N f(a)],\quad
W_S=\sqrt N(f(a)-f(b)).
\]

Moreover,

\[
W_S\le
\sqrt N\,\frac{1-a}{2a^{3/2}}(b-a).
\]

**Proof.** Square root is increasing and f is decreasing on (0,1].
Rationalizing the difference of roots gives W_q. The derivative
f'(r)=(r-1)/(2r^(3/2)) has greatest absolute value on [a,b] at a,
so the mean value theorem gives the bound. \(\square\)

A polynomial-width q interval permits testing its polynomially many
integer candidates; a polynomial-width S interval permits discriminant
tests. Neither transfer supplies the interval estimator.

There is a useful second-order effect at r=1:

\[
f(r)-2=\frac{(1-\sqrt r)^2}{\sqrt r}.
\]

For a promise r>=1-delta with 0<=delta<1,

\[
0\le S-2\sqrt N
\le
\sqrt N\,
\frac{\delta^2}
{\sqrt{1-\delta}(1+\sqrt{1-\delta})^2}
\le
\frac{\sqrt N\,\delta^2}{4(1-\delta)^{3/2}}.
\]

Thus when delta<=1/2, a ratio promise of width on the scale
N^(-1/4) sqrt(W(n)) around 1 gives a sum interval of width O(W(n)).
This can be substantially better than transferring the same interval
directly to q. It is the familiar close-factor advantage expressed as
conditioning of the sum coordinate.

A fixed-factor-ratio range, even one corresponding to equal factor bit
lengths, does not give this shrinking promise. If r stays bounded away
from 1 by a fixed positive amount, then S-2sqrt N is at least of order
sqrt N. If r also has a fixed positive lower bound, the order is exactly
Theta(sqrt N).
A percentage reduction in an empirical ratio error is not by itself a
worst-case interval-width theorem.

## 6. Logarithmic coordinates make the same conditioning explicit

Put

\[
u=\frac12\log(p/q)\ge0.
\]

Then

\[
p=\sqrt N e^u,\quad q=\sqrt N e^{-u},\quad
S=2\sqrt N\cosh u,\quad D=2\sqrt N\sinh u.
\]

If a certified interval is [u0-epsilon,u0+epsilon] with u0>=epsilon>=0,
the exact output interval widths are

\[
\begin{aligned}
W_S&=4\sqrt N\sinh(u_0)\sinh(\epsilon),\\
W_D&=4\sqrt N\cosh(u_0)\sinh(\epsilon),\\
W_q&=2\sqrt N e^{-u_0}\sinh(\epsilon).
\end{aligned}
\]

These follow by subtracting the endpoint values and applying the
hyperbolic addition formulas. For the one-sided interval [0,epsilon],

\[
W_S=2\sqrt N(\cosh\epsilon-1),
\]

which is quadratic in epsilon near zero. Elsewhere the first derivative
of S is D and controls the local sensitivity. The interval endpoints
can be transferred with certified numerical rounding; their original
construction is still required.

The coordinate u occupies an interval of length O(n) for nontrivial
pairs. That short domain does not prove a fast selector, since it can
encode many distinguishable sums and differences.

## 7. A precise close-factor promise gives a constructive short interval

**Theorem 5 (gap-to-sum localization).** Suppose N=pq, p>=q>=2, and a
certified bound 0<=D=p-q<=G is available. Then

\[
S\in
\left[
\left\lceil\sqrt{4N}\right\rceil,\;
\left\lfloor\sqrt{4N+G^2}\right\rfloor
\right].
\]

The real interval before rounding has width

\[
W_G=\sqrt{4N+G^2}-2\sqrt N
=\frac{G^2}{\sqrt{4N+G^2}+2\sqrt N}
\le\frac{G^2}{4\sqrt N}.
\]

In particular, the number of integer candidates is at most
G²/(4sqrt N)+1.

**Proof.** S²=4N+D², and square root is increasing. Rationalizing the
upper-minus-lower endpoint gives the displayed identity and bound.
The interval contains the true integer S, and integer rounding does not
increase its width. \(\square\)

A certified choice G=O(N^(1/4)sqrt(W(n))) yields polynomially many
candidates when W is polynomial. Each exact discriminant and parity
check has polynomial bit cost. The prior conservative schoolbook bound
is O((W(n)+2)n³), plus the cost of constructing and verifying G.
The computational statement assumes a polynomial-bit rational
description of G, or polynomial-cost certified endpoint enclosures.

This theorem gives a uniformly described polynomial-time routine on the
promised close-factor family. It does not prove that every semiprime
satisfies that promise. An N-only routine that outputs a small G must
also prove D<=G, rather than merely select a desirable bound.

For odd factors, the same statement is Fermat's method in the variable
a=S/2. Starting at a0=ceil(sqrt N), the successful candidate for the
specified pair occurs after

\[
\begin{aligned}
R&=S/2-\lceil\sqrt N\rceil+1\\
&\le 1+\frac{S-2\sqrt N}{2}\\
&=1+\frac{D^2}{2(S+2\sqrt N)}
\le1+\frac{D^2}{8\sqrt N}.
\end{aligned}
\]

This is an exact candidate-count upper bound, not a fitted exponent.
If another factor pair succeeds earlier, the actual count is smaller.
Even N is already divisible by 2.

### A direct Boolean connection for a selected semiprime pair

For 2<=B<=sqrt N and a semiprime with q<=p,

\[
q\le B
\iff
S\ge B+\frac NB
\iff
S\ge\left\lceil B+\frac NB\right\rceil.
\]

The function x+N/x is decreasing on [2,sqrt N], and S is an integer.
This is an exact HILO threshold in the sum coordinate. For a certified
real sum interval [L,U], first set L_Z=ceil(L), U_Z=floor(U), and
T=ceil(B+N/B). If L_Z>=T, the interval certifies yes; if U_Z<T, it
certifies no. If L_Z<T<=U_Z, this interval test alone leaves the decision
unresolved. Integer rounding matters: [7.9,8.1] contains only the integer
8, so it certifies yes at threshold 8 despite straddling the real threshold.
No sum estimator has been constructed by this identity.

## 8. Structural audit of the recorded small benchmark family

All five highlighted numerical examples in the published integral
records are odd semiprimes whose classical Fermat test succeeds at its
first candidate:

| N | Known pair q,p | ceil(sqrt N) | ceil(sqrt N)²-N | First-candidate result |
|---:|---:|---:|---:|---|
| 91 | 7,13 | 10 | 9=3² | 10±3 |
| 323 | 17,19 | 18 | 1=1² | 18±1 |
| 1147 | 31,37 | 34 | 9=3² | 34±3 |
| 3599 | 59,61 | 60 | 1=1² | 60±1 |
| 4087 | 61,67 | 64 | 9=3² | 64±3 |

The table is checked by the displayed integer arithmetic and uses only
N<=4096. It does not rerun or alter the recorded integral measurements.
Those measurements remain valid demonstrations of the certified integral
implementation on those inputs. They do not by themselves sample the
range of factor gaps, and their success does not demonstrate difficult
balanced-input behavior.

For contrast, the equal-factor-bit-length example
2257=37*61 starts at a0=48, for which 48²-2257=47 is not a square.
The next candidate a=49 succeeds because 49²-2257=144.
Both factors have six bits. The unbalanced example 93=3*31 reaches
its pair at a=17 after starting at a0=10, giving eight candidates.
These are small structural controls, not performance comparisons.

## 9. Proof obligations and cost record

| Item | Established result | Remaining obligation |
|---|---|---|
| Boolean clipping | Prefixes can be restricted to floor(sqrt N) | Faster arithmetic aggregation on that range |
| Factorial batching | Classical soft-O(N^(1/4)) worst-case scale | A compressed representation with polynomial total cost |
| Linear parabola probes | Exact affine dependence on S, or complete loss of S | Construct an informative measurement from N |
| Hypotenuse | Stable conversion to S | Efficient certified hypotenuse evaluation |
| Ratio/log coordinates | Exact interval-width transformations | Certified shrinking uncertainty on every intended input |
| Close-factor promise | Polynomial recovery for polynomial sum width | Uniformly establish the promise or cover its complement |
| Small benchmark suite | All five highlighted inputs are first-step Fermat cases | Report broader bounded gap coverage separately |

For batching, T_build and T_setup are included in the tree construction;
T_online is the evaluation, residue accumulation, and gcd work.
Verification of a returned divisor is polynomial. S_index is zero for
the no-precomputation formulation; S_peak includes the stated polynomial
trees and arithmetic workspace. No empirical peak-memory measurement
was made. Reusing a table can change amortized cost, but its build and
storage must still be charged to the first answer.

For geometric promises, T_build is the cost of obtaining and certifying
the interval or measurement, which remains unspecified in the general
case. T_online and T_verify after that promise are polynomial when the
interval has polynomial width. Assigning zero cost to T_build would
assume the missing theorem.

## Primary and project references

[1] A. Bostan, P. Gaudry, and E. Schost, *Linear Recurrences with
Polynomial Coefficients and Application to Integer Factorization and
Cartier--Manin Operator*, SIAM Journal on Computing 36(6), 1777--1806,
2007. Primary author-hosted paper:
https://specfun.inria.fr/bostan/publications/BoGaSc07.pdf
See the introduction for generic ring batching and Section 5 for the
sharper complete-factorization theorem.

[2] E. Costa and D. Harvey, *Faster deterministic integer factorization*,
2012. Primary paper:
https://arxiv.org/abs/1201.2116

[3] D. Harvey and M. Hittmeir, *Deterministic methods for finding elements
of large multiplicative order*, Research in Number Theory 12, article
123, published December 1, 2026. Primary journal article:
https://link.springer.com/article/10.1007/s40993-026-00824-0

[4] Dom the Developer, *Exact Recovery, Explicit Costs: A Complexity
Audit of Factorial and Binomial Selectors*, December 6, 2026.
https://domthedeveloper.com/math/problems/rsa/papers/factorial-audit/
Current source inspected:
https://github.com/DomTheDeveloper/math/blob/main/problems/rsa/papers/factorial-audit/paper.tex

[5] Dom the Developer, *Universal Selectors from N*, expanded published
edition, and its recorded small numerical examples:
https://domthedeveloper.com/math/problems/rsa/papers/universal-selectors/

The linear-functional classification and interval-conditioning results
are derived explicitly above. Their inclusion does not claim novelty
over all mathematical literature.
