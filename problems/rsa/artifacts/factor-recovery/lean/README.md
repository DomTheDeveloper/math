# Formal verification record

By **Dom the Developer**.

These receipts accompany the [36-theorem arithmetic companion](../../../lean/projects/factor-recovery/).

- `verification.json`: version, source hashes, declaration inventory, proof scope, and exit codes.
- `build.log`: source compilation with warnings treated as errors.
- `axioms.log`: dependency audit for all 36 theorems and 3 definitions.

The source and audit were checked using Lean 4.19.0 and an existing built Mathlib
v4.19.0 cache. A fresh Lake dependency build was not performed. The receipt
establishes the stated arithmetic formalization, not the paper's asymptotic
arguments or a fast general factoring algorithm.
