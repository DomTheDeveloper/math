# How far does balance take us?

Dom the Developer · December 14, 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Measurements and verification](checks.zip) · [Checksums](SHA256SUMS)

For distinct odd primes of equal bit length $k$ whose product $N$ has $2k$ bits, put $H=2^k$. The inequality $16N>9H^2$ certifies that $p+q>3H/2$. In 192 independent large synthetic trials the comparison gave 146 upper answers. The remaining 46 were undecided. Seven of those 46 also had sums in the upper half.

## Coverage and timing

The 16,384-position window covers every qualifying product of even length through 36 bits. An exact count over 20 product lengths covers 110,131,836,496 prime pairs. At 48 bits, 28.44% of qualifying pairs fall inside the window.

The expanded search recovered 832 independent products across 13 sizes from 32 to 80 bits. At 64 bits, the optimized median was 436 microseconds on the test machine. At 80 bits it was 141 milliseconds.

At 2,048, 4,096 and 8,192 bits, the bounded tests recovered none of the 192 independent cases. The short window recovered all 48 constructed cases inside its range. All 12 placed immediately beyond it were missed. The paper gives lower bounds for the number of half-sums that survive the specified local tests on either side of the refined midpoint.

## Check the arithmetic

Extract the archive. Run these commands with Python 3.10 or later and assertions enabled.

```sh
python3 verify.py
python3 count_pairs.py
```

The archive includes the synthetic reference factors, timing records, arithmetic checks and exact prime-pair census. The scripts verify the arithmetic and summaries. Elapsed time and primality of the large probable-prime labels are outside their scope. See the enclosed README for sampling details. The paper compiles with Tectonic using the 11-point article class.
