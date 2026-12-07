# Factor Recovery: Lean companion

**Author: Dom the Developer**
**Paper date: December 6, 2026**
**Toolchain: Lean 4.19.0 / Mathlib v4.19.0**

This standalone companion contains **66 proved theorems and 4 definitions**:
the original 36 theorems and 3 definitions, plus 18 implementation-contract
theorems and one streaming-product definition, plus 12 evaluator-limitation
theorems. The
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
interval membership statements. Every public declaration in the original module is named in
`Audit.lean`; the original [verification receipt](../../../artifacts/factor-recovery/lean/verification.json)
contains the complete inventory and source hashes.

## Implementation contracts

`Implementation.lean` imports the unchanged original module. Its 19 public
declarations are listed in `ImplementationAudit.lean` and recorded in the
[implementation receipt](../../../artifacts/factor-recovery/implementation/lean/verification.json).

| Contract | Formal scope |
| --- | --- |
| Modular streaming | A list fold of modular multiplications equals its exact product modulo N; its gcd agrees with the unreduced product and does not depend on reversing the list. |
| Prefix budgets | The selected prefix has length at most both the budget and the source list; a covered prefix is the entire list. |
| Verified split | A proper divisor, including a proper gcd, gives a nontrivial quotient and an exact multiplication identity. |
| Saturated batches | A product of positive terms smaller than N whose gcd with N is N contains an individual proper gcd probe. |
| Near-square control | The square root of q(q+2) is q; the width-zero terminal selector returns q for every integer q at least 2. No primality hypothesis is used. |
| Balanced gap cutoff | If q and p are ordered primes, p < 4q, and (w+1)^2 < q, the terminal window succeeds exactly when p-q <= 2w+2. At w=2048^2 the cutoff is 8,388,610. |
| Concrete contracts | The inclusive quadratic-window term count and a saturated composite example are checked. |

These are arithmetic contracts supporting the Python implementation. They are
not a formal operational-semantics or complexity proof of the Python source.
Both modules and both complete declaration audits passed Lean 4.19.0 with
warnings treated as errors. The union of observed axioms is limited to
`propext`, `Classical.choice`, and `Quot.sound`.

## Evaluation limits

`EvaluationLimits.lean` adds twelve theorems, all listed in
`EvaluationLimitsAudit.lean`. The [current receipt](../../../artifacts/factor-recovery/evaluation-limits/lean-verification.json)
records all three modules and all 70 declarations.

| Contract | Formal scope |
| --- | --- |
| Small factorials and selectors | Every factorial and correction below the smaller prime is coprime to the semiprime. |
| Balanced dyadic tail | Every later index, and every finite product of its corrections, has gcd one. |
| Valid modular denominator | The first balanced correction's denominator is a unit; removing it preserves the factorial gcd. |
| Beyond the gap cutoff | The completed window has gcd one under the exact width and gap assumptions. |
| All bounded probes | Arbitrary window prefixes/batches, products of capped corrections, and the relevant positive odd-index probes all have gcd one under the stated interval and cap hypotheses. |
| Numerical specialization | For ordered primes in `[2^1023,2^1024)` with gap greater than `2^924`, the fixed width `2048^2` and cap `20000` satisfy the bounded-evidence theorem. |

The last size interval permits 2047- or 2048-bit products. FIPS 186-5 imposes
a stronger lower bound on both primes, which ensures a 2048-bit product and
is covered by the theorem. These are explicit arithmetic hypotheses; they
do not certify a key's security. The relationship to the Python return status
is a source-level argument, not a formalization of the Python interpreter.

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

`check.sh` builds all three modules, checks the sources with warnings treated as errors,
and audits all 70 public declarations. The recorded validation compiled the
sources and audits against an existing Mathlib v4.19.0 cache. A fresh Lake
dependency build was not performed for this receipt.

## Verification

The original [build log](../../../artifacts/factor-recovery/lean/build.log) and
[axiom audit](../../../artifacts/factor-recovery/lean/axioms.log) record the first module's successful
Lean checks. The implementation receipt records the earlier two-module edition;
the current evaluation-limits receipt records the three-module project and its
current source hashes. The sources have no `sorry`, `admit`, custom axiom declarations, or
`native_decide`. The dependency audit reports only the standard Lean foundations
`propext`, `Classical.choice`, and `Quot.sound`.
