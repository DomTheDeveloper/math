# Locating the Sawtooth: Universal N-Only Selectors

**Dom the Developer**  
**Expanded research companion, December 6, 2026**

## Outcome

We now have three explicit mathematical constructions that locate a divisor from any integer \(N\ge2\): a smooth global minimum, a finite prefix integral, and a continuous triangular divisor map. The smooth minimum needs only absolute accuracy \(1/4\); the prefix integral has a proved decision gap and supports binary search. The integral construction has also been implemented with certified enclosures on fixed small inputs.

**A general fast classical evaluator remains unproved.** A short formula, a small output tolerance, and logarithmically many oracle calls do not establish polynomial time in the number of input bits. The results below provide exact targets for an efficient evaluator, rather than a claim that fast general factoring has been solved.

The original [Locating the Sawtooth paper](https://domthedeveloper.com/math/problems/rsa/papers/locating-sawtooth/) is already published. Its 39 compiled Lean proofs concern the earlier construction. The new analytic results in this companion have paper-level proofs and independent mathematical review; they have not been added to that Lean formalization. No claim of novelty over all prior mathematical literature is made.

## 1. The universal output and the original coordinate

Let \(n=\lfloor\log_2N\rfloor+1\), and define

\[
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
\]

This is the least prime divisor for a composite input and equals N for a prime input. Repeated division gives complete prime factorization. The original prime-row sawtooth represents products of two distinct primes, so other integers have no exact vertex in that original map. They can still have a valid output in this universal divisor construction.

For \(N=pq\) with distinct primes \(p>q\),

\[
q=d_*(N),\qquad p=N/d_*(N),\qquad
\boxed{u_L=-2N/d_*(N).}
\]

Thus the original rotated left guide follows directly. Original coordinates involving prime ranks and neighboring primes require those additional computations and their costs. For N=1 return an empty factorization; negative inputs reduce to their sign and absolute value; zero is outside this finite-prime-factorization specification.

## 2. The strongest compact formula

Define

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad
M_N=\min_{2\le t\le N}\{t+N^3E_N(t)\}.
\]

The proved bound is

\[
\boxed{d_*(N)-\frac1{16N^3}\le M_N\le d_*(N).}
\]

Therefore

\[
\boxed{d_*(N)=\lfloor M_N+1/2\rfloor.}
\]

Even a certified approximation \(\widehat M_N\) with error at most \(1/4\) rounds to the exact divisor. Conversely, d* itself approximates M to better than \(1/4\). Approximating this particular global-minimum value and finding the least divisor thus reduce directly to each other. Appendix A proves the sharper minimizer-location bound as well.

The word **global** matters. For every odd N, t=2 is a strict constrained local minimum of this objective, with value \(N^3+2\), while t=N has value N. A local optimization result is insufficient. Output precision is modest; the unproved part is a fast global certificate.

## 3. A finite integral with a robust yes/no gap

Set \(\beta=4N^2n\) and

\[
J_N(B)=\int_{3/2}^{B+1/2}e^{-\beta E_N(t)}\,dt,
\qquad 1\le B\le N,\quad B\in\mathbb Z.
\]

Appendix B proves

\[
J_N(B)\le N^{-7}\quad\text{if no divisor lies in }[2,B],
\]
\[
J_N(B)\ge2N^{-7}\quad\text{if a divisor lies in }[2,B].
\]

Certified error \(1/(4N^7)\) and comparison with \(3/(2N^7)\) decide exactly whether \(d_*(N)\le B\). This predicate is false at 1 and true at N, including prime inputs. Binary search needs O(n) integral queries, and complete factorization needs at most O(n²) queries. The tolerance needs only O(n) fractional bits.

Those are **query and precision bounds**. The cost of each query must still be counted. Approximating the full integral may be a stronger task than just deciding its threshold; a reverse reduction from known factorization to full integral evaluation is not asserted.

The previous mean of all divisor peaks does not work universally. For N=16 its limiting value on [2,4] is 3.4892064140..., which rounds to the nondivisor 3. The exact counterexample and its endpoint weights are in Appendix B.

## 4. A literal N-only tooth map and its shaded area

For an integer k≥2, define

\[
\delta_N(k)=\left\lfloor\frac Nk\right\rfloor-
\left\lfloor\frac{N-1}{k}\right\rfloor=[k\mid N].
\]

Let \(\rho(s)=1-|2s-1|\) on [0,1]. On \(2\le x<N+1\), set

\[
W_N(x)=\delta_N(\lfloor x\rfloor)\rho(x-\lfloor x\rfloor),
\]

and set W(N+1)=0. A unit-height triangle exists on [k,k+1] exactly when k divides N. The function is continuous because every cell is zero at both ends. Its first peak and its counterclockwise rotation are

\[
(x,y)=(d_*+1/2,1),\qquad (u,v)=(-1,d_*+1/2).
\]

The rotation moves the informative coordinate to the vertical axis. It does not itself select the first peak.

For an integer prefix endpoint B,

\[
A_N(B)=\int_2^{B+1}W_N(x)\,dx
=\frac12\sum_{k=2}^{B}\delta_N(k).
\]

An absolute error at most 1/8, compared with threshold 1/4, decides whether a divisor has appeared. This includes primes and prime powers when the full domain extends through N+1.

![The universal divisor map and prefix area](figures/universal-divisor-map.png)

This is a **new divisor map**, with a different domain and enumeration from the original prime-row sawtooth. Its pointwise rational evaluation is efficient. Explicitly integrating all possible cells still requires O(B) candidate tests. A polynomial-time area evaluator would factor integers, but a reverse polynomial-time reduction for the full prefix divisor count is not established here. Only its Boolean threshold has the immediate equivalence to least-divisor search.

## 5. Implemented results, including the failures

An ordinary SciPy 1.17.0 adaptive-quadrature audit gave wrong decisions on 5 of 11 fixed queries: (N,B)=(45,3), (91,7), (97,97), (115,5), and (128,2). These calls missed narrow peaks and returned zero with zero estimated error. SciPy describes the reported error as an estimate, not an interval certificate [R1].

The second implementation used python-flint 0.9.0 and Arb interval integration [R2]. Only N, B, and the explicit N-dependent parameters entered the numerical search. Factor data were used afterward to validate the small examples, never to place quadrature nodes or decide a query. The callback rejects balls containing zero, the only singular location; elsewhere the kernel is holomorphic. A decision is accepted only if a finite enclosure lies wholly on one side of the threshold and its imaginary part contains zero.

All 11 fixed queries were correctly certified. Actual integral binary search also recovered d* for **all 63 inputs N=2,...,64**, requiring 280,770 callbacks and about 1.06 seconds total in this environment.

| N | Bits | d* | Integral queries | Callbacks | Seconds | Original u_L |
|---:|---:|---:|---:|---:|---:|---:|
| 91 | 7 | 7 | 6 | 11,169 | 0.041 | -26 |
| 323 | 9 | 17 | 8 | 52,086 | 0.201 | -38 |
| 1147 | 11 | 31 | 10 | 222,601 | 0.864 | -74 |
| 3599 | 12 | 59 | 12 | 856,845 | 3.337 | -122 |
| 4087 | 12 | 61 | 12 | 957,135 | 3.823 | -134 |

The original 3599 attempt exhausted a 50,000-callback per-query budget and correctly refused to decide from its wide enclosure. One bounded retry with a 250,000-callback budget per query succeeded. The table gives the successful run; both receipts are preserved. Including the first inconclusive attempt, that example cost 906,848 callbacks and about 3.53 seconds. Timing is environment-specific. A fresh separate N=4087 run recovered q=61 and p=67 using 12 certified decisions and 957,135 callbacks in 3.822864918 seconds including post-search validation. Its original receipt and a replay script are retained. No 2048-bit recovery was performed. These five observations do not establish a scaling law.

![Measured evaluation cost](figures/certified-evaluation-cost.png)

A separate decoder-only check over N=2,...,512 used an explicitly enumerated divisibility oracle. Those 511 checks are not integral evaluations. The numerical scripts cap their helper inputs at 4096 and run only the fixed small experiments described here.

## 6. A useful geometric improvement to evaluation

The change of variable

\[
z=t-N/t,\qquad t(z)=\frac{z+\sqrt{z^2+4N}}2
\]

turns the energy into

\[
\boxed{\widetilde E_N(z)=1-\cos(\pi z)\cos(\pi\sqrt{z^2+4N}).}
\]

At every divisor zero, its transformed curvature lies between \(\pi^2\) and \(2\pi^2\), independently of factor imbalance. The Jacobian still changes peak mass, but the local width is now comparable across divisors.

Appendix C derives a sufficient certified scheme using O(N n^(3/2)) elementary-function samples, each with polynomial bit cost. It retains only intervals [a−1/N,a+1/N] around candidate integers, bounds their omitted tails, and integrates their images in z. Their total transformed length is below 10/3. A complex-strip bound controls a high-order quadrature rule.

This is a paper-level, fully costed **upper bound**, not a benchmark of an implemented algorithm. Appendix E sharpens the literal prescribed-node sample count to Theta(N n^(3/2)): the retained interval around 2 alone has transformed length above 1/2. A specified elementary Clenshaw-Curtis realization has conservative bit cost O(N n^(11/2)), contained in O(N n^6), with interval work reused across prefixes. Independently recomputing every query adds a factor O(n). It improves the first midpoint bound substantially but still costs N times a polynomial in n, and is worse than elementary trial division. No lower bound for all possible integrators is claimed. A direct uniform polynomial approximation of sin²(πN/t) on [2,3] needs Ω(N) degree because of its alternating extrema; that limitation likewise applies to one representation, not all algorithms.

For any acceleration, charge construction, setup, online work, verification, index storage, and peak memory. The present experiment uses no factor index. Peak integration memory was not measured. A precomputed N-dependent prefix table must charge its O(Nn)-bit storage and its construction; lookup time alone is not the first-answer runtime.

## 7. Parabolas, derivatives, negative and imaginary inputs

For N=pq, put S=p+q and g=p−q. The factor-root parabola is

\[
Q_S(t)=t^2-St+N,
\]

with vertex (S/2,N−S²/4), derivative Q'_S(0)=−S, and bounded area g³/6. A certified N-only estimate of S with error below 1/2 would suffice. So would a certified interval containing S with width polynomial in n: test its integer sums for a square discriminant and the right parity. The parabola t²−N instead has roots ±√N.

Negative real inputs only mirror the energy: E_N(−t)=E_N(t). For y real and nonzero,

\[
E_N(iy)=-\sinh^2(\pi y)-\sinh^2(\pi N/y)<0.
\]

Thus there are no purely imaginary zeros. For general complex inputs, cancellation creates actual spurious zeros. Put z=x+i√(N−x²), with 0≤x≤1/4. Then N/z is the conjugate of z, and E_N(z)=1−cos(2πx)cosh(2π√(N−x²)). This real expression is negative at x=0 and equals 1 at x=1/4, so it vanishes at a nonreal point in between. That zero is not a divisor witness. Appendix D gives the full argument.

The alternative |sin(πz)|²+|sin(πN/z)|² restores nonnegativity, but its zeros are still the real integer divisors and the function is nonholomorphic.

Rotating xy=N into sum and difference coordinates gives S²−D²=4N, with the integrality and parity conditions intact. Logarithms make the equation linear, but admissible coordinates become log of the positive integers. The value of a transformation depends on a faster certified selection procedure, not just a simpler-looking equation.

## 8. Arithmetic, spectra, graphs, and actual fast families

The exact arithmetic predicate [gcd(N,B!)>1] is [d*(N)≤B] for 1≤B≤N. At the first crossing the gcd is d* itself. A sequential modular factorial costs B−1 multiplications. Product-tree methods provide real improvements, but their construction and arithmetic must be charged. Exact factorial-gcd evaluation is polynomial-time Turing equivalent to complete factorization: the reverse direction uses the prime valuations of B!.

Nontrivial modular idempotents or suitable nontrivial square roots of unity can reveal factors by gcd; finding them is the selection problem. Prime powers need separate treatment for idempotents. A two-by-two matrix with eigenvalues p,q requires trace p+q in addition to determinant N. An explicitly listed candidate graph may have exponentially many vertices in n, and a compact adjacency description does not itself supply a fast spectral solver.

Some input families are already tractable in polynomial time in n: prime powers; inputs whose prime factors are bounded by a fixed polynomial in n; and odd semiprimes with |p−q|≤N^(1/4)n^c for fixed c, via Fermat search. These promises do not cover every composite. Shor supplies an established polynomial-time factorization result in the quantum computation model [R3]; merely inserting complex numbers in a classical formula does not provide that computation model.

Harvey and Hittmeir's December 1, 2026 article improves the general large-order-element subroutine and explicitly describes polynomial-time classical factorization as unknown [R4]. Gao, Feng, Hu, and Pan improve a deterministic bound for balanced semiprimes while retaining a factor N^(1/5) [R5]. These are relevant improvements, not an existing all-input polynomial-time classical solution.

## Paths forward

1. **Decide the prefix threshold directly.** Recovering whether J_N(B) crosses its threshold may require less work than accurately computing the entire integral.
2. **Certify the global minimum within 1/4.** This exact target has a proved recovery rule. A local optimum or a small derivative is insufficient.
3. **Compress candidate intervals.** An improvement must certify emptiness or isolate a divisor while bounding the total work and representation size by a polynomial in n.
4. **Produce a short N-only factor-sum interval.** A uniform polynomial-width guarantee is already sufficient; an estimate without a proved error bound is not.
5. **Test total bit costs.** Count preprocessing, arithmetic, precision, verification, and memory. Preserve failed or inconclusive cases alongside successful ones.

The selector formulas and decoding proofs are complete. A uniform classical polynomial-time algorithm for one of these sufficient evaluation tasks remains the central open step.

## References for this synthesis

[R1] SciPy, quad documentation. The online manual is current; the experiment used 1.17.0. https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html

[R2] python-flint 0.9.0, acb documentation and analytic callback contract. https://python-flint.readthedocs.io/en/latest/acb.html

[R3] P. W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer. https://arxiv.org/abs/quant-ph/9508027

[R4] D. Harvey and M. Hittmeir, Deterministic methods for finding elements of large multiplicative order, December 1, 2026. https://link.springer.com/article/10.1007/s40993-026-00824-0

[R5] Y. Gao, Y. Feng, H. Hu, Y. Pan, On Factoring and Power Divisor Problems via Rank-3 Lattices and the Second Vector. https://arxiv.org/abs/2512.19076

## Proof appendices

The appendices retain the independently reviewed derivations, including conservative earlier bounds for comparison. Their new analytic claims are not Lean formalizations. The integral experiment used Arb's adaptive integrator, not the explicit high-order construction of Appendix C.



## Appendix A: Audit: universal selection by a smooth global minimum


**Dom the Developer — December 6, 2026**

**Verdict: the proposed construction is correct.** Completing the square
strengthens its value bound from \(1/(2N)\) to \(1/(16N^3)\).
This is a fixed-accuracy global-optimization characterization of the least
divisor. Its global-optimization running time remains unproved.

### Theorem

For an integer \(N\ge2\), let
\[
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
\]
Define, using only \(N\),
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),
\qquad
F_N(t)=t+N^3E_N(t),\qquad 2\le t\le N,
\]
and
\[
M_N=\min_{2\le t\le N}F_N(t).
\]
The function is continuous on a nonempty compact interval, so the minimum
exists. Then
\[
\boxed{d_*(N)-\frac1{16N^3}\le M_N\le d_*(N).}
\]
Every global minimizer \(t_*\) also satisfies
\[
\boxed{d_*(N)-\frac1{4N^3}\le t_*\le d_*(N).}
\]
In particular,
\[
d_*(N)=\left\lfloor M_N+\frac12\right\rfloor.
\]

### Proof

Write \(d=d_*(N)\) and let \(t_*\) attain the minimum. Since both \(d\)
and \(N/d\) are integers, \(E_N(d)=0\). Therefore
\[
F_N(t_*)=M_N\le F_N(d)=d\le N,
\]
and, as \(t_*\ge2\),
\[
E_N(t_*)\le\frac{N-t_*}{N^3}<\frac1{N^2}.
\]

Choose nearest integers \(a\) to \(t_*\) and \(b\) to \(N/t_*\), and set
\[
r=|t_*-a|,\qquad s=|N/t_*-b|.
\]
Here \(a\in\{2,\ldots,N\}\), \(r,s\le1/2\), and \(N/t_*\le N/2\).
If \(ab\ne N\), then
\[
1\le|N-ab|
\le\frac{N}{t_*}r+as
\le N(r+s).
\]
Thus \(r^2+s^2\ge1/(2N^2)\). Because
\(\sin(\pi u)\ge2u\) on \(0\le u\le1/2\), periodicity gives
\[
E_N(t_*)\ge4(r^2+s^2)\ge2/N^2,
\]
contradicting the preceding upper bound. Hence \(ab=N\), so \(a\) is a
divisor and \(a\ge d\).

Put \(\delta=t_*-a\). The first sine term alone supplies
\(E_N(t_*)\ge4\delta^2\). Therefore
\[
\begin{aligned}
M_N
&\ge a+\delta+4N^3\delta^2\\
&=a-\frac1{16N^3}
 +4N^3\left(\delta+\frac1{8N^3}\right)^2\\
&\ge d-\frac1{16N^3}.
\end{aligned}
\]
This proves the value bound.

If \(a>d\), integrality implies \(a\ge d+1\), so the same inequality would
give \(M_N\ge d+1-1/(16N^3)>d\), a contradiction. Thus \(a=d\).
Combining \(M_N\le d\) with the first line above gives
\[
\delta+4N^3\delta^2\le0,
\]
which is equivalent to \(-1/(4N^3)\le\delta\le0\). This proves the
minimizer-location bound.

The argument includes \(N=2\). In that case the interval is a singleton and
\(M_2=F_2(2)=2\).

### Fixed absolute accuracy is sufficient

Suppose a certified approximation satisfies
\[
|\widehat M_N-M_N|\le\frac14.
\]
Then
\[
|\widehat M_N-d_*(N)|
\le\frac14+\frac1{16N^3}
\le\frac{33}{128}<\frac12.
\]
Thus nearest-integer rounding of \(\widehat M_N\) returns the least divisor
for every \(N\ge2\).

Conversely, knowing \(d_*(N)\) immediately provides a better-than-\(1/4\)
approximation to \(M_N\): simply return \(d_*(N)\). Therefore, for this
explicit function family, computing the least divisor and approximating the
global minimum value to absolute error \(1/4\) reduce to each other with
elementary arithmetic and rounding. Repeated removal of the least divisor
gives full prime factorization in at most O(log N) such calls.

This is an equivalence of the computational tasks. It does not establish a
fast algorithm for the global-minimum task.

### Local minimization does not certify the global answer

The derivative is
\[
F_N'(t)=1+\pi N^3\left[
\sin(2\pi t)-\frac{N}{t^2}\sin(2\pi N/t)
\right].
\]
At every integer divisor \(d\), the sine terms vanish, so \(F_N'(d)=1\).
An interior divisor is therefore not itself a stationary point of the tilted
objective; the global minimum can lie slightly to its left, as the theorem
quantifies.

There is a particularly simple false local solution. For every odd \(N\ge3\),
\[
F_N(2)=N^3+2,\qquad F_N'(2)=1.
\]
Continuity of the derivative makes \(t=2\) a strict constrained local minimum:
the function initially increases to its right. Nevertheless,
\[
F_N(N)=N<N^3+2,
\]
so this local minimum is not global. Consequently a local descent method,
or a report of a stationary or boundary minimum, cannot replace the required
global certificate.

### Scope

The objective works for primes, prime powers, and arbitrary composites.
For a prime, the least divisor is \(N\); for a composite, it is a prime
proper divisor. Its coefficients and domain use only \(N\), and its formula
has a short description.

The unresolved obligation is to obtain the certified global minimum value
within \(1/4\) in time polynomial in the bit length of \(N\). Nonconvexity
and the displayed false local minimum explain why an ordinary local solver
does not establish that obligation; they are not a proof that every possible
global method must be slow.

This is a paper-level audit. No Lean source, published artifact, or existing
theorem count was modified.



## Appendix B: A universal finite-integral divisor selector


**Dom the Developer — December 6, 2026**

**Result.** The original mean integral does not extend directly to all integers:
several divisors can contribute incompatible peaks, and primes have no peak in
the original interval. A padded prefix integral fixes both issues. For every
integer \(N\ge2\), explicit finite parameters and O(log N) absolute-accuracy
bits suffice to decide whether a divisor lies below a supplied threshold.
Binary search then selects the smallest divisor, including \(N\) itself for a
prime input. The unresolved speed issue is certified integral evaluation.

### 1. Specify what “all N” means

The prime-pair sawtooth A339116 represents products of two **distinct** primes.
Primes, prime squares, and integers with three or more prime factors have
no vertex in that map. A universal extension must change
the output specification.

The selector audited here returns
\[
d_*(N)=\min\{d\in\mathbb Z:2\le d\le N,\ d\mid N\}.
\]
This exists for every \(N\ge2\). It is prime: if it were composite, one of its
proper factors would be a smaller divisor of \(N\). For prime \(N\),
\(d_*(N)=N\). For composite \(N\), it is a proper divisor, and repeated division
by \(d_*\) produces the complete prime factorization.

The value \(N=1\) has an empty prime factorization; negative inputs contribute
their sign and reduce to \(|N|\). Zero has no finite prime factorization of this
kind. These are separate domain cases, not failures of the \(N\ge2\) theorem.
For a general composite, \(N/d_*(N)\) may itself be composite, so the first
returned pair is not necessarily a vertex of the original prime-pair map.

### 2. Why a mean of all divisor peaks fails

Let
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t).
\]
For \(N>4\), the zeros on \([2,\sqrt N]\) are exactly
\[
D_N=\{d\in\mathbb Z:2\le d\le\sqrt N,\ d\mid N\}.
\]
At such a zero,
\[
E_N(t)=\pi^2\left(1+(N/d^2)^2\right)(t-d)^2+O((t-d)^3).
\]
Local Gaussian integration therefore gives
\[
\lim_{\beta\to\infty}
\frac{\int_2^{\sqrt N}t e^{-\beta E_N(t)}\,dt}
{\int_2^{\sqrt N}e^{-\beta E_N(t)}\,dt}
=\frac{\sum_{d\in D_N}d\,w_d}{\sum_{d\in D_N}w_d},
\]
where
\[
w_d=\frac{\kappa_d}{\sqrt{1+(N/d^2)^2}},\qquad
\kappa_d=
\begin{cases}
1/2,&d=2\text{ or }d=\sqrt N,\\
1,&\text{otherwise}.
\end{cases}
\]
The common local factor \(1/\sqrt{\pi\beta}\) cancels. The half-weights are
necessary because an endpoint contributes only one half of its Gaussian
neighborhood. Away from the finitely many zeros, compactness supplies a positive
energy minimum, and that remaining contribution is exponentially small. This
justifies the displayed limit.

#### Exact composite counterexample: N=16

The two zeros are 2 and 4, both endpoints. Their weights are
\[
w_2=\frac1{2\sqrt{17}},\qquad w_4=\frac1{2\sqrt2}.
\]
The limiting mean is
\[
\mu_{16}=\frac{2\sqrt2+4\sqrt{17}}{\sqrt2+\sqrt{17}}
=3.4892064140\ldots.
\]
It satisfies \(3<\mu_{16}<7/2\): the upper inequality is equivalent to
\(\sqrt{17}<3\sqrt2\), or \(17<18\). Thus its nearest integer is **3**,
which does not divide 16. Convergence shows that the same incorrect rounding
occurs at every sufficiently large finite \(\beta\).

A 60-digit floating-point integration at
\(\beta=16^2\ln16\) gave \(Q=3.4849911684025742\ldots\), also rounding to 3.
This numerical check is illustrative, not an interval-certified proof; the
exact limiting inequality already establishes the failure.

Among nondegenerate composite inputs below 16, only 12 has two distinct zeros.
Its limiting mean rounds to the divisor 3; the others have a single zero.
Thus 16 is the smallest composite counterexample to this limiting-rounding
rule. Primes give an even more basic domain obstruction: for example, for
\(N=5\), every mean in \([2,\sqrt5]\) rounds to 2, which is not a divisor.
At \(N=4\), the original integration interval has zero length.

### 3. A prefix integral with an exact existence gap

Fix an integer \(N\ge2\), and let
\[
n=\lfloor\log_2N\rfloor+1,\qquad \beta=4N^2n.
\]
Both \(n\) and \(\beta\) are exact integers computable from \(N\).
For integer \(1\le k\le N\), define
\[
J_N(k)=\int_{3/2}^{k+1/2}\exp(-\beta E_N(t))\,dt.
\]
In particular, \(J_N(1)=0\). The half-unit padding places every integer
divisor \(2\le d\le k\) strictly inside the integration interval, eliminating
endpoint half-weight issues.

**Existence-gap theorem.**
\[
\boxed{
\begin{array}{ll}
\text{No divisor }2\le d\le k:&J_N(k)\le N^{-7},\\[2mm]
\text{Some divisor }2\le d\le k:&J_N(k)\ge2N^{-7}.
\end{array}
}
\]

#### No-divisor case

The case \(k=1\) is immediate. For \(k\ge2\), every point
\(t\in[3/2,k+1/2]\) has a nearest integer \(a\) in \(\{2,\ldots,k\}\).
At a boundary tie, choose the integer in that set. Choose any nearest integer
\(b\) to \(N/t\), and put
\[
r=|t-a|,\qquad s=|N/t-b|,\qquad r,s\le1/2.
\]
If no divisor lies in \([2,k]\), then \(ab\ne N\). Since \(a\le N\) and
\(N/t\le2N/3\le N\),
\[
1\le |N-ab|
\le \frac Nt r+as
\le N(r+s).
\]
Therefore \(r^2+s^2\ge1/(2N^2)\). The elementary inequality
\(\sin(\pi u)\ge2u\) for \(0\le u\le1/2\) yields
\[
E_N(t)\ge4(r^2+s^2)\ge2/N^2.
\]
The interval length is \(k-1\le N\). Since \(n\ge\ln N\),
\[
J_N(k)\le N e^{-2\beta/N^2}
=N e^{-8n}\le N^{-7}.
\]

#### Divisor-present case

Suppose \(d\mid N\) with \(2\le d\le k\), and set \(\eta=N^{-4}\).
The whole interval \([d-\eta,d+\eta]\) lies inside
\([3/2,k+1/2]\), since \(\eta\le1/16\).
Writing \(m=N/d\in\mathbb Z\), for every point of this neighborhood,
\[
|t-d|\le\eta,\qquad
|N/t-m|=\frac{N|d-t|}{td}\le N\eta/3.
\]
Here \(t\ge3/2\) and \(d\ge2\). Hence
\[
E_N(t)\le\pi^2(1+N^2/9)\eta^2\le4N^2\eta^2.
\]
The last inequality holds for all \(N\ge2\), since
\[
\pi^2\left(\frac1{N^2}+\frac19\right)
<10\left(\frac14+\frac19\right)=\frac{65}{18}<4.
\]
Using \(n\le N\),
\[
\beta E_N(t)\le\frac{16n}{N^4}
\le\frac{16}{N^3}\le2<3\ln N.
\]
The final strict inequality follows from \(N\ge2\) and
\(\ln2>2/3\). Thus the integrand is at least \(N^{-3}\) throughout a
neighborhood of length \(2N^{-4}\), proving
\[
J_N(k)\ge2N^{-7}.
\]

### 4. Certified comparison and universal selection

Suppose an approximation satisfies
\[
|\widehat J_N(k)-J_N(k)|\le\epsilon_N,
\qquad \epsilon_N=\frac1{4N^7}.
\]
Compare it with the rational threshold
\[
\theta_N=\frac3{2N^7}.
\]
In the no-divisor case,
\[
\widehat J_N(k)\le\frac5{4N^7}<\theta_N.
\]
In the divisor-present case,
\[
\widehat J_N(k)\ge\frac7{4N^7}>\theta_N.
\]
There is therefore a strict, certified decision gap:
\[
\boxed{
\widehat J_N(k)>\theta_N
\quad\Longleftrightarrow\quad
\exists d\in\{2,\ldots,k\}:d\mid N.
}
\]

This predicate is monotone in \(k\). It is false at 1 and true at \(N\).
Binary search on these integer thresholds returns \(d_*(N)\) with at most
O(log N) calls to the integral evaluator.

The tolerance requires at most \(7n+2\) fractional binary bits. The integer
parameter \(\beta\) has O(n) bits. Removing the returned prime factor and
repeating yields the full prime factorization with O(n²) integral queries:
there are at most \(n\) removals and at most O(n) threshold calls per removal.
These are query and precision bounds, not bounds on integral-evaluation time.

### 5. A terminating certified baseline, and its cost

One can make the evaluator finite and explicit without obtaining a fast
algorithm. Set \(f(t)=e^{-\beta E_N(t)}\). On the padded domain,
\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t),
\]
so
\[
|f'(t)|\le\beta\pi(1+4N/9)\le16N^3n=:L.
\]
The last inequality uses \(N\ge2\), \(1+4N/9\le N\), and \(\pi<4\).

On an interval of length \(\ell\le N\), the composite midpoint rule with
\(M\) equal subintervals has error at most
\[
\frac{L\ell^2}{4M}\le\frac{4N^5n}{M}.
\]
Taking
\[
M\ge32N^{12}n
\]
makes the discretization error at most \(1/(8N^7)\).
If every function value is evaluated with certified absolute error at most
\(1/(8N^8)\), the total additional integration error is at most
\(1/(8N^7)\). The combined error is then at most the required
\(\epsilon_N=1/(4N^7)\). Sum the rational function-value enclosures exactly,
or include arithmetic-rounding error in the same budget.

This baseline takes O(N¹² log N) function samples per query, before charging
the function evaluations themselves. It is exponential in the input bit length
and is far from a competitive factoring method. The estimate is a sufficient
bound for one simple quadrature rule, **not a lower bound** on every possible
integrator.

### 6. Why a tilt is less convenient here

Tilting by \(e^{-\lambda t}\) can favor the least divisor instead of averaging
all peaks. But for a prime input the only divisor in \([2,N]\) is \(N\), and
the desired mass then includes the potentially tiny factor \(e^{-\lambda N}\).
A direct absolute-error analysis can demand many more precision bits.
The prefix-existence construction avoids this normalization problem: every
positive query has an inverse-polynomial-in-N mass lower bound, and every
negative query has a separated upper bound.

### Paths forward

1. **Universal correctness is established for the prefix selector.** It covers
   primes, prime powers, and products with any number of prime factors; the
   original prime-pair map retains its narrower domain.
2. **Fast evaluation is the precise missing theorem.** A certified evaluator
   for these prefix integrals, at the stated tolerance and in time polynomial
   in \(n=\operatorname{bitlength}(N)\), would give polynomial-time prime
   factorization through the proved threshold reduction.
3. **Evaluate proposals against the finite baseline.** Report construction,
   function evaluation, quadrature work, requested precision, verification,
   and storage. A short integral expression or O(log N)-bit tolerance does not
   by itself supply a fast integral-evaluation algorithm.

All analytic arguments in this note are paper-level proofs. The published Lean
source and its theorem count are unchanged.



## Appendix C: Certified evaluation cost of the all-N integral selector


### Main findings

The finite prefix integral is a correct universal selector, but its short formula does not supply a fast evaluator. This audit gives a substantial, rigorous improvement over the first midpoint bound:

\[
\boxed{\text{At most }O\!\left(N\,n^{3/2}\right)
\text{ elementary-function samples suffice,}\quad
n=\lfloor\log_2N\rfloor+1.}
\]

This bound uses a change of variable, an explicit bound for discarded tails, and composite Gaussian quadrature. It requires only polynomially many precision bits per sample. It is nevertheless exponential in the input bit length: \(N=2^{\Theta(n)}\). It does not establish a competitive factoring algorithm, and none of the arguments below gives a lower bound for every possible evaluator.

The useful new coordinate is

\[
z=t-\frac Nt,\qquad
t(z)=\frac{z+\sqrt{z^2+4N}}2.
\]

It equalizes the curvature at every divisor peak, and the transformed energy has the compact, genuinely N-only expression

\[
\boxed{\widetilde E_N(z)
=1-\cos(\pi z)\cos\!\left(\pi\sqrt{z^2+4N}\right).}
\]

No faster closed-form integral evaluation follows from this identity or from the Fourier–Bessel expansion examined below. The outstanding issue remains the total certified integration work, rather than the number of bits needed to state the answer.

### 1. The finite target and what is being costed

For integer \(N\ge2\), define

\[
\beta=4N^2n,\qquad
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad
w(t)=e^{-\beta E_N(t)}
\]

and

\[
J_N(k)=\int_{3/2}^{k+1/2}w(t)\,dt,\qquad 1\le k\le N.
\]

The companion all-N selector audit proves

\[
\begin{array}{ll}
\text{no divisor in }\{2,\ldots,k\}:&J_N(k)\le N^{-7},\\
\text{some divisor in }\{2,\ldots,k\}:&J_N(k)\ge2N^{-7}.
\end{array}
\]

An absolute error of at most \(\epsilon_N=1/(4N^7)\) therefore permits a strict comparison with \(3/(2N^7)\). Binary search returns the least prime divisor, returning \(N\) for a prime input. Its \(O(n)\) oracle-query count is separate from the cost of an oracle call.

These claims concern the padded prefix integral. The previous weighted mean over \([2,\sqrt N]\) is not an all-N selector: several divisors can produce an average that is not a divisor, and primes have no zero on that interval.

### 2. A better elementary midpoint bound

Put

\[
K(t)=\pi\sqrt{1+(N/t^2)^2}.
\]

On \(t\ge3/2\), \(K(t)\le3N\), and Cauchy–Schwarz gives

\[
|E_N'(t)|\le2K(t)\sqrt{E_N(t)}.
\]

Maximizing \(x^{1/2}e^{-\beta x}\) yields

\[
|w'(t)|\le K(t)\sqrt{2\beta/e}\le6N^2\sqrt n.
\]

This already improves the initial Lipschitz estimate. A second derivative gives a more useful improvement. Writing the phases as \(\phi_1=\pi t\) and \(\phi_2=\pi N/t\),

\[
|E_N''|\le2K^2+|\phi_2''|
\le18N^2+\frac{16\pi N}{27}\le19N^2.
\]

Since \(xe^{-x}\le1/e\),

\[
\begin{aligned}
|w''|
&\le(\beta^2 E_N'^2+\beta|E_N''|)e^{-\beta E_N}\\
&\le(36/e+19)\beta N^2
<160N^4n.
\end{aligned}
\]

The composite midpoint rule on an interval of length \(L\le N\), with \(m\) equal panels, consequently has error

\[
|\operatorname{error}|
\le\frac{L^3\|w''\|_\infty}{24m^2}
\le\frac{20N^7n}{3m^2}.
\]

Taking \(m\ge8N^7\sqrt n\) makes the quadrature error at most \(1/(8N^7)\). Certified function values with absolute error at most \(1/(8N^8)\) contribute at most another \(1/(8N^7)\). Exact fixed-point accumulation, or a separately budgeted rounding enclosure, then gives the required total error.

Thus a fully finite midpoint baseline costs \(O(N^7\sqrt n)\) samples, an improvement over \(O(N^{11}\sqrt n)\) from the sharper first derivative and \(O(N^{12}n)\) from the original crude bound. These are sufficient counts for specified rules, not necessary counts.

### 3. A balanced coordinate and a uniform analytic bound

The substitution \(z=t-N/t\) is increasing, with

\[
J(z):=\frac{dt}{dz}
=\frac12\left(1+\frac z{\sqrt{z^2+4N}}\right)
=\frac{t(z)^2}{t(z)^2+N}.
\]

Also \(N/t=t-z\). The identity
\(\sin^2 A+\sin^2 B=1-\cos(A+B)\cos(A-B)\)
gives the displayed formula for \(\widetilde E_N\). The transformed integrand is

\[
G(z)=J(z)e^{-\beta\widetilde E_N(z)}.
\]

At a divisor \(d\), put \(z_d=d-N/d\) and \(j=d^2/(d^2+N)\). The original energy has curvature

\[
E_N''(d)=2\pi^2[1+(N/d^2)^2].
\]

The transformed energy instead satisfies

\[
\widetilde E_N''(z_d)=2\pi^2[j^2+(1-j)^2],
\qquad
\boxed{\pi^2\le\widetilde E_N''(z_d)\le2\pi^2.}
\]

Every divisor peak therefore has the same order of local width, \(\beta^{-1/2}\), in the z coordinate. The Jacobian changes its mass but does not change this curvature conclusion.

Here is a global complex bound, which avoids relying on local Gaussian approximations. For \(z=x+iy\), \(|y|\le1\), choose the square-root branch positive on the real axis. Its branch points are \(\pm2i\sqrt N\). Moreover,

\[
\left|\frac z{\sqrt{z^2+4N}}\right|^2
\le\frac{x^2+y^2}{x^2+4N-y^2}\le1.
\]

Consequently \(|J(z)|\le1\) and \(|J(z)-1|\le1\). Integrating vertically from the real axis gives

\[
|\Im t(z)|\le|y|,\qquad |\Im(t(z)-z)|\le|y|.
\]

For complex \(a+ib\), \(\Re\sin^2(a+ib)\ge-\sinh^2 b\). Set

\[
\rho=\frac1{4\pi\sqrt\beta}=\frac1{8\pi N\sqrt n}.
\]

Using \(\sinh u\le2u\) for \(0\le u\le1\), throughout \(|\Im z|\le\rho\),

\[
\Re\widetilde E_N(z)\ge-8\pi^2\rho^2=-\frac1{2\beta},
\qquad
\boxed{|G(z)|\le e^{1/2}<2.}
\]

This bound holds for all real parts of z, not just near known divisors.

### 4. Discarding tails reduces the sample count by a factor N

A uniform application of the preceding strip bound to the full transformed interval, whose length is less than \(2N\), would give \(O(N^2n^{3/2})\) samples. We can do better without knowing any factors.

Let \(r=1/N\), and retain only

\[
U_k=\bigcup_{a=2}^{k}[a-r,a+r].
\]

All these intervals lie inside the padded prefix. Outside \(U_k\), the distance to the nearest integer is at least \(1/N\). Therefore

\[
E_N(t)\ge\sin^2(\pi t)\ge4/N^2,
\qquad w(t)\le e^{-16n}.
\]

The omitted integral is nonnegative and at most

\[
N e^{-16n}<\frac1{16N^7}.
\]

For example, the inequality follows from \(n\ge\ln N\), \(n\ge2\), and
\(N^8e^{-16n}\le e^{-8n}<1/16\).

The transformed length of the interval centered at integer a is exactly

\[
\ell_a=z(a+r)-z(a-r)
=\frac2N+\frac2{a^2-N^{-2}}.
\]

Summing, and using the telescoping series

\[
\sum_{a=2}^{\infty}\frac1{a^2-1/4}
=\sum_{a=2}^{\infty}
\left(\frac1{a-1/2}-\frac1{a+1/2}\right)=\frac23,
\]

gives a bound independent of N:

\[
\boxed{\sum_{a=2}^{k}\ell_a
<2+\frac43=\frac{10}{3}.}
\]

Thus the total retained length in the balanced coordinate is bounded even though the original prefix can have length nearly N.

#### Explicit high-order rule

Let \(s=\lceil\sqrt n\rceil\), choose the rational maximum panel width

\[
h_0=\frac1{32Ns}<\rho,
\]

and subdivide each transformed retained interval into
\(\lceil\ell_a/h_0\rceil\) equal panels. Their total number P satisfies

\[
P<\frac{10}{3h_0}+N<108Ns.
\]

All interval endpoints and panel widths are rational and computable from N.

On a panel centered at c, the bound \(|G|\le M=2\) on the complex circle of radius \(\rho\) gives, by Cauchy's coefficient bound, a Taylor polynomial of degree \(2q-1\) with error at most

\[
2M\,4^{-q}
\]

throughout the real panel, because its half-width is at most \(\rho/2\).

A q-node Gauss–Legendre rule is exact through degree \(2q-1\), has positive weights, and its weights sum to the panel length. These standard properties are recorded in [1]. Applying the integral and the rule to the Taylor remainder shows that the panel error is at most \(4M h\,4^{-q}\). Summing over all retained panels gives

\[
|\operatorname{quadrature\ error}|
<32\,4^{-q}.
\]

The explicit choice \(q=4n+4\) makes this at most \(1/(16N^7)\). Allocate an additional \(1/(8N^7)\) to certified node, weight, function-value, and accumulation errors. Together with the discarded-tail bound,

\[
|\widehat J_N(k)-J_N(k)|
<\frac1{16N^7}+\frac1{16N^7}+\frac1{8N^7}
=\epsilon_N.
\]

The promised sufficient sample count is therefore

\[
\boxed{Pq<108N\lceil\sqrt n\rceil(4n+4)
=O(Nn^{3/2}).}
\]

This theorem describes a guaranteed quadrature scheme. It is not a claim that the project has implemented or benchmarked this exact scheme.

### 5. Precision, preprocessing, and the first answer

The retained transformed length is less than four. Thus, for exact quadrature nodes and weights, per-sample absolute error \(1/(64N^7)\) contributes less than \(1/(16N^7)\) to the integral. Node and weight generation and summation receive the remaining rounding budget.

The elementary-function arguments and rational endpoints have O(n) integer bits, and the required absolute tolerances have O(n) fractional bits. Extra guard bits for the total number of terms are also O(n). In real arithmetic, evaluate t stably for negative z using

\[
t(z)=\frac{2N}{\sqrt{z^2+4N}-z},
\qquad J(z)=\frac{t(z)^2}{t(z)^2+N}.
\]

This avoids cancellation in the direct expressions. Large negative exponential arguments can be bounded by a certified negligible enclosure rather than expanded at unnecessary relative precision.

For an explicit numerical-error allocation, Cauchy's derivative bound gives
\(|G'(z)|\le2/\rho\) on the real axis. Let T be the total number of samples.
Choose each real sample position to error at most \(\rho/(256N^7)\),
each function value to absolute error at most \(1/(128N^7)\), and each
global affine-scaled weight to absolute error at most \(1/(64TN^7)\).
Allocate at most \(1/(32N^7)\) to all arithmetic accumulation. Since exact
weights are positive with sum below four and approximate function values
have magnitude below two, the four contributions are each at most
\(1/(32N^7)\). Their sum is at most \(1/(8N^7)\).
All these tolerances use O(n) fractional bits because
\(\rho^{-1}=O(N\sqrt n)\) and \(\log T=O(n)\).

Certified quadrature coefficients must be charged, not treated as free exact reals. An elementary alternative is to use a positive Clenshaw–Curtis rule with \(2q\) nodes, exact through degree \(2q-1\), in each panel. Its nodes and weights are explicit finite cosine sums [1]. The same Taylor argument applies, changing only the sample-count constant. This gives a direct polynomial-bit-cost construction of the rule. Standard multiple-precision elementary-function evaluation, with argument reduction and certified error control, costs polynomial time in the working bit precision; Brent's primary paper supplies a substantially sharper classical result on bounded argument ranges [2].

Consequently this construction yields an \(N\,\mathrm{poly}(n)\) bit-operation upper bound. No particular optimal polynomial exponent is claimed. The exponential factor is the amount of integration work, not an exponential demand for precision at each point.

For repeated prefix queries at the same N, compute each retained integer-centered interval once and store its cumulative sum. Every integer prefix is then a table lookup; the uniform omitted-tail bound remains valid. A full table uses \(O(Nn)\) bits at the required precision. Streaming is possible if only a sequential search is wanted. The numerical panel construction depends on N, so this preprocessing cannot be declared a one-time cost shared by arbitrary future inputs.

For that table, allocate the numerical budget globally across all retained
panels. Each prefix then inherits a no-larger sum of absolute panel errors;
the budget is not spent anew independently on every stored cell.

| Cost component | This explicit scheme |
|---|---|
| Define energy and finite parameters | Polynomial in n |
| Certified work for one prefix, worst case | \(O(Nn^{3/2})\) function samples, each with polynomial bit cost |
| Build all prefixes for one N | The same asymptotic sample bound |
| Binary search after building the table | O(n) table comparisons |
| Stored prefix index | \(O(Nn)\) bits |
| Verify a returned candidate | One exact divisibility check, polynomial in n |
| First answer including construction | \(N\,\mathrm{poly}(n)\) with this scheme |

Ordinary trial division only needs \(O(\sqrt N)\) candidate divisibility tests. The integral scheme's improved bound is therefore still not competitive with that elementary baseline.

### 6. Conditioning explains why ordinary adaptive sampling can fail

At a zero d, the original-coordinate Taylor expansion is

\[
E_N(t)=\pi^2[1+(N/d^2)^2](t-d)^2+O((t-d)^3).
\]

Its local Gaussian width is of order

\[
\frac1{\sqrt\beta\sqrt{1+(N/d^2)^2}}.
\]

For a fixed small divisor this is \(O(N^{-2}n^{-1/2})\); for a divisor near \(\sqrt N\), it is \(O(N^{-1}n^{-1/2})\). A quadrature routine whose probes all miss such a peak can report a tiny estimated error without a mathematical enclosure. The bounded, certified integration experiments in the project are separate empirical evidence; an exhausted work budget with a wide enclosure is a correct refusal to certify, not a false result.

The \(N^{-2}\) scale for small nonzero energies is also real. For odd \(N\ge5\), put

\[
t_0=\frac{2N}{N-1}=2+\frac2{N-1}.
\]

Then \(N/t_0=(N-1)/2\) is an integer, but \(t_0\) is not an integer divisor, and

\[
E_N(t_0)=\sin^2\!\left(\frac{2\pi}{N-1}\right)
\le\frac{4\pi^2}{(N-1)^2}.
\]

This is a low-energy nondivisor point, rather than an assertion that \(t_0\) is itself a stationary point. It shows why a global energy-gap argument naturally encounters an \(N^{-2}\) scale. It does not establish a lower bound on beta for every selector, or on the runtime of every integrator.

### 7. Fourier–Bessel expansion: a valid identity, no fast evaluator yet

The Jacobi–Anger identity [3] gives

\[
w(t)=e^{-\beta}
e^{(\beta/2)\cos(2\pi t)}
e^{(\beta/2)\cos(2\pi N/t)}.
\]

Expanding each factor produces an absolutely convergent double series of kernels

\[
\int e^{2\pi i(mt+\ell N/t)}\,dt.
\]

Absolute convergence follows from the nonnegative modified-Bessel coefficients and \(\sum_{m\in\mathbb Z}I_m(z)=e^z\) for \(z>0\). This permits termwise integration on the finite interval. It supplies neither a short truncation nor a small total evaluation cost.

There is a concrete limitation for direct uniform Fourier reconstruction. Write

\[
F_z(\theta)=e^{-z}e^{z\cos\theta}
=\sum_{m\in\mathbb Z}a_m e^{im\theta}.
\]

Its coefficients satisfy \(0\le a_m\le a_0\), while

\[
a_0
=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-z(1-\cos\theta)}\,d\theta
\le\frac{\sqrt\pi}{2\sqrt{2z}}.
\]

The inequality uses \(1-\cos\theta\ge2\theta^2/\pi^2\) on this interval. Since \(F_z(0)=1\), truncation to \(|m|\le M\) cannot have uniform error at most \(1/4\) unless

\[
(2M+1)a_0\ge3/4,
\qquad M=\Omega(\sqrt z).
\]

Here \(z=\beta/2\), so each direct reconstruction needs \(\Omega(\sqrt\beta)\) modes. A literal tensor-product reconstruction of both factors has \(\Omega(\beta)\) coefficient pairs. This is a lower bound for that particular truncation strategy. It does not rule out cancellation-aware integration, compressed evaluation, other bases, adaptive certified methods, or a future fast arithmetic identity.

### Algebraic and bounded checks

The transformation preserves the toy divisor zeros exactly:

| N | d | \(z_d=d-N/d\) | \(\sqrt{z_d^2+4N}\) | \(\widetilde E_N''(z_d)/\pi^2\) |
|---|---:|---:|---:|---:|
| 91 | 7 | -6 | 20 | \(109/100\) |
| 115 | 5 | -18 | 28 | \(277/196\) |
| 97 | 97 | 96 | 98 | \(4705/2401\) |

All transformed energies are zero because the two cosine factors have matching parity. Exact rational calculations checked the retained-length and panel-count inequalities for every \(2\le N\le1000\), and the quadrature-order inequality was checked for the displayed cases and the edge cases \(N=2,4\). These checks support the implementation of the constants; the preceding derivations prove the unbounded statements.

### Paths forward

The strongest completed analytic result here is a certified \(N\,\mathrm{poly}(n)\) evaluator, with explicit finite parameters and an explicit quadrature-error budget. The balanced coordinate and support pruning are concrete improvements that can be implemented and compared with the bounded certified experiments.

A polynomial-in-n certified evaluator for these same prefix integrals would, through the already-proved threshold reduction, give polynomial-time integer factorization. Proving such an evaluator requires a new bound on total work. A closed expression, a small number of precision bits, successful toy cases, or an uncertified adaptive error estimate does not provide that bound.

All new analytic results in this audit are paper-level derivations; they do not change the published Lean theorem count or formalization scope.

### Primary references

[1] NIST Digital Library of Mathematical Functions, §3.5(iv)–(v), interpolatory and Gaussian quadrature. Equations 3.5.16, 3.5.19, and 3.5.20_1 give the positive Clenshaw–Curtis weights and Gaussian exactness facts used above. https://dlmf.nist.gov/3.5

[2] R. P. Brent, “Fast multiple-precision evaluation of elementary functions,” Journal of the ACM 23 (1976), 242–251. Author-hosted primary paper and abstract: https://maths-people.anu.edu.au/~brent/pub/pub034.html

[3] NIST Digital Library of Mathematical Functions, §10.35, especially equations 10.35.2 and 10.35.5, the modified-Bessel Jacobi–Anger expansion and coefficient sum. https://dlmf.nist.gov/10.35



## Appendix D: Negative, imaginary, and geometric extensions: an audit


**Dom the Developer — December 6, 2026**

Assume \(N\) is an integer at least 2. Write
\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t),\qquad t\ne0.
\]
The following are exact identities and domain checks. They establish no
novelty or impossibility claim, and they do not provide a faster certified
selector.

### 1. Negative arguments duplicate the real divisor structure

Oddness of sine gives
\[
\boxed{E_N(-t)=E_N(t).}
\]
The real zeros are the positive and negative nonzero integer divisors of \(N\).
Reflection therefore adds a signed copy of the same divisor locations.

The sign also matters for the tilted objective
\[
F_N(t)=t+N^3E_N(t).
\]
If its domain is extended to \([-N,-2]\), then
\[
F_N(t)\ge t\ge-N,\qquad F_N(-N)=-N.
\]
Thus the negative branch has the already-known global minimum \(-N\).
Using \(|t|\) instead of \(t\) restores symmetry, but then the two signs of the
least divisor produce the same selected value.

### 2. Pure imaginary arguments do not create divisor zeros

For real \(y\ne0\), \(\sin(iu)=i\sinh u\) gives
\[
\boxed{
E_N(iy)=-\sinh^2(\pi y)-\sinh^2(\pi N/y)<0.
}
\]
Consequently there are no zeros on the imaginary axis. The real-domain
nonnegativity used in the integral and optimization proofs no longer holds.
In particular, \(e^{-\beta E_N(iy)}\) grows rather than suppressing large
negative energy.

### 3. The holomorphic extension actually has spurious nonreal zeros

The analytic expression
\[
E_N(z)=\sin^2(\pi z)+\sin^2(\pi N/z)
\]
is holomorphic on \(\mathbb C\setminus\{0\}\). Over \(\mathbb C\), two squares
can cancel without either being zero. This occurs for this particular
expression, not merely as an abstract possibility.

Take
\[
z=x+i\sqrt{N-x^2},\qquad 0\le x\le1/4.
\]
Then \(|z|^2=N\), hence \(N/z=\overline z\), and
\[
E_N(z)
=1-\cos(2\pi x)\cosh\!\left(2\pi\sqrt{N-x^2}\right).
\]
At \(x=0\) this is negative; at \(x=1/4\) it equals 1. Continuity therefore
supplies a zero with \(0<x<1/4\) and positive imaginary part. Neither
\(\sin(\pi z)\) nor \(\sin(\pi N/z)\) vanishes there.

Thus every \(N\ge2\) has a nonreal cancellation zero in this arc, unrelated
to an integer divisor. A general complex zero-finding routine would need an
additional certificate to distinguish such zeros from factor witnesses.

### 4. Squared absolute values restore the correct zero set

Instead define
\[
G_N(z)=|\sin(\pi z)|^2+|\sin(\pi N/z)|^2.
\]
This is nonnegative and satisfies
\[
\boxed{
G_N(z)=0
\iff z\in\mathbb Z\setminus\{0\}\text{ and }N/z\in\mathbb Z.
}
\]
Indeed, for \(z=x+iy\),
\[
|\sin(\pi z)|^2=\sin^2(\pi x)+\sinh^2(\pi y).
\]
A zero of \(G_N\) first forces \(y=0\) and \(x\in\mathbb Z\); its second
summand then forces \(N/x\in\mathbb Z\). Conversely, any such real divisor
makes both summands vanish.

The price is that \(G_N\) is a real-valued, nonholomorphic function of two
real coordinates. Ordinary holomorphic-zero arguments cannot be transferred
to it unchanged. It changes the optimization landscape while retaining the
same real divisor witnesses; a fast global selection rule still requires
its own proof.

### 5. Logarithms and the 45-degree view preserve the integer restriction

For positive \(x,y\), the logarithmic coordinates \(u=\ln x\), \(v=\ln y\)
turn \(xy=N\) into the line
\[
u+v=\ln N.
\]
However, the admissible coordinates must still satisfy
\[
e^u,e^v\in\mathbb Z_{\ge2}.
\]
The integer grid has become the nonuniform set
\(\{(\ln a,\ln b):a,b\in\mathbb Z_{\ge2}\}\). Straightening the continuous
curve does not by itself select an admissible point.

An orthonormal clockwise 45-degree rotation uses
\[
u=(x+y)/\sqrt2,\qquad v=(y-x)/\sqrt2,
\qquad u^2-v^2=2N.
\]
After scaling, and reversing the sign of the second coordinate, the sum and difference coordinates
\[
S=x+y,\qquad D=x-y
\]
satisfy
\[
\boxed{S^2-D^2=4N,\qquad
x=(S+D)/2,\quad y=(S-D)/2.}
\]
For an ordered nontrivial factor pair, \(S,D\) must be integers of the same
parity, \(D\ge0\), and \(S-D\ge4\). The original distinct-prime map additionally
requires \(D>0\) and both reconstructed factors prime.

These transformations can be useful representations. What has not been
established is a certified polynomial-time method that uses them to choose
the required integer point or the least divisor. The fixed-accuracy global
optimization and prefix-integral reductions identify the remaining
computational task; signs, complex coordinates, or rotations alone do not
resolve its cost.

No Lean source, public artifact, or existing theorem count was modified.



## Appendix E: Calculus, certified recovery, and the cost of the prescribed mesh


**Dom the Developer**  
**Expanded edition, December 6, 2026**

This supplement extends the original universal-selector paper with explicit
derivatives, the fresh 12-bit computation, a matching sample-count bound for
the prescribed quadrature rule, and conservative bit-operation accounting.
The arguments are paper-level proofs. They are not new Lean theorems, and
the guaranteed quadrature construction is distinct from the adaptive Arb
program used in the recorded experiments.

### 1. Energy, slope, and curvature

For N>=2 and t>0, let

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t).
\]

The chain rule gives

\[
E_N'(t)=\pi\sin(2\pi t)-\frac{\pi N}{t^2}\sin(2\pi N/t),
\]

and

\[
E_N''(t)=2\pi^2\cos(2\pi t)
+\frac{2\pi N}{t^3}\sin(2\pi N/t)
+\frac{2\pi^2N^2}{t^4}\cos(2\pi N/t).
\]

At a positive integer divisor d, both sine phases are integer multiples of
pi, so

\[
E_N(d)=E_N'(d)=0,\qquad
E_N''(d)=2\pi^2(1+N^2/d^4)>0.
\]

Taylor's theorem consequently yields

\[
E_N(d+h)=\pi^2(1+N^2/d^4)h^2+O(h^3).
\]

The converse from a vanishing derivative is false. An exact example is
N=45 and t=5/2:

\[
E_{45}(5/2)=1,\quad E_{45}'(5/2)=0,\quad
E_{45}''(5/2)=2\pi^2(1296/25-1)>0.
\]

This point is a strict local minimum with positive energy, not a divisor.
For the selector objective F_N(t)=t+N^3 E_N(t), the derivatives are
F_N'=1+N^3 E_N' and F_N''=N^3 E_N''. For odd N, F_N'(2)=1 and
F_N(2)=N^3+2; t=2 is a strict constrained local minimum, while F_N(N)=N.
The global-minimum theorem therefore cannot be replaced by an arbitrary
stationary-point or local-optimization calculation.

![Energy, analytic derivatives, and local quadratic behavior](../../papers/universal-selectors/figures/energy-derivatives.png)

The figure is a resolved small-input illustration. Its zero and local
minimum markers are analytical landmarks, not data supplied to a factor
search.

### 2. Shaded area and the fundamental theorem of calculus

Set n=bitlength(N), beta=4N^2 n, and w_N(t)=exp(-beta E_N(t)). For a real
upper endpoint x>=3/2, define

\[
C_N(x)=\int_{3/2}^{x}w_N(t)\,dt.
\]

The integrand is continuous and positive, so

\[
C_N'(x)=w_N(x)>0,\qquad
C_N''(x)=-\beta E_N'(x)w_N(x).
\]

The discrete query in the paper is J_N(B)=C_N(B+1/2). Extending this
definition to real B gives J_N'(B)=w_N(B+1/2). The half-unit translation
must be retained when comparing a prefix-endpoint plot with an energy plot.
The actual smooth integral is strictly increasing; its apparently flat
sections are tiny positive slopes, unlike the exact flat pieces in the
separate triangular divisor-map area.

The calculus identity proves the slope of the area curve. It does not give
a fast evaluable antiderivative: computing C_N(x) with its certified error
remains part of the problem.

Near a divisor d, the local Gaussian width is

\[
\sigma_d=\frac1{\sqrt{\beta}\,\pi\sqrt{1+N^2/d^4}}.
\]

The local approximation is w_N(d+h) approximately exp(-(h/sigma_d)^2).
The integral figure uses an explicitly labeled local window and numerical
samples around the known small illustrative divisor d=3 of N=45. Its
shaded area and cumulative curve illustrate the derivative identity; they
are not interval certificates and are not used to time the selector.

![Resolved peak, shaded local area, and cumulative integral](../../papers/universal-selectors/figures/integral-local-peak.png)

### 3. Fresh measured computation: 4087

The retained receipt certified-4087-result.json records the actual call of
the bounded adaptive Arb helper on N=4087 with a per-query evaluation
budget of 250000. The selector received N and its numerical budget. After
the integral search terminated, exact divisibility checks validated its
answer.

| Quantity | Recorded result |
|---|---:|
| Input | 4087 |
| Input bits | 12 |
| Least divisor q | 61 |
| Complementary factor p | 67 |
| Exact product | 67*61=4087 |
| Integral decisions | 12 |
| Integrand callbacks | 957135 |
| Elapsed seconds, including post-search validation | 3.8228649180018692 |
| All returned radii below the sufficient tolerance | true |
| Python / python-flint | 3.12.16 / 0.9.0 |

The decisive queries were false at B=60 and true at B=61. Their returned
enclosures were, respectively,

\[
J_{4087}(60)\in[-3.38\,10^{-153},3.38\,10^{-153}],
\]

and an enclosure centered at
1.34139926417677098764311582457564042*10^-5 with displayed radius
2.48*10^-41. The true integral is nonnegative; a symmetric enclosing ball
may extend slightly below zero. The certified comparisons, not the
displayed rounded decimal strings, decide the predicate.

The program still caps inputs at N<=4096. No 2048-bit recovery was
performed, and no RSA-2048 runtime was measured. The replay script writes
a new receipt and preserves this original measurement.

![Actual certified binary-search trace for 4087](../../papers/universal-selectors/figures/selector-search-4087.png)

### 4. Matching sample complexity for the prescribed panels

For 2<=B<=N, retain the intervals [a-1/N,a+1/N], a=2,...,B, and use
z=t-N/t. Their transformed lengths are exactly

\[
\ell_a=\frac2N+\frac2{a^2-N^{-2}}.
\]

The existing proof bounds their total length by 10/3. Write

\[
s=\lceil\sqrt n\rceil,\quad h_0=\frac1{32Ns},\quad m=4n+4,
\quad P_B=\sum_{a=2}^B\left\lceil\frac{\ell_a}{h_0}\right\rceil.
\]

The upper bound is

\[
P_B<\frac{10}{3h_0}+N<108Ns.
\]

The interval at a=2 already satisfies ell_2>1/2, hence

\[
P_B\ge\ell_2/h_0>16Ns.
\]

If the m-node Gaussian rule evaluates every prescribed node, Q_B=mP_B.
Therefore

\[
\boxed{16Nsm<Q_B<108Nsm},\qquad
\boxed{Q_B=\Theta(Nn^{3/2})=\Theta(2^n n^{3/2})}.
\]

The cosine-based 2m-node Clenshaw-Curtis realization doubles the node-visit
constants and has the same asymptotic order. Reusing adjacent endpoint
values can change constants but not this order.

This is a lower bound for the prescribed partition and node-visiting
procedure. It is not a lower bound for adaptive Arb, other integral
evaluators, or all factoring algorithms. Additional certified pruning
would define a different algorithm.

### 5. Explicit conservative bit-operation realization

In this section, Q is the actual total number of node visits, including
the factor of two for the Clenshaw-Curtis realization.

The reviewed numerical budget requires sample-location error at most
rho/(256N^7), function-value error at most 1/(128N^7), global weight error
at most 1/(64 Q N^7), and a global accumulation error at most 1/(32N^7),
where rho=1/(8*pi*N*sqrt(n)). All tolerances require O(n) fractional bits
because log(Q)=O(n). Operand magnitudes have O(n) integer bits.

Multiplication by beta=4N^2n adds O(n) internal guard bits to energy
evaluation. Trigonometric argument reduction for arguments of magnitude
O(N) adds O(n) guard bits. Rounded dyadic accumulation adds O(log Q)=O(n)
bits. Thus a sufficiently large fixed multiple of n, with logarithmic
guards, suffices throughout.

An explicit elementary realization can be charged conservatively as
follows:

| Component | Construction | Bit cost |
|---|---|---:|
| Fixed-precision multiplication / division | Schoolbook arithmetic on O(n)-bit operands | O(n^2) |
| Sine / cosine / exponential | Certified range reduction and O(n)-term bounded-argument series | O(n^3) |
| Square root | O(n) dyadic bisection steps | O(n^3) |
| One Clenshaw-Curtis weight | O(n) cosine terms | O(n^4) |
| One complete node contribution | Including conservative regeneration of its weight | O(n^4) |

Machin's identity pi = 16 arctan(1/5) - 4 arctan(1/239) supplies
geometrically convergent alternating series. Thus O(n) terms and
schoolbook fixed-precision arithmetic generate a certified pi enclosure
in O(n^3) bit work. After trigonometric argument reduction the argument is bounded.
For exp(-u), u>=0, a certified sufficiently large u permits returning a
negligible enclosing interval. Otherwise u=O(n), and halving, a bounded
series, and repeated squaring need only polynomial work and O(n) total
precision. Stable rationalized coordinates avoid cancellation for z<0.
All sums use the allocated rounded dyadic error budget, not growing
exact-rational denominators.

Consequently the prescribed full-prefix construction admits

\[
T_{\rm build}=O(Nn^{3/2})O(n^4)
=O(Nn^{11/2})\subseteq O(Nn^6).
\]

Exact panel endpoints and individual rational panel positions have O(n)
bit descriptions. Generating them, writing O(Nn) prefix-table bits, and
even performing sequential scans for later bisection comparisons fit
inside the bound. Reference nodes and weights could instead be reused;
the estimate above deliberately charges their regeneration.

Thus the first answer with reused interval work has conservative bit cost
O(2^n n^6). Independently recomputing all O(n) bisection queries instead
gives O(Nn^(13/2)), contained in O(2^n n^7). These are theoretical
implementation bounds, not fitted exponents from the adaptive timings.
The general successful-runtime bound for the adaptive program remains
unproved.

### 6. The 2048-bit specialization is a count, not an execution

For n=2048, s=46 and m=8196. The literal Gaussian construction satisfies

\[
6{,}032{,}256N<Q_B<40{,}717{,}728N.
\]

Since 2^2047<=N<2^2048, these are approximately 9.75*10^622 to
1.32*10^624 node evaluations. The Clenshaw-Curtis node-visit counts double.
No seconds estimate follows without a realized implementation and a
computation-rate model. These are not hardness bounds for RSA generally.

The sufficient output accuracy 2^(-(7n+2)) becomes 2^-14338. Linear
precision growth does not remove the exponentially many prescribed nodes.

### 7. Comparison with established methods

Use L_N[alpha,c]=exp((c+o(1))(ln N)^alpha (ln ln N)^(1-alpha)).

| Method | Asymptotic statement | Scope |
|---|---|---|
| Prescribed selector mesh with reused interval work | O(2^n n^6) bit upper bound | Explicit conservative classical realization |
| Rigorous deterministic factorization | N^(1/5+o(1)) | Established general upper bound |
| Standard GNFS | L_N[1/3,(64/9)^(1/3)] | Heuristic general-purpose classical benchmark |
| Multiple number field sieve | L_N[1/3,1.9019...] | Improved heuristic asymptotic constant |
| Shor | Polynomial in n | Quantum computation model |

The November 2026 Fan Factories working paper studies improvements with
shared preprocessing or batches. An example uses preprocessing
L_N[1/3,1.9230...] and subsequent per-input work L_N[1/3,1.7929...]. The
first answer includes both costs. Neither such leading-order constants
nor the present sample formulas are measured RSA-2048 running times.

The prescribed selector does not beat the state of the art. Its exact
recovery formulation is useful, but a fast general classical evaluator
remains open. A certified prefix decision in O(n^c) time would give
least-divisor recovery in O(n^(c+1)+n^2) time; a certified global-minimum
value within 1/4 would require only one such value computation followed
by rounding. These are conditional reductions, not completed fast
evaluators.

### References

1. NIST DLMF, Quadrature, section3.5. https://dlmf.nist.gov/3.5
2. R.P.Brent, Fast multiple-precision evaluation of elementary functions.
   https://maths-people.anu.edu.au/~brent/pub/pub034.html
3. D.Harvey and M.Hittmeir, A log-log speedup for exponent one-fifth
   deterministic integer factorisation. https://arxiv.org/abs/2105.11105
4. D.Harvey and M.Hittmeir, Deterministic methods for finding elements of
   large multiplicative order, December1,2026.
   https://link.springer.com/article/10.1007/s40993-026-00824-0
5. K.Dvijotham et al., Fan Factories: Multiple Number Fields in
   Factorization Factories and Batch NFS, working paper, November5,2026.
   https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf
6. P.W.Shor, Polynomial-Time Algorithms for Prime Factorization and
   Discrete Logarithms on a Quantum Computer.
   https://arxiv.org/abs/quant-ph/9508027
