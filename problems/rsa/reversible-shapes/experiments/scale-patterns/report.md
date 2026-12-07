# Certified Small Shapes Across Size

**By Dom the Developer · December 7, 2026**

[Illustrated reading page](index.html) · [Exact proof notes](proof-notes.md) · [Complete records](results.json) · [Summary and costs](summary.json)

## Outcome

We constructed and checked geometric point certificates for **1,442 distinct supplied small prime pairs**, spanning **4–21 bits**, from 15 to 2,083,337. All 1,442 certificates passed six exact checks each (8,652 assertions). An additional 32 exact checks verified the ratio-deviation identity for the controlled examples.

The experiment identifies a precise scaling law: the ellipse's vertical semiaxis is proportional to the inverse square root of N. After normalization, every outline is the same circle. The selected point's normalized position is determined by the factor ratio.

This is a study of shape construction, supplied-point certification, and descriptive patterns. It does not locate unknown factors, test a learned selector, or establish a factoring speedup.

## The experiment

The base collection consists of all unordered distinct pairs from the 54 odd primes between 3 and 257: 1,431 products. We also supplied 32 examples arranged into four approximate ratio groups, near 3/2, 2, 4, and 8. Each group has eight increasing size levels. Twenty-one controls also occur in the base collection, giving 1,431 + 32 − 21 = 1,442 distinct pairs.

All declared primes were checked exactly through their integer square roots. This is not an exhaustive sample of semiprimes below the largest product, nor an exhaustive extension of the earlier N-at-most-2,000 audit.

For each supplied pair we formed N=pq, S=p+q, D=p−q, u=D/S, w=2/S, and v²=4N/S². Exact rational and integer arithmetic checked the product/domain, ellipse, cone, normalized circle, inverse of the supplied point, and factor-ratio coordinate formulas. Rounded drawings were not used as certificates.

## Pattern 1: changing size changes the vertical scale

The continuous ellipse is

\[
u^2+Nw^2=1.
\]

For a fixed horizontal coordinate,

\[
w_N(u)=\frac{\sqrt{1-u^2}}{\sqrt N}.
\]

Multiplying N by a positive factor c therefore divides this height by the square root of c. The normalized coordinate v=√N w removes the vertical scale exactly:

\[
u^2+v^2=1.
\]

![Five small certified ellipses and their shared normalized circle. The marked points are constructed from supplied factors.](figures/certified-shapes.png)

The left panel uses a logarithmic vertical display so all five sizes remain visible. That display transformation changes how an ellipse looks; the exact equation supplies the certificate. The right panel uses ordinary equal scales.

## Pattern 2: normalized position follows the ratio

Writing r=p/q gives

\[
u=\frac{r-1}{r+1},\qquad v^2=\frac{4r}{(r+1)^2}.
\]

The four target ratios give exact reference positions:

| Target factor ratio | Reference u | Reference v² |
|---:|---:|---:|
| 3/2 | 1/5 | 24/25 |
| 2 | 1/3 | 8/9 |
| 4 | 3/5 | 16/25 |
| 8 | 7/9 | 32/81 |

The prime-pair controls are approximately ratio-matched. Their movements around these levels are exactly accounted for by

\[
u-u_0=\frac{2(r-r_0)}{(1+r)(1+r_0)}.
\]

All 32 checks of this deviation identity passed. Among the final three size levels in each group (12 examples), the largest absolute deviation in u from the target level was 0.0052910053. These ratios were deliberately chosen; the horizontal clustering is not a predictor learned from N.

## Pattern 3: the prime cap creates an apparent size trend

![The capped prime bank and four ratio-controlled families plotted against product size.](figures/ratio-controls.png)

In the capped bank, the measured correlation between log₂N and u is approximately −0.617. The cap itself explains an important part of that visible trend. Since the larger prime is at most 257,

\[
\frac pq=\frac{p^2}{N}\le\frac{257^2}{N},
\qquad
u\le\frac{257^2-N}{257^2+N}.
\]

Large products in this particular bank are forced toward balanced factors. That effect cannot be extrapolated to unrestricted larger products.

The visible curved bands also have an exact description. Holding a supplied larger prime p fixed gives

\[
u(N)=\frac{p^2-N}{p^2+N}.
\]

This explains a family of visible curves. The curve label p is supplied in this description; the formula does not identify that label from N.

## The same pattern in three dimensions

With Z=2√N, the exact identity S²−D²=4N becomes a cone:

\[
S^2=D^2+Z^2.
\]

![The supplied controls on the same quarter-cone at two viewing scales, with four target-ratio rays.](figures/cone-scaling.png)

Fixed ratios correspond to fixed rays. Approximately matched ratios lie near those rays. The zoom changes the viewing scale, and makes the smaller examples visible.

Continuous rescaling of a curve or cone need not preserve its integer or prime points. In particular, multiplying both factors by an integer greater than one preserves the normalized geometry while making the factors composite.

## Costs and reproducibility

The full cost record is in summary.json. Setup, coordinate construction, certificate verification, complete certificate-pipeline wall time, first-certificate time, amortized time, serialized row payload, and peak traced Python allocation are recorded separately. T_online is explicitly null because no N-only point-selection routine exists in this experiment.

These timings concern certificates built from known pairs. They are not factor-recovery timings. The traced region excludes imports, summary statistics, the separate ratio-deviation checks, JSON serialization, and plotting. The peak allocation is not process RSS.

From this directory, run:

    python audit.py
    python make_figures.py

The audit uses Python's standard library. The plot script additionally requires NumPy and Matplotlib. The input lists and their size are fixed in the source; neither script exposes a target-number or input-limit argument.

## Claim status

| Status | Result |
|---|---|
| Proved algebraically | Ellipse and cone identities, supplied-point inverse, normalization, ratio law, ratio-deviation law, cap bound, and fixed-prime curve formula |
| Verified finitely | 1,442 supplied point certificates and 32 ratio-deviation identities |
| Measured | The declared sample's correlation, deviations, resource usage, and numerical illustrations |
| Unresolved | Selecting the correct arithmetic point efficiently from N alone |
| Not claimed | RSA-size recovery, a general factoring speedup, or new Lean kernel verification |

## Paths forward

Use these exact scale and sampling controls when assessing further small-example geometric claims. A candidate point-location claim must be evaluated separately from outline construction and certification of supplied points. Any broader conclusion needs a proof on its stated domain and complete cost accounting.
