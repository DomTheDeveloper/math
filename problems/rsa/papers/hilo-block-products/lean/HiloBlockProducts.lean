import Std
import Lean.Elab.Tactic.Omega

/-!
# HILO thresholds and block products

By Dom the Developer.

This core-only companion proves elementary correctness identities. It does not
formalize the polynomial product/remainder-tree evaluator, its running time,
primality, the factorial-gcd theorem, or the semiprime divisor-support facts.
Where support facts are supplied as hypotheses, they remain visible in the
theorem statements. No fast factor-selection oracle is postulated.
-/

namespace HiloBlockProducts

/-- The product `(a+1) * ... * (a+n)`, with empty product equal to one. -/
def intervalProduct (a : Nat) : Nat → Nat
  | 0 => 1
  | n + 1 => intervalProduct a n * (a + n + 1)

/-- Concatenating adjacent integer intervals multiplies their products. -/
theorem intervalProduct_add (a b c : Nat) :
    intervalProduct a (b + c) =
      intervalProduct a b * intervalProduct (a + b) c := by
  induction c with
  | zero => simp [intervalProduct]
  | succ c ih =>
      simp [intervalProduct, ih, Nat.add_assoc, Nat.mul_assoc]

/-- The product of `k` consecutive blocks, each of length `m`. -/
def blockProduct (m : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => blockProduct m k * intervalProduct (k * m) m

/-- Blocks cover the initial interval through `k*m` exactly. -/
theorem blockProduct_eq_prefix (m k : Nat) :
    blockProduct m k = intervalProduct 0 (k * m) := by
  induction k with
  | zero => simp [blockProduct, intervalProduct]
  | succ k ih =>
      simp [blockProduct, ih, Nat.succ_mul, intervalProduct_add]

/-- Exact block-and-tail identity, before reduction modulo any modulus. -/
theorem blockProduct_with_tail (m k r : Nat) :
    intervalProduct 0 (k * m + r) =
      blockProduct m k * intervalProduct (k * m) r := by
  rw [blockProduct_eq_prefix]
  simpa using intervalProduct_add 0 (k * m) r

/-- The factorial block identity with the actual quotient and remainder. -/
theorem quotient_blocks_with_tail (B m : Nat) :
    intervalProduct 0 B =
      blockProduct m (B / m) * intervalProduct ((B / m) * m) (B % m) := by
  calc
    intervalProduct 0 B = intervalProduct 0 ((B / m) * m + B % m) :=
      congrArg (intervalProduct 0) (Nat.div_add_mod' B m).symm
    _ = _ := blockProduct_with_tail m (B / m) (B % m)

/-- Positive block length ensures that the final tail is shorter than a block. -/
theorem quotient_tail_lt (B m : Nat) (hm : 0 < m) : B % m < m :=
  Nat.mod_lt B hm

/-- A mathematical divisor-existence predicate; this definition claims no cost. -/
def prefixContainsDivisor (N B : Nat) : Prop :=
  ∃ d : Nat, 2 ≤ d ∧ d ≤ B ∧ d ∣ N

/-- Explicit support data expressing that `q` is the least nontrivial divisor. -/
def IsLeastDivisor (N q : Nat) : Prop :=
  2 ≤ q ∧ q ∣ N ∧ ∀ d : Nat, 2 ≤ d → d ∣ N → q ≤ d

/-- Once least-divisor support is known, every prefix has one threshold. -/
theorem prefixContainsDivisor_iff (N q B : Nat) (hq : IsLeastDivisor N q) :
    prefixContainsDivisor N B ↔ q ≤ B := by
  rcases hq with ⟨hq2, hqdvd, hleast⟩
  constructor
  · rintro ⟨d, hd2, hdB, hdvd⟩
    exact Nat.le_trans (hleast d hd2 hdvd) hdB
  · intro hqB
    exact ⟨q, hq2, hqB, hqdvd⟩

/-- The `N-1` shift gives the exact strict larger-factor comparison. -/
theorem strict_comparison_via_quotient (p q t : Nat)
    (hp : 0 < p) (hq : 0 < q) (ht : 0 < t) :
    q ≤ (p * q - 1) / t ↔ t < p := by
  rw [Nat.le_div_iff_mul_le ht]
  have hpos : 0 < p * q := Nat.mul_pos hp hq
  have hstrict : q * t ≤ p * q - 1 ↔ q * t < p * q := by omega
  rw [hstrict, Nat.mul_comm q t]
  exact Nat.mul_lt_mul_right hq

/-- HILO recovery from a prefix predicate, with support hypotheses visible. -/
theorem hilo_via_prefix (p q t : Nat)
    (hp : 0 < p) (hq : 0 < q) (ht : 0 < t)
    (hleast : IsLeastDivisor (p * q) q) :
    prefixContainsDivisor (p * q) ((p * q - 1) / t) ↔ t < p := by
  rw [prefixContainsDivisor_iff (p * q) q _ hleast]
  exact strict_comparison_via_quotient p q t hp hq ht

/-- The ideal threshold bit, as a natural-number indicator. -/
def thresholdBit (q B : Nat) : Nat := if q ≤ B then 1 else 0

/-- Sum of threshold bits for bounds `0, ..., n-1`. -/
def thresholdMass (q : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => thresholdMass q n + thresholdBit q n

/-- An exact cumulative threshold count. Natural subtraction is truncated. -/
theorem thresholdMass_eq (q n : Nat) : thresholdMass q n = n - q := by
  induction n with
  | zero => simp [thresholdMass]
  | succ n ih =>
      simp only [thresholdMass, ih, thresholdBit]
      split <;> omega

/-- The cumulative count recovers the threshold when the endpoint reaches it. -/
theorem recover_threshold_from_mass (q n : Nat) (hqn : q ≤ n) :
    n - thresholdMass q n = q := by
  rw [thresholdMass_eq]
  omega

/-- A low comparison preserves the lower half containing the target. -/
theorem lower_half_contains (q L m : Nat) (hL : L ≤ q) (h : q ≤ m) :
    L ≤ q ∧ q ≤ m := ⟨hL, h⟩

/-- A high comparison preserves the upper half containing the target. -/
theorem upper_half_contains (q m U : Nat) (hU : q ≤ U) (h : ¬ q ≤ m) :
    m + 1 ≤ q ∧ q ≤ U := by omega

/--
For a complementary interval, testing whether its gcd exceeds one is
insufficient: it can contain a multiple of a factor below the lower endpoint.
Under explicit semiprime support/completeness hypotheses, comparing the gcd
to `B` is the correct prefix decision. The hypotheses themselves are not
proved here from a gcd definition.
-/
theorem suffix_support_threshold (q B g : Nat)
    (hB : 1 ≤ B)
    (hsupport : g = 1 ∨ g = q)
    (hcomplete : B < q → g = q) :
    g ≤ B ↔ q ≤ B := by
  constructor
  · intro hg
    by_cases hq : q ≤ B
    · exact hq
    · have hBq : B < q := by omega
      have hgq : g = q := hcomplete hBq
      omega
  · intro hq
    rcases hsupport with hg | hg
    · omega
    · omega

/-- A concrete endpoint check: `N/t` does not distinguish `p=t` from `p>t`. -/
theorem unshifted_endpoint_example :
    thresholdBit 7 (91 / 13) = 1 ∧ ¬ 13 < 13 := by decide

/-- The strict comparison uses `(N-1)/t`, as this endpoint example confirms. -/
theorem shifted_endpoint_example : thresholdBit 7 ((91 - 1) / 13) = 0 := by
  decide

/-- A suffix can have a nontrivial gcd even when the least factor is below B. -/
theorem suffix_multiple_counterexample :
    Nat.gcd 39 (intervalProduct 4 2) = 3 ∧ thresholdBit 3 4 = 1 := by
  decide

end HiloBlockProducts

#print axioms HiloBlockProducts.intervalProduct_add
#print axioms HiloBlockProducts.blockProduct_eq_prefix
#print axioms HiloBlockProducts.blockProduct_with_tail
#print axioms HiloBlockProducts.quotient_blocks_with_tail
#print axioms HiloBlockProducts.quotient_tail_lt
#print axioms HiloBlockProducts.prefixContainsDivisor_iff
#print axioms HiloBlockProducts.strict_comparison_via_quotient
#print axioms HiloBlockProducts.hilo_via_prefix
#print axioms HiloBlockProducts.thresholdMass_eq
#print axioms HiloBlockProducts.recover_threshold_from_mass
#print axioms HiloBlockProducts.lower_half_contains
#print axioms HiloBlockProducts.upper_half_contains
#print axioms HiloBlockProducts.suffix_support_threshold
#print axioms HiloBlockProducts.unshifted_endpoint_example
#print axioms HiloBlockProducts.shifted_endpoint_example
#print axioms HiloBlockProducts.suffix_multiple_counterexample
