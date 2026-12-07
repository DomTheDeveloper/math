# Polynomial-Size Encodings and Exact HILO Extraction

**Dom the Developer · December 6, 2026**

Research supplement to [Selecting the Sawtooth](README.md).

**Status:** exact identities, elementary proofs, and fixed small verification; no polynomial-time evaluator, new factoring exponent, or cryptographic-scale computation has been established. The polynomial identity below is classical and underlies AKS primality testing [1]. This supplement formulates the HILO extraction targets and examines the cost of proposed shortcuts.

## 1. The target

Let $n=\lfloor\log_2N\rfloor+1$. Polynomial time means a uniform classical algorithm with total bit cost $n^{O(1)}$, including construction and extraction. For distinct primes $N=pq$, $p>q$, set $S=\lfloor\sqrt N\rfloor$ and

$$
D_N(B)=\mathbf1[q\le B],\qquad 0\le B\le S.
$$

This equals the main paper's floor-difference predicate. A polynomial-time evaluator for arbitrary public $B$ would locate $q$ with $O(n)$ binary-search queries. The endpoint bit $D_N(S)=1$ alone is already known. Square inputs can be recognized and factored by an exact integer square root before applying the distinct-prime constructions.

## 2. A compact circuit whose leading term contains the factors

In $(\mathbb Z/N\mathbb Z)[X]$, define

$$
P_N(X)=(1+X)^N-1-X^N.
$$

**Proposition 1.** For every composite $N$ with least prime divisor $q$, the first nonzero term is exactly $(N/q)X^q$, with canonical coefficients between 0 and $N-1$.

**Proof.** For $1\le k<q$, $k!$ is invertible modulo $N$. The identity

$$
k!\binom Nk=N(N-1)\cdots(N-k+1)
$$

implies $\binom Nk\equiv0\pmod N$. At $k=q$,

$$
\binom Nq=\frac Nq\binom{N-1}{q-1}.
$$

The second factor is $(-1)^{q-1}=1\pmod q$, also when $q=2$. Writing it as $1+tq$ gives $\binom Nq=N/q+tN\equiv N/q\pmod N$, which is nonzero. The endpoint terms have been subtracted. $\square$

For a distinct-prime semiprime the term is $pX^q$. For prime $N$, the polynomial is zero. The prime/composite identity and the coefficient at a prime divisor are classical [1]; no novelty is claimed for them.

It follows that

$$
\boxed{D_N(B)=1\iff P_N(X)\not\equiv0\pmod{N,X^{B+1}}.}
$$

Reduction modulo $X^{B+1}$ discards all higher degrees, retaining the first nonzero term exactly when $B\ge q$.

Repeated squaring builds a circuit for $P_N$ with $O(n)$ arithmetic gates and a polynomial-length description from $N$ alone. Scalar evaluation at any supplied $a\bmod N$ also has polynomial bit cost. Neither fact supplies the truncated identity test. An explicit truncated polynomial has $B+1$ coefficient positions, exponentially many in $n$ at $B\asymp\sqrt N$. That is a cost of the explicit representation, not a general lower bound.

| $N$ | First exponent | First coefficient | $P_N(1)\bmod N$ | $\gcd(N,P_N(1))$ |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 3 | 5 | 6 | 3 |
| 21 | 3 | 7 | 6 | 3 |
| 35 | 5 | 7 | 16 | 1 |
| 77 | 7 | 11 | 16 | 1 |
| 91 | 7 | 13 | 35 | 7 |
| 143 | 11 | 13 | 83 | 1 |
| 221 | 13 | 17 | 30 | 1 |

The failed gcds disprove a universal claim for this particular scalar rule, not for all extraction methods.

## 3. Differentiation and cyclic compression

Ordinary formal differentiation gives

$$
P_N'(X)=N\bigl((1+X)^{N-1}-X^{N-1}\bigr)=0\pmod N.
$$

All positive-order ordinary derivatives vanish. This is a finite-ring statement, not real-variable flatness. Hasse derivatives, defined by $D^{[k]}X^j=\binom jkX^{j-k}$, retain the coefficients:

$$
D^{[k]}P_N(0)=\binom Nk\pmod N,\qquad1\le k<N.
$$

The first informative order is the unknown $q$. Dividing by $k!$ modulo $N$ is invalid when that denominator is a nonunit; integer differentiation and division would need their own cost analysis.

Reduction modulo $X^r-1$ keeps only $r$ coefficients and is cheap for $r=\operatorname{poly}(n)$, but it adds together degrees congruent modulo $r$. It does not preserve an initial coefficient segment. At $N=221=17\cdot13$, $r=n=8$, the folded coefficients in ascending order are

$$
[199,14,58,58,14,199,186,186].
$$

Every entry is coprime to 221, while the original first nonzero coefficient is 17. Thus choosing $r=n$ and taking coefficientwise gcds is not universally sufficient. This does not rule out all quotient-based methods. AKS uses small quotient rings for primality [1], which does not provide the truncated extraction required here.

For general composites, even every scalar value may vanish. At $N=561=3\cdot11\cdot17$, Fermat's theorem modulo each prime and the Chinese remainder theorem give $a^{561}\equiv a$ for every $a$: $2,10,16$ all divide 560. Hence $P_{561}(a)=0$ for all residues, but its degree-3 coefficient is 187. This example is outside the distinct-semiprime promise.

## 4. A binomial sequence with exact plateaus

For distinct primes $N=pq$, $p>q$, and $0\le B\le S<p$, let

$$
F_N(B)=(-1)^B\binom{N-1}{B}\pmod N.
$$

**Proposition 2.** With $a=\lfloor B/q\rfloor$,

$$
F_N(B)\equiv1\pmod p,\qquad F_N(B)\equiv(-1)^a\binom{p-1}{a}\pmod q.
$$

**Proof.** In formal power series over $\mathbb F_q$,

$$
(1+X)^{pq-1}=\frac{(1+X^q)^p}{1+X}.
$$

The denominator has invertible constant term. Extract degree $B$ and multiply by $(-1)^B$ to obtain

$$
F_N(B)\equiv\sum_{j=0}^a(-1)^j\binom pj=(-1)^a\binom{p-1}{a}\pmod q.
$$

For odd $q$, $(-1)^{qj}=(-1)^j$; for $q=2$ the signs coincide modulo 2. The last equality follows from Pascal's identity. The same argument modulo $p$ has $\lfloor B/p\rfloor=0$ and gives 1. $\square$

The Chinese remainder theorem makes $F_N(B)$ constant on each $q$-length block while $B<p$. In particular,

$$
B<q\implies F_N(B)=1,
$$

$$
q\le B<2q,\ B<p\implies\gcd(N,F_N(B)-1)=p.
$$

In the second case, $a=1$ and $F_N(B)-1\equiv-p\not\equiv0\pmod q$, while it vanishes modulo $p$.

The residue can return to 1: at $N=115=23\cdot5$, it is 1 for $B=0,\ldots,4$, then 93 for $B=5,\ldots,9$, then 1 again at $B=10$. A single endpoint is not a monotone threshold test.

## 5. A halving chain repairs the endpoint failure

For $B>0$, retain the positive entries $b_j=\lfloor B/2^j\rfloor$. Define

$$
G_N(B)=\gcd\bigl(N,F_N(b_0)-1,F_N(b_1)-1,\ldots\bigr),\qquad G_N(0)=N.
$$

**Proposition 3.** For $0\le B\le S$,

$$
\boxed{G_N(B)=\begin{cases}N,&B<q,\\p,&B\ge q,\end{cases}\qquad D_N(B)=\mathbf1[G_N(B)<N].}
$$

**Proof.** Below $q$, every residue is 1. Otherwise the last halved bound at least $q$ belongs to $[q,2q-1]$ and its difference has gcd exactly $p$. Every other difference is divisible by $p$, because every bound is below $p$. The aggregate gcd is exactly $p$. $\square$

At $B=S$, $N/G_N(S)=q$. There are at most $n$ binomial queries. For $N=115$, bounds $[10,5,2,1]$ yield residues $[1,93,1,1]$ and aggregate gcd 23.

If $T_F(N,b)$ includes the complete cost of the residue and any input-dependent setup, the total cost is

$$
\sum_jT_F(N,b_j)+O(n\,\mathsf G(n)+\operatorname{poly}(n)),
$$

where $\mathsf G(n)$ bounds an $n$-bit gcd. A polynomial bound for $T_F$ would therefore imply polynomial-time factoring. No such evaluator has been supplied. This sufficient reduction does not establish a polynomial-time equivalence for all modular-binomial evaluations.

The modular binomial recurrence divides by the index, whose first nonunit occurs at $q$. Exact integer binomials avoid invalid division but at $B\asymp\sqrt N$ have $\Theta(\sqrt N\log N)$ bits. That explains the cost of the reference evaluator; it is not a lower bound on direct modular computation.

## 6. What would suffice for polynomial time

Any of the following, with a uniform construction and full bit-cost proof, would suffice:

1. A polynomial-time truncation test for $P_N$ modulo $(N,X^{B+1})$.
2. Polynomial total cost for the signed binomial residues in the halving chain.
3. A uniformly constructed polynomial-size modular arithmetic program returning $W_N$ with $1<\gcd(N,W_N)<N$.

Constants and their construction must be charged. Reducing each gate modulo $N$ means the enormous size of an exact factorial is not an automatic obstruction to a short modular program. A program that already contains the unknown factor, or needs exponential time to construct, does not meet the target.

For $R_m(x)=\prod_{j=1}^m(x+j)$, the identity $R_{2m}(x)=R_m(x)R_m(x+m)$ has logarithmic recursive depth but $2m-1$ expanded nodes when $m$ is a power of two. Distinct offsets do not become shared evaluations merely because the template is short. This counts that implementation, not every possible circuit.

Full symbolic compression of $\prod_{j=1}^m(X+j)$ in a constant-free, division-free integer circuit touches the unproved $\tau$-conjecture: its $m$ distinct integer roots would conditionally force size at least $m^{1/c}-1$ [2]. This does not directly constrain a modulus-dependent scalar residue or the compact $P_N$ circuit over a different ring.

## 7. Shrinking an exponent does not establish polynomial time

Bounds $C_k2^{n/k}$ for every fixed $k$ do not imply polynomial time without controlling the growth of $C_k$. For example,

$$
2^{\sqrt n}\le2^{k/4}2^{n/k}
$$

for all positive $n,k$, since $(\sqrt n-k/2)^2\ge0$, yet $2^{\sqrt n}$ eventually exceeds every fixed polynomial.

A sufficient stronger statement would be a uniform algorithm with

$$
T(N,k)\le\operatorname{poly}(n,k)N^{1/k}
$$

for all relevant $N,k$, including all overhead. Choosing $k=n$ then gives polynomial time because $N^{1/n}<2$. This supplement proves no such bound.

Rudich and Rousseau's current repository states a deterministic machine with bounds $C_k2^{\lfloor n/k\rfloor}$ for each fixed $k$, with uncomputed, enormous constants [3]. We have read its theorem statement and summary, not replayed its formal development. The stated rate alone does not give a polynomial guarantee. The main companion's historical one-fifth comparison is not a ranking of every current subexponential claim.

## 8. Verification

The [standard-library verifier](experiment/verify_polynomial_targets.py) accepts no target input. It uses the 136 pairs of the 17 primes through 59, maximum $N=3127$, and all 3,045 relevant bounds. It also checks every $2\le N\le512$ for Proposition 1, the cyclic-fold counterexample, and the separate $N=561$ example. The [results](experiment/polynomial_targets_results.json) give counts and examples.

These are finite identity checks, not scaling benchmarks. The proofs above establish the all-input identities. This supplement adds no Lean theorem and leaves the main companion's stated formal scope unchanged.

```bash
python experiment/verify_polynomial_targets.py
```

## References

1. Agrawal, Kayal, and Saxena, *PRIMES is in P*, Annals of Mathematics 160 (2004), 781–793. [Publisher](https://annals.math.princeton.edu/2004/160-2/p12); [author-hosted version](https://www.cse.iitk.ac.in/users/manindra/algebra/primality_v6.pdf), Lemma 2.1 and quotient-ring discussion.
2. Bürgisser, *On defining integers in the counting hierarchy and proving lower bounds in algebraic complexity*, ECCC TR06-113 (2006). [Primary PDF](https://eccc.weizmann.ac.il/report/2006/113/download/), printed page 2.
3. Rudich and Rousseau, *Subexponential Deterministic Factoring*, [public source repository](https://github.com/IsaacRudich/SubexponentialDeterministicFactoring), consulted December 6, 2026. Cited for the stated theorem and its quantifiers, without an independent replay claim.

## Paths forward

The remaining target is an operation with polynomial bit cost that extracts the first nonzero coefficient information, or evaluates the binomial residues without traversing the hidden factor-length interval. It must preserve the exact threshold on every promised input and account for construction as well as extraction. These identities sharpen that target; they do not yet achieve it.
