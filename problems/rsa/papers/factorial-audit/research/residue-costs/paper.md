---
abstract: |
  Necessary residue conditions can preserve a factor while leaving its location expensive to compute. We distinguish unit filters from sum-discriminant filters, review the known exact local trace count, and prove elementary bounds on squarefree CRT class counts. A fixed-power reduction in complete-period density forces superpolynomially many records if every CRT class is explicitly listed. This concerns that representation, not implicit methods or factoring in general. An exact interval formula separates global density from short-window counts. A prime-survivor bound and a complete cost ledger identify further restrictions. The companion records 31,852 exact finite checks. No unknown factor was recovered, and no new factoring exponent or record is claimed.
author:
- |
  Dom the Developer\
  [domthedeveloper.com](https://domthedeveloper.com/)
date: December 6, 2026
title: |
  [**From Residues to Witnesses**]{style="color: ink"}\
  Exact Sieve Counts and the Cost of Locating a Factor
---

# Scope and the known local count

For a semiprime $N=pq$, its sum $s=p+q$ satisfies $s^2-4N=(p-q)^2$. Thus square-discriminant residue tests preserve the true sum. Their usefulness depends on the cost of finding a surviving integer sum in the required range.

Let $\ell$ be an odd prime and $a\in\mathbb F_\ell^\times$. Define $$\mathcal R_\ell(a)=\{x+a/x:x\in\mathbb F_\ell^\times\}.$$ Hittmeir's Lemmas 3.4, 3.6, and 4.2 give the relevant discriminant, local-count, and CRT identities [@hittmeir-trace]. We include a short proof to make the hypotheses and the inclusion of zero explicit.

::: {#thm:local .theorem}
**Theorem 1** (Local trace count). *Writing $\chi_\ell(a)$ for the Legendre symbol, $$\mathcal R_\ell(a)=\{s:s^2-4a\text{ is a square in }\mathbb F_\ell\},
\qquad
|\mathcal R_\ell(a)|=\frac{\ell+\chi_\ell(a)}2.$$ Zero is included as a square.*
:::

::: proof
*Proof.* A trace $s=x+a/x$ is equivalent to $x^2-sx+a=0$. Its roots are nonzero because $a\ne0$, and it has a root exactly when its discriminant is a square. The involution $x\mapsto a/x$ exchanges the roots, so its orbits are exactly the trace fibers. Its fixed points solve $x^2=a$; there are $1+\chi_\ell(a)$ of them. Counting singleton and two-element orbits gives $((\ell-1)+(1+\chi_\ell(a)))/2$. ◻
:::

::: {#cor:crt .corollary}
**Corollary 2** (Squarefree CRT count). *Let $M=\prod_{i=1}^t\ell_i$ for distinct odd primes, and let $\gcd(a,M)=1$. The trace set modulo $M$ has cardinality and complete-period density $$\label{eq:density}
R=\prod_{i=1}^t\frac{\ell_i+\chi_{\ell_i}(a)}2,
\qquad
\rho=\frac RM
=2^{-t}\prod_{i=1}^t\left(1+\frac{\chi_{\ell_i}(a)}{\ell_i}\right).$$*
:::

::: proof
*Proof.* CRT identifies a unit modulo $M$ with independent local units and respects inversion and addition. Hence it identifies the global trace set with the Cartesian product of the local trace sets. Their cardinalities multiply. ◻
:::

For odd prime factors the true sum is even. Adding this parity condition gives the same $R$ classes modulo $2M$: the density among all integers is $\rho/2$, and the density among even positions is $\rho$.

# Density reduction and explicit class growth

The following bounds require neither a distribution assumption on $a$ nor an estimate for the distribution of primes.

::: {#thm:bounds .theorem}
**Theorem 3** (Squarefree counting bounds). *Under Corollary [2](#cor:crt){reference-type="ref" reference="cor:crt"}, $$\label{eq:bounds}
\boxed{R\ge t!,\qquad
\frac{2^{-t}}{t+1}\le\rho\le2^{-t}\frac{t+2}{2}.}$$*
:::

::: proof
*Proof.* Order the primes increasingly. Distinct odd integers starting at $3$ satisfy $\ell_i\ge2i+1$. Therefore $(\ell_i+\chi_{\ell_i}(a))/2\ge(\ell_i-1)/2\ge i$, proving $R\ge t!$. For the density bounds, $\ell_i\ge i+1$ gives $$\frac{i}{i+1}\le1-\frac1{\ell_i}
\le1+\frac{\chi_{\ell_i}(a)}{\ell_i}
\le1+\frac1{\ell_i}\le\frac{i+2}{i+1}.$$ The outer products telescope to $1/(t+1)$ and $(t+2)/2$. Multiplying by $2^{-t}$ proves Equation [\[eq:bounds\]](#eq:bounds){reference-type="eqref" reference="eq:bounds"}. ◻
:::

::: {#cor:list .corollary}
**Corollary 4** (Cost of a complete explicit list). *If $\rho\le N^{-\delta}$ for fixed $\delta>0$ as $N\to\infty$, then $t=\Omega(\log N)$ and $$R\ge\exp\!\bigl(\Omega(\log N\log\log N)\bigr).$$ An enumeration emitting one record for every class emits at least that many records.*
:::

::: proof
*Proof.* The lower density bound implies $t+\log_2(t+1)\ge\delta\log_2N$, hence $t=\Omega(\log N)$. At least $\lfloor t/2\rfloor$ factors in $t!$ are at least $t/2$; thus $\log(t!)=\Omega(t\log t)$. Apply Theorem [3](#thm:bounds){reference-type="ref" reference="thm:bounds"}. ◻
:::

::: {#cor:budget .corollary}
**Corollary 5** (Polynomial class budget). *For fixed $\alpha>0$, a budget $R\le N^\alpha$ implies $$t\le(\alpha+o(1))\frac{\log N}{\log\log N},\qquad
\rho\ge\exp\!\left[-(\alpha\log2+o(1))
\frac{\log N}{\log\log N}\right].$$*
:::

::: proof
*Proof.* The integral bound $\log(t!)\ge t\log t-t+1$ and $R\ge t!$ give $t\log t-t+1\le\alpha\log N$. Inverting this increasing expression gives the stated upper bound on $t$. Finally $\log\rho\ge-t\log2-\log(t+1)$, and $\log(t+1)=o(\log N/\log\log N)$. ◻
:::

These are bounds on a *complete explicit CRT list*. They do not rule out prime-power constraints, implicit representations, or an algorithm working only inside the required interval. The local constraints can remain compact even when their flattened Cartesian product is enormous.

For the first $t$ odd primes, standard prime estimates [@rosser] give $\log M=\Theta(t\log t)$ and $\sum_i1/\ell_i=O(\log\log t)$. Equation [\[eq:density\]](#eq:density){reference-type="eqref" reference="eq:density"} then gives $$\log\rho=-t\log2+O(\log\log t),\qquad
\log R=\Theta(t\log t).$$ Here $|\log(1\pm1/\ell_i)|=O(1/\ell_i)$. At $t=\Theta(\log N)$ the modulus has polynomial bit length, while the complete class list is superpolynomial even in $N$.

![Formula-derived scales for the first $t\le32$ odd primes. The upper panel shows density reduction; the lower panel shows full CRT class growth. The extrema multiply $(\ell-1)/2$ or $(\ell+1)/2$ and range over unit parameters for each modulus. Large class sets were not enumerated. These curves are not runtime or factor-recovery measurements.](figures/residue-scales.pdf){#fig:scales width=".92\\linewidth"}

# A full period does not count a short interval

Represent $\mathcal R_M(a)$ by residues in $\{0,\ldots,M-1\}$. For integers $u\le v$, put $W=v-u+1$. The exact allowed count is $$\label{eq:interval}
A_M(a;u,v)=
\sum_{c\in\mathcal R_M(a)}
\left(
\left\lfloor\frac{v-c}{M}\right\rfloor
-\left\lfloor\frac{u-1-c}{M}\right\rfloor
\right).$$ Each summand counts integers of the form $c+jM$ in the interval. Replacing its floors by their arguments gives $|A_M(a;u,v)-\rho W|\le R$. This error bound can be useless when the interval is much shorter than the period.

For $a=1$ and $M=15$, the trace set is exactly $\{2,5,7,8,10,13\}$ and $\rho=2/5$. The inclusive windows $[3,4]$ and $[7,8]$ each contain two integers, but their allowed counts are respectively $0$ and $2$. In both cases $\rho W=4/5$. Thus complete-period density does not determine a particular short-window count. Uniformly random shifts have mean $\rho W$; a window determined by the input is not automatically such a random shift.

Hittmeir's Section 5, Equation (5.1), explicitly treats the relevant short-interval thinning as heuristic [@hittmeir-trace]. The exact local identities do not turn that heuristic into a counting theorem. Three obligations remain distinct:

::: center
  Obligation   Required statement
  ------------ ----------------------------------------------------------------------
  Coverage     Every genuine factor sum satisfies the retained conditions.
  Count        The input's actual interval contains sufficiently few survivors.
  Location     Those survivors can be found within a charged time and space budget.
:::

Testing a proposed sum is inexpensive: check whether $s^2-4N$ is a nonnegative integer square and whether the resulting factors meet the required bounds. This verification does not locate the sum.

# Why a unit wheel has a different limitation

If $\gcd(N,M)=1$, the congruence $xy\equiv N\pmod M$ projects onto *every* unit residue $x$: its partner is $y\equiv Nx^{-1}\pmod M$. The product congruence alone therefore adds no exclusion of unit factor residues. Sum projection, by contrast, has the smaller image counted above.

::: {#prop:wheel .proposition}
**Proposition 6** (Prime survivors). *For an integer interval $I=[L,U]$ with $2\le L\le U$, and integer $M\ge1$, $$\#\{x\in I:\gcd(x,M)=1\}
\ge\pi(U)-\pi(L-1)-\left\lfloor\frac{\log M}{\log L}\right\rfloor.$$*
:::

::: proof
*Proof.* Every prime in $I$ survives unless it divides $M$. If $s$ distinct primes from $I$ divide $M$, their product is at least $L^s$ and divides $M$. Thus $s\le\lfloor\log M/\log L\rfloor$. ◻
:::

For $I=[\lceil\alpha X\rceil,\lfloor\beta X\rfloor]$ with fixed $0<\alpha<\beta$, the prime number theorem gives $\pi(\beta X)-\pi(\alpha X)\sim(\beta-\alpha)X/\log X$ [@rosser]. If $\log M=\operatorname{poly}(\log X)$, the wheel consequently leaves $\Omega(X/\log X)$ integers, even when its value exceeds the interval length and even when it depends on the input. No unit equidistribution assumption is needed.

At $X\asymp\sqrt N$, this is $N^{1/2-o(1)}$ surviving terms. It prevents a fixed-power term-count reduction by that unit-only filter on wide proportional intervals. An explicit dense evaluator charged at the square root of its surviving term count retains the one-quarter exponent. The statement does not cover stronger sum filters, arbitrarily compressed huge moduli, or evaluators that avoid this representation.

# Partitioning, extraction, and the complete ledger

Partitioning candidates does not by itself reduce independently charged dense work. If $h_i\ge0$ and $\sum_i h_i=H$, then $$\label{eq:partition}
\sum_i\sqrt{h_i}\ge\sqrt H.$$ Squaring the left side gives $H+2\sum_{i<j}\sqrt{h_i h_j}\ge H$. The inequality is strict when two parts are nonempty. This calculation concerns independent dense evaluations; shared algebraic work needs its own cost analysis.

An established alternative is the Harvey--Hittmeir interval algorithm [@hh-interval], Proposition 3.2. For intervals $[T_i,T_i+W_i]$ with starts within fixed positive constant factors of $\sqrt N$, its balanced specialization gives the following accounting. If localization costs $C(N)$ and produces $K$ such intervals, independent calls cost at most $$\label{eq:cover}
C(N)+O\!\left[
\left(K+\frac{\sum_iW_i}{N^{1/4}}\right)
(\log N)^{9+\kappa}\right],\qquad\kappa>0.$$ Intervals are clipped to $[2,N-1]$, singleton intervals use direct divisibility checks, and the theorem applies for sufficiently large $N$. Indeed, its parameter is $\theta_i=\log T_i/\log N=1/2+O(1/\log N)$, so its interval term is $O(W_i/N^{1/4})$. Setup and candidate checking are included in the cited algorithm. Equation [\[eq:cover\]](#eq:cover){reference-type="eqref" reference="eq:cover"} is an *upper* accounting bound, not a lower bound against joint or implicit methods. Producing the cover, including sorting or preprocessing if used, belongs in $C(N)$.

A residue class containing $h$ consecutive progression terms has numerical span $M(h-1)$, not $h$. Equation [\[eq:cover\]](#eq:cover){reference-type="eqref" reference="eq:cover"} charges numerical interval width. Substituting $x=c+Mj$ changes the problem; using the shorter index range in that bound requires a justified transformed theorem. Residue cardinality alone cannot replace $W_i$.

## Existing improvements are prior work

The classical factorial-block approach has fourth-root complexity up to logarithmic factors [@costa]. Hittmeir's published 2018 result gives a faster bound of the form [@hittmeir-2018] $$\widetilde O\!\left(N^{1/4}
\exp\!\left(-C\frac{\log N}{\log\log N}\right)\right)
\quad\text{for a fixed }C>0.$$ Its exponent is $1/4-o(1)$; it is not an improvement over the established one-fifth exponent for sufficiently large $N$. Harvey--Hittmeir give the bound [@hh-fifth] $$O\!\left(\frac{N^{1/5}\log^{16/5}N}{(\log\log N)^{3/5}}\right).$$ These are cited algorithms, not implementations or new results of this note. This comparison does not assert that one fifth is the latest announced deterministic bound. A fixed positive power of $N$ is also asymptotically larger than the conventional heuristic GNFS scale.

## First answer and amortization

Record $T_{\mathrm{build}}$, $T_{\mathrm{setup}}$, $T_{\mathrm{online}}$, $T_{\mathrm{verify}}$, persistent index size $S_{\mathrm{index}}$, and total peak storage $S_{\mathrm{peak}}$. The first-answer identity is $$T_{\mathrm{first}}=T_{\mathrm{build}}+T_{\mathrm{setup}}
+T_{\mathrm{online}}+T_{\mathrm{verify}}.$$ For a genuinely shared build and $m$ inputs, $$\frac{T_{\mathrm{total}}}{m}
=\frac{T_{\mathrm{build}}}{m}
+\frac1m\sum_{j=1}^m
\bigl(T_{\mathrm{setup},j}+T_{\mathrm{online},j}+T_{\mathrm{verify},j}\bigr).$$ Input-dependent rebuilding must instead be charged on each input. A large precomputed class list does not become a small first-answer cost because its subsequent lookup is fast.

For the explicit representation, a fixed-width table uses $R\lceil\log_2M\rceil$ bits for its residues, before indexing overhead. Streaming can avoid storing all records at once, but still emits $R$ records if it enumerates the entire period. The local constraints have a different, potentially compact representation. A fast membership test for a supplied integer does not provide the missing online locator. No solver peak memory or amortized factoring rate is measured here.

# Evidence and its limits

The fixed verifier records **31,852 exact assertions, zero failures**. It covers 312 field parameters, namely every nonzero parameter at every odd prime through 47, and 1,154 unit parameters across 15 declared CRT moduli, all at most 1155. The latter list does not exhaust all squarefree moduli below that bound. Exact sets and integer cross-multiplication check the trace, discriminant, CRT, factorial, and density identities.

The 32 scale rows use products of local cardinalities for the first 32 odd primes. They do not enumerate the large CRT class sets. Illustrative logarithms do not determine assertion outcomes. The machine-readable receipt records the domain, checksums, and counts; `report.md` gives the detailed inventory. Finite checks do not prove the general theorems above. This note contains no unknown-factor recovery, factoring benchmark, new exponent, new record, or new Lean compilation.

# Paths forward

The useful target is a compact method that preserves the true witness, controls survivors in the specific input interval, and locates them with a proved total cost. A full-period density formula supplies only part of that argument. Short-interval concentration needs a theorem or an explicitly labeled distributional assumption; efficient reporting needs an algorithm. Any proposed improvement must charge representation construction, evaluation, verification, and memory, and distinguish first-answer from amortized costs. The results here give exact checks and scoped barriers for assessing such a proposal.

::: thebibliography
9 M. Hittmeir. *Integer factorization as subset-sum problem*. arXiv:2205.10074, version 2, November 9, 2026. Lemmas 3.4, 3.6, 4.2; Section 5, Equation (5.1). <https://arxiv.org/abs/2205.10074v2>. M. Hittmeir. *A babystep--giantstep method for faster deterministic integer factorization*. Published 2018; preprint arXiv:1608.08766. <https://arxiv.org/abs/1608.08766>. E. Costa and D. Harvey. *Faster deterministic integer factorization*. Mathematics of Computation 83 (2014), 339--345. <https://arxiv.org/abs/1201.2116>. J. B. Rosser and L. Schoenfeld. *Approximate formulas for some functions of prime numbers*. Illinois Journal of Mathematics 6 (1962), 64--94. <https://doi.org/10.1215/ijm/1255631807>. D. Harvey and M. Hittmeir. *A deterministic algorithm for finding $r$-power divisors*. Research in Number Theory 8 (2022), article 94. <https://doi.org/10.1007/s40993-022-00387-w>. D. Harvey and M. Hittmeir. *A log-log speedup for exponent one-fifth deterministic integer factorisation*. Mathematics of Computation 91 (2022), 1367--1379. <https://arxiv.org/abs/2105.11105>.
:::
