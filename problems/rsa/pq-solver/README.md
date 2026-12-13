# Classical semiprime recovery and the cost of a checkpoint

Dom the Developer · 13 December 2026 · Research preprint

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Original study](source.zip) · [Additional checks](benchmark.zip) · [Timing table](benchmark/timings.csv) · [Measurements](benchmark/measurements.json)

## Findings

The archive split all six new 60–70 digit products and used 131.197 seconds against 175.457 seconds for CADO-NFS. It won four pairings. The ratio of sums is 1.337 and the median paired ratio is 2.918. The two largest size groups include both losses. The independent msiqs program used 5.743 seconds. The single 86-digit calibration compares the two external programs only.

CADO-NFS documents optimization above 85 digits. The primary measurements are below that range. Each cell is one elapsed time, with no variance estimate. The result is limited to this host, input mix and settings. The available data establish neither a general crossover point nor a new asymptotic bound.

One screening gcd suffices to preserve the entire checkpoint success set. In the historical sample it replaces 4,922 screening gcds with 4,096 while retaining 3,764 successes. A lower gcd count is a separate result from the timing comparison. The conditional random-base theorem and the unconditional fixed-chain limit are proved in the paper. The proposed transfer to base 2 at a power cutoff remains conjectural.

## Verify the data

Use Python 3.12 with assertions enabled. The commands below run from this directory after extracting the original package. The benchmark directory is also supplied in the separate ZIP for readers downloading individual files.

```sh
sha256sum -c SHA256SUMS
unzip -q source.zip
(cd PQ_Solver && python3 verify.py)
python3 benchmark/check.py
python3 benchmark/retention.py PQ_Solver | diff - benchmark/retention.json
python3 benchmark/distribution.py | diff - benchmark/distribution.csv
```

The standalone audit verifies the original 447 inputs, 65 square dependencies and the ordinary and structured outcomes. Its three misses are recorded outcomes. The new checker verifies 20 reported splits on seven new products by recursive Lucas certificates, checks the input hash and CADO stage records and rebuilds the timing table. It checks the recorded arithmetic and aggregates. Repeating a search or measuring time requires running the programs.

The [public commitment](https://github.com/DomTheDeveloper/math/commit/d89b0a6ed66baf947e98275dee082705bb219951) records the new inputs and [protocol](benchmark/PROTOCOL.md) before measurement. To rebuild the input CSV, install SymPy 1.14.0 and run `python3 benchmark/fixtures.py | diff - benchmark/inputs.csv`. The optional regeneration of the prime certificates uses `lucas` from the archive’s certify.py on each p and q returned by fixtures.products(). The verifier needs no third-party libraries.

## Repeat the comparison

The original archive is unchanged. It contains its earlier PDF, programs, input fixtures, recorded results and mathematical certificates. The paper at the top of this directory is the expanded version. Use the inputs in benchmark/inputs.csv for the new study. The programs receive no file of answers.

Build the external projects separately following their own instructions and licenses. The program versions used here were [CADO-NFS at 692ecb7e62f0](https://github.com/cado-nfs/cado-nfs/tree/692ecb7e62f0f3bdab88ee44cc60b8ded0ea1a1b) and [Dana Jacobsen’s msiqs at a25e9c3b1527](https://github.com/danaj/msiqs/tree/a25e9c3b1527f33692cc00872e15b97ac91488e0). The former was built with the CMake factorization dependencies and antebuffer. The latter used its default pthread build. The measured host ran Linux with Python 3.12.16, GCC 14.2.0 and GMP 6.3.0 on a Xeon Platinum 8573C. The harness sets the same six-CPU affinity for each engine. Each CADO run starts a local controller and clients on localhost. Preserve the Python dependencies listed in CADO's documentation.

With the built external directories named cado-nfs and msiqs alongside the extracted PQ_Solver directory, run the following in a fresh directory containing these project files.

```sh
mkdir -p baseline/src
cp PQ_Solver/Makefile PQ_Solver/pq.py baseline/
cp PQ_Solver/src/*.py PQ_Solver/src/*.cpp baseline/src/
make -C baseline
python3 benchmark/measure.py --archive baseline --msiqs msiqs/msiqs \
    --cado cado-nfs/cado-nfs.py --out rerun
python3 benchmark/check.py rerun
```

The measurement harness writes each program's elapsed nanoseconds and results. Diagnostic logs stay local. The public file retains selected CADO timing lines for provenance. Internal stage times may overlap or count CPU seconds. Only whole-process wall times are compared. A run with a miss or failure should be reported separately and will not pass the all-splits audit.

During D60-2 a local server connection closed after the workers had stopped. CADO completed the remaining stages and returned the correct pair. D86-1 needed five further collection requests after filtering found too few relations. All of this time is included.

The one-gcd implementation and its dense comparison are in [retention.py](benchmark/retention.py). The finite probability computation in [distribution.py](benchmark/distribution.py) uses counts in cyclic groups and floating-point summation over distinct-prime pairs. It directly enumerates the smallest test as a cross-check. To rebuild the updated paper run `tectonic -X compile paper.tex`.
