# Spectral and Generating-Function Compression of the Universal Selector

**Intermediate mathematical audit — December 6, 2026**  
**Scope:** Exact identities, numerical conditioning, and bounds for specified representations. No factor-recovery experiments, changes to the published checkout, or claims of a polynomial-time classical factoring algorithm.

## 1. Outcome and the task that remains

Let \(N\ge2\), \(n=\lfloor\log_2N\rfloor+1\), and \(1\le B\le N\). Write
\[
D_N(B)=\sum_{k=2}^{B}[k\mid N],\qquad
P_N(B)=[D_N(B)>0].
\]
The published selector already proves that a finite integral decides \(P_N(B)\) with a specified gap. Here are several different ways to express the same arithmetic information.

The strongest positive compression result in this note is that the finite Lambert series
\[
\mathcal L_B(z)=\sum_{k=2}^{B}\frac{z^k}{1-z^k}
\]
is uniformly easy to evaluate deep inside the unit disk, even when \(B\) is exponentially large in its bit length. Its \(N\)-th coefficient is exactly \(D_N(B)\). The unresolved operation is extracting that distant coefficient with polynomial total bit cost. Ordinary contour extraction exposes both a precision problem and a sampling problem, proved below.

Other completed results are:

- the reduced rational denominator of \(\mathcal L_B\) has degree \(\Theta(B^2)\);
- direct equispaced Cauchy extraction needs \(\Omega(B)\) samples because its lower-index aliases are positive;
- a finite Fejér-kernel sum gives the divisor count with constant accuracy, but its outer sum still has \(B-1\) terms;
- even the cumulative integral itself requires exponentially large global polynomial or Fourier degree in a precisely stated representation;
- analyticity alone does not make the quantitative analytic parameters small.

These statements leave compressed circuits, cancellation-aware summation, different contours, decision-only methods, and other representations open. They are not lower bounds on all factorization algorithms. The statements and proofs below are paper-level, not Lean formalized. No novelty claim is made.

## 2. An exact Lambert-series coefficient, with an efficient interior evaluator

### Proposition 1: the coefficient identity

For \(B\ge2\) and \(|z|<1\),
\[
\boxed{\mathcal L_B(z)=\sum_{m=1}^{\infty}D_m(B)z^m.}
\tag{1}
\]
Here \(D_m(B)=\#\{k:2\le k\le B,\ k\mid m\}\), whether or not \(B\le m\).

**Proof.** Expand each denominator as a geometric series:
\[
\frac{z^k}{1-z^k}=\sum_{j\ge1}z^{kj}.
\]
There are finitely many \(k\)-summands, and every series converges absolutely in the disk. A term contributes to the coefficient of \(z^m\) exactly when \(k\mid m\). This is the finite-support instance of the Lambert-series divisor identity in DLMF §27.7 [S1]. \(\square\)

Thus a uniform algorithm that returns \([z^N]\mathcal L_B\) to absolute error \(1/4\), in time polynomial in \(\log N+\log B\), would decide \(P_N(B)\). Binary search would return the least divisor using \(O(n)\) calls. Repeated extraction and division would factor \(N\) with polynomially many calls. The Boolean predicate \(P_N(B)\) and factorization have the usual polynomial-time Turing reductions in both directions: a known factorization answers the predicate by comparing its least prime with \(B\). No converse polynomial-time reduction from factorization to the full prefix count \(D_N(B)\) is asserted here.

### Proposition 2: evaluation inside a fixed disk is genuinely compressed

For \(0<r<1\), \(|z|\le r\), and an integer \(K\ge1\),
\[
\left|\mathcal L_B(z)-
\sum_{k=2}^{\min(B,K)}\frac{z^k}{1-z^k}\right|
\le \frac{r^{K+1}}{(1-r)^2}.
\tag{2}
\]
In particular, on \(|z|\le1/2\), the tail is at most \(2^{1-K}\).

**Proof.** Bound \(1-|z|^k\) below by \(1-r\), then sum the geometric tail. If \(K\ge B\), the actual tail is zero. \(\square\)

Taking \(K=p+3\) leaves less than \(2^{-p-2}\) truncation error. The \(O(p)\) retained terms can be accumulated with an additional controlled error below \(2^{-p-1}\). The denominators are uniformly bounded away from zero: for \(k\ge2\) and \(|z|\le1/2\), \(|1-z^k|\ge3/4\). Successive powers, divisions, and additions at \(p+O(\log(p+2))\) working bits therefore give polynomial bit cost in the requested precision \(p\), the input length of \(z\), and \(\log B\). Input-point error can also be charged, since the derivative sum is uniformly bounded on this disk.

This is a real success of compression: evaluating a sum with a huge upper index does not require visiting all its terms. It does **not** provide an efficient oracle for every coefficient of its power series.

## 3. What coefficient extraction costs in specified representations

### Proposition 3: the minimal rational denominator has quadratic degree

For \(B\ge2\), write \(\mathcal L_B=A_B/Q_B\) with coprime polynomials over \(\mathbb C\). Up to a nonzero scalar,
\[
Q_B(z)=\prod_{d=1}^{B}\Phi_d(z),\qquad
\deg Q_B=\sum_{d=1}^{B}\varphi(d)=\Theta(B^2).
\tag{3}
\]
The elementary bounds
\[
\frac{B^2}{8}<\deg Q_B\le\frac{B(B+1)}2
\tag{4}
\]
are sufficient here.

**Proof.** Every pole of a summand is a root of unity and is simple. At a primitive \(d\)-th root \(\zeta\), a summand with \(d\mid k\) has residue
\[
\operatorname{Res}_{z=\zeta}\frac{z^k}{1-z^k}=-\frac{\zeta}{k}.
\]
For \(2\le d\le B\), the sum of these residues is
\[
-\frac{\zeta}{d}H_{\lfloor B/d\rfloor}\ne0.
\]
At \(d=1\), the residue is \(-(H_B-1)\ne0\). Hence no root-of-unity pole of order at most \(B\) cancels. These are all the poles, establishing the denominator.

For the lower degree bound, count coprime ordered pairs \((a,b)\in\{1,\ldots,B\}^2\). The number of noncoprime pairs is at most
\[
\sum_{j=2}^{B}\left\lfloor\frac Bj\right\rfloor^2
<\frac34B^2,
\]
because
\[
\sum_{j=2}^{\infty}j^{-2}
<\frac14+\int_2^\infty x^{-2}\,dx=\frac34.
\]
The coprime-pair count is \(2\sum_{d\le B}\varphi(d)-1\), so the claimed lower bound follows. The upper bound uses \(\varphi(d)\le d\). \(\square\)

Consequently, explicitly expanding the reduced rational function or using an algorithm whose work is polynomial in this denominator degree does not give a polynomial-in-\(\log B\) evaluation method. **Degree is not a lower bound on arithmetic-circuit size.** For example, a high power can be represented by repeated squaring. Proposition 3 therefore does not exclude a short circuit or a special-purpose coefficient algorithm.

### Proposition 4: Cauchy extraction has an explicit precision condition number

For \(0<r<1\),
\[
D_N(B)=\frac{r^{-N}}{2\pi}
\int_0^{2\pi}\mathcal L_B(re^{i\theta})e^{-iN\theta}\,d\theta.
\tag{5}
\]
As a linear functional of the boundary values equipped with uniform norm, this coefficient extractor has operator norm \(r^{-N}\). A uniform boundary perturbation of size \(\epsilon\) can therefore change the coefficient by \(\epsilon r^{-N}\).

**Proof.** The upper bound follows by the triangle inequality. It is attained by the boundary perturbation \(\epsilon e^{iN\theta}\), the restriction of the polynomial \(\epsilon(z/r)^N\). \(\square\)

For a generic certification based only on uniform boundary error, error \(1/4\) in the coefficient requires boundary error at most \(r^N/4\). At radius \(1/2\), this means about \(N+2\) fractional bits. Proposition 2 is polynomial in that precision, not in its logarithm.

If only \(\operatorname{poly}(n)\) boundary-accuracy bits are to be used, one needs
\[
-\log r=O(\operatorname{poly}(n)/N),
\qquad
1-r=O(\operatorname{poly}(n)/N).
\tag{6}
\]
The contour then approaches the unit-circle poles. This is a conditioning statement for the specified boundary-error model; it does not prohibit exploiting the exact Lambert structure or correlated error.

Digit packing has the same precision issue in another form. With an integer base \(q>B\), the coefficients \(D_m(B)<q\) are the base-\(q\) digits of \(\mathcal L_B(1/q)\). Reaching the \(N\)-th digit requires \(N\log_2q\) bits in the ordinary explicit representation. An exponent written in binary is not the same as materializing the corresponding integer or those digits.

### Proposition 5: positive aliases force many equispaced samples

Consider the uncorrected \(Q\)-point Cauchy/trapezoidal extractor
\[
\widehat a_{N,Q}(r)=
\frac{1}{Qr^N}\sum_{j=0}^{Q-1}
\mathcal L_B(r\omega_Q^j)\omega_Q^{-jN},
\qquad \omega_Q=e^{2\pi i/Q}.
\tag{7}
\]
Even with exact function values,
\[
\widehat a_{N,Q}(r)
=\sum_{\substack{m\ge1\\m\equiv N\ ({\rm mod}\ Q)}}
D_m(B)r^{m-N}.
\tag{8}
\]
If
\[
Q\le\min(B-1,N-2),
\tag{9}
\]
then \(\widehat a_{N,Q}(r)-D_N(B)>1\). In particular, accurate extraction by this rule requires
\[
Q\ge\min(B,N-1)=\Omega(B)
\quad\text{when }2\le B\le N.
\tag{10}
\]

**Proof.** Roots-of-unity orthogonality gives (8). Every aliased coefficient is nonnegative. Set
\[
j_*=\left\lfloor\frac{N-2}{Q}\right\rfloor,\qquad
m_*=N-j_*Q.
\]
Under (9), \(j_*\ge1\) and \(2\le m_*\le Q+1\le B\). The integer \(m_*\) is one of its own counted divisors, so \(D_{m_*}(B)\ge1\). Its contribution to the error is at least \(r^{-j_*Q}>1\). \(\square\)

This specializes the familiar contour/Fourier aliasing identity discussed by Trefethen and Weideman [S2], but uses the arithmetic coefficients' positivity to obtain a one-sided obstruction. Increasing precision cannot fix this sampling error. Subtracting aliases, changing the contour rule, or avoiding full coefficient recovery may change the task; their construction and certification costs would need separate proofs.

## 4. A finite Fourier filter with a constant decision gap

The elementary roots-of-unity projector is exact:
\[
[k\mid N]=\frac1k\sum_{j=0}^{k-1}e^{2\pi i jN/k}.
\tag{11}
\]
Expanding it literally over every \(k\le B\) uses \(\Theta(B^2)\) exponential terms. Collapsing the geometric sum gives the original divisibility test for each \(k\), leaving \(B-1\) candidate tests.

A smoother finite alternative is useful as a target for compressed summation. Define
\[
\Phi_M(x)=
\begin{cases}
\left(\dfrac{\sin(\pi Mx)}{M\sin(\pi x)}\right)^2,&x\notin\mathbb Z,\\
1,&x\in\mathbb Z,
\end{cases}
\quad M\in\mathbb Z_{\ge1}.
\tag{12}
\]
It is the continuous trigonometric polynomial
\[
\Phi_M(x)=\frac1{M^2}
\sum_{h=-(M-1)}^{M-1}(M-|h|)e^{2\pi ihx}.
\tag{13}
\]

### Proposition 6: a constant-accuracy finite spectral count

For \(B\ge2\), put \(M=B^2\) and
\[
S_N(B)=\sum_{k=2}^{B}\Phi_{B^2}(N/k).
\]
Then
\[
\boxed{0\le S_N(B)-D_N(B)\le\frac1{4B}\le\frac18.}
\tag{14}
\]
An approximation to \(S_N(B)\) with absolute error at most \(1/8\) therefore rounds to \(D_N(B)\). Comparison with \(1/2\) decides \(P_N(B)\).

**Proof.** A divisor contributes exactly one. For a nondivisor, the rational number \(N/k\) has distance at least \(1/k\) from the integers. Since \(|\sin(\pi x)|\ge2\operatorname{dist}(x,\mathbb Z)\),
\[
0\le\Phi_M(N/k)\le\frac{k^2}{4M^2}.
\]
Summing and using \(\sum_{k=2}^{B}k^2\le B^3\) proves (14). The final rounding error is at most \(1/4\). \(\square\)

The parameter \(M\) has only \(O(n)\) bits, and each rationally specified summand can be evaluated with polynomial bit cost. Exact rational argument reduction distinguishes the removable integer case; in the noninteger case the denominator is at least \(2/k\), so only \(O(n)\) extra precision bits are needed for controlled evaluation. A direct sum with each term accurate to \(O(1/B)\) costs \(B\,\operatorname{poly}(n)\), not polynomial in \(n\). Expanding (13) has degree \(B^2-1\) and is even less economical.

This gives a concrete alternate research target: certify the structured reciprocal-phase sum \(S_N(B)\) to constant accuracy with total work polynomial in \(\log N+\log B\). No such uniform evaluator is established in this note.

## 5. Compression of the cumulative integral itself

The existing report already gives an \(\Omega(N)\) degree obstruction for uniformly approximating \(\sin^2(\pi N/t)\) on \([2,3]\). The following bounds instead concern the **cumulative function being queried**, and so do not merely repeat that energy-approximation result.

Let
\[
\beta=4N^2n,\qquad
K_N(t)=e^{-\beta(\sin^2(\pi t)+\sin^2(\pi N/t))},
\]
\[
a=\frac32,\quad b=N+\frac12,\quad
C_N(t)=\int_a^tK_N(s)\,ds,\quad
\epsilon_N=\frac1{4N^7}.
\tag{15}
\]

### Proposition 7: a global polynomial representation needs large degree

For every even \(N\ge4\), a real polynomial \(p\) satisfying
\[
\sup_{a\le t\le b}|p(t)-C_N(t)|\le\epsilon_N
\]
has degree
\[
\boxed{\deg p\ge\frac{\sqrt{Nn}}{4\sqrt2}.}
\tag{16}
\]

**Proof.** First, \(K_N(t)\le e^{-\beta\sin^2(\pi t)}\). The interval length \(b-a=N-1\) is an integer. Periodicity and the sine-distance bound give
\[
0\le C_N(t)\le
(N-1)\,2\int_0^\infty e^{-4\beta u^2}\,du
=\frac{(N-1)\sqrt\pi}{2\sqrt\beta}
<\frac{\sqrt\pi}{4\sqrt n}.
\tag{17}
\]
Consequently \(\|p\|_\infty\le1/\sqrt n\).

Set \(\delta=1/(10N^2\sqrt n)\). Since \(N/2\) is integral, for \(|t-2|\le\delta\) we have
\[
E_N(t)\le\pi^2\delta^2(1+N^2/9)
\le\frac{\pi^2N^2\delta^2}{4}.
\]
Thus \(\beta E_N(t)\le\pi^2/100<1/10\), and \(K_N(t)>9/10\). Also \(\epsilon_N\le\delta/4\), using \(n\le N\) and \(N\ge4\). Therefore
\[
p(2+\delta)-p(2-\delta)
\ge\frac95\delta-2\epsilon_N\ge\delta.
\]
At some \(\xi\in(2-\delta,2+\delta)\), \(p'(\xi)\ge1/2\).

Bernstein's inequality for algebraic polynomials on \([a,b]\) states
\[
|p'(\xi)|\le
\frac{\deg p}{\sqrt{(\xi-a)(b-\xi)}}\,\|p\|_\infty.
\tag{18}
\]
See the primary approximation-theory source [S3]. Here \(\delta<1/4\) and \(N\ge4\) imply \((\xi-a)(b-\xi)\ge N/8\). Combining with \(\|p\|_\infty\le1/\sqrt n\) proves (16). \(\square\)

### Proposition 8: a global Fourier representation has a stronger degree bound

For every even \(N\ge4\), remove the endpoint mismatch by setting
\[
L=N-1,\qquad
\mu=\frac{C_N(b)}L,\qquad
H_N(t)=C_N(t)-\mu(t-a).
\tag{19}
\]
Then \(H_N(a)=H_N(b)=0\). If a real trigonometric polynomial
\[
T(t)=\sum_{|j|\le M}c_j e^{2\pi ij(t-a)/L}
\]
approximates \(H_N\) uniformly within \(\epsilon_N\), then
\[
\boxed{M\ge\frac{(N-1)\sqrt n}{4\pi}.}
\tag{20}
\]

**Proof.** Both \(C_N(t)\) and \(\mu(t-a)\) lie between zero and \(C_N(b)\), so \(\|H_N\|_\infty\le C_N(b)\) and \(\|T\|_\infty\le1/\sqrt n\). Furthermore,
\[
\mu\le\frac{\sqrt\pi}{2\sqrt\beta}
<\frac1{2N\sqrt n}\le\frac18.
\]
On the same interval \([2-\delta,2+\delta]\), \(H_N'=K_N-\mu>9/10-1/8\). Allowing the approximation error again leaves a difference of at least \(\delta\), hence \(T'(\xi)\ge1/2\) somewhere in that interval. The trigonometric Bernstein inequality [S3] gives
\[
\|T'\|_\infty\le\frac{2\pi M}{L}\|T\|_\infty,
\]
which proves (20). \(\square\)

These are bounds for **uniform continuous global polynomial/Fourier representations**, even if their coefficients or the trend slope were supplied freely. They do not cover rational approximations, localized or hierarchical bases, direct evaluation at the integer query points, or decision-only evaluation. The even-input family is arithmetically easy; that is an especially clear reminder that a costly representation is not a hardness theorem about factoring.

## 6. Quantitative analyticity and the oscillatory double series

Uniform analytic-complexity theorems charge more than pointwise evaluation and requested accuracy. Kawamura, Müller, Rösnick, and Ziegler explicitly include a quantitative neighborhood width and a bound on the analytic extension; the reciprocal width is encoded in unary, while the magnitude bound is encoded in binary [S4]. Their theorems do not say that every short analytic expression has polynomial integration cost in the bit lengths of its constants.

There is a simple exact tradeoff already in one factor of our kernel. For
\[
g_\beta(z)=e^{-\beta\sin^2(\pi z)},
\]
\[
|g_\beta(iy)|=\exp\!\big(\beta\sinh^2(\pi y)\big).
\tag{21}
\]
If this factor is bounded by \(A\) on a strip of half-width \(\rho\), then
\[
\boxed{\log A\ge\beta\sinh^2(\pi\rho)\ge\beta\pi^2\rho^2.}
\tag{22}
\]
At \(\beta=4N^2n\), one cannot choose both \(\rho^{-1}\) and \(\log A\) polynomially bounded in \(n\). If \(\log A\) is polynomial, the reciprocal strip width is exponential; if the reciprocal strip width is polynomial, the logarithmic magnitude bound is exponential. This is a parameter obstruction for that analytic representation, not a lower bound on every integration method.

The modified-Bessel expansion used in the existing report follows from DLMF §10.35 [S5]:
\[
K_N(t)=e^{-\beta}
\sum_{m,\ell\in\mathbb Z}
I_m(\beta/2)I_\ell(\beta/2)
e^{2\pi i(mt+\ell N/t)}.
\tag{23}
\]
It converges absolutely and uniformly on each finite positive real interval. The earlier audit already proves that direct uniform Fourier reconstruction of one narrow factor needs \(\Omega(\sqrt\beta)\) modes, and literal tensor-product reconstruction is correspondingly large.

Integration might use cancellation that function reconstruction misses. The phase in a mode integral has derivative
\[
\phi'_{m,\ell}(t)=2\pi(m-\ell N/t^2).
\tag{24}
\]
When \(m\ell>0\), its positive stationary point is
\[
t_*=\sqrt{\ell N/m},
\tag{25}
\]
if that point lies in the integration interval. A bound obtained by dividing by \(\phi'\) therefore cannot be applied uniformly over all relevant modes. For example, every positive diagonal pair \(m=\ell\) has its stationary point at \(\sqrt N\). A proposed compressed evaluator must handle such stationary contributions, mode tails, cancellation, and roundoff together. Neither the double-series identity nor a nonstationary-phase estimate alone supplies that proof.

## 7. What would constitute an advance

The identities above give several precise targets. They also separate tasks that should not be conflated:

| Target | Proven useful implication | Cost still needing a proof |
|---|---|---|
| Evaluate \(\mathcal L_B(z)\) for \(|z|\le1/2\) | A compressed evaluation of a huge finite sum | Already polynomial in requested precision, but distant coefficient extraction is not included |
| Decide whether \([z^N]\mathcal L_B\) is zero | Least divisor by binary search | Uniform coefficient/threshold extraction with polynomial setup, precision, and work |
| Approximate \(S_N(B)\) within \(1/8\) | Exact prefix count by rounding | Compress the reciprocal-phase sum over \(k\), not merely each summand |
| Approximate the published \(J_N(B)\) to its prescribed gap | Exact prefix predicate | Avoid global dense polynomial/Fourier representation and certify the remaining work |
| Use a symbolic or arithmetic-circuit representation | May avoid degree-as-storage cost | Prove construction, evaluation, extraction, and certification costs, including large indices |

One promising distinction is to seek the Boolean coefficient predicate directly. The full count, an entire cumulative curve, and a complete spectral expansion may be stronger outputs than binary search requires. A successful proposal must still give a uniform finite algorithm and a polynomial total bit-cost proof. None has been established here.

## Primary references and audit provenance

[S1] NIST Digital Library of Mathematical Functions, §27.7, especially Eq. 27.7.2, Lambert series and divisor coefficients.  
https://dlmf.nist.gov/27.7

[S2] L. N. Trefethen and J. A. C. Weideman, *The Exponentially Convergent Trapezoidal Rule*, SIAM Review 56(3), 385–458, 2014. Section 12, especially Theorem 12.1 and Eq. (12.6), gives contour coefficient extraction and its aliasing formula. Author-hosted paper:  
https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf

[S3] T. Erdélyi, *Lax-Type Inequalities for Polynomials on Subarcs of the Unit Circle*, author-hosted paper. Its introduction states the algebraic and trigonometric Bernstein inequalities. These inequalities are the only imported facts used in Propositions 7–8.  
https://people.tamu.edu/~terdelyi/papers-online/LAJUNE24.pdf

[S4] A. Kawamura, N. Th. Müller, C. Rösnick, and M. Ziegler, *Parameterized Uniform Complexity in Numerics: from Smooth to Analytic, from NP-hard to Polytime*, arXiv:1211.4974. See Definition 3.4 and Theorem 3.7 for analytic representations and their parameter dependence.  
https://arxiv.org/abs/1211.4974  
https://arxiv.org/html/1211.4974v1

[S5] NIST Digital Library of Mathematical Functions, §10.35, especially Eq. 10.35.2, the modified-Bessel generating expansion.  
https://dlmf.nist.gov/10.35

The existing report and integration audit were read before this note. Propositions 1–8 and the explicit parameter calculations above are derived here, rather than quoted as new literature results. The earlier \([2,3]\) energy-degree argument and the existing direct Fourier mode count are only recalled to distinguish the new conclusions. No external numerical-complexity claim is used as a universal lower bound for the selector family.
