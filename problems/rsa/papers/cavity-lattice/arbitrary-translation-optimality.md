# Arbitrary row translations cannot improve complete-period quadratic-image unions

Dom the Developer — December 12, 2026

This strengthens the companion [canonical-mask optimality theorem](canonical-mask-optimality.md) in the same PR. The scope is one shared mask containing all transformed **complete nondegenerate quadratic images**, with arbitrary row-dependent translations and sign changes, squarefree odd modulus, and a full-period cardinality objective. It is not a general factoring lower bound.

## Local overlap

For an odd prime l, let R be the squares including zero, S the nonsquares including zero, and chi the quadratic character extended by chi(0)=0. Both sets have size h=(l+1)/2. Their intersection at shift zero is {0}. For t nonzero,

    |R intersect (S+t)| = (l+3+chi(t)-chi(-t))/4.

Indeed the indicators are (1+chi(x)+1_{x=0})/2 and (1-chi(x-t)+1_{x=t})/2. Expanding their product and summing gives the displayed formula, since sum_x chi(x)chi(x-t)=-1. For completeness, count solutions of y^2=x(x-t): rewriting as (2x-t-2y)(2x-t+2y)=t^2 gives exactly l-1 solutions by choosing the first nonzero factor. The count also equals l+sum_x chi(x)chi(x-t).

The maximum overlap is attained at t=1: when chi(-1)=1 all nonzero shifts tie; when chi(-1)=-1 the square shifts maximize it. This value is at least the zero-shift overlap, even for l=3. Therefore any translate of R and any translate of S have union size at least

    u = |R union (S+1)| = (3l+chi(-1))/4.

This recovers the local canonical mask count used in the one-pivot construction and in Stănică, *Improved deterministic integer factorization by quadratic-image sieving*, arXiv:2611.06580.

## Theorem: simultaneous canonicalization

Let m be the product of distinct odd primes l_i. Fix any finite nonempty list of binary row patterns v_r, allowing repetitions. At coordinate i the row set T_{r,i} is an arbitrary translate of R_i if v_{r,i}=0 and of S_i if v_{r,i}=1. Let U be the union of the Cartesian products over the rows. Define C by replacing each T_{r,i} with R_i or S_i+1 according to its bit.

Then |U| >= |C|. In particular, the canonical translations minimize the union for **every fixed family of patterns**, even when translations are independently selected for each individual row, not just for each pattern.

Proof: replace all row sets in one coordinate i, leaving the other coordinates fixed. At a fixed point of the other coordinates let F be the rows whose other sets contain it. The fiber is the union of T_{r,i} for r in F. If F is empty, both fibers have size zero. If F has just one bit type, the old fiber has size at least h_i, and the new has size h_i. If F has both bit types, select one row of each type: the local overlap lemma gives old fiber size at least u_i, while the new size is exactly u_i. Sum these comparisons over the other coordinates. Repeat for every coordinate. This proves the inequality, and the canonical assignment itself attains equality. CRT realizes these choices by one integer translation per row modulo m.

## Corollary: unrestricted translations in the sign-only model

Suppose all l_i are 3 mod 4 and the original rows realize every square-class pattern. Each sign choice either preserves that row's pattern or flips all bits. Thus at least one representative of every antipodal pair occurs after reflection. Canonicalization applies to any such reflected family. The companion theorem then gives the exact lower bound

    ((l_max+1)/2) product_{i: l_i != l_max} ((3l_i-1)/4).

The existing largest-prime one-pivot construction attains it. Hence even arbitrary noncanonical translations combined with arbitrary joint sign selection cannot reduce this full-period union. No global affine stride of the cavity envelope is assumed or constructed. This does not resolve the polynomial floor stride barrier. The proof excludes incomplete quadratic images, arbitrary dilations, multiple masks, finite-window objectives and different coefficient selection algorithms.

## Independent finite illustration

For l=(3,7), take one row per antipodal pair. A common translation fixes the first row's shift to zero without changing union size; enumerate all shifts for the second row and all four sign choices.

```python
from itertools import product
from math import prod
ps = (3,7)
m = prod(ps)
R = {p:{x*x % p for x in range(p)} for p in ps}
S = {p:(set(range(p))-R[p])|{0} for p in ps}
def row(pattern, shifts):
    return {x for x in range(m)
            if all((x-c)%p in (S[p] if pattern>>i&1 else R[p])
                   for i,(p,c) in enumerate(zip(ps,shifts)))}
sizes = [len(row(a,(0,0)) | row(b,c))
         for a,b in product((0,3),(1,2))
         for c in product(range(3),range(7))]
assert len(sizes)==84 and min(sizes)==8
```

A separate bounded audit checked all 2,274 shifts across odd primes below 150 and all 84 cases above. A fresh RSA-280 count-only probe at m=5313 (primes 3,7,11,23) had 2,640 nondegenerate coefficient rows realizing all 16 patterns. The proved optimum is 960 residues per period; the three random row-wise sign/translation assignments tested each covered all 5,313 residues. This illustrates the theorem; random trials are not its proof. No target factor, end-to-end speedup, novel general factoring exponent, or publication priority is claimed.
