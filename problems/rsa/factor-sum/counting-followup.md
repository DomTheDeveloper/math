# Prefix Counts and the Factor Sum

**Dom the Developer**

December 6, 2026

## Scope

This is a follow-up to *From Repeated Addition to the Factor Sum*. It preserves
the original article as a separate work and investigates exact ways to shorten
the non-coprime count. All statements below concern ordinary integer arithmetic.
The worked computations use only small, fixed examples.

The central results are an exact prefix-count identity, a residue-based decoder,
and a complete classification of when that decoder has a singleton remainder
sum. The classification uses the established theorem that every unit modulo
`m` is self-inverse exactly when `m` divides 24; Chebolu's exposition is cited
below. No novelty or priority claim is made for that theorem or for the
elementary identities. The result is not a polynomial-time factoring algorithm
and does not establish a cryptographic-scale factorization.

## 1. Definitions and the original count

Assume

\[
N=pq,\qquad p>q,\qquad p,q\text{ distinct primes},\qquad S=p+q.
\]

The repeated-addition argument establishes

\[
C(N)=\#\{1\le a\le N:\gcd(a,N)>1\}=p+q-1.
\]

Consequently,

\[
S=C(N)+1=N+1-\varphi(N),
\qquad
p,q=\frac{S\pm\sqrt{S^2-4N}}2.
\]

The count is defined from `N` alone. A direct implementation nevertheless makes
one gcd test per integer in the counting range. The question investigated here
is how much of that range can be removed while retaining exact recovery.

Define a prefix count for an integer `x >= 0`:

\[
B_N(x)=\#\{1\le a\le x:\gcd(a,N)>1\}.
\]

By inclusion-exclusion,

\[
B_N(x)=\left\lfloor\frac{x}{p}\right\rfloor
      +\left\lfloor\frac{x}{q}\right\rfloor
      -\left\lfloor\frac{x}{N}\right\rfloor.
\tag{1}
\]

Indeed, a non-coprime integer is a multiple of `p` or `q`, and their common
multiples are precisely multiples of `N`. In particular, for `0 <= x < N`,

\[
B_N(x)=\left\lfloor\frac{x}{p}\right\rfloor
      +\left\lfloor\frac{x}{q}\right\rfloor.
\tag{2}
\]

The formulas identify the exact count but do not give its fast public
evaluation, because the denominators `p` and `q` are hidden.

## 2. The prefix-and-remainder theorem

**Theorem 1.** Let `k >= 2` be an integer, and define

\[
B_k=B_N\!\left(\left\lfloor\frac Nk\right\rfloor\right),
\qquad r=p\bmod k,\qquad s=q\bmod k,
\]

with canonical remainders `0 <= r,s < k`. Then

\[
\boxed{
B_k=\left\lfloor\frac pk\right\rfloor
    +\left\lfloor\frac qk\right\rfloor,
\qquad
S=kB_k+r+s.
}
\tag{3}
\]

**Proof.** Since `k >= 2`, the prefix endpoint is below `N`, so (2) applies.
Nested integer division gives

\[
\left\lfloor\frac{\lfloor N/k\rfloor}{p}\right\rfloor
=\left\lfloor\frac{N}{kp}\right\rfloor
=\left\lfloor\frac qk\right\rfloor.
\]

The corresponding identity with `p` and `q` exchanged gives the first equality.
Writing `p=ku+r` and `q=kv+s` then gives `S=k(u+v)+r+s`. **QED.**

The product supplies the public constraint

\[
rs\equiv N\pmod k.
\tag{4}
\]

Thus the exact count through `floor(N/k)` places the sum in the interval

\[
\boxed{kB_k\le S\le kB_k+2k-2.}
\tag{5}
\]

There are at most `2k-1` integer possibilities before applying (4). If
`gcd(N,k)=1`, both remainders are nonzero, sharpening the lower bound to
`k B_k + 2`.

### A public residue decoder

Suppose `gcd(N,k)=1`. Let

\[
T_k(N)=
\left\{r+(Nr^{-1}\bmod k):
1\le r<k,\ \gcd(r,k)=1\right\},
\tag{6}
\]

where the parenthesized remainder is canonical. The true sum belongs to

\[
\boxed{\{kB_k+t:t\in T_k(N)\}.}
\tag{7}
\]

For each candidate `s`, the decoder checks whether `s^2-4N` is a nonnegative
perfect square `d^2`, whether `(s-d)/2` is an integer greater than one, and
whether the two resulting roots multiply to `N`. Under the distinct-semiprime
promise there is exactly one nontrivial unordered factor pair, so the true
factor sum is the unique surviving sum.

This is a conditional exact decoder: its uncomputed input is `B_k`.

## 3. Exact one-count formulas

For distinct odd primes, `k=2` has `r=s=1`, so

\[
\boxed{S=2(B_2+1).}
\tag{8}
\]

More generally, suppose `k >= 2`, `k` divides 24, and

\[
N\equiv-1\pmod k.
\]

Every unit modulo such a `k` is self-inverse. Hence

\[
s\equiv-r^{-1}\equiv-r\pmod k.
\]

Since both canonical residues lie in `1,...,k-1`, this implies `r+s=k`, and
Theorem 1 yields

\[
\boxed{
S=k\left(B_N\!\left(\left\lfloor\frac Nk\right\rfloor\right)+1\right).
}
\tag{9}
\]

The largest such modulus is 24. In particular,

\[
\boxed{
N\equiv23\pmod{24}
\quad\Longrightarrow\quad
S=24\left(B_N\!\left(\left\lfloor\frac N{24}\right\rfloor\right)+1\right).
}
\tag{10}
\]

### Example: 527

For `N=527`, we have `N mod 24 = 23` and `floor(N/24)=21`. Among the integers
`1,...,21`, exactly one has nontrivial gcd with 527: the integer 17. Thus

\[
B_{24}=1,\qquad S=24(1+1)=48.
\]

The discriminant is

\[
48^2-4(527)=196=14^2,
\]

and the factors are `(48+14)/2=31` and `(48-14)/2=17`.

Counting 21 positions instead of 527 is a concrete reduction for this literal
implementation. For growing `N`, division by the fixed constant 24 does not
change the exponential dependence on binary input length.

## 4. Exactly when is the residue sum unique?

**Theorem 2: scoped singleton classification.** Let `m >= 2` and
`gcd(n,m)=1`. Define `T_m(n)` by (6). Then

\[
\boxed{
|T_m(n)|=1
\quad\Longleftrightarrow\quad
m\mid24\ \text{and}\ n\equiv-1\pmod m.
}
\tag{11}
\]

When the set is a singleton, it is `{m}`.

**Proof.** Put `b=n mod m`, where `1 <= b < m`. The choices `r=1` and
`r=m-1` in (6) produce

\[
1+b\qquad\text{and}\qquad2m-1-b.
\]

If the set is a singleton, these values are equal. Thus `b=m-1`, and the common
value is `m`. For every unit `r`, equality of its canonical residue sum to `m`
now implies

\[
(-r^{-1}\bmod m)=m-r,
\]

so `r^{-1} == r (mod m)`, or `r^2 == 1 (mod m)`.

We recall the elementary classification of moduli with this property [1]. If
an odd prime `ell >= 5` divides `m`, the Chinese remainder theorem supplies a
unit equal to 2 modulo that prime power and 1 modulo the other prime powers.
Its square is not 1 modulo `ell`. The same construction modulo 9 rules out a
factor 9, since `2^2-1=3`. A unit congruent to 3 modulo the 2-power part rules
out a factor 16, since `3^2-1=8`. Therefore the only possible prime powers in
`m` are `2^a` with `a <= 3` and `3^b` with `b <= 1`, so `m` divides 24.

Conversely, every odd integer has square 1 modulo 8, and every integer not
divisible by 3 has square 1 modulo 3. Therefore every unit modulo a divisor of
24 is self-inverse. If additionally `n == -1 (mod m)`, the canonical partner
of `r` is `m-r`; all residue sums are `m`. **QED.**

**Scope of the conclusion.** This theorem classifies the sums admitted by
the local unit-product congruence alone. It does not prove that 24 is the best
modulus for general factoring, that larger moduli are useless, or that other
counting algorithms face a lower bound. Larger moduli can produce several
candidate sums, which can still be tested. Global product information can
eliminate candidates beyond this local congruence.

The classification of self-inverse units is established prior mathematics;
see Chebolu [1]. Its use here is a derived application to prefix counts.

## 5. Account for both counting and reconstruction

The straightforward implementation has two costs:

1. A direct prefix count uses `floor(N/k)` gcd tests.
2. Enumerating the residue construction (6) examines `k-1` residue positions,
   computes the inverses of units, and performs exact candidate checks.

Ignoring polynomial factors for bit arithmetic, these terms yield

\[
O(N/k+k)
\tag{12}
\]

work for this implementation. Balancing the terms chooses `k` near `sqrt(N)`
and gives order `sqrt(N)` work. Taking `k` very large shortens the prefix but
increases the explicit residue search. The construction therefore does not
turn the exact count into a polynomial-time algorithm.

This cost analysis is about the specified direct scan and explicit residue
enumeration. It is not a lower bound against implicit or algebraically
compressed evaluations of either component.

## 6. Other exact aggregation routes

### 6.1 Block counts and bounded discrepancy

For `0 <= L <= R < N`, write `w=R-L`. Equation (2) gives

\[
B_N(R)-B_N(L)
=\left\lfloor\frac Rp\right\rfloor-\left\lfloor\frac Lp\right\rfloor
+\left\lfloor\frac Rq\right\rfloor-\left\lfloor\frac Lq\right\rfloor.
\tag{13}
\]

Subtract `w(1/p+1/q)=wS/N`. Each pair of fractional parts contributes a
number strictly between -1 and 1. Hence

\[
\boxed{
\left|B_N(R)-B_N(L)-\frac{wS}{N}\right|<2.
}
\tag{14}
\]

For a prefix the error is one-sided:

\[
0\le\frac{xS}{N}-B_N(x)<2\qquad(0\le x<N).
\tag{15}
\]

An exact block count therefore restricts the factor sum. These inequalities
do not provide the count without the hidden denominators.

### 6.2 Summatory totients: an exact factorization-free route

Let

\[
\Phi(x)=\sum_{n=1}^{x}\varphi(n).
\]

Then `phi(N)=Phi(N)-Phi(N-1)`. The classical divisor identity
`sum_{d|n} phi(d)=n` gives

\[
\sum_{k=1}^{x}\Phi\!\left(\left\lfloor\frac xk\right\rfloor\right)
=\sum_{n=1}^{x}\sum_{d\mid n}\varphi(d)
=\frac{x(x+1)}2.
\]

Isolating the term `k=1` yields the exact recurrence

\[
\boxed{
\Phi(x)=\frac{x(x+1)}2-
\sum_{k=2}^{x}\Phi\!\left(\left\lfloor\frac xk\right\rfloor\right).
}
\tag{16}
\]

Equal floor quotients can be grouped and intermediate values reused. The
number of distinct quotients in one such sum is of order `sqrt(x)`, but that
observation alone does not bound the total recursive work or setup cost.

Brown [2] reports a summatory algorithm with soft-Theta `x^(2/3)` time and
soft-Theta `x^(1/3)` space, and a computation at `10^19`. Applying an exact
summatory algorithm at `N` and `N-1` is a genuine route to an individual
totient without supplied factors. That stated cost remains exponential in
the bit length of `N`. It also computes a much larger object than the one
local count sought here. Brown's algorithm was not implemented or benchmarked
in the toy validation accompanying this note.

### 6.3 Mobius inversion

The indicator identity

\[
\mathbf1_{\gcd(a,N)=1}
=\sum_{d\mid\gcd(a,N)}\mu(d)
\]

gives

\[
\#\{1\le a\le x:\gcd(a,N)=1\}
=\sum_{d\mid N}\mu(d)\left\lfloor\frac xd\right\rfloor.
\tag{17}
\]

For a distinct semiprime the divisor set is `{1,p,q,N}`. This compresses the
formal sum to four terms, but two of their denominators are the hidden
factors. Merely writing the divisor sum does not supply those denominators.
NIST records the associated standard divisor and inversion identities [3,4].

### 6.4 Block-product certificates

For `0 <= L < R <= N`, put

\[
G=\gcd\!\left(N,\prod_{a=L+1}^{R}a\right).
\]

If `G=1`, the block has no non-coprime entries. If `1<G<N`, a proper factor
has already been found. If `G=N`, the count is not determined: for example,
the blocks `1,...,11` and `1,...,77` both give gcd 77 with `N=77`, while their
non-coprime counts are respectively 2 and 17.

Fast polynomial and product methods are established tools for sharing work
across candidate checks. Their construction and evaluation must both be
counted. Harvey and Hittmeir [5] provide a rigorous deterministic factoring
bound of

\[
O\!\left(
\frac{N^{1/5}\log^{16/5}N}{(\log\log N)^{3/5}}
\right)
\]

bit operations, a useful documented comparison. This note neither implements
that algorithm nor asserts that it is the current practical record.

### 6.5 Why elementary sampling does not cheaply give the exact count

Let `a` be uniform on `1,...,N-1`, and set `Y=1` if `gcd(a,N)>1`, otherwise 0.
There are `S-2` successes in this range, so

\[
\delta=\mathbb P(Y=1)=\frac{S-2}{N-1}.
\]

For `m` independent samples with replacement, the unbiased estimate

\[
\widehat K=\frac{N-1}{m}\sum_{i=1}^{m}Y_i
\]

of `K=S-2` has variance

\[
\operatorname{Var}(\widehat K)
=\frac{(N-1)^2\delta(1-\delta)}m.
\tag{18}
\]

For balanced factors, meaning a fixed bound on `p/q`, this particular
estimator needs order `N^(3/2)` samples for a constant root-mean-square count
error. This follows from `delta=Theta(N^(-1/2))`. It is a statement about the
specified estimator, not all probabilistic methods. Moreover, a successful
non-coprime sample in `1,...,N-1` already has a proper gcd, so exact-count
estimation is an unnecessarily demanding objective for that elementary
sampling procedure.

## 7. Reproducible bounded validation

The accompanying `counting-check/verify.py` uses only Python's standard
library. Run:

```sh
python counting-check/verify.py
```

The script constructs all 276 unordered pairs of distinct odd primes below
100 and evaluates the prefix counts using only `N` and each selected modulus.
Known factors are used to audit the identities and recovered results.

| Check | Result |
| --- | ---: |
| Distinct odd-prime pairs below 100 | 276 |
| Prefix identities across ten moduli | 2,760 / 2,760 |
| Coprime-modulus candidate recoveries | 2,645 / 2,645 |
| Singleton candidate sets in that cohort | 854 |
| Largest candidate set in that cohort | 15 sums |
| Direct gcd tests in the cohort's prefix counts | 824,454 |
| Residue positions considered in coprime-modulus cases | 51,244 |

The ten moduli are `2,3,4,6,8,12,24,32,48,64`. The script also checks the
singleton criterion for every unit product class modulo each integer from 2
through 300: 27,397 cases. The self-inverse-unit moduli in that range are
exactly `2,3,4,6,8,12,24`.

The JSON receipt records the candidate histogram, exact operation counters,
toy examples, incidental runtime observations, and software version. The
additional four displayed examples use a further 42 prefix gcd tests, recorded
separately. No cryptographic challenge is included. Finite checks support the
implementation and examples; the proofs establish the general identities.

## Paths forward

The useful target is an exact public evaluator for `B_N(floor(N/k))` or an
implicit decoder for the remainder-sum set, with construction-inclusive cost
better than the direct `N/k + k` tradeoff. A proposed improvement should state
its admissible inputs, correctness proof, total bit cost, memory and reusable
precomputation. It should first be checked against the fixed toy cohort without
using the factors inside its counting or decoding function.

The strongest conclusion established here is exact shortened-count recovery
and a scoped classification of residue ambiguity. General fast factor
selection remains unresolved by this construction.

## References

1. Sunil K. Chebolu, *What is special about the divisors of 24?*, Mathematics
   Magazine 85(5), 2012, 366-372. [arXiv:1104.5052](https://arxiv.org/abs/1104.5052).
   The self-inverse-unit classification used in Theorem 2 is prior mathematics.
2. Lucas Augustus Brown, *Computation of the Totient Summatory Function*, 2025.
   [arXiv:2506.07386](https://arxiv.org/abs/2506.07386).
3. NIST Digital Library of Mathematical Functions,
   [Section 27.6: Divisor Sums](https://dlmf.nist.gov/27.6).
4. NIST Digital Library of Mathematical Functions,
   [Section 27.5: Inversion Formulas](https://dlmf.nist.gov/27.5).
5. David Harvey and Markus Hittmeir, *A log-log speedup for exponent one-fifth
   deterministic integer factorisation*, 2021 preprint; Mathematics of
   Computation. [arXiv:2105.11105](https://arxiv.org/abs/2105.11105),
   [DOI:10.1090/mcom/3708](https://doi.org/10.1090/mcom/3708).
