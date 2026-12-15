# A compact filter for prime sums

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/compact-sum-filter/) · [Bit explorer](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/compact-sum-filter/explorer.html) · [Checksums](SHA256SUMS)

For a promised product $N=pq$ of two distinct primes with $p>q$, the goal is to recover $S=p+q$ from $N$. One square root then gives the two factors. The implementation has no precomputed table of factors.

| Study | Paper | Source | Reproduce |
|---|---|---|---|
| A compact filter for prime sums | [PDF](paper.pdf) | [TeX edition](paper.tex) | [Checks](checks.zip) |
| Mixed congruences for prime sums | [PDF](extension.pdf) | [LaTeX](extension.tex) | [Code, tests and data](extension.zip) |

## What the filter does

The prefix and suffix of the product fit in linear space. The first paper gives polynomial-time updates and a polynomial-time membership test for a set that allows intermediate composite factors. Its final set contains one sum. Finding that sum efficiently is a separate problem. The small explorer enumerates exact prime pairs for 3 to 12 bits to show why genuine sums need not halve at each bit. Only the explorer and the verification scripts use such enumeration.

For $N$ coprime to 6, let $A=\lceil2\sqrt N\rceil$. Let $L$ be the largest divisor of the least common multiple of $(p-q)^2$ and $(p-1)(q-1)$ that has no prime factors except 2 and 3. For positive integer budget $K$, the variable window succeeds exactly when

$$p+q-A < KL.$$

The method uses $N$ alone, plus the chosen budget. The quantity $L$ appears only in the proof and in independent checks. For polynomial $K$ the search costs polynomial time. It contains both earlier tests, yet its recovery fraction tends to zero among prime pairs in $(2^h,2^{h+1}]$ as $h$ grows. Inputs divisible by 2 or 3 are handled directly.

## Run locally

Download [all_families.py](all_families.py) and [sum_filter.py](sum_filter.py) together, or extract [extension.zip](extension.zip). Use Python 3.10 or later.

```sh
python3 -B all_families.py --bounded 36557
python3 -B all_families.py --variable 665407
python3 -B all_families.py 119
```

The sums are 402, 1,672 and 24, respectively. Both bounded modes stop when they exhaust their search. Default mode tries the fixed window and the gap test and then uses [Lehman's method](https://doi.org/10.1090/S0025-5718-1974-0340163-2). This guarantees recovery for all promised products with worst-case bit cost bounded by $N^{1/3}$ times a polynomial in the input bit length $b$. Large unrestricted cases can be infeasible.

## Tests at budget one

| Population | Original gap | Fixed window or gap | Variable window | Complete |
|---|---:|---:|---:|---:|
| All 219,587 products below $2^{20}$ | 49,367 | 82,954 | 105,885 | 219,587 |
| Odd products in that set | 5,978 | 39,565 | 62,496 | 176,198 |
| Odd products in that set with $p<2q$ | 3,199 | 6,869 | 7,893 | 8,411 |

The last two rows are subsets of the first. The complete solver also returned the correct pair on all 19 additional inputs from 24 to 72 bits.

On twelve deliberately structured examples from 256 through 8,192 bits, the fixed window recovered all twelve, including six original controls. The fixed window and gap test both missed six separately generated products from 2,048 through 8,192 bits. The variable-window theorem rules out all six using certified factors. The full variable loop and complete fallback were skipped on these six cases. There is no unrestricted polynomial-time extraction result here.

After extracting the second archive, run the checks from its directory.

```sh
python3 -B verify_extension.py
python3 -B verify_variable.py
python3 -B verify_holdout.py
```

The archive includes the expected CSVs and a description of the generators. The first archive reproduces the original paper separately. The TeX edition of the original paper uses a different layout from its published PDF.
