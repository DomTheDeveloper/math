# Uniform Fourier discrepancy for squarehood CRT filters

Dom the Developer · December 14, 2026

**Scope.** A certified interval count for a specified squarefree auxiliary modulus, not a count of actual divisors. It does not recover a factor of RSA-280 or improve the complexity of general factoring. This note combines classical finite Fourier inversion, CRT and Weil's Kloosterman bound; no literature-priority claim is made.

## Theorem

Fix an integer N and a nonempty set P of distinct odd primes, none dividing N. Write M=product(P). For each l in P let R_l consist of residues x for which x²−N is a square modulo l, including zero. Write z_l for the number of roots of x²=N modulo l (zero or two), and set

    c_l = (l−1+z_l)/2,
    b_l = min(1,(ceil(sqrt(l))+z_l/2)/c_l),
    C = product_l c_l,
    D = min(1, bit_length(M) * product_l (b_l+(1−b_l)/l)).

Let A be the number of integers in any consecutive closed integer interval [L,U] that belong to every R_l. If U−L+1=kM+r, 0<=r<M, then

    k C + max(0, C−(M−r), ceil(C*r/M−C*D)) <= A
    A <= k C + min(r,C,floor(C*r/M+C*D)).

In particular, every interval of length r>M D within one period has at least one modular survivor. This conclusion is independent of the interval's location.

### Proof

Parameterize the modular hyperbola x²−y²=N by t=x+y, with t nonzero, so x=(t+N/t)/2. Every accepted x has two preimages except those satisfying x²=N, which have one. Consequently |R_l|=c_l. CRT gives exactly C distinct residues modulo M.

Let e_l(v)=exp(2πiv/l). For nonzero a modulo l,

    2 sum_{x in R_l} e_l(a x)
      = sum_{t != 0} e_l(a(t+N/t)/2)
        + sum_{x²=N} e_l(a x).

Both parameters of the first sum are nonzero, so its magnitude is bounded by 2 sqrt(l), by Weil's Kloosterman sum theorem. The second magnitude is at most z_l. Dividing by 2c_l and using the trivial bound 1 proves the local normalized Fourier bound b_l. See G. Harcos, [Weil's bound for Kloosterman sums, Theorem 1](https://www.renyi.hu/~gharcos/weil.pdf).

Let μ be uniform probability on the accepted CRT residues. The CRT decomposition x/M= sum_l (x_l * inverse(M/l mod l))/l modulo one expresses μ as a product measure in those coordinates. Its normalized finite Fourier transform therefore satisfies

    |μhat(h)| <= product_{l not dividing h} b_l.

For a circular consecutive interval I of r residues, Fourier inversion expresses μ(I)−r/M as a sum over the nonzero frequencies. For 1<=h<= (M−1)/2, the geometric sum of the interval indicator has magnitude at most 1/sin(πh/M) <= M/(2h), by concavity of sine on [0,π/2]. Pairing h with M−h and applying the triangle inequality gives

    |μ(I)−r/M| <= sum_{h=1}^{(M−1)/2} (1/h) product_{l not dividing h} b_l.

Set B=product_l b_l and w_l=1/b_l−1>=0. Expanding product_{l|h}(1+w_l) over divisors d of gcd(h,M), and setting w(d)=product_{l|d} w_l, the last bound equals

    B sum_{d|M} (w(d)/d) H_floor((M−1)/(2d)),

where H_0=0 and H_j is the j-th harmonic sum. Each harmonic sum here is at most bit_length(M), by partition into dyadic blocks, each having sum at most one. All summands are nonnegative. Factor the resulting divisor sum back into a product to obtain

    |μ(I)−r/M| <= bit_length(M) * B * product_l(1+w_l/l)
                 = bit_length(M) * product_l(b_l+(1−b_l)/l).

The trivial probability-difference bound 1 permits taking the minimum. Every complete period contributes exactly C. Multiplying the residual interval probability enclosure by C, taking the ceiling of the lower bound and the floor of the upper bound, and intersecting with the elementary bounds max(0,C−(M−r)) and min(r,C) proves the result. □

The proof also applies to an invertible affine reparameterization of the residue coordinate: a translation changes Fourier phases only and multiplication by a unit permutes nonzero local frequencies. No corresponding assertion is made here for arbitrary noninvertible strides or nonperiodic factor predicates.

## RSA-280 illustration

The companion script [fourier_discrepancy.py](fourier_discrepancy.py) computes the certificate using only integer and rational arithmetic. The public challenge is the RSA-280 entry in [challenges.txt](../../challenges.txt). Conditional on both factors having 464 bits, the domain for their half-sum has length about 2^456.674. Every true factor half-sum must survive the auxiliary predicates. The script uses initial consecutive odd primes; neither the unknown factors nor any derived secret information are provided.

| Auxiliary primes | Modulus bits | Certified full-domain survivor count (rounded log2 endpoints) |
|---:|---:|---:|
| 68 | 458 | 389.26213731025 to 389.26213731025 |
| 79 | 552 | 378.26577631948 to 378.26577631948 |
| 91 | 657 | 366.25894253091 to 366.25926052733 |
| 102 | 757 | lower bound zero; upper bound 403.98307367443 |

Identical displayed endpoints do **not** mean an exact count: the exact bounds are distinct integers printed by the companion script. For the 458-bit modulus the relative width (upper minus lower divided by upper) is below 3.4e-42. At that modulus every circular interval of integer length greater than M D (about 2^317.918) has a modular survivor. The 657-bit modulus exceeds the conditional search-domain width by about 200 bits, but both halves of that domain still have enormous positive certified lower counts. The 757-bit plan does not yield a positive lower bound; this is an inconclusive enclosure, not an exclusion.

The product evaluation avoids constructing CRT tuples, bucket histograms, polynomial floor strides, or a list of Fourier frequencies. Its work is measured by the supplied prime list and bit arithmetic, not by a unit-cost multiplication count independent of operand size.

This is a rigorous negative result about exclusion by these specified residue filters and an efficient enclosure for their counts. It is not an exact divisor count, a global factor selector, or evidence of superiority to GNFS or [Harvey–Hittmeir](https://arxiv.org/abs/2105.11105). No target factor was recovered. The bounds use a conditional equal-bit-width domain only, not a claim that the unknown factors have been located.

## Replay

Run `python3 fourier_discrepancy.py` in this directory. Python standard library only. It prints the exact integer count bounds, the rational discrepancy, and the candidate-domain assumptions for each plan. It also checks small complete CRT sets, circular intervals, and intervals crossing multiple periods using direct modular-hyperbola enumeration. These finite checks supplement the proof; they do not replace Weil's theorem.
