# Lean companion: HILO thresholds and block products

By **Dom the Developer**.

`HiloBlockProducts.lean` was checked with Lean **4.35.0**. It imports only the
Lean standard distribution (`Std` and the core `omega` tactic); it does not
depend on Mathlib. The recorded run completed with exit code 0, and the
`#print axioms` audit covers every theorem in the file.

## Reproduce the check

With the toolchain named in `lean-toolchain` available, run this command from
this directory:

```bash
lean HiloBlockProducts.lean
```

The command prints the axiom dependencies after checking the declarations.
`verification.log` contains the successful output. `verification.json` records
the source SHA-256, compiler version, command, exit status, and audit summary.
No project build, Mathlib fetch, or repository-root workflow change is needed.

## What is formalized

| Theorem or group | Exact scope |
| --- | --- |
| `intervalProduct_add` | Products over adjacent integer intervals concatenate exactly. |
| `blockProduct_eq_prefix`, `blockProduct_with_tail` | Consecutive blocks and the remaining tail partition the initial factorial product exactly. |
| `quotient_blocks_with_tail`, `quotient_tail_lt` | The partition uses `B / m` complete blocks and a tail of length `B % m`, shorter than `m` when `m > 0`. |
| `prefixContainsDivisor_iff` | Given the explicitly stated least-divisor support hypothesis, a prefix contains a nontrivial divisor exactly when its endpoint reaches that divisor. |
| `strict_comparison_via_quotient` | For positive `p`, `q`, and `t`, the inequality `q <= (p*q - 1) / t` is equivalent to `t < p`. The subtraction by one handles the strict endpoint. |
| `hilo_via_prefix` | Combining that inequality with the explicit least-divisor hypothesis yields the strict larger-factor comparison as a prefix-existence predicate. |
| `thresholdMass_eq`, `recover_threshold_from_mass` | The sum of threshold bits at bounds `0,...,n-1` is `n-q` with natural subtraction; when `q <= n`, subtracting the sum from `n` recovers `q`. |
| `lower_half_contains`, `upper_half_contains` | Correct threshold comparisons preserve the interval half containing the target. |
| `suffix_support_threshold` | Assuming `B >= 1`, suffix-gcd support `g = 1 or g = q`, and completeness `B < q -> g = q`, the correct prefix test is `g <= B`, equivalent to `q <= B`. |
| Endpoint examples | At `N=91`, `t=13`, the unshifted quotient includes `q=7`, while `(N-1)/t` excludes it. |
| `suffix_multiple_counterexample` | A direct kernel computation checks `gcd(39,5*6)=3` even though the least factor `3` is already below `B=4`. Thus a nontrivial suffix gcd cannot simply be complemented into a prefix answer. |

Here `intervalProduct a n` is defined recursively as the product of
`a+1,...,a+n`, with empty product 1. Therefore `intervalProduct 0 B` is the
ordinary factorial product `B!`. The block theorem is proved over natural
numbers before modular reduction; no prime or semiprime hypothesis is needed
for that identity.

## What remains outside this companion

The file does **not** formalize primality, derive the least-divisor or suffix
support facts from semiprime hypotheses, prove the factorial-gcd identity, or
implement the product/remainder-tree evaluator. It does not certify an
asymptotic running-time bound, memory bound, primality test, cryptographic-size
experiment, or improvement over another factoring algorithm. Those arguments
and distinctions belong to the paper and its separate computational record.

In particular, `IsLeastDivisor` and the suffix support/completeness conditions
are hypotheses of named theorems, not newly introduced axioms. The threshold
bit and its cumulative sum are mathematical objects parameterized by the
threshold; defining them does not provide a fast evaluator from `N` alone.

The audit contains no admitted proofs and no nonstandard axioms. Some proofs
use Lean's standard `propext`, `Classical.choice`, and/or `Quot.sound`; the
exact dependencies are printed for each declaration in the verification log.
