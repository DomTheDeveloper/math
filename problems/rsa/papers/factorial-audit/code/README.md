# Bounded reproducibility verifier

By Dom the Developer.

Run `python3 verify.py` from this directory. Python 3.8 or newer and its standard
library are sufficient. The script accepts no command-line arguments and writes
`../artifacts/verification.json` and `../artifacts/complexity-scales.csv`.

## Scope

The fixed domain consists of all 1,081 unordered pairs of primes at most 199,
including 46 prime squares. It is **not** every semiprime below 199 squared.
Known generating factors are used to check the following exact identities:

- The factorial-gcd recovery formula and reduction modulo the semiprime.
- The weighted dyadic factorial identity and the unweighted gcd selector.
- The first-selector theorem for `p < 4*q`, the absence of later successful
  selectors in that family, and valid modular division in that balanced case.
- The binary valuation identity and the binomial-gcd valuation reference.
- The exact terminal-window criterion for every width from zero through the
  integer square root, with additional checks at widths `b` and `b*b`.
- The promised close-factor gap guarantee for those polynomial widths.

Fixed examples reproduce the 20-bit terminal-window failure, the CRT
counterexample, and the nonmonotone binomial predicate from the audited thread.
The reported 80-bit example is checked only for its supplied product, bit length,
integer square root, and block counts. Its factor recovery, timing, and memory
measurements are not rerun.

## Interpreting the complexity table

The CSV records the leading scales `2^(b/2)` and `2^(b/4)` for the direct and
batched constructions. It also records the leading **heuristic** GNFS expression
with its `o(1)` term omitted. The calculations use `N = 2^b` as a boundary proxy;
actual `b`-bit inputs satisfy `2^(b-1) <= N < 2^b`.

These are mathematical scale calculations. They are not timings, calibrated
operation counts, security-strength estimates, or evidence of RSA-2048 recovery.
Finite checks supplement the proofs; they do not establish universal correctness
or an asymptotic speed claim.
