## 13. The missing evaluator: exact localization and restricted barriers

The requirement of a practical answer for every normally generated RSA-2048 modulus is stronger than the bounded implementation contract. This section identifies exactly which arithmetic operation remains unavailable, formalizes the failure of the published bounded stages under explicit size and separation hypotheses, and distinguishes restrictions on particular evaluation strategies from a lower bound for general factorization. The implementation and original measurements are unchanged.

### 13.1 The useful factor is confined to the first selector

Let \(N=pq\), with primes \(q\le p<4q\), and set
\[
B=\lfloor\sqrt N\rfloor,\qquad m=\lfloor B/2\rfloor,
\qquad A(n)=\frac{n!}{(\lfloor n/2\rfloor!)^2}.
\]
Then \(q\le B<2q\) and \(m<q\). For distinct factors, also \(B<p\). The numerator \(B!\) contains exactly one copy of \(q\); its denominator contains none. For odd primes, \(B<2q<q^2\). Thus
\[
v_q(A(B))=1,\qquad v_p(A(B))=0\quad(p>q).
\]
For a prime square, \(B=q\) and the first equality still holds. This proves the exact support needed for the first-selector gcd, including its multiplicity at a square.

Every later dyadic index \(n_j=\lfloor B/2^j\rfloor\), \(j\ge1\), satisfies \(n_j\le m<q\). Since \(A(n_j)\mid n_j!\),
\[
\gcd(N,A(n_j))=1\qquad(j\ge1).
\]
The same holds for the product of any finite collection of these later terms, with arbitrary nonnegative multiplicities. Increasing the number of evaluated tail terms therefore cannot recover a balanced factor while the first term remains unevaluated. The Lean declarations `balanced_tail_coprime` and `small_correction_product_coprime` formalize the relevant coprimality statements.

```{=latex}
\Needspace{12\baselineskip}
```

An exact small example makes the cap issue visible. For \(N=11413=101\cdot113\), \(B=106\), a width-four window contains \(102,\ldots,106\) and has gcd one. With selector cap 20 the following values are obtained:

| Dyadic index | Gcd of the full selector with \(N\) | Evaluated under cap 20? |
| ---: | ---: | :--- |
| 106 | 101 | No |
| 53 | 1 | No |
| 26 | 1 | No |
| 13 | 1 | Yes |
| 6 | 1 | Yes |
| 3 | 1 | Yes |

The factors in this example are supplied to the arithmetic audit; the table is an explanatory example, not a cryptographic benchmark.

### 13.2 Modular division is valid on this domain

Because \(m<q\le p\), the factorial \(m!\) is coprime to \(N\). Consequently its residue is a unit, and
\[
A(B)\equiv B!\,(m!)^{-2}\pmod N.
\]
There is no need to know the factors to invert a residue already known to be a unit. The unresolved work lies in obtaining the required factorial residues cheaply. The theorem `balanced_denominator_coprime` verifies the unit condition, and `balanced_quotient_gcd_eq_factorial` verifies
\[
\gcd(N,A(B))=\gcd(N,B!).
\]
Writing \(U(B)=\prod_{j=m+1}^{B}j\), the integer identity \(A(B)m!=U(B)\) likewise gives
\[
\gcd(N,A(B))=\gcd(N,U(B)).
\]
The upper-half expression removes an invertible factor while retaining \(\Theta(B)\) explicit multipliers. These equalities establish equivalent gcd outputs; they do not establish an efficient evaluator for the residues.

The balance hypothesis is material. For \(N=39\), \(B=6\), the denominator \((3!)^2\) is not a unit modulo 39. Here \(\gcd(39,6!)=3\) but \(\gcd(39,A(6))=\gcd(39,20)=1\). Unit cancellation cannot be used without its hypothesis.

### 13.3 A theorem covering every bounded probe

Suppose \(q<p\) are primes, the first index is \(B\), the window width is \(w\), and the selector cap is \(L\). Assume
\[
q+w<B<\min(2q,p),\qquad L<q.
\]
Then every number in \([\max(2,B-w),B]\) is coprime to \(N\). Every prefix, subset, batch, or repeated list of those numbers therefore has product gcd one, before or after modular reduction. Every selector with index at most \(L\) is also coprime to \(N\). Finally, all positive odd-correction probes at the first index \(B\) or at indices at most \(B/2\) are coprime. Positivity is necessary: zero would have gcd \(N\).

This proves a statement about all expressions the bounded stages can examine, independently of batching order. It includes the early gcd checkpoints and the inexpensive odd corrections; neither branch evades the restriction. The declaration `bounded_evidence_coprime` formalizes these three probe families using arbitrary finite lists.

For the published numerical parameters, assume
\[
2^{1023}\le q\le p<2^{1024},\qquad p-q>2^{924},
\qquad w=2048^2,\quad L=20000.
\]
The earlier exact gap cutoff yields \(B-q>w\). The size bounds give \(B<2q\), \(B<p\), and \(L<q\). Thus all hypotheses of the bounded-evidence theorem follow. `rsa2048_default_evidence_coprime` is the checked specialization. Its size interval allows two 1024-bit primes even when their product has 2047 bits; it proves the displayed fixed-width statement on that broader domain. For the 2048-bit inputs considered here, this width is exactly the implementation default.

FIPS 186-5, Appendix A.1.1 [9], requires both primes to be at least \(\sqrt2\,2^{1023}\) and less than \(2^{1024}\) at modulus length 2048, together with \(|p-q|>2^{924}\). These conditions imply our theorem's assumptions and a 2048-bit product. Comparing the actual branches with the arithmetic theorem therefore shows that the current default solver returns `UNRESOLVED` on every such prime pair upon normal completion. This conclusion concerns this implementation; the conditions do not certify the security of an individual key. A complete Python operational-semantics formalization is not claimed.

### 13.4 Expansion size, modular size, and expression depth

For \(n=2h+\varepsilon\), \(\varepsilon\in\{0,1\}\),
\[
A(n)=\binom n h(h+1)^\varepsilon.
\]
The middle binomial coefficient is maximal in its row and the row sums to \(2^n\). Therefore
\[
2^n\le(n+1)A(n),\qquad A(n)\le(n+1)2^n,
\]
so \(\operatorname{bitlength}(A(n))=n+O(\log(n+1))\). Explicitly materializing \(A(B)\) for a \(b\)-bit input consequently requires \(\Theta(2^{b/2})\) bits. This is an output-size lower bound for expansion. It does not apply to the residue \(A(B)\bmod N\), which has at most \(b\) bits, or to the selected factor.

Likewise, a balanced multiplication tree on \(K\) explicit leaves has logarithmic depth and \(K-1\) multiplication nodes. The logarithmic number of dyadic indices does not make their evaluation polynomial-work: its first expanded term already has exponential size in \(b\). Modular reduction limits operand size but does not alone reduce the number of multiplication nodes. A more effective compressed computation is not ruled out by either argument.

### 13.5 Exact carries and the scope of multiplicative barriers

For a prime \(\ell\), the valuation formula from Section 4 can be written with the odd correction explicit:
\[
v_\ell(A(n))=
\sum_{k\ge1}\mathbf1_{\{2(h\bmod\ell^k)+\varepsilon\ge\ell^k\}},
\qquad n=2h+\varepsilon.
\]
This follows by substituting \(h=a\ell^k+r\) into each difference of factorial valuations. Every summand is zero or one, and all terms with \(\ell^k>n\) vanish. The formula concerns carries in \(h+h+\varepsilon\). At the odd boundary \(B=q\), doubling \((q-1)/2\) alone makes no base-\(q\) carry; the final \(+1\) supplies it. Using the unknown factor as the carry base explains the identity but does not select that base from \(N\).

Products, integer powers, and inverses of the tail units remain units modulo \(N\). Hence transformations using only these operations cannot create a nontrivial gcd from the tail. This restriction stops at addition. For \(N=77\), the tail values \(A(4)=6\) and \(A(2)=2\) are units, yet
\[
\gcd\bigl(77,2A(4)+A(2)\bigr)=\gcd(77,14)=7.
\]
The example identifies the boundary of the multiplicative argument. It supplies no general inexpensive rule for choosing successful additive combinations. A claim excluding all algebraic methods would exceed what has been proved.

### 13.6 Prior algorithms and the remaining obligation

The basic factorial-gcd selector is classical. Costa and Harvey [10] explicitly state it while reviewing the Pollard-Strassen approach. Their fast polynomial batching retains an \(N^{1/4+o(1)}\) scale. Harvey and Hittmeir [11] prove a different deterministic bound of \(N^{1/5+o(1)}\). These historical upper bounds show that recovering an exponent-one-quarter evaluator would not establish a new general factoring record. They are not lower bounds or wall-clock predictions.

With \(b=\operatorname{bitlength}(N)\), the corresponding leading growth terms are \(2^{b/4}\) and \(2^{b/5}\); at \(b=2048\), these are \(2^{512}\) and \(2^{409.6}\). Neither is polynomial in \(b\). The small width-\(b^2\) window has polynomial evaluation cost because it performs only polynomially many operations, but it lacks general coverage.

A related conditional development by Umans and Wang [12] makes coverage, efficient interval products, and efficient factorization of the covering integers separate hypotheses. Their exponent-one-sixth integer-factorization consequence depends on the Strong Prefactored Divisor Conjecture. It does not supply the missing evaluator here. This comparison reinforces the need to account for construction, evaluation, and extraction separately; it is not a claim about the absolute best bound as of publication.

On the balanced-semiprime promise, the function \(G(N)=\gcd(N,A(B))\) equals the smaller factor, so an efficient evaluator of \(G\) would itself solve the promised factoring problem. This does not establish that computing the entire residue \(A(B)\bmod N\) is polynomial-time equivalent in both directions. A practical solution must provide a uniform algorithm and a resource analysis for the selected output, without treating a compressed gcd or factorial as a free operation.

### 13.7 Verification record and scope

The new Lean module contains **12 theorems**, bringing the companion to **66 theorems, four definitions, and 70 audited public declarations**. It covers small-factorial and tail coprimality, the invertible denominator and gcd cancellation, generic window failure, all three bounded probe families, and the explicit 2048-bit specialization. It does not formalize the valuation count, expansion-size analysis, full Python semantics, or a general factoring complexity bound.

The independent finite audit examines every ordered odd prime pair \(q\le p<4q\) with \(pq\le65535\): **1,660 pairs**, including 53 squares. It checks **13,645** small-width cutoff cases and observes the predicted unresolved behavior in all **12,622** cases satisfying the failure hypotheses. These toy runs use widths zero through eight, selector cap \(\min(20,q-1)\), and a term budget of \(w+1\); they are not failures under the default cap of 20,000, which would evaluate the first selector on these small inputs. In total, **135,665 assertions** pass. These finite checks support the implementation correspondence; they do not replace the general Lean proofs. The [audit script](../../code/factor-recovery/verify_evaluation_limits.py), [exact record](../../artifacts/factor-recovery/evaluation-limits/toy-verification.json), and [formal receipt](../../artifacts/factor-recovery/evaluation-limits/lean-verification.json) accompany this section.

The contribution of this extension is a checked analysis of the current evaluator and a precise research obligation. General practical RSA-2048 recovery remains unestablished.
