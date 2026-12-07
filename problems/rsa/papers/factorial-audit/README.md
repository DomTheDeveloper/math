# Exact Recovery, Explicit Costs

## A Complexity Audit of Factorial and Binomial Selectors

By **Dom the Developer** · December 6, 2026

[Read online](index.html) · [PDF](paper.pdf) · [LaTeX](paper.tex) · [Markdown](paper.md)

This companion to [Factor Recovery](../factor-recovery/) identifies the final supported general evaluation bound as soft-O(N^(1/4)), with leading growth 2^(b/4) in the input bit length. It separates exact reconstruction, unresolved binomial-gcd evaluation, and polynomial-time routines whose success is restricted to specified families.

The audit compares the construction with established deterministic exponent-one-fifth algorithms and the heuristic GNFS benchmark. It does not establish a new general factoring speedup or an RSA-2048 factorization.

[RSA-2048 follow-up and literature update](research/rsa2048/): 100 generated
2048-bit fixtures, 3,104 exact structural checks, and a tighter public interval.
The one-fifth result is an established comparison benchmark; newer late-2026
preprints claim stronger bounds whose full proofs were not independently
verified here. The follow-up records their scope separately from practical
factorization records.

![Analytical leading complexity scales, with polynomial factors and the GNFS lower-order exponent omitted. These curves are not measured times, calibrated operation counts, or security-strength estimates.](figures/complexity-scales.png)

## Evidence

- [Fresh bounded verification](artifacts/verification.json): 157,411 exact checks, zero failures, over 1,081 unordered prime pairs at most 199 and fixed counterexamples.
- [Verifier](code/verify.py): no arbitrary-target interface; exact small fixtures only.
- [Analytical scales](artifacts/complexity-scales.csv): theoretical leading expressions, not benchmarks.
- [Existing Lean scope and immutable source links](lean/README.md).
- [Formal evidence provenance](artifacts/formal-provenance.json): source/receipt correspondence, not a fresh Lean compilation.
- [Publication build](artifacts/publication-build.json) and [figure source](code/make_figures.py).

The 80-bit timing and memory figures in the source thread remain historical reports; this audit checks their supplied arithmetic only.

## Why the distinction matters

![The dense block architecture balances polynomial size against block count. The minimum is specific to that explicit representation.](figures/block-balance.png)

![A guaranteed upper-half interval and a short terminal interval have different coverage guarantees. The latter misses all multiples of the smaller factor in the second example.](figures/selector-windows.png)

## Reproduction

From the repository root, run the fixed verifier and publication builder:

    python3 problems/rsa/papers/factorial-audit/code/verify.py
    python3 problems/rsa/papers/factorial-audit/code/build.py

The verifier needs only Python's standard library. Building requires NumPy, Matplotlib, Pandoc, and either Tectonic or latexmk with a working LaTeX installation. The PDF and Markdown share the same LaTeX source.

## Paths forward

Construct a direct evaluator for the balanced binomial gcd or another certified short selector, and prove its full cost, including construction, setup, evaluation, verification, and storage. Changing a symbolic expression or omitting the cost of producing its operands does not establish an improvement.
