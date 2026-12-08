# The missing selector in tent-fold factor recovery

**By Dom the Developer**

## Status and scope

The earlier fixed-schedule experiment recovered zero factors from ten freshly generated RSA-2048 moduli. Its shared-squaring evaluator was faster, but recovery remained unsuccessful. This continuation supplies mathematical proofs and exhaustive checks on six known small products. It contains no new large-modulus factor-recovery trial and no general factor-recovery implementation.

The results characterize the existing construction. They are not a general lower bound for factoring, and novelty in the literature has not been established.

Let N=pq, with p and q distinct odd primes. Define the folded remainder

$$
\rho_N(z)=\min(r,2N-r),\qquad r=z\bmod2N,
$$

and W_m(a)=rho_N(ma) on a=0,...,N. All complexity claims use b=bitlength(N), rather than the numerical size N.

## 1. Adaptive unit folds and collision normal form

For every m coprime to N,

$$
\gcd(W_m(a),N)=\gcd(a,N).
$$

Indeed, W_m(a) is congruent to either ma or -ma modulo N. Signs, multiples of N, and multiplication by a unit preserve the gcd.

Every valid inverse branch has the same property: W_m(x)=a implies mx congruent to plus or minus a modulo N.

Consequently, starting from a unit a_0, any adaptive succession of these forward or inverse operations remains in the unit class. The choice of each multiplier may depend on N and the entire earlier trajectory. Along the actual trajectory there are units U_t such that

$$a_t\equiv U_ta_0\pmod N.$$

The effective multiplier records the chosen unit multipliers, their inverses, and fold signs. Thus pairwise collisions have the exact normal forms

$$
\gcd(a_t-a_s,N)=\gcd(U_tU_s^{-1}-1,N),
$$

$$
\gcd(a_t+a_s,N)=\gcd(U_tU_s^{-1}+1,N).
$$

A successful geometric collision must therefore produce a unit ratio that agrees with a sign modulo exactly one prime factor, or has opposite signs at the two factors.

This does not show that a clever selector is impossible. It identifies what that selector must construct. Addition and subtraction can leave the unit class; the signed-gcd tests already use them.

Arbitrary invertible relabelings do not preserve this invariant. For example, x maps to x+1 modulo 15 is a bijection that sends the unit 2 to the nonunit 3. The theorem concerns the stated unit-fold operations, not every reversible geometry.

If the only multiplier is a power of 2, with forward/inverse branches and signs, the effective ratios remain signed integer powers of 2. The next theorem therefore also describes pairwise signed collisions within that restricted family.

## 2. Exact success density for the original depth mechanism

Write

$$r_p=\operatorname{ord}_p(2),\qquad r_q=\operatorname{ord}_q(2),$$

$$
a=\frac{r_p}{\gcd(r_p,2)},\qquad
c=\frac{r_q}{\gcd(r_q,2)},\qquad
M=\operatorname{lcm}(a,c),\qquad L=\operatorname{lcm}(r_p,r_q).
$$

Here c is used instead of b to avoid confusing an order parameter with the input bit length. Let eta be 1 when v_2(r_p) differs from v_2(r_q), and 0 otherwise.

For k uniformly distributed over the complete period 1,...,L, the exact probability of a proper gcd in either signed test is

$$
\boxed{
P_{\mathrm{depth}}=\frac1a+\frac1c-\frac{2-\eta/2}{M}.
}
$$

### Proof

The p-component satisfies 2^k congruent to plus or minus 1 exactly when a divides k. If r_p is odd, its sign is always plus; if r_p is even and k=at, its sign is (-1)^t. The same applies at q.

Exactly one component reaching a sign has density

$$\frac1a+\frac1c-\frac2M.$$

Both components reach a sign exactly at multiples of M. If both orders are odd, their signs are always the same. Otherwise L=2M, and the common sign events occur at M and 2M. At 2M both signs are plus. At M the signs are opposite precisely when the orders have different 2-adic valuations. This adds eta/(2M), proving the formula.

### Complete existence criterion

$$
\boxed{
P_{\mathrm{depth}}=0\quad\Longleftrightarrow\quad r_p=r_q.
}
$$

If eta=1 the opposite-sign contribution is positive. If eta=0, the probability equals (1/a-1/M)+(1/c-1/M), a sum of nonnegative terms. It vanishes exactly when a=c=M; equal 2-adic valuations then give equal orders.

Thus unequal orders guarantee that some successful depth exists, while equal orders prevent every depth from returning a proper signed gcd.

These orders are not provided by the fast fold evaluator. The theorem supplies a conditional characterization, not an efficient N-only selector. It also does not assign a probability to the earlier deterministic eighteen-depth schedule.

## 3. Uniformly chosen unit mirrors are extremely sparse in useful parameters

For g uniform among the units modulo N, let success mean that gcd(g-1,N) or gcd(g+1,N) is proper.

$$
\boxed{
P_{\mathrm{unit}}=
\frac{2(p+q)-10}{(p-1)(q-1)}.
}
$$

### Proof

The proper minus-gcd event has (q-2)+(p-2)=p+q-4 unit residues: one prime component is 1 and the other is a nonzero residue different from 1. The plus event has the same count. Their intersection consists of the two opposite-sign CRT classes. Inclusion-exclusion gives 2(p+q)-10.

Equivalently, the unsuccessful unit residues consist of (p-3)(q-3) classes with neither component equal to either sign, together with the two globally trivial classes.

### Bound for two 1024-bit factors

For p and q each having 1024 bits,

$$
\boxed{2^{-1022}<P_{\mathrm{unit}}<2^{-1021}.}
$$

To verify the constants, put A=2^1023 and B=2^1024-1. The function

$$f(p,q)=\frac{2(p+q)-10}{(p-1)(q-1)}$$

decreases in either argument for p,q at least 5. Hence f(B,B) <= f(p,q) <= f(A,A). Elementary multiplication gives

$$
f(B,B)>\frac4{B+1}=2^{-1022},
\qquad
f(A,A)<\frac4A=2^{-1021}.
$$

For independent uniform sampling with replacement, the expected number of draws is therefore

$$
\boxed{2^{1021}<\mathbb E[T]<2^{1022}.}
$$

This is a result about that sampling strategy, not a lower bound for a structured N-dependent selector or for all factoring algorithms. Powers of 2 need not be uniform over all units, so this probability must not be attached to the previous depth schedule.

If g is uniform among all residues and gcd(g,N) is also counted, the exact success count is 3(p+q)-12, giving probability [3(p+q)-12]/N. This changes the constant but preserves the order N^(-1/2) for balanced factors.

## 4. A linear factor-sum expression in the mean displacement

For odd unit multipliers, the established displacement identity is

$$
D(m,N)=\sum_{a=0}^N|W_m(a)-a|
=\frac{N^2+1-d_-^2-d_+^2}{3},
\qquad d_\pm=\gcd(m\pm1,N).
$$

Let the bar denote the arithmetic mean over all odd unit representatives below 2N, and put S=p+q. Then

$$
\boxed{\overline D_U(N)=\frac{N^2-2N-4S-7}{3}.}
$$

### Proof

Modulo p, the shifted squared gcd has average

$$
\frac{p^2+(p-2)}{p-1}=p+2.
$$

CRT makes the mean modulo N equal to

$$
\mathbb E[d_-^2]=(p+2)(q+2)=N+2S+4.
$$

Negation gives the same mean for d_+^2. Substitute both into the displacement identity.

Therefore, if this mean is supplied,

$$
\boxed{S=\frac{N^2-2N-7-3\overline D_U(N)}4.}
$$

The sum then determines p,q through the integer quadratic formula.

This is a factor-equivalent aggregate, not a fast evaluator. Its direct evaluation scans N candidate multipliers and tests unit membership, with conservative cost O(N*b^2). Supplying the totient is not an acceptable shortcut because the totient already determines S.

### The squared fixed-point average is not an independent equation

For F(m)=gcd(m-1,N)+gcd(m+1,N), the cross term has mean 9: its prime-component mean is [2p+(p-3)]/(p-1)=3, and CRT multiplies the two means.

Consequently,

$$
\boxed{\overline{F^2}_U=2N+4S+26,}
$$

and

$$
\boxed{3\overline D_U+\overline{F^2}_U=N^2+19.}
$$

Combining these two observables eliminates S. It does not give an additional independent equation that computes S from N.

## 5. The all-multiplier aggregate also closes onto a classical gcd sum

Let

$$
A(N)=\sum_{\substack{1\le m<2N\\m\ {\rm odd}}}D(m,N),
\qquad
G_2(N)=\sum_{a=1}^N\gcd(a,N)^2.
$$

Using the general odd-multiplier displacement formula and the fact that odd representatives and their shifts each cover all residues modulo N,

$$
\boxed{A(N)=\frac{2N^3+N-3G_2(N)}6.}
$$

Grouping the gcd-square sum by divisor class gives

$$
G_2(N)=(p-1)(q-1)+p^2(q-1)+q^2(p-1)+N^2,
$$

so

$$
\boxed{G_2(N)=N^2+3N+1+(N-1)S-S^2.}
$$

Hence

$$
S^2-(N-1)S+G_2(N)-(N^2+3N+1)=0.
$$

The discriminant is 5(N+1)^2-4G_2(N)=(N-1-2S)^2. For distinct odd-prime semiprimes N>=21, S is the smaller root. The exceptional N=15 takes the larger root; alternatively test both candidate sums.

This produces another factor-equivalent total. The known divisor grouping technique is classical; neither this identity nor a sum symbol establishes a fast evaluator.

## 6. Required approximation accuracy

Normalize the unit displacement mean by N^2:

$$
u=\frac{\overline D_U}{N^2}
=\frac13-\frac2{3N}-\frac{4S+7}{3N^2}.
$$

The factor-sum error transfer is exactly

$$
|\widehat S-S|=\frac{3N^2}{4}|\widehat u-u|.
$$

Because S is congruent to N+1 modulo 4, a certified sum error below 2 is sufficient for exact nearest-admissible-integer recovery. A sufficient normalized tolerance is therefore

$$
\boxed{|\widehat u-u|<\frac8{3N^2}.}
$$

This means roughly twice the input bit length in fractional precision under this normalization. That is polynomial storage. It does not prove that computing those bits is slow; it states the accuracy an evaluator must certify.

## 7. Exact bounded checks

The six products below were already known and small. Complete unit-residue counts and complete base-2 depth periods were enumerated. Integer cross-multiplication checked the predicted rational densities.

| N | Known p,q | Base-2 orders | Successful depths / period | Useful unit mirrors / units |
|---:|---|---|---|---|
| 35 | 5, 7 | 4, 3 | 7/12 | 14/24 |
| 77 | 7, 11 | 3, 10 | 13/30 | 26/60 |
| 143 | 11, 13 | 10, 12 | 19/60 | 38/120 |
| 323 | 17, 19 | 8, 18 | 23/72 | 62/288 |
| 2047 | 23, 89 | 11, 11 | 0/11 | 214/1936 |
| 10403 | 101, 103 | 100, 51 | 199/5100 | 398/10200 |

For the first three products, all odd multipliers and all N+1 grid points were also evaluated literally. The aggregate identities agreed exactly:

| N | All-multiplier displacement total | Gcd-square sum | Unit displacement mean | Grid points evaluated |
|---:|---:|---:|---|---:|
| 35 | 13500 | 1595 | 8800/24 | 1260 |
| 77 | 148588 | 7205 | 113920/60 | 6006 |
| 143 | 962904 | 23711 | 802400/120 | 20592 |

The complete grid checks cover 27,858 point evaluations. These small checks support arithmetic correctness; the proofs supply the general statements. No new RSA-2048 recovery benchmark was run in this continuation.

## 8. Final attempt: eliminate the totient normalization

For every odd N at least 3, define the unit squared-gcd mean

$$
H_2(N)=\frac{1}{\varphi(N)}\sum_{m\in U_N}\gcd(m-1,N)^2.
$$

An exact interchange of sums cancels the visible totient denominator:

$$
\boxed{H_2(N)=\sum_{d\mid N}\frac{J_2(d)}{\varphi(d)}
             =\sum_{d\mid N}\psi(d),}
$$

where

$$
J_2(d)=d^2\prod_{\ell\mid d,\ \ell\text{ prime}}(1-\ell^{-2}),
\qquad
\psi(d)=d\prod_{\ell\mid d,\ \ell\text{ prime}}(1+\ell^{-1}).
$$

**Proof.** Use the Jordan-totient identity
$g^2=\sum_{d\mid g}J_2(d)$ and interchange finite sums. For each divisor d of N,
the number of units m modulo N with m congruent to 1 modulo d is
$\varphi(N)/\varphi(d)$. Reduction from units modulo N to units modulo d is
surjective: this follows prime power by prime power and then from CRT.
Every fiber has the stated size. Consequently

$$
\sum_{m\in U_N}\gcd(m-1,N)^2
=\sum_{d\mid N}J_2(d)\frac{\varphi(N)}{\varphi(d)}.
$$

Divide by $\varphi(N)$ and use $J_2(d)/\varphi(d)=\psi(d)$.
Negation gives the same mean for the plus-shifted gcd, so

$$
\overline D_U(N)=\frac{N^2+1-2\sum_{d\mid N}\psi(d)}{3}.
$$

For N = pq with distinct odd primes, the remaining sum is

$$
1+(p+1)+(q+1)+(p+1)(q+1)=N+2(p+q)+4.
$$

Thus the simplification preserves exactly the factor-sum information that
still needs to be computed. It does not supply a fast evaluator.

There is also an exact expression using only an N-indexed range:

$$
H_2(N)=\sum_{d=1}^N\psi(d)
\left(\left\lfloor\frac Nd\right\rfloor
     -\left\lfloor\frac{N-1}{d}\right\rfloor\right).
$$

The floor difference is the indicator of d dividing N. This expression has
N candidate terms and nontrivial weights. Grouping by distinct quotients
has order sqrt(N) blocks and still requires the weighted block sums.
A linear floor-sum routine does not automatically handle the varying
denominator and these arithmetic weights. No polynomial-time reduction or
certified fast evaluator was obtained in the final attempt.

This is a precise unresolved computation, not a proof that every possible
evaluator is slow. The complete displacement proofs for both multiplier
parities and the final audit appear in [the paper](paper.pdf) and its
[LaTeX continuation](final_sections.tex).

## References and provenance

- Menezes, van Oorschot, and Vanstone, [Handbook of Applied Cryptography, Chapter 3](https://cacr.uwaterloo.ca/hac/about/chap3.pdf), for the classical modular-root and factor-recovery setting.
- L. Toth, [A Survey of Gcd-Sum Functions](https://cs.uwaterloo.ca/journals/JIS/VOL13/Toth/toth10.pdf), Journal of Integer Sequences 13 (2010), for classical divisor grouping and gcd-sum background.
- All small enumeration records for this continuation are in the accompanying JSON. The identities are proved above; these references are background, not claims that the exact geometric formulations originated in those sources.

## Paths forward

**Proved:** the adaptive unit-fold normal form, exact depth-density criterion, exact uniform-mirror count and 1024-bit-factor bounds, aggregate identities, dependency relation, sufficient precision target, and exact Jordan-totient/Dedekind-psi reduction.

**Checked:** complete small periods and residue counts for six products; 27,858 grid evaluations for the three aggregate examples. The preceding RSA-2048 result remains zero recovered factors out of ten under its fixed schedule.

**Open:** an actual N-only selector that efficiently concentrates on useful ratios, or an efficient evaluator of a factor-sensitive aggregate with the necessary exactness. Neither faster arithmetic, arbitrary mirror selection, nor combining dependent observables establishes that missing algorithm.
