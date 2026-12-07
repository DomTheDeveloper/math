---
abstract: |
  We audit exact semiprime-recovery identities, modular-product implementations, and restricted polynomial-time routines. The known factorial separator $\gcd(N,\lfloor\sqrt N\rfloor!)$ returns the smaller prime factor. Fast dense polynomial batching supports $\widetilde O(N^{1/4})$ bit complexity, with leading growth $2^{b/4}$ for a $b$-bit input. A dyadic binomial decomposition reduces the number of specified tests to $O(b)$; balanced inputs require only the first corrected expression. Neither fact supplies a faster evaluator. We derive the exact success boundary of a polynomial-width terminal window and explain its failure on the stated large-gap RSA family. Comparisons with deterministic one-fifth methods and heuristic number-field sieve complexity establish that this chain of constructions supplies no new general factoring speedup. Reproducible bounded checks and explicitly scoped references to an existing Lean companion accompany the analysis.
author:
- |
  Dom the Developer\
  [domthedeveloper.com](https://domthedeveloper.com/)
date: December 6, 2026
title: |
  [**Exact Recovery, Explicit Costs**]{style="color: ink"}\
  A Complexity Audit of Factorial and Binomial Selectors
---

# Question, scope, and outcome

The question is whether the constructions developed in *Factor Recovery* [@companion] establish a faster classical algorithm for general RSA-2048. They do not. The strongest completed general evaluation method in the audited chain is the classical Pollard--Strassen construction: $$\label{eq:maincost}
 T(N)=O\!\left(M_{\mathrm{int}}(N^{1/4}\log N)\log N\right)=\widetilde O(N^{1/4}).$$ Here $M_{\mathrm{int}}(u)$ is the cost of multiplying $u$-bit integers; soft-$O$ suppresses factors polynomial in $\log N$. With $b=\operatorname{bitlength}(N)$, the leading growth is $2^{b/4}$, multiplied by factors polynomial in $b$.

Throughout, $N=pq$ for primes $q\le p$, and $B=\lfloor\sqrt N\rfloor$. Balanced RSA examples have distinct odd prime factors of equal bit length. Complexity means bit operations in a classical model. The arithmetic identities include prime squares where stated.

::: center
  Construction           Established cost                                                                           Recovery scope
  ---------------------- ------------------------------------------------------------------------------------------ --------------------
  Sequential factorial   $\Theta(B)$ modular multiplications                                                        All semiprimes
  Fast dense batching    Equation [\[eq:maincost\]](#eq:maincost){reference-type="eqref" reference="eq:maincost"}   All semiprimes
  Dyadic corrections     $O(b)$ evaluator calls                                                                     Correct reduction
  Balanced correction    One evaluator call                                                                         Correct expression
  Width $b^c$ product    $O(b^{c+2})$ multiplication-stage cost                                                     Promised families
:::

The fast window and the complete general construction cannot be assigned each other's guarantees. Returning $1$ quickly does not factor $N$.

# Exact recovery and the cost of batching

::: {#thm:factorial .theorem}
**Theorem 1** (Known factorial separator). *For every semiprime $N=pq$, $q\le p$, $$\gcd(N,B!)=\gcd(N,B!\bmod N)=q.$$*
:::

::: proof
*Proof.* If $q<p$, then $q\le B<p$. The factorial contains $q$, while no factor in its product is divisible by prime $p$. If $p=q$, then $B=q$ and $q!$ contains exactly one factor $q$. Reduction modulo $N$ preserves the gcd in both cases. ◻
:::

For example, $20!\bmod437=57$ and $\gcd(437,57)=19$, giving $437/19=23$. The useful endpoint is known from $N$ alone.

Costa and Harvey explicitly give this separator and its block evaluation when reviewing Strassen's method [@costa]. Their odd-factor filtering observation also appears in the audited implementation. These are established constructions, not a new factoring exponent.

For odd $N$, the odd-only version has $H=\lfloor(B+1)/2\rfloor=\Theta(\sqrt N)$. A dense block method constructs a degree-$s$ polynomial and evaluates $t=\lfloor H/s\rfloor$ complete blocks, followed by an exact partial block. The product must stop at $B$: extending it can include $p$.

::: {#prop:dense .proposition}
**Proposition 2** (Explicit-size bound). *An architecture that explicitly constructs the degree-$s$ polynomial and all $t=\lfloor H/s\rfloor$ block values has an $\Omega(\sqrt H)$ materialization cost.*
:::

::: proof
*Proof.* The number of explicit entries is at least $$s+t\ge s+\frac Hs-1\ge2\sqrt H-1.$$ Choosing $s=\Theta(\sqrt H)$ reaches this leading scale. Since $H=\Theta(\sqrt N)$, the scale is $N^{1/4}$. ◻
:::

Fast polynomial arithmetic gives Equation [\[eq:maincost\]](#eq:maincost){reference-type="eqref" reference="eq:maincost"}. Odd filtering and tuning $s$ can improve constants without changing this architecture's exponent. Proposition [2](#prop:dense){reference-type="ref" reference="prop:dense"} is not a lower bound on arbitrary compressed evaluation or on factoring.

![With $u=s/\sqrt H$, the two leading explicit-size contributions sum to $u+1/u$, minimized at $u=1$. This is an architecture-specific calculation, not a universal factoring barrier.](figures/block-balance.pdf){#fig:blocks width="\\linewidth"}

# Binomial compression leaves an evaluator unresolved

Define the integer $$\label{eq:correction}
A(n)=\frac{n!}{(\lfloor n/2\rfloor!)^2}
=\begin{cases}
\binom n{n/2},&n\text{ even},\\
n\binom{n-1}{(n-1)/2},&n\text{ odd}.
\end{cases}$$ For $n_j=\lfloor B/2^j\rfloor$, ending at $n_L=1$, repeated substitution of $n!=A(n)(\lfloor n/2\rfloor!)^2$ gives $$B!=\prod_{j=0}^{L-1}A(n_j)^{2^j},
\qquad
\gcd\!\left(N,\prod_{j=0}^{L-1}A(n_j)\right)=q.$$ For the second identity, the unweighted product divides $B!$ and retains at least one occurrence of prime $q$ from the weighted product. Each individual gcd is $1$ or $q$, and at least one is $q$.

There are $O(b)$ corrections. If the required evaluation costs $T_E(b)$, the reduction establishes only $$\label{eq:oracle}
T_{\mathrm{recovery}}(b)=O(bT_E(b))+\operatorname{poly}(b).$$ The number of expressions supplies no polynomial bound on $T_E$.

::: {#thm:balanced .theorem}
**Theorem 3** (Balanced first correction). *If $p<4q$, then $\gcd(N,A(B))=q$ and every later dyadic correction has gcd $1$ with $N$.*
:::

::: proof
*Proof.* We have $q\le B<2q$ and $m=\lfloor B/2\rfloor<q$. The numerator $B!$ contains exactly one factor $q$; the denominator contains none. For distinct factors, $p>B$ excludes $p$. The square case follows similarly. Every later argument is at most $m<q$. ◻
:::

Equal factor bit lengths imply $p/q<2$, covering the balanced RSA-2048 domain. Thus the successful index is already known.

::: {#cor:unit .corollary}
**Corollary 4** (Valid balanced cancellation). *Under the same hypothesis, $\gcd(N,m!)=1$ and $$\gcd(N,A(B))
=\gcd\!\left(N,\prod_{j=m+1}^{B}j\right).$$*
:::

::: proof
*Proof.* Every factor of $m!$ is smaller than both primes. The identity $A(B)m!=\prod_{j=m+1}^B j$ and invertibility of $m!$ modulo $N$ give the result. ◻
:::

Noninvertibility is therefore not the obstacle for the balanced expression. The upper-half product still has $\Theta(\sqrt N)$ terms, and a cheaper evaluation method has not been supplied.

## Why explicit expansion fails

The central coefficient satisfies $$\frac{4^m}{2m+1}\le\binom{2m}{m}\le4^m.$$ The upper bound follows from summing all coefficients of $(1+1)^{2m}$; the central coefficient is largest, giving the lower bound. Thus its bit length is $\Theta(m)$. The first correction has $\Theta(B)=\Theta(\sqrt N)$ bits, including the odd case. Explicit expansion is exponential in $b$. This does not exclude a direct modular or gcd evaluator from a compact description.

## The precise equivalent problem

For $1\le m\le\lfloor B/2\rfloor$, put $D(N,m)=\gcd(N,\binom{2m}{m})$. A polynomial-time evaluator completes the dyadic reduction; ordinary gcds with odd $n_j$ handle the correction factor in Equation [\[eq:correction\]](#eq:correction){reference-type="eqref" reference="eq:correction"}. Conversely, given the prime factors, compute $$v_\ell\binom{2m}{m}
=\sum_{a\ge1}
\left(\left\lfloor\frac{2m}{\ell^a}\right\rfloor
-2\left\lfloor\frac m{\ell^a}\right\rfloor\right)$$ for primes dividing $N$, retaining the shared prime powers. This takes polynomially many operations on integers of polynomial bit length. The required *gcd-output* problem is therefore polynomial-time Turing equivalent to semiprime factoring. No such equivalence for the full binomial residue is asserted.

# Polynomial windows and their exact boundary

For an integer width $w\ge0$, define $$G_w(N)=\gcd\!\left(N,
\prod_{j=\max(2,B-w)}^{B}j\right).$$

::: {#thm:window .theorem}
**Theorem 5** (Window criterion). *$G_w(N)\in\{1,q\}$, with $$G_w(N)=q\iff B\bmod q\le w.$$*
:::

::: proof
*Proof.* The largest multiple of $q$ at most $B$ is $B-(B\bmod q)\ge q\ge2$. It is inside the interval exactly when $B\bmod q\le w$. For distinct factors, $p>B$ excludes $p$. For a square the interval contains $q=B$ once. ◻
:::

With fixed integer $c\ge1$ and $w=b^c$, there are at most $b^c+1$ modular multiplications. Schoolbook arithmetic gives $O(b^{c+2})$ work for this stage and polynomial root and gcd overhead. The algorithm can return $1$; its polynomial runtime is not a general success guarantee.

For $N=657263=409\cdot1607$, $b=20$, $B=810$, and $w=400$, the interval $[410,810]$ is between $q=409$ and $2q=818$. Its modular product is $269751$ and its gcd with $N$ is $1$, despite $p<4q$.

![Exact small examples. The guaranteed upper-half interval retains $q$, while a polynomial-width terminal interval can miss all its multiples.](figures/selector-windows.pdf){#fig:windows width="\\linewidth"}

## The quadratic window at 2048 bits

Let $p,q$ be distinct 1024-bit primes whose product has 2048 bits. Set $w=2048^2=4{,}194{,}304$ and $\Delta=p-q$. Since $q\le B<2q$, the only relevant multiple of $q$ is $q$ itself: $$\begin{aligned}
G_w(N)=q
&\iff B\le q+w\\
&\iff pq<(q+w+1)^2\\
&\iff \Delta<2w+2+(w+1)^2/q.
\end{aligned}$$ The last fraction lies strictly between zero and one. Therefore $$\label{eq:2048window}
\boxed{G_w(N)=q\iff\Delta\le8{,}388{,}610.}$$ For the numerical family in the source thread with $\Delta>2^{924}$, $$\sqrt N-q=\frac{\Delta}{1+\sqrt{p/q}}>\frac{\Delta}{3},
\qquad B-q>2^{922}.$$ Every terminal width $w\le2^{922}$ misses, including the proposed quadratic width. These are implications of explicit size and gap hypotheses; they do not certify security or standards compliance.

## Comparison with consecutive Fermat search

For distinct odd primes set $a=(p+q)/2$. The increment count from $\lceil\sqrt N\rceil$ to the nontrivial pair is $$T=a-\lceil\sqrt N\rceil
=\left\lfloor\frac{\Delta^2}{4(a+\sqrt N)}\right\rfloor.$$ With $t\ge1$ tested values, including the initial value, success is equivalent to $\Delta^2<8t\sqrt N+4t^2$. The tiny-gap inputs in Equation [\[eq:2048window\]](#eq:2048window){reference-type="eqref" reference="eq:2048window"} already meet the one-test condition. For the large-gap family, $a,\sqrt N<2^{1024}$ and $\Delta>2^{924}$ give $T\ge2^{821}$. That bound is specific to consecutive Fermat search. It is not a lower bound for all factoring methods or an RSA security strength.

# Comparison with established algorithms

Harvey and Hittmeir prove the unconditional deterministic bound [@harvey] $$O\!\left(
\frac{N^{1/5}\log^{16/5}N}{(\log\log N)^{3/5}}
\right).$$ The exponent $1/5$ also appears as a benchmark in December 2026 literature [@umans]. We use this established comparison, without independently assessing stronger bounds claimed in other late-2026 preprints [@cogentic; @rudich]. The audited dense construction does not improve the one-fifth bound.

The conventional general number field sieve (GNFS) has heuristic expected complexity [@largeorder] $$\label{eq:gnfs}
L_N[1/3,c]
=\exp\!\left((c+o(1))(\ln N)^{1/3}(\ln\ln N)^{2/3}\right),
\quad c=(64/9)^{1/3}.$$ This is a heuristic asymptotic benchmark, not an unconditional worst-case bound like Equation [\[eq:maincost\]](#eq:maincost){reference-type="eqref" reference="eq:maincost"}. Coppersmith's many-polynomial variant improves the theoretical heuristic constant from approximately $1.923$ to $1.902$ [@coppersmith]. This distinction leaves the audit's conclusion intact.

![Analytical leading scales, omitting polynomial factors and the GNFS $o(1)$ term. The vertical axis is the base-two logarithm of the leading expression. These are not measured operation counts, wall-clock forecasts, or security-strength estimates.](figures/complexity-scales.pdf){#fig:scales width="\\linewidth"}

::: center
  Method                                                                                       Leading expression   Near $N=2^{2048}$
  ------------------------- ------------------------------------------------------------------------------------- -------------------
  Sequential product                                                                                    $N^{1/2}$          $2^{1024}$
  Audited dense batching                                                                                $N^{1/4}$           $2^{512}$
  Deterministic one-fifth                                                                               $N^{1/5}$         $2^{409.6}$
  Conventional GNFS           Leading term of [\[eq:gnfs\]](#eq:gnfs){reference-type="eqref" reference="eq:gnfs"}         $2^{116.9}$
:::

The last entry substitutes $N=2^{2048}$ and drops the unspecified $o(1)$ term. It is numerical orientation only. The logarithm of the dense architecture's work grows as $\Theta(b)$; the GNFS estimate has $\Theta(b^{1/3}(\log b)^{2/3})$. A fixed positive exponent of $N$ is exponential in $b$.

# Evidence and formalization scope

## Fresh bounded checks

The accompanying verifier runs on all 1,081 unordered prime pairs $2\le q\le p\le199$, including squares. It performed 157,411 exact checks with zero failures. Its fixed domain and results are recorded in `artifacts/verification.json`.

::: center
  Check                               Cases
  -------------------------------- --------
  Factorial-gcd identity              1,081
  Weighted dyadic identity            1,081
  Unweighted dyadic recovery          1,081
  Balanced first correction             723
  Binary valuation identity          11,474
  Binomial gcd versus valuations     41,846
  Terminal-window criterion          85,333
:::

The terminal-window cases include 70,060 recoveries and 15,273 intentional returns of $1$, exactly matching the criterion. These misses are expected outcomes, not verification failures. Additional assertions cover denominator invertibility, modular division, and fixed counterexamples. Counts above are a subset of all assertions; see the machine-readable record for the complete inventory.

The fixed CRT counterexample is also reproduced: $$\gcd(437,184756)=19,\quad
184756\bmod2310=2266,\quad
\gcd(437,2266)=1.$$ Thus reducing an expression modulo an unrelated number larger than $N$ does not preserve its gcd with $N$. The fixed verifier accepts no arbitrary-target input.

## Historical records

The original thread reports an 80-bit run taking $24.13$ seconds and about $821.4$ MiB. This audit checks the arithmetic consistency of $$721321683461\cdot909593556701=656109555584843877422161$$ but does not reproduce that timing or memory measurement. The earlier companion publication has its own larger replay and recorded proof evidence [@companion]; these are separately scoped. The leading dense size grows by $2^{492}$ between 80 and 2048 bits. No wall-clock extrapolation from the historical run is asserted.

## Existing Lean evidence

The existing Lean 4.19.0 companion contains 54 arithmetic theorems and four definitions. We checked that its eight source/configuration hashes and 58 declaration names match the latest recorded receipt. We did not perform a new Lean compilation. The local `lean/README.md` gives immutable source links, receipt provenance, and declaration-level scope.

The recorded formal results cover the factorial and balanced selectors, terminal-window identities, the exact gap boundary, and arithmetic streaming contracts. They do not establish a Python operational semantics, the complete dyadic/valuation theory, general asymptotic bit complexity, or a GNFS comparison. The latter claims are written arguments, literature results, or explicitly unresolved questions.

# Paths forward

A faster direct evaluator is not ruled out by the size of the expanded integer. For balanced inputs the exact target is $$E(N)=\gcd\!\left(N,A(\lfloor\sqrt N\rfloor)\right).$$ Since $E(N)=q$, a polynomial-time evaluator would yield polynomial-time factoring on that family. For all semiprimes, the family of binomial-gcd queries gives the corresponding reduction.

A proposed improvement must specify operations computable from $N$, prove coverage of the claimed family, and bound intermediate storage and total work. The first-answer ledger is $$T_{\mathrm{first}}
=T_{\mathrm{build}}+T_{\mathrm{setup}}
+T_{\mathrm{online}}+T_{\mathrm{verify}},$$ with $S_{\mathrm{index}}$ and $S_{\mathrm{peak}}$ recorded separately. Amortized claims also need a number and distribution of inputs.

The next substantive step is an explicit recurrence or representation with a smaller charged evaluation cost and an independent coverage proof. Dense block tuning and a small number of symbolic calls do not meet that obligation. The present result is exact recovery with $\widetilde O(N^{1/4})$ established general evaluation and an unresolved faster evaluator.

::: thebibliography
9 Dom the Developer. *Factor Recovery: Modular Sequences, Exact Selectors, and the Cost of Evaluation*. December 6, 2026. <https://github.com/DomTheDeveloper/math/tree/main/problems/rsa/papers/factor-recovery>. E. Costa and D. Harvey. *Faster deterministic integer factorization*. Mathematics of Computation 83 (2014), 339--345. <https://arxiv.org/abs/1201.2116>. D. Harvey and M. Hittmeir. *A log-log speedup for exponent one-fifth deterministic integer factorisation*. Mathematics of Computation 91 (2022), 1367--1379. <https://arxiv.org/abs/2105.11105>. D. Harvey and M. Hittmeir. *Deterministic methods for finding elements of large multiplicative order*. Version 2, June 5, 2026. <https://arxiv.org/abs/2601.11131v2>. D. Coppersmith. *Modifications to the number field sieve*. Journal of Cryptology 6 (1993), 169--180. <https://doi.org/10.1007/BF00198464>. C. Umans and S. Wang. *A Number-Theoretic Conjecture Implying Faster Algorithms for Polynomial Factorization and Integer Factorization*. ISAAC 2026, LIPIcs 399, 59:1--59:17. December 2, 2026. <https://doi.org/10.4230/LIPIcs.ISAAC.2026.59>. Cogentic. Integer factorization research preprints. November 25, 2026. Claims not independently verified in this audit. <https://github.com/google-research/google-research/tree/master/cogentic_research_papers>. I. Rudich and L.-M. Rousseau. *Deterministic Factoring in Time $N^{o(1)}$*. Preprint, October 29, 2026. <https://hexagonmath.org/2610.00600v1>.
:::
