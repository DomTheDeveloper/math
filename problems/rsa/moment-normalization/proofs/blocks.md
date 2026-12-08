# Whole-block energy certificates from integer projections

**Dom the Developer — December 8, 2026**

## Result and scope

There is an explicit way to bound the entire contribution of a real interval
without sampling each candidate integer. Use an integer linear form
\(L(x)=aN/x+cx\) whose variation over the interval is small. If its complete
range stays away from the integers, that separation gives a lower bound on the
two-phase energy and an upper bound on the whole interval's mass.

The main energy theorem below requires no knowledge of the factors and no
primality promise. Its fixed example excludes the complete interval
\([57,63]\) for \(N=5353\), proving its normalizer contribution is less than
\(2^{-170}\), using exact rational arithmetic and no numerical sine or
exponential evaluation. A second fixed interval containing the known integer
point is correctly left unexcluded.

Rational tangent choices connect this certificate to established interval
factorization methods. In particular, Hiary's 2016 paper already gives a
deterministic method that treats short intervals collectively, with
\(N^{1/3+o(1)}\) bit complexity. Consequently, the local rational-approximation
idea and that exponent must not be described as a new factoring breakthrough.
The contribution of this note is a self-contained quantitative connection to
the concentrated moment and its integration-error budget.

No general target interface, large-modulus trial, or factor-search program was
implemented. A faster polynomial-in-bit-length global moment evaluator remains
unresolved.

## 1. Definitions

Let \(N>0\), \(B>0\), and \(r=\sqrt N\). For the integer-input
moment used in the accompanying note, \(B=20N(b+2)\), where
\(b=\operatorname{bitlength}(N)\). The spatial interval is

\[
I_N=[r/\sqrt2,r].
\]

For \(x>0\), define

\[
E_N(x)=\sin^2(\pi x)+\sin^2(\pi N/x),
\quad w_N(x)=\sqrt{1+(N/x^2)^2},
\quad H_N(x)=x+N/x.
\]

On any measurable \(J\subseteq I_N\), write

\[
Z_J=\int_J w_N(x)e^{-BE_N(x)}\,dx,
\qquad
A_J=\int_J H_N(x)w_N(x)e^{-BE_N(x)}\,dx,
\]

and \(\mathcal L_J=\int_Jw_N(x)\,dx\). The elementary bounds

\[
\sqrt2\le w_N(x)\le\sqrt5,
\qquad 2r\le H_N(x)\le3r/\sqrt2
\]

depend only on the spatial domain. Thus
\(\mathcal L_J\le\sqrt5\,|J|\).

## 2. Integer-projection energy theorem

Let \(a,c\in\mathbb Z\) not both vanish, and put

\[
L_{a,c}(x)=aN/x+cx.
\]

Suppose that the complete image of \(J\) is enclosed by an interval
\([\ell,u]\), and that

\[
\eta:=\operatorname{dist}([\ell,u],\mathbb Z)>0.
\]

Then, for every \(x\in J\),

\[
\boxed{E_N(x)\ge\frac{4\eta^2}{a^2+c^2}.}
\]

Consequently,

\[
\boxed{
Z_J\le\mathcal L_J
\exp\!\left(-\frac{4B\eta^2}{a^2+c^2}\right),
}
\]

\[
\boxed{
A_J\le\frac{3r}{\sqrt2}\mathcal L_J
\exp\!\left(-\frac{4B\eta^2}{a^2+c^2}\right).
}
\]

### Proof

Let \(m,n\) be nearest integers to \(x,N/x\), and set

\[
\rho^2=(x-m)^2+(N/x-n)^2.
\]

The inequality \(|\sin(\pi t)|\ge2\operatorname{dist}(t,\mathbb Z)\)
gives \(E_N(x)\ge4\rho^2\). Since \(an+cm\) is an integer,

\[
\operatorname{dist}(L_{a,c}(x),\mathbb Z)
\le |a(N/x-n)+c(x-m)|
\le\sqrt{a^2+c^2}\,\rho.
\]

The left side is at least \(\eta\), proving the pointwise inequality.
Integrating the resulting density bound proves the two mass inequalities.

This argument uses the correlation between \(x\) and \(N/x\). Bounding the
two sine ranges independently can discard that correlation completely.

The coefficients can be chosen primitive, \(\gcd(a,c)=1\), without loss in
this application. If they have a common divisor, the exact image of an integer
point lies in that divisor's multiple lattice, which should be used in place of
\(\mathbb Z\) before rescaling.

## 3. Exact rational enclosure of the projection

Let a block have center \(v>0\) and half-width \(h<v\). Suppose \(a>0\).
For \(|t|\le h\), the exact identity

\[
\frac{N}{v+t}
=\frac Nv-\frac{Nt}{v^2}
+\frac{Nt^2}{v^2(v+t)}
\]

gives

\[
L_{a,c}(v+t)=C+Dt+rac{aNt^2}{v^2(v+t)},
\]

where

\[
C=\frac{aN}{v}+cv,
\qquad D=c-\frac{aN}{v^2}.
\]

The remainder is nonnegative. Hence

\[
\boxed{
L_{a,c}([v-h,v+h])
\subseteq
\left[
C-|D|h,
C+|D|h+\frac{aNh^2}{v^2(v-h)}
\right].
}
\]

For rational \(v,h\), every endpoint in this enclosure is rational. A gap
from the integer lattice can be checked by integer arithmetic alone. With
\(\ell=C-|D|h\) and the displayed upper endpoint \(u\), set
\(k=\lfloor\ell\rfloor\). If \(k<\ell\le u<k+1\), then

\[
\eta=\min(\ell-k,k+1-u).
\]

If this condition fails, the projection certificate has not excluded the
block. It must not be treated as a proof that the block contains a factor.

For inputs of \(O(b)\) bits, evaluating and checking this already supplied
certificate takes polynomial bit work. This says nothing about how many
certificates are needed globally or how often a proposed choice has a useful
gap.

## 4. Fixed exact certificate: seven integer centers at once

Take the already known toy input

\[
N=5353,\qquad b=13,\qquad B=20N(b+2)=1605900.
\]

Choose

\[
v=60,\qquad h=3,\qquad a=2,\qquad c=3.
\]

The block \(J=[57,63]\) lies in \(I_N\): this is checked without square
roots by \(2\cdot57^2\ge N\) and \(63^2\le N\). The block contains seven
integer centers. The exact quantities are

\[
C=\frac{10753}{30},\qquad D=\frac{47}{1800},\qquad
\frac{aNh^2}{v^2(v-h)}=\frac{5353}{11400}.
\]

Thus

\[
L_{2,3}(J)
\subseteq
\left[\frac{71671}{200},\frac{2046193}{5700}\right]
\subset(358,359).
\]

The certified integer gap is

\[
\eta=\frac{107}{5700}.
\]

Therefore throughout the entire real interval,

\[
\boxed{
E_N(x)\ge\frac{11449}{105592500}>\frac1{10000}.
}
\]

Using the stronger exact rational bound, \(BE_N(x)>174\). Also
\(\mathcal L_J\le6\sqrt5<16\). Since \(e>2\),

\[
\boxed{Z_{[57,63]}<16\,2^{-174}=2^{-170}.}
\]

For the normalized numerator,

\[
\boxed{A_{[57,63]}/r<3\,2^{-170}.}
\]

These bounds are far smaller than the previously specified common integration
budget \(D_*=1/(64\pi e r\sqrt B)\). For example, the earlier elementary
estimate \(D_*>2^{-2b-12}=2^{-38}\) already makes the comparison immediate.

No numerical sine or exponential is evaluated by `block_fixture.py`. It checks
all the displayed rational identities and inequalities, then uses the written
analytical lemmas. This removes the experimental transcendental-arithmetic
backend from this particular certificate. The Python integer implementation
and the mathematical proof remain trust assumptions; no proof-assistant run
is claimed.

### A necessary non-exclusion check

For the same \(N\), choose \(v=53,h=1,a=1,c=2\). The projection enclosure
contains the integer 207, so \(\eta=0\) and the certificate does not exclude
\([52,54]\). The known witness, consulted afterward, is \((53,101)\), for
which \(2\cdot53+101=207\) and \(E_N(53)=0\). Thus the positive example is
paired with a factor-containing block that must be preserved.

The result record is `block_fixture_results.json`. It records two fixed
certificates, zero trigonometric or exponential calls, the post-check witness,
and measured setup/online/verification and memory scope. These are tiny
diagnostics, not performance scaling measurements.

## 5. Why rational tangents give short projection ranges

Here is a conservative, self-contained block-size statement. Let \(v,h\) be
positive integers, \(h\ge1\), and assume

\[
h\le v/2,\qquad 32Nh^3\le v^3.
\]

Dirichlet approximation, or a continued-fraction convergent, supplies integers
\(1\le a\le4h\) and \(c\) with

\[
\left|c-aN/v^2\right|\le\frac1{4h}.
\]

The projection enclosure from Section 3 then has width at most

\[
2h\left|c-aN/v^2\right|
+\frac{aNh^2}{v^2(v-h)}
\le\frac12+\frac{8Nh^3}{v^3}
\le\frac34.
\]

Thus

\[
\boxed{\text{the whole projection range contains at most one integer.}}
\]

There are two distinct cases:

1. If it contains no integer, Section 2 gives a positive energy gap and a
   whole-block mass certificate. The size of the gap still matters; positivity
   alone does not guarantee an adequate error budget.
2. If it contains an integer \(m\), any integer point of the hyperbola in the
   block must lie on the line \(ay+cx=m\). For \(a,c>0\), the line meets the
   hyperbola in at most two real points. An exact certificate can test those
   intersections for integer coordinates. An integer root in the x-coordinate
   alone is insufficient: its y-coordinate must also be an integer.

The second case is arithmetic, rather than a new conclusion from the
Boltzmann density. On writing \(y=N/x\), the intersection condition is the
quadratic equation \(cx^2-mx+aN=0\); checking the finitely many possible
integer intersections uses exact integer square-root and remainder checks.
This note does not implement a general search over such blocks.

For \(v\asymp\sqrt N\), the displayed sufficient condition permits
\(h\asymp N^{1/6}\). Covering an interval of length \(\Theta(\sqrt N)\) at
that block size still takes \(\Theta(N^{1/3})\) blocks. Finding the local
rational approximation and checking a supplied short-block certificate are
polynomial-bit tasks; the number of blocks remains exponential in
\(b=\operatorname{bitlength}(N)\).

This is a block-count conclusion for the specified local construction. It is
not a universal limit on larger arithmetic blocks, and it is not a measured
runtime for the existing moment integrator.

## 6. Lifting an exact lattice-exclusion certificate to a mass bound

There is a second useful connection to the moment that does not require a
large projection gap. Let \(N\ge15\) be an integer, and let
\(K=\{m,m+1,\ldots,n\}\) be a consecutive integer block. Suppose an exact
certificate proves that no \(k\in K\) has \(N/k\in\mathbb Z\). Set

\[
J=I_N\cap[m-1/2,n+1/2].
\]

Then

\[
\boxed{E_N(x)>1/N\quad\text{for every }x\in J,}
\]

and hence

\[
\boxed{Z_J\le\mathcal L_J e^{-B/N},\qquad
A_J\le\frac{3r}{\sqrt2}\mathcal L_J e^{-B/N}.}
\]

### Proof

Suppose instead that \(E_N(x)\le1/N\). Let \(k,l\) be nearest integers to
\(x,N/x\), and write \(\rho^2=(x-k)^2+(N/x-l)^2\). Then
\(\rho^2\le1/(4N)\). On the spatial interval,
\(x^2+(N/x)^2\le5N/2\), so

\[
|N-kl|
\le\sqrt{5N/2}\,\rho+\rho^2/2
\le\sqrt{5/8}+\frac1{8N}<1.
\]

Since the product difference is an integer, \(kl=N\). Small energy rules
out a half-integer tie for \(x\), so its nearest integer lies in \(K\).
This contradicts the supplied lattice-exclusion certificate.

The argument applies to arbitrary integer \(N\ge15\); it does not need
semiprimality. The stronger promise is needed elsewhere to turn the full
normalized moment into a particular factor sum.

An arithmetic block certificate therefore has a direct role in certified
integration: it can justify omitting a complete region. However, obtaining the
certificate must be charged to the evaluator. Treating a divisor-free-block
oracle as a constant-time primitive would hide the main unresolved work.

## 7. A restricted limitation of independent interval boxes

Consider a method that bounds \(\sin^2(\pi x)\) and
\(\sin^2(\pi N/x)\) independently over each real panel, then combines those
ranges by ordinary interval arithmetic. If a panel \(X\subset I_N\) has
width at least one, each of the two coordinate ranges contains both an integer
and a half-integer. Indeed, \(|(N/x)'|\ge1\) on \(I_N\), so the reciprocal
coordinate range has width at least that of \(X\).

Thus the independent energy enclosure has lower endpoint zero and upper
endpoint two. The density upper bound is at least \(\sqrt2\), and the panel
mass upper bound is at least \(\sqrt2\,|X|\).

For example, a final normalizer upper certificate \(Z\le4/\sqrt B\), with
\(B\ge1800\), cannot retain even one such panel. Every panel must have width
less than one, requiring more than

\[
|I_N|=(1-1/\sqrt2)\sqrt N
\]

panels to cover the whole domain.

This is a lower bound for this particular normalizer-upper-bound procedure.
It does not apply to all ratio certificates, to methods that exploit
correlations such as Section 2, or to arbitrary moment evaluators. In
particular, the argument cannot be promoted to a factoring lower bound.

The fixed block \([57,63]\) illustrates the distinction: independent sine
ranges give no positive energy lower bound there, while the correlated integer
projection gives the exact rational lower bound in Section 4.

## 8. Literature check and novelty boundary

The relevant prior work is Ghaith A. Hiary, *A deterministic algorithm for
integer factorization*, Mathematics of Computation 85 (2016), no. 300,
2065--2069; arXiv:1408.2608v3. It develops short-interval tests using rational
approximation to the reciprocal function and proves
\(N^{1/3+o(1)}\) bit complexity. Its explicit local reciprocal identity and
continued-fraction construction confirm that the underlying interval-at-once
idea is established. The exact constant choices in Section 5 are conservative
choices for this note, not a claimed improvement to that paper.

Primary sources consulted:

- Hiary's paper and abstract: https://arxiv.org/abs/1408.2608
- Full author manuscript: https://arxiv.org/pdf/1408.2608
- Author's publication list, confirming the journal citation:
  https://people.math.osu.edu/hiary.1/
- Hales and Hiary, *A generalization of Lehman's method*, The Ramanujan Journal
  65 (2024), 1773--1790: https://doi.org/10.1007/s11139-024-00959-7
- Hittmeir, *A time-space tradeoff for Lehman's deterministic integer
  factorization method*: https://arxiv.org/abs/2006.16729

The last two sources provide historical and algorithmic context. This note
does not claim their stronger algorithms have been implemented or combined
with the present moment. The whole-block energy and mass inequalities are
proved explicitly above, and no claim that they are novel in the literature
is made.

## Paths forward

The block aggregation question has a concrete partial answer: integer
projections provide exact whole-block mass certificates, and classical
rational approximation supplies short projection ranges. What remains is a
global result that reduces the number or total cost of those certificates
while maintaining an integration error budget.

Useful next proof obligations include a uniform guarantee for larger blocks,
collective verification of many projections, or a new way to aggregate the
remaining integer-line intersections. Any proposed improvement must disclose
its projection-selection cost, the number of blocks, all root or remainder
checks, retained integration work, and peak storage. The successful fixed
certificate does not imply a polynomial-time global evaluator or a large-key
recovery result.
