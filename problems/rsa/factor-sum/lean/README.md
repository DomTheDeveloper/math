# Formal verification

Author: **Dom the Developer**

`FactorSum.lean` was successfully checked by Lean **4.19.0** (compiler commit
`6caaee842e94`) against an existing Mathlib cache for that toolchain. The final
replay exited with code **0** and checked **19 named theorems** plus **four
numerical examples**. `verification.json` records the exact source SHA-256,
the imported Mathlib source hashes, the theorem inventory, and the axiom audit;
`verification.log` retains compiler output.

## What the file proves

| Topic | Theorems |
| --- | --- |
| Repeated addition and pairing | `repeat_q`, `repeat_p`, `alternating_pairs`, `paired_lists` |
| Sum and gap identity | `sum_gap_square` |
| Distinct-prime hypotheses and mixed sums | `prime_pair_coprime`, `mixed_sum_endpoints`, `no_positive_mixed_sum` |
| Totient and factor sum | `totient_product`, `totient_sum_identity`, `sum_from_totient` |
| Non-coprime counting | `count_on_one_to_n`, `count_gcd_predicate`, `count_complement`, `count_eq_sub_totient`, `factor_sum_from_count` |
| Conditional algebraic reconstruction | `decoding_sum_and_gap`, `decoding_product`, `recover_original_pair` |

Mathlib defines the totient by counting coprime residues in `[0,N)`. The file
defines the complementary count on the same interval and **proves** its equality,
for `N > 1`, with the paper's count on `[1,N]`. It also proves the correspondence
with the predicate `1 < gcd(N,a)`. The factor-sum theorem uses actual prime and
distinctness hypotheses, not an assumed totient formula.

The reconstruction theorems prove the rational algebra once the correct sum and
a gap satisfying the square identity are available. They do not formalize an
integer-square-root program or its runtime. The written note supplies that
elementary reconstruction argument. No fast-counting, polynomial-time factoring,
novelty, RSA-challenge recovery, or asymptotic improvement claim is formalized.

The file has no `sorry`, `admit`, or newly declared axiom. The five audited principal
theorems depend only on Lean's standard `propext`, `Classical.choice`, and
`Quot.sound` axioms; no `sorryAx` appears.

## Reproduce

The Lake project pins Lean and Mathlib to `v4.19.0`. With the corresponding
dependencies installed, run:

```sh
lake update
lake exe cache get
lake env lean FactorSum.lean
```

Alternatively, reuse an existing matching cache without changing it:

```sh
python verify.py --lean /absolute/path/to/lean --mathlib /absolute/path/to/mathlib
```

The second command is the replay procedure used for the retained receipt. It
writes only this directory's receipt and log, and exits unsuccessfully if Lean
fails or the proof source/audit contains an unproved placeholder.
