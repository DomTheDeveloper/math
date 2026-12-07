import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

/-!
# Locating the Sawtooth

Dom the Developer, December 6, 2026.

The checked core uses exact integer coordinates. Row and column ranks are
explicit parameters: this file does not assume an algorithm computing the
correct row from N. Primality and gcd are mathlib's actual Nat predicates.
No complexity bound or N-only selector is postulated.
-/

namespace LocatingSawtooth

def rowBase (r : ℕ) : ℕ := (r - 1) * (r - 2) / 2
def rowTip (r : ℕ) : ℕ := r * (r - 1) / 2
def vertexIndex (r s : ℕ) : ℕ := rowBase r + s
def leftIndex (r : ℕ) : ℕ := rowBase r + 1
def rightIndex (r : ℕ) : ℕ := rowTip r + 1

theorem row_product_identity (r : ℕ) (hr : 2 ≤ r) :
    r * (r - 1) = (r - 1) * (r - 2) + 2 * (r - 1) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hr
  simp only [Nat.add_sub_cancel_left, Nat.add_sub_assoc (by omega : 1 ≤ 2)]
  ring

theorem tip_eq_base_add (r : ℕ) (hr : 2 ≤ r) :
    rowTip r = rowBase r + (r - 1) := by
  have h := row_product_identity r hr
  unfold rowTip rowBase
  omega

theorem next_base_eq_tip (r : ℕ) :
    rowBase (r + 1) = rowTip r := by
  simp [rowBase, rowTip, Nat.mul_comm]

theorem right_is_next_left (r : ℕ) :
    rightIndex r = leftIndex (r + 1) := by
  simp [rightIndex, leftIndex, next_base_eq_tip]

theorem right_eq_tip_add_one (r : ℕ) :
    rightIndex r = rowTip r + 1 := rfl

theorem right_sub_left (r : ℕ) (hr : 2 ≤ r) :
    rightIndex r - leftIndex r = r - 1 := by
  unfold rightIndex leftIndex
  rw [tip_eq_base_add r hr]
  omega

theorem tip_sub_left (r : ℕ) (hr : 2 ≤ r) :
    rowTip r - leftIndex r = r - 2 := by
  unfold leftIndex
  rw [tip_eq_base_add r hr]
  omega

theorem vertex_sub_left (r s : ℕ) (hs : 1 ≤ s) :
    vertexIndex r s - leftIndex r = s - 1 := by
  unfold vertexIndex leftIndex
  omega

theorem recover_row_rank (r : ℕ) (hr : 2 ≤ r) :
    rightIndex r - leftIndex r + 1 = r := by
  rw [right_sub_left r hr]
  omega

theorem recover_column_rank (r s : ℕ) (hs : 1 ≤ s) :
    vertexIndex r s - leftIndex r + 1 = s := by
  rw [vertex_sub_left r s hs]
  omega

theorem vertex_in_row (r s : ℕ) (hr : 2 ≤ r)
    (hs : 1 ≤ s) (hsr : s < r) :
    leftIndex r ≤ vertexIndex r s ∧ vertexIndex r s ≤ rowTip r := by
  unfold leftIndex vertexIndex
  rw [tip_eq_base_add r hr]
  omega

abbrev Point := ℤ × ℤ
def turn90 (z : Point) : Point := (-z.2, z.1)
def turnBack (z : Point) : Point := (z.2, -z.1)

theorem turnBack_turn90 (z : Point) : turnBack (turn90 z) = z := by
  rcases z with ⟨x,y⟩
  simp [turn90, turnBack]

theorem turn90_turnBack (z : Point) : turn90 (turnBack z) = z := by
  rcases z with ⟨x,y⟩
  simp [turn90, turnBack]

theorem turn90_injective : Function.Injective turn90 := by
  intro a b h
  have := congrArg turnBack h
  simpa only [turnBack_turn90] using this

def Vertical (c : ℤ) (z : Point) : Prop := z.1 = c
def Horizontal (c : ℤ) (z : Point) : Prop := z.2 = c

theorem vertical_rotates_to_horizontal (c : ℤ) (z : Point) :
    Horizontal c (turn90 z) ↔ Vertical c z := Iff.rfl

theorem horizontal_rotates_to_vertical (c : ℤ) (z : Point) :
    Vertical (-c) (turn90 z) ↔ Horizontal c z := by
  simp [Vertical, Horizontal, turn90]

theorem fresh_vertical_coordinate (z : Point) :
    Vertical (-z.2) (turn90 z) := rfl

def vertex (r s p q : ℕ) : Point :=
  (vertexIndex r s, (p : ℤ) * q)
def peak (r p previous : ℕ) : Point :=
  (rowTip r, (p : ℤ) * previous)
def leftCavity (r p : ℕ) : Point :=
  (leftIndex r, 2 * (p : ℤ))
def rightCavity (r next : ℕ) : Point :=
  (rightIndex r, 2 * (next : ℤ))

theorem rotated_vertex (r s p q : ℕ) :
    turn90 (vertex r s p q) =
      (-((p : ℤ) * q), (vertexIndex r s : ℤ)) := rfl

theorem rotated_peak (r p previous : ℕ) :
    turn90 (peak r p previous) =
      (-((p : ℤ) * previous), (rowTip r : ℤ)) := rfl

theorem rotated_left (r p : ℕ) :
    turn90 (leftCavity r p) =
      (-(2 * (p : ℤ)), (leftIndex r : ℤ)) := rfl

theorem rotated_right (r next : ℕ) :
    turn90 (rightCavity r next) =
      (-(2 * (next : ℤ)), (rightIndex r : ℤ)) := rfl

theorem vertex_guide_known (r s p q N : ℕ) (hN : N = p * q) :
    (turn90 (vertex r s p q)).1 = -(N : ℤ) := by
  simp [turn90, vertex, hN]

theorem vertex_left_coincidence (r p : ℕ) :
    vertex r 1 p 2 = leftCavity r p := by
  simp [vertex, leftCavity, vertexIndex, leftIndex, mul_comm]

theorem vertex_peak_coincidence (r p previous : ℕ) (hr : 2 ≤ r) :
    vertex r (r - 1) p previous = peak r p previous := by
  simp [vertex, peak, vertexIndex, tip_eq_base_add r hr]

def leftCoordinate (p : ℕ) : ℤ := -(2 * (p : ℤ))
def recoverLarger (u : ℤ) : ℕ := (-u).toNat / 2

theorem recover_left_coordinate (p : ℕ) :
    recoverLarger (leftCoordinate p) = p := by
  simp only [recoverLarger, leftCoordinate, neg_neg]
  have hcast : 2 * (p : ℤ) = ((2 * p : ℕ) : ℤ) := by omega
  rw [hcast]
  omega

theorem recover_from_left_point (r p : ℕ) :
    recoverLarger (turn90 (leftCavity r p)).1 = p := by
  exact recover_left_coordinate p

theorem recover_pair_from_selected_left
    (N p q : ℕ) (u : ℤ) (hp : 0 < p)
    (hN : N = p * q) (hu : u = leftCoordinate p) :
    recoverLarger u = p ∧ N / recoverLarger u = q := by
  subst u
  rw [recover_left_coordinate]
  constructor
  · rfl
  · rw [hN, Nat.mul_div_right _ hp]

theorem conditional_selector_recovery
    (select : ℕ → ℤ)
    (hselect : ∀ p q : ℕ, Nat.Prime p → Nat.Prime q → q < p →
      select (p * q) = leftCoordinate p)
    (p q : ℕ) (hp : Nat.Prime p) (hq : Nat.Prime q) (hqp : q < p) :
    recoverLarger (select (p * q)) = p ∧
      (p * q) / recoverLarger (select (p * q)) = q :=
  recover_pair_from_selected_left (p * q) p q (select (p * q))
    hp.pos rfl (hselect p q hp hq hqp)

theorem peak_gcd_coprime (p q previous : ℕ) (h : Nat.Coprime q previous) :
    Nat.gcd (p * q) (p * previous) = p := by
  rw [Nat.gcd_mul_left, h.gcd_eq_one, Nat.mul_one]

theorem peak_gcd_distinct_primes (p q previous : ℕ)
    (hq : Nat.Prime q) (hprevious : Nat.Prime previous) (hne : q ≠ previous) :
    Nat.gcd (p * q) (p * previous) = p := by
  exact peak_gcd_coprime p q previous ((Nat.coprime_primes hq hprevious).mpr hne)

theorem peak_gcd_below_peak (p q previous : ℕ)
    (hq : Nat.Prime q) (hprevious : Nat.Prime previous) (h : q < previous) :
    Nat.gcd (p * q) (p * previous) = p :=
  peak_gcd_distinct_primes p q previous hq hprevious (Nat.ne_of_lt h)

theorem peak_equal_input (p q previous : ℕ) (h : q = previous) :
    p * previous = p * q ∧ Nat.gcd (p * q) (p * previous) = p * q := by
  subst previous
  simp

theorem product_height_below_peak (p q previous : ℕ)
    (hp : 0 < p) (h : q < previous) : p * q < p * previous :=
  Nat.mul_lt_mul_of_pos_left h hp

theorem ordered_prime_products_injective
    (p q a b : ℕ)
    (hp : Nat.Prime p) (hq : Nat.Prime q)
    (ha : Nat.Prime a) (hb : Nat.Prime b)
    (hqp : q < p) (hba : b < a) (hprod : p * q = a * b) :
    p = a ∧ q = b := by
  have hpdvd : p ∣ a * b := by
    rw [← hprod]
    exact Nat.dvd_mul_right p q
  rcases hp.dvd_mul.mp hpdvd with hpa | hpb
  · have hpaeq : p = a := (Nat.prime_dvd_prime_iff_eq hp ha).mp hpa
    subst a
    exact ⟨rfl, Nat.eq_of_mul_eq_mul_left hp.pos hprod⟩
  · have hpbeq : p = b := (Nat.prime_dvd_prime_iff_eq hp hb).mp hpb
    have hadvd : a ∣ p * q := by
      rw [hprod]
      exact Nat.dvd_mul_right a b
    rcases ha.dvd_mul.mp hadvd with hap | haq
    · have haeq : a = p := (Nat.prime_dvd_prime_iff_eq ha hp).mp hap
      omega
    · have haeq : a = q := (Nat.prime_dvd_prime_iff_eq ha hq).mp haq
      omega

theorem example_offsets :
    rowBase 6 = 10 ∧ rowTip 6 = 15 ∧ vertexIndex 6 4 = 14 ∧
      leftIndex 6 = 11 ∧ rightIndex 6 = 16 := by
  norm_num [rowBase, rowTip, vertexIndex, leftIndex, rightIndex]

theorem example_features :
    vertex 6 4 13 7 = (14,91) ∧ peak 6 13 11 = (15,143) ∧
    leftCavity 6 13 = (11,26) ∧ rightCavity 6 17 = (16,34) := by
  norm_num [vertex, peak, leftCavity, rightCavity, vertexIndex, rowBase,
    rowTip, leftIndex, rightIndex]

theorem example_rotated_features :
    turn90 (vertex 6 4 13 7) = (-91,14) ∧
    turn90 (peak 6 13 11) = (-143,15) ∧
    turn90 (leftCavity 6 13) = (-26,11) ∧
    turn90 (rightCavity 6 17) = (-34,16) := by
  norm_num [turn90, vertex, peak, leftCavity, rightCavity, vertexIndex,
    rowBase, rowTip, leftIndex, rightIndex]

theorem example_recovery :
    recoverLarger (-26) = 13 ∧ 91 / recoverLarger (-26) = 7 ∧
      Nat.gcd 91 143 = 13 := by
  change recoverLarger (leftCoordinate 13) = 13 ∧
    91 / recoverLarger (leftCoordinate 13) = 7 ∧ Nat.gcd 91 143 = 13
  rw [recover_left_coordinate]
  norm_num

theorem example_prime_values :
    Nat.Prime 7 ∧ Nat.Prime 11 ∧ Nat.Prime 13 ∧ Nat.Prime 17 := by
  norm_num

end LocatingSawtooth
