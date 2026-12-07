# Lean source: reversible prime-pair geometry

By **Dom the Developer**.

## Verification status

**Source-only formalization: not compiled or kernel-verified in this environment.**

No Lean or Lake compiler was installed in the available runtime, no preinstalled compiler was found in the checked runtime locations, and an AXLE tool was not available. The source and audit commands are provided for a targeted check in the repository's pinned environment. The publication must not describe this source as machine-verified until that check has succeeded.

The mathematical proofs in the paper and exact rational checks in the Python programs are separate evidence. They are not a substitute for Lean compilation.

## Pinned environment

- Lean: `leanprover/lean4:v4.35.0`.
- Mathlib commit: `56a005855ea17e0b0958f73ec801ae140b0a1679`.

These match the observed root Lean project's toolchain and mathlib revision.

## Targeted reproduction

In an environment with the pinned Lean toolchain and Lake installed, run from this directory:

```bash
lake update
lake exe cache get
lake --wfail build PrimePairGeometry
lake env lean Audit.lean
```

The first two commands fetch the pinned dependencies and their compiled cache. The build targets only this small library. The final command reports the actual axiom dependencies for every theorem. Record the command output, toolchain version, and source commit before changing the status to verified.

The repository's Lean policy prohibits using GitHub Actions as the iterative edit/compile loop. No workflow was added or dispatched for this source.

## Scope

The file contains 23 theorem statements covering:

- The Pythagorean polynomial identity.
- Circle normalization, strict containment, and positive height.
- Inversion of the product-radius map.
- Coordinate ratios, exact recovery of factor squares, and positive square roots.
- Triangle barycentric normalization, positivity, inverse coordinates, and product.
- The normalized parabola relation and its explicit inverse.

All theorem hypotheses are explicit. In particular, denominators are required to be nonzero, and positive-root recovery requires positive inputs. The theorems apply to supplied real inputs; primality is not needed for these coordinate identities.

## Explicit exclusions

This file does not select a factor point from `N`, formalize a polynomial runtime for such a selector, certify arbitrary cryptographic inputs, or establish a general fast factorization algorithm. Its inverses consume coordinates that already encode the supplied pair.

The proof source contains no placeholder proof terms or newly declared axioms. Because the file has not been compiled here, successful elaboration and the terminal axiom audit remain open verification tasks.
