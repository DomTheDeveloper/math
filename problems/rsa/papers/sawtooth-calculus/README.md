# Selecting the Sawtooth

## Curves, Calculus, and the Missing Coordinate

**Author:** Dom the Developer

**Date:** December 6, 2026

**Format:** Five-page research note with five vector figures and ten graphic panels.

The paper develops the four-guide geometry of the prime-row sawtooth, examines parabolas, derivatives and areas, and gives two exact selectors constructed from the integer product N. It separates the accuracy needed to recover a factor from the cost of obtaining a certified value.

## Contents

- `paper.pdf`: the complete five-page paper.
- `paper.tex`: editable LaTeX manuscript, including the references.
- `make_figures.py`: reproducible plotting source for all five figures.
- `figures/`: vector PDF figures, PNG previews, and the illustrative weighted-mean data in `illustrative_means.json`.
- `original/sawtooth_calculus_comparison.png`: the original four-panel graphic. Its four views are redrawn as vector graphics in Figures 1–3; six additional panels extend the discussion.
- `requirements.txt`: the NumPy and Matplotlib versions used for the figures.

## Page guide

1. Four guides, their coordinates, and exact recovery from a selected coordinate.
2. Factor-root parabolas, derivatives, linear measurements, and shaded areas.
3. An N-only energy and recovery from a certified global minimum value.
4. Concentrating weighted integrals and a finite prefix-integral threshold.
5. The cost of the prescribed sampling rule, computational context, and paths forward.

## Rebuilding

All required figure PDFs are included, so rebuilding the manuscript does not require rerunning the numerical illustrations.

From the directory containing `paper.tex`, use a TeX installation with the packages named in its preamble:

```sh
tectonic paper.tex
```

Alternatively, a complete TeX Live installation can compile with `pdflatex paper.tex` twice, allowing references to resolve. The supplied PDF was compiled with Tectonic and checked to contain exactly five pages. Font and package versions can affect pagination on another installation.

To regenerate the figures in a Python environment:

```sh
python -m pip install -r requirements.txt
python make_figures.py
```

Then rebuild `paper.tex`. The plotting script resolves its output directory relative to its own location.

## Interpretation and numerical details

The geometric and numerical illustrations use the fixed toy example N = 91 = 13 × 7. The parabola plots use the supplied coefficient S = 20. The energy and weighted integrals use N alone; their numerical evaluation is illustrated with ordinary floating-point arithmetic.

The weighted means use 400,001 trapezoid points over the full interval [2, sqrt(91)]. Their values and a grid-refinement comparison are recorded in the JSON file. This refinement check is an illustration of numerical stability, not a certified integration error bound. Figure 5 shows mathematical sample-count bounds, not measured runtimes.

The geometric statements begin with distinct-prime semiprimes. The global-minimum and finite-prefix-integral theorems then apply to every integer N >= 2, as stated in the manuscript. The exponential sample count applies to the particular prescribed mesh; it is not a general lower bound for integration or factorization.

The paper gives exact recovery statements and explicit accuracy targets. Efficient classical evaluation of the required global quantities remains the open step.
