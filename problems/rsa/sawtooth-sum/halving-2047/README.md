# What 2,047 halvings can guarantee

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/halving-2047/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Reproduction package](checks.zip) · [Checksums](SHA256SUMS)

The input is the product of two distinct primes. The goal is to recover their sum. Halving the size of an implicit set can be done exactly in polynomial time. The final membership test still needs a proposed sum. No unconditional polynomial-time extractor follows.

- Page 2 proves an exact cardinality schedule. Page 4 gives certified 2,048-bit counterexamples to automatic halving by the next product bit.
- Pages 5–7 prove that 2,047 specified adaptive comparisons with up to 421 errors suffice in dimension 16. The experiments simulate replies using the smaller prime.
- Pages 8–10 bound two restricted classes of filters. Page 11 separates the structured prime grid from independent controls. The grid contains 4,194,304 products sharing 4,096 factors. The period shortcut missed all 32 independent controls.

Unpack the archive and read its README for the reproduction steps. All numerical fixtures are synthetic. The publication clarifies that the error budgets are sufficient conditions. Their optimality is unknown.

## Round times, error budgets and 10,016 tests

[Follow-up paper](update.pdf) · [LaTeX](update.tex) · [Interactive measurements](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/halving-2047/explorer.html) · [Complete experiment package](update.zip)

- The simple counter costs 729 ns per update in the first quarter and 392 ns in the last. A direct jump takes 3.671 µs including setup. Neither operation returns the hidden sum.
- A search with two checkpoints can stop at 553 if the opening replies are correct. Otherwise it retains a 421-error guarantee at 2,047 replies. Replies in every experiment were simulated from known factors.
- The modular tests use 10,000 distinct odd primes and 16 nested powers of two. The paper gives exact finite-interval count bounds and measurements of candidate rejection.
- The first block of 65,536 sums recovered 15 deliberately close pairs through 8,192 bits and missed all 32 independent controls. The separate Lehman completion passed all 219,587 distinct-prime products below 2²⁰. Its worst-case bound is exponential in the bit length.

The archive includes the original code, the follow-up experiments, the filter catalogue, the per-round data, the offline explorer and the two LaTeX sources. Its README explains how to reproduce each experiment.
