# Prime sums at 256 bits

Dom the Developer · 14 December 2026

[Reading page](https://domthedeveloper.com/math/problems/rsa/sawtooth-sum/256/) · [Paper](paper.pdf) · [LaTeX](paper.tex) · [Code and data](checks.zip) · [Checksums](SHA256SUMS)

Given just the integer N = pq, recover S = p + q. Every product in this experiment has precisely 256 bits. Both p and q have 128 bits, with p > q. All examples are synthetic.

| Sample | Fixed weights | Wider weights | SIQS + continued fractions |
| --- | ---: | ---: | ---: |
| Ordinary | 0/32 | 0/32 | 32/32 |
| Near equal | 8/8 | 8/8 | Untested |
| Near 43/31 | 6/8 | 8/8 | Untested |

On the ordinary sample the median elapsed time was 8.319 s, with individual measurements from 5.429 s to 12.224 s. The continued fraction alone took a median 93.76 microseconds. It requires a nontrivial square root of unity modulo N. Such a root already suffices to recover both primes by two gcds. Finding it dominated the cost. The timing measures this particular sample and implementation. No general time guarantee follows.

## Verify the recorded study

Download [checks.zip](checks.zip), extract into a new directory, open a shell there and run the following with Python 3.12 and GNU Make. The checks use the Python standard library. Keep assertions enabled.

```sh
sha256sum -c SHA256SUMS
make verify
```

The isolated certificate check can also run on its own.

```sh
python3 -I -S certify.py verify certificates.json answers.csv
```

The 1,214 proof nodes certify all 96 distinct primes by Lucas' criterion, with 2 as the base case. The verifier checks products, sums, weighted window membership, and the logged square congruences. For each successful sieve trial it recomputes the sum from the continued fraction using both root signs, checks the discriminant and cross-checks by gcd. It recreates sieve.csv, summary.csv and times.json. Arithmetic is independently checkable. Elapsed times are measurements from the recorded run.

## Compute a sum

The native build was tested on x86-64 Linux with GCC 14.2, GMP 6.3 development headers and libraries, pthreads, GNU Make and Python 3.12. No executable is bundled.

```sh
make root256
python3 sum256.py 60619062200750609252465475834188048824896343884027010482698009186187778130353
```

Expected sum

```text
498727898316634766496067427911961898814
```

The convenience function sum256(n) tries the wider weighted search, then invokes the sieve on a miss. It assumes the stated input class and can return None if the fallback fails or times out. It does not need the sample files. This combined call is separate from the two timed experiments.

## Reproduce the experiments

Use a separate working copy because these commands replace the original logs and tables. SymPy is required for sample and certificate generation and the certificate unit tests. A fresh virtual environment is recommended.

```sh
python3 -m pip install sympy==1.14.0
make root256
python3 generate.py
python3 certify.py build answers.csv certificates.json
python3 direct.py < inputs.txt > direct.csv
python3 measure.py --first 1 --last 32 --threads 8 --timeout 900
python3 coverage.py
python3 width.py
make verify
python3 -m unittest test_certify
```

- **Inputs** — generate.py uses seed 20261214256. The first 32 pairs come from independently drawn odd 128-bit candidates, conditioned on primality, distinctness and a full 256-bit product. The next 16 deliberately put p near q or 43q/31. The input file has one product per line. The answer sheet is separate. Read long integers as text or arbitrary-precision integers.
- **Weighted tests** — direct.py reads only products and uses the earlier code under previous/. Each pair of weights gets 65,536 candidate positions. Precomputation is excluded from direct.csv times. A blank sum means the plan exhausted its budget.
- **Sieve tests** — measure.py reads only products. Each ordinary product ran in its own process, sequentially, with eight sieve workers on a shared virtual Linux host reporting an Intel Xeon Platinum 8573C. The original batches covered 1 and 2–32. The timer includes native process startup, relation collection, linear algebra, witness checks, continued fractions and the final square check. It excludes compilation, sample generation, certificate work and the weighted tests. Scheduling can change the witnesses and timings. The 95th percentile uses nearest rank.
- **Evidence** — logs/ holds the native output and per-input CSV records in nanoseconds. The combined table is sieve.csv. The earlier 128-bit summary in prior_128.csv used a different sieve and timing setup. It provides context only.
- **Bounds** — width.py bounds interval lengths on the continuous square-root ratio axis. These lengths are separate from probability estimates for prime pairs. coverage.py checks bounds for the specific uniform covering construction. It also uses the answer key to locate a valid window after the experiment. Those diagnostics in posthoc.csv do not count as product-only solutions. The complete covering schedule was never enumerated.
- **Report** — the paper directory includes the original TeX, metrics and chart. Run pdflatex report.tex twice there using a TeX distribution with Latin Modern, microtype and TikZ. Running python3 chart.py in that directory regenerates the chart and timing macros for 32 successes. The text and example describe the original trial.

## Sieve source

The vendor directory contains the necessary source subset of [Dana Jacobsen's msiqs](https://github.com/danaj/msiqs/tree/a25e9c3b1527f33692cc00872e15b97ac91488e0) with its MIT license. The build copies it into build/ and applies root_patch.py there. At dependency evaluation the modified program emits a verified witness N, X, Y, z with X² ≡ Y² modulo N and z ≡ X/Y modulo N, before the usual divisor extraction at that step. Only nontrivial roots are accepted. The process exits after one witness. The Python decoder reads that witness directly.
