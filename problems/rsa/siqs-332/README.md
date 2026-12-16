# A 332-bit semiprime in 356.83 seconds

**Dom the Developer · 16 December 2026**  
[Research note (PDF)](SIQS_332.pdf) · [Benchmark page](https://domthedeveloper.com/math/problems/rsa/siqs-332/) · [Exact witnesses](results/Witnesses.csv) · [Verifier](verify.py)

A modified self-initializing quadratic sieve (SIQS) factored a synthetic 100-digit product of two 166-bit primes in **356.833465 seconds**. The worker received the decimal product and public solver settings. It started in a fresh directory. All three successful runs have independently checkable prime and congruence certificates.

| Input | Workers | Solver time | Evidence |
|---|---:|---:|---|
| 330 bits | 8 | 376.354397 s | [Verified split](traces/330.out) |
| 332 bits, journal enabled | 8 | 882.367626 s | [Verified split](traces/trial332m2.out) |
| 332 bits, fresh repeat | 9 | **356.833465 s** | [Verified split](traces/retry332.out) |
| 340 bits | 8 | Interrupted | [Last report at 361 s](traces/340.out) |

The 332-bit repeat finished 19.52 seconds earlier than the 330-bit run. Those inputs and worker counts differ. The two 332-bit runs share the same product and solver variant. Their average CPU occupancy rose from 3.31 to 7.89 cores while aggregate CPU time fell 3.68%. Scheduling, logging and worker count varied together. The observed wall times cannot isolate the contribution of any one change.

The result establishes an individual factorization. It provides no general time bound, polynomial-time claim or solution to an RSA challenge. The sum was obtained from the factors. No oracle supplying bits of the sum was used.

## How it compares

The closest public comparison by input type and worker count is an approximate four-minute median across balanced 100-digit products. Our fastest run took about 49% longer. The other rows use the public 330-bit RSA-100 value. These are measurements by the respective authors on different machines.

| Implementation | Input | Resources | Elapsed |
|---|---|---|---:|
| This study | Synthetic, 332 bits | AMD EPYC 9V74, 9 workers | 356.83 s |
| [msiqs](https://github.com/danaj/msiqs#siqs-performance-at-a-glance) | Several 100-digit products | M5 Max, 8 threads | ≈240 s |
| [msiqs](https://github.com/danaj/msiqs#siqs-performance-at-a-glance) | RSA-100 | M5 Max, 18 threads | 125.7 s |
| [msiqs](https://github.com/danaj/msiqs#siqs-performance-at-a-glance) | RSA-100 | EPYC 9B45, 48 threads | 31.7 s |
| [cuda-mpqs 1.0.8](https://github.com/drjanosch42/cuda-mpqs) | RSA-100 | RTX 5070 Ti, median of 5 | 51.01 s |
| [cuda-mpqs 1.0.8](https://github.com/drjanosch42/cuda-mpqs) | RSA-100 | H100 SXM, median of 3 | 29.18 s |
| [dmsiqs](https://github.com/danaj/msiqs/blob/master/DMSIQS.md) | RSA-100 | 528 sieve threads | 9.33 s |

Total CPU use was 0.782 CPU-hours in the fastest run here. The upstream project reports 0.40 core-hours on 48 threads and 0.93 core-hours on the cluster. Hardware differences limit the comparison. At 512 bits, [Paderborn University](https://math.uni-paderborn.de/en/ag/arbeitsgruppe-algebra-und-zahlentheorie/forschung/software) reports 700.64 aggregate GPU-hours for RSA-155. That figure describes a separate parallel experiment. It gives no direct forecast for our solver.

## Where to improve

The fastest run spent 352.5 seconds collecting relations (98.8% of elapsed time). The solver reported 0.383 seconds building the matrix, 3.487 seconds for Lanczos and 0.128 seconds testing dependencies. Other work, timer boundaries and rounding account for the balance. With the same collection workload and 4.33 seconds of other cost, a five-minute result needs **19.2% more throughput**. Four minutes requires **49.6% more**.

The eight-worker journal shows why short pilots can mislead. The first 25% of the target took 607 seconds and 863,479 original relations. The final 25% took 42 seconds and a further 145,705 relations. Partial relations accumulate and form cycles as more arrive. The wall clock also reflects changing CPU availability. These thresholds measure progress toward 75,775 usable combinations. They do not count halvings of a candidate set.

| Target reached | Elapsed on journal clock | Original relations | Independent combinations |
|---|---:|---:|---:|
| 25% | 606.975 s | 863,479 | 18,948 |
| 50% | 745.734 s | 1,160,078 | 37,893 |
| 75% | 833.380 s | 1,346,001 | 56,836 |
| 100% | 875.184 s | 1,491,706 | 75,802 |

For the next comparison, reserve identical CPU cores, keep journaling fixed and interleave the original, vector-only and revised-cap builds on the same products at least three times each. Compare median time to a verified split and independent combinations per CPU second. Report timeouts. Freeze the settings before evaluating fresh products at 334–340 bits alongside a general number field sieve baseline.

## Check the result

From this directory, run the following with Python 3.9 or newer. The verifier uses only the standard library.

```sh
python3 -B verify.py
```

The verifier matches input hashes, checks the congruences and proper gcds, reconstructs both factors from each sum and checks all 7,113 paired progress records. The [105 recursive Lucas certificates](results/Primality.json) use 2 as the only seed prime. For each candidate prime n, a complete certified factorization of n−1 and the order tests force the supplied base to have order n−1 modulo every prime divisor of n. Each such divisor must therefore be at least n. Arithmetic can be proved from these files. Timings remain observations.

- [Inputs](data/inputs.csv) are the first acceptable products from deterministic SHAKE-256 streams. Optional `python3 generate.py` checks the public samples with gmpy2 2.3.2. Input generation is separate from the solver.
- [Runs](results/Benchmarks.csv), [fixed-prefix measurements](results/Prefix.csv), [forest comparison](results/Forests.csv), [journal times](results/Progress.csv) and [cycle counts](results/Cycles.csv) accompany the [logs](traces/). The graph comparisons are offline analyses.
- [Source for the note](SIQS_332.typ) uses Typst. Optional `build_proofs.py` regenerates the certificates with python-flint 0.9.0.
- The solver was derived from Dana Jacobsen’s [msiqs at 6051f4c](https://github.com/danaj/msiqs/tree/6051f4cdb825c41e9a3b0d4540448b4aa2b2064f). Page 2 documents the experimental variants. This publication supplies the audit data and independent checker. Reproducing elapsed times would require the experimental build and a comparable host.
