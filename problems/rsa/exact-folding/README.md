# Exact Folding at Cryptographic Bit Lengths

by Dom the Developer · December 7, 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Reading page](index.html) · [Complete package](source.zip) · [Code guide](code/README.md) · [Verification](verification.md)

## Result

For every positive integer denominator N, every integer 0 <= a <= N, and every finite integer k >= 0, the k-fold tent-map iterate is exactly

    r = (2**k * a) mod (2*N)
    T**k(a/N) = (N - abs(N-r)) / N

The program computes the residue with modular exponentiation; it never materializes 2**k or the expanded graph.
With b = bitlength(N) and ell = bitlength(k), a conservative schoolbook bound is O(b²(1+ell)) bit operations.
Depth k = 2**b + 1 therefore has a uniform O(b³) bound.

This is a fast arithmetic evaluator. A fast unknown prime-pair index or factorization inverse is not established.
The closed-form triangle-map identity is classical; the paper cites Telgarsky (2016) and does not claim its discovery.

## Measurements

Eight standard denominators per width; three calls per case. Values are milliseconds.
The extra product of two public primes at 2048 bits is recorded separately.

| Bits | Median, depth 10^12 | Largest, depth 10^12 | Median, depth 2^b+1 | Largest, depth 2^b+1 |
|---:|---:|---:|---:|---:|
| 2048 | 0.158478 | 0.246440 | 13.283234 | 17.885539 |
| 4096 | 0.532815 | 0.935515 | 94.609443 | 127.185346 |
| 8192 | 2.664765 | 3.293674 | 704.064662 | 974.327941 |

Median means the median of the eight per-input medians; Largest is their largest value.
These are local observations, not universal elapsed-time guarantees. Setup and verification have separate fields in the raw data.

## Files and reproduction

- The paper gives the universal proof, gcd invariant, exact divisor/index expressions, bit-cost accounting, and the remaining interval-selection problem.
- The code directory contains the standard-library evaluator, focused tests, and deterministic benchmark program.
- The experiments directory contains exact hexadecimal inputs/outputs, individual timings, source hashes, CSV exports, and test receipts.
- The initial-2048 subdirectory preserves the earlier known-factor benchmark and the small sawtooth-index calculations.

Run from this project directory:

    python code/exact_tent.py --numerator 1 --denominator 35 --depth 1000000000000
    python code/test_exact_tent.py
    python code/benchmark_folds.py --help
    python render_figures.py
    python build_publication_assets.py
    tectonic paper.tex
    python package_source.py

The runtime evaluator needs only Python's standard library. Rebuilding figures needs Matplotlib; rebuilding the paper needs Tectonic or a complete LaTeX installation.
With a complete TeX Live installation, latexmk -pdf paper.tex is an alternative build command.
The command-line interface accepts hexadecimal integers to avoid decimal conversion limits for large inputs.

The theoretical modular-operation table describes a stated reference binary algorithm. It is not instrumentation of Python's built-in power function.
First-answer costs include input/setup work. No answer lookup table or expanded mirror structure is precomputed.
Peak memory was not measured; the mathematical space bound is stated separately.

## Paths forward

**Proved:** exact fold evaluation for every valid input and its uniform polynomial bit-complexity bound.

**Measured:** 7 unit tests; 70,752 independent recurrence comparisons; 24,960 odd-denominator gcd checks; 75 large cases, 225 timed calls, 525 large correctness checks, and 150 repeat-output comparisons.

**Open:** a fast aggregate divisor selector or another uniform inverse that returns the actual prime-pair index, with prime-rank costs included. These measurements do not recover unknown RSA factors.
