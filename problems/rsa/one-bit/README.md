# One bit of a semiprime

Dom the Developer · December 14, 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/one-bit/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Timing supplement](benchmark.pdf) · [Supplement source](benchmark.tex)

For products of distinct odd primes congruent as a product to 5 modulo 32, the first adjacent answer is 1 when the polynomial x⁵ − 4x³ + 2x has only the zero root. It is 0 when there are five distinct roots. The degree lower bound applies to a restricted model with finitely many fixed polynomial queries and limited product data. No unknown challenge answer is claimed.

## Independent experiments

- The [original checks](checks.zip) cover the two polynomial branches, 1,320 fresh products, first-bit and midpoint searches, a classical elliptic curve comparison, and a separate geometric test. See [timings](Binary_Timings.csv) and [root conditions](Algebraic_Probes.csv).
- The [new comparison](paired.zip) covers 960 additional 60–96-bit products given to the search without either factor. Both versions recovered all 960 pairs. See [paired timings](Search_Timings.csv).
- Separately, 96 large products were tested with both factors supplied. See [single-call time](Per_Call.csv), [warm batches](Supplied_Pairs.csv) and [longer labels](Original_Masks.csv). Neither of the two large structural shortcuts recovered a pair in this panel from the product alone.

Both archives contain their own documentation, fixtures, implementation and raw timing records. After extraction, run the commands in each README. To verify this publication run the following in this directory.

    sha256sum -c SHA256SUMS
