# Reversible Shapes and the Cost of Arithmetic Selection

**By Dom the Developer. Manuscript date: December 7, 2026.**

[Reading page](index.html) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Complete source](source.zip) · [Verification scope](verification.md)

Exact geometric representations of `N=pq`: a rational ellipse, a cone slice, a sphere in four-dimensional space, and an injective compact curve in five dimensions. The paper separates decoding a supplied point from finding the relevant point using N alone.

## Main findings

- The circle/ellipse and cone have exact inverses.
- A compact 5D torus curve has an explicit inverse, and its intersections with a fixed line correspond exactly to divisor pairs.
- Jacobi's classical four-square theorem gives `R4(N)=8(N+1+p+q)` for distinct odd prime factors. The exact count, or a certified approximation within a strict error of 16, determines the factor sum.
- The balanced smooth estimate `8(N+1+2 sqrt(N))` has exact deficit `8(sqrt(p)-sqrt(q))^2`. It meets that error threshold for only 36 of the 396 fixed small inputs.
- For the displayed energy at N=77, the points 7/2 and 11/2 are strict local minima of value 1. The derivative sign fails as a higher/lower rule on this same example.
- The compact 5D curve has length Theta(N) on `[2,sqrt(N)]`. This limits conclusions drawn from compactness or complete tracing; it is not a lower bound against every possible algorithm.

**No general fast selector, general factoring improvement, or RSA-2048 recovery is established.** The executable is a fixed small-input audit, with no external target or variable input-limit interface.

## Four directions and their actual status

| Direction | Work completed | Remaining obligation |
|---|---|---|
| Count approximation | Exact discrepancy and rounding threshold; 396-case audit | Efficient certified count evaluation |
| Global selection | Exact false minima, derivative-sign counterexample, arc-length bounds | A proved globally valid selection principle |
| Structural validation | 2,772 exact assertions and four numerical landscapes | A universal proof for any proposed method |
| Complete costs | Build/setup/query/verification and index/peak allocation record | A complete large-input complexity theorem |

## Certified small shapes across size

The [follow-up scaling study](experiments/scale-patterns/) constructs and checks 1,442 distinct supplied prime-pair points spanning 4–21 bits. All 8,652 certificate assertions and 32 ratio-deviation identities pass. Three additional figures show exact vertical rescaling, the effect of a capped prime sample, ratio-controlled families, and the corresponding three-dimensional cone. The [report](experiments/scale-patterns/report.md), [proof notes](experiments/scale-patterns/proof-notes.md), and [complete records](experiments/scale-patterns/results.json) distinguish these results from unknown-point discovery.

## Reproduce

Requires Python 3 with NumPy and Matplotlib, plus Tectonic or a working TeX Live installation with the packages declared in the manuscript. From this directory:

```sh
python code/bounded_checks.py
python code/make_summary.py
python code/draw_figures.py
tectonic paper.tex
```

The fixed audit reuses [the original 396-pair dataset](artifacts/geometric-checks.json). [Full results](artifacts/followup/results.json) and [interpretation](artifacts/followup/findings.md) distinguish exact checks from numerical grid observations. Timing fields vary by run; the reported timing scope and memory definitions must be retained.

The figures illustrate known small pairs. Supplied-point decoding tests do not discover factors. Numerical counts of grid minima are not certified counts of all continuous stationary points.

The published PDF was compiled with Tectonic. A standard TeX Live installation can instead run pdflatex twice on paper.tex. The generated experiment-summary.tex is included and can be refreshed with the second command above.

## Proof scope

The paper contains written proofs. Jacobi's theorem is a cited classical input. The [torus audit](artifacts/torus-audit.md) includes the complete additional counterexample and length proofs. No new Lean compilation or kernel verification is claimed; see [formalization scope](lean/README.md).

The [publication receipt](artifacts/publication-validation.json) records the final PDF page count, artifact hashes, and completed checks.

## Paths forward

Any proposed improvement must certify its count error or global selection rule, retain a clearly stated domain, and charge preprocessing, representation, precision, storage, and verification. The exact geometry is established; efficient arithmetic selection remains unresolved.
