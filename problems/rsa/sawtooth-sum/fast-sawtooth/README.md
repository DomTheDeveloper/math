# How much of the product is enough?

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/fast-sawtooth/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Checks and data](checks.zip) · [Checksums](SHA256SUMS)

For a product of two distinct primes, a small prefix suffices to recover three sawtooth guides in specific rank families. One family has a sharp threshold of 36 leading bits at the 2,048-bit scale. This requires a prior promise about the ranks. The timing experiments use outer bounds on those products.

Two certified 2,048-bit products differ only in their last bit, yet the sets of all four guides are disjoint. The result limits prefix-only methods. The general problem with all bits available remains open.

The archive includes elementary certificates, proof supplements, independent small-scale comparisons and a negative test on 276 synthetic products. Run the following commands with Python 3.10 or newer and assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
unzip checks.zip -d checks
cd checks
sha256sum -c SHA256SUMS
python3 -B collision/verify.py
python3 -B fastband/check.py
python3 -B slope/verify.py
python3 -B holdout/check.py
~~~

See the enclosed README for all tests and timing details. The finite measurement suite uses g++ and C++17. Run XeLaTeX twice to rebuild the paper.
