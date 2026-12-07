# Global certificates and exact selector reductions

**Dom the Developer — bounded follow-up audit, December 6, 2026**

These are paper-level proofs and conditional computational reductions. No polynomial-time factoring algorithm is assumed, no new Lean verification is claimed, and no factor-recovery experiment was performed.

## 1. Boolean prefixes and complete factorization

For integers \(N\ge2\), \(1\le B\le N\), and \(n=\operatorname{bitlength}(N)\), define
\[
P_N(B)=[\exists d\in\mathbb Z:\ 2\le d\le B,\ d\mid N].
\]
The total input length is O(n). Define \(d_*(N)\) as the least divisor at least two.

**Proposition.** Boolean prefix evaluation and complete prime factorization are polynomial-time Turing equivalent.

**Proof.** The predicate is monotone, false at B = 1, true at B = N, and first true at \(d_*(N)\). Integer bisection uses at most n predicate calls. Its midpoint updates use O(n²) total schoolbook bit work. The first divisor is prime: a composite first divisor would have a smaller prime factor dividing N.

After recovering \(d_*\), divide N by it and repeat until the quotient is one. There are at most \(\lfloor\log_2N\rfloor\) removals, including multiplicities. Thus complete factorization requires O(n²) predicate calls and O(n³) additional schoolbook bit operations. If each predicate call with modulus bit length at most n costs \(T(n)\), using a nondecreasing upper bound,
\[
T_{\rm least}=O(nT(n)+n^2),\qquad
T_{\rm factor}=O(n^2T(n)+n^3).
\]
These bounds include primes and prime powers: a prime returns itself, while a prime power repeatedly returns its prime base.

Conversely, a complete factorization supplies the least prime factor, and \(P_N(B)\) is just its comparison with B. This direction needs one factorization call and polynomial overhead. No assumption about an integral implementation enters either reduction. \(\square\)

The input 1 has an empty factorization; negative inputs reduce to their sign and absolute value. Zero is outside this finite-factorization specification.

## 2. Short certificates do not supply a construction algorithm

**Positive certificate.** Supply an integer d. Check \(2\le d\le B\) and \(N\bmod d=0\). The witness has O(n) bits and the schoolbook verifier costs O(n²). The witness need not itself be prime.

**Negative certificate.** Supply a complete list of prime factors, including multiplicities, with product N, and require every listed prime to exceed B. Check the product and each primality claim. There are at most n entries, each of at most n bits, so the certificate and verification have polynomial size and cost. Products exceeding N can be rejected immediately, preventing unnecessary operand growth.

Deterministic polynomial-time primality testing is available by the primary Agrawal–Kayal–Saxena result [1]. If all prime factors exceed B, no divisor in [2,B] can exist: any such divisor would contain a prime factor no greater than itself. Conversely, a negative instance has no prime factor at most B, so its actual complete factorization is an accepted certificate.

Therefore the prefix language is in NP ∩ coNP; invalid encodings or out-of-domain parameters can be handled by deterministic preliminary checks. This membership does not establish a polynomial-time decision algorithm. The negative certificate above is sufficient, not a claim that every negative certificate must disclose the full factorization.

For the published objective \(F_N(t)=t+N^3E_N(t)\), a supplied complete factorization also certifies
\[
d_*-\frac1{16N^3}\le \min_{2\le t\le N}F_N(t)\le d_*.
\]
One can verify the factorization and then invoke the proved global bound. This demonstrates a succinct global-value certificate; producing that certificate from N alone remains a separate task.

In particular, approximating this minimum within 1/4 and least-divisor computation reduce to each other: round a sufficiently accurate minimum value to obtain \(d_*\); given \(d_*\), return \(d_*\) itself as the approximation. Repeated extraction supplies the full-factorization Turing reduction.

## 3. Factorial gcd and the distinction from full prefix counts

Define \(G_N(B)=\gcd(N,B!)\). Then
\[
G_N(B)>1\iff P_N(B)=1.
\]
At the first crossing \(B=d_*\), the exact gcd is \(d_*\), even if N is a prime power: \(d_*\) occurs exactly once in \(d_*!\), and no smaller prime divides N.

Given \(N=\prod_i p_i^{e_i}\), compute
\[
G_N(B)=\prod_i p_i^{\,\min(e_i,\ \sum_{j\ge1}\lfloor B/p_i^j\rfloor)}.
\]
The valuation identity counts multiples of \(p_i,p_i^2,\ldots\) in the factorial. Each inner sum has at most n nonzero terms; all required integers can be kept to O(n) bits. Thus known factorization gives exact factorial-gcd evaluation with polynomial overhead. Together with bisection, the exact factorial-gcd function is also polynomial-time Turing equivalent to full factorization. Materializing B! is unnecessary in this reverse reduction.

By contrast, the full count
\[
D_N(B)=\#\{d:2\le d\le B,\ d\mid N\}
\]
contains more information than its Boolean threshold. Exact counting, or approximation with error below 1/2, immediately supplies the predicate. Given the prime factorization, full counting becomes counting exponent vectors satisfying
\[
0\le f_i\le e_i,\qquad 2\le\prod_i p_i^{f_i}\le B.
\]
This note provides no polynomial-time algorithm for that counting task. Enumerating every divisor is not a polynomial-time proof. Neither a reverse reduction for the full count nor a hardness classification is asserted. The same caution applies to evaluating the entire smooth integral instead of deciding its separated threshold.

## 4. A quantitative factor-sum promise

Suppose \(N=pq\) with \(p\ge q\ge2\), and let \(S=p+q\). Assume a procedure supplies rational endpoints L,U, of polynomial description length, with
\[
S\in[L,U],\qquad U-L\le W(n).
\]
If W is polynomial, the supplied interval permits polynomial-work factor recovery.

**Proof.** Intersect the interval with \([2,N+1]\), which contains every valid factor sum. Enumerate its at most \(W(n)+2\) integer candidates s. For each, test whether
\[
\Delta=s^2-4N
\]
is a nonnegative square \(D^2\), whether s and D have matching parity, and whether \((s-D)/2\ge2\). Any accepted candidate gives
\[
p=(s+D)/2,\qquad q=(s-D)/2,\qquad pq=N.
\]
The promised true sum is accepted. For a semiprime, the unordered nontrivial pair is unique, including prime squares. Exact square testing by O(n) bisection steps with schoolbook squared comparisons costs O(n³) per candidate, so the recovery costs \(O((W(n)+2)n^3)\), apart from polynomial endpoint handling. \(\square\)

The cost of constructing the interval must be added. Without its guaranteed inclusion and width, an estimate is not a factoring algorithm. For unrestricted composites, the argument returns a factor pair; a full recursive algorithm needs the promise for subsequent inputs too.

The factor-root parabola \(Q_S(t)=t^2-St+N\) has
\[
Q_S'(0)=-S,\qquad t_{\rm vertex}=S/2,\qquad
\int_0^1Q_S(t)\,dt=N+\tfrac13-\tfrac S2.
\]
A polynomial-width certified interval for these measurements transfers to one for S by the displayed linear maps. An approximation to S with error below 1/2, or to the integral with error below 1/4, even determines the integer sum directly. These are conditional sufficient measurements: constructing \(Q_S\) already requires its unknown coefficient S. Differentiating the available polynomial \(t^2-N\) instead produces \(2t\) and does not supply S.

## 5. Audit of the kernel-parameter note

**Pass, with no correction required.** For every odd N ≥ 7, the stated interval around \(t_0=2N/(N-1)\) lies inside the B = 2 integration domain and satisfies \(E_N(t)<10\pi^2/N^2\). Integration yields the necessary
\[
\beta\ge \frac{N^2}{10\pi^2}(5\ln N+\ln2)
\]
when the same no-divisor bound \(J_{N,\beta}(2)\le N^{-7}\) is retained.

The necessary linear-penalty inequality is correct whenever its numerator is positive. Its asymptotic prime and balanced-factor consequences require fixed accuracy eta, as stated. The sufficient choice \(\lambda=N^2U\), given \(d_*\le U\le N\), preserves both completed-square bounds and quarter-accuracy decoding. For known composite inputs, \(U=\lceil\sqrt N\rceil\) gives the stated \(\Theta(N^{5/2})\) sufficient penalty. These are parameter constraints and improvements, not runtime bounds for every evaluator.

## 6. Requested spectral spot check

Propositions 5, 6, and 7 of spectral-compression.md pass:

- The positive alias uses \(m_*=N-Q\lfloor(N-2)/Q\rfloor\), so \(2\le m_*\le Q+1\le B\), and its lower-index contribution exceeds one.
- The finite Fejér count error is at most \(B^3/(4B^4)=1/(4B)\); adding the stated numerical error still leaves a strict rounding and Boolean-decision gap.
- The cumulative polynomial proof correctly obtains a derivative of at least 1/2 near the divisor 2. The interior Bernstein inequality, \((\xi-a)(b-\xi)\ge N/8\), and the global norm bound give \(\deg p\ge\sqrt{Nn}/(4\sqrt2)\).

**One domain clarification was identified and applied in Proposition 8:** it now explicitly states **even N ≥ 4**, as in Proposition 7. Its proof uses the zero at 2 and the bound \(\mu\le1/8\). Under that intended domain, its derivative gap and trigonometric Bernstein inequality correctly give \(M\ge(N-1)\sqrt n/(4\pi)\). The manuscript agent also repeated the assumption in the Fourier part of the TeX proposition. No constant or substantive proof correction is needed. These remain limitations of the specified uniform representations, not factoring hardness claims.

## Primary reference

[1] M. Agrawal, N. Kayal, and N. Saxena, *PRIMES is in P*. Author-hosted primary paper: https://www.cse.iitk.ac.in/users/manindra/algebra/primality_v6.pdf
