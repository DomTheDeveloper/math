# The fastest route to both factors

Dom the Developer · 16 December 2026 · Research note

[Expanded paper](Factor_Routes.pdf) · [Interactive lab](https://domthedeveloper.com/math/problems/rsa/transition-costs/) · [LaTeX](paper.tex) · [Arithmetic checks](checks.py) · [Recorded results](results.json)

## What can a short hint buy?

In a deterministic scheduling model with k isolated routes, c workers and b bits of perfect advice, the exact worst-case time multiplier is ceil(k / (c × 2^b)). For a power of two routes and up to one adversarial bit flip, the exact multiplier is ceil(k(b+1) / (c × 2^b)). See pages 9–10 for the model, counting argument and matching construction. The hint identifies a possible fastest route. Computing the hint from the input carries its own cost.

The paper also gives a rule for accepting a preliminary test, a condition for merging states, and an upper bound on the value of features using conditional mutual information. No general fast classical recovery procedure for 2,048-bit products is claimed.

## Three experiments with different timing boundaries

- On [six matched synthetic products](data/matched.csv), msiqs won each individual comparison. A one-time selector among the recorded programs cannot improve on its total of 5.742765 seconds for these cases. The solver times exclude independent checking. The [original comparison](../pq-solver/) gives configuration details.
- On a separate [320-bit native SIQS run](data/siqs.csv), collecting relations took about 276 of 278.879 seconds. The table transcribes nine successfully verified splits from the earlier SIQS and halving study. The 512-bit trial was capped at 120.026 seconds with two workers and produced no split. This censored trial is excluded from the success table.
- The [original four-page note](Factor_Transitions.pdf) measured only recovery given the intermediate value on 82 synthetic 2,048-bit products. [Source](Stages.tex) · [Timing archive](Transition_Data.zip) · [Widths](data/Witness_Widths.csv) · [Raw rounds](data/Transition_Timings.csv) · [Summary](data/Transition_Summary.csv)

The upper index took 1.020 microseconds longer than the half-sum when subtracting the medians. The median paired gap was 0.926 microseconds and the mean gap was 1.731 microseconds. Use the mean for expected-time planning if recovery costs stay fixed. Six programs or formulas that start with supplied labels cannot establish an acquisition time.

## Reproduction

Run `python3 checks.py` from this directory with Python 3.10 or later and compare the output with [results.json](results.json). It verifies the supplied widths and timings at summary level, reproduces the portfolio and stage calculations, and checks the scheduling construction for 165 parameter pairs. It runs no solvers and does not repeat the earlier certificate checks. The archive includes no personal details, private key material or reference factors.

The four figures used by [paper.tex](paper.tex) are included. Recreate them with `python3 figures.py` using Matplotlib, then run `pdflatex paper.tex`. The distributed PDF adds document metadata and bookmarks. The original note compiles separately with `pdflatex Stages.tex` and uses timings.pdf. The interactive lab runs locally by opening index.html.

## Sources

- [Rice · The Algorithm Selection Problem](https://docs.lib.purdue.edu/cstech/99/)
- [Bertsekas and Tsitsiklis · Stochastic shortest paths](https://www.mit.edu/~jnt/Papers/J034-91-berts-SSP.pdf)
- [Gomes and Selman · Algorithm portfolios](https://www.cs.cornell.edu/gomes/pdf/2001_gomes_ai_portfolios.pdf)
- [Shannon · A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- [Wu · Pinsker’s inequality](https://www.stat.yale.edu/~yw562/teaching/598/lec05.pdf)
- [Hamming · Error correcting codes](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x)
- [Alford and Pomerance · SIQS](https://math.dartmouth.edu/~carlp/implementing.pdf)
- [Pomerance · Smooth numbers and the quadratic sieve](https://pub.math.leidenuniv.nl/~stevenhagenp/ANTproc/03carl.pdf)
- [Buhler, Lenstra and Pomerance · Number field sieve](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1993e/art.pdf)
- [MIT · Factoring](https://math.mit.edu/~goemans/18310S15/factoring-notes.pdf)
- [MIT · Elliptic curves](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec_s_01.pdf)
- [Shor · Quantum computation](https://arxiv.org/abs/quant-ph/9508027)
- [Amdahl · Speedup limits](https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf)
- [Dom the Developer · Six matched timings](https://github.com/DomTheDeveloper/math/blob/26c5a1d4020d2facfcb4a3e9e47a3eebc62cd063/problems/rsa/pq-solver/benchmark/timings.csv)
- [Dom the Developer · SIQS observations](https://github.com/DomTheDeveloper/math/blob/main/problems/rsa/transition-costs/data/siqs.csv)
- [Dom the Developer · Original transition note](https://github.com/DomTheDeveloper/math/blob/main/problems/rsa/transition-costs/Factor_Transitions.pdf)
