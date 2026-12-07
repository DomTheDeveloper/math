# Backward Folding and the Cost of Factor Selection

by Dom the Developer

[Reading page](https://domthedeveloper.com/math/problems/rsa/backward-folding/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Complete source](source.zip) · [Code guide](code/README.md) · [Verification](verification.md)

## Exact inverse

For odd $N$, positive depth $k$, and even $0\le A<N$, set
$h=(N+1)/2$ and $u=h^kA\bmod N$. The complete inverse is
$\{u,N-u\}$. Its schoolbook bit cost is $O(b^2(1+\ell))$, where
$b=\operatorname{bitlength}(N)$, $\ell=\operatorname{bitlength}(k)$.
Both branches preserve $\gcd(A,N)$.

## Three routes

1. **Target selection.** Cross-depth sums and differences reduce to signed
   modular power tests. For $N=pq$ with distinct odd primes and a multiplier
   coprime to $N$, unequal prime-specific orders $r_p,r_q$ give the
   first separating gap is $\min(r_p/\gcd(r_p,2),r_q/\gcd(r_q,2))$.
   Equal orders prevent every separation in this family. The paper proves
   the 2047 obstruction, affine escapes, and changed-multiplier formulas.
2. **Complete cost.** Target construction, setup, candidates, verification,
   and storage are charged. Caching and consecutive modular halving are
   costed explicitly. A final inverse-then-gcd test can be replaced by a
   gcd on its supplied target, with identical outcomes.
3. **Validation.** All 276 pairs of odd primes 3 through 97 are retained.
   The original gap-32 budget separates 269. A separate follow-up matches
   the first-gap theorem on all 275 unequal-order pairs. The remaining pair
   has a proof of all-depth failure in this family.

## Evidence

- [Inverse measurements](experiments/inverse_summary.json): 18 cases,
  54 calls, and exact arithmetic through 8192 bits.
- [Independent grid checks](experiments/small_inverse_audit.json): 103,020
  attainable outputs and 206,040 gcd checks.
- [Depth comparisons](experiments/depth_comparison_summary.json):
  1,020,096 forward and 728,640 inverse depth pairs, each checking both
  signed identities; 42,224 complete-grid inverse/collision cases.
- [Multiplier and affine checks](experiments/multiplier_extension_results.json):
  137,224 inverse output cases, 191,712 gcd checks, and 52,800 affine identities.
- [Full small-product data](experiments/depth_comparison_results.json) and
  [large inverse outputs](experiments/inverse_results.json).

No unknown cryptographic factors were recovered. Large bit lengths describe
inverse arithmetic; the factor-separation examples are explicitly small.

## Rebuild

~~~sh
python verify_publication.py
python render_figures.py
tectonic paper.tex
python package_source.py
~~~

## Paths forward

**Proved:** inverses, invariants, cross-depth reduction, first-gap
classification, generalized multipliers, and scoped obstructions.

**Measured:** the finite checks and inverse arithmetic through 8192 bits.

**Open:** a uniform, efficient N-only selector for shifts, multipliers,
gaps, or factor intervals. The prime-specific orders characterize success;
their efficient recovery is not supplied.
