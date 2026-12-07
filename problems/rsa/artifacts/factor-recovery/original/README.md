# Factorization framework: proofs and bounded checks

Read factorization-framework.md for the complete argument, guarantees, counterexamples, and remaining open step in this construction.

## Contents

- factorization-framework.md — self-contained report.
- verify_framework.py — exact verification on all semiprimes below 65,536; Python standard library only.
- verification-results.json — recorded exact checks and counterexamples.
- promised_family_examples.py — generated close-factor examples from 16 to 256 bits.
- promised-family-results.json — inputs, factors, products, results, and descriptive timings.
- manifest.json — checksums of the delivered files.

## Reproduce

Run the core audit:

    python verify_framework.py

The separate generated-example program requires python-flint; version 0.9.0 with FLINT 3.6.0 was used:

    python promised_family_examples.py

Both programs write their result JSON next to the source. The first uses no third-party dependency. No external input, public-key target, or network access is required.

## Interpretation

The files establish exact mathematical properties and polynomial runtime for explicit promised families. They do not implement or claim a general polynomial-time semiprime factorization algorithm.

Known factors in the audit classify hypotheses and verify answers. The terminal-product evaluator receives only the product N and its fixed width exponent. The valuation checkers receive a prime intentionally, and therefore are not themselves proposed N-only solvers.

The 256-bit example belongs to a deliberately close-factor family. It and the other generated examples also pass the first Fermat square check. Their results cannot support claims about general 256-bit semiprimes, cryptographic security, or global optimality.
