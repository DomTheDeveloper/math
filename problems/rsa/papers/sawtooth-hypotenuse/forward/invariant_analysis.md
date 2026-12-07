# Normalized Area, Moments, and the Hidden Scale

**Dom the Developer** · December 7, 2026

## Scope

Assume \(N=pq\), with distinct odd primes \(p>q\ge3\), and define
\[
b=\pi(q)-1,\quad h=p(q-2)=N-2p,\quad
H=\sqrt{b^2+h^2},\quad E=bh.
\]
The preceding note proves \(1\le b\le(q-1)/2<q<p\), \(\gcd(N,b)=1\), \(\gcd(N,h)=p\), and \(0<H-h\le c=\sqrt{26}-5<1/10\).

These are new written proofs of normalized-area structure, precision, moments, a cumulative-area parabola, and centered recovery tolerances. They do not construct a fast evaluator of a selected measurement from \(N\), prove an impossibility result for other methods, or report a large-key experiment.

## 1. Normalized area removes the larger prime

**Theorem 1.** The selected normalized area satisfies
\[
\boxed{\mu=\frac EN=\frac{b(q-2)}q=b-\frac{2b}{q},
\qquad b-1<\mu<b,\qquad \lceil\mu\rceil=b.}
\]
Its reduced denominator is exactly \(q\).

**Proof.** Cancel \(p\) in \(E/N=bp(q-2)/(pq)\). Since \(0<2b\le q-1\), the correction \(2b/q\) lies strictly between zero and one. Finally
\[
\gcd(q,b(q-2))=1
\]
because \(q\) is odd and \(0<b<q\). \(\square\)

Thus the ratio depends only on the smaller prime and its rank. Once supplied exactly, it gives \(q\) as its denominator without a separate prime-rank inversion. Its reciprocal has reduced numerator \(q\), but can have a much larger denominator.

The distances to the two neighboring integers are
\[
\mu-(b-1)=\frac{q-2b}{q}\ge\frac1q,\qquad
b-\mu=\frac{2b}{q}\ge\frac2q.
\]
Since \(q<\sqrt N\), any estimate with
\[
|\widehat\mu-\mu|\le1/\sqrt N
\]
still lies strictly in \((b-1,b)\). Its ceiling therefore gives \(b\). This guarantee recovers the rank, not necessarily the factor at that accuracy.

The companion [area analysis](area_structure.md) gives stronger area-error guarantees using the odd-prime lattice. The present section isolates the normalized ratio.

## 2. Sharp separation between successive normalized areas

For an odd prime \(q\), put
\[
\mu(q)=(\pi(q)-1)(1-2/q).
\]

**Theorem 2.** If \(q'\) is the next prime after \(q\), then
\[
\boxed{\mu(q')-\mu(q)\ge13/15.}
\]
Equality occurs at \(q=3,q'=5\).

**Proof.** Put \(b=\pi(q)-1\). The next base is \(b+1\), and \(q'\ge q+2\). Hence
\[
\begin{aligned}
\mu(q')-\mu(q)
&=1+2b/q-2(b+1)/q'\\
&\ge1-\frac{2(q-2b)}{q(q+2)}.
\end{aligned}
\]
At \(q=3,b=1,q'=5\), equality gives \(13/15\). For \(q\ge5\), \(b\ge2\), so the last expression is at least
\[
1-\frac{2(q-4)}{q(q+2)}>13/15.
\]
The strict inequality is equivalent to
\[
q^2-13q+60=(q-13/2)^2+71/4>0.
\]
\(\square\)

| Smaller prime \(q\) | Base \(b\) | \(\mu(q)\) |
| --- | ---: | ---: |
| \(3\) | \(1\) | \(1/3\) |
| \(5\) | \(2\) | \(6/5\) |
| \(7\) | \(3\) | \(15/7\) |
| \(11\) | \(4\) | \(36/11\) |
| \(13\) | \(5\) | \(55/13\) |

An estimate with error strictly below \(13/30\) is compatible with at most one member of this sequence. This is uniqueness, not a polynomial-cost inversion algorithm: constructing nearby sequence values still involves primes and ranks, and no evaluator supplies the target estimate from \(N\).

## 3. Sufficient precision for rational reconstruction

**Theorem 3.** If a rational estimate \(z\) satisfies
\[
\boxed{|z-\mu|\le1/(2N),}
\]
then \(\mu\) is the unique rational in that error interval whose positive reduced denominator is at most \(\lfloor\sqrt N\rfloor\). It is a continued-fraction convergent of \(z\), with reduced denominator \(q\).

**Proof.** The target denominator is \(q<\sqrt N\). Distinct reduced fractions of denominators at most \(Q=\lfloor\sqrt N\rfloor\) differ by at least \(1/Q^2>1/N\). The stated interval has diameter \(1/N\), establishing uniqueness. Moreover
\[
|z-\mu|\le1/(2N)<1/(2q^2).
\]
Legendre's criterion places the reduced target among the convergents of \(z\); the denominator bound and exact interval test identify it. \(\square\)

The classical criterion appears in the [official Mathlib Diophantine Approximation documentation](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html). Its existing formalization is not a new formal proof of this note.

For \(n=\lfloor\log_2N\rfloor+1\), error at most \(2^{-(n+1)}\) suffices. At 2048 input bits, this is **2,049 binary fractional places**. Error at most \(2^{-1024}\) suffices for the earlier ceiling-based rank guarantee.

These are sufficient budgets, not optimality claims. They are smaller than the earlier complementary-angle budget because this denominator is \(q<\sqrt N\), while the reduced complementary slope can have denominator nearly \(N\). With an \(O(n)\)-bit representation of \(z\), continued fractions and interval comparisons have polynomial bit cost. Constructing \(z\) with the guarantee remains unresolved.

## 4. A complete monomial-moment formula

Let
\[
\mathcal T_{b,h}=\{(x,y):x\ge0,\ y\ge0,\ x/b+y/h\le1\},
\qquad M_{r,s}=\iint_{\mathcal T_{b,h}}x^r y^s\,dx\,dy,
\]
where \(r,s\) are nonnegative integers.

**Theorem 4.**
\[
\boxed{M_{r,s}=\frac{r!\,s!}{(r+s+2)!}b^{r+1}h^{s+1}.}
\]
The known multiplier \(C_{r,s}=(r+s+2)!/(r!s!)\) is an integer, and
\[
\boxed{C_{r,s}M_{r,s}=b^{r+1}h^{s+1},
\qquad \gcd(N,C_{r,s}M_{r,s})=p.}
\]

**Proof.** With \(x=bu,y=hv\), the region becomes \(u,v\ge0,u+v\le1\), and the integral is
\[
\frac{b^{r+1}h^{s+1}}{s+1}
\int_0^1u^r(1-u)^{s+1}\,du.
\]
Repeated integration by parts gives
\[
\int_0^1u^a(1-u)^k\,du=\frac{a!\,k!}{(a+k+1)!}
\]
for nonnegative integers \(a,k\). This proves the formula. The multiplier is an integer, since it is twice the multinomial coefficient with parts \(r,s,2\). The gcd follows because \(b\) is coprime to \(N\), while \(h\) contains \(p\) but not \(q\). \(\square\)

For the rectangle, the corresponding moment is
\[
\frac{b^{r+1}h^{s+1}}{(r+1)(s+1)},
\]
so clearing that denominator has the same gcd property.

For the super triangle \((-b,0),(b,0),(0,h)\), reflection gives moment zero for odd \(r\), and \(2M_{r,s}\) for even \(r\). An even moment, after multiplication by \(C_{r,s}\), has gcd \(p\), because \(N\) is odd. The zero odd moments are universal symmetry values.

By linearity, a polynomially weighted integral, after clearing its rational coefficients and factorial denominators, has the form \(bhP(b,h)\) for an integer polynomial \(P\). Its gcd with \(N\) is
\[
p\,\gcd(q,P(b,h)),
\]
which can be \(N\). A sum therefore needs an additional nonvanishing condition modulo \(q\), even though every monomial has the stated uniform property.

For fixed \(r,s\), output sizes and conditional arithmetic are polynomial in \(n=\log_2N+O(1)\). If the indices grow, their costs must be included: the power magnitudes use \(O((r+s+2)n)\) bits, and factorial multipliers use \(O((r+s+2)\log(r+s+2))\) bits. Binary encoding of a huge index does not make its expanded moment small.

The integration limits describe the selected region. A closed formula for the integral does not provide that region from \(N\).

### Centroids and dimensionless moments

Dividing by the area \(M_{0,0}=bh/2\) gives
\[
\overline x=b/3,\quad\overline y=h/3,\quad
\mathbb E[x^2]=b^2/6,\quad\mathbb E[y^2]=h^2/6,\quad
\mathbb E[xy]=bh/12.
\]
The variances are \(b^2/18,h^2/18\), and the covariance is \(-bh/36\), so the correlation is the universal constant \(-1/2\). For the super triangle, \(\overline x=0,\overline y=h/3\), and the correlation is zero by reflection.

The vertical centroid retains the hidden height. By contrast,
\[
\frac{M_{r,s}}{(bh/2)b^r h^s}
=\frac{2r!\,s!}{(r+s+2)!}
\]
is a universal constant. Normalizing by unknown dimensions removes them from the displayed expression; it does not evaluate them.

## 5. The cumulative-area parabola

At local height \(y\in[0,h]\), the super triangle has horizontal width \(2b(1-y/h)\). Its area accumulated from the base up to that height is therefore
\[
\boxed{A(y)=2by-\frac bh y^2,}
\]
with
\[
A'(y)=2b(1-y/h),\quad A''(y)=-2b/h,\quad A(h)=E.
\]
The quadratic extension has its vertex at \(y=h\). This specifies another height-recovery target, but its coefficients contain the selected base and slope.

Set \(u=y/h\) and divide by \(E\). The curve becomes
\[
\boxed{A(uh)/E=2u-u^2.}
\]
This universal parabola is known with no input. Its vertex is \(u=1\); mapping it back to the original height requires the unknown scale \(h\).

## 6. Centered recovery on the known height lattice

Since \(p\) is odd,
\[
\boxed{h=N-2p\equiv N-2\pmod4.}
\]
Let \(\mathcal L_N=\{k\in\mathbb Z:k\equiv N-2\pmod4\}\), and let \(R_N(x)\) round to its nearest member. The lattice is known from \(N\); if \(|x-h|<2\), the nearest member is uniquely \(h\).

### Center the hypotenuse excess

Write \(H=h+\delta\), \(0<\delta\le c=\sqrt{26}-5\). Then
\[
H-c/2-h\in(-c/2,c/2].
\]
Consequently,
\[
\boxed{|\widehat H-H|<2-c/2
\quad\Longrightarrow\quad R_N(\widehat H-c/2)=h.}
\]
An exactly rational alternative avoids evaluating \(c\): since \(0<\delta<1/10\),
\[
\boxed{|\widehat H-H|\le39/20
\quad\Longrightarrow\quad R_N(\widehat H-1/20)=h.}
\]
Indeed the centered intrinsic excess has absolute value strictly below \(1/20\), so the total error is strictly below \(2\). Both thresholds are sufficient guarantees, not claims of optimality among all recovery methods.

### Pair the two triangle perimeters

With \(T=b+h+H\), \(U=2b+2H\), the exact identity is \(h=T-U/2\). Thus
\[
\boxed{\epsilon_T+\epsilon_U/2<2
\quad\Longrightarrow\quad R_N(\widehat T-\widehat U/2)=h,}
\]
where \(\epsilon_T,\epsilon_U\) bound the two absolute input errors. Equal errors strictly below \(4/3\) suffice.

### Pair a rectangle perimeter with a coarse area

Put \(S=P_{\rm rect}/2=b+h\). The normalized-area identity gives
\[
S-E/N=h+t,\qquad t=2b/q\in(0,1).
\]
Therefore the centered combination \(S-E/N-1/2\) is strictly within \(1/2\) of \(h\). If
\[
\boxed{|\widehat S-S|+\frac{|\widehat E-E|}{N}\le3/2,}
\]
then
\[
\boxed{R_N(\widehat S-\widehat E/N-1/2)=h.}
\]
The proof is the triangle inequality: the supplied error is at most \(3/2\), and the intrinsic centered offset is strictly below \(1/2\). For example, errors at most \(3/4\) in \(S\) and \(3N/4\) in \(E\) suffice. If the supplied measurement is the full rectangle perimeter, its error contribution is \(\epsilon_{P_{\rm rect}}/2\).

This hybrid guarantee permits coarse area information because another selected measurement supplies the missing scale. Neither measurement is constructed from \(N\) by the cancellation identity.

These error statements treat rational input approximations and the indicated rational arithmetic exactly. Any further numerical evaluation error must be included in the stated budgets.

## 7. Scaling and nearly constant normalized shapes

For a known affine transformation \(Y=a(N)X+c(N)\), with \(a(N)\ne0\),
\[
|\widehat X-X|=\frac{|\widehat Y-Y|}{|a(N)|}.
\]
If the coefficients and inverses have polynomial-size encodings and are efficiently evaluable, the transformation and its inverse preserve efficient exact evaluation. Any improvement must come from a new evaluator of the transformed quantity, not merely the identity.

There are fast bounds-based approximations to normalized shapes. For \(t=b/h<1/\sqrt N\),
\[
0<H/h-1=\frac{t^2}{\sqrt{1+t^2}+1}<1/(2N),
\]
\[
0<1-\sin\theta<1/(2N),\quad
0<\cos^2\theta<1/N,\quad
0<E/H^2=\frac{t}{1+t^2}<1/\sqrt N.
\]
The constants \(1,1,0,0\) respectively meet these absolute error bounds. At 2048 input bits, the constant \(1\) already approximates the selected sine with error below \(2^{-2048}\).

Those constants contain no selected measurement: a call returning a known constant can be replaced by that constant. This observation does not prove that factoring from \(N\) is difficult. It identifies why that particular approximation supplies no additional computational operation.

## Paths forward

Normalized area yields an exact smaller-prime denominator, a sharp discrete separation, and a sufficient precision budget linear in input bit length. Monomial moments supply a proved family of integral targets. The cumulative-area parabola and centered lattice bounds clarify the selected coordinate and its sufficient accuracy.

The remaining obligation is an evaluator of a true selected normalized area, moment, centroid, or coefficient from \(N\), with certified error and complete cost accounting. A normalized graph must retain the cost of recovering its unknown scale. These results sharpen the targets; they do not establish a fast general selected-measurement evaluator.
