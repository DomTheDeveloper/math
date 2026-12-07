# Proof and verification record

**Dom the Developer** · December 7, 2026

[Paper](paper.pdf) · [Exact report](verification.json) · [Fixed verifier](verify_certified.py) · [Release manifest](publication_manifest.json)

## What was proved

The [area audit](area_audit.md) supplies written proofs of the full \(\sqrt N\) area-error allowance, preserved rank, exact error transfer, strict factor intervals, refined radii, normalized precision, representation costs, and restricted sharpness of the particular ceiling rule. It includes the general rational-error enclosure and all small-input cases.

The [perimeter audit](reduction_audit.md) proves the excess bound \(0<R-h\le1/6\), its six equality cases, the rational \(23/12\) error budget with the exact tie convention, the separate integer error-\(2\) protocol, wider-error candidate counts, and uniform approximation equivalence. Its balanced-factor corollary proves \(R-h<1/1024\) under the stated factor-size promise.

The [complexity audit](gnfs_audit.md) verifies the source qualifications and separates complete evaluator cost from conditional postprocessing, heuristic NFS bounds from lower bounds, and universal bit complexity from a finite-size runtime claim. The external prime-count bounds are the published Rosser–Schoenfeld inequalities cited in the paper. They are not proved by the finite verifier.

These are mathematical arguments and independent manuscript checks. No new Lean or other proof-assistant formalization is claimed. A supplied or mathematically guaranteed accuracy promise is not a demonstrated inexpensive tester of accuracy from \(N\) alone.

## Exact bounded controls

The verifier accepts **no arguments**. Its domain is the same **276 supplied pairs of distinct odd primes through 97** used across all categories; the largest supplied product is **8633**. Factors and ranks are known fixtures. Integer arithmetic and `fractions.Fraction` provide exact comparisons; no floating-point calculation enters the checks.

| Category | Controls |
| --- | ---: |
| Lower and upper rank-margin endpoints | 552 |
| Full irrational area endpoint, radius \(n/2\) | 276 |
| Full irrational area endpoint, radius \(\max\{2,n/5\}\) | 276 |
| Scaled irrational endpoint bounds | 1,104 |
| Rational floor-based area perturbations | 1,380 |
| Open-interval integer and odd counts | 2,760 |
| Sharp perimeter-excess bounds | 276 |
| Height-lattice tie conventions | 552 |
| Rational perimeter-error endpoints | 552 |
| Admissible integer perimeter outputs | 1,104 |
| Excluded neighboring integer outputs | 552 |
| General perimeter-error intervals | 4,416 |

All declared controls passed. These category counts are not extra distinct targets, statistical success rates, timings, or proofs for larger inputs.

### Full radical endpoints without approximation

For a positive target radius \(A\), the worst positive area endpoint is below \(A\) exactly when

\[
\frac{q\sqrt N}{2bp-\sqrt N}<A
\quad\Longleftrightarrow\quad
(q+A)^2N<(2bpA)^2,
\]

using the proved positive denominator. The verifier checks this squared inequality exactly. The negative endpoint has a larger denominator and hence a smaller absolute error. Scaled endpoint controls use \(\alpha=1/4,1/2\); rational perturbations use \(e=\alpha\lfloor\sqrt N\rfloor\) for \(\alpha=-1,-1/2,0,1/2,1\).

Interval counts use endpoint formulas. No candidate interval is enumerated or searched. The known fixture factor or height is checked against the enclosure and the physical clipping interval.

### Perimeter endpoints and countercontrols

The report records the six attained excess equality inputs \(35,77,143,221,323,437\). General-error checks use \(\varepsilon=0,1/4,23/12,2,4,n^2\) and each distinct estimate among \(R-\varepsilon,R,R+\varepsilon\); zero error contributes one estimate.

At supplied \(N=35\) and \(N=77\), the closed \(23/12\) upper endpoint produces the exact height by the required lower-on-tie rule. Increasing the error by \(1/120\) changes the height. At \(35\), the resulting direct value happens to be the smaller factor; the separate \(77\) control produces \(9\), which does not divide \(77\). This prevents overstating the first example as failure of all factor extraction.

Another supplied \(77\) example applies the integer protocol to a noninteger estimate of error \(2\) and obtains a wrong height and a nonfactor. This verifies the need to preserve the output-type promise. The rank-ceiling example \(N=35,E=42,M=35\) similarly demonstrates only the stated ceiling-rule endpoint limitation.

## What the 2048-bit checks mean

The report verifies exact rational constants used by the proofs:

\[
\frac{1024(1123/1620)}{2-42/2^{20}}
=\frac{150726508544}{424664775}<355,
\]

with positive gap \(29486581/424664775\). It checks the analytical open-interval counts of 710 integers and 355 odd integers, as well as the coarser \(r_n\) counts. It also checks

\[
\frac{62753}{68200000}<\frac1{1024},\qquad
\frac{4095}{2048}+\frac1{2048}=2.
\]

No 2048-bit primes, moduli, keys, or unknown-factor targets are generated or factored. No selected-measurement evaluator or performance benchmark is implemented. The universal 2048-bit applicability is the conditional mathematical implication proved in the notes, not an empirical demonstration of RSA compromise.

## Reproduction and document validation

Run `python verify_certified.py` from this directory. It uses only the standard library and reproduces [verification.json](verification.json) deterministically. The report was reproduced byte-for-byte from the final publication directory.

The eight-page PDF was built with Tectonic, checked for the sole author byline and manuscript date, and rendered for visual inspection of every page. The final build has no warnings, overfull boxes, or underfull boxes. Both figure crops, endpoint markers, formulas, and references were reviewed.

The reading page's structure, internal anchors, assets, and relative links were checked. No browser screenshot validation is claimed. The source archive was checked for completeness, CRC integrity, and byte agreement with the manifest. Existing manuscripts and the curated root homepage are preserved; catalogue changes only add the new entry.

Publication makes these arguments and records reviewable. It does not supply the unresolved evaluator, establish peer-review acceptance, or prove a better complete time complexity than GNFS.
