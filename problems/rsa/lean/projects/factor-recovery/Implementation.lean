/-
Factor Recovery: contracts for bounded exact evaluation
Author: Dom the Developer
Date: December 6, 2026

These theorems certify the arithmetic contracts used by the Python companion.
They are not a formal operational-semantics proof of the Python source, and do
not establish a polynomial-time general factorization algorithm.
-/
import FactorRecovery

set_option maxRecDepth 10000
set_option maxHeartbeats 1000000

namespace FactorRecovery.Implementation

/-- The same modular multiplication update used by the streaming evaluator. -/
def streamProduct (N : ℕ) (xs : List ℕ) : ℕ :=
  xs.foldl (fun r j => (r * j) % N) (1 % N)

/-- Folding modular multiplication gives the exact product residue. -/
theorem foldl_mod_product (N : ℕ) (xs : List ℕ) (R : ℕ) :
    xs.foldl (fun r j => (r * j) % N) (R % N) = (R * xs.prod) % N := by
  induction xs generalizing R with
  | nil => simp
  | cons x xs ih =>
      simp only [List.foldl_cons, Nat.mod_mul_mod]
      rw [ih]
      simp [List.prod_cons, Nat.mul_assoc]

/-- In particular, the streaming evaluator computes the product modulo N. -/
theorem streamProduct_eq (N : ℕ) (xs : List ℕ) :
    streamProduct N xs = xs.prod % N := by
  simpa [streamProduct] using foldl_mod_product N xs 1

/-- Reducing the streaming accumulator never changes the eventual gcd. -/
theorem streamProduct_gcd (N : ℕ) (xs : List ℕ) :
    Nat.gcd N (streamProduct N xs) = Nat.gcd N xs.prod := by
  rw [streamProduct_eq, Nat.gcd_comm N (xs.prod % N)]
  exact (Nat.gcd_rec N xs.prod).symm

/-- Reversing the term order preserves the exact residue. -/
theorem streamProduct_reverse (N : ℕ) (xs : List ℕ) :
    streamProduct N xs.reverse = streamProduct N xs := by
  simp [streamProduct_eq]

/-- A term budget selects exactly a prefix; no unvisited terms enter its result. -/
theorem prefix_product_contract (N limit : ℕ) (xs : List ℕ) :
    streamProduct N (xs.take limit) = (xs.take limit).prod % N :=
  streamProduct_eq _ _

/-- The number of terms visited never exceeds either budget or input length. -/
theorem prefix_length_contract (limit : ℕ) (xs : List ℕ) :
    (xs.take limit).length ≤ limit ∧ (xs.take limit).length ≤ xs.length := by
  simp only [List.length_take]
  exact ⟨min_le_left _ _, min_le_right _ _⟩

/-- A covered prefix is the full term list, so its product is complete. -/
theorem completed_prefix_contract (N limit : ℕ) (xs : List ℕ)
    (h : xs.length ≤ limit) :
    streamProduct N (xs.take limit) = streamProduct N xs := by
  rw [List.take_of_length_le h]

/-- Every proper divisor gives a nontrivial, multiplication-verified split. -/
theorem proper_divisor_split {N g : ℕ} (hdiv : g ∣ N)
    (hlow : 1 < g) (hhigh : g < N) :
    1 < N / g ∧ N / g < N ∧ (N / g) * g = N := by
  have hmul := Nat.div_mul_cancel hdiv
  have hN : 0 < N := by omega
  refine ⟨?_, Nat.div_lt_self hN hlow, hmul⟩
  by_contra h
  have hquot : N / g ≤ 1 := by omega
  have hh := Nat.mul_le_mul_right g hquot
  simp only [one_mul] at hh
  omega

/-- The gcd branch satisfies the same split contract whenever it is proper. -/
theorem proper_gcd_split {N R : ℕ} (hlow : 1 < Nat.gcd N R)
    (hhigh : Nat.gcd N R < N) :
    1 < N / Nat.gcd N R ∧ N / Nat.gcd N R < N ∧
      (N / Nat.gcd N R) * Nat.gcd N R = N :=
  proper_divisor_split (Nat.gcd_dvd_left _ _) hlow hhigh

/-- Prime divisibility of a list product is witnessed by an individual term. -/
theorem prime_dvd_list_product {r : ℕ} (hr : r.Prime) (xs : List ℕ) :
    r ∣ xs.prod ↔ ∃ a ∈ xs, r ∣ a := by
  induction xs with
  | nil => simp [hr.not_dvd_one]
  | cons a xs ih => simp [List.prod_cons, hr.dvd_mul, ih]

/-- A saturated product of positive terms below N contains a proper gcd probe.
This is the arithmetic basis for refining a saturated batch on general inputs. -/
theorem saturated_batch_has_proper_probe {N : ℕ} (hN : 1 < N) (xs : List ℕ)
    (hterms : ∀ a ∈ xs, 0 < a ∧ a < N)
    (hsaturated : Nat.gcd N xs.prod = N) :
    ∃ a ∈ xs, 1 < Nat.gcd N a ∧ Nat.gcd N a < N := by
  obtain ⟨r, hr, hrN⟩ := Nat.exists_prime_and_dvd (by omega : N ≠ 1)
  have hNprod : N ∣ xs.prod := by
    rw [← hsaturated]
    exact Nat.gcd_dvd_right _ _
  obtain ⟨a, ha, hra⟩ := (prime_dvd_list_product hr xs).mp (hrN.trans hNprod)
  have hapos := (hterms a ha).1
  have haN := (hterms a ha).2
  have hgpos : 0 < Nat.gcd N a := Nat.gcd_pos_of_pos_right N hapos
  have hrg : r ∣ Nat.gcd N a := Nat.dvd_gcd hrN hra
  have hrle := Nat.le_of_dvd hgpos hrg
  refine ⟨a, ha, ?_, lt_of_le_of_lt (Nat.gcd_le_right a hapos) haN⟩
  have hr2 := hr.two_le
  omega

/-- A product q(q+2) has integer square root exactly q for every q. -/
theorem near_square_sqrt (q : ℕ) : Nat.sqrt (q * (q + 2)) = q := by
  symm
  apply Nat.eq_sqrt.mpr
  constructor <;> nlinarith

/-- The width-zero positive fixture works for integer factors, without primality. -/
theorem near_square_width_zero {q : ℕ} (hq : 2 ≤ q) :
    Nat.gcd (q * (q + 2)) (terminalProduct (Nat.sqrt (q * (q + 2))) 0) = q := by
  rw [near_square_sqrt]
  simp only [terminalProduct, Nat.sub_zero, max_eq_right hq, intervalProduct,
    Finset.Icc_self, Finset.prod_singleton]
  exact Nat.gcd_eq_right (dvd_mul_right q (q + 2))

/-- In the balanced regime, the remainder is the distance from the smaller factor. -/
theorem balanced_remainder {p q : ℕ} (hq : 0 < q) (hqp : q ≤ p)
    (hbal : p < 4 * q) : Nat.sqrt (p * q) % q = Nat.sqrt (p * q) - q := by
  have hlow := smaller_le_sqrt hqp
  have hhigh : Nat.sqrt (p * q) < 2 * q := by
    apply Nat.sqrt_lt.mpr
    nlinarith
  rw [Nat.mod_eq_sub_mod hlow, Nat.mod_eq_of_lt (by omega)]

/-- Exact inclusive cutoff for sufficiently large balanced prime factors.
The assumption (w+1)^2 < q is essential to simplify the integer threshold. -/
theorem balanced_window_gap_iff {p q w : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hbal : p < 4 * q) (hwidth : (w + 1) ^ 2 < q) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) w) = q ↔
      p - q ≤ 2 * w + 2 := by
  rw [terminal_selector_iff hp hq hqp, balanced_remainder hq.pos hqp hbal]
  have hlow := smaller_le_sqrt hqp
  constructor
  · intro hwin
    have hs : Nat.sqrt (p * q) < q + w + 1 := by omega
    have hprod := Nat.sqrt_lt.mp hs
    by_contra hgap
    have hgap' : q + (2 * w + 3) ≤ p := by omega
    have hmul := Nat.mul_le_mul_right q hgap'
    nlinarith
  · intro hgap
    have hgap' : p ≤ q + (2 * w + 2) := by omega
    have hmul := Nat.mul_le_mul_right q hgap'
    have hprod : p * q < (q + w + 1) * (q + w + 1) := by nlinarith
    have hs := Nat.sqrt_lt.mpr hprod
    omega

/-- Numerical specialization of the balanced cutoff at width 2048 squared. -/
theorem balanced_2048_gap_iff {p q : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hqp : q ≤ p) (hbal : p < 4 * q) (hwidth : ((2048 : ℕ) ^ 2 + 1) ^ 2 < q) :
    Nat.gcd (p * q) (terminalProduct (Nat.sqrt (p * q)) (2048 ^ 2)) = q ↔
      p - q ≤ 8388610 := by
  simpa using balanced_window_gap_iff hp hq hqp hbal hwidth

/-- The quadratic 2048-bit window has this exact inclusive term count. -/
theorem quadratic_2048_count : (2048 : ℕ) ^ 2 + 1 = 4194305 := by norm_num

/-- Refinement of a saturated gcd is needed outside the semiprime promise. -/
theorem saturated_composite_witness :
    Nat.gcd 81 ([9, 8, 7, 6, 5, 4, 3, 2] : List ℕ).prod = 81 ∧
    Nat.gcd 81 9 = 9 := by norm_num

end FactorRecovery.Implementation
