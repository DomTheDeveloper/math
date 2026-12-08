# Reproducible arithmetic

by Dom the Developer

The original four arithmetic scripts use only the Python standard library.
The added disposable RSA-2048 experiment driver uses `cryptography` and
`sympy`; it generates fresh synthetic fixtures and accepts **no arbitrary
target input**.

| Script | Purpose |
|---|---|
| [benchmark_inverse_tent.py](benchmark_inverse_tent.py) | Exact inverse function and fixed 2048/4096/8192-bit arithmetic benchmark |
| [check_small_inverse.py](check_small_inverse.py) | Complete small-grid comparison against a literal recurrence |
| [validate_depth_comparisons.py](validate_depth_comparisons.py) | Bounded known-prime checks, first-gap classification, and fixed escape examples |
| [check_multiplier_extension.py](check_multiplier_extension.py) | Generalized fold inverses and affine identities on small grids |
| [disposable-rsa2048/run_experiment.py](disposable-rsa2048/run_experiment.py) | Frozen, unchanged source of the ten-modulus synthetic RSA-2048 diagnostic; fixed 18-depth schedule and two identical-output evaluators |

From the project directory:

~~~sh
python code/check_small_inverse.py
python code/validate_depth_comparisons.py
python code/check_multiplier_extension.py
python code/benchmark_inverse_tent.py
~~~

The four original scripts write replay JSON/CSV files beside their source.
Frozen publication receipts remain in ../experiments/ and are not overwritten.
Their exact outputs and check counts should reproduce; observed timing samples
vary. The new synthetic driver has a separate fresh-fixture workflow below.

From the code directory, the inverse function is importable from its module:

~~~python
from benchmark_inverse_tent import inverse_tent_grid
assert inverse_tent_grid(2, 35, 10) == (8, 27)
~~~

The large benchmark uses generic deterministic odd denominators and target 2.
It measures inverse arithmetic. The depth-comparison driver processes only
its explicit small prime pairs, with products below 10000; it is a bounded
mathematical validator, not an arbitrary-size factor-recovery interface.

## Frozen final results and optional fresh fixtures

The saved diagnostic recovered **0 factors from ten generated RSA-2048
moduli**. All 180 modulus/depth cases had both signed gcds equal to 1.
Sharing repeated squarings changed the sum of ten per-modulus median batch
times from **0.867028788 s to 0.254038483 s**, about **3.41× faster**.
Each batch includes all 18 depths; the speedup concerns evaluation only.
No fast N-only selector or general factor-recovery algorithm is supplied.

- [Recorded 2048-bit outputs](../experiments/rsa2048_fold_results.json)
- [Protocol fixed before fixture generation](../experiments/final_protocol.json)
- [Exact small selector checks](../experiments/fold_selection_checks.json)
- [Experiment methodology and cost ledger](../rsa2048_fold_report.md)
- [Selector and aggregate theorem audit](../fold_selection_theorems.md)

The experiment source is frozen unchanged. To run it again from the project
directory in an environment with its dependencies:

~~~sh
python -m pip install cryptography sympy
python code/disposable-rsa2048/run_experiment.py
~~~

This generates ten new disposable RSA-2048 fixtures and writes outputs beside
that driver, inside `code/disposable-rsa2048/`. It does not overwrite the frozen
publication records in `experiments/`. The factors are generator truth used
only for validation; they are not recovered outputs. New moduli and timings
will differ from the saved run. Standard probable-prime generation and extra
probable-prime checks are used, without primality certificates or a claim of
complete FIPS validation.

## Rebuild the publication

From the project directory:

~~~sh
python verify_publication.py
python verify_final_results.py
python render_figures.py
python render_final_figures.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python package_source.py
~~~

The final verifier checks frozen records; it is separate from generating a new
synthetic campaign. Matplotlib and NumPy are required for figures. Tectonic
can replace the two `pdflatex` calls. The final figures are
[finite-grid displacement](../figures/final-displacement-grid.svg),
[recorded evaluator timings](../figures/final-evaluation-timings.svg), and
[exact small-product densities](../figures/final-depth-density.svg), with PNG
and PDF companions in the same directory.

Original source hashes are preserved with the measured receipts. The original
8192-bit inverse benchmark and the actual 2048-bit generated-modulus diagnostic
remain separate experiments with different claims.
