# Prime pairs in a circle: a radius computable from the product

**By Dom the Developer — December 7, 2026**

## Result and scope

The radius-design problem has an exact solution. A reversible encoding can put every positive prime pair inside one unit disk while making its radius and the corresponding full-circle circumference explicit functions of the product N alone.

This does not establish an efficient algorithm that recovers arbitrary unknown prime factors from N. The redesigned encoding puts the remaining factor-dependent quantity in the angular position. The constructions below distinguish a known curve from an efficiently selected prime point on that curve.

The proofs hold for all positive real p and q; primality is an additional arithmetic restriction. The finite computations validate the implementation on already-known small prime pairs. They are not unknown-factor recovery experiments, and no cryptographic target was factored.

## 1. Why the original radius still depends on the factor sum

Let N=pq, S=p+q, and s>0. The original square-to-disk construction is

\[
u=\frac{p-s}{p+s},\quad v=\frac{q-s}{q+s},\quad
X=u\sqrt{1-v^2/2},\quad Y=v\sqrt{1-u^2/2}.
\]

For its radius R, direct substitution gives

\[
1-R^2=\frac{16s^2N}{(N+sS+s^2)^2}
=\frac{16N}{(S+s+N/s)^2}.
\]

Thus, given the correct R,

\[
S=4\sqrt{\frac{N}{1-R^2}}-s-\frac Ns,
\qquad
p,q=\frac{S\pm\sqrt{S^2-4N}}2.
\]

At fixed N and s,

\[
\frac{\partial R^2}{\partial S}
=\frac{32N}{(S+s+N/s)^3}>0.
\]

Consequently, choosing a different finite positive scale s(N) does not make this radius constant along the entire positive-real product contour. This conclusion concerns this particular formula. It is not an impossibility proof for a fast N-only evaluator of the prime pair's radius.

The enclosing unit circle has circumference 2π. The concentric circle through a given factor point has circumference 2πR. Computing the latter supplies the same information as computing R.

The scale s=√N minimizes s+N/s and therefore maximizes the boundary gap 1−R² for a fixed pair. It improves the positioning of the points but does not remove dependence on S. In this scale the product contour becomes Y=−X. A continuous minimum of the radius occurs at p=q=√N; for nonsquare N this is not an integer factor pair.

## 2. A redesigned circle with an N-only radius

Choose any fixed positive rational constant K. The illustrations use K=289. Set

\[
r(N)=\frac{N}{N+K},
\]

and define

\[
\boxed{
X=r(N)\frac{p^2-q^2}{p^2+q^2},\qquad
Y=r(N)\frac{2pq}{p^2+q^2}.
}
\]

### Theorem 1: strict containment and known radius

For every positive finite pair p,q,

\[
X^2+Y^2=\left(\frac{N}{N+K}\right)^2<1,
\qquad Y>0.
\]

**Proof.** The elementary Pythagorean identity

\[
(p^2-q^2)^2+(2pq)^2=(p^2+q^2)^2
\]

gives X²+Y²=r². Positivity of N and K gives 0<r<1. The numerator and denominator defining Y are positive. ∎

Every positive pair is therefore inside the unit disk. Only its upper half is used. The product determines the concentric circle, and the factor ratio determines the position on it.

The associated full-circle quantities are

\[
\boxed{r(N)=\frac{N}{N+K}},\qquad
\boxed{C(N)=\frac{2\pi N}{N+K}},\qquad
\boxed{A(N)=\pi\left(\frac{N}{N+K}\right)^2}.
\]

The upper semicircular arc has length πr, while the full circumference is 2πr. These are quantities for the product ring, distinct from the unit disk's fixed outer boundary.

### Theorem 2: exact reversibility

Given a point in the image, let r=√(X²+Y²). Then

\[
N=\frac{Kr}{1-r},
\]

and

\[
\boxed{
p=\sqrt{N\frac{r+X}{Y}},\qquad
q=\sqrt{N\frac{r-X}{Y}}.
}
\]

**Proof.** Inverting r=N/(N+K) gives N=Kr/(1−r). Also

\[
\frac{r+X}{Y}
=\frac{(p^2+q^2)+(p^2-q^2)}{2pq}
=\frac pq,
\]

and (r−X)/Y=q/p. Multiplication by N=pq gives the squares p² and q²; their positive square roots recover the original pair. ∎

The encoding is injective on positive ordered pairs. Swapping p and q reflects the point across the vertical axis. For a fixed N the positive-real pairs trace the full open upper semicircle. If N is a product of two distinct primes, its two ordered prime points are mirror images. A prime square has one such point at the top.

For integer p,q and rational K, X and Y are rational. No exact real-number oracle is required for the coordinate identities. The numerators and denominators have bit lengths linear in the input bit lengths when K is fixed.

### What the angle represents

Write X=r cos θ and Y=r sin θ, with 0<θ<π. The half-angle identities give

\[
\tan(\theta/2)=q/p,
\qquad
\theta=2\arctan(q/p).
\]

Thus N identifies the ring, while the factor ratio identifies its angle. The circle's radius, circumference, area and constant curvature do not distinguish the points on that ring.

The top point (X,Y)=(0,r) is particularly instructive. It is rational when N and K are rational, yet its inverse is p=q=√N. For nonsquare N, selecting a rational point on the ring does not suffice to obtain integer factors.

## 3. An exact small example and a warning about the two maps

Take the known example p=17, q=13, N=221 and K=289. The new map has

\[
r=\frac{221}{221+289}=\frac{13}{30},\qquad
X=\frac{26}{229},\qquad
Y=\frac{2873}{6870}.
\]

The inverse gives

\[
221\frac{r+X}{Y}=289=17^2,\qquad
221\frac{r-X}{Y}=169=13^2.
\]

The known radius r=13/30 by itself does not select X and Y. The full curve is available from N, but these coordinates use the known prime pair in this illustration.

For the same pair, the original map with s=17 has radius R=2/15. These are different radii in different coordinate systems. The new value r=N/(N+K) cannot be substituted into the original radius-to-sum equation. Each radius must be used with the inverse of its own map.

## 4. Right and equilateral triangles

Let c>0, and define

\[
a=\frac{p}{p+q+c},\qquad
b=\frac{q}{p+q+c},\qquad
w=\frac{c}{p+q+c}.
\]

Then a,b,w>0 and a+b+w=1, so (a,b) lies strictly inside the right triangle with vertices (0,0), (1,0), (0,1).

The inverse and product equation are

\[
p=\frac{ca}{w},\quad q=\frac{cb}{w},\qquad
\boxed{ab=\frac{N}{c^2}(1-a-b)^2}.
\]

The equation of the curve is known from N. Its selected prime point is still unknown. The distance to the hypotenuse is w/√2, and

\[
p+q=c\left(\frac1w-1\right).
\]

Thus the appropriate height again encodes the factor sum.

An equilateral triangle with vertices (0,0), (1,0), (1/2,√3/2) is obtained by taking

\[
x=b+w/2,\qquad y=(\sqrt3/2)w.
\]

Its vertical height also depends on the factor sum. This affine change of coordinates supplies no additional arithmetic condition.

A further geometric simplification is possible for a graph tailored to a single N. Choose c=2√N, set T=a+b and D=a−b, and use 4ab=T²−D². The product equation becomes

\[
4ab=(1-a-b)^2,
\qquad
\boxed{T=(1+D^2)/2}.
\]

So the entire positive-real product contour is a fixed parabola inside the triangle, parameterized by −1<D<1. Its points have

\[
a=(1+D)^2/4,\quad b=(1-D)^2/4,\quad w=(1-D^2)/2,
\]

and inverse

\[
p=\sqrt N\frac{1+D}{1-D},\qquad
q=\sqrt N\frac{1-D}{1+D}.
\]

The parameter D=(√p−√q)/(√p+√q) retains the unknown imbalance. The fixed parabola makes the geometry simple; an efficient N-only way of selecting D has not been supplied.

## 5. Representation versus selection

Suppose an encoding E(p,q) and its decoder are computable in polynomial bit complexity, with polynomial-size exact representations or enough certified precision. Then finding E(p,q) from N for its prime pair and factoring N are polynomial-time equivalent problems:

1. Given the factors, evaluate E.
2. Given a procedure that selects the encoded factor point from N, apply the decoder.

This follows directly from the definition of polynomial-time reduction. It does not prove that fast factoring is impossible, and it does not rule out a useful geometric algorithm. It identifies the additional result needed: an efficient procedure to select the right point. Counting drawing operations or treating exact arbitrary real values as unit-cost inputs would not supply that result.

For a semiprime, the unordered prime pair is unique. The issue is efficient computation, not a failure of N to determine its factors.

## 6. Cost accounting

Let n=ceil(log2(N+1)), with fixed K.

| Stage | Established cost or status |
| --- | --- |
| Construct exact radius as the rational pair (N,N+K) | O(n) bit operations and O(n) bits of storage |
| Construct symbolic circumference 2πN/(N+K) | O(n) output size and elementary construction time |
| Approximate radius/circumference to b binary digits | Polynomial in n+b using ordinary arbitrary-precision arithmetic |
| Encode known factors as exact rational X,Y | Polynomial in n |
| Decode an exact valid factor point | Polynomial in n |
| Select the prime point from N alone | No efficient general algorithm established |
| Verify a candidate nontrivial pair by multiplication | O(n²) with elementary multiplication; faster multiplication can improve this |

For the geometry construction, T_build=0, T_setup=O(n), S_index=0, and S_peak=O(n) for the radius representation. T_online for selecting the prime point remains unresolved. The decode stage is polynomial and the multiplication verification stage is polynomial. These partial costs do not constitute a bound on the full factorization process.

The illustrative plot's finite list of already-known prime pairs is not an index that answers arbitrary factorization queries. Its cost must not be excluded if a future proposal relies on a precomputed index.

Near-boundary crowding is not an exponential-time lower bound. This exact rational encoding needs only O(n)-bit coordinate descriptions. The missing component is efficient selection of the correct coordinate, rather than merely its representability.

For comparison, standard GNFS has heuristic complexity L_N[1/3,(64/9)^(1/3)]. A 2026 primary working paper distinguishes this benchmark from multiple-number-field and precomputation variants, which can change constants. Nothing here proves a faster general factoring method or a new runtime bound for selecting prime points. [2]

## 7. Reproducible checks

The accompanying Python program generated the 46 primes through 199 and checked all 2,116 ordered pairs. All checks used exact rational arithmetic:

- 2,116/2,116 circle identities and strict containment checks passed.
- 2,116/2,116 circle inverse checks recovered the supplied pair exactly.
- 2,116/2,116 right-triangle inverse checks recovered the supplied pair exactly.
- There were 2,116 distinct exact encoded points and 1,081 distinct product radii.

These observations validate the implementation on that sample. The algebraic proofs establish the identities for all positive finite inputs. Neither the observations nor the proofs establish an N-only prime-point selector.

Outputs: `figures/prime_pair_product_rings.png`, `figures/prime_pair_shape_comparison.png`, `artifacts/initial_checks.json`. Reproduce with `python code/prime_pair_product_rings.py` using NumPy and Matplotlib.

## 8. Paths forward

The useful next mathematical target is a selector for an angular coordinate or for the triangle's parameter D. A candidate must be stated as an explicit N-only algorithm, must avoid using an unknown factor or the factor sum in its evaluation, and must include the cost of its required precision and precomputation.

A positive theorem would show that its selected point decodes to integers p,q>1 with pq=N for every promised semiprime, with a proven bound in n. A counterexample on a small known semiprime is enough to reject a proposed universal selector. On the positive-real product contour, minimizing p+q or the original radius, or maximizing the new circle's height, returns p=q=√N and therefore does not select the prime point for nonsquare semiprimes. Symmetry alone does not force an optimizer of an arbitrary objective to be balanced.

The prime-square case is already explicit: if N is a square under the semiprime promise, the prime point is (0,r(N)) and p=q=√N. The general nonsquare case remains open in this construction.

## Sources for complexity terminology and comparison

The coordinate formulas and proofs above are derived here using elementary algebra; no novelty claim is made for the underlying Pythagorean or barycentric identities.

1. A. Menezes, P. van Oorschot, S. Vanstone, *Handbook of Applied Cryptography*, chapter 3, definitions 3.1–3.2: polynomial reductions and computational equivalence. https://cacr.uwaterloo.ca/hac/about/chap3.pdf
2. K. Dvijotham et al., *Fan Factories: Multiple Number Fields in Factorization Factories and Batch NFS*, working paper, November 5, 2026: standard GNFS benchmark and distinctions between per-instance and precomputation costs. https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf
