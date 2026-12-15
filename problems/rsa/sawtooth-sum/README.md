# Prime sums in sawtooth order

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Reproduction package](checks.zip) · [Checksums](SHA256SUMS)

![Product and sum of the first 36 prime pairs in sawtooth order](sawtooth.svg)

A set of 128 interval certificates covers the factor ratios of every product of distinct primes with $N<2^{64}$ and $1<p/q<2$. The largest plan uses 87 weighted sums with up to 65,536 positions each. The solver receives only the product.

All 6,000 draws across 48, 56 and 64 bits were recovered. The same fixed plans missed 100 of 100 ordinary 128-bit samples and four of four 2,048-bit samples. No general speedup is claimed.

[What 2,047 halvings can guarantee](halving-2047/) distinguishes exact counts, product prefixes and adaptive comparisons with errors. [Paper](halving-2047/paper.pdf) · [Checks](halving-2047/checks.zip)

[A compact filter for prime sums](compact-sum-filter/) gives a polynomial-time membership test and an exact criterion for a variable search window. Complete recovery uses a separate classical step with exponential worst-case cost. [First paper](compact-sum-filter/paper.pdf) · [Extension](compact-sum-filter/extension.pdf) · [Bit explorer](compact-sum-filter/explorer.html) · [Code and data](compact-sum-filter/extension.zip)

[How much of the product is enough?](fast-sawtooth/) proves a 36-bit threshold for a restricted family and a last-bit obstruction for arbitrary products. [Paper](fast-sawtooth/paper.pdf) · [Checks](fast-sawtooth/checks.zip)

[From coarse estimates to the exact jump](jump-amplification/) gives a conditional precision theorem for all four positions. [Paper](jump-amplification/paper.pdf) · [Checks](jump-amplification/checks.zip)

[Sixteen branches from N](sixteen-branches/) constructs all sixteen curves from the product and the vertical distance. The paper proves the exact stage where the bounds first agree. [Proof](sixteen-branches/paper.pdf) · [Checks](sixteen-branches/checks.zip)

[How many multipliers find a prime sum?](coverage/) gives the original sawtooth manuscript, a proof of the limiting coverage curve and an interactive chart of ten prime bands. [Companion](coverage/paper.pdf) · [Original](coverage/original.pdf)

[Follow-up at 256 bits](256/) compares the weighted search and a quadratic sieve on synthetic pairs.

## Verify the result

Use Python 3.10 or later with assertions enabled. Only the sampling scripts require SymPy.

```sh
sha256sum -c SHA256SUMS
unzip checks.zip -d checks
cd checks
python3 check_certificates.py
```

The checker uses integer arithmetic to verify interval endpoints, coverage and congruences independently of the solver. The archive includes exact sample counts, the first 100 indexed pairs and instructions for regenerating the measurements. Its timings exclude setup.

The raw gap $S-2\sqrt{N}$ decreases with $q$ on each tooth. The offset in modular steps is monotone only when the step is fixed. At indices 48 and 49, the step changes from 24 to 4 and the offset rises from zero to two.
