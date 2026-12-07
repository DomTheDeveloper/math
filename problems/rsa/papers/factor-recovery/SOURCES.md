# Sources and editorial record

**Author:** Dom the Developer
**Date:** December 6, 2026, Pacific time
**Conversation named by the user:** Prove Factor Recovery

## Complete recovered artifact

Seven files are preserved byte for byte in [the original record](../../artifacts/factor-recovery/original/):

| File | Role |
|---|---|
| factorization-framework.md | Mathematical framework, proofs, examples, and paths forward. |
| verify_framework.py | Exhaustive bounded audit and named counterexamples. |
| verification-results.json | Original exact results, timing, environment, and source hash. |
| promised_family_examples.py | Five generated close-factor examples. |
| promised-family-results.json | Original inputs, factors, results, and timings. |
| README.md | Original reproduction and scope. |
| manifest.json | Original sizes and hashes for the six other files. |

Source report SHA-256: 61dbef20724014ce8222f821c400cc75ffac8d8f87ad12ea0b1c967b62f1d8ab.

Original verifier SHA-256: 11bd5c7b1a55c708def8359274e4163c9049641a1a84f6442c29b9459d82732c.

The document date is retained; storage timestamps are not treated as experiment dates. The conversation summary records requests about modulo 1/5, recovery constructions, low-bit guarantees, optimization, a polynomial-time framework, and RSA-2048 recovery/security.

**Retrieval limit:** the archive was recovered in full, but a complete message-by-message chat transcript was not. The publication does not invent missing assistant replies or claim every exchange was retrieved.

## Editorial additions

All ten substantive sections of the original report are retained. Paths forward becomes section 13 after three additions. The original remains unchanged.

Additions comprise the abstract and provenance note; explicit precision hypotheses; the general coprime-modulus count and fixed-base lifting proof; the upper-half selector proof; the input promise for the binomial-gcd reduction; three exact figures; RSA-2048/security/optimality scope; a fresh replay; a cost ledger and request map; and a separately verified Lean companion.

The implementation extension adds the standard-library program and its 2048-bit examples. Section 12 defines the actual scanned product and budget, proves the saturated-batch refinement and balanced prime-gap cutoff, and records the distinctions between a verified integer split, a prime-pair fixture, and an unresolved result. The deliberately close integer-factor control has a composite larger factor; it is not presented as a semiprime benchmark. The negative control uses two independently certified 1024-bit Proth primes. A fourth exact figure shows which dyadic selectors were evaluated within the cap; it is not a factoring success-rate graph.

The [original implementation record](../../artifacts/factor-recovery/implementation/recorded-run.json) retains its observed total time of 22.405889609999576 seconds for the full synthetic semiprime attempt. The [publication replay](../../artifacts/factor-recovery/implementation/replay.json) is a separate observation. The original implementation bundle, regression log, and raw record are retained separately from newly generated validation evidence. This extension preserves the December 6, 2026 publication date and the sole public byline Dom the Developer.

Legacy roman-font TeX commands were normalized for MathML without changing their meaning. The edited paper adds primary references for background, without claiming historical priority or peer review.

## Verification

[The replay wrapper](../../code/factor-recovery/replay.py) verifies all original manifest entries and reproduces every exact result field. Timings and environments are retained as new observations. It checks 1,501,715 assertions with zero failures.

All nontiming fields of the five generated examples match. Each also passes the first Fermat check. These favorable inputs establish no general-input speed result.

The [Lean scope](../../lean/projects/factor-recovery/README.md) and [receipt](../../artifacts/factor-recovery/lean/verification.json) identify the 36 theorems and 3 definitions checked in Lean 4.19.0 using the existing Mathlib v4.19.0 cache. Compiler and audit exit codes are zero. A fresh dependency build was not performed.

## Primary and author-hosted references

- [Soundararajan, Bertrand's Postulate](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf): prime intervals and valuations. Equation (1) includes the required factor 2; the initial displayed proposition omits it.
- [Granville, Arithmetic Properties of Binomial Coefficients](https://www.cecm.sfu.ca/organics/papers/granville/paper/binomial/html/node2.html): Kummer's carry interpretation.
- [Rivest, Shamir, Adleman (1978)](https://people.csail.mit.edu/rivest/pubs/RSA78.pdf): original RSA construction.
- [Handbook of Applied Cryptography, Chapter 3](https://cacr.uwaterloo.ca/hac/about/chap3.pdf): reductions and the distinct factoring/RSA-inversion definitions.
- [Shor](https://arxiv.org/abs/quant-ph/9508027): polynomial-time quantum factoring.
- [Agrawal, Kayal, Saxena](https://annals.math.princeton.edu/2004/160-2/p12): polynomial-time primality testing.
- [Python mathematical functions](https://docs.python.org/3.10/library/math.html): exact integer square roots, gcds, and binomial coefficients.
- [Python built-in functions](https://docs.python.org/3.10/library/functions.html#pow): modular exponentiation and inverses.
