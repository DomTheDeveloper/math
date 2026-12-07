# Factor Recovery: Lean companion

**Author: Dom the Developer**
**Paper date: December 6, 2026**
**Toolchain: Lean 4.19.0 / Mathlib v4.19.0**

This standalone companion contains **36 proved theorems and 3 definitions**. The
[paper](../../../papers/factor-recovery/) gives the broader modular-sequence
framework. These formal results certify arithmetic correctness; they do not
supply a fast evaluator of the displayed factorial or binomial expressions.

## Formal scope

Throughout the semiprime statements, `p` and `q` are natural primes, `q ≤ p`,
and `B = Nat.sqrt (p * q)`. Prime squares and the prime 2 are included unless
an individual theorem explicitly assumes strict inequalities.

| Result | Formal declarations | Exact scope |
|---|---|---|
| Factorial selector | `factorial_selector`, `factorial_selector_mod` | `gcd(p*q, B!) = q`, including squares, and the same equality after reduction modulo `p*q`. |
| Recovering the other factor | `recover_other_factor` | Exact division of the product by positive `q`. |
| Support transfer | `support_gcd`, `selector_from_factorial_support` | A product with the stated prime support has gcd `q`; any divisor of `B!` containing `q` also suffices. |
| Terminal windows | `terminal_multiple_iff`, `terminal_selector_iff`, `terminal_selector_values` | For `R = ∏ j ∈ [max(2,B-w),B], j`, the gcd is in `{1,q}` and equals `q` exactly when `B % q ≤ w`. |
| Sufficient promises | `terminal_small_factor`, `terminal_close_gap` | The terminal selector succeeds when `q ≤ w+1` or `p-q ≤ 2w`, respectively. |
| Balanced correction | `correction_times_denominator`, `balanced_correction_selector` | The integer quotient `A(n)=n!/(floor(n/2)!)²` is exact; if `p<4q`, `gcd(p*q,A(B))=q`. |
| Upper-half selector | `upper_half_selector` | The entire interval `[floor(B/2)+1,B]` always contains a smaller-prime multiple, and its product has gcd `q`. |
| Local lift arithmetic | `lift_product_expansion`, `lift_mod_reduction`, `binary_even_digit_cases`, `binary_odd_digit_cases` | The product expansion, disappearance of the cross-term at the next modulus when the base divides the old modulus, and the two binary digit pairs for each carry parity. |
| Counterexamples and controls | Seven `*_witness` declarations | Nonmonotonicity at 39, the odd correction at 9, the higher-prime-power case at 159, unrelated-CRT reduction at 437, filter intersection at 69, terminal failure at 657263, and terminal success at 677713. |

The remaining declarations prove the supporting inequalities, divisibility, and
interval membership statements. Every public declaration is named in
`Audit.lean`; the [verification receipt](../../../artifacts/factor-recovery/lean/verification.json)
contains the complete inventory and source hashes.

## What remains a paper proof

The following are **not formalized by this companion**:

- The general cardinality of local residue-pair sets and the complete lift count.
- The full weighted and unweighted dyadic telescoping products.
- The prime-power valuation identity and its binary-digit interpretation.
- The polynomial-time reductions between semiprime factoring and binomial-gcd evaluation.
- Total bit-operation bounds, data-structure costs, and the infinite terminal-window counterfamily using Bertrand's theorem.
- A general efficient factor selector, RSA-2048 factorization, or a cryptographic security theorem.

The terminal theorems concern an exact finite product. Instantiating their width
with a polynomial in input length does not formalize the complexity of any
program that evaluates that product.

## Reproduction

From this directory, with the pinned Lean toolchain available:

```sh
lake update
lake exe cache get
./check.sh
```

`check.sh` builds the project, checks the source with warnings treated as errors,
and audits every public declaration. The recorded validation compiled the
source and the audit against an existing Mathlib v4.19.0 cache. A fresh Lake
dependency build was not performed for this receipt.

## Verification

The [build log](../../../artifacts/factor-recovery/lean/build.log) and
[axiom audit](../../../artifacts/factor-recovery/lean/axioms.log) record successful
Lean checks. The source has no `sorry`, `admit`, custom axiom declarations, or
`native_decide`. The dependency audit reports only the standard Lean foundations
`propext`, `Classical.choice`, and `Quot.sound`.
