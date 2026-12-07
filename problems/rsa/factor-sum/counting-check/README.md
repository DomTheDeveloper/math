# Prefix-count validation

Author: **Dom the Developer**

Run the fixed, bounded checks using Python 3.8 or later:

```sh
python verify.py
```

The script writes `results.json` beside itself. It uses only Python's standard
library. No network access, external datasets, factoring package, or
cryptographic target is used.

The cohort consists of all 276 unordered pairs of distinct odd primes below
100. The counting and residue functions receive only `N` and a chosen modulus;
the known factors are used to construct controls and check the conclusions.
The script records the 2,760 prefix checks and 2,645 coprime-modulus recovery
checks described in the accompanying note. It also independently checks the
singleton criterion for every unit product class modulo every integer from 2
through 300.

The counts, candidate histogram, and operation counters are reproducible.
Wall-clock timings and platform descriptions depend on the local environment.
Timings are incidental observations, not comparisons with optimized factorers.

The mathematical proof applies beyond the bounded controls. These computations
do not prove a fast general algorithm and do not establish an RSA factorization.
