# Sawtooth evaluation: bounded reproducibility scripts

**Dom the Developer — December 6, 2026**

These scripts accompany [Four Routes to Efficient Evaluation](../../papers/sawtooth-polytime/next-steps.pdf).
They check mathematical operators on small fixed inputs. They are not a
general factor-recovery program or a cryptographic benchmark.

## Reproduce

Run with Python 3 from this directory:

```text
python bounded_checks.py
python spectral_identity_checks.py
python make_figures.py
```

The checks use the standard library. Figure generation additionally uses
NumPy and Matplotlib. The recorded Python version is 3.12.16. Fresh outputs
are written beside each script; preserved publication records are in
[artifacts/sawtooth-polytime](../../artifacts/sawtooth-polytime/).
The figure program writes PDF, SVG, and PNG files into a local figures folder.

## Scope

- `bounded_checks.py`: all N=2,...,4096 at endpoints 2,3,5,8,13,21,34,55,64
  with B<=N; 36,668 cases. Operator calls reject N>4096 and B>64. Powered
  sum/product checks use binary64 with exact residue argument reduction;
  the Ramanujan transform uses exact rational arithmetic. Exact divisor
  counts serve as validation data.
- `spectral_identity_checks.py`: independent exact identity check for
  N=1,...,256 and B=2,...,64, including B>N; 16,128 cases. The identity
  is valid on this larger rectangle.
- `make_figures.py`: analytic filter-degree bounds and supplied-factor
  parabola illustrations. Supplied factors are not claimed as new outputs.

The exact proofs establish the general results. Finite checks detect
implementation and transcription errors; they do not prove asymptotic
runtime. Binary64 checks are not interval certificates. The combined
harness timing includes validation and table setup. Peak memory was not
measured, and no first-answer or amortized factoring runtime is inferred.

[Reading page](../../papers/sawtooth-polytime/) ·
[Complete bundle](../../papers/sawtooth-polytime/research.zip)
