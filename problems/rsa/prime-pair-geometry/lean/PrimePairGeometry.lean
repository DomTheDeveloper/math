import Mathlib

/-!
# Algebraic identities for reversible prime-pair geometry

Author: Dom the Developer

These statements concern coordinate encodings with supplied inputs. They do not
construct a procedure that selects an encoded prime point from its product.

This source is supplied for targeted compilation with the pinned toolchain.
Its compilation status is recorded in README.md and verification-status.json.
-/

namespace PrimePairGeometry

def productRadius (N K : ℝ) : ℝ := N / (N + K)

def circleX (p q r : ℝ) : ℝ :=
  r * (p ^ 2 - q ^ 2) / (p ^ 2 + q ^ 2)

def circleY (p q r : ℝ) : ℝ :=
  r * (2 * p * q) / (p ^ 2 + q ^ 2)

def triangleA (p q c : ℝ) : ℝ := p / (p + q + c)

def triangleB (p q c : ℝ) : ℝ := q / (p + q + c)

def triangleW (p q c : ℝ) : ℝ := c / (p + q + c)

/-- The polynomial identity underlying the circle encoding. -/
theorem pythagorean_identity (p q : ℝ) :
    (p ^ 2 - q ^ 2) ^ 2 + (2 * p * q) ^ 2 =
      (p ^ 2 + q ^ 2) ^ 2 := by
  ring

/-- The encoded point has the supplied radius. -/
theorem circle_norm (p q r : ℝ) (hden : p ^ 2 + q ^ 2 ≠ 0) :
    circleX p q r ^ 2 + circleY p q r ^ 2 = r ^ 2 := by
  unfold circleX circleY
  field_simp [hden] <;> ring

/-- The product radius is strictly between zero and one. -/
theorem productRadius_bounds (N K : ℝ) (hN : 0 < N) (hK : 0 < K) :
    0 < productRadius N K ∧ productRadius N K < 1 := by
  have hden : 0 < N + K := add_pos hN hK
  constructor
  · exact div_pos hN hden
  · exact (div_lt_one hden).2 (by linarith)

/-- Inverting the product-to-radius map recovers the product. -/
theorem product_from_radius (N K : ℝ)
    (hden : N + K ≠ 0) (hK : K ≠ 0) :
    K * productRadius N K / (1 - productRadius N K) = N := by
  have hgap : 1 - productRadius N K = K / (N + K) := by
    unfold productRadius
    field_simp [hden] <;> ring
  rw [hgap]
  unfold productRadius
  field_simp [hden, hK] <;> ring

/-- Every encoded positive pair lies strictly inside the unit disk. -/
theorem strict_containment (p q K : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hK : 0 < K) :
    circleX p q (productRadius (p * q) K) ^ 2 +
      circleY p q (productRadius (p * q) K) ^ 2 < 1 := by
  have hdenpos : 0 < p ^ 2 + q ^ 2 := by positivity
  rw [circle_norm p q (productRadius (p * q) K) (ne_of_gt hdenpos)]
  obtain ⟨hrpos, hrlt⟩ := productRadius_bounds (p * q) K (mul_pos hp hq) hK
  have hprod :
      0 < (1 - productRadius (p * q) K) *
        (productRadius (p * q) K + 1) := by
    exact mul_pos (sub_pos.mpr hrlt) (by linarith)
  nlinarith

/-- Positivity selects the upper half of the disk. -/
theorem positive_height (p q r : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hr : 0 < r) :
    0 < circleY p q r := by
  unfold circleY
  positivity

/-- A coordinate ratio gives p/q when the point is supplied. -/
theorem circle_ratio_left (p q r : ℝ)
    (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0)
    (hden : p ^ 2 + q ^ 2 ≠ 0) :
    (r + circleX p q r) / circleY p q r = p / q := by
  unfold circleX circleY
  field_simp [hp, hq, hr, hden] <;> ring

/-- The reflected coordinate ratio gives q/p. -/
theorem circle_ratio_right (p q r : ℝ)
    (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0)
    (hden : p ^ 2 + q ^ 2 ≠ 0) :
    (r - circleX p q r) / circleY p q r = q / p := by
  unfold circleX circleY
  field_simp [hp, hq, hr, hden] <;> ring

/-- Exact recovery of the square of the first supplied factor. -/
theorem decode_left_square (p q r : ℝ)
    (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0)
    (hden : p ^ 2 + q ^ 2 ≠ 0) :
    (p * q) * ((r + circleX p q r) / circleY p q r) = p ^ 2 := by
  rw [circle_ratio_left p q r hp hq hr hden]
  field_simp [hq] <;> ring

/-- Exact recovery of the square of the second supplied factor. -/
theorem decode_right_square (p q r : ℝ)
    (hp : p ≠ 0) (hq : q ≠ 0) (hr : r ≠ 0)
    (hden : p ^ 2 + q ^ 2 ≠ 0) :
    (p * q) * ((r - circleX p q r) / circleY p q r) = q ^ 2 := by
  rw [circle_ratio_right p q r hp hq hr hden]
  field_simp [hp] <;> ring

/-- Nonnegativity turns recovery of a square into recovery of the factor. -/
theorem decode_left (p q r : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hr : r ≠ 0) :
    Real.sqrt ((p * q) * ((r + circleX p q r) / circleY p q r)) = p := by
  have hden : p ^ 2 + q ^ 2 ≠ 0 := by positivity
  rw [decode_left_square p q r (ne_of_gt hp) (ne_of_gt hq) hr hden]
  rw [Real.sqrt_sq_eq_abs, abs_of_pos hp]

theorem decode_right (p q r : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hr : r ≠ 0) :
    Real.sqrt ((p * q) * ((r - circleX p q r) / circleY p q r)) = q := by
  have hden : p ^ 2 + q ^ 2 ≠ 0 := by positivity
  rw [decode_right_square p q r (ne_of_gt hp) (ne_of_gt hq) hr hden]
  rw [Real.sqrt_sq_eq_abs, abs_of_pos hq]

/-- The three positive barycentric coordinates sum to one. -/
theorem triangle_normalization (p q c : ℝ) (hden : p + q + c ≠ 0) :
    triangleA p q c + triangleB p q c + triangleW p q c = 1 := by
  unfold triangleA triangleB triangleW
  field_simp [hden] <;> ring

theorem triangle_positive (p q c : ℝ)
    (hp : 0 < p) (hq : 0 < q) (hc : 0 < c) :
    0 < triangleA p q c ∧ 0 < triangleB p q c ∧ 0 < triangleW p q c := by
  unfold triangleA triangleB triangleW
  have hden : 0 < p + q + c := by linarith
  exact ⟨div_pos hp hden, div_pos hq hden, div_pos hc hden⟩

/-- The right-triangle coordinates decode without a square root. -/
theorem triangle_decode_left (p q c : ℝ)
    (hden : p + q + c ≠ 0) (hc : c ≠ 0) :
    c * triangleA p q c / triangleW p q c = p := by
  unfold triangleA triangleW
  field_simp [hden, hc] <;> ring

theorem triangle_decode_right (p q c : ℝ)
    (hden : p + q + c ≠ 0) (hc : c ≠ 0) :
    c * triangleB p q c / triangleW p q c = q := by
  unfold triangleB triangleW
  field_simp [hden, hc] <;> ring

theorem triangle_product (p q c : ℝ)
    (hden : p + q + c ≠ 0) (hc : c ≠ 0) :
    c ^ 2 * triangleA p q c * triangleB p q c /
      triangleW p q c ^ 2 = p * q := by
  unfold triangleA triangleB triangleW
  field_simp [hden, hc] <;> ring

/-- Normalizing with c=2 sqrt(N) yields this purely polynomial relation. -/
theorem normalized_parabola (a b : ℝ)
    (h : 4 * a * b = (1 - a - b) ^ 2) :
    a + b = (1 + (a - b) ^ 2) / 2 := by
  nlinarith [h]

theorem parabola_barycentric_sum (d : ℝ) :
    (1 + d) ^ 2 / 4 + (1 - d) ^ 2 / 4 + (1 - d ^ 2) / 2 = 1 := by
  ring

theorem parabola_product_relation (d : ℝ) :
    4 * ((1 + d) ^ 2 / 4) * ((1 - d) ^ 2 / 4) =
      ((1 - d ^ 2) / 2) ^ 2 := by
  ring

theorem parabola_decode_left (s d : ℝ)
    (hw : 1 - d ^ 2 ≠ 0) (hd : 1 - d ≠ 0) :
    (2 * s) * ((1 + d) ^ 2 / 4) / ((1 - d ^ 2) / 2) =
      s * (1 + d) / (1 - d) := by
  field_simp [hw, hd] <;> ring

theorem parabola_decode_right (s d : ℝ)
    (hw : 1 - d ^ 2 ≠ 0) (hd : 1 + d ≠ 0) :
    (2 * s) * ((1 - d) ^ 2 / 4) / ((1 - d ^ 2) / 2) =
      s * (1 - d) / (1 + d) := by
  field_simp [hw, hd] <;> ring

/-- The explicit parabola inverse preserves the supplied product s^2. -/
theorem parabola_inverse_product (s d : ℝ)
    (hminus : 1 - d ≠ 0) (hplus : 1 + d ≠ 0) :
    (s * (1 + d) / (1 - d)) * (s * (1 - d) / (1 + d)) = s ^ 2 := by
  field_simp [hminus, hplus] <;> ring

end PrimePairGeometry
