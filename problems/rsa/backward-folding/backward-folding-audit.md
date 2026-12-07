# Backward Folding: Exact Inversion and the Factor-Selection Gap

**Dom the Developer**  
December 7, 2026

## Result and scope

The exact tent-fold map can be inverted efficiently on every fixed odd-denominator rational grid, including denominators of 2048, 4096, and 8192 bits. For a positive fold depth, every attainable output has exactly two grid preimages, or exactly one if the starting numerator's parity is specified.

This does not establish fast recovery of unknown prime factors from their product alone. The inverse preserves the greatest common divisor with the denominator. A target that leads to a nontrivial divisor already has that same nontrivial divisor in its own gcd with the denominator.

These are elementary written mathematical proofs, supported by independent finite checks and large-width arithmetic measurements. No novelty claim is made for the classical triangle-wave representation, no Lean verification is claimed, and the computations are not factorization benchmarks.

## 1. Definitions

Let

\[
T(x)=1-|2x-1|,\qquad 0\le x\le1.
\]

For a positive integer \(N\), an integer \(0\le a\le N\), and \(k\ge0\), define the integer numerator

\[
F_{N,k}(a)=N\,T^{\circ k}(a/N).
\]

The established direct formula is

\[
r=(2^ka)\bmod2N,\qquad F_{N,k}(a)=N-|N-r|.
\]

The residue is in \([0,2N)\). The exponentiation is modular; the integer \(2^k\) is never constructed.

One proof uses \(R(u)=1-|1-(u\bmod2)|\), for which \(T(R(u))=R(2u)\). Induction gives \(T^{\circ k}(x)=R(2^kx)\). The classical iterated triangle function is discussed in Telgarsky, Lemmas 3.10–3.11 [1]. The earlier publication [2] proves the rational-input formula and its bit bound.

## 2. Exact inverse theorem

**Theorem.** Let \(N\ge1\) be odd and \(k\ge1\). On the grid \(a\in\{0,\ldots,N\}\), the attainable output numerators are exactly

\[
E_N=\{0,2,4,\ldots,N-1\}.
\]

For \(A\in E_N\), set

\[
h=\frac{N+1}{2},\qquad u=(h^kA)\bmod N.
\]

Then the complete preimage set is

\[
\boxed{F_{N,k}^{-1}(A)=\{u,N-u\}.}
\]

There are exactly two distinct preimages, with opposite parity. For \(A=0\), these are \(0,N\). If \(k=0\), the original map is the identity and has the single preimage \(a=A\).

**Proof.** Because \(k\ge1\), the residue \(r=(2^ka)\bmod2N\) is even. Both \(r\) and \(2N-r\) are even, so \(F_{N,k}(a)\) is even. Since \(N\) is odd, its possible values lie in \(E_N\).

For an even target \(A\),

\[
F_{N,k}(a)=A
\iff
2^ka\equiv A\pmod{2N}
\ \text{or}\
2^ka\equiv-A\pmod{2N}.
\]

Dividing each congruence by two gives

\[
2^{k-1}a\equiv\pm A/2\pmod N.
\]

Since \(N\) is odd, \(2h\equiv1\pmod N\). Multiplication by \(h^{k-1}\) gives

\[
a\equiv\pm h^{k-1}(A/2)\equiv\pm h^kA\equiv\pm u\pmod N.
\]

For the middle congruence, use \(hA\equiv A/2\pmod N\), valid because \(A\) is even. All representatives in \([0,N]\) are precisely \(u,N-u\), including both endpoints when \(u=0\). Reversing the implications verifies that both are preimages. Their sum is odd, so they have opposite parity and cannot coincide. This also covers \(N=1\), whose only attainable target is zero. QED.

### Consequence: a permutation after specifying parity

The restriction \(F_{N,k}:E_N\to E_N\) is a permutation. On the odd-numerator set \(\{1,3,\ldots,N\}\), it is a bijection onto \(E_N\). To invert either restriction, choose the matching parity from the two-element preimage set.

The continuous map has many inverse branches, but there is no exponential list of surviving preimages on this fixed odd-denominator grid. A branch-explosion argument would be incorrect here.

## 3. Uniform cost of inversion

Let \(b=\operatorname{bitlength}(N)\) and \(\ell=\operatorname{bitlength}(k)\). Binary modular exponentiation computes \(h^k\bmod N\) using \(O(1+\ell)\) multiplications and reductions of \(O(b)\)-bit integers.

With schoolbook multiplication and division, the total bound is

\[
\boxed{O(b^2(1+\ell))\text{ bit operations},\qquad O(b+\ell)\text{ working bits}.}
\]

For \(k=2^b+1\), \(\ell=b+1\), so the bound becomes \(O(b^3)\) time and \(O(b)\) space. These statements apply to all valid odd denominators and attainable targets, not only measured fixtures.

For many targets with the same \(N,k\), the unit \(h^k\bmod N\) can be cached. After that setup, each additional inverse takes \(O(b^2)\) bit work and returns two \(O(b)\)-bit integers.

| Cost component | Bound or interpretation |
|---|---|
| \(T_{\rm build}\) | No input-specific index construction |
| \(T_{\rm setup}\) | \(O(b+\ell)\) for already encoded inputs and validation; optional cached modular power costs \(O(b^2(1+\ell))\) |
| \(T_{\rm online}\), uncached | \(O(b^2(1+\ell))\) |
| \(T_{\rm online}\), cached | \(O(b^2)\) per new target |
| \(T_{\rm verify}\) | Two forward evaluations, \(O(b^2(1+\ell))\) in total |
| \(S_{\rm index}\) | None required; optional cached unit uses \(O(b)\) bits |
| \(S_{\rm peak}\) | \(O(b+\ell)\) working bits |

The first answer includes setup. Cached-query costs do not erase that first-answer cost. Text parsing and formatting are separate from the stated integer-arithmetic kernel.

## 4. The gcd invariant holds backward as well as forward

**Theorem.** For odd \(N\) and every inverse pair above,

\[
\boxed{\gcd(A,N)=\gcd(u,N)=\gcd(N-u,N).}
\]

**Proof.** Since \(2h\equiv1\pmod N\), \(h^k\) is a unit modulo \(N\). Multiplication by a unit preserves gcd with \(N\). Thus \(u\equiv h^kA\pmod N\) implies \(\gcd(u,N)=\gcd(A,N)\). Negation also preserves gcd, so the other branch has the same gcd. QED.

Consequently:

- The target \(A=0\) yields only the endpoints \(0,N\).
- Every coprime target yields only coprime preimages, for every depth.
- A nontrivial gcd found in a preimage was already obtainable directly from the target.
- A chain consisting only of these forward folds, valid inverse steps, and global reflections preserves gcd at every step. Starting coprime, it never reaches a nontrivial divisor numerator.

For \(N=pq\) with distinct odd primes, suppose the image of the factor itself were supplied:

\[
A=F_{N,k}(p).
\]

The unique odd preimage then recovers \(p\) quickly. But the invariant already gives

\[
\gcd(A,N)=p.
\]

Thus generating this particular target from \(N\) alone is already the missing factor-discovery operation.

This is a theorem about the specified folds and their inverse branches. It is not a lower bound for arbitrary factoring algorithms. Combining different outputs through other arithmetic, including differences across different depths, introduces operations outside this invariant argument and requires a separate analysis.

## 5. Same-depth collisions are exactly global reflections

**Corollary.** For \(a,b\in[0,N]\),

\[
F_{N,k}(a)=F_{N,k}(b)
\iff
a\equiv b\pmod N\ \text{or}\ a\equiv-b\pmod N.
\]

**Proof.** Every output has precisely the two preimages characterized in Section 2. Conversely, those two preimages have the same image. QED.

Writing the two branches as \(u,v=N-u\),

\[
\gcd(u+v,N)=N,\qquad
\gcd(u-v,N)=\gcd(2u-N,N)=\gcd(A,N).
\]

So sums and differences of this one inverse pair produce no new nontrivial gcd.

Squaring the congruence and solving \(x^2\equiv y^2\pmod N\) would change the inverse problem: composite moduli can admit solutions beyond the two global signs. Such additional solutions do not follow from the tent inverse. The classical relation between nontrivial modular-square collisions and factoring is described in the Handbook of Applied Cryptography, Fact 3.18; the related square-root reduction is Fact 3.46 [3]. These are established equivalences, not an algorithm supplied by the present fold.

## 6. Exact small example

For \(N=35\), \(k=10\),

\[
2^{10}\equiv9\pmod{35},\qquad9^{-1}\equiv4\pmod{35}.
\]

The inverse is \(u=4A\bmod35\).

| Target \(A\) | All numerator preimages | Gcd of target with 35 | Gcd of each preimage with 35 |
|---:|---|---:|---:|
| 0 | 0, 35 | 35 | 35 |
| 2 | 8, 27 | 1 | 1 |
| 10 | 5, 30 | 5 | 5 |
| 14 | 14, 21 | 7 | 7 |

The factor-bearing targets 10 and 14 do not demonstrate discovery from the product alone: their gcds already disclose 5 and 7.

## 7. Uniform random targets do not gain a factor-finding advantage

Suppose \(N=pq\) for distinct odd primes, and choose \(A\) uniformly from the nonzero even targets \(\{2,4,\ldots,N-1\}\).

There are \((N-1)/2\) such targets. Exactly \((q-1)/2\) are divisible by \(p\), and exactly \((p-1)/2\) by \(q\). These sets are disjoint because no positive target below \(N\) is divisible by both. Therefore

\[
\boxed{
\Pr\bigl(1<\gcd(A,N)<N\bigr)=\frac{p+q-2}{pq-1}.
}
\]

The inverse preserves this event exactly. For balanced factors \(p,q=\Theta(\sqrt N)\), independent uniform trials therefore have expected count

\[
\frac{pq-1}{p+q-2}=\Theta(\sqrt N)=2^{\Theta(b)}.
\]

This is an exact analysis of this uniform-target experiment, not a universal lower bound for other target-selection rules or factoring algorithms.

## 8. Independent implementation checks

The small checker evaluates the literal integer recurrence

\[
a_{j+1}=2\min(a_j,N-a_j),
\]

without using the modular forward formula. It compares the complete preimage lists against the inverse implementation for every odd \(N\) from 1 through 201 and every depth from 1 through 20.

All checks passed:

- 206,040 forward grid points;
- 103,020 attainable-output cases;
- 103,020 unattainable odd-output cases;
- 206,040 inverse gcd checks;
- 103,020 opposite-parity checks;
- four small exact counts for the uniform-target probability formula.

The mathematical proofs supply the all-input guarantee. These finite checks independently validate the implementation and edge cases.

## 9. Large-width measurements

There are three deterministic SHAKE-derived odd denominators at each of 2048, 4096, and 8192 bits. No primality or semiprimality is asserted for those generic fixtures. Every target is \(A=2\), which is coprime to every odd denominator.

Each case has three timed calls. The central statistic is the median of the three case medians; the other statistic is the largest of those three case medians. Times are milliseconds on CPython 3.12.16, x86-64.

| Bits | \(k=10^{12}\), median | Largest case median | \(k=2^b+1\), median | Largest case median |
|---:|---:|---:|---:|---:|
| 2048 | 0.434442 | 0.522054 | 17.053499 | 18.439349 |
| 4096 | 1.566000 | 1.582335 | 125.064643 | 126.167398 |
| 8192 | 5.884823 | 5.913036 | 926.868384 | 939.536440 |

The audit made 54 timed inverse calls across 18 cases. It separately checked both preimages using the forward formula, yielding 36 forward checks and 36 gcd checks. There were also 36 repeated-result comparisons, 18 sum checks, 18 parity checks, and 36 range checks. All passed.

Each timed inverse call includes validation, computing \((N+1)/2\), modular exponentiation, multiplication and reduction, and ordering the two results. Fixture generation and verification are recorded separately. Both preimages remained coprime in every case.

These are inverse-map timings, not unknown-factor recovery times and not universal millisecond guarantees. The universal guarantee is the bit-complexity theorem.

## 10. Reproduction

The source package contains:

- benchmark_inverse_tent.py: the exact inverse function and large-width benchmark;
- check_small_inverse.py: independent exhaustive recurrence checks;
- inverse_results.json: full hexadecimal inputs and exact outputs, raw times, and verification data;
- inverse_summary.json and inverse_timings.csv: aggregate and tabular measurements;
- small_inverse_audit.json: small-check receipt;
- manifest.json: file sizes and SHA-256 hashes.

The code uses the Python standard library. From the extracted directory, run:

~~~sh
python check_small_inverse.py
python benchmark_inverse_tent.py
~~~

These commands overwrite the corresponding result files in the extracted directory. Exact outputs and check counts are reproducible; wall-clock measurements vary. Python's three-argument modular power is documented in [4].

## Paths forward

**SOLVED:** Exact inversion of the tent fold on every odd-denominator grid, the uniform polynomial bit bound, gcd preservation in both directions, and the complete same-depth collision characterization.

**MEASURED:** Successful independent finite-grid checks and large-width inverse computations through 8192 bits.

**OPEN:** A fast, uniformly correct rule that selects factor-bearing information from \(N\) alone. A possible mathematical specification is the exact interval predicate

\[
C_N(L,U)=\sum_{d=L}^U
\left(\left\lfloor N/d\right\rfloor-\left\lfloor(N-1)/d\right\rfloor\right).
\]

For a promised semiprime \(N=pq\), \(p\le q\), and \(2\le L\le U\le\lfloor\sqrt N\rfloor\), it equals \(1\) precisely when \(p\in[L,U]\). A polynomial-time evaluator for arbitrary such intervals would supply a polynomial-query route to factor recovery. Direct summation does not establish that cost. Computing the full-interval value alone gives the already-known answer \(1\), without locating \(p\).

Any candidate extension must account for preprocessing, first-answer cost, online queries, verification, stored information, and precision. A prime-pair index decoder must also account for converting prime ranks into numerical prime values, rather than treating that conversion as a free lookup.

This audit supplies no factorization runtime bound beating GNFS, because the missing factor-selection operation has not been supplied.

## References

1. M. Telgarsky, Benefits of depth in neural networks, COLT 2016, PMLR 49, 1517–1539. https://proceedings.mlr.press/v49/telgarsky16.html
2. Dom the Developer, Exact Folding at Cryptographic Bit Lengths, project publication, December 2026. https://domthedeveloper.com/math/problems/rsa/exact-folding/
3. A. Menezes, P. van Oorschot, S. Vanstone, Handbook of Applied Cryptography, Chapter 3, especially Facts 3.18 and 3.46. https://cacr.uwaterloo.ca/hac/about/chap3.pdf
4. Python documentation, built-in pow. https://docs.python.org/3/library/functions.html#pow
