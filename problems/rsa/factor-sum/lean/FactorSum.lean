import Mathlib.Data.Nat.Totient
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# From Repeated Addition to the Factor Sum

Author: Dom the Developer

Exact elementary identities and conditional reconstruction.  No complexity
bound for fast totient evaluation or general factorization is assumed here.
-/

namespace FactorSum

open Finset

theorem repeat_q (p q : ℕ) : ∑ _i ∈ range p, q = p * q := by simp

theorem repeat_p (p q : ℕ) : ∑ _i ∈ range q, p = p * q := by
  simp [Nat.mul_comm]

theorem alternating_pairs (p q m : ℕ) :
    ∑ _i ∈ range m, (p + q) = m * (p + q) := by simp

theorem paired_lists (p q : ℕ) (hqp : q ≤ p) :
    q * (p + q) + (p - q) * q = 2 * (p * q) := by
  have h := Nat.sub_add_cancel hqp
  nlinarith

theorem sum_gap_square (p q : ℤ) :
    (p + q)^2 - (p - q)^2 = 4 * (p * q) := by ring

theorem prime_pair_coprime {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) : p.Coprime q := by
  apply hp.coprime_iff_not_dvd.mpr
  intro hd
  have heq : q = p := (hq.dvd_iff_eq hp.ne_one).mp hd
  exact hne heq.symm

theorem mixed_sum_endpoints {p q a b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    a * p + b * q = p * q ↔
      (a = q ∧ b = 0) ∨ (a = 0 ∧ b = p) := by
  constructor
  · intro h
    have hcop := prime_pair_coprime hp hq hne
    have hdivsum : p ∣ a * p + b * q := by rw [h]; exact dvd_mul_right p q
    have hdivbp : p ∣ b * q := by
      exact (Nat.dvd_add_iff_right (dvd_mul_left p a)).mpr hdivsum
    have hdivb : p ∣ b := (hp.dvd_mul.mp hdivbp).resolve_right
      (hp.coprime_iff_not_dvd.mp hcop)
    obtain ⟨t, ht⟩ := hdivb
    have hp0 := hp.pos
    have hq0 := hq.pos
    have hcancel : (a + t * q) * p = q * p := by nlinarith
    have hshort : a + t * q = q := Nat.eq_of_mul_eq_mul_right hp0 hcancel
    have ht_le : t ≤ 1 := by
      apply Nat.le_of_mul_le_mul_right (c := q) _ hq0
      simpa using (Nat.le_add_left (t * q) a).trans_eq hshort
    have ht_cases : t = 0 ∨ t = 1 := by omega
    rcases ht_cases with rfl | rfl
    · left
      simp at ht
      constructor
      · nlinarith
      · exact ht
    · right
      simp at ht
      constructor
      · nlinarith
      · exact ht
  · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> simp [Nat.mul_comm]

theorem no_positive_mixed_sum {p q a b : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q)
    (ha : 0 < a) (hb : 0 < b) : a * p + b * q ≠ p * q := by
  intro h
  rcases (mixed_sum_endpoints hp hq hne).mp h with h | h <;> omega

theorem totient_product {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    (p * q).totient = (p - 1) * (q - 1) := by
  rw [Nat.totient_mul (prime_pair_coprime hp hq hne),
    Nat.totient_prime hp, Nat.totient_prime hq]

theorem totient_sum_identity {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    (p * q).totient + (p + q) = p * q + 1 := by
  rw [totient_product hp hq hne]
  have h1 := Nat.sub_add_cancel hp.one_lt.le
  have h2 := Nat.sub_add_cancel hq.one_lt.le
  nlinarith

theorem sum_from_totient {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    p + q = p * q + 1 - (p * q).totient := by
  have h := totient_sum_identity hp hq hne
  omega

/-- Counts non-coprime residues in [0,n); for n>1 this also counts [1,n]. -/
def noncoprimeCount (n : ℕ) : ℕ :=
  #{a ∈ range n | ¬n.Coprime a}

theorem count_on_one_to_n (n : ℕ) (hn : 1 < n) :
    noncoprimeCount n = #{a ∈ Icc 1 n | ¬n.Coprime a} := by
  have hn1 : n ≠ 1 := by omega
  have h0 : ¬n.Coprime 0 := by simpa using hn1
  have hself : ¬n.Coprime n := by simpa using hn1
  have hsplit : range (n + 1) = insert 0 (Icc 1 n) := by
    ext a
    simp only [mem_range, mem_insert, mem_Icc]
    omega
  have hfirst : #{a ∈ range (n + 1) | ¬n.Coprime a} = noncoprimeCount n + 1 := by
    simp [range_succ, filter_insert, hself, hn1, noncoprimeCount]
  have hsecond : #{a ∈ range (n + 1) | ¬n.Coprime a} =
      #{a ∈ Icc 1 n | ¬n.Coprime a} + 1 := by
    rw [hsplit]
    simp [filter_insert, h0, hn1]
  omega

theorem count_gcd_predicate (n : ℕ) (hn : 1 < n) :
    noncoprimeCount n = #{a ∈ Icc 1 n | 1 < n.gcd a} := by
  rw [count_on_one_to_n n hn]
  congr 1
  apply filter_congr
  intro a ha
  have hp : 0 < n.gcd a := Nat.gcd_pos_of_pos_left a (by omega)
  change (¬n.gcd a = 1) ↔ 1 < n.gcd a
  omega

theorem count_complement (n : ℕ) :
    noncoprimeCount n + n.totient = n := by
  rw [noncoprimeCount, Nat.totient_eq_card_coprime]
  have h := filter_card_add_filter_neg_card_eq_card (s := range n) (fun a => n.Coprime a)
  simpa [Nat.add_comm] using h

theorem count_eq_sub_totient (n : ℕ) :
    noncoprimeCount n = n - n.totient := by
  have h := count_complement n
  omega

theorem factor_sum_from_count {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    noncoprimeCount (p * q) + 1 = p + q := by
  have h1 := count_complement (p * q)
  have h2 := totient_sum_identity hp hq hne
  omega

theorem decoding_sum_and_gap (S D : ℚ) :
    (S + D) / 2 + (S - D) / 2 = S ∧
    (S + D) / 2 - (S - D) / 2 = D := by
  constructor <;> ring

theorem decoding_product (N S D : ℚ)
    (h : S^2 - D^2 = 4 * N) :
    ((S + D) / 2) * ((S - D) / 2) = N := by nlinarith

theorem recover_original_pair (p q : ℚ) :
    ((p + q) + (p - q)) / 2 = p ∧
    ((p + q) - (p - q)) / 2 = q := by
  constructor <;> ring

example : (77 : ℕ).totient = 60 := by decide
example : noncoprimeCount 77 = 17 := by decide
example : (18 : ℤ)^2 - 4^2 = 4 * 77 := by norm_num
example : ((18 + 4) / 2 : ℚ) = 11 ∧ ((18 - 4) / 2 : ℚ) = 7 := by norm_num

#print axioms mixed_sum_endpoints
#print axioms totient_sum_identity
#print axioms factor_sum_from_count
#print axioms decoding_product
#print axioms count_gcd_predicate

end FactorSum
