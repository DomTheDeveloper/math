# General N-only coordinates: alternatives and cost audit

Research date: December 6, 2026 (America/Los_Angeles). Research notes for “Locating the Sawtooth”; no new general factorization algorithm is claimed.

## 1. Outcome, model, and domain

The alternatives below give exact N-only encodings, polynomial-time solutions for complete special families, and precise thresholds at which approximate data would suffice. They do not establish a uniform classical algorithm polynomial in the input length \(n=\lceil\log_2(N+1)\rceil\) for every composite. This is not an impossibility claim.

There is an established affirmative answer in the quantum model: Shor gives randomized factorization algorithms polynomial in input length [S10]. That would recover the selected rotated coordinate \(-2p\) for a distinct-prime semiprime. Merely using complex numbers in a classical formula does not supply quantum computation.

The published A339116 construction contains products of **two distinct primes** \(N=pq\), \(p>q\). Primes, squares \(p^2\), and general composites with three prime factors do not have selected exact samples in that map. “All N” needs a tagged answer outside the promise, or a newly defined divisor map. Section 5 explicitly supplies the latter.

For the existing coordinate \(\lambda(N)=-2p\), computing \(\lambda\) and factoring are polynomial-time equivalent on the promised semiprimes. This equivalence does not automatically cover every original coordinate: the unrotated addresses involve exact prime ranks and neighboring primes, whose computation also has to be costed.

## 2. Current primary literature, including work after 2021

All bounds below concern bit operations. A bound polynomial in the numerical value N is not polynomial in n.

| Primary source | Scope and stated bound | Status for this project |
|---|---|---|
| Harvey–Hittmeir, 2021 preprint / Math. Comp. 2022 [S1] | Complete deterministic factorization in \(O(N^{1/5}\log^{16/5}N/(\log\log N)^{3/5})\). | Established general baseline; exponential in n. |
| Gao–Feng–Hu–Pan, 2025 preprint / Math. Comp., electronically March 18, 2026 [S2] | Balanced semiprimes \(p,q=\Theta(\sqrt N)\): numerator improves to \(\log^{13/5}N\). Also studies power divisors. | A subsequent published improvement, with a family restriction for that bound. |
| Harvey–Hittmeir, Research in Number Theory, December 1, 2026 [S3] | For any \(1\le D<N-1\), finds an element of order \(>D\), or a factor, in \(O(D^{1/2}\log D\,\log N/\sqrt{\log\log D})\), with small-D conventions. | Removes the old lower restriction on D. A large-order element is not its complete order or a factor in every case. |
| Stănică, arXiv:2611.06580v1, November 4, 2026 [S4] | Theorem 3.13 states an all-integer deterministic bound \(N^{1/5}\exp(-(\log(4/3)/50+o(1))\log N/\log\log N)\). | Current preprint; proof not independently audited here. Even the stated bound remains exponential in n. |

The December 2026 Harvey–Hittmeir article explicitly describes polynomial-time classical factorization as unknown. Its large-order theorem makes polylogarithmic D inexpensive; it does not provide a polynomial-width interval containing the unknown factor sum. The congruence \(\alpha^{p+q}\equiv\alpha^{N+1}\pmod N\) therefore remains a potentially large discrete-log search [S3].

The Stănică paper's computational section calls its implementation a proof of concept, not a tuned factorization program; overhead can exceed the finite-size savings [S4]. Its asymptotic statement is not a timing promise.

A search also retrieved the October 2026 Hexagon manuscript “Deterministic Factoring in Time \(N^{o(1)}\),” which claims a large Lean certificate while stating that its full proof lacks a human-readable explanation [S12]. Its formal statement, axioms and compilation were not audited here, so this review does not adopt it as an established improvement. Even the stated \(N^{o(1)}=2^{o(n)}\) bound does not imply polynomial time in n.

## 3. Parabolas, derivatives, areas, and sufficient thresholds

The following are direct derivations. For \(N=pq\), let \(S=p+q\), \(g=p-q\ge0\). Then

\[
F_S(t)=t^2-St+N=(t-p)(t-q),\qquad
p,q=\frac{S\pm\sqrt{S^2-4N}}2.
\]

The vertex is \((S/2,N-S^2/4)\), and the bounded area is

\[
A=-\int_q^pF_S(t)\,dt=\int_0^g z(g-z)\,dz=\frac{g^3}{6}.
\]

N supplies the constant coefficient, while S remains unknown.

| Supplied quantity | Sufficient certified absolute error | Recovery |
|---|---:|---|
| Factor sum \(\widehat S\) | \(<1/2\) | Round to S, then use the discriminant and verify the product. |
| Interval containing S | Width W polynomial in n | Test \(O(W+1)\) integer sums for square discriminant and matching parity. |
| Selected guide \(\widehat\lambda\) | \(|\widehat\lambda+2p|<1\) | Round \(-\widehat\lambda/2\) to p. |
| Selected first-segment area, \(A_{\rm seg}=p/2\) | \(<1/4\) | Round \(2\widehat A_{\rm seg}\) to p. |
| Derivative \(F'_S(0)\) | \(<1/2\) | \(F'_S(0)=-S\). |
| Bounded area A | Exact value, or enough accuracy to round \((6A)^{1/3}\) | Recover g, then \(S=\sqrt{g^2+4N}\). |

These thresholds require only O(n) reliable bits in the output. Producing those bits from N is the missing step; exponential output precision is not inherently required.

A sign oracle suffices too. On integer \(2\le k\le M=\lfloor\sqrt N\rfloor\), the predicate \(F_S(k)\le0\) is false below q and true at and above q. Binary search recovers q using O(n) sign queries. Evaluating that sign without S is an additional oracle, not a consequence of writing the parabola. Exact evaluation at one point is already sufficient: \(S=N+1-F_S(1)\).

The N-only parabola \(t^2-N\) instead has roots \(\pm\sqrt N\). For \(N=91\) those are approximately \(\pm9.539\), while the factor roots are 7 and 13. A polynomial declared to have two desired coordinates a,b as roots needs coefficients a+b and ab; their generation must be costed.

There are real partial-information theorems. Coppersmith's Theorem 4 gives polynomial-time factor recovery from the high-order \(\tfrac14\log_2N\) bits of one factor [S5]. It does not generate the supplied bits from N.

### Complete special families

**Prime powers.** Every \(N=p^e\), \(e\ge2\), is handled in polynomial time by checking integer e-th roots for \(2\le e\le n\), verifying the power, and testing the root for primality. Integer root search and capped repeated squaring are polynomial in n; primality has the deterministic polynomial AKS algorithm [S11]. A general perfect power \(a^e\) yields a nontrivial divisor, but factoring a composite base a still remains.

**Close odd factors.** For an odd semiprime \(N=pq\), put \(a=(p+q)/2\), \(b=(p-q)/2\). Fermat's search starts at \(\lceil\sqrt N\rceil\), testing whether \(a^2-N\) is square. Its number of tests is

\[
T=a-\lceil\sqrt N\rceil+1
\le1+\frac{(p-q)^2}{2(p+q+2\sqrt N)}
\le1+\frac{(p-q)^2}{8\sqrt N}.
\]

Consequently \(|p-q|\le N^{1/4}n^c\), for fixed c, gives polynomially many tests, each with polynomial bit cost. Without that promise, a small fixed odd factor and a growing cofactor give order-N tests.

**Small least factor.** A promise \(\ell\le n^c\) gives a factor by trial division in \(O(n^{c+2})\) elementary bit operations. Complete factorization is polynomial for families whose prime factors are all bounded by a fixed polynomial in the original input length. That promise does not cover all composites.

## 4. Factorial-gcd monotonicity: correct binary search, expensive queries

For \(N\ge4\), \(2\le B\le M=\lfloor\sqrt N\rfloor\), define

\[
F_N(B)=\gcd(N,B!),\qquad D_N(B)=[F_N(B)>1].
\]

For composite N with least prime divisor \(\ell\):

* If \(B<\ell\), no prime divisor of N divides \(B!\), so \(F_N(B)=1\).
* If \(B\ge\ell\), \(\ell\mid B!\), so \(F_N(B)>1\).
* At the first crossing \(F_N(\ell)=\ell\): the factorial contains \(\ell\) once and no larger prime divisor of N.

Thus \(D_N(B)=[B\ge\ell]\), and \(F_N(B)\mid F_N(B+1)\). Binary search takes O(n) queries and handles every composite, including prime powers. A later gcd can equal N: \(F_{30}(5)=30\). The predicate's first crossing is the safe extraction target.

### Fully costed implementations

Computing the unreduced \(B!\) writes \(\Theta(B\log B)\) bits. Reducing after each multiplication avoids that large integer, using only O(n) bits, but still performs B−1 modular multiplications. A conservative elementary cost for one query is

\[
C(B)=O(Bn^2+n^3),
\]

including a gcd. Recomputing prefixes throughout binary search gives \(O(Mn^3+n^4)\); \(M=\Theta(\sqrt N)\) is exponential in n. Storing all prefix residues reuses work but uses \(O(Mn)\) stored bits.

This is a cost statement about the explicit loop, **not** a lower bound for every factorial algorithm. There is a genuine batch acceleration: let \(m=\lceil\sqrt B\rceil\) and

\[
P_m(X)=\prod_{i=1}^m(X+i)\pmod N.
\]

Evaluate at \(0,m,\ldots,(K-1)m\), \(K=\lfloor B/m\rfloor\), multiply the block products and append the fewer than m remaining factors. Product trees and multipoint evaluation use monic divisors; no assumption that all residues modulo composite N are invertible is needed. Fast polynomial/integer arithmetic gives \(\widetilde O(\sqrt B\,n)\) bit operations and comparable soft-linear storage. With O(n) binary-search queries this is still \(\widetilde O(N^{1/4}n)\), not polynomial in n. It is the classical Pollard–Strassen/product-tree approach; see the primary Bostan–Gaudry–Schost and Costa–Harvey work [S6].

### A sharp reduction, not an unproved lower bound

A uniform polynomial-time evaluator for either \(D_N(B)\) or \(F_N(B)\), with B supplied in binary, would give polynomial-time complete factorization: binary-search \(\ell\), divide it out, and repeat at most n times.

Conversely, from \(N=\prod_i r_i^{e_i}\),

\[
F_N(B)=\prod_i r_i^{\min(e_i,\sum_{j\ge1}\lfloor B/r_i^j\rfloor)}
\]

is computable by polynomially many operations on O(n)-bit integers. Thus exact factorial-gcd evaluation, the divisor-existence predicate, and complete factorization are polynomial-time Turing equivalent. This pinpoints the missing computation without claiming it impossible.

Toy checks: \(N=91\): \(F(6)=1,F(7)=7\); \(115\): \(F(4)=1,F(5)=5\); \(49\): \(F(6)=1,F(7)=7\).

## 5. A literal N-only triangular function and shaded integral

This is a new divisor map, explicitly different from the original prime-row map. For integer \(k\ge2\), let

\[
\delta_N(k)=\left\lfloor N/k\right\rfloor-
             \left\lfloor(N-1)/k\right\rfloor=[k\mid N],
\quad
\rho(s)=\max(1-|2s-1|,0).
\]

For \(M=\lfloor\sqrt N\rfloor\), define on \(2\le x\le M+1\)

\[
W_N(x)=\delta_N(\lfloor x\rfloor)\rho(x-\lfloor x\rfloor).
\]

Set the right endpoint to zero. A unit-height triangle on \([k,k+1]\), with peak \(k+1/2\), exists exactly when k divides N. The function is continuous at integers because each triangle vanishes at its endpoints.

Pointwise evaluation at a rational of specified bit length uses polynomial-time integer division and rational arithmetic. It also has a polynomial-time approximate evaluator at real arguments: near a boundary, choosing the adjacent interval changes the output by at most twice the distance to that boundary.

The exact shaded area is

\[
A_N(B)=\int_2^{B+1}W_N(x)\,dx
=\frac12\sum_{k=2}^B\delta_N(k).
\]

It first becomes positive at the least prime divisor. A uniform polynomial-time integrator for this family with absolute error strictly below 1/4 would factor every composite by binary search. Rescale to \([0,1]\) by \(x=2+(B-1)t\); the needed error becomes \(1/[4(B-1)]\), requiring only O(n) precision bits, while the number of possible teeth remains exponential in n.

This meets “N-only shading identifies divisors” literally. It does not yet locate a nonzero tooth quickly for every N. Pointwise evaluation tests a candidate; global integration counts candidates.

Kawamura–Müller–Rösnick–Ziegler show why efficient numerical operators on analytic families require accounting for representations and analytic parameters; smoothness alone does not ensure efficient integration [S7]. For this particular triangular family the explicit reduction above proves the one-way implication that efficient sufficiently accurate area evaluation would yield efficient factorization. The threshold predicate \(A_N(B)>1/4\) is equivalent to divisor existence, but the full area reveals a prefix divisor count; no reverse polynomial-time reduction from that counting problem to factorization has been established here.

## 6. Analytic zeros: certified precision versus global location

For positive real t,

\[
E_N(t)=\sin^2(\pi t)+\sin^2(\pi N/t)
\]

is nonnegative and vanishes exactly when both t and N/t are integers. Its zeros in \([2,\sqrt N]\) are the divisors there. Negative arguments only mirror them, since \(E_N(-t)=E_N(t)\).

At a divisor d,

\[
E_N'(d)=0,\qquad E_N''(d)=2\pi^2(1+N^2/d^4)>0.
\]

The desired zeros are even-order local minima. There is no sign change for ordinary bisection, and finding an arbitrary stationary point is insufficient.

**Certified approximate-zero threshold.** If \(N\ge4\), \(2\le t\le\sqrt N\), and
\[
E_N(t)<1/(4N^2),
\]
then \(k=\operatorname{round}(t)\) is a nontrivial divisor. Let \(l=\operatorname{round}(N/t)\). From \(\sin(\pi u)\ge2u\) on \(0\le u\le1/2\), both rounding errors are below \(1/(4N)\). Since \(t+N/t\le2+N/2\),
\[
|kl-N|<(2+N/2)/(4N)+1/(16N^2)<1/2.
\]
The integer \(kl-N\) is therefore zero, and \(2\le k<N\).

At a nondivisor integer \(2\le d\le\sqrt N\), the distance of N/d from an integer is at least 1/d, so \(E_N(d)\ge4/d^2\ge4/N\). Only O(n) accuracy bits are required to classify candidates. The missing ingredient is a uniform polynomial-time global search, not necessarily astronomical precision.

Over complex arguments, the nonnegative-sum proof fails because complex squares can cancel. Any contour or argument-principle proposal needs a new correspondence proof and a costed evaluation algorithm. Writing an integral that counts zeros is not already an efficient zero locator.

## 7. Modular algebra, dimensions, geometry, graphs, and spectra

**Idempotents.** If \(e^2\equiv e\pmod N\) and \(e\not\equiv0,1\), then \(\gcd(e,N)\) is nontrivial: \(N\mid e(e-1)\), while the adjacent integers are coprime. A coprime split \(N=ab\) conversely gives \(e=a(a^{-1}\bmod b)\). Finding the nontrivial idempotent is the search step; gcd is extraction. Prime powers have only the trivial idempotents, so this route needs a separate prime-power branch. Nontrivial roots \(z^2\equiv1\), \(z\not\equiv\pm1\), give the analogous gcd extraction.

**Low-degree integer programming.** The integer points \(xy=N\), \(2\le x,y<N\), already encode factoring with two variables and degree two. Lenstra's fixed-dimension theorem applies to integer **linear** programming [S8], not arbitrary nonconvex polynomial feasibility. Manders–Adleman prove NP-completeness for natural-number feasibility of certain binary quadratics \(\alpha x^2+\beta y-\gamma=0\) [S9]. This does not prove factoring NP-complete; it prevents applying a blanket “two variables, therefore polynomial time” argument.

**Coordinate changes.** Logarithms turn \(xy=N\) into \(u+v=\log N\), but admissible coordinates become the nonuniform set \(\log\mathbb Z_{>0}\). The parameterization \(x=\sqrt N e^t,y=\sqrt N e^{-t}\) still requires simultaneous integrality. Efficiently invertible transformations preserve the recovery reduction. Negative, imaginary, quaternionic or additional coordinates need a proved faster selector and a decoding rule.

**Small matrices.** The matrix \(\begin{pmatrix}0&-N\\1&S\end{pmatrix}\) has eigenvalues p,q but contains the unknown trace S. The N-only matrix \(\begin{pmatrix}0&N\\1&0\end{pmatrix}\) instead has eigenvalues \(\pm\sqrt N\).

**Graphs.** A graph with one vertex per candidate may have \(\Theta(\sqrt N)\) vertices. Polynomial time in its explicit vertex count is exponential in n. A succinct adjacency rule does not automatically make its spectral problem easy. A graph whose vertices are only actual divisors moves the factorization problem into construction.

**Quantum exception.** Shor's theorem concerns efficient quantum operations on a structured state space with exponentially many basis states [S10]. A classical symbolic matrix describing the same permutation does not inherit that runtime.

## 8. Concrete sufficient research targets

Any one of these uniform classical achievements would close a substantive gap:

1. Compute the selected rotated left guide to absolute error below 1 in polynomial time in n.
2. Produce from N alone a polynomial-width interval containing S, then test its integer sums.
3. Evaluate \(D_N(B)\) in polynomial time for binary B.
4. Integrate the specific \(W_N\) family to error below 1/4 on \([2,B+1]\) in polynomial time.
5. Find \(t\in[2,\sqrt N]\) with \(E_N(t)<1/(4N^2)\) in polynomial time for every composite.

Each target has an exact recovery proof. A short expression, polynomial output precision, a restricted input family, or logarithmically many expensive oracle queries does not establish the all-input runtime.

## Primary sources and status

* **[S1]** Harvey and Hittmeir, “A log-log speedup for exponent one-fifth deterministic integer factorisation.” [Author manuscript](https://arxiv.org/abs/2105.11105); [published DOI](https://doi.org/10.1090/mcom/3708).
* **[S2]** Gao, Feng, Hu and Pan, “On Factoring and Power Divisor Problems via Rank-3 Lattices and the Second Vector.” [Author manuscript](https://arxiv.org/abs/2512.19076); [IACR record](https://eprint.iacr.org/2025/1004); [published DOI](https://doi.org/10.1090/mcom/4188). Theorem 1.1 and primary publisher metadata were checked.
* **[S3]** Harvey and Hittmeir, “Deterministic methods for finding elements of large multiplicative order,” December 1, 2026. [Published full text](https://link.springer.com/article/10.1007/s40993-026-00824-0); [author manuscript](https://arxiv.org/abs/2601.11131). Use the final Theorem 1.1, which replaces one log N factor by log D.
* **[S4]** Stănică, “Improved deterministic integer factorization by quadratic-image sieving,” November 4, 2026, preprint. [Record](https://arxiv.org/abs/2611.06580); [full text](https://arxiv.org/html/2611.06580v1). Theorem 3.13 and §4 inspected; no independent proof validation.
* **[S5]** Coppersmith, “Small Solutions to Polynomial Equations, and Low Exponent RSA Vulnerabilities,” Journal of Cryptology 10 (1997). [Publisher PDF](https://link.springer.com/content/pdf/10.1007/s001459900030.pdf). Only the mathematical partial-factor-information theorem is used.
* **[S6]** Bostan, Gaudry and Schost, “Linear Recurrences with Polynomial Coefficients and Application to Integer Factorization and Cartier–Manin Operator,” SIAM J. Comput. 36 (2007). [Publisher record](https://epubs.siam.org/doi/abs/10.1137/S0097539704443793). Costa and Harvey, “Faster deterministic integer factorization,” Math. Comp. 83 (2014). [Author manuscript](https://arxiv.org/abs/1201.2116).
* **[S7]** Kawamura, Müller, Rösnick and Ziegler, “Parameterized Uniform Complexity in Numerics: from Smooth to Analytic, from NP-hard to Polytime.” [Author manuscript](https://arxiv.org/abs/1211.4974); [published development](https://www.sciencedirect.com/science/article/pii/S0885064X15000576).
* **[S8]** Lenstra, “Integer Programming with a Fixed Number of Variables,” Math. Operations Research 8 (1983). [Author-hosted paper](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf).
* **[S9]** Manders and Adleman, “NP-Complete Decision Problems for Binary Quadratics.” [Original Berkeley report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1976/Archive/ERL-m-615.pdf); [published record](https://www.sciencedirect.com/science/article/pii/0022000078900442).
* **[S10]** Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer.” [Primary manuscript](https://arxiv.org/abs/quant-ph/9508027).
* **[S11]** Agrawal, Kayal and Saxena, “PRIMES is in P,” Annals of Mathematics 160 (2004). [Publisher record](https://annals.math.princeton.edu/2004/160-2/p12).
* **[S12]** Rudich and Rousseau, “Deterministic Factoring in Time \(N^{o(1)}\),” Hexagon, October 29, 2026. [Primary manuscript record](https://hexagonmath.org/2610.00600v1). Recorded only as an unaudited claim, not adopted as a theorem.
