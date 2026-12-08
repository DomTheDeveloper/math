# Verification scope

**Dom the Developer · December 8, 2026**

## Supported result

The eight-page paper reports six complete-domain interval calculations on the
fixed known inputs 15, 35, 143, 2491, 5183 and 5353. They have 4–13 bits. Each
moment interval has width at most 1/8. Adding the finite concentration theorem's
error bound gives a sum interval containing exactly one integer. Exact rational
post-checks confirm the independently known sum and the recorded squared-distance
enclosure. All six recorded squared-distance widths are below 0.85 sqrt(N).

The stated theorem assumes a product of distinct odd primes p > q >= 3 with
p/q < 2. That promise is not inferred from the product's bit length. Known
factors are used only after integration for verification. The integration
program accepts the fixed public input N and refuses arbitrary target inputs.

## Arithmetic trust boundary

The scientific interval program uses mpmath 1.3.0, with 50 decimal digits of
interval precision. The grid counterexample uses 60 digits. The arithmetic,
square-root, sine, exponential and pi enclosures supplied by mpmath.iv are
trusted. Its [official documentation](https://mpmath.org/doc/current/contexts.html#arbitrary-precision-interval-arithmetic-iv)
describes interval support as experimental.

Exact rational coverage, endpoint comparisons, independent implementation
review and deterministic replay do not formally verify that backend. The
package contains written analytic proofs and numerical certificates under this
trust boundary. No Lean kernel or other proof-assistant verification is claimed.

## What was replayed

The unchanged [independent verifier](code/verify_replay.py) repeats every fixed
interval calculation and compares all recorded mathematical enclosures and
evaluation counts. It checks complete rational partition coverage, the unique
integer sum, exact rational true-Q containment, and the 0.85 sqrt(N) width bound.
All six cases pass. The original [verification receipt](verification.json) is
preserved without modification.

The unchanged [grid audit](code/sampling_audit.py) repeats 65 node-energy
evaluations and 90 interval or structural checks. The frozen [sampling record](data/sampling_results.json)
establishes that the five specified grid ratios differ from each other by less
than 2 × 10^(-10000), while all differ from the continuous moment by more than
2.7812, conditional on the analytic theorem. The audit does not evaluate the
true integral or compute the tiny discrete ratios numerically.

The publication helper runs both programs in a temporary directory. It checks
the deterministic sampling fields, allowing timing and environment observations
to vary. It leaves every published input and evidence file unchanged:

```bash
python -m pip install -r requirements.txt
python code/reproduce.py
```

The [publication check record](publication-checks.json) describes the local
package checks. These supplement the frozen scientific receipt.

## Analytic evaluation costs

The paper supplies a Fourier truncation certificate, a term-count lower bound
restricted to retaining original Fourier terms under a uniform-kernel error
criterion, and expected proposal counts for two specified uniform rejection
samplers. None is a lower bound for every evaluator or for factorization.

The integer-window Taylor construction has a proved analytic panel count and
polynomial degree bound. Its total bit-cost statement is conditional on
validated elementary, endpoint, coefficient and arithmetic routines with
polynomial cost at the requested precision. That construction is unimplemented
and has no timing record. Integral budgets cover geometry, coefficient,
integration and accumulation errors; final numerical division must be enclosed
separately. The six implemented interval experiments are a different method.

All six costs are accounted for in the paper: reusable build/import work, input
setup, online calculation, verification, index storage and peak storage.
Measured fixture timings are not used to infer asymptotic scaling.

## Manuscript and publication provenance

The final manuscript has eight pages. Tectonic compiled it successfully with
no warnings, errors, or overfull/underfull box alerts. All rendered pages were
visually reviewed. The original [PDF review receipt](pdf-review.json) retains
its source-workspace rendering paths; those temporary images are not part of
the public package.

The [publication manifest](publication-manifest.json) maps 16 scientific
artifacts to their organized code, data, proofs and figures paths. Every mapped
file is byte-identical to its completed research-note source. In particular:

| Artifact | SHA-256 |
|---|---|
| paper.pdf | `4b99048a153f01082c5d05db00b1be2dc1fa4ea807de505d40d2172f23886927` |
| paper.tex | `c47fd9de6982d63f95a73b0e3b09f53549682e829c858b0e8cb69ca77158a868` |

The reading page, path-adjusted README, staging helpers and publication records
are packaging additions. The manuscript, frozen result objects, original
scientific programs, proof notes and figures are preserved. The [source archive](source.zip)
contains this organized project; [SHA256SUMS](SHA256SUMS) records its files.

## Remaining limits

No large-modulus or 2048-bit recovery trial was performed. No general
polynomial-time classical factoring algorithm, cryptographic security break,
or universal impossibility theorem is claimed. The remaining research goal is
an efficient certified evaluator with a complete error and cost analysis.

[Reading page](index.html) · [Detailed note](README.md) · [RSA catalog](../index.html)
