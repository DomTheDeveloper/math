# Geometry and algebra after the universal selector construction

**Intermediate mathematical note — December 6, 2026**

## Findings and scope

The useful additions are exact identities and restrictions on particular representations:

1. The natural nonnegative complex extension has a strict real-projection inequality. Its imaginary coordinate cannot lower the tilted objective.
2. Every smooth scalar reparameterization of the factor hyperbola trades coordinate length against phase speed. Their product is at least N/2−√N on the smaller-factor half. The balanced coordinate already achieves bounded phase speed on a domain of the necessary order for this criterion.
3. An area-preserving transformation flattens the divisor strip into a rectangle. Ordinary area is independent of N; the integer-point count contains the factor information, and the transformed grid is not a lattice.
4. A difference-of-squares residual supplies an exact integer, constant-gap point test, leaving an explicit interval zero-existence obligation.
5. The factorial-gcd target is polynomial-time Turing equivalent to factorization. Gamma notation does not provide an efficient modular factorial evaluator.

These are paper-level derivations, without novelty or formal-verification claims. No general polynomial-time selector is established. No numerical factor search or published-file edit was performed.

Let N≥2 be an integer and n=floor(log₂N)+1. Write

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad t>0.
\]

An all-input least-divisor selector returns N for a prime. Formulations for nontrivial pairs below explicitly have an empty prime-input case.

## 1. Strict projection of the nonnegative complex extension

For z=x+iy with x≥2, define

\[
H_N(z)=|\sin(\pi z)|^2+|\sin(\pi N/z)|^2,\qquad
r=\frac{N}{x^2+y^2}.
\]

**Proposition.** For every N≥2, x≥2, and real y,

\[
\boxed{H_N(x+iy)-E_N(x)\ge
       \left(\pi^2-\frac1{16}\right)y^2.}
\]

**Proof.** The identity

\[
|\sin(\pi(a+ib))|^2=\sin^2(\pi a)+\sinh^2(\pi b)
\]

and N/z=rx−iry give

\[
H_N(x+iy)-E_N(x)=
\sinh^2(\pi y)+\sinh^2(\pi ry)
+\sin^2(\pi rx)-\sin^2(\pi N/x).
\]

The derivative of sin²(πa) has absolute value at most π. Since

\[
\frac Nx-rx=\frac{r y^2}{x},
\]

the last difference is at least −πr y²/x. Applying sinh²u≥u² twice,

\[
\begin{aligned}
H_N(x+iy)-E_N(x)
&\ge y^2\left[\pi^2(1+r^2)-\frac{\pi r}{x}\right]\\
&=y^2\left[
\pi^2\left(r-\frac1{2\pi x}\right)^2+
\pi^2-\frac1{4x^2}\right]\\
&\ge\left(\pi^2-\frac1{16}\right)y^2.
\end{aligned}
\]

For every λ>0, define
\(\mathcal F_{N,\lambda}(z)=\Re z+\lambda H_N(z)\) on 2≤Re z≤N.
Every nonreal point has strictly larger objective than its real projection.
Therefore

\[
\min_{\substack{2\le\Re z\le N\\\Im z\in\mathbb R}}\mathcal F_{N,\lambda}(z)
=\min_{2\le x\le N}\{x+\lambda E_N(x)\},
\]

and every global minimizer lies on the real axis. Existence follows from
the compact real interval. In particular λ=N³ gives the earlier real
global minimum.

The λ>0 condition matters: when λ=0, all imaginary coordinates at x=2
minimize the objective. The inequality does not assert monotonicity in
|y| or exclude higher off-axis local minima. It concerns this specific
modulus-square extension, not arbitrary complex algorithms or contour
methods.

Negative real inputs give E_N(−t)=E_N(t). Extending the tilted objective
with linear term t to [−N,−2] selects the trivial endpoint −N; replacing
that term by |t| mirrors the positive task.

### 1.1 The same projection bound in one quaternionic or octonionic variable

Let A be the standard quaternion algebra ℍ or octonion algebra 𝕆, with
its usual conjugation and Euclidean norm; see [R3] for this algebraic
background. For N≥2 write w=x+v, where x=Re w≥2 and v is imaginary, and
define

\[
H_N^A(w)=\|\sin(\pi w)\|^2+\|\sin(\pi Nw^{-1})\|^2.
\]

Here sine means its real-coefficient power series. Put y=‖v‖. If y>0,
then I=v/y satisfies I²=−1, and the real plane C_I=span{1,I} has product

\[
(a+bI)(c+dI)=(ac-bd)+(ad+bc)I.
\]

It is therefore an associative subalgebra isometrically isomorphic to
ℂ, even when A=𝕆. Both the sine series and

\[
Nw^{-1}=\frac{N(x-v)}{x^2+y^2}
\]

remain in this same plane. Consequently H_N^A(w) equals the preceding
complex H_N(x+iy), and its projection bound gives

\[
\boxed{H_N^A(x+v)-E_N(x)\ge
       (\pi^2-1/16)\|v\|^2.}
\]

For v=0 the assertion holds with equality. Thus, for every λ>0, every
nonreal w has strictly larger Re w+λH_N^A(w) than its real projection.
On 2≤Re w≤N the minimum exists and equals the real minimum, and all
global minimizers are real. This corollary concerns only this particular
one-variable norm-square extension. It gives no obstruction to other
objectives or algorithms involving several independent noncommuting
variables.

## 2. A global length–phase-speed tradeoff

The arithmetic phases form the curve

\[
\Phi_N(t)=(t,N/t),\qquad 2\le t\le\sqrt N.
\]

For N≥16, its Euclidean arc length satisfies

\[
\mathcal L_N=\int_2^{\sqrt N}\sqrt{1+N^2/t^4}\,dt,\qquad
\frac N2-\sqrt N\le\mathcal L_N\le\frac N2-2,
\qquad\mathcal L_N\ge N/4.
\]

Use sqrt(1+a²)≥a and sqrt(1+a²)≤1+a, with a=N/t², and integrate.

Let t=t(u) be a smooth increasing parameterization of this entire
interval, u∈[a,b], with maximum vector phase speed

\[
V=\sup_u
\sqrt{\left(\frac{dt}{du}\right)^2+
      \left(\frac{d(N/t)}{du}\right)^2}.
\]

Arc length is unchanged by parameterization, so

\[
\boxed{(b-a)V\ge\mathcal L_N\ge N/2-\sqrt N.}
\]

Thus a scalar coordinate cannot simultaneously have polynomially bounded
interval length and polynomially bounded derivatives of both phases, in
the input length n. This restricts globally controlling the phases by
reparameterization. It is not a lower bound for factoring, integration,
or the derivative of the possibly cancelling sum E_N.

### Balanced z already achieves the favorable scale for this criterion

For z=t−N/t,

\[
\frac{dt}{dz}=\frac{t^2}{t^2+N}=j,\qquad
\frac{d(N/t)}{dz}=j-1,\qquad
1/\sqrt2\le\sqrt{j^2+(1-j)^2}\le1.
\]

Its interval [2−N/2,0] has length N/2−2. It therefore achieves bounded
phase speed with coordinate length within a constant factor of the arc
length. Rescaling that interval to unit length multiplies phase
derivatives by N/2−2.

### An exact constant-curvature coordinate

Arc length itself,

\[
s(t)=\int_2^t\sqrt{1+N^2/v^4}\,dv,
\]

makes the phase vector have unit speed. At a divisor d,

\[
E_N(t)=\pi^2(1+N^2/d^4)(t-d)^2+O((t-d)^3),
\]

hence

\[
E_N(t(s))=\pi^2(s-s(d))^2+O((s-s(d))^3).
\]

The second derivative at every divisor is now exactly 2π², improving the
balanced coordinate's constant-factor range to a common quadratic
coefficient. Its domain still has length Θ(N). Evaluating and inverting
s must also be costed, and no improved complex-strip estimate is claimed.

### Logarithmic compression pays in phase speed

With t=√N e^u,

\[
E_N(t(u))=
1-\cos(2\pi\sqrt N\cosh u)\cos(2\pi\sqrt N\sinh u).
\]

The smaller-factor half has length log(√N/2)=O(n). Its phase speed is

\[
\sqrt{t^2+N^2/t^2},
\]

at least N/2 at t=2. The energy's second u-derivative at a divisor is
\(2\pi^2(d^2+N^2/d^2)\). The short coordinate interval contains narrow
features; the arc-length invariant quantifies the tradeoff.

## 3. A flattened divisor strip and an exact area obstruction

For integer 2≤B≤N, define

\[
\mathcal R_N(B)=
\{(x,y):2\le x\le B,\ (N-1)/x<y\le N/x\}.
\]

For an integer point (k,l), N−1<kl≤N forces kl=N. Therefore

\[
\#(\mathcal R_N(B)\cap\mathbb Z^2)
=\#\{k:2\le k\le B,\ k\mid N\}.
\]

But ordinary Euclidean area is

\[
\boxed{\operatorname{area}\mathcal R_N(B)
=\int_2^B dx/x=\log(B/2),}
\]

independent of N. For B=10 this area is the same for N=91 and N=97,
although the first region contains (7,13) and the second contains no
integer point. Ordinary shaded area cannot distinguish those cases.

The different coordinates

\[
u=\log x,\qquad v=xy
\]

have Jacobian determinant

\[
\det\begin{pmatrix}1/x&0\\y&x\end{pmatrix}=1.
\]

They map the strip exactly to
\([\log2,\log B]\times(N-1,N]\). The region is a simple rectangle, but the
image of the positive integer grid is

\[
\Lambda=\{(\log k,kl):k,l\in\mathbb Z_{>0}\}.
\]

It is not an additive lattice: (log2,2) and (log3,3) belong to it, while
their sum (log6,5) does not. Testing level N in its k-th vertical row is
still a divisibility test.

The original strip is nonconvex for B>2: the chord connecting different
points on the strictly convex upper boundary y=N/x lies above that
boundary and outside the strip. The transformation gains a convex region
by losing the ordinary integer lattice.

### Ordinary moments have explicit closed forms

For nonnegative integer a,b,

\[
\iint_{\mathcal R_N(B)}x^ay^b\,dx\,dy
=
\frac{N^{b+1}-(N-1)^{b+1}}{b+1}
\begin{cases}
(B^{a-b}-2^{a-b})/(a-b),&a\ne b,\\
\log(B/2),&a=b.
\end{cases}
\]

Integrating first in y proves the formula. These are explicit elementary
expressions in N and B, without an additional divisor-count oracle.
This does not prove that arbitrary processing of them cannot factor N:
the input N already determines its factors.

Using an arithmetic counting measure instead of ordinary area preserves
the desired information. Its efficient evaluation is the remaining
computational task and cannot be treated as a free integral.

## 4. An exact constant-gap difference-of-squares formulation

Assume N≥4 and restrict integer D to

\[
0\le D\le D_{\max}:=\lfloor N/2-2\rfloor.
\]

Let S_N(D) be a nearest integer to sqrt(D²+4N) having the same parity as
D, with a fixed rule for ties. Define

\[
\boxed{\Delta_N(D)=
\frac14\left|S_N(D)^2-D^2-4N\right|.}
\]

Because same-parity squares differ by a multiple of four, Δ_N(D) is a
nonnegative integer. Hence it is either zero or at least one.

**Exact recovery.** A zero gives

\[
p=\frac{S_N(D)+D}{2},\qquad q=\frac{S_N(D)-D}{2},
\qquad pq=N.
\]

Both are integers and q≥2. Indeed D≤N/2−2 implies sqrt(D²+4N)≥D+4, and
at a zero S_N(D) equals that square root. Conversely every nontrivial
factor pair p≥q≥2 gives a zero at D=p−q. Its D lies in the stated range
because N/q−q is decreasing in q≥2.

A candidate can be checked using integer square roots and a constant
number of comparisons. If a=floor(sqrt(D²+4N)), take the largest
same-parity integer s≤a; compare D²+4N with (s+1)² to choose s or s+2.
No floating square-root approximation is required. Binary-search integer
square roots and schoolbook multiplication already give a polynomial
bit-cost point test.

This is a useful exact reformulation: the nonzero point gap is constant,
whereas the trigonometric energy can be very small at an invalid
candidate. It does not give a fast global selector. There are Θ(N)
possible D values, and Δ_N is not convex or monotone. For example,

\[
\Delta_{45}(4)=0,\qquad \Delta_{45}(8)=3,\qquad
\Delta_{45}(12)=0.
\]

The zeros encode 45=9·5 and 45=15·3.

**Precise remaining obligation.** Prove a polynomial-in-n algorithm for

\[
Z_N(L,U)=
[\exists D\in\mathbb Z\cap[L,U]:\Delta_N(D)=0]
\]

on arbitrary subintervals of [0,D_max], with construction, arithmetic,
precision, and certificate verification all charged. Logarithmically
many such interval queries locate a zero. Suffix queries locate the
largest zero, which corresponds to the least divisor because N/q−q is
strictly decreasing in q. For a prime the full interval has no zero and
the all-input selector returns N. Inputs 2 and 3 are immediate cases.

Only the suffix instances Z_N(L,D_max) are needed for least-divisor
selection. They are the sharper target: once the least divisor is known,
their answer follows from its maximal factor difference. No reverse
polynomial reduction is asserted for the stronger arbitrary-interval
variant.

No procedure satisfying that suffix-query obligation is supplied here.
Replacing it by an exact global minimization operator would merely
restate the unresolved work.

## 5. Parabolas: explicit sufficient promises and their normalization

For a specified positive integer factor pair N=pq, p≥q, put

\[
S=p+q,\qquad g=p-q,\qquad Q_S(t)=t^2-St+N.
\]

Its roots are p,q; its vertex is (S/2,−g²/4); and the area between its
roots and the horizontal axis is

\[
A=\int_q^p -Q_S(t)\,dt=\frac{g^3}{6}.
\]

A certified estimate of S within 1/4 identifies the integer S by rounding.
More generally, a certified interval containing a nontrivial factor sum,
of width polynomial in n and with polynomial-bit rational endpoints,
suffices: enumerate its integers, test S²−4N for being a nonnegative
square, check matching parity, and retain p,q≥2. The number of candidates
and each exact check then have polynomial bit cost.

The central promise is obtaining that interval from N for every composite
input. A short interval without a guaranteed contained factor sum is
insufficient; a primality or empty-case guarantee is also needed for an
all-input algorithm.

Normalization does not remove the required information. Writing

\[
t=\sqrt N\,u,\qquad \sigma=S/\sqrt N
\]

gives the parabola u²−σu+1. Error at most 1/(4√N) in σ suffices to recover
S. This requires O(n) accuracy bits, not exponentially many bits, but
it does not supply a fast evaluator for the unknown σ. A bounded σ-range
can still contain Θ(√N) possible integer sums after decoding.

There is also a constant-accuracy conditional area oracle: if

\[
|\widehat A-A|\le1/24,
\]

then 6Â is within 1/4 of the integer g³. Round, take an exact integer cube
root to obtain g, and compute S=sqrt(g²+4N) to recover p,q. This applies
to the **specified factor-root parabola**. It does not construct its
missing coefficient S from N or identify which factor pair the region
should represent. An oracle that always used the trivial pair (N,1)
would not select a nontrivial factor for a composite input.

## 6. Changing the underlying algebra

In the split algebra with j²=1, let w=a+jb and conjugate w to a−jb.
Then

\[
w\overline w=a^2-b^2=(a+b)(a-b).
\]

With a=S/2 and b=D/2 this is the factor hyperbola again. For odd integer
factors a,b are integers; other parity cases move to a half-integer grid.
The new multiplication law does not remove the grid-selection
requirement.

Using i²=−1 instead gives a²+b². It changes the representation problem:
for example 3 is not a sum of two integer squares, since squares modulo
4 are 0 or 1. Thus this norm equation is not an all-N substitute for the
original factor-pair condition.

Over the complex numbers, xy=N is smoothly parameterized by
t↦(t,N/t), t≠0. Over the rationals the same expression supplies rational
points immediately. Integral coordinates impose precisely the
divisibility condition again. All nonzero-N curves are even isomorphic
over the rationals under (x,y)↦(x,y/N), which sends them to xy=1; the
integer grid changes under this normalization. The continuous curve's
smoothness or low dimension alone cannot distinguish the required
integer witnesses.

## 7. A concrete compression improvement for divisor counts

The transformed arithmetic measure admits a fully costed baseline that
improves on scanning all B cells when B is much larger than √N. Set

\[
T_M(B)=\sum_{k=1}^B\left\lfloor\frac Mk\right\rfloor.
\]

Then the prefix divisor count is exactly

\[
\boxed{\#\{2\le k\le B:k\mid N\}
=T_N(B)-T_{N-1}(B)-1.}
\]

The subtracted one removes k=1. For a current positive quotient
q=floor(M/k), the same quotient persists through

\[
r=\min\{B,\lfloor M/q\rfloor\}.
\]

That entire block contributes q(r−k+1). Terms after k>M are zero.
There are O(√M) positive-quotient blocks: at most floor(√M) have a
starting index at most √M, while later quotients are below √M and decrease
strictly between blocks. Hence both sums, and therefore the count, can be
computed with O(min(B,√N)) blocks.

### Explicit schoolbook bit accounting

For M=N or N−1 and 1≤B≤N, every index, quotient, and block endpoint has
O(n) bits. The accumulation also has O(n) bits, because

\[
0\le T_M(B)\le MB\le NB\le N^2.
\]

Using standard schoolbook division and multiplication, a block uses a
constant number of O(n²)-bit-cost divisions, a multiplication, and
O(n)-bit-cost additions or comparisons. Thus each block costs O(n²)
bit operations. Taking the difference of the two sums and removing k=1
does not increase the order. The continuous triangular map's prefix area
is half this exact integer count, so both tasks have the bound

\[
\boxed{\text{one exact prefix count or triangular area: }
O\!\left(\min\{B,\sqrt N\}\,n^2\right)
\text{ bit operations}.}
\]

Independently evaluating the O(n) bisection queries needed to locate the
first positive prefix gives

\[
\boxed{\text{least divisor by independent prefix bisection: }
O(\sqrt N\,n^3)\text{ bit operations}.}
\]

This includes prime inputs: the first positive prefix then occurs at B=N.
No precomputed table or shared work between bisection queries is assumed.

Repeated least-divisor extraction gives complete factorization with the
same asymptotic bound, rather than an additional factor n. If N_j is the
remaining integer at step j, each extracted divisor is at least 2, so
N_j≤N/2^j and its bit length n_j≤n. Therefore

\[
\sum_{j:N_j\ge2}\sqrt{N_j}\,n_j^3
\le n^3\sqrt N\sum_{j\ge0}2^{-j/2}
=\frac{\sqrt N\,n^3}{1-1/\sqrt2}.
\]

The exact divisions that remove the returned factors fit within this
bound. Consequently complete repeated extraction costs O(√N n³) bit
operations in this schoolbook model.

This is a theoretical improvement over the direct O(B)-cell scan for long
prefixes. It remains exponential in n and does not improve the elementary
O(√N) candidate scale for factor selection. No new best factoring bound
is claimed.

This compression applies to the integer count and triangular area. It
does not automatically evaluate the smooth prefix integral J_N or the
tilted global minimum. An O(poly(n)) bound on a more effective block
representation is the stronger unresolved target.

## 8. Factorial gcd, Gamma, and prime-adic descriptions

For integer 1≤B≤N,

\[
G_N(B)=\gcd(N,B!).
\]

It satisfies

\[
G_N(B)>1
\iff \text{some prime divisor of N is at most B}
\iff \text{some divisor in [2,B] exists}.
\]

If q is the least prime divisor, then G_N(B)=1 for B<q and

\[
\boxed{G_N(q)=q.}
\]

Indeed q appears exactly once in q!, and no other prime dividing N is
smaller than q. This remains correct for prime powers and for prime N,
when q=N.

### Exact full G is polynomially equivalent to factorization

An exact G evaluator, followed by O(n) bisection queries, returns q.
Repeated extraction provides complete factorization with polynomially
many queries.

Conversely, suppose the factorization N=∏p_i^{e_i} is supplied. Counting
the multiples of p_i, then p_i², and so on in B! gives

\[
v_{p_i}(B!)=\sum_{j\ge1}\left\lfloor B/p_i^j\right\rfloor,
\quad
G_N(B)=\prod_i p_i^{\min(e_i,v_{p_i}(B!))}.
\]

There are at most n relevant primes and at most n nonzero terms per
prime, using polynomial-bit integers. The result has at most n bits.
Thus the full G task, rather than only its Boolean threshold, has the
two-way polynomial-time Turing equivalence.

This contrasts with full prefix divisor-count evaluation: knowing the
prime factorization does not by itself supply the reverse polynomial
counting algorithm used in that claim. The reduction for G is explicit.

### What Gamma notation does and does not change

Define Γ(B+1)=∫₀^∞tᴮe⁻ᵗdt. Integration by parts repeatedly, starting with
∫₀^∞e⁻ᵗdt=1, gives Γ(B+1)=B!. Hence gcd(N,Γ(B+1)) is an exact
specification.

A numerical method that reconstructs the entire integer B! by rounding
needs absolute error below 1/2. A generic relative-error enclosure of
size ε therefore needs ε<1/(2B!). Its relative precision requirement is
Θ(B log B) bits. This follows already from

\[
(B/2)^{\lfloor B/2\rfloor}\le B!\le B^B
\]

for large B. The full integer also has that many output bits.

This is a barrier to materializing and rounding the full factorial,
not to every modular-factorial method. B! modulo N has only n bits.
Sequential modular multiplication costs O(B) multiplications, but the
large size of B! does not prove that all modular algorithms need that
many operations. An efficient compressed modular factorial or direct G
evaluator remains an exact, concrete target.

A supplied prime p makes the valuation sum above inexpensive. A prime-adic
description still needs to locate the relevant primes dividing N. Using
the composite N as though it were that prime does not supply those
valuations: for N=91 and B=7, gcd(91,7!)=7 although the power-divisibility
index max{k:91^k divides 7!} is zero. No general prime-adic impossibility
claim follows; a proposed evaluator must state its prime-dependent input
and its bit-cost algorithm.

## 9. Low dimension requires the right algorithmic structure

Lenstra's original theorem gives polynomial solvability of integer
**linear** programming with a fixed number of variables [R1]. It does
not apply directly to the curved nonconvex strip, the equality xy=N,
or the nonlinear image of the integer grid.

As a precise warning against inferring tractability from two variables
and degree two, Manders and Adleman prove NP-completeness for deciding
natural-number solutions of αx²+βy−γ=0 with binary-encoded coefficients
[R2]. This is a different family; it does not prove the same hardness for
the special equation xy=N or for the constructions here.

A useful positive proof obligation would be to construct, from N in
polynomial time, a fixed-dimensional rational polyhedron with
polynomially many polynomial-bit inequalities whose integer witnesses
decode to a nontrivial factor, with an exact empty-case guarantee. That
would bring an established fixed-dimensional linear theorem into scope.
Neither logarithmic normalization nor the split-algebra identity
constructs such a polyhedron.

## 10. Recommended next proof targets

| Target | Exact mathematical content | Missing computational theorem |
|---|---|---|
| Transformed rectangle occupancy | Counts the original divisor-strip integer points | Polynomial-time occupancy for the nonlattice set Λ |
| Constant-gap Δ suffix query | Detects whether a factor difference lies above a cutoff | Polynomial-time zero existence on [L,D_max] |
| Factor-sum interval | Polynomial width plus guaranteed containment suffices | Uniform N-only construction and empty-case handling |
| Factorial gcd G_N(B) | Full evaluator is two-way polynomially equivalent to factoring | Compressed exact evaluation without the factorization input |
| Fixed-dimensional rational linear model | Established integer-linear machinery would apply | Polynomial-size construction and exact witness correspondence |

The projection inequality removes the extra imaginary coordinate for
one natural objective. The arc-length invariant limits further scalar
coordinate balancing. The rectangle identity separates ordinary area
from arithmetic counting, while quotient blocks give a genuine but
still exponential improvement over enumerating every triangular cell.
These results suggest focusing on certified arithmetic aggregation or
integer-point compression instead of further rescaling the same curve.

## Primary sources used for external theorems

[R1] H. W. Lenstra, Jr., *Integer Programming with a Fixed Number of
Variables*, Mathematics of Operations Research 8(4), 538–548, 1983.
Author-hosted original paper:
https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf
Publisher DOI:
https://doi.org/10.1287/moor.8.4.538

[R2] K. L. Manders and L. Adleman, *NP-Complete Decision Problems for
Binary Quadratics*, Journal of Computer and System Sciences 16(2),
168–184, 1978. The corresponding original 1976 Berkeley report contains
the stated theorem:
https://www2.eecs.berkeley.edu/Pubs/TechRpts/1976/Archive/ERL-m-615.pdf
Journal DOI:
https://doi.org/10.1016/0022-0000(78)90044-2

[R3] John C. Baez, *The Octonions*, Bulletin of the American Mathematical
Society 39, 145–205, 2002. Primary reference for the standard real normed
division algebras and their conjugation and norm:
https://arxiv.org/abs/math/0105155

The external complexity theorems and algebraic background are attributed
above. The displayed projection bounds, examples, and computational
reductions are derived explicitly here; no secondary-source complexity
claim is used.
