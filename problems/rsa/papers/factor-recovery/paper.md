---
title: Factor Recovery
subtitle: Modular Sequences, Exact Selectors, and the Cost of Evaluation
author: Dom the Developer
date: December 6, 2026
---


# Publication record

This is the edited mathematical edition of the material recovered for the conversation titled **Prove Factor Recovery**. The complete saved framework, original programs, numerical records, and checksums accompany the edition. The available conversation summary supplies the request sequence; a complete message-by-message transcript was not recovered. This is a documented research publication, not a verbatim chat export.

The original framework is preserved byte for byte with its December 6, 2026 date. This edition adds the general-modulus observation, upper-half proof, explicit treatment of the RSA-2048 and optimality requests, exact figures, a fresh numerical replay, and a separately scoped Lean companion. The implementation extension adds an executable bounded solver, its exact 2048-bit window boundary, certified synthetic controls, and separately preserved timing and regression records. Section 13 supplies checked limitations of the bounded probes and distinguishes a valid modular quotient from an efficient evaluator. These additions do not establish a general polynomial-time factorization algorithm. Classical valuation and carry results are attributed to their sources [1, 2], and the factorial-gcd selector is explicitly attributed to the Pollard-Strassen literature [10]; no historical-priority claim is made.

**Abstract.** A product determines its prime factors, but an exact expression for those factors need not be inexpensive to evaluate. We develop the proposed modular-sequence construction from its low-digit lifts through factorial and binomial selectors. The raw congruence relation has an exact candidate count; a dyadic product of logarithmically many indexed expressions preserves the smaller prime; and, for factors satisfying \(p<4q\), the first expression alone suffices. Evaluation of a promised binomial-gcd function is polynomial-time equivalent to semiprime factoring. A short terminal product is polynomial-time on explicit families, with an exact success criterion and an infinite counterfamily against any fixed polynomial-width terminal window. Exhaustive checks on 15,658 semiprimes and five deliberately close-factor examples are reproduced. A bounded Python implementation accepts arbitrary 2048-bit integers, verifies returned splits, and completes a 4,194,305-term window on a certified synthetic semiprime without recovering a factor. Its arithmetic contracts, budgets, and unevaluated selectors are explicit. The missing operation is efficient, factor-independent evaluation or extraction.

# Outcome and scope

This work develops and applies a concrete framework to the proposed recovery of prime factors from modular, factorial, and binomial sequences. It establishes exact identities, proves polynomial running time on explicit promised families, and rejects several incorrect shortcuts. It does **not** establish a general classical polynomial-time factoring algorithm or global optimality.

The target input is a semiprime

\[
N=pq,\qquad q\le p,
\]

including prime squares. The ordering convention fixes the otherwise interchangeable labels. Set

\[
b=\operatorname{bitlength}(N),\qquad B=\lfloor\sqrt N\rfloor.
\]

“Polynomial time” means polynomial in \(b\). A polynomial in \(N\), or an algorithm doing \(\sqrt N\) multiplications, does not meet that requirement.

The completed results are:

1. An exact count and lifting rule for the local factor residues modulo \(2^k\) and \(5^k\).
2. An exact factorial-to-binomial reduction with only \(O(b)\) indexed expressions.
3. A characterization of the dyadic valuation sequence as binary digits of prime-power quotient counts.
4. A single-expression selector for the family \(p<4q\).
5. A polynomial-time terminal-product procedure with an exact success criterion and several explicit sufficient promises.
6. An infinite counterfamily proving that a fixed polynomial-width terminal window cannot solve every semiprime.
7. Reproducible exact verification on all 15,658 semiprimes below \(2^{16}\), plus generated close-factor examples through 256 bits.

# 1. The framework

Every proposed construction must satisfy the following obligations.

| Obligation | What must be supplied |
|---|---|
| Input contract | The allowed integers, family promises, and exact output, including even products and squares. |
| Factor independence | An evaluator whose inputs are \(N\), binary indices, and declared parameters. Hidden factors may be used to validate an experiment but cannot guide the evaluator. |
| Mathematical invariant | A proof that the selected expression contains the smaller prime and excludes the larger one, or an equivalent exact recovery argument. |
| Representation | An explicit account of whether objects are binary integers, residues, dense coefficient lists, or compressed circuits. |
| Total cost | Bit complexity of construction, updates, extraction, and verification, including preprocessing and memory. |
| Composite-modulus algebra | A justification for every modular inverse and cancellation. An integer quotient need not be legal modular division. |
| Falsification and proof | Complete small-domain checks and adversarial examples, followed by a universal proof for each claimed guarantee. |

A useful implementation ledger is

\[
T_{\mathrm{first}}=T_{\mathrm{build}}+T_{\mathrm{setup}}+T_{\mathrm{online}}+T_{\mathrm{verify}}.
\]

Record stored-index size and peak memory as well. If preprocessing is amortized over \(M\) inputs, state \(M\) and charge \(T_{\mathrm{build}}/M\); an exponentially large table cannot silently become a uniform polynomial-time algorithm.

The framework classifies a proposal as proved on its stated family, disproved by a counterexample, verified only over a finite domain, or unresolved. These statuses must remain separate.

# 2. Starting from lower bits

Taking \(N\bmod1\) always gives zero. Repeatedly taking the same remainder gives no changing sequence unless an additional recurrence is defined. A natural precise version of the original idea is to increase the precision: \(N\bmod2^k\), or \(N\bmod5^k\).

## Binary product lifting

For odd \(N\) and \(k\ge1\), define

\[
S_k=\{(u,v)\in\{0,\ldots,2^k-1\}^2:uv\equiv N\pmod{2^k}\}.
\]

Both coordinates must be odd. Every odd \(u\) has one corresponding

\[
v\equiv Nu^{-1}\pmod{2^k}.
\]

Therefore

\[
\boxed{|S_k|=2^{k-1}.}
\]

Given a pair in \(S_k\), write its lifts as

\[
u'=u+\alpha2^k,\qquad v'=v+\beta2^k,\qquad \alpha,\beta\in\{0,1\}.
\]

For \(k\ge1\), the quadratic term vanishes modulo \(2^{k+1}\). Put

\[
c=\frac{N-uv}{2^k}.
\]

The necessary and sufficient condition is

\[
\alpha v+\beta u\equiv c\pmod2,
\]

or, since both residues are odd,

\[
\boxed{\alpha+\beta\equiv c\pmod2.}
\]

There are exactly two lifts: either \((0,0),(1,1)\), or \((0,1),(1,0)\). One additional product bit imposes one relation on two new factor bits.

| Precision \(k\) | Ordered residue pairs |
|---:|---:|
| 1 | 1 |
| 2 | 2 |
| 4 | 8 |
| 8 | 128 |
| 12 | 2,048 |

This is a count under the product congruence alone. It does not count the pairs that survive exact integer ranges, primality, or other restrictions. It also does not prove that every algorithm must enumerate all pairs. The inverse relation is already a compact representation of the entire set; selecting its bounded integer factor solution is the missing operation.

## Base five

For \(k\ge1\) and \(5\nmid N\), the corresponding count modulo \(5^k\) is

\[
4\cdot5^{k-1}.
\]

Every pair has exactly five lifts. For a selected next digit \(\alpha\), the other next digit is

\[
\beta\equiv u^{-1}(c-\alpha v)\pmod5,
\qquad c=(N-uv)/5^k.
\]

For example, the pair \((1,2)\) for \(N=77\bmod5\) has these lifts modulo 25:

| \(u'\) | \(v'\) | Integer product |
|---:|---:|---:|
| 1 | 2 | 2 |
| 6 | 17 | 102 |
| 11 | 7 | 77 |
| 16 | 22 | 352 |
| 21 | 12 | 252 |

Every product is congruent to 77 modulo 25. The true factor pair is present, but this congruence alone does not identify it.


## Other moduli and the local information limit

For any integer \(M\ge2\) with \(\gcd(N,M)=1\), the number of ordered residue pairs satisfying \(uv\equiv N\pmod M\) is exactly \(\varphi(M)\). Both coordinates are units, and each unit \(u\) has exactly one partner \(v=Nu^{-1}\pmod M\). This proves the general count without assuming that \(M\) is prime.

Fix a base \(a\ge2\) coprime to \(N\), and let \(k\ge1\). For digits \(\alpha,\beta\in\{0,\ldots,a-1\}\), the next-digit condition for a lift \(u+\alpha a^k,v+\beta a^k\) is
\[
\alpha v+\beta u\equiv (N-uv)/a^k\pmod a.
\]
For each of the \(a\) choices of \(\alpha\), the unit \(u\) determines one \(\beta\), so each parent has exactly \(a\) children. The term \(\alpha\beta a^{2k}\) vanishes modulo \(a^{k+1}\). A compact modular description can be complete without selecting the integer factor pair. CRT combinations of residues of \(N\) still describe the same public input; extraction needs its own proof.

![Raw local candidate counts. Precision is measured in digits of the indicated base. These counts impose only the product congruence, before integer-range or primality restrictions. They are not a universal factoring lower bound.](figures/residue-counts.pdf){width=95%}

![The five lifts of one parent for \(N=77\). Every pair has product congruent to 77 modulo 25; only the highlighted pair has integer product 77.](figures/base-five-lifts.pdf){width=95%}

# 3. An exact expression that recovers the factors

For distinct primes,

\[
q\le B<p.
\]

Thus \(B!\) contains a multiple of \(q\), and no multiple of \(p\). For a prime square, \(B=q=p\), and \(B!\) contains exactly one factor \(q\). Consequently, in both cases,

\[
\boxed{\gcd(N,B!\bmod N)=q,\qquad p=N/q.}
\]

This proves recovery, but direct evaluation uses a number of multipliers exponential in \(b\).

## Halving the factorial

Define

\[
A(n)=\frac{n!}{(\lfloor n/2\rfloor!)^2}
=
\begin{cases}
\binom{n}{n/2},&n\text{ even},\\[1mm]
n\binom{n-1}{(n-1)/2},&n\text{ odd}.
\end{cases}
\]

The odd correction \(n\) is essential. Set \(n_j=\lfloor B/2^j\rfloor\) and stop at \(n_L=1\). Recursively substituting

\[
n!=A(n)(\lfloor n/2\rfloor!)^2
\]

gives

\[
B!=\prod_{j=0}^{L-1}A(n_j)^{2^j}.
\]

The shorter product \(P=\prod_j A(n_j)\) has the same relevant prime support. In detail, \(P\mid B!\), and the primality of \(q\) implies that \(q\) divides at least one \(A(n_j)\), because it divides the weighted product. Hence

\[
\boxed{\gcd(N,P)=q.}
\]

There are only \(O(b)\) indices. This bounds the number of expressions, not their evaluation costs.


## The upper half also retains the smaller prime

The product
\[
U(B)=\prod_{j=\lfloor B/2\rfloor+1}^{B}j
\]
always satisfies \(\gcd(N,U(B))=q\) on the semiprime promise. Put \(t=\lfloor B/q\rfloor\ge1\). Then \(B<(t+1)q\le2tq\), so the multiple \(tq\) lies in \((B/2,B]\). No multiple of a distinct larger prime \(p\) lies at or below \(B\). For a square, \(B=q\), and the interval contains exactly one factor \(q\). Halving the explicit multipliers changes a constant factor; it does not change a square-root dependence on \(N\) into a polynomial in \(b\).

# 4. The sequence has an exact binary description

For a prime \(\ell\), let \(v_\ell(x)\) denote its exponent in the integer \(x\), and let \(\operatorname{bit}_j(x)\) denote the \(j\)-th binary digit, beginning at zero.

Counting multiples of prime powers in factorials gives the standard Legendre valuation formula. The corresponding carry interpretation for binomial coefficients is Kummer's theorem; the primary references at the end supply these classical results.

For our correction sequence,

\[
\boxed{
v_\ell(A(n_j))
=\sum_{a\ge1}
\operatorname{bit}_j\left(\left\lfloor B/\ell^a\right\rfloor\right).
}
\]

To prove it, apply the factorial valuation formula:

\[
v_\ell(A(n_j))
=\sum_{a\ge1}\left(
\left\lfloor\frac{B}{2^j\ell^a}\right\rfloor
-2\left\lfloor\frac{B}{2^{j+1}\ell^a}\right\rfloor
\right).
\]

Each summand is precisely the indicated binary digit. Only \(\ell^a\le B\) contribute, so the sum is finite.

If \(q^2>B\), this simplifies to

\[
v_q(A(n_j))
=\operatorname{bit}_j\left(\left\lfloor B/q\right\rfloor\right).
\]

Thus the successful gcd positions are exactly the set bits of \(\lfloor B/q\rfloor\) in this regime. Outside the regime, the higher prime-power contributions must be retained. The formula is an exact structural characterization; calculating its right-hand side using the unknown \(q\) is not an \(N\)-only factoring procedure.

## A single selector suffices for balanced factors

If \(p<4q\), then

\[
q\le B<2q,\qquad \lfloor B/2\rfloor<q.
\]

The numerator \(B!\) contains exactly one \(q\), while the denominator \((\lfloor B/2\rfloor!)^2\) contains none. For distinct factors, \(p>B\); the square case also has exactly one \(q\). Therefore

\[
\boxed{p<4q\implies \gcd(N,A(B))=q.}
\]

Every later dyadic correction has index below \(q\), so its gcd with \(N\) is 1. There is no need to search the sequence on this promised family.

For example, \(N=437=19\cdot23\) has \(B=20\):

\[
A(20)=\binom{20}{10}=184756,\qquad \gcd(437,184756)=19.
\]

Factors of the same bit length satisfy \(p/q<2\), so they are included. This is a guarantee about which expression works. It does not yet guarantee inexpensive evaluation of that expression.

# 5. The exact remaining computational operation

Define

\[
D(N,m)=\gcd\left(N,\binom{2m}{m}\right),
\qquad 1\le m\le\lfloor B/2\rfloor.
\]

The input promise is that \(N\) is a semiprime and \(m\) lies in the displayed range. Both inputs are binary encoded. On this promise, a uniform polynomial-time evaluator of \(D\) gives a polynomial-time semiprime factoring algorithm:

1. Form the dyadic indices \(n_j\).
2. For an odd index, first compute the ordinary gcd \(\gcd(N,n_j)\); return any nontrivial result.
3. Query \(D(N,\lfloor n_j/2\rfloor)\).
4. At least one correction supplies the smaller factor.

There are \(O(b)\) queries, and all indices have \(O(b)\) bits.

Conversely, knowing a factorization permits evaluation of \(D\) in polynomial time through

\[
v_\ell\binom{2m}{m}
=\sum_{a\ge1}
\left(\left\lfloor\frac{2m}{\ell^a}\right\rfloor
-2\left\lfloor\frac m{\ell^a}\right\rfloor\right)
\]

and

\[
D(N,m)=\prod_{\ell\mid N}
\ell^{\min(v_\ell(N),\,v_\ell\binom{2m}{m})}.
\]

The number of powers and their bit lengths are polynomially bounded. Hence the required binomial-gcd evaluation problem and semiprime factoring are polynomial-time equivalent under these reductions.

This equivalence is a precise specification of the work still needed. Treating \(D\) as a constant-time instruction would hide the original problem. It is not a solution.

The same reverse reduction has not been supplied for computing the *full residue* of a factorial or binomial coefficient. Those residues are sufficient for factoring here, but their evaluation should not be conflated with evaluation of the gcd alone.

## Why explicit expansion does not establish the desired complexity

Since the middle coefficient is the largest in its row,

\[
\frac{4^m}{2m+1}\le\binom{2m}{m}\le4^m.
\]

It therefore has \(\Theta(m)\) bits. For \(m\) comparable to \(\sqrt N\), merely writing that integer is exponential in \(b\).

This is a representation-specific obstruction. It does not prove that a direct modular or gcd evaluation must be slow. Similarly, a short expression or a logarithmic recursion depth does not establish a short evaluation: dense coefficients, distinct recursive branches, or expensive coefficient extraction still have to be counted.

# 6. A polynomial-time construction with an exact success criterion

Fix an integer \(c\ge1\), let \(w=b^c\), and evaluate

\[
L=\max(2,B-w),\qquad
R=\prod_{j=L}^{B}j\bmod N,\qquad
g=\gcd(N,R).
\]

The modular accumulator stores \(O(b)\) bits and performs at most \(w+1\) multiplications. Schoolbook arithmetic gives polynomial total bit cost, for example \(O(b^{c+2})+\operatorname{poly}(b)\).

The exact outcome is

\[
\boxed{g\in\{1,q\},\qquad g=q\iff B\bmod q\le w.}
\]

Proof: the largest multiple of \(q\) at most \(B\) is \(B-(B\bmod q)\). It belongs to the interval exactly under the displayed condition. The larger distinct prime is above \(B\). For squares, the interval contains \(B=q\) exactly once.

The evaluator receives only \(N\) and \(c\). The criterion involving \(q\) describes correctness; it is not consulted by the algorithm.

## Proved sufficient promises

The same computation is guaranteed to recover \(q\) in each of these families:

| Promise | Reason |
|---|---|
| \(p-q\le2w\) | AM–GM gives \(B\le(p+q)/2\le q+w\), so the interval contains \(q\). |
| \(q\le w+1\) | The remainder \(B\bmod q\le q-1\le w\). |
| \(k^2q\le p\le k^2q+2kw\) for some integer \(k\ge1\) | Squaring bounds gives \(kq\le B\le kq+w\), so the interval contains \(kq\). |

The last family includes the first when \(k=1\), but also includes some widely separated factors. The algorithm does not need to know \(k\).

For example, with \(w=b^2\),

\[
677713=409\cdot1657,\qquad B=823,\qquad w=400.
\]

The gap is 1248, exceeding \(2w=800\), and \(q>w+1\). Nevertheless, the interval \([423,823]\) contains \(2q=818\), and its modular product has gcd 409 with \(N\).

These are proved promised-family results. They are not assertions that this procedure is the fastest method for those families.

## Generated examples through 256 bits

The included program constructs one close-factor input at each size, proves its factors prime using FLINT, and passes only their product to the evaluator. All satisfy \(p-q\le2b^2\).

| Input bits | Factor gap | Modular multipliers | Result |
|---:|---:|---:|---|
| 16 | 4 | 193 | Correct |
| 32 | 12 | 1,025 | Correct |
| 64 | 6 | 4,097 | Correct |
| 128 | 60 | 16,385 | Correct |
| 256 | 294 | 65,537 | Correct |

The source and raw data disclose every input and factor. Generation and primality checking are recorded separately. These are selected promised-family examples, not representative general-input performance measurements.

All five are also recovered by the first Fermat square check: for \(a=\lceil\sqrt N\rceil\), test whether \(a^2-N=d^2\), then return \(a-d,a+d\). This is another reason their success must not be presented as a general factoring advance or an optimality result.

# 7. Why a polynomial terminal window cannot be universal

## A concrete 20-bit failure

Let

\[
N=657263=409\cdot1607,\quad b=20,\quad B=810,\quad w=b^2=400.
\]

The interval is \([410,810]\). Its neighboring multiples of 409 are

\[
409<410,\qquad818>810.
\]

There is no multiple of either prime in the interval. Direct evaluation gives

\[
R=269751,\qquad \gcd(657263,R)=1.
\]

Equivalently, \(B\bmod409=401>w\). This input even satisfies \(p<4q\); the balanced binomial theorem does not imply terminal-window success.

![Equal-width terminal products with different outcomes. The failure misses both neighboring multiples of 409; the success includes 818. Both intervals contain 401 integers.](figures/terminal-windows.pdf){width=98%}

## Infinite counterfamily

For every polynomially bounded nonnegative integer width \(w(b)\), this terminal-window procedure fails on infinitely many semiprimes with \(2<p/q<4\).

Choose arbitrarily large primes \(q\). Bertrand's theorem supplies a prime \(p\) with \(2q<p<4q\). Then

\[
\sqrt2\,q<\sqrt{pq}<2q.
\]

Thus \(B<2q\) and

\[
B-q>(\sqrt2-1)q-1.
\]

Meanwhile, \(b=O(\log q)\), so a polynomially bounded \(w(b)\) is \(o(q)\). For sufficiently large \(q\),

\[
q<B-w(b)\le B<2q.
\]

The entire window lies strictly between consecutive multiples of \(q\), and \(p>B\). The gcd is 1.

This rejects a specific truncation method. It does not rule out other interval locations, scattered selectors, compressed evaluations, or polynomial-time factoring in general.

## Why low-bit tests can mislead

For every semiprime below \(2^{16}\), \(b^2\) is large enough that the clipped interval starts at 2. Thus every tested \(b^2\)-window is the entire factorial product \(2,\ldots,B\).

It passed every small case for that elementary reason, and still failed at the 20-bit example. Passing progressively larger finite samples cannot substitute for proving how the work and coverage scale.

# 8. Other shortcuts settled by the framework

## Nonmonotonicity

For \(N=39=3\cdot13\), \(B=6\), the allowed indices \(m=1,2,3\) give

\[
\gcd(39,\binom21)=1,\quad
\gcd(39,\binom42)=3,\quad
\gcd(39,\binom63)=1.
\]

Ordinary binary search on the general binomial-gcd predicate is therefore invalid. On a separately certified range with \(m<q\), a monotone threshold can exist; the counterexample does not reject that restricted statement. Efficiently evaluating the threshold remains necessary.

## Higher prime powers

For \(N=159=3\cdot53\), \(m=6\), the coefficient is 924 and the gcd is 3. The first valuation term is zero:

\[
\lfloor12/3\rfloor-2\lfloor6/3\rfloor=0,
\]

but the \(3^2\) term is one. Any first-power-only criterion must prove the hypothesis \(q^2>2m\).

## Odd corrections

For \(N=9\), \(B=3\), the coefficient \(\binom21=2\) misses the factor. The required correction is \(A(3)=3\binom21=6\), whose gcd with 9 is 3.

## Equivalent product filters

Let \(m=\lfloor B/2\rfloor\). Splitting \(B!\) into its even and odd terms gives

\[
\prod_{j=m+1}^{B}j
=2^m\prod_{\substack{1\le j\le B\\j\ \mathrm{odd}}}j.
\]

For odd \(N\), these products have the same gcd with \(N\). Moving to the upper half is therefore equivalent to the full odd-prefix product up to a known unit; it does not establish a new asymptotic exponent.

Intersecting the two filters is invalid: for \(N=69\), \(B=8\), the upper-half product includes 6, but its odd subset \(5,7\) misses the factor 3.

## Binomial rows with top argument \(N\)

For \(1\le k<N\),

\[
k\binom Nk=N\binom{N-1}{k-1}.
\]

If \(\gcd(N,k)=1\), then \(N\mid\binom Nk\), so the coefficient gcd is \(N\), not a proper factor. If \(\gcd(N,k)>1\), that ordinary gcd already gives a proper factor.

The same reasoning for a top argument \(aN\) only permits this pruning when \(N\nmid k\). The exception cannot be dropped: \(\gcd(35,\binom{70}{35})=7\), whereas \(\gcd(35,35)=35\).

## Modular cancellation and CRT

The integer quotient \((2m)!/(m!)^2\) does not authorize an inverse of \(m!\bmod N\) when that denominator is a nonunit.

Nor may a CRT representative from unrelated small moduli be substituted merely because their product exceeds \(N\). For \(N=437\), \(C=\binom{20}{10}=184756\), and \(L=2310>N\),

\[
C\bmod L=2266,\quad
\gcd(437,C)=19,\quad
\gcd(437,2266)=1.
\]

The CRT representative encodes \(C\bmod L\), not \(C\bmod N\).

# 9. Verification record

The standard-library verifier enumerates all prime pairs \(q\le p\) with \(pq\le65535\), using an exact sieve. It includes 54 squares and 3,512 even semiprimes. It compares integer expressions directly with the supplied generating factors; those factors are confined to validation and hypothesis classification.

| Check | Cases | Outcome |
|---|---:|---|
| Factorial selector | 15,658 | All correct |
| Unweighted dyadic selector | 15,658 | All correct |
| Upper-half selector | 15,658 | All correct |
| Balanced first selector and later exclusions | 1,664 inputs | All correct |
| Dyadic valuation/bit identity | 51,037 combinations | All correct |
| Central-binomial gcd versus valuation formula | 1,305,172 combinations | All correct |
| Terminal-window exact criterion, using \(w=b\) | 15,658 | All correct |
| Gap promise for the nontrivial narrow choice \(w=b\) | 330 inputs | All correct |
| Local modular pair counts | 46 configurations | All correct |
| Local lift counts | 18,533 pairs | All correct |

The audit found 10,486 inputs with a descent in the central-binomial divisibility predicate and 321 inputs where omitting odd corrections loses the factor. These are expected observations about rejected shortcuts, not failures of the proved identities.

The \(w=b\) window recovered 12,601 of the 15,658 semiprimes and returned 1 on the others, exactly matching its criterion. This narrower check ensures that verification of the criterion includes both outcomes, rather than only full-prefix cases.

There were zero failed assertions across the completed checks. Exact counts, witness residues, interpreter information, and a source hash are in verification-results.json. Single-run times are descriptive only. Factorial and binomial values are cached and reused in the identity audit; its runtime is not a per-instance factoring benchmark.

The weighted factorial checks validate the telescoping indices against cached factorials. The modular pair generator uses inverses; the displayed proof establishes completeness of that enumeration. Neither is represented as an independent proof of the underlying theorem.

# 10. What follows for RSA-2048, and what remains unproved

The conversation asked for a proof of polynomial-time RSA-2048 recovery and for a classification of secure families. The recovered material establishes neither a classical polynomial-time solution of that challenge nor an unconditional security theorem. It does establish precisely which algebraic and computational assertions would be needed to support such claims.

## A family theorem needs a growing input parameter

A theorem about polynomial time concerns a uniform algorithm on an unbounded family of bit lengths. One fixed integer, or one finite 2,048-bit input domain, does not by itself provide that asymptotic result. The algorithm must specify its allowed inputs, its success guarantee, and one polynomial bound in \(b=\operatorname{bitlength}(N)\) that charges construction, evaluation, extraction, and verification. A table precomputed for every input of one fixed size must be charged for its construction and storage.

For same-length factors, \(p<2q<4q\), so the balanced-selector theorem applies. That theorem identifies a successful binomial expression. It does not give a polynomial-time evaluator for the expression's gcd from \(N\) alone. Substituting the unknown prime into a valuation formula would assume the desired answer. Likewise, an explicit coefficient with \(\Theta(\sqrt N)\) bits cannot be called a short computation merely because its index has \(O(b)\) bits.

## Families and the precise guarantee

| Family or condition | Established conclusion | Limit of the conclusion |
|---|---|---|
| \(N=q^2\), with \(q\) prime | An exact integer square root recovers the factor in polynomial bit time. | Outside the usual distinct-prime RSA promise. |
| \(N=2p\) | Division by 2 recovers both factors. | Outside the usual odd-prime RSA promise. |
| \(q\le b^c+1\), fixed \(c\) | The terminal product is guaranteed to return \(q\) in polynomial time. | The small-factor promise is essential. |
| \(p-q\le2b^c\), fixed \(c\) | The terminal product contains \(q\); recovery is polynomial. | The recorded larger examples deliberately satisfy this promise. |
| \(k^2q\le p\le k^2q+2kb^c\) for some \(k\ge1\) | The product contains \(kq\); the algorithm need not know \(k\). | This condition does not cover all semiprimes. |
| \(p<4q\) | The first dyadic correction has gcd \(q\). | Efficient evaluation is an additional obligation. |
| Arbitrary semiprimes | Exact factorial and dyadic recovery identities hold. | Direct evaluation remains exponential in bit length. |
| A family claimed secure against all efficient classical methods | No such security theorem is proved here. | Failure of the tested methods is not a hardness proof. |

RSA's original construction uses a product of secret primes and connects factor knowledge with the private exponent [3]. The general RSA inversion problem and integer factorization are distinct problems in the usual reduction terminology [4]. This paper concerns factor recovery only. Shor's polynomial-time factorization theorem uses a quantum computational model [5]; it does not supply the requested classical evaluator. Polynomial-time primality testing [6] can check whether a supplied candidate is prime, but does not select the correct candidate from this modular relation.

## What an optimality claim would require

“Most optimized” requires a declared computational model, an algorithm class, a cost metric, and an input distribution or worst-case promise. The exact residue counts prove the size of a fully enumerated raw candidate relation. The terminal-window counterfamily proves failure of one specified window rule. Neither is a lower bound against all classical factoring algorithms. No global optimality theorem or comparison victory over general number field sieve methods is established by these experiments.

# 11. Reproduction, formal scope, and complete cost accounting

The fresh replay verifies the six files listed in the original checksum manifest, reproduces all exact fields of the original audit, and checks **1,501,715 assertions with zero failures**. It reproduces all five generated examples through 256 bits, including their factors, products, gap promises, window residues, and the successful first Fermat checks. Timings are regenerated and are not required to equal the archived timings.

The main replay is deterministic and uses the Python standard library. The optional generated-family replay additionally uses python-flint. It constructs only the documented close-factor inputs. Cached factorial and binomial tables in the audit are shared verification infrastructure, so the whole audit time is not a per-instance factoring benchmark.

The original Lean 4.19.0 arithmetic module contains **36 proved theorems and 3 definitions**, with all **39 public declarations** audited. It proves factorial recovery for all ordered semiprimes including squares; the exact terminal-window criterion; close-gap and small-factor promises; the balanced correction and upper-half selectors; local lift arithmetic; and seven numerical witnesses. Compiler and axiom-audit exit codes are zero, with warnings treated as errors. The observed dependencies are only the standard Lean foundations propext, Classical.choice, and Quot.sound.

This used the existing Mathlib v4.19.0 cache; a fresh Lake dependency build was not performed. Analytic asymptotics, local candidate cardinalities, full dyadic telescoping, the valuation/binary-digit identity, the polynomial-time reduction, and the infinite counterfamily remain paper proofs. Neither a general efficient evaluator nor cryptographic security is inferred from the formal components.

## The terminal-product ledger

For fixed \(c\ge1\), \(w=b^c\), the direct product has at most \(w+1\) terms. Under schoolbook integer arithmetic the following ledger is sufficient:

| Quantity | Cost or status |
|---|---|
| \(T_{\mathrm{build}}\) | Zero persistent precomputation for this evaluator. |
| \(T_{\mathrm{setup}}\) | Polynomial in \(b\): bit length, exact integer square root, width, and endpoints. |
| \(T_{\mathrm{online}}\) | \(O((w+1)b^2)+\operatorname{poly}(b)\), including modular products and the gcd. |
| \(T_{\mathrm{verify}}\) | Polynomial in \(b\) for exact division and product checking; primality verification can be charged separately if the semiprime promise is not trusted. |
| \(S_{\mathrm{index}}\) | Zero persistent index. |
| \(S_{\mathrm{peak}}\) | \(O(b+\log w)=O(b)\) arithmetic storage for fixed \(c\), excluding the independent audit's tables. |

Thus first-answer cost is \(T_{\mathrm{build}}+T_{\mathrm{setup}}+T_{\mathrm{online}}+T_{\mathrm{verify}}\). There is no hidden amortized preprocessing benefit in this evaluator. For any separate proposal with a reusable index and \(M\) uses, report \(T_{\mathrm{build}}/M\) as well as the unamortized first answer. The archived generated-example timings separately record generation/primality work and combined setup/evaluation; they do not separately measure every ledger component or peak memory. The table above is a theoretical bound, not a measurement.

## Coverage of the conversation requests

| Recovered request | Where this edition addresses it |
|---|---|
| Start with remainders modulo 1, 5, and other moduli | Section 2 gives exact counts and lift rules, including the general modulus. |
| Construct a sequence that recovers both factors | Sections 3–5 prove the factorial, dyadic, and binomial-gcd reductions. |
| Guarantee low-bit correctness and scale the method | Sections 2 and 9 give invariants and bounded checks; Sections 5–7 state cost and coverage limits. |
| Develop and apply a rigorous framework | Section 1 states the obligations; Sections 3–9 carry them out. |
| Prove a polynomial-time method | Section 6 proves promised-family bounds; Section 5 isolates the unresolved general evaluator. |
| Prove secure RSA-2048 families | Section 10 separates classified easy families from the unproved security request. |
| Prove polynomial-time RSA-2048 recovery before publication | No such proof was recovered or produced. This open obligation remains explicit. |

# 12. A bounded implementation for 2048-bit inputs

The [executable companion](../../code/factor-recovery/implementation/) implements the constructions with Python integers and an explicit work budget. It accepts any integer \(N\ge2\), including every 2048-bit integer, without assuming that the input is a semiprime. The default window width is \(w=b^2\), the multiplication budget is \(M=4,194,305\), and the largest expanded dyadic index is \(K=20,000\). Exact integer square roots, gcds, binomial coefficients, and modular inverses use the standard library [7, 8]. The recorded run used Python 3.12.16; the source requires Python 3.10 or later.

The top-level procedure handles even inputs and perfect squares, then evaluates the terminal window. If the window yields no proper divisor, it evaluates the affordable dyadic terms and their odd corrections. Every successful result is checked against
\[
1<q\le p<N,\qquad pq=N.
\]
These are verified integer factors. Their primality is not inferred from multiplication or the input's length. The status \(\texttt{UNRESOLVED}\) reports the outcome of the specified bounded evaluations. Only the directly recognized inputs 2 and 3 receive the status \(\texttt{PRIME}\).

## The scanned product and its budget

Define the requested lower endpoint and number of terms by
\[
L=\max(2,B-w),\qquad H=\max(0,B-L+1).
\]
The program visits the integers downward from \(B\). After \(t\) multiplications, where \(0\le t\le\min(H,M)\), its exact mathematical product is
\[
P_t=\prod_{i=0}^{t-1}(B-i),\qquad P_0=1.
\]
The accumulator satisfies
\[
R_0=1,\qquad R_{t+1}=R_t(B-t)\bmod N,
\qquad R_t=P_t\bmod N.
\]
The last equality follows by induction using compatibility of multiplication with reduction modulo \(N\). Consequently, every checkpoint gcd is exactly \(\gcd(N,P_t)\). The implementation never substitutes a nearby integer or a residue taken modulo an unrelated modulus.

Gcd checkpoints occur every 1,024 terms and at the final allowed term. A proper gcd can end the scan early. The report then records the actual interval \([B-t+1,B]\), not the unvisited requested interval. Its completeness flag means \(t=H\). Without a divisor, a complete scan reports \(\texttt{WINDOW\_EXHAUSTED}\); an incomplete scan reports \(\texttt{BUDGET\_EXHAUSTED}\). A zero budget evaluates the empty product and records no scanned endpoints. For a full 2048-bit quadratic window, \(H=2048^2+1=4,194,305=M\).

An arbitrary composite can produce a checkpoint gcd equal to \(N\). The program then checks the individual terms of the newly added batch. This refinement always contains a proper divisor: let the preceding checkpoint be \(s\), with \(\gcd(N,P_s)=1\), and suppose \(\gcd(N,P_t)=N\). Any prime divisor \(r\) of \(N\) divides the intervening batch product but not \(P_s\), so it divides some batch term \(j\). All scanned terms satisfy \(2\le j\le B<N\). Therefore
\[
1<r\le\gcd(N,j)\le j<N.
\]
At most one batch of additional individual gcds is needed before stopping. This argument establishes a proper integer split without assuming two prime factors. In the semiprime cases analyzed earlier, the window gcd is already confined to \(\{1,q\}\).

## Affordable selectors and compressed residue relations

The implementation expands \(A(n_j)\) only when \(n_j\le K\). For each larger odd index, the gcd of its explicit multiplier \(n_j\) with \(N\) can still be checked cheaply; the binomial part remains unevaluated. The reported product gcd includes only fully evaluated \(A(n_j)\) terms. A completeness flag and a count of skipped terms prevent this partial product from being identified with the full dyadic selector.

For a 2048-bit input, \(B\) has 1,024 bits, so the sequence with \(n_j>1\) has exactly 1,023 indices. Logarithmically many indices do not make the first binomial affordable. The cap \(K\) bounds an integer index, not its bit length. Setting it to zero disables all binomial expansions while retaining the explicit odd-multiplier checks.

The modular interface separately supplies the compact relation \(v=Nu^{-1}\bmod r^k\) and the next-digit lifts for bases 2 and 5, subject to \(r\nmid N\). It describes the relation and a small sample rather than enumerating all candidates. These functions faithfully express the modular construction; they do not provide the missing rule selecting the actual bounded integer factors.

![Selector evaluation coverage for the certified 2048-bit semiprime control described below. The full chain contains 1,023 nontrivial indices: 1,010 binomial terms remain symbolic and 13 are evaluated under the index cap of 20,000. The detail panel shows the transition at the cap. This is evaluation coverage, not a factoring success rate.](figures/2048-selector-budget.pdf){width=98%}

## An exact gap boundary at 2048 bits

Write \(G_w(N)=\gcd(N,\prod_{j=\max(2,B-w)}^B j)\) for the complete terminal-window gcd.

The window theorem gives a sharp numerical boundary on the balanced prime domain. Suppose \(q<p\) are 1024-bit primes and \(N=pq\) has 2048 bits. With \(w=2048^2\), the complete quadratic window satisfies
\[
\boxed{G_w(N)=q\quad\Longleftrightarrow\quad p-q\le8,388,610.}
\]
Since both primes are odd, the complementary condition is \(p-q\ge8,388,612\), under which \(G_w(N)=1\).

For the proof, equal factor lengths imply \(q\le B<2q\), so the only possible multiple of \(q\) in the window is \(q\) itself. Hence
\[
G_w(N)=q
\iff B\le q+w
\iff pq<(q+w+1)^2.
\]
Writing \(\Delta=p-q\) gives
\[
\Delta<2w+2+\frac{(w+1)^2}{q}.
\]
Here \(q\ge2^{1023}\) and \(w=2^{22}\), so the last fraction lies strictly between zero and one. Since \(\Delta\) is an integer, the inequality is equivalent to \(\Delta\le2w+2=8,388,610\). More generally the same integer cutoff holds whenever \(q\le B<2q\) and \((w+1)^2<q\). This classifies the terminal product; it does not classify the success of every stage of the program or of every factoring algorithm.

## Two distinct 2048-bit controls

The successful arithmetic control uses
\[
q_0=3\cdot2^{1022}+1,\qquad p_0=q_0+2,
\qquad N_0=q_0p_0.
\]
This product has 2048 bits. Because \(N_0=q_0^2+2q_0=(q_0+1)^2-1\), its integer square root is exactly \(q_0\). A width-zero window therefore contains one term and returns the exact split. This tests large-integer arithmetic and the extraction contract. It is not a prime-pair control: \(p_0=3(2^{1022}+1)\) is composite. A separate 2048-bit prime-square control tests the initial square-root branch.

The unsuccessful semiprime control has
\[
q_1=787423\cdot2^{1004}+1,\qquad
p_1=789223\cdot2^{1004}+1,
\qquad N_1=q_1p_1.
\]
Both factors are certified primes with 1,024 bits, and their product has 2,048 bits. For each \(r=k2^{1004}+1\), the verifier checks that \(k\) is odd, \(k<2^{1004}\), and
\[
3^{(r-1)/2}\equiv-1\pmod r.
\]
For completeness, this Proth certificate has an elementary proof. If a prime \(s\) divides \(r\), the order of 3 modulo \(s\) divides \(k2^{1004}\), but not \(k2^{1003}\). Since \(k\) is odd, the order is divisible by \(2^{1004}\). Thus \(s\equiv1\pmod{2^{1004}}\) and \(s\ge2^{1004}+1>\sqrt r\). A composite integer has a prime divisor at most its square root, which is a contradiction.

The factors satisfy \(p_1<2q_1\) and have gap \(1800\cdot2^{1004}\). The preceding exact cutoff therefore proves that the full quadratic window misses. The direct calculation confirms a window gcd of 1. It then evaluates 13 affordable dyadic terms, leaves 1,010 large terms symbolic, and returns \(\texttt{UNRESOLVED}\). The balanced-selector theorem nevertheless guarantees that the unevaluated first term has gcd \(q_1\). This makes the gap between a correct expression and its available evaluator concrete.

Known factors appear only in input construction, prime certificates, and result verification. The solver receives \(N\) and its declared resource settings, never the generating factors. These deliberately constructed controls are not samples from a random-key distribution.

## Regression record, timings, and reproduction

The implementation's separate regression suite has **20 passing tests**. It checks the dyadic recovery identity and terminal criterion on **1,124 semiprimes through 4,096**, including prime squares, and tests residue lifts, odd corrections, gcd saturation, truncated budgets, exact parsing, and JSON integer preservation. These tests complement the larger identity audit of Section 9; the two counts refer to different suites.

| Case | Binomial setting | Result | Window terms |
|---|---|---|---:|
| \(437=19\cdot23\) | Default | Verified split | 19 |
| \(657263=409\cdot1607\) | Disabled | Unresolved | 401 |
| The same 20-bit input | Default | Verified split by a dyadic selector | 401 |
| \(N_0\), width zero | Default | Verified integer split | 1 |
| \(q_1^2\) | Default | Verified equal factors | 0 |
| \(N_1\), full window | Default | Unresolved | 4,194,305 |

The [recorded implementation run](../../artifacts/factor-recovery/implementation/recorded-run.json) preserves the original observation: the full \(N_1\) attempt took **22.4059 seconds**, comprising approximately 22.3978 seconds in the window routine and 0.00725 seconds in the dyadic routine. It used 4,097 checkpoint gcds. A [separate publication replay](../../artifacts/factor-recovery/implementation/replay.json) checks **335 deterministic fields across six cases**, with all comparisons passing, and repeats the 20-test suite. Its full semiprime attempt took **22.5931 seconds**. The source is unchanged. These are individual measurements on the recorded environments, not a wall-clock guarantee or a random-input success estimate. The two records preserve exact agreement without replacing one timing with the other.

The cost report separates setup, online evaluation, and verification. Persistent build time and index size are zero. Peak memory was not measured and is explicitly null. Timers cover the solver, including any enabled progress callbacks, but exclude input reading, post-solve residue summaries, JSON formatting, and final output. Certificate construction and checking in the example harness precede the solver call and are outside its timing. No preprocessing benefit is amortized away.

From the implementation directory, the full example and test runs are:

```text
python run_examples.py --full --output new-results.json
python -m unittest -v test_factor_recovery.py
```

The [implementation guide](../../code/factor-recovery/implementation/README.md) documents input files, strict bit-length checking, budgets, exit codes, and JSON fields. Large integers exceeding \(2^{53}-1\) are serialized as decimal strings; the Python API retains integers.

The [formal scope](../../lean/projects/factor-recovery/README.md) distinguishes the existing selector theorems from the implementation arithmetic contracts and points to their compiler receipts. The implementation module adds **18 theorems and one definition** to the original 36 theorems and three definitions, giving **54 theorems and four definitions** at the implementation release. It proves streamed modular-product and gcd identities, reversal invariance, prefix-budget and completion bounds, proper-divisor extraction, existence of a proper probe in a saturated batch, the near-square width-zero result, and the generic and 2048-bit gap cutoffs. Both modules compile under Lean 4.19.0 with warnings treated as errors; the declaration inventory identifies the separate axiom audits. Section 13 adds twelve evaluator-limitation theorems, bringing the current companion to 66 theorems and four definitions.

These are arithmetic contracts. They do not verify Python's interpreter, parser, library implementation, or complete execution trace, and no bit-time bound is claimed to have been formalized. The paper, exact regression tests, and Lean declarations make complementary claims; none supplies the unresolved efficient evaluator of the large binomial gcd.

# 13. The missing evaluator: exact localization and restricted barriers

The requirement of a practical answer for every normally generated RSA-2048 modulus is stronger than the bounded implementation contract. This section identifies exactly which arithmetic operation remains unavailable, formalizes the failure of the published bounded stages under explicit size and separation hypotheses, and distinguishes restrictions on particular evaluation strategies from a lower bound for general factorization. The implementation and original measurements are unchanged.

## 13.1 The useful factor is confined to the first selector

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

## 13.2 Modular division is valid on this domain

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

## 13.3 A theorem covering every bounded probe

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

## 13.4 Expansion size, modular size, and expression depth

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

## 13.5 Exact carries and the scope of multiplicative barriers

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

## 13.6 Prior algorithms and the remaining obligation

The basic factorial-gcd selector is classical. Costa and Harvey [10] explicitly state it while reviewing the Pollard-Strassen approach. Their fast polynomial batching retains an \(N^{1/4+o(1)}\) scale. Harvey and Hittmeir [11] prove a different deterministic bound of \(N^{1/5+o(1)}\). These historical upper bounds show that recovering an exponent-one-quarter evaluator would not establish a new general factoring record. They are not lower bounds or wall-clock predictions.

With \(b=\operatorname{bitlength}(N)\), the corresponding leading growth terms are \(2^{b/4}\) and \(2^{b/5}\); at \(b=2048\), these are \(2^{512}\) and \(2^{409.6}\). Neither is polynomial in \(b\). The small width-\(b^2\) window has polynomial evaluation cost because it performs only polynomially many operations, but it lacks general coverage.

A related conditional development by Umans and Wang [12] makes coverage, efficient interval products, and efficient factorization of the covering integers separate hypotheses. Their exponent-one-sixth integer-factorization consequence depends on the Strong Prefactored Divisor Conjecture. It does not supply the missing evaluator here. This comparison reinforces the need to account for construction, evaluation, and extraction separately; it is not a claim about the absolute best bound as of publication.

On the balanced-semiprime promise, the function \(G(N)=\gcd(N,A(B))\) equals the smaller factor, so an efficient evaluator of \(G\) would itself solve the promised factoring problem. This does not establish that computing the entire residue \(A(B)\bmod N\) is polynomial-time equivalent in both directions. A practical solution must provide a uniform algorithm and a resource analysis for the selected output, without treating a compressed gcd or factorial as a free operation.

## 13.7 Verification record and scope

The new Lean module contains **12 theorems**, bringing the companion to **66 theorems, four definitions, and 70 audited public declarations**. It covers small-factorial and tail coprimality, the invertible denominator and gcd cancellation, generic window failure, all three bounded probe families, and the explicit 2048-bit specialization. It does not formalize the valuation count, expansion-size analysis, full Python semantics, or a general factoring complexity bound.

The independent finite audit examines every ordered odd prime pair \(q\le p<4q\) with \(pq\le65535\): **1,660 pairs**, including 53 squares. It checks **13,645** small-width cutoff cases and observes the predicted unresolved behavior in all **12,622** cases satisfying the failure hypotheses. These toy runs use widths zero through eight, selector cap \(\min(20,q-1)\), and a term budget of \(w+1\); they are not failures under the default cap of 20,000, which would evaluate the first selector on these small inputs. In total, **135,665 assertions** pass. These finite checks support the implementation correspondence; they do not replace the general Lean proofs. The [audit script](../../code/factor-recovery/verify_evaluation_limits.py), [exact record](../../artifacts/factor-recovery/evaluation-limits/toy-verification.json), and [formal receipt](../../artifacts/factor-recovery/evaluation-limits/lean-verification.json) accompany this section.

The contribution of this extension is a checked analysis of the current evaluator and a precise research obligation. General practical RSA-2048 recovery remains unestablished.

# 14. Paths forward

The general target is still an explicit factor-independent algorithm with a polynomial total bit-cost proof. The framework narrows useful next proposals to concrete obligations:

1. **Direct binomial-gcd evaluation.** Supply update rules for \(D(N,m)\) that use only \(N,m\), avoid the full coefficient, and bound all intermediate representation sizes and operations.
2. **Certified short localization.** Compute from \(N\) an interval or other explicitly manageable set that provably contains a multiple of \(q\) and excludes \(p\). A fixed terminal window has been ruled out; a new localization rule needs its own coverage proof.
3. **Compressed low-bit constraints.** Keep a polynomial-size description of the modular candidate relation and prove a polynomial-time extraction rule for the actual integer factors. Merely storing the relation as \(v=Nu^{-1}\bmod2^k\) is insufficient.

Each proposal should first face the complete small domain, the prime-power carry examples, and the terminal-window counterfamily, then receive a uniform cost analysis. Additional favorable examples cannot replace the missing extraction or evaluation theorem.


```{=latex}
\begingroup\small
```

# References

1. K. Soundararajan, *Bertrand's Postulate*, Stanford lecture notes. <https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf>. Used for Bertrand's theorem and prime-power factorial valuations. Equation (1) in the proof includes the necessary factor 2 before the second floor term; the preceding displayed proposition omits that factor.
2. A. Granville, *Arithmetic Properties of Binomial Coefficients*, introduction. <https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html>. Used for the classical Kummer carry interpretation.
3. R. L. Rivest, A. Shamir, and L. Adleman, “A Method for Obtaining Digital Signatures and Public-Key Cryptosystems,” *Communications of the ACM*, 21(2), 120–126, 1978. <https://people.csail.mit.edu/rivest/pubs/RSA78.pdf>.
4. A. Menezes, P. van Oorschot, and S. Vanstone, *Handbook of Applied Cryptography*, Chapter 3, CRC Press, 1996. <https://cacr.uwaterloo.ca/hac/about/chap3.pdf>. Definitions of polynomial reductions, factoring, and RSA inversion.
5. P. W. Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer,” *SIAM Journal on Computing*, 26(5), 1484–1509, 1997. <https://arxiv.org/abs/quant-ph/9508027>. DOI: <https://doi.org/10.1137/S0097539795293172>.
6. M. Agrawal, N. Kayal, and N. Saxena, “PRIMES is in P,” *Annals of Mathematics*, 160(2), 781–793, 2004. <https://annals.math.princeton.edu/2004/160-2/p12>.
7. Python Software Foundation, *Python 3.10 Library Reference: Mathematical Functions*. <https://docs.python.org/3.10/library/math.html>. Definitions of exact integer square roots, gcds, and binomial coefficients used by the implementation.
8. Python Software Foundation, *Python 3.10 Library Reference: Built-in Functions*. <https://docs.python.org/3.10/library/functions.html#pow>. Modular exponentiation and inverses under the stated coprimality condition.
9. National Institute of Standards and Technology, *Digital Signature Standard (DSS)*, FIPS 186-5, 2023, Appendix A.1.1. <https://doi.org/10.6028/NIST.FIPS.186-5>.
10. E. Costa and D. Harvey, "Faster deterministic integer factorization," *Mathematics of Computation*, 83, 339-345, 2014. <https://arxiv.org/abs/1201.2116>. DOI: <https://doi.org/10.1090/S0025-5718-2013-02707-X>.
11. D. Harvey and M. Hittmeir, "A log-log speedup for exponent one-fifth deterministic integer factorisation," preprint arXiv:2105.11105, 2021; published in *Mathematics of Computation*, 2022. <https://arxiv.org/abs/2105.11105>. DOI: <https://doi.org/10.1090/mcom/3708>.
12. C. Umans and S. Wang, "A Number-Theoretic Conjecture Implying Faster Algorithms for Polynomial Factorization and Integer Factorization," *ISAAC 2026*, LIPIcs 399, 59:1-59:17, 2026. <https://doi.org/10.4230/LIPIcs.ISAAC.2026.59>.

The application proofs, restrictions, and experiments are supplied in this edition and its preserved record. References support the stated classical background; they do not validate a new general factoring or security claim.

```{=latex}
\endgroup
```
