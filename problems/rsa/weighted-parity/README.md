# Parity answers from weighted factor congruences

Dom the Developer · 13 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/weighted-parity/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Reproduction archive](source.zip) · [Checksums](SHA256SUMS)

The original shortcut recovers two h-bit factors sharing their lower h/2 bits. The extension allows $ap \equiv \pm bq \pmod{2^{h/2-2}}$ for odd positive weights with $ab \le 15$. At all three large widths this gives 136 possible residues for the ratio $q/p$ modulo $2^{h/2}$. The program receives only the product. It exploits the congruence to recover the factors first, then evaluates the [original parity masks](../parity-coefficients/).

| Product bits | Answers | Matched pairs | Median on hits | 95th percentile |
|---:|---:|---:|---:|---:|
| 2,048 | 925 | 13 of 34 | 36.8 µs | 256.3 µs |
| 4,096 | 1,871 | 13 of 24 | 55.7 µs | 336.3 µs |
| 8,192 | 3,777 | 13 of 21 | 126.4 µs | 499.1 µs |

All 18 earlier and 21 additional constructed products passed. The method returned no answers on nine crossed pairs and 31 other controls. The sample intentionally includes successes. It cannot estimate a success rate on ordinary products. The complete low-precision variant requires exponentially many candidates in the worst-case scan.

In six alternating blocks on the 18 products both methods handle, the median speed ratios were 1.106×, 1.164× and 1.367× in increasing size order. The mixed run showed a small reversal at 2,048 bits on the same subset. Some individual calls exceeded one millisecond.

[Per-product outcomes](results.csv) · [Paired comparison](matched-summary.csv) · [Mixed timings](timings.csv) · [Small checks](small.csv)

Extract the archive in a writable directory and run `bash replay.sh` from the extracted folder. Use `bash replay.sh --time` in a copy to replace the measurements. Requirements include a 64-bit Linux environment, GNU Make, g++ with OpenMP, GMP C++ headers, Python 3.10 or newer and SymPy. The archive includes both implementations, input products, reference pairs, bit strings, raw trials and the earlier collision examples. It uses synthetic data throughout. The new large fixtures use probable primes.
