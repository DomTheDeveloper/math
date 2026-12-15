# What 2,047 halvings can guarantee

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/halving-2047/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Reproduction package](checks.zip) · [Checksums](SHA256SUMS)

The input is the product of two distinct primes. The goal is to recover their sum. Halving the size of an implicit set can be done exactly in polynomial time. The final membership test still needs a proposed sum. No unconditional polynomial-time extractor follows.

- Page 2 proves an exact cardinality schedule. Page 4 gives certified 2,048-bit counterexamples to automatic halving by the next product bit.
- Pages 5–7 prove that 2,047 specified adaptive comparisons with up to 421 errors suffice in dimension 16. The experiments simulate replies using the smaller prime.
- Pages 8–10 bound two restricted classes of filters. Page 11 separates the structured prime grid from independent controls. The grid contains 4,194,304 products sharing 4,096 factors. The period shortcut missed all 32 independent controls.

Unpack the archive and read its README for the reproduction steps. All numerical fixtures are synthetic. The publication clarifies that the error budgets are sufficient conditions. Their optimality is unknown.
