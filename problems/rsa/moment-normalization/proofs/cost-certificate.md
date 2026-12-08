# Certified cover compression for the centered hyperbola moment

**Dom the Developer — December 8, 2026**

## Scope

These are mathematical statements about specified integral-certification
models. They give neither a general factoring lower bound nor an efficient
algorithm for constructing the required global exclusion cover. No large
modulus is generated or tested. No factor-recovery program is supplied.

Write

\[
r=\sqrt N,\quad b=\operatorname{bitlength}(N),\quad
B=20N(b+2),\quad K_B=\lceil\sqrt B\rceil,\quad
I=[r/\sqrt2,r],\quad c=3/\sqrt2,
\]

\[
E(x)=\sin^2(\pi x)+\sin^2(\pi N/x),\quad
w(x)=\sqrt{1+(N/x^2)^2},\quad H(x)=x+N/x.
\]

The normalized centered integral is

\[
C_N=\frac{Y_B}{r}=\int_I f_N(x)\,dx,
\qquad f_N(x)=\left(\frac{H(x)}r-2\right)w(x)e^{-BE(x)}.
\]

For real x in I, f_N is nonnegative. Moreover,

\[
0\le\left(H(x)/r-2\right)w(x)
\le(c-2)\sqrt5<\frac13.
\tag{1}
\]

The final rational majorant uses c<17/8 and sqrt(5)<8/3.
The analytic statements below need N>=15; the semiprime promise is required
only when the previously published normalizer or factor-sum theorem is invoked.

## 1. A lower bound for one explicitly restricted certification model

Consider a partition of I into real intervals J_j with lengths ell_j. On each
panel, the method separately encloses the two sine-squared ranges, adds those
independent ranges to obtain an energy interval, and forms

\[
U_j=A_j e^{-B e_j},\qquad
A_j\ge\sup_{x\in J_j}(H(x)/r-2)w(x),
\]

where e_j is the lower endpoint of that independently summed energy range.
Its upper certificate for C_N is the nonnegative sum

\[
U=\sum_j\ell_j U_j.
\tag{2}
\]

The model permits arbitrary adaptive panels and exact arithmetic. It excludes
correlated arithmetic exclusions, cancellations between panels, and a separate
global theorem that replaces part of (2). This restriction is essential.

**Proposition.** If this model certifies U<=1/sqrt(B), it must use

\[
\boxed{K>\frac{\sqrt N}{25}}
\tag{3}
\]

panels. This applies to the centered numerator, even though the denominator
already has an analytical normalizer.

**Proof.** Let J=[r/sqrt(2),3r/4]. Write t=x/r. On J, the decreasing function
t+1/t-2 is at least

\[
\frac34+\frac43-2=\frac1{12},
\]

and w>=1. Hence the amplitude in (1) is at least 1/12 on J.

Any panel of horizontal length at least one contains a full period of
sin^2(pi x). Its reciprocal-coordinate range has length
N ell_j/(a_j b_j)>=ell_j because a_j b_j<=N on I. Thus both independently
exact sine-squared ranges are [0,1], so e_j<=0 (the tight choice is zero).
If such a panel intersects
J, its amplitude upper bound is at least 1/12, so its contribution to (2) is
at least 1/12. But B>=1800>144 implies 1/sqrt(B)<1/12. No such panel can
occur in a successful certificate.

Every panel intersecting J must therefore have length less than one. These
panels cover J, so their number exceeds

\[
|J|=\left(\frac34-\frac1{\sqrt2}\right)r>\frac r{25}.
\]

The last strict inequality follows from 1/sqrt(2)<71/100, proved by squaring.
This proves (3).

The target U<=1/sqrt(B) is deliberately loose. For the balanced distinct-prime
family, the published normalizer gives sqrt(pi B) Z_B<1+1/B<2. Thus

\[
C_N\le(c-2)Z_B<\frac1{4\sqrt B}.
\tag{4}
\]

A sufficiently accurate absolute enclosure of C_N must therefore be able to
meet the much looser target used in (3). For b-bit N, (3) is exponential in b.
For b=2048 it implies K>2^1018, since sqrt(N)>2^1023 and 25<32. This conclusion
concerns only the certification model (2). It says nothing about arbitrary
integrators, correlated block certificates, or factorization in general.

## 2. A bounded analytic neighborhood for the centered integrand

Put R=1/(64 K_B). For a real center u in I and |z-u|<=R, the disk stays away
from zero. In fact r/2<|z|<2r, so |N/z|<2r and |N/z^2|<4. The zeros of
1+N^2/z^4 lie at the four radius-r points with arguments pi/4,3pi/4,5pi/4,
7pi/4. They lie outside the disk. Consequently w has the unique analytic
square-root branch there that is positive at u, and |w(z)|<5. Also

\[
|H(z)/r-2|<6.
\]

For z=x+iy, |y|<=R and |Im(N/z)|<=4R. The identity
Re sin^2(a+it)>=-sinh^2(t), together with |sinh(t)|<=2|t| for |t|<=1, gives

\[
-\operatorname{Re}E(z)\le68\pi^2R^2<680R^2.
\]

Since B R^2<=1/4096,

\[
|e^{-BE(z)}|\le e^{680/4096}<e^{1/6}<2.
\]

Hence the uniform bound is

\[
\boxed{|f_N(z)|<M:=60\quad(|z-u|\le R).}
\tag{5}
\]

All bounds depend on N alone. No factor location enters the disk construction.
This is an elementary centered-integrand variant of the bounded-disk Taylor
construction already given in the preceding moment-evaluation note; no
priority claim is made for analytic quadrature or the coefficient formula.

## 3. A constructive sufficient condition for efficient additional work

Let 0<epsilon<=1. Suppose a verified certificate supplies a finite union R_set of m retained
intervals in I, of total length L, and proves

\[
0\le\int_{I\setminus R_{\rm set}} f_N(x)\,dx\le\epsilon/4.
\tag{6}
\]

The work to construct and verify this certificate is part of the total cost.
For the later bit-cost statement, retained endpoints must have explicit
rational or quadratic-algebraic descriptions of at most P_c bits, with
validated arithmetic at the stated precision. Arbitrary exact real endpoints
are not granted as an oracle.
One concrete way to prove (6) is to cover the complement by disjoint intervals
D_j of lengths ell_j and certified energy lower bounds lambda_j>=0 such that

\[
\frac13\sum_j\ell_j e^{-B\lambda_j}\le\epsilon/4.
\tag{7}
\]

Merely proving lambda_j>0 is insufficient. The complete quantitative sum in
(7), or another valid omitted-integral bound, is required.

Subdivide each retained component into panels of width at most R/2. Their
number K obeys

\[
\boxed{K\le m+128K_B L.}
\tag{8}
\]

For a panel centered at u, expand

\[
f_N(u+(R/2)t)=\sum_{k\ge0}\gamma_k t^k.
\]

By (5), Cauchy's estimate gives |gamma_k|<=M 2^{-k}. Points of the panel have
|t|<=1/2. Let J>=1 and omega_j=e^{2 pi i j/J}. Exact discrete coefficients

\[
d_k=\frac1J\sum_{j=0}^{J-1}
f_N(u+(R/2)\omega_j)\omega_j^{-k},\qquad0\le k<J,
\]

satisfy

\[
d_k=\sum_{s\ge0}\gamma_{k+sJ},\qquad
|d_k-\gamma_k|\le
\frac{M2^{-k-J}}{1-2^{-J}}.
\]

The combined truncation and aliasing error of sum_{k=0}^{J-1}d_k t^k on the
panel is at most 4M 2^{-J}. Its integrated error over all retained panels is
at most 4ML 2^{-J}. Thus

\[
J=\max\left\{1,\left\lceil\log_2\frac{16ML}{\epsilon}\right\rceil\right\}
\tag{9}
\]

makes that contribution at most epsilon/4. If L=0 there are no retained panels
and this construction is unnecessary.

Computed coefficient errors bounded by eta=epsilon/(8L) each contribute at
most 2 eta L=epsilon/4, because sum_{k>=0}|t|^k<=2. Give the final polynomial
integration, endpoint representation, and accumulated arithmetic a further
epsilon/4 allowance. Together with (6), these allocations certify total
absolute error at most epsilon in C_N. The endpoint allowance must account for
any changes in the stated coverage; a missing boundary sliver cannot simply
be omitted.

This is a mathematical specification, not an implemented evaluator. Given
validated subroutines of polynomial bit cost for algebraic endpoints,
elementary complex functions, roots of unity, and finite sums at the requested
precision, the local work is

\[
O\bigl((m+K_B L)\,\operatorname{poly}(b+\log(1/\epsilon)+P_c+\log(m+1))\bigr).
\tag{10}
\]

One may use the naive O(J^2) coefficient sums; no fast-transform claim is
needed. L<r implies J=O(b+log(1/epsilon)). The normalized coefficients are
bounded by M and formed by averages, avoiding a large interpolation norm.
If L is too small to matter, (1) directly bounds its whole contribution.

In particular, a polynomial-time cover construction and verification with
P_c=poly(b), together with m+K_B L=poly(b) and epsilon=2^{-poly(b)}, would suffice for polynomial
additional local integration work. This condition does not assume access to
the factors or an integral oracle. It does require an actual algorithm and
certificate for the global cover, which has not been constructed in this work.

## 4. What the condition does and does not settle

The previous integer-window construction has total retained length below two
but visits Theta(sqrt(N)) neighborhoods. Its analytic local panel count is
O(sqrt(N b)); its arithmetic-conditioned bit cost is O(sqrt(N) poly(b)).
It does not meet the compression condition in (10). A short retained length
alone is insufficient when the number of components or the cost of proving
their exclusions is large.

Likewise, a single final panel containing a zero does not imply that every
other panel can be discarded. A positive energy has to be large enough,
relative to B, its interval length, and the assigned tolerance, to yield the
quantitative bound (6). Nearby positive-energy panels may carry nearly all
the Gaussian mass.

The more accurate analytical distance theorem changes an error constant. It
does not construct the cover, reduce m, bound K_B L, or pay for verification.
The unresolved algorithmic task is a small, cheaply verifiable cover meeting
(6), or a different global evaluator with an equivalent proved cost.

The Taylor/DFT compression criterion above applies to the ORIGINAL analytic
centered integrand f_N. It does not automatically apply to the alternative
Jacobian weight J_N=|E'|/(2 sqrt(E)): the absolute value has cusps at
positive-energy critical points, and a direct interval quotient can encounter
0/0 near an energy zero. A polynomial local-integration claim for that new
weight would require its own branch, regularity, and numerical enclosure
analysis; none is supplied by this cost theorem.

## References and attribution

- Dom the Developer, *Certifying the Moment: Numerical Evidence and Evaluation
  Costs*, Section 6, integer-window Taylor construction:
  https://domthedeveloper.com/math/problems/rsa/moment-evaluation/paper.pdf
- Dom the Developer, *Universal Normalization of Hyperbola Moments*, revision 2:
  https://domthedeveloper.com/math/problems/rsa/moment-normalization/paper.pdf
- NIST DLMF, Section 2.3(iii), Laplace's method:
  https://dlmf.nist.gov/2.3#iii
- Erich Novak, *Some Results on the Complexity of Numerical Integration*,
  especially the explicitly specified point-information model in Section 1:
  https://users.fmi.uni-jena.de/~novak/novak2.pdf

The lower bound above is proved directly for its narrower interval-upper-sum
model. Novak's survey supplies background on the need to specify admissible
information; its general theorems are not invoked as bounds for this
arithmetically structured integrand family.
