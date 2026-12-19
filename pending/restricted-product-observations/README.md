# Restricted Product Observations and Baselines for Factor-Prefix Prediction

**Author: Dom the Developer**  
**Status: Preprint; pending independent review**  
Edition: 19 December 2026

- [PDF manuscript](paper.pdf)
- [LaTeX source](paper.tex)

## Scope

The manuscript gives an explicit total-variation bound for a prescribed view of a uniformly chosen distinct-prime product, conditioned on full product width. It preserves the complete written analytic argument from the original middle-bits paper and adds a concise account of the archived factor-prefix baseline study. The observation restriction, target event, probability law, and empirical population are stated separately.

The archived unrestricted-input network recorded 895 designated larger-factor ten-bit prefix hits against 902 for the head-only comparison on 116,223 products. These are previously recorded results for the stated models and cohorts. This edition reports no new experimental runs and does not infer a universal limitation for unrestricted prediction algorithms.

## Proof and evidence status

The Fourier estimates, dyadic decomposition, prime-count inputs, and their composition form a written mathematical proof. The reported Lean support covers finite constants and selected counts, including `RSA.MiddleBits.central_constant`; it does not constitute a formalization of the full analytic theorem. No Lean rebuild or benchmark rerun was performed for this publication edition.

The exact-arithmetic certificate displayed in the article is included at [data/window_bound.py](data/window_bound.py). The original three figures are included locally. The generator, source notebook, archived scores, and other original material remain in the pinned source directories below.

## Build

From this directory, with Tectonic installed:

```sh
tectonic paper.tex
```

The source uses only standard LaTeX packages and the local `figures/` and `data/` files. It does not depend on the former shared `series.tex` preamble.

## Provenance

Source repository revision: `b0e6dd0a3f024d1cb62040f901aed722db0ac03c`.

- [Original middle-bits manuscript and archive](https://github.com/DomTheDeveloper/math/tree/b0e6dd0a3f024d1cb62040f901aed722db0ac03c/problems/rsa/middle-bits)
- [Original prefix-baseline manuscript and archive](https://github.com/DomTheDeveloper/math/tree/b0e6dd0a3f024d1cb62040f901aed722db0ac03c/problems/rsa/prefix-baselines)

Editorial changes in this edition: standalone preamble and build dependencies; exact author credit in the visible byline, footers, and PDF metadata; preprint status; a scope statement; an archived-baseline section; consolidated references and pinned source links. The analytic bounds and original proof steps are retained.

## Publication checks

Tectonic build succeeded. The PDF has 11 pages and the author metadata is exactly `Dom the Developer`. The inspected title, figure, baseline-table, and reference pages render without clipping or overlap. The build has no undefined references, undefined citations, or overfull boxes; one bibliography paragraph produces an underfull-box warning.
