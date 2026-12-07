# The Geometry of Prime Pairs

## Reversible circles, triangles, and the selection problem

**By Dom the Developer — December 7, 2026**

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page and graphics](index.html) · [Source and graphics](source.zip) · [Exact verification](artifacts/verification.json) · [Lean source status](lean/README.md)

This publication preserves all four graphics from the original circle discussion and adds five figures: an equilateral triangle, a normalized parabola, a three-dimensional product surface, radius sensitivity and precision, and unwrapped radius/angle coordinates.

For a fixed constant K > 0, the main construction assigns every positive pair a radius computable directly from its product:

\[
r(N)=\frac{N}{N+K},\qquad
X=r(N)\frac{p^2-q^2}{p^2+q^2},\qquad
Y=r(N)\frac{2pq}{p^2+q^2}.
\]

The identity \(X^2+Y^2=r(N)^2<1\) keeps every finite pair inside one unit disk. The exact inverse is

\[
p=\sqrt{N(r+X)/Y},\qquad q=\sqrt{N(r-X)/Y}.
\]

The product determines the ring. The factor ratio determines the angle. **An efficient general algorithm that selects the prime point from N alone is not established.**

## Results and evidence

| Item | Scope |
| --- | --- |
| Circle radius, containment and exact inverse | Written proofs for all positive finite inputs |
| Right/equilateral triangle and normalized parabola | Written proofs and explicit inverse formulas |
| Product-only measurement rank | Rank at most one for differentiable features of pq; no factoring lower-bound claim |
| Balanced 2048-bit precision | Conditional decoding from a supplied, certified ratio estimate; no ratio evaluator |
| Small exact checks | 2,116/2,116 ordered prime pairs through 199 |
| Large arithmetic checks | 32/32 known-factor integer fixtures, products of 128–4096 bits; 12 exactly 2048 bits |
| Large-fixture primality/security | Not asserted; these are not keys or unknown-factor trials |
| Lean | 23 proof sources, source-only and uncompiled in this environment |

The large-fixture timings measure encoding, identity checks and inversion of points constructed from supplied factors. They are not factorization timings. The old and new disk radii are different quantities and must be paired with their respective inverses.

## Reproduce

The verifier uses the Python standard library. Plotting requires NumPy and Matplotlib. The paper uses pdfLaTeX and standard LaTeX packages; see `build-paper.sh`.

```bash
python code/verify_geometry.py
python code/prime_pair_circle.py
python code/prime_pair_product_rings.py
python code/make_new_figures.py
bash build-paper.sh
```

The saved fixture file contains the known input factors for complete reproducibility. Re-running the verifier refreshes its timing record; timing variation does not change the exact identity checks. Lean reproduction requires the pinned compiler and mathlib versions described in [lean/README.md](lean/README.md); no successful kernel run is claimed by this publication.

## Files

- `paper.tex`, `paper.pdf`: the illustrated manuscript.
- `figures/`: all original graphics plus five additional PNG/vector-PDF figures and their captions.
- `code/`: figure generators and exact verification on supplied inputs.
- `artifacts/verification.json`: machine-readable evidence and cost scope.
- `artifacts/fixtures.json`: deterministic known-input fixtures.
- `artifacts/selector_audit.md`: named selector counterexamples, the rank theorem, and guarded precision bounds.
- `lean/`: formal proof sources, axiom-audit commands, and explicit uncompiled status.
- `notes.md`: the earlier complete derivation retained with the publication.
- `source.zip`: source files and all graphics; the compiled paper is downloaded separately.

## Paths forward

The remaining target is a uniform N-only selector of the prime angle, ratio, or equivalent triangle parameter, with a correctness proof and total bit-complexity bound. The continuous balance point, nearest-prime rounding, and a divisibility-based monotone predicate fail in the precise ways documented in the audit. These counterexamples reject those rules only; they do not prove that every possible geometric method fails.

The coordinate theorems apply at arbitrary bit lengths, including 2048-bit semiprime inputs. A universal fast recovery theorem for unknown secure RSA-2048 factors has not been proved.
