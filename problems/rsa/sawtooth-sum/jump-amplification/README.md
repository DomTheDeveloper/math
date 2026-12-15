# From coarse estimates to the exact jump

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/jump-amplification/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Reproduction archive](checks.zip) · [Checksums](SHA256SUMS)

For a product $N=pq$ of distinct primes $p>q$, the larger prime has rank $r=\pi(p)$. Its four guide positions are $L,V,T,R$. The integer jump is $J=NV+T-V$.

Under the square-root prime-count bound on page 2, three adaptive estimates of any fixed guide, each with error at most $M^{3/4}/8$ at the queried product $M$, suffice for exact recovery with polynomial additional bit work. The other two queries can be highly unbalanced. Page 5 proves a first-call upper bound of 496 retained bits for a 2,048-bit product of two 1,024-bit primes. This is a decoding guarantee. The general estimator remains open.

The 585 input tests include 390 constructed neighbors of the 195 original cases. The finite checks use scans, sieves and coprime-pair counts. The separate prefix tests take known coordinates as input. The proof supplements record successes and failures for each experiment.

## Reproduce

Run with Python 3.10 or newer and a C++17 compiler named g++.

~~~sh
sha256sum -c SHA256SUMS
unzip checks.zip -d checks
cd checks
sha256sum -c SHA256SUMS
python3 -B transfer/check.py
python3 -B transfer/check_parity.py
python3 -B transfer/prefix.py
python3 -B transfer/colors.py
~~~

The archive includes the preceding note, proof supplements and complete instructions. Compile the article twice with XeLaTeX.
