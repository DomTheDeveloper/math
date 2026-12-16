# Exact interval tests for semiprime sums

Research note 07 by Dom the Developer, 16 December 2026

[Cost calculator](https://domthedeveloper.com/math/problems/rsa/interval-cuts/) · [Eight-page paper](Interval_Cuts.pdf) · [Timing explorer](https://domthedeveloper.com/math/problems/rsa/interval-cuts/Cut_Timings.html) · [Timing supplement](costs/README.md) · [Original lab](Interval_Cuts_Lab.zip)

The 500-answer theorem concerns supplied comparisons. The bottleneck is obtaining them. The timing supplement adds 360 local tests across six dimensions. Its one fast 2,048-bit product-only example was deliberately constructed with close primes. The 82 ordinary controls remained unsolved from the product alone.

Start with Interval_Cuts.pdf and open Cut_Timings.html in a browser. The interactive file embeds its measurements and works offline. The separate synthetic control sets deliberately include reference factors.

## Verify the retained evidence

From this directory run the following with Python 3.10 or later and assertions enabled.

```sh
python3 -B verify.py
```

This standard-library check verifies small product coverage, threshold formulas, coefficient schedules, all 6,300 decisions on the timed panel, the final products, saved local certificates, exact cover counts and the conditional paths on all 82 large synthetic products. It reads the timing observations. It does not reproduce elapsed time.

## Experiment map

| Program | Scope |
| --- | --- |
| cuts.py | Integer conversion, polynomial products, prefix index, binary controller and single-gcd comparison |
| exhaustive.py | Every distinct odd-prime product below 32,768, all nearby integer sum thresholds below 4,096 and binomial-prefix schedules |
| check_samples.py | Regenerate and check the 48 input products from the preceding sum experiment |
| bench.py | One rotated five-method run per synthetic input |
| hybrid.py | Smaller-factor prefix index and exact degree-six finish, including certificate replay |
| local/interval_lattice.py | Three polynomial bases in 1,120 positioned intervals per basis |
| local/verify_local.py | Reconstruct integer combinations, check the norm and use exact interval subdivision to verify integer roots |
| cover.py | Compressed universal cover counts using integer arithmetic, with no list of terminal intervals |
| simulation.py | Known-answer scoring for 82 synthetic 2,048-bit products at three lattice dimensions |
| render_timing.py | Build the offline viewer from products.csv, results/Costs.csv and results/Cuts.csv |

The local verifier uses a simple independent method for these small degrees. The general theorem uses polynomial-time integer root isolation. The product block code may repeat elements at the right-hand boundary. Such duplication preserves divisibility, the Jacobi zero test and the final gcd under the stated promise. All index entries are evaluated before selecting the first positive block. A single operation count is a proxy consisting of new linear factors, block evaluations and direct small terms. It excludes internal polynomial arithmetic. Cut timers include the decision work and omit the controller update. End-to-end measurements also include setup and recovery.

## Repetition and scope

Re-run scripts in a copy because generated CSV files are replaced. The environment used Python 3.12, gmpy2 2.3.2 and python-flint 0.9.0 for the empirical trials. No dependencies beyond Python are needed for the counts and scoring simulations. The supplied Typst uses Lato, Inter and DejaVu Sans Mono. Output files with Summary in the name and RawTiming.txt are captured console output.

The small recovery routines take N alone. Separate local tests use known factors to select hit and miss intervals, so they measure interval decisions. The 82 large controls include 66 pairings of twelve primes and sixteen independent products. The large experiment checks coverage after 500 adaptive comparisons scored from known factors. Only 27 distinct smaller primes occur. No large interval search or large lattice reduction was run. The general 500-answer result remains conditional. The exact product-based comparator has exponential worst-case cost in bit length.

The background references are [Costa and Harvey](https://arxiv.org/pdf/1201.2116) and [Harvey and Hittmeir](https://arxiv.org/pdf/2202.12401). See pages 4–7 for the precise lattice derivation, rounding and scope of the bound.
