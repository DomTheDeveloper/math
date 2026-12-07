"""Assemble the reviewed research companion and its full proof appendices."""
from pathlib import Path

RSA_ROOT = Path(__file__).resolve().parents[2]
ROOT = RSA_ROOT/'artifacts'/'universal-selectors'
INTRO=r'''# Locating the Sawtooth: Universal N-Only Selectors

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
'''

parts=[INTRO]
for letter,name in [('A','global-minimum-audit.md'),('B','all-n-selector-audit.md'),('C','integration-cost-audit.md'),('D','complex-geometry-audit.md'),('E','calculus-and-cost.md')]:
    lines=(ROOT/name).read_text().splitlines()
    title=lines[0].lstrip('# ')
    rest='\n'.join('#'+line if line.startswith('#') else line for line in lines[1:])
    parts.append(f'\n\n## Appendix {letter}: {title}\n\n{rest}\n')
(RSA_ROOT/'papers'/'universal-selectors'/'REPORT.md').write_text('\n'.join(parts))
print('Wrote REPORT.md:',len('\n'.join(parts).split()),'words')
