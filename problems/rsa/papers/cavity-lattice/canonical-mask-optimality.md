# Optimality of canonical sign-only shared masks

Dom the Developer — December 12, 2026

Companion to [One-pivot reflection](one-pivot-reflection.md). This is a restricted complete-period lower bound, not a lower bound on general factoring, on other translations, or on finite-window optimization.

## Theorem

For each i=1,...,k (k>=1), let A_i,B_i be finite sets of equal cardinality h_i>0. Write u_i=|A_i union B_i|, e_i=u_i-h_i; each exclusive part has cardinality e_i. For a binary pattern v let M_v be the Cartesian product of A_i (bit zero) or B_i (bit one). For every family C of at least 2^(k-1) patterns,

    |union_{v in C} M_v| >= (1-max_i(e_i/u_i)) product_i u_i.

Equality is attained by all patterns with bit j fixed to zero, where j maximizes e_j/u_j. In particular the bound is optimal even when C must contain one representative of each antipodal pair.

## Proof

It suffices to consider |C|=2^(k-1), by discarding extra patterns. Compress C in a coordinate by replacing each singleton 1-fiber by its corresponding singleton 0-fiber, leaving empty and double fibers unchanged. Cardinality is preserved. For any fixed point of the other product coordinates, examine the compatible fibers: if none is compatible the section is empty, and if any is double the section remains A_i union B_i. Otherwise the old section is one or both of A_i,B_i and the new section is A_i. Equal cardinalities imply that section size cannot increase. Summing shows that the union size cannot increase.

Repeat nontrivial compressions until none remains. Each strictly decreases the sum of the Hamming weights of all patterns, so the process terminates at a downset D of the same cardinality, whose union is no larger.

Choose independent uniform points in A_i union B_i. Set a forced-one bit exactly when the point lies in B_i minus A_i. A point is covered by D iff its forced-one pattern belongs to D: every compatible pattern contains its forced-one pattern, and downward closure permits setting all remaining bits to zero. These bits are independent with probabilities p_i=e_i/u_i. Thus the union fraction equals the product Bernoulli measure of D. Put p=max p_i<=1/2. Coupling the coordinates with common uniform random variables shows that the fraction is at least mu_p(D), the measure with all bit probabilities equal to p, because D is decreasing.

Here is the needed elementary biased-measure inequality. For an increasing family E, 0<p<=1/2 and r=log_2(1/p)>=1,

    mu_p(E) <= mu_(1/2)(E)^r.

Induct on dimension, with the dimension-zero case immediate. Let a<=b be the uniform measures of the two increasing slices. By induction mu_p(E)<=(1-p)a^r+p b^r. If b=0 the result holds; otherwise set t=a/b in [0,1]. The required inequality becomes 1+(2^r-1)t^r<=(1+t)^r. For t>0 the derivative of ((1+t)^r-1)/t^r is r*t^(-r-1)*(1-(1+t)^(r-1))<=0, so the function is at least its value 2^r-1 at t=1. At t=0 the inequality holds as equality.

Apply this inequality to the increasing complement of D, whose uniform measure is 1/2. Therefore mu_p(D)>=1-(1/2)^r=1-p. If p=0, all forced-one bits vanish and the zero pattern belongs to D, giving the same conclusion. Multiplication by product_i u_i proves the bound. The family fixing bit j to zero has union A_j times the other unions, of size h_j*product_{i!=j}u_i, attaining the bound. It contains one representative from every antipodal pair.

## Canonical reflection application

Take distinct primes ell_i=3 mod 4 and the canonical masks R_i (squares including zero) and 1+S_i (nonsquares including zero, shifted by one) of the preceding lemma and P. Stănică, [Improved deterministic integer factorization by quadratic-image sieving](https://arxiv.org/abs/2611.06580), 2026. By the one-pivot lemma, h_i=(ell_i+1)/2, u_i=(3*ell_i-1)/4, e_i=(ell_i-3)/4. The ratio e_i/u_i=(ell_i-3)/(3*ell_i-1) increases with ell_i.

A row reflection flips all square-class bits because -1 is nonsquare at every selected prime. If rows exhibit all 2^k patterns, any sign choice retains at least one representative of each antipodal pair. CRT identifies the common mask modulo m=product ell_i with a product-mask union. Its minimum complete-period cardinality is exactly

    ((ell_max+1)/2) product_{ell != ell_max} ((3*ell-1)/4).

This is the existing one-pivot construction at the largest prime. No joint, pattern-dependent choice of signs can improve the complete-period cardinality in this canonical single-mask model. Missing patterns, different translations or scales, multiple masks, and partial-period objectives are not settled by this theorem. It makes no claim about generating rows, collision recovery, or the general factoring exponent.

## Reproduction

This independent finite illustration enumerates every one of the 256 orientations of the eight antipodal pairs in each of two auxiliary moduli.

```python
from itertools import product
from math import prod
for primes in [(3,7,11,19),(7,11,19,23)]:
    m=prod(primes); k=len(primes); full=(1<<k)-1
    R=[{x*x%p for x in range(p)} for p in primes]
    S=[{(x+1)%p for x in range(p) if x==0 or x not in r}
       for p,r in zip(primes,R)]
    masks=[{x for x in range(m) if all(
        x%p in (S[i] if pat>>i&1 else R[i])
        for i,p in enumerate(primes))} for pat in range(1<<k)]
    minimum=min(len(set().union(*(masks[j^full if bit else j]
                     for j,bit in enumerate(bits))))
                for bits in product((0,1),repeat=1<<(k-1)))
    predicted=(max(primes)+1)//2 * prod((3*p-1)//4 for p in primes if p!=max(primes))
    assert minimum==predicted
    print(m, minimum)
```

Expected output: `4389 800` and `33649 6720`. The finite check is not the proof. No claim of external publication priority or a new factoring algorithm is made.
