/-
Factor Recovery: limits of the bounded evaluator
Author: Dom the Developer
Date: December 6, 2026

These are arithmetic theorems about the expressions probed by the bounded
implementation. They do not formalize Python operational semantics, establish
a general factoring lower bound, or certify the security of an RSA key.
-/
import Implementation

set_option maxRecDepth 10000
set_option maxHeartbeats 1000000

namespace FactorRecovery.EvaluationLimits
open FactorRecovery.Implementation

/-- Below the smaller prime, a factorial is a unit modulo the semiprime. -/
theorem small_factorial_coprime {p q n : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hn : n < q) : (p * q).Coprime n.factorial := by
  apply Nat.Coprime.mul
  · apply hp.coprime_iff_not_dvd.mpr
    intro hd
    have hh := (prime_dvd_factorial_iff hp n).mp hd
    omega
  · apply hq.coprime_iff_not_dvd.mpr
    intro hd
    have hh := (prime_dvd_factorial_iff hq n).mp hd
    omega

/-- Every small dyadic correction is a unit as well. -/
theorem small_correction_coprime {p q n : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hn : n < q) : (p * q).Coprime (correction n) := by
  exact Nat.Coprime.of_dvd_right (correction_dvd_factorial n)
    (small_factorial_coprime hp hq hqp hn)

/-- All indices after the first balanced dyadic index give gcd one. -/
theorem balanced_tail_coprime {p q n : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hbal : p < 4 * q)
    (hn : n ≤ Nat.sqrt (p * q) / 2) :
    (p * q).Coprime (correction n) := by
  exact small_correction_coprime hp hq hqp
    (lt_of_le_of_lt hn (balanced_half_lt hq.pos hbal))

/-- Combining any finite list of small corrections cannot introduce a factor. -/
theorem small_correction_product_coprime {p q : ℕ} (hp : p.Prime)
    (hq : q.Prime) (hqp : q ≤ p) (xs : List ℕ)
    (hxs : ∀ n ∈ xs, n < q) :
    (p * q).Coprime (xs.map correction).prod := by
  induction xs with
  | nil => simp
  | cons n xs ih =>
      have hn : n < q := hxs n (by simp)
      have ht : ∀ a ∈ xs, a < q := by
        intro a ha
        exact hxs a (by simp [ha])
      simpa using (small_correction_coprime hp hq hqp hn).mul_right (ih ht)

/-- The denominator of the first balanced correction is invertible modulo N. -/
theorem balanced_denominator_coprime {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hbal : p < 4 * q) :
    (p * q).Coprime ((Nat.sqrt (p * q) / 2).factorial ^ 2) := by
  exact (small_factorial_coprime hp hq hqp
    (balanced_half_lt hq.pos hbal)).pow_right 2

/-- Dividing by this unit preserves the gcd; it does not evaluate the factorial. -/
theorem balanced_quotient_gcd_eq_factorial {p q : ℕ} (hp : p.Prime)
    (hq : q.Prime) (hqp : q ≤ p) (hbal : p < 4 * q) :
    Nat.gcd (p * q) (correction (Nat.sqrt (p * q))) =
      Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial := by
  have hc := (balanced_denominator_coprime hp hq hqp hbal).symm
  calc
    Nat.gcd (p * q) (correction (Nat.sqrt (p * q))) =
        Nat.gcd (p * q) (correction (Nat.sqrt (p * q)) *
          (Nat.sqrt (p * q) / 2).factorial ^ 2) :=
      (hc.gcd_mul_right_cancel_right _).symm
    _ = Nat.gcd (p * q) (Nat.sqrt (p * q)).factorial := by
      rw [correction_times_denominator]

/-- Outside the exact gap cutoff, the complete terminal product has gcd one. -/
theorem balanced_gap_terminal_gcd_one {p q w : ℕ} (hp : p.Prime)
    (hq : q.Prime) (hqp : q ≤ p) (hbal : p < 4 * q)
    (hwidth : (w + 1) ^ 2 < q) (hgap : 2 * w + 2 < p - q) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = 1 := by
  rcases terminal_selector_values (w := w) hp hq hqp with h | h
  · exact h
  · have hh := (balanced_window_gap_iff hp hq hqp hbal hwidth).mp h
    omega

/-- An integer strictly between q and min(2q,p) is coprime to pq. -/
theorem separated_integer_coprime {p q n : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqn : q < n) (hnq : n < 2 * q) (hnp : n < p) :
    (p * q).Coprime n := by
  apply Nat.Coprime.mul
  · apply hp.coprime_iff_not_dvd.mpr
    intro hd
    have hh := Nat.le_of_dvd (by omega : 0 < n) hd
    omega
  · apply hq.coprime_iff_not_dvd.mpr
    intro hd
    have hmod : n % q = n - q := by
      rw [Nat.mod_eq_sub_mod (by omega : q ≤ n), Nat.mod_eq_of_lt (by omega)]
    have hz := Nat.mod_eq_zero_of_dvd hd
    omega

/-- Any prefix or batch made only of units retains gcd one after modular folding. -/
theorem coprime_stream_of_terms {N : ℕ} (xs : List ℕ)
    (hxs : ∀ n ∈ xs, N.Coprime n) : Nat.gcd N (streamProduct N xs) = 1 := by
  rw [streamProduct_gcd]
  have hp : N.Coprime xs.prod := by
    induction xs with
    | nil => simp
    | cons n xs ih =>
        have hn := hxs n (by simp)
        have ht : ∀ a ∈ xs, N.Coprime a := by
          intro a ha
          exact hxs a (by simp [ha])
        simpa using hn.mul_right (ih ht)
  exact hp.gcd_eq_one

/-- All three families of bounded gcd probes are units under these interval
and cap assumptions. Lists may represent any prefixes, batches, or subsets.
The final clause covers the inexpensive odd-index probes, even if tested at
every positive index below B/2 rather than only at the actual dyadic indices. -/
theorem bounded_evidence_coprime {p q B w cap : ℕ} (hp : p.Prime)
    (hq : q.Prime) (hqp : q ≤ p) (hsep : q + w < B)
    (hBq : B < 2 * q) (hBp : B < p) (hcap : cap < q) :
    (∀ xs : List ℕ,
      (∀ n ∈ xs, max 2 (B - w) ≤ n ∧ n ≤ B) →
      Nat.gcd (p * q) (streamProduct (p * q) xs) = 1) ∧
    (∀ xs : List ℕ, (∀ n ∈ xs, n ≤ cap) →
      Nat.gcd (p * q) (xs.map correction).prod = 1) ∧
    (∀ n : ℕ, 0 < n → (n = B ∨ n ≤ B / 2) → Nat.gcd (p * q) n = 1) := by
  refine ⟨?_, ?_, ?_⟩
  · intro xs hxs
    apply coprime_stream_of_terms
    intro n hn
    obtain ⟨hlow, hhigh⟩ := hxs n hn
    have hsub : B - w ≤ n := le_trans (le_max_right _ _) hlow
    exact (separated_integer_coprime hp hq (by omega) (by omega) (by omega))
  · intro xs hxs
    exact (small_correction_product_coprime hp hq hqp xs
      (fun n hn => lt_of_le_of_lt (hxs n hn) hcap)).gcd_eq_one
  · intro n hn hindex
    rcases hindex with rfl | htail
    · exact (separated_integer_coprime hp hq (by omega) hBq hBp).gcd_eq_one
    · have hnq : n < q := by omega
      have hnf : n ∣ n.factorial := Nat.dvd_factorial hn (le_refl n)
      exact (Nat.Coprime.of_dvd_right hnf
        (small_factorial_coprime hp hq hqp hnq)).gcd_eq_one

/-- The displayed RSA-2048 prime-size and separation conditions imply every
arithmetic hypothesis of the bounded-evidence theorem at the published defaults.
These constraints are explicit assumptions, not a claim of security certification. -/
theorem rsa2048_parameter_bounds {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hqmin : (2 : ℕ) ^ 1023 ≤ q)
    (hpmax : p < (2 : ℕ) ^ 1024) (hgap : (2 : ℕ) ^ 924 < p - q) :
    q + 2048 ^ 2 < Nat.sqrt (p * q) ∧
    Nat.sqrt (p * q) < 2 * q ∧ Nat.sqrt (p * q) < p ∧ 20000 < q := by
  have hbal : p < 4 * q := by
    calc
      p < (2 : ℕ) ^ 1024 := hpmax
      _ ≤ 4 * (2 : ℕ) ^ 1023 := by norm_num
      _ ≤ 4 * q := Nat.mul_le_mul_left 4 hqmin
  have hwidth : ((2048 : ℕ) ^ 2 + 1) ^ 2 < q :=
    lt_of_lt_of_le (by norm_num) hqmin
  have hcut : 2 * (2048 : ℕ) ^ 2 + 2 < p - q :=
    lt_trans (by norm_num) hgap
  have hmiss := balanced_gap_terminal_gcd_one hp hq hqp hbal hwidth hcut
  have hrem : (2048 : ℕ) ^ 2 < Nat.sqrt (p * q) % q := by
    by_contra hh
    have hs := (terminal_selector_iff (w := (2048 : ℕ) ^ 2) hp hq hqp).mpr
      (by omega : Nat.sqrt (p * q) % q ≤ (2048 : ℕ) ^ 2)
    have hq2 := hq.two_le
    omega
  rw [balanced_remainder hq.pos hqp hbal] at hrem
  refine ⟨by omega, ?_, ?_, lt_of_lt_of_le (by norm_num) hqmin⟩
  · apply Nat.sqrt_lt.mpr
    nlinarith
  · exact sqrt_lt_larger hp.pos (by omega)

/-- At the stated 2048-bit size and separation, all arithmetic probes performed
by the published bounded stages have gcd one. This is not a formalization of
the Python interpreter or of input/output behavior. -/
theorem rsa2048_default_evidence_coprime {p q : ℕ} (hp : p.Prime)
    (hq : q.Prime) (hqp : q ≤ p) (hqmin : (2 : ℕ) ^ 1023 ≤ q)
    (hpmax : p < (2 : ℕ) ^ 1024) (hgap : (2 : ℕ) ^ 924 < p - q) :
    (∀ xs : List ℕ,
      (∀ n ∈ xs, max 2 (Nat.sqrt (p * q) - 2048 ^ 2) ≤ n ∧
        n ≤ Nat.sqrt (p * q)) →
      Nat.gcd (p * q) (streamProduct (p * q) xs) = 1) ∧
    (∀ xs : List ℕ, (∀ n ∈ xs, n ≤ 20000) →
      Nat.gcd (p * q) (xs.map correction).prod = 1) ∧
    (∀ n : ℕ, 0 < n →
      (n = Nat.sqrt (p * q) ∨ n ≤ Nat.sqrt (p * q) / 2) →
      Nat.gcd (p * q) n = 1) := by
  obtain ⟨hsep, hBq, hBp, hcap⟩ :=
    rsa2048_parameter_bounds hp hq hqp hqmin hpmax hgap
  exact bounded_evidence_coprime hp hq hqp hsep hBq hBp hcap

end FactorRecovery.EvaluationLimits
