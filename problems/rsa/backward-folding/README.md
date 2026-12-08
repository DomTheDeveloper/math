# Backward Folding and the Cost of Factor Selection

by Dom the Developer

[Reading page](https://domthedeveloper.com/math/problems/rsa/backward-folding/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Complete source](source.zip) · [Code guide](code/README.md) · [Verification](verification.md)

## Final audit: unresolved factor recovery

The fixed-depth diagnostic recovered **0 factors from 10 freshly generated,
disposable RSA-2048 moduli**. Each modulus had 2048 bits and two distinct
1024-bit probable-prime factors; all outputs were retained. The evaluator
received only the moduli and a schedule fixed before generation: **18 depths
per modulus**, or **180 distinct modulus/depth pairs**. Every pair returned
both signed-power gcds equal to 1. The generator's factors are verification
witnesses, not recovered outputs.

Sharing repeated squarings produced identical results with a measured
**3.41× evaluator speedup**. The sum of ten per-modulus median batch times
fell from **0.867028788 s to 0.254038483 s**. Each batch covers all 18 depths;
these are sums of medians from three runs per modulus, not elapsed times of
contiguous single passes. The shared per-modulus construction is included in
the online timings. This is an evaluation improvement, with no demonstrated
improvement in factor recovery.

The final audit proves exact displacement, depth-density, adaptive collision,
and aggregate identities. A fast **N-only parameter selector or certified
factor-sensitive aggregate evaluator remains open**. No RSA break,
polynomial-time factoring algorithm, or improvement over GNFS is established.

[Final experiment report](rsa2048_fold_report.md) ·
[Full 2048-bit records](experiments/rsa2048_fold_results.json) ·
[Fixed protocol](experiments/final_protocol.json) ·
[Selector and aggregate proofs](fold_selection_theorems.md) ·
[Small exact checks](experiments/fold_selection_checks.json)

## Exact inverse

For odd $N$, positive depth $k$, and even $0\le A<N$, set
$h=(N+1)/2$ and $u=h^kA\bmod N$. The complete inverse is
$\{u,N-u\}$. Its schoolbook bit cost is $O(b^2(1+\ell))$, where
$b=\operatorname{bitlength}(N)$, $\ell=\operatorname{bitlength}(k)$.
Both branches preserve $\gcd(A,N)$.

## Exact global displacement and the remaining selector

For odd $N$ and $k\ge1$, let $d_\pm=\gcd(2^k\pm1,N)$. The exact
full-grid displacement is

$$
\mathcal D_k(N)=\frac{4N^2+6N+4-d_-^2-d_+^2}{12}.
$$

One modular power and two gcds evaluate this sum without enumerating the
$N+1$ grid points. The integer diagnostic $J_k=d_-^2+d_+^2-2$ distinguishes
zero signal, a proper signed gcd, and trivial collapse. Fast evaluation does
not select a useful depth. Equal component orders prevent every base-2 signed
separation; unequal orders guarantee existence, without an efficient N-only
construction. The displacement and squared fixed-point means contain the same
factor-sum information, and the final divisor-sum audit does not supply a fast
evaluator.

- [Finite-grid displacement figure](figures/final-displacement-grid.svg)
  ([PNG](figures/final-displacement-grid.png), [PDF](figures/final-displacement-grid.pdf)).
- [Recorded evaluator timings](figures/final-evaluation-timings.svg)
  ([PNG](figures/final-evaluation-timings.png), [PDF](figures/final-evaluation-timings.pdf)).
- [Two exact small-product success distributions](figures/final-depth-density.svg)
  ([PNG](figures/final-depth-density.png), [PDF](figures/final-depth-density.pdf)).

## Three routes

1. **Target selection.** Cross-depth sums and differences reduce to signed
   modular power tests. For $N=pq$ with distinct odd primes and a multiplier
   coprime to $N$, unequal prime-specific orders $r_p,r_q$ give the
   first separating gap $\min(r_p/\gcd(r_p,2),r_q/\gcd(r_q,2))$.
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

- [Final RSA-2048 diagnostic](experiments/rsa2048_fold_results.json): ten
  generated disposable moduli, 18 fixed depths each, zero recovered factors;
  all baseline/shared outputs agree. Separate checks verify 180 residues and
  40 forward/inverse round trips.
- [Final small audit](experiments/fold_selection_checks.json): six known small
  products, 5,285 complete-period depth evaluations, and 27,858 literal grid
  evaluations for three aggregate examples.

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

No factors were recovered from the ten generated RSA-2048 inputs. The older
inverse benchmark through **8192 bits** uses generic deterministic odd
denominators, with no semiprimality assertion; it measures inverse arithmetic.
It is distinct from the new **actual 2048-bit generated-modulus diagnostic**.
The successful factor-separation examples remain explicitly small.

## Rebuild

~~~sh
python verify_publication.py
python verify_final_results.py
python render_figures.py
python render_final_figures.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python package_source.py
~~~

Tectonic can replace the two `pdflatex` calls when installed. The
[code guide](code/README.md) separates frozen-record verification from a fresh
synthetic rerun and lists the required dependencies.

## Paths forward

**Proved:** inverses and gcd invariants; exact global displacement;
adaptive collision normal form; first-gap and complete-period density
classification; uniform-mirror counts; aggregate identities, dependence, and
sufficient accuracy bounds. These are scoped results, not universal factoring
lower bounds.

**Measured:** the original bounded checks and generic inverse arithmetic
through 8192 bits, plus the separate ten-modulus RSA-2048 diagnostic with
**0/10 recoveries** and a **3.41× evaluator speedup** on its fixed schedule.

**Open:** a uniform, efficient N-only selector for shifts, multipliers,
gaps, or factor intervals, or a fast certified factor-sensitive aggregate
evaluator. The component orders characterize success; their efficient recovery
is not supplied. **Status: unresolved.**
