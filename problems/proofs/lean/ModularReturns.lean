import Std.Tactic

/-! Arithmetic for prime-square returns modulo a fixed modulus.
Source sequences by Kevin L. Schwartz and Christian N. K. Anderson.
Proof and formalization by Dom the Developer. -/
namespace ModularReturns

def f (p : Int) := p*p - 3*p - 2

/-- The same two residues give alternating returns over every odd component
for which twice the cofactor is one modulo the modulus. -/
theorem odd_cycle (m u w : Int) (hw : 2*u-1 = m*w) :
    m ∣ f (-2) - u*16 ∧ m ∣ f 4 - u*4 ∧ m ∣ 2-4*u := by
  refine ⟨⟨-8*w, ?_⟩, ⟨-2*w, ?_⟩, ⟨-2*w, ?_⟩⟩ <;> grind [f]

/-- A root at every binary precision, written explicitly as an odd integer. -/
theorem binary_root (k : Nat) :
    ∃ t c : Int, f (2*t+1) = (2 * (2:Int)^k)*c := by
  induction k with
  | zero => exact ⟨0,-2,rfl⟩
  | succ k ih =>
    obtain ⟨t,c,h⟩ := ih
    let v : Int := 2^k
    change f (2*t+1) = 2*v*c at h
    refine ⟨t+v*c, c*(2*t+v*c), ?_⟩
    rw [Int.pow_succ]
    change f (2*(t+v*c)+1) = 2*(v*2)*(c*(2*t+v*c))
    grind [f]

/-- The odd binary root and its associated middle class satisfy both arrows. -/
theorem binary_arrows (m u h c v : Int)
    (hf : f h = m*c) (hu : u = m*v) :
    m ∣ f h - u*(h*h-2) ∧ m ∣ (h*h-2)+2-4*u-h*h := by
  exact ⟨⟨c-v*(h*h-2), by grind⟩, ⟨-4*v, by grind⟩⟩

#print axioms odd_cycle
#print axioms binary_root
#print axioms binary_arrows
end ModularReturns
