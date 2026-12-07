/-
Factor Recovery: Modular Sequences, Exact Selectors, and the Cost of Evaluation
Author: Dom the Developer
Date: December 6, 2026

Theorems here certify the exact arithmetic described in README.md. They do not
supply a polynomial-time evaluator of factorial/binomial residues, prove the
paper's asymptotic statements, or certify cryptographic security.
-/
import Mathlib.Tactic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Sqrt
import Mathlib.Algebra.BigOperators.Intervals

set_option maxRecDepth 10000
set_option maxHeartbeats 1000000

namespace FactorRecovery
open scoped BigOperators Nat

/-- Modulo one cannot encode a changing product observation. -/
theorem mod_one_zero (N : ℕ) : N % 1 = 0 := Nat.mod_one N

/-- Prime support of a factorial, proved by induction. -/
theorem prime_dvd_factorial_iff {r : ℕ} (hr : r.Prime) (n : ℕ) :
    r ∣ n.factorial ↔ r ≤ n := by
  induction n with
  | zero => simp [hr.not_dvd_one, Nat.not_le_of_gt hr.pos]
  | succ n ih =>
      rw [Nat.factorial_succ, hr.dvd_mul, ih]
      constructor
      · rintro (h | h)
        · exact Nat.le_of_dvd (Nat.succ_pos n) h
        · omega
      · intro h
        by_cases heq : r = n + 1
        · exact Or.inl (heq ▸ dvd_refl (n + 1))
        · exact Or.inr (by omega)

/-- If a product carries q but is coprime to p, its gcd with pq is q. -/
theorem support_gcd {p q R : ℕ} (hpR : p.Coprime R) (hqR : q ∣ R) :
    Nat.gcd (p * q) R = q :=
  Nat.gcd_mul_of_coprime_of_dvd hpR hqR

/-- The square-root bound places the smaller factor at or below B. -/
theorem smaller_le_sqrt {p q : ℕ} (hqp : q ≤ p) :
    q ≤ Nat.sqrt (p * q) := by
  apply Nat.le_sqrt.mpr
  exact Nat.mul_le_mul_right q hqp

/-- For positive unequal factors the larger factor is above B. -/
theorem sqrt_lt_larger {p q : ℕ} (hp : 0 < p) (hqp : q < p) :
    Nat.sqrt (p * q) < p := by
  apply Nat.sqrt_lt.mpr
  exact Nat.mul_lt_mul_of_pos_left hqp hp

/-- Factorial recovery for a supplied interval separating the two primes. -/
theorem factorial_selector_distinct {p q B : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqB : q ≤ B) (hBp : B < p) :
    Nat.gcd (p * q) B.factorial = q := by
  apply support_gcd
  · apply hp.coprime_iff_not_dvd.mpr
    intro h
    have := (prime_dvd_factorial_iff hp B).mp h
    omega
  · exact (prime_dvd_factorial_iff hq B).mpr hqB

/-- At the square boundary q!, q occurs exactly once for the gcd with q². -/
theorem factorial_selector_square {q : ℕ} (hq : q.Prime) :
    Nat.gcd (q * q) q.factorial = q := by
  have hc : q.Coprime (q - 1).factorial := by
    apply hq.coprime_iff_not_dvd.mpr
    intro hd
    have hh := (prime_dvd_factorial_iff hq (q - 1)).mp hd
    have hpos := hq.pos
    omega
  rw [← Nat.mul_factorial_pred hq.ne_zero, Nat.gcd_mul_left]
  simp [hc.gcd_eq_one]

/-- The factorial selector covers every ordered semiprime, including squares. -/
theorem factorial_selector {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) :
    Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial = q := by
  by_cases heq : p = q
  · subst p
    rw [Nat.sqrt_eq]
    exact factorial_selector_square hq
  · exact factorial_selector_distinct hp hq (smaller_le_sqrt hqp)
      (sqrt_lt_larger hp.pos (by omega))

/-- Taking a residue before the gcd preserves the factorial selector. -/
theorem factorial_selector_mod {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) :
    Nat.gcd (p * q) ((Nat.sqrt (p * q)).factorial % (p * q)) = q := by
  calc
    Nat.gcd (p * q) ((Nat.sqrt (p * q)).factorial % (p * q)) =
        Nat.gcd ((Nat.sqrt (p * q)).factorial % (p * q)) (p * q) := Nat.gcd_comm _ _
    _ = Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial := (Nat.gcd_rec _ _).symm
    _ = q := factorial_selector hp hq hqp

/-- Once q is recovered, exact division returns the other factor. -/
theorem recover_other_factor {p q : ℕ} (hq : 0 < q) : (p * q) / q = p := by
  exact Nat.mul_div_cancel p hq

/-- Pure integer algebra for a two-coordinate lift. -/
theorem lift_product_expansion (u v a c m : ℤ) :
    (u + a * m) * (v + c * m) =
      u * v + m * (a * v + c * u) + a * c * m ^ 2 := by ring

/-- At the next precision, the quadratic cross-term vanishes when base divides m. -/
theorem lift_mod_reduction (u v a c m l : ℤ) (hlm : l ∣ m) :
    (u + a * m) * (v + c * m) ≡
      u * v + m * (a * v + c * u) [ZMOD l * m] := by
  rcases hlm with ⟨t, rfl⟩
  apply Int.modEq_iff_dvd.mpr
  refine ⟨-(a * c * t), ?_⟩
  ring

/-- Each even carry allows exactly the two equal binary digits. -/
theorem binary_even_digit_cases (a c : ℕ) (ha : a < 2) (hc : c < 2) :
    (a + c) % 2 = 0 ↔ (a = 0 ∧ c = 0) ∨ (a = 1 ∧ c = 1) := by omega

/-- Each odd carry allows exactly the two unequal binary digits. -/
theorem binary_odd_digit_cases (a c : ℕ) (ha : a < 2) (hc : c < 2) :
    (a + c) % 2 = 1 ↔ (a = 0 ∧ c = 1) ∨ (a = 1 ∧ c = 0) := by omega

/-- A literal interval product; every endpoint is included. -/
def intervalProduct (L B : ℕ) : ℕ := ∏ j ∈ Finset.Icc L B, j

def terminalProduct (B w : ℕ) : ℕ := intervalProduct (max 2 (B - w)) B

/-- The last multiple of q at most B lies in the clipped terminal window
exactly when the remainder is at most the window width. -/
theorem terminal_multiple_iff {q B w : ℕ} (hq : 2 ≤ q) (hqB : q ≤ B) :
    (∃ j ∈ Finset.Icc (max 2 (B - w)) B, q ∣ j) ↔ B % q ≤ w := by
  have hpos : 0 < q := by omega
  have hdecomp := Nat.mod_add_div B q
  have hquot : 1 ≤ B / q := Nat.div_pos hqB hpos
  constructor
  · rintro ⟨j, hj, k, rfl⟩
    have hb := (Finset.mem_Icc.mp hj).2
    have hl := (Finset.mem_Icc.mp hj).1
    have hk : k ≤ B / q := (Nat.le_div_iff_mul_le hpos).mpr (by simpa [Nat.mul_comm] using hb)
    have hmul := Nat.mul_le_mul_left q hk
    have hsub : B - w ≤ q * k := le_trans (le_max_right _ _) hl
    omega
  · intro hr
    refine ⟨q * (B / q), ?_, ⟨B / q, rfl⟩⟩
    apply Finset.mem_Icc.mpr
    constructor
    · apply max_le
      · have hmul : q ≤ q * (B / q) := by simpa using Nat.mul_le_mul_left q hquot
        exact le_trans hq hmul
      · omega
    · omega

/-- Every factor in an interval starting at least at 1 belongs to B!. -/
theorem intervalProduct_dvd_factorial {L B : ℕ} (hL : 1 ≤ L) :
    intervalProduct L B ∣ B.factorial := by
  rw [intervalProduct, ← Finset.prod_Ico_id_eq_factorial]
  apply Finset.prod_dvd_prod_of_subset
  intro j hj
  have hj' := Finset.mem_Icc.mp hj
  exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩

/-- Prime divisibility of the interval product is exactly membership of a multiple. -/
theorem prime_dvd_intervalProduct_iff {r L B : ℕ} (hr : r.Prime) :
    r ∣ intervalProduct L B ↔ ∃ j ∈ Finset.Icc L B, r ∣ j := by
  rw [intervalProduct]
  exact (Nat.prime_iff.mp hr).dvd_finset_prod_iff (fun j => j)

/-- An exact, factor-independent expression with an exact semantic success test. -/
theorem terminal_selector_iff {p q w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = q ↔
      Nat.sqrt (p * q) % q ≤ w := by
  let B := Nat.sqrt (p * q)
  let R := terminalProduct B w
  have hd : R ∣ B.factorial :=
    intervalProduct_dvd_factorial (by exact le_trans (by decide : 1 ≤ 2) (le_max_left _ _))
  have hgd : Nat.gcd (p * q) R ∣ q := by
    calc
      Nat.gcd (p * q) _ ∣ Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial :=
        Nat.dvd_gcd (Nat.gcd_dvd_left _ _) ((Nat.gcd_dvd_right _ _).trans hd)
      _ = q := factorial_selector hp hq hqp
  have heq : Nat.gcd (p * q) R = q ↔ q ∣ R := by
    constructor
    · intro h
      rw [← h]
      exact Nat.gcd_dvd_right _ _
    · intro h
      apply Nat.dvd_antisymm hgd
      exact Nat.dvd_gcd (dvd_mul_left q p) h
  change Nat.gcd (p * q) R = q ↔ B % q ≤ w
  rw [heq]
  change q ∣ intervalProduct (max 2 (B - w)) B ↔ B % q ≤ w
  rw [prime_dvd_intervalProduct_iff hq]
  exact terminal_multiple_iff hq.two_le (smaller_le_sqrt hqp)

/-- Regardless of success, the terminal selector can return only 1 or q. -/
theorem terminal_selector_values {p q w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = 1 ∨
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = q := by
  have hd : terminalProduct (Nat.sqrt (p * q)) w ∣ (Nat.sqrt (p * q)).factorial :=
    intervalProduct_dvd_factorial (by exact le_trans (by decide : 1 ≤ 2) (le_max_left _ _))
  have hgd : Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) ∣ q := by
    calc
      Nat.gcd (p * q) _ ∣ Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial :=
        Nat.dvd_gcd (Nat.gcd_dvd_left _ _) ((Nat.gcd_dvd_right _ _).trans hd)
      _ = q := factorial_selector hp hq hqp
  exact (Nat.dvd_prime hq).mp hgd


/-- A subproduct of B! that still contains q has exactly the required gcd. -/
theorem selector_from_factorial_support {p q R : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hR : R ∣ (Nat.sqrt (p * q)).factorial) (hqR : q ∣ R) :
    Nat.gcd (p * q) R = q := by
  apply Nat.dvd_antisymm
  · calc
      Nat.gcd (p * q) R ∣ Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial :=
        Nat.dvd_gcd (Nat.gcd_dvd_left _ _) ((Nat.gcd_dvd_right _ _).trans hR)
      _ = q := factorial_selector hp hq hqp
  · exact Nat.dvd_gcd (dvd_mul_left q p) hqR

/-- The explicit dyadic correction, including the odd-index correction. -/
def correction (n : ℕ) : ℕ := n.factorial / ((n / 2).factorial ^ 2)

/-- The correction quotient is an integer. -/
theorem correction_denominator_dvd (n : ℕ) :
    (n / 2).factorial ^ 2 ∣ n.factorial := by
  have h := Nat.factorial_mul_factorial_dvd_factorial_add (n / 2) (n / 2)
  rw [pow_two]
  exact h.trans (Nat.factorial_dvd_factorial (by omega))

/-- The defining quotient identity is exact over integers. -/
theorem correction_times_denominator (n : ℕ) :
    correction n * (n / 2).factorial ^ 2 = n.factorial := by
  exact Nat.div_mul_cancel (correction_denominator_dvd n)

/-- The unweighted correction divides its parent factorial. -/
theorem correction_dvd_factorial (n : ℕ) : correction n ∣ n.factorial := by
  exact ⟨(n / 2).factorial ^ 2, (correction_times_denominator n).symm⟩

/-- Balance p < 4q places the half-index strictly below q. -/
theorem balanced_half_lt {p q : ℕ} (hq : 0 < q) (hbal : p < 4 * q) :
    Nat.sqrt (p * q) / 2 < q := by
  have hs : Nat.sqrt (p * q) < 2 * q := by
    apply Nat.sqrt_lt.mpr
    nlinarith
  omega

/-- The single balanced correction selector succeeds, including prime squares. -/
theorem balanced_correction_selector {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hbal : p < 4 * q) :
    Nat.gcd (p * q) (correction (Nat.sqrt (p * q))) = q := by
  apply selector_from_factorial_support hp hq hqp (correction_dvd_factorial _)
  have hqB := smaller_le_sqrt hqp
  have hd : q ∣ (Nat.sqrt (p * q)).factorial :=
    (prime_dvd_factorial_iff hq _).mpr hqB
  rw [← correction_times_denominator (Nat.sqrt (p * q))] at hd
  rcases hq.dvd_mul.mp hd with h | h
  · exact h
  · have hf : q ∣ (Nat.sqrt (p * q) / 2).factorial := hq.dvd_of_dvd_pow h
    have hh := (prime_dvd_factorial_iff hq _).mp hf
    have hlt := balanced_half_lt hq.pos hbal
    omega

/-- A small-factor promise is sufficient for any terminal window. -/
theorem terminal_small_factor {p q w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hqw : q ≤ w + 1) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = q := by
  apply (terminal_selector_iff hp hq hqp).mpr
  have hm := Nat.mod_lt (Nat.sqrt (p * q)) hq.pos
  omega

/-- A close-factor promise places q in the terminal interval. -/
theorem close_gap_window_bound {p q w : ℕ} (hqp : q ≤ p) (hgap : p - q ≤ 2 * w) :
    Nat.sqrt (p * q) ≤ q + w := by
  have hs := Nat.sqrt_le (p * q)
  have hgap' : p ≤ q + 2 * w := by omega
  nlinarith

/-- Polynomially short close-factor windows have a universal arithmetic guarantee. -/
theorem terminal_close_gap {p q w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hgap : p - q ≤ 2 * w) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = q := by
  apply (terminal_selector_iff hp hq hqp).mpr
  apply (terminal_multiple_iff hq.two_le (smaller_le_sqrt hqp)).mp
  refine ⟨q, Finset.mem_Icc.mpr ⟨?_, smaller_le_sqrt hqp⟩, dvd_refl q⟩
  apply max_le hq.two_le
  have hh := close_gap_window_bound hqp hgap
  omega


/-- The entire upper half always contains a multiple of the smaller prime. -/
theorem upper_half_selector {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) :
    Nat.gcd (p * q)
      (intervalProduct (Nat.sqrt (p * q) / 2 + 1) (Nat.sqrt (p * q))) = q := by
  apply selector_from_factorial_support hp hq hqp
    (intervalProduct_dvd_factorial (by omega))
  apply (prime_dvd_intervalProduct_iff hq).mpr
  let B := Nat.sqrt (p * q)
  have hqB : q ≤ B := smaller_le_sqrt hqp
  have hquot : 1 ≤ B / q := Nat.div_pos hqB hq.pos
  have hmul : q ≤ q * (B / q) := by simpa using Nat.mul_le_mul_left q hquot
  have hdecomp := Nat.mod_add_div B q
  have hrem := Nat.mod_lt B hq.pos
  refine ⟨q * (B / q), Finset.mem_Icc.mpr ⟨?_, ?_⟩, ⟨B / q, rfl⟩⟩
  · change B / 2 + 1 ≤ q * (B / q)
    omega
  · change q * (B / q) ≤ B
    omega

/-- The three central-binomial probes at N=39 form the pattern 1,3,1. -/
theorem nonmonotone_witness :
    Nat.gcd 39 (Nat.choose 2 1) = 1 ∧
    Nat.gcd 39 (Nat.choose 4 2) = 3 ∧
    Nat.gcd 39 (Nat.choose 6 3) = 1 := by decide

/-- Omitting the odd correction misses the square N=9. -/
theorem odd_correction_witness :
    Nat.gcd 9 (Nat.choose 2 1) = 1 ∧ Nat.gcd 9 (correction 3) = 3 := by
  norm_num [correction, Nat.factorial]

/-- A higher prime-power contribution can be essential. -/
theorem higher_prime_power_witness :
    Nat.gcd 159 (Nat.choose 12 6) = 3 ∧
    12 / 3 - 2 * (6 / 3) = (0 : ℕ) ∧
    12 / 9 - 2 * (6 / 9) = (1 : ℕ) := by
  rw [Nat.choose_eq_factorial_div_factorial (by decide : 6 ≤ 12)]
  norm_num [Nat.factorial]

/-- Reducing a coefficient modulo an unrelated number can destroy the gcd. -/
theorem crt_witness :
    Nat.choose 20 10 = 184756 ∧
    184756 % 2310 = (2266 : ℕ) ∧
    Nat.gcd 437 184756 = 19 ∧ Nat.gcd 437 2266 = 1 := by
  rw [Nat.choose_eq_factorial_div_factorial (by decide : 10 ≤ 20)]
  norm_num [Nat.factorial]

/-- Intersecting two individually successful product filters need not succeed. -/
theorem filter_intersection_witness :
    Nat.gcd 69 (5 * 6 * 7 * 8) = 3 ∧ Nat.gcd 69 (5 * 7) = 1 := by norm_num


/-- The 20-bit terminal-window example fails by the exact proven criterion. -/
theorem terminal_failure_witness :
    Nat.gcd 657263 (terminalProduct 810 400) = 1 := by
  have hp : Nat.Prime 1607 := by norm_num
  have hq : Nat.Prime 409 := by norm_num
  have hqp : 409 ≤ 1607 := by norm_num
  have hv := terminal_selector_values (w := 400) hp hq hqp
  have hi := terminal_selector_iff (w := 400) hp hq hqp
  have hN : (1607 * 409 : ℕ) = 657263 := by norm_num
  have hs : Nat.sqrt 657263 = 810 := by
    symm
    apply Nat.eq_sqrt.mpr
    constructor <;> norm_num
  rw [hN, hs] at hv hi
  apply hv.resolve_right
  intro hh
  have hr := hi.mp hh
  norm_num at hr

/-- A nearby ratio-aligned interval succeeds while the gap exceeds twice the width. -/
theorem terminal_success_witness :
    Nat.gcd 677713 (terminalProduct 823 400) = 409 ∧
    1657 - 409 > (2 * 400 : ℕ) := by
  have hp : Nat.Prime 1657 := by norm_num
  have hq : Nat.Prime 409 := by norm_num
  have hqp : 409 ≤ 1657 := by norm_num
  constructor
  · have hi := terminal_selector_iff (w := 400) hp hq hqp
    have hN : (1657 * 409 : ℕ) = 677713 := by norm_num
    have hs : Nat.sqrt 677713 = 823 := by
      symm
      apply Nat.eq_sqrt.mpr
      constructor <;> norm_num
    rw [hN, hs] at hi
    apply hi.mpr
    norm_num
  · norm_num

end FactorRecovery
