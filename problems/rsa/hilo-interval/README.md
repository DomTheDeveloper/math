# One quadratic for a short interval

Dom the Developer · December 14, 2026

[Paper](paper.pdf) · [Editable LaTeX edition](paper.tex) · [Verification data and checker](checks.zip) · [Checksums](SHA256SUMS)

Let $N=pq$ for distinct primes $p>q>3$. Given integer endpoints $\sqrt N<L<U<N$ with $U-L\le 5N^{1/6}$, the test finds the larger prime in that interval or proves it is absent. Two-dimensional Gauss reduction chooses the coefficients. A congruence modulo 24 then leaves at most one quadratic to solve.

The interval is part of the input. On the balanced bracket in the paper, a single height cannot cover either whole half from 29 bits onward. This limit concerns this particular test. The general efficient HiLo comparison remains open.

## Evidence

All 41,085 short-interval checks on small prime products agreed. The larger study ran 1,536 trials over 1,526 distinct products from 24 to 256 bits. Ten draws repeated at 24 bits. The deliberately placed short intervals recovered the factors every time. Only seven of 1,536 randomly placed short intervals contained a factor. The one-height test settled zero of 1,536 broad first splits.

The 256-bit cases use probable-prime factors. Each recovery was checked by exact multiplication. Records include the answer for verification. The test itself uses the interval endpoints and the product.

## Recheck the data

Extract checks.zip, then run `python3 verify_records.py` in the extracted directory with assertions enabled. The checker uses the Python standard library. It verifies 47,229 recorded intervals, including the exact height counts and all candidate roots for intervals with at most 512 heights. The archive contains sampling details and a data dictionary.

The four-page PDF is the original typeset note. The LaTeX edition contains the same derivation and tables with a distinct-product count added for clarity. It compiles with Tectonic using the 11-point article class. Build in a separate directory to retain the original PDF.
