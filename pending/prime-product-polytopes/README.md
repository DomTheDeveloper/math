# Correlation Faces in Prime Multiplication Polytopes

**Author:** Dom the Developer  
**Status:** Preprint, pending review  
**Edition:** December 19, 2026

- [Compiled manuscript](paper.pdf)
- [Complete LaTeX source](paper.tex)

The paper presents written extension-complexity lower bounds for exact real linear formulations of global prime-product hulls. Its asymptotic arguments use published prime-existence and correlation-polytope results. The linked Lean files establish finite components; the full asymptotic theorem is not claimed to be machine checked. The result is not a factoring-time lower bound for an individual integer.

## Source and editorial changes

Prepared from [`problems/rsa/main/product-hulls/paper.tex`](https://github.com/DomTheDeveloper/math/blob/b0e6dd0a3f024d1cb62040f901aed722db0ac03c/problems/rsa/main/product-hulls/paper.tex) at revision `b0e6dd0a3f024d1cb62040f901aed722db0ac03c`.

This edition updates the preprint date/status and pins repository references to that revision. It preserves the full mathematical arguments, examples, and formal-scope discussion. The visible author and PDF author metadata are **Dom the Developer**.

## Build

```sh
tectonic paper.tex
```

The LaTeX file is self-contained. The release build completed successfully; the title page and theorem layout were visually inspected. No new factorization experiment or Lean rebuild was performed for this edition.
