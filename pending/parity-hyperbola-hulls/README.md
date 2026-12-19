# Parity Classes and Vertex Deletion in Integer Hulls Above a Hyperbola

**Author:** Dom the Developer  
**Status:** Preprint pending independent review, December 19, 2026.

- [Read the PDF](paper.pdf)
- [LaTeX source](paper.tex)

## Scope

The main written theorem gives order `Theta(n^(1/3) log n)` for each prescribed coordinate parity class among vertices of the **full** hyperbola integer hull in `1 < x < y`, and an `Omega(n^(1/3))` lower bound inside `1 < x < y < 2x`. The deletion identity and two geometric propositions are included with their written proofs.

The paper states bounds for explicit vertex lists and exact identities for aggregates. It does not establish an efficient aggregate evaluator or a factoring-time lower bound. These proofs have not been fully formalized or peer reviewed. The finite experimental counts are historical reports from the source draft; this release does not include the original experimental programs or claim that they were rerun.

## Source provenance

The source was the author's 11-page **Ray and Graph** research draft dated December 13, 2026, saved as `Ray_graph.pdf`. No original LaTeX source was located, so this standalone edition reconstructs the written mathematical arguments from that PDF.

Source PDF SHA-256:

```text
8f8da2d7dff89982a147c066905005737ca5ba48808648019b90d191d495e791
```

The new edition leads with the prescribed-parity count, retains the complete nine-value rounding proof, coordinate-change and counting proof, deletion proof, reflection criterion, and centroid argument, and records the historical checks. The older twelve-technique retrospective and ray-animation discussion are omitted from this focused paper. No new experiment is asserted. The byline and PDF author metadata are exactly **Dom the Developer**.

## Build

From this directory:

```bash
tectonic paper.tex
```

The source uses standard LaTeX packages and has no external figure or bibliography dependencies.
