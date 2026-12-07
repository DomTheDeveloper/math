# Reproducible arithmetic

by Dom the Developer

All four scripts use only the Python standard library.

| Script | Purpose |
|---|---|
| [benchmark_inverse_tent.py](benchmark_inverse_tent.py) | Exact inverse function and fixed 2048/4096/8192-bit arithmetic benchmark |
| [check_small_inverse.py](check_small_inverse.py) | Complete small-grid comparison against a literal recurrence |
| [validate_depth_comparisons.py](validate_depth_comparisons.py) | Bounded known-prime checks, first-gap classification, and fixed escape examples |
| [check_multiplier_extension.py](check_multiplier_extension.py) | Generalized fold inverses and affine identities on small grids |

From the project directory:

~~~sh
python code/check_small_inverse.py
python code/validate_depth_comparisons.py
python code/check_multiplier_extension.py
python code/benchmark_inverse_tent.py
~~~

Replay JSON/CSV files are written beside their source. Frozen publication
receipts remain in ../experiments/ and are not overwritten. Exact outputs
and check counts should reproduce; observed timing samples vary.

From the code directory, the inverse function is importable from its module:

~~~python
from benchmark_inverse_tent import inverse_tent_grid
assert inverse_tent_grid(2, 35, 10) == (8, 27)
~~~

The large benchmark uses generic deterministic odd denominators and target 2.
It measures inverse arithmetic. The depth-comparison driver processes only
its explicit small prime pairs, with products below 10000; it is a bounded
mathematical validator, not an arbitrary-size factor-recovery interface.

Original source hashes are preserved with the measured receipts.
