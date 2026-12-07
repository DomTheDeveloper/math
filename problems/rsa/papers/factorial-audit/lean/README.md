# Formal scope and provenance

By **Dom the Developer** · December 6, 2026

This complexity audit reuses the existing **Factor Recovery** arithmetic
formalization. It introduces no copied or modified Lean source. The
[provenance record](../artifacts/formal-provenance.json) records a fresh integrity
check of the existing source files, compiler receipts, and declaration logs.
**No new Lean compilation or kernel audit was performed for this paper.**

## Immutable source and recorded verification

The inspected repository snapshot is
[`b6e1f64756aa619b3d1feb4ab8b1872c17afee24`](https://github.com/DomTheDeveloper/math/tree/b6e1f64756aa619b3d1feb4ab8b1872c17afee24).

- [Original arithmetic module](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/lean/projects/factor-recovery/FactorRecovery.lean).
- [Implementation arithmetic contracts](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/lean/projects/factor-recovery/Implementation.lean).
- [Original declaration audit](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/lean/projects/factor-recovery/Audit.lean) and
  [implementation declaration audit](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/lean/projects/factor-recovery/ImplementationAudit.lean).
- [Existing formal-scope guide](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/lean/projects/factor-recovery/README.md).
- [Latest verification receipt](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/artifacts/factor-recovery/implementation/lean/verification.json),
  [recorded build log](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/artifacts/factor-recovery/implementation/lean/build.log), and
  [recorded axiom log](https://github.com/DomTheDeveloper/math/blob/b6e1f64756aa619b3d1feb4ab8b1872c17afee24/problems/rsa/artifacts/factor-recovery/implementation/lean/axioms.log).

The project pins **Lean 4.19.0** and **Mathlib v4.19.0**. The recorded compiler is
Lean 4.19.0, x86_64-unknown-linux-gnu, commit `6caaee842e94`, Release. The recorded
checks used an existing built Mathlib cache; a fresh dependency build was not
performed. Both modules and both declaration audits have recorded exit code zero,
with warnings treated as errors.

There are **54 theorem declarations and four definitions**, with all **58 public
declarations** represented in the latest audit log. Its observed dependencies are
limited to `propext`, `Classical.choice`, and `Quot.sound`. The new integrity check
confirmed that every current source/configuration hash in the latest receipt
matches, that the files match the immutable snapshot above, and that the full
declaration inventory and per-declaration axiom sets agree with the receipt.

A lexical scan of the four Lean source/audit files found no `sorry`, `admit`,
`native_decide`, `unsafe`, custom `axiom`, `Lean.trustCompiler`, `Lean.ofReduce`, or
`Lean.ofReduceBool`. This source scan and the matching historical logs are
provenance checks; they are not a new execution of Lean.

## Which claims the existing Lean code proves

Write \(N=pq\), \(q\le p\), and \(B=\lfloor\sqrt N\rfloor\).
Except where indicated, the semiprime theorems assume that both factors are
natural primes, and include prime squares and the prime 2.

| Claim | Declaration(s) | Exact scope |
| --- | --- | --- |
| Factorial recovery | `factorial_selector`, `factorial_selector_mod` | The gcd of \(N\) with \(B!\), or its residue modulo \(N\), equals \(q\). The cost of obtaining the factorial is not proved. |
| Other factor | `recover_other_factor` | Exact division of \(pq\) by positive \(q\) returns \(p\). |
| Support transfer | `selector_from_factorial_support` | An \(R\) satisfying \(R\mid B!\) and \(q\mid R\) has gcd \(q\) with \(N\). These are supplied hypotheses. |
| Terminal-window criterion | `terminal_selector_iff`, `terminal_selector_values` | For the product over \([\max(2,B-w),B]\), success is exactly \(B\bmod q\le w\); the gcd is either 1 or \(q\). |
| Sufficient families | `terminal_small_factor`, `terminal_close_gap` | Success follows from \(q\le w+1\) or \(p-q\le2w\), respectively. |
| Exact correction and balanced selector | `correction_times_denominator`, `balanced_correction_selector` | \(A(n)(\lfloor n/2\rfloor!)^2=n!\), where \(A(n)=n!/(\lfloor n/2\rfloor!)^2\). If \(p<4q\), then \(\gcd(N,A(B))=q\). |
| Upper-half product | `upper_half_selector` | The full interval \([\lfloor B/2\rfloor+1,B]\) retains \(q\). |
| Local lift arithmetic | `lift_product_expansion`, `lift_mod_reduction`, `binary_even_digit_cases`, `binary_odd_digit_cases` | Product expansion, cross-term reduction under the stated divisibility hypothesis, and binary digit alternatives. |
| Streamed evaluation | `Implementation.streamProduct_eq`, `Implementation.streamProduct_gcd`, `Implementation.streamProduct_reverse` | The modular list fold has the expected product residue and gcd; reversal preserves it. |
| Prefix budgets | `Implementation.prefix_length_contract`, `Implementation.completed_prefix_contract` | Bounds and completeness for a supplied list prefix. |
| Verified split and saturated batch | `Implementation.proper_divisor_split`, `Implementation.proper_gcd_split`, `Implementation.saturated_batch_has_proper_probe` | Proper-divisor extraction; a saturated product of positive terms below \(N\) contains an individual proper gcd probe. |
| Exact balanced gap cutoff | `Implementation.balanced_window_gap_iff` | If \(p<4q\) and \((w+1)^2<q\), terminal success is equivalent to \(p-q\le2w+2\). |
| Numerical width specialization | `Implementation.balanced_2048_gap_iff`, `Implementation.quadratic_2048_count` | At width \(2048^2\), the cutoff is \(8,388,610\) and the inclusive term count is \(4,194,305\). The specialization retains the balance and width hypotheses. |

Declaration names in the table are relative to the `FactorRecovery` namespace.
The original module also proves seven named numerical witnesses for
nonmonotonicity, odd correction, higher prime powers, unrelated-modulus reduction,
filter intersection, terminal failure, and terminal success. The implementation
module includes the near-square integer control and a saturated composite witness.
The complete declaration inventory is in the provenance JSON and existing audits.

## What these proofs do not establish

The companion does **not** formalize all of the paper's mathematical theory.
The following remain separate paper arguments, literature results, or unresolved
obligations:

- General local-residue candidate counts and complete lifting counts.
- The full weighted and unweighted dyadic telescoping products.
- The prime-power valuation identity and its binary-digit interpretation.
- Polynomial-time reductions between the binomial-gcd operation and semiprime factoring.
- The infinite terminal-window counterfamily using Bertrand's theorem.
- Total bit-operation, memory, and preprocessing bounds, including Pollard–Strassen
  and GNFS asymptotics.
- Python interpreter, parser, library, or full execution-trace correctness.
- A general efficient factor selector, RSA-2048 factorization, cryptographic
  security theorem, or global optimality result.

In particular, a theorem identifying a successful expression does not establish
its evaluation cost. Instantiating a window width with a polynomial in input
length does not turn an arithmetic identity into a formal complexity proof. The
new paper's asymptotic comparisons and finite numerical checks must be read with
their own stated scope.

## Receipt history and hashes

The older original-module receipt still matches `FactorRecovery.lean`,
`Audit.lean`, and `lean-toolchain`. Its hashes for `lakefile.toml` and `check.sh`
precede the implementation extension and differ from the current project. The
latest implementation receipt matches all eight current source/configuration
files and is the appropriate reference for the combined project.

| Current source/configuration file | SHA-256 |
| --- | --- |
| `FactorRecovery.lean` | `9b16615a74572baaf8656c417a0c1c9f96132b467b6f2250467384e04e4905d6` |
| `Implementation.lean` | `0d14fe7c44fb9d6364935c8c27b7b22fc4d3952b21bfa762bcd28bf474ff10b8` |
| `Audit.lean` | `421e8ecca094a2704c999382a5607b2b9a76f580b71600252a6ae4de8638d429` |
| `ImplementationAudit.lean` | `6bc4013c13bb05826cf16ca21f1d4c3a592f338f273ddff3f3a98021d250d652` |
| `lakefile.toml` | `61d13453c0492beff449c5c783b549407328b3d525768038520fe65a50a92016` |
| `lean-toolchain` | `55e97be96000b5e9e290c9e74482e5e317861499a5540353ce845471bded8cea` |
| `check.sh` | `689e8553f046fa712f3ca109664ccc18f66f88d3023f819e0f33d1769fd02352` |
| `README.md` | `711d511875209eb3dfbd179338c03facbe1fd1a28a6a71f38906e34f63b322ff` |

| Latest evidence file | SHA-256 |
| --- | --- |
| `verification.json` | `cbca5e29e135a1909d99dd768762567bb2070b5dfeb539112010915a55fe71ae` |
| `build.log` | `d7433934ae70ca4c5535fa846c788a41151f858fc9c37709a85b36767d6eefa9` |
| `axioms.log` | `5cfa26216bcf2caa2b3ba9f79615377fc049ee8d370eed2abcd619a3459a7857` |

The provenance JSON preserves the exact immutable URLs, computed hashes, check
results, source inventory, and observed axiom sets. Its `PASS` status refers to
these integrity checks, not to a new Lean build or a new factoring result.
