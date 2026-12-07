# Lean companion: Locating the Sawtooth

**Dom the Developer - December 6, 2026**

## Verified environment

- Lean **4.19.0**, release commit **6caaee842e94**.
- mathlib release dependency **v4.19.0**.
- Main source: LocatingSawtooth.lean.
- The build-receipt.json records the compiler result, source SHA-256, theorem
  names, and axiom-audit result.
- The build.log and axiom-audit.log retain actual compiler output.

The submitted file was compiled directly against an already populated compatible
mathlib cache. It contains no sorry, admit, custom axioms, or native-decide
proofs. AxiomAudit.lean prints the foundational axiom dependencies of every
theorem. Standard Lean/mathlib foundational axioms can appear in that report;
the claim is that no additional assumptions are introduced as axioms.

## Rebuild with Lake

Install the pinned Lean toolchain with elan, then run from this directory:

~~~bash
lake update
lake exe cache get
lake build
lake env lean AxiomAudit.lean
~~~

The package declaration pins mathlib to the release tag matching the Lean
toolchain. These commands use the user's normal Lean/mathlib installation.

For an existing, compatible local cache, the companion script provides the
direct-compiler route used to generate the receipt:

~~~bash
LEAN_BIN=/absolute/path/to/lean \
MATHLIB_DIR=/absolute/path/to/mathlib \
python3 check_local.py
~~~

This script compiles the source, creates a complete axiom-audit module, runs it,
and updates the build receipts. It does not download dependencies.

## Mathematical scope

The checked statements cover:

1. Natural-number row offsets
   \(B_r=(r-1)(r-2)/2\) and \(C_r=r(r-1)/2\), with the necessary \(r\ge2\)
   hypotheses.
2. The row-boundary and rank-recovery identities, including
   \(C_r=B_r+r-1\), \(x_R-x_L=r-1\), and \(x_V-x_L=s-1\).
3. Exact integer-coordinate rotation \((x,y)\mapsto(-y,x)\), its inverse and
   injectivity, and the difference between rotating an existing vertical guide
   and drawing a new vertical projection.
4. All four feature coordinates and their rotated coordinates.
5. The exact recovery of \(p\) and \(q\) from the selected coordinate \(u_L=-2p\).
6. A **conditional** selector theorem: if a function returns that selected
   coordinate for every promised ordered prime pair, the displayed arithmetic
   decoder returns the pair. The hypothesis does not assert that such a fast
   selector has been constructed.
7. Peak extraction
   \(\gcd(pq,p\,p_-)=p\) under explicit coprimality, and its consequence for
   distinct prime \(q,p_-\). The equality case \(q=p_-\) is separate.
8. Injectivity of ordered products of two primes, using actual Nat.Prime,
   with both order hypotheses.
9. Exact values for the example \(91=13\cdot7\), including the four feature
   points, rotation, gcd, decoded pair, and the primality of 7, 11, 13 and 17.

The geometric theorems use the integer lattice containing the exact vertices;
the paper's continuous drawing is an interpolation of these samples.

## Explicit limits

The source accepts ranks and prime values as parameters. It does not implement
or formalize the prime-counting function, the nth-prime function, or a proof that
a supplied predecessor/successor is the immediately adjacent prime.

The paper separately proves interpolation statements, the eligible-row interval,
and its candidate count. Those continuous and prime-enumeration statements are
not covered by this Lean file.

No theorem in this package asserts an efficient N-only selector, a polynomial
running-time bound, or a new factoring algorithm. The reduction identifies
exactly what such a selector would have to supply.
