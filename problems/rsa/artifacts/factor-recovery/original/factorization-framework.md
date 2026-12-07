# A framework for modular-sequence factorization

Date: December 6, 2026

## Outcome and scope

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

## 1. The framework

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
T_{\rm first}=T_{\rm build}+T_{\rm setup}+T_{\rm online}+T_{\rm verify}.
\]

Record stored-index size and peak memory as well. If preprocessing is amortized over \(M\) inputs, state \(M\) and charge \(T_{\rm build}/M\); an exponentially large table cannot silently become a uniform polynomial-time algorithm.

The framework classifies a proposal as proved on its stated family, disproved by a counterexample, verified only over a finite domain, or unresolved. These statuses must remain separate.

## 2. Starting from lower bits

Taking \(N\bmod1\) always gives zero. Repeatedly taking the same remainder gives no changing sequence unless an additional recurrence is defined. A natural precise version of the original idea is to increase the precision: \(N\bmod2^k\), or \(N\bmod5^k\).

### Binary product lifting

For odd \(N\), define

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

### Base five

When \(5\nmid N\), the corresponding count modulo \(5^k\) is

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

## 3. An exact expression that recovers the factors

For distinct primes,

\[
q\le B<p.
\]

Thus \(B!\) contains a multiple of \(q\), and no multiple of \(p\). For a prime square, \(B=q=p\), and \(B!\) contains exactly one factor \(q\). Consequently, in both cases,

\[
\boxed{\gcd(N,B!\bmod N)=q,\qquad p=N/q.}
\]

This proves recovery, but direct evaluation uses a number of multipliers exponential in \(b\).

### Halving the factorial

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

## 4. The sequence has an exact binary description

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

### A single selector suffices for balanced factors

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

## 5. The exact remaining computational operation

Define

\[
D(N,m)=\gcd\left(N,\binom{2m}{m}\right),
\qquad 1\le m\le\lfloor B/2\rfloor.
\]

A uniform polynomial-time evaluator of \(D\) gives a polynomial-time semiprime factoring algorithm:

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

### Why explicit expansion does not establish the desired complexity

Since the middle coefficient is the largest in its row,

\[
\frac{4^m}{2m+1}\le\binom{2m}{m}\le4^m.
\]

It therefore has \(\Theta(m)\) bits. For \(m\) comparable to \(\sqrt N\), merely writing that integer is exponential in \(b\).

This is a representation-specific obstruction. It does not prove that a direct modular or gcd evaluation must be slow. Similarly, a short expression or a logarithmic recursion depth does not establish a short evaluation: dense coefficients, distinct recursive branches, or expensive coefficient extraction still have to be counted.

## 6. A polynomial-time construction with an exact success criterion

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

### Proved sufficient promises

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

### Generated examples through 256 bits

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

## 7. Why a polynomial terminal window cannot be universal

### A concrete 20-bit failure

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

### Infinite counterfamily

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

### Why low-bit tests can mislead

For every semiprime below \(2^{16}\), \(b^2\) is large enough that the clipped interval starts at 2. Thus every tested \(b^2\)-window is the entire factorial product \(2,\ldots,B\).

It passed every small case for that elementary reason, and still failed at the 20-bit example. Passing progressively larger finite samples cannot substitute for proving how the work and coverage scale.

## 8. Other shortcuts settled by the framework

### Nonmonotonicity

For \(N=39=3\cdot13\), \(B=6\), the allowed indices \(m=1,2,3\) give

\[
\gcd(39,\binom21)=1,\quad
\gcd(39,\binom42)=3,\quad
\gcd(39,\binom63)=1.
\]

Ordinary binary search on the general binomial-gcd predicate is therefore invalid. On a separately certified range with \(m<q\), a monotone threshold can exist; the counterexample does not reject that restricted statement. Efficiently evaluating the threshold remains necessary.

### Higher prime powers

For \(N=159=3\cdot53\), \(m=6\), the coefficient is 924 and the gcd is 3. The first valuation term is zero:

\[
\lfloor12/3\rfloor-2\lfloor6/3\rfloor=0,
\]

but the \(3^2\) term is one. Any first-power-only criterion must prove the hypothesis \(q^2>2m\).

### Odd corrections

For \(N=9\), \(B=3\), the coefficient \(\binom21=2\) misses the factor. The required correction is \(A(3)=3\binom21=6\), whose gcd with 9 is 3.

### Equivalent product filters

Let \(m=\lfloor B/2\rfloor\). Splitting \(B!\) into its even and odd terms gives

\[
\prod_{j=m+1}^{B}j
=2^m\prod_{\substack{1\le j\le B\\j\ \mathrm{odd}}}j.
\]

For odd \(N\), these products have the same gcd with \(N\). Moving to the upper half is therefore equivalent to the full odd-prefix product up to a known unit; it does not establish a new asymptotic exponent.

Intersecting the two filters is invalid: for \(N=69\), \(B=8\), the upper-half product includes 6, but its odd subset \(5,7\) misses the factor 3.

### Binomial rows with top argument \(N\)

For \(1\le k<N\),

\[
k\binom Nk=N\binom{N-1}{k-1}.
\]

If \(\gcd(N,k)=1\), then \(N\mid\binom Nk\), so the coefficient gcd is \(N\), not a proper factor. If \(\gcd(N,k)>1\), that ordinary gcd already gives a proper factor.

The same reasoning for a top argument \(aN\) only permits this pruning when \(N\nmid k\). The exception cannot be dropped: \(\gcd(35,\binom{70}{35})=7\), whereas \(\gcd(35,35)=35\).

### Modular cancellation and CRT

The integer quotient \((2m)!/(m!)^2\) does not authorize an inverse of \(m!\bmod N\) when that denominator is a nonunit.

Nor may a CRT representative from unrelated small moduli be substituted merely because their product exceeds \(N\). For \(N=437\), \(C=\binom{20}{10}=184756\), and \(L=2310>N\),

\[
C\bmod L=2266,\quad
\gcd(437,C)=19,\quad
\gcd(437,2266)=1.
\]

The CRT representative encodes \(C\bmod L\), not \(C\bmod N\).

## 9. Verification record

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

## 10. Paths forward

The general target is still an explicit factor-independent algorithm with a polynomial total bit-cost proof. The framework narrows useful next proposals to concrete obligations:

1. **Direct binomial-gcd evaluation.** Supply update rules for \(D(N,m)\) that use only \(N,m\), avoid the full coefficient, and bound all intermediate representation sizes and operations.
2. **Certified short localization.** Compute from \(N\) an interval or other explicitly manageable set that provably contains a multiple of \(q\) and excludes \(p\). A fixed terminal window has been ruled out; a new localization rule needs its own coverage proof.
3. **Compressed low-bit constraints.** Keep a polynomial-size description of the modular candidate relation and prove a polynomial-time extraction rule for the actual integer factors. Merely storing the relation as \(v=Nu^{-1}\bmod2^k\) is insufficient.

Each proposal should first face the complete small domain, the prime-power carry examples, and the terminal-window counterfamily, then receive a uniform cost analysis. Additional favorable examples cannot replace the missing extraction or evaluation theorem.

## References

- K. Soundararajan, [Bertrand's Postulate](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf), Stanford lecture notes. Used for the classical prime-power valuation formula and Bertrand's theorem. The proof's displayed equation (1) includes the required factor 2 before the second floor term.
- Andrew Granville, [Arithmetic Properties of Binomial Coefficients: Introduction](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html). Used for the classical Kummer carry interpretation.

The application proofs, scope restrictions, and experimental results are supplied explicitly in this report and its accompanying programs.
