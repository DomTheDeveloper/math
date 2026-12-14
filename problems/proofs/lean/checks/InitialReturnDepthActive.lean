import InitialReturnDepth
import Unbounded

/-! # First hitting times after two initial square returns in A362684

Formalization by Dom the Developer. `InitialReturnDepth` is the sibling proof at
`problems/proofs/lean/InitialReturnDepth.lean`.
`Unbounded` is `_research/a362684/Unbounded.lean` in
`DomTheDeveloper/formal-conjectures` at `5c3a6ddc20845bc03e0c05e68cd1553cbafff761`.
Both modules use definitionally equal step functions.
-/

namespace A362684Lifetimes

/-- The four prescribed transitions from `x` with dyadic exponents `a` and `b`.
The last root is positive and has no primality restriction. -/
def TwoSquareReturnOpening (x a b : ℕ) : Prop :=
  ∃ p q r s t : ℕ,
    x = p ^ 2 ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧ s.Prime ∧
    p ≠ 2 ∧ q ≠ 2 ∧ r ≠ 2 ∧ s ≠ 2 ∧ 0 < t ∧
    step x = 2 ^ a * q ∧ step (2 ^ a * q) = r ^ 2 ∧
    step (r ^ 2) = 2 ^ b * s ∧ step (2 ^ b * s) = t ^ 2

namespace TwoSquareReturnOpening

/-- The published bound, expressed with the step used by `HasLifetime`. -/
theorem terminal_at_bound {x a b : ℕ} (h : TwoSquareReturnOpening x a b) :
    step^[12 * max a b + 39] x ≤ 2 := by
  obtain ⟨p, q, r, s, t, rfl, hp, hq, hr, hs, hp2, hq2, hr2, hs2, ht,
    h₁, h₂, h₃, h₄⟩ := h
  exact InitialReturns.lifetime_bound a b p q r s t hp hq hr hs hp2 hq2 hr2 hs2 ht
    h₁ h₂ h₃ h₄

/-- The least iterate reaching a value at most two exists and obeys the same bound. -/
theorem exists_bounded_lifetime {x a b : ℕ} (h : TwoSquareReturnOpening x a b) :
    ∃ τ : ℕ, HasLifetime x τ ∧ τ ≤ 12 * max a b + 39 := by
  have hpos : 0 < x := by
    obtain ⟨p, _, _, _, _, rfl, hp, _⟩ := h
    exact pow_pos hp.pos _
  have hit : ∃ k : ℕ, step^[k] x ≤ 2 := ⟨_, h.terminal_at_bound⟩
  exact ⟨Nat.find hit, ⟨hpos, Nat.find_spec hit, fun _ hk => Nat.find_min' hit hk⟩,
    Nat.find_min' hit h.terminal_at_bound⟩

/-- An orbit that is still active at depth `d` has not exhausted its opening's bound. -/
theorem active_depth_lt_bound {x a b d : ℕ} (h : TwoSquareReturnOpening x a b)
    (active : 2 < step^[d] x) : d < 12 * max a b + 39 := by
  by_contra! hle
  have closed := terminal_iterates h.terminal_at_bound (d - (12 * max a b + 39))
  rw [← Function.iterate_add_apply, Nat.sub_add_cancel hle] at closed
  exact (not_lt_of_ge closed) active

end TwoSquareReturnOpening

/-- Conditional on unbounded lifetimes, every exponent cap admits a deep active
witness. Any opening of the indicated shape on that witness exceeds the cap. -/
theorem unbounded_has_active_witness_exceeding_opening_cap
    (hu : UnboundedLifetimes) (H : ℕ) :
    ∃ x : ℕ, 0 < x ∧ 2 < step^[12 * H + 39] x ∧
      ∀ a b : ℕ, TwoSquareReturnOpening x a b → H < max a b := by
  obtain ⟨x, hx, active⟩ := unbounded_iff_active_at_every_depth.mp hu (12 * H + 39)
  refine ⟨x, hx, active, ?_⟩
  intro a b opening
  have hlt := opening.active_depth_lt_bound active
  omega

#print axioms TwoSquareReturnOpening.terminal_at_bound
#print axioms TwoSquareReturnOpening.exists_bounded_lifetime
#print axioms TwoSquareReturnOpening.active_depth_lt_bound
#print axioms unbounded_has_active_witness_exceeding_opening_cap

end A362684Lifetimes
