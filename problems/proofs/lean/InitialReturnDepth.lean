import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic

/-! # A lifetime bound from the first two prime-square returns
Sequence sources: Kevin L. Schwartz and Christian N. K. Anderson.
Proof and formalization by Dom the Developer.

The finite-family rational-slope method was published in DomTheDeveloper/math#349.
The explicit estimate below concerns only the first four steps. Later iterates
are unrestricted. The dyadic prime-power identity comes from math#290. The step and terminal lemmas are from Unbounded.lean at 7771c75c. The modulo-three
argument is from ModuloThree.lean. The shifted-size descent is reproduced from SquareReturns.lean at 5c3a6ddc.
-/
namespace A362684Lifetimes.InitialReturns
open Finset

def step (x : ℕ) : ℕ :=
  if x = 0 then 0 else 4 * x + 1 - (2 * x).divisors.sum id

theorem step_le_sub_two {x : ℕ} (hx : 2 < x) : step x ≤ x-2 := by
  have h0 : 2*x ≠ 0 := by omega
  have sub : ({1,2,x,2*x} : Finset ℕ) ⊆ (2*x).divisors := by
    intro d hd
    simp only [mem_insert,mem_singleton] at hd
    apply Nat.mem_divisors.mpr
    refine ⟨?_,h0⟩
    rcases hd with rfl|rfl|rfl|rfl <;> simp
  have bound := Finset.sum_le_sum_of_subset (f := id) sub
  have size : ({1,2,x,2*x} : Finset ℕ).sum id = 1+2+x+2*x := by
    simp [Finset.sum_insert, show 1 ≠ x by omega, show 1 ≠ 2*x by omega,
      show 2 ≠ x by omega, show 2 ≠ 2*x by omega, show x ≠ 2*x by omega]
    omega
  rw [size] at bound
  change 1+2+x+2*x ≤ (2*x).divisors.sum id at bound
  simp only [step, show x ≠ 0 by omega, ↓reduceIte]
  omega

theorem terminal_closed {x : ℕ} (h : x ≤ 2) : step x ≤ 2 := by
  interval_cases x <;> decide

theorem terminal_iterates {x : ℕ} (h : x ≤ 2) (k : ℕ) : step^[k] x ≤ 2 := by
  induction k with
  | zero => exact h
  | succ k ih => rw [Function.iterate_succ_apply']; exact terminal_closed ih

/-- The exponent of two in a positive integer is odd. -/
def OddTwoExponent (n : ℕ) : Prop :=
  ∃ k m : ℕ, Odd m ∧ n = 2^(2*k+1)*m

theorem triple_stops {n : ℕ} (h : 3 ∣ n) : step n ≤ 1 := by
  obtain ⟨k,rfl⟩ := h
  by_cases hk : k=0
  · simp [hk,step]
  have mem (d : ℕ) (hd : d ∣ 6) : d*k ∈ (2*(3*k)).divisors := by
    apply Nat.mem_divisors.mpr
    refine ⟨?_,by omega⟩
    obtain ⟨j,hj⟩ := hd
    exact ⟨j, by calc 2*(3*k) = 6*k := by ring
                        _ = (d*k)*j := by rw [hj]; ring⟩
  have sub : ({k,2*k,3*k,6*k} : Finset ℕ) ⊆ (2*(3*k)).divisors := by
    intro d hd
    simp only [mem_insert,mem_singleton] at hd
    rcases hd with rfl|rfl|rfl|rfl
    · simpa using mem 1 (by decide)
    · exact mem 2 (by decide)
    · exact mem 3 (by decide)
    · exact mem 6 (by decide)
  have bound := Finset.sum_le_sum_of_subset (f := id) sub
  have val : ({k,2*k,3*k,6*k} : Finset ℕ).sum id = 12*k := by
    simp [Finset.sum_insert,show k ≠ 2*k by omega,show k ≠ 3*k by omega,
      show k ≠ 6*k by omega,show 2*k ≠ 3*k by omega,show 2*k ≠ 6*k by omega,
      show 3*k ≠ 6*k by omega]
    omega
  rw [val] at bound
  change 12*k ≤ (2*(3*k)).divisors.sum id at bound
  simp only [step, show 3*k ≠ 0 by omega, ↓reduceIte]
  omega

private theorem three_dvd_geom (k : ℕ) : 3 ∣ ∑ i ∈ range (2*k+2), (2:ℕ)^i := by
  induction k with
  | zero => decide
  | succ k ih =>
    obtain ⟨t,ht⟩ := ih
    refine ⟨t+2^(2*k+2),?_⟩
    rw [show 2*(k+1)+2 = (2*k+2+1)+1 by omega,sum_range_succ,sum_range_succ,ht,pow_succ]
    ring

/-- An even exponent of two makes the geometric factor of the divisor sum
divisible by three. -/
private theorem divisible_of_even_exponent {n : ℕ} (ha : 2 < step n) (h : ¬ OddTwoExponent n) :
    3 ∣ (2*n).divisors.sum id := by
  have hn : n ≠ 0 := by rintro rfl; simp [step] at ha
  obtain ⟨v,m,hm,hv⟩ := Nat.exists_eq_two_pow_mul_odd hn
  have he : v = 2*(v/2) := by
    by_contra h'
    exact h ⟨v/2,m,hm,by rwa [show 2*(v/2)+1=v by omega]⟩
  let k := v/2
  have hv' : n = 2^(2*k)*m := by dsimp only [k]; rw [← he]; exact hv
  have h2m : Nat.Coprime 2 m := Nat.prime_two.coprime_iff_not_dvd.mpr (by
    intro hd
    have := (even_iff_two_dvd.mpr hd : Even m)
    exact (Nat.not_even_iff_odd.mpr hm) this)
  have mulid : 2*n=2^(2*k+1)*m := by rw [hv',pow_succ]; ring
  change 3 ∣ ∑ d ∈ (2*n).divisors, d
  rw [mulid,(h2m.pow_left (2*k+1)).sum_divisors_mul,
    ← ArithmeticFunction.sigma_one_apply, ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_two]
  exact dvd_mul_of_dvd_left (three_dvd_geom k) _

private theorem advance_of_divisible {n : ℕ} (ha : 2 < step n)
    (dvd : 3 ∣ (2*n).divisors.sum id) : step n % 3 = (n+1)%3 := by
  have hn : n ≠ 0 := by rintro rfl; simp [step] at ha
  obtain ⟨z,hz⟩ := dvd
  simp only [step, hn, ↓reduceIte, hz] at ha ⊢
  omega

private theorem divsum_of_two_mod_three {N : ℕ} (hn : N%3=2) :
    3 ∣ N.divisors.sum id := by
  have each (d : ℕ) (hd : d ∈ N.divisors) : 3 ∣ (d + N/d) := by
    have prod := Nat.mul_div_cancel' (Nat.mem_divisors.mp hd).1
    have rem := congrArg (fun a : ℕ => a%3) prod
    change (d*(N/d))%3 = N%3 at rem
    rw [Nat.mul_mod,hn] at rem
    have h₁ := Nat.mod_lt d (by decide : 0<3)
    have h₂ := Nat.mod_lt (N/d) (by decide : 0<3)
    apply Nat.dvd_of_mod_eq_zero
    rw [Nat.add_mod]
    interval_cases h : d%3 <;> interval_cases j : (N/d)%3 <;> simp_all
  have h := Finset.dvd_sum each
  rw [Finset.sum_add_distrib] at h
  have eq := Nat.sum_div_divisors N id
  change (∑ d ∈ N.divisors, N/d) = N.divisors.sum id at eq
  rw [eq] at h
  change 3 ∣ N.divisors.sum id + N.divisors.sum id at h
  omega

private theorem active_prev {x : ℕ} (h : 2 < step x) : 2 < x := by
  by_contra! hx
  exact (Nat.not_lt_of_ge (terminal_closed hx)) h

/-- A starter where divisibility by three of the divisor sum fails. -/
def ResetStarter (n : ℕ) : Prop :=
  n%3=2 ∧ OddTwoExponent n ∧ ¬ 3 ∣ (2*n).divisors.sum id

private theorem reset_of_exception {n : ℕ} (ha : 2 < step n)
    (h : ¬ 3 ∣ (2*n).divisors.sum id) : ResetStarter n := by
  have hr : n%3≠0 := by
    intro hz
    have := triple_stops (Nat.dvd_of_mod_eq_zero hz)
    omega
  have ho : n%3≠1 := by
    intro hz
    exact h (divsum_of_two_mod_three (show 2*n%3=2 by omega))
  exact ⟨by omega, by by_contra h'; exact h (divisible_of_even_exponent ha h'), h⟩

/-- If the third iterate is active, one of the first two inputs is 2 modulo
three, has odd valuation at two, and has divisor sum of twice the input
nonzero modulo three. -/
theorem reset_in_two {x : ℕ} (h : 2 < step^[3] x) :
    ResetStarter x ∨ ResetStarter (step x) := by
  change 2 < step (step (step x)) at h
  have h2 := active_prev h
  have h1 := active_prev h2
  by_contra! bad
  have d1 : 3 ∣ (2*x).divisors.sum id := by by_contra h'; exact bad.1 (reset_of_exception h1 h')
  have d2 : 3 ∣ (2*step x).divisors.sum id := by by_contra h'; exact bad.2 (reset_of_exception h2 h')
  have a := advance_of_divisible h1 d1
  have b := advance_of_divisible h2 d2
  have ex {y : ℕ} (hy : 2 < step y) : y%3 ≠ 0 := by
    intro e
    have := triple_stops (Nat.dvd_of_mod_eq_zero e)
    omega
  have r0 := ex h1
  have r1 := ex h2
  have r2 := ex h
  omega

private theorem prime_power_identity (a p e : ℕ) (hp : p.Prime) (hodd : p ≠ 2) :
    let n := 2^a * p^e
    4 * (n : ℤ) + 1 - ((2*n).divisors.sum id : ℕ) =
      2 + ((p : ℤ) - 4 * (2:ℤ)^a) * ↑(∑ i ∈ range e, p^i) := by
  dsimp only
  have hc : Nat.Coprime (2^(a+1)) (p^e) :=
    ((Nat.coprime_primes Nat.prime_two hp).2 (Ne.symm hodd)).pow_left _ |>.pow_right _
  have two : (∑ i ∈ range (a+1+1), (2:ℕ)^i) + 1 = 4*2^a := by
    clear hc
    induction a with
    | zero => decide
    | succ a ih =>
      rw [sum_range_succ (n := a+1+1)]
      rw [add_right_comm, ih]
      ring
  have geom : (p:ℤ)^e = 1 + ((p:ℤ)-1) * ↑(∑ i ∈ range e, p^i) := by
    clear hc
    induction e with
    | zero => simp
    | succ e ih => rw [sum_range_succ, Nat.cast_add, Nat.cast_pow, pow_succ]; linear_combination ih
  have hn : 2*(2^a*p^e) = 2^(a+1)*p^e := by ring
  rw [hn]
  change 4 * ((2^a*p^e : ℕ) : ℤ) + 1 - ↑(∑ d ∈ (2^(a+1)*p^e).divisors, d) = _
  rw [hc.sum_divisors_mul, ← ArithmeticFunction.sigma_one_apply, ← ArithmeticFunction.sigma_one_apply,
    ArithmeticFunction.sigma_one_apply_prime_pow Nat.prime_two,
    ArithmeticFunction.sigma_one_apply_prime_pow hp, sum_range_succ (n := e)]
  have tw : (↑(∑ i ∈ range (a+1+1), (2:ℕ)^i) : ℤ) + 1 = 4*(2:ℤ)^a := by exact_mod_cast two
  simp only [Nat.cast_add, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat]
  linear_combination geom - ((p:ℤ)^e+↑(∑ i ∈ range e, p^i))*tw

private theorem earlier_active {x b j : ℕ} (h : 2 < step^[b] x) (hj : j ≤ b) :
    2 < step^[j] x := by
  by_contra! stop
  have := terminal_iterates stop (b-j)
  rw [← Function.iterate_add_apply,Nat.sub_add_cancel hj] at this
  omega

private theorem even_step_bound {x : ℕ} (he : Even x) (h : 2 < step x) :
    2 * step x + 12 ≤ x := by
  obtain ⟨m,hm⟩ := he
  have hx : x=2*m := by omega
  clear hm
  subst x
  by_cases sm : m ≤ 4
  · interval_cases m <;> exfalso <;> revert h <;> decide
  have nn : 2*(2*m) ≠ 0 := by omega
  have sub : ({1,2,4,m,2*m,4*m} : Finset ℕ) ⊆ (2*(2*m)).divisors := by
    intro d hd
    simp only [mem_insert,mem_singleton] at hd
    apply Nat.mem_divisors.mpr
    refine ⟨?_,nn⟩
    rcases hd with rfl|rfl|rfl|rfl|rfl|rfl
    · simp
    · simp
    · use m; ring
    · use 4; ring
    · simp
    · convert dvd_refl (4*m) using 1; ring
  have lower := Finset.sum_le_sum_of_subset (f:=id) sub
  have sumid : ({1,2,4,m,2*m,4*m} : Finset ℕ).sum id = 7+7*m := by
    simp [Finset.sum_insert, show 1≠m by omega,
      show 1≠2*m by omega,show 1≠4*m by omega,show 2≠m by omega,
      show 2≠2*m by omega,show 2≠4*m by omega,show 4≠m by omega,
      show 4≠2*m by omega,show 4≠4*m by omega,show m≠2*m by omega,
      show m≠4*m by omega,show 2*m≠4*m by omega]; omega
  rw [sumid] at lower
  change 7+7*m ≤ (2*(2*m)).divisors.sum id at lower
  simp only [step,show 2*m ≠ 0 by omega,↓reduceIte] at h ⊢
  omega

private theorem pair_shrinks {x : ℕ} (h : 2 < step^[3] x) : 2*step^[2] x+12 ≤ x := by
  have h0 := earlier_active h (j:=0) (by decide)
  have h1 := earlier_active h (j:=1) (by decide)
  have h2 := earlier_active h (j:=2) (by decide)
  change 2 < x at h0
  change 2 < step x at h1
  change 2 < step (step x) at h2
  change 2*step (step x)+12 ≤ x
  have ev {y : ℕ} (hr : ResetStarter y) : Even y := by
    obtain ⟨k,m,_,hk⟩ := hr.2.1
    rw [hk,pow_succ]; exact even_iff_two_dvd.mpr (by use 2^(2*k)*m; ring)
  rcases reset_in_two h with h | h
  · have := even_step_bound (ev h) h1
    have := step_le_sub_two h1
    omega
  · have := even_step_bound (ev h) h2
    have := step_le_sub_two h0
    omega

/-- The shifted size halves at least once per two steps, while the next
iterate after the selected segment is still active. -/
private theorem pair_decay (k x : ℕ) (h : 2 < step^[2*k+1] x) :
    2^k * (step^[2*k] x + 12) ≤ x + 12 := by
  induction k generalizing x with
  | zero => simp
  | succ k ih =>
    let y := step^[2] x
    have shift (i : ℕ) : step^[i] y = step^[i+2] x := by
      exact (Function.iterate_add_apply step i 2 x).symm
    have h3 := earlier_active h (j:=3) (by omega)
    have sh := pair_shrinks h3
    have hh : 2 < step^[2*k+1] y := by
      rw [shift]; exact h
    have ih' := ih y hh
    rw [shift] at ih'
    have e : 2*(k+1)=2*k+2 := by omega
    rw [e,pow_succ]
    change 2*y+12 ≤ x at sh
    nlinarith only [ih',sh]

/-- Quantitative separation of the integer gap in two consecutive square returns. -/
private theorem separation (u v d A B t C D : ℤ)
    (hu : 1 ≤ u) (hv : 1 ≤ v) (hd : 0 < d) (prod : d^2 = u*v)
    (ha : 0 ≤ A) (hb : 0 ≤ B) (ht : 0 ≤ t) (hc : 0<C) (he : 0<D)
    (eqA : A^2=u*(B+3)^2+C) (eqB : B^2=4*v*t^2+D) :
    t ≤ 4*(C+u*D) := by
  let U := Real.sqrt u
  let V := Real.sqrt v
  have u2 : U^2=(u:ℝ) := Real.sq_sqrt (by exact_mod_cast (by omega : 0 ≤ u))
  have v2 : V^2=(v:ℝ) := Real.sq_sqrt (by exact_mod_cast (by omega : 0 ≤ v))
  have U1 : 1 ≤ U := by dsimp [U]; simpa using Real.sqrt_le_sqrt (by exact_mod_cast hu : (1:ℝ) ≤ u)
  have V1 : 1 ≤ V := by dsimp [V]; simpa using Real.sqrt_le_sqrt (by exact_mod_cast hv : (1:ℝ) ≤ v)
  have e : (d:ℝ)^2=(u:ℝ)*v := by exact_mod_cast prod
  have de : (d:ℝ)=U*V := by
    have eq : (U*V)^2=(d:ℝ)^2 := by rw [mul_pow,u2,v2,e]
    have dpos : 0 < (d:ℝ) := by exact_mod_cast hd
    rcases sq_eq_sq_iff_eq_or_eq_neg.mp eq with pos | neg
    · exact pos.symm
    · nlinarith only [neg,dpos,mul_nonneg (by linarith : 0 ≤ U) (by linarith : 0 ≤ V)]
  have EA : (A:ℝ)^2=(u:ℝ)*((B:ℝ)+3)^2+C := by exact_mod_cast eqA
  have EB : (B:ℝ)^2=4*(v:ℝ)*(t:ℝ)^2+D := by exact_mod_cast eqB
  let X := (A:ℝ)-U*((B:ℝ)+3)
  let Y := (B:ℝ)-2*V*(t:ℝ)
  have xeq : ((A:ℝ)+U*((B:ℝ)+3))*X=C := by dsimp [X]; linear_combination EA - ((B:ℝ)+3)^2*u2
  have yeq : ((B:ℝ)+2*V*(t:ℝ))*Y=D := by dsimp [Y]; linear_combination EB - 4*(t:ℝ)^2*v2
  have Hc : (0:ℝ)<C := by exact_mod_cast hc
  have Hd : (0:ℝ)<D := by exact_mod_cast he
  have Ha : (0:ℝ)≤A := by exact_mod_cast ha
  have Hb : (0:ℝ)≤B := by exact_mod_cast hb
  have Ht : (0:ℝ)≤t := by exact_mod_cast ht
  have Hp : 0 < U := by linarith
  have Hq : 0 < V := by linarith
  have Xp : 0<X := pos_of_mul_pos_right (xeq ▸ Hc) (by positivity)
  have Yp : 0<Y := pos_of_mul_pos_right (yeq ▸ Hd) (by positivity)
  let h := A-2*d*t
  let g := X+U*Y
  have key : (h:ℝ)=3*U+g := by dsimp [h,g,X,Y]; push_cast; rw [de]; ring
  have gp : 0<g := by dsimp [g]; positivity
  have hi : 9*u<h^2 := by
    have high : 3*U<(h:ℝ) := by linarith
    have hsq := mul_self_lt_mul_self (by positivity : 0 ≤ 3*U) high
    have hsq' : 9*(u:ℝ)<(h:ℝ)^2 := by nlinarith only [hsq,u2]
    exact_mod_cast hsq'
  have intgap : 1 ≤ (h:ℝ)^2-9*(u:ℝ) := by exact_mod_cast (by omega : 1 ≤ h^2-9*u)
  have gap : 1 ≤ (6*U+1)*g := by
    by_cases sm : g ≤ 1
    · nlinarith only [intgap,u2,show (h:ℝ)^2=(3*U+g)^2 by rw [key],
        mul_nonneg gp.le (sub_nonneg.mpr sm)]
    · nlinarith only [mul_nonneg Hp.le gp.le,le_of_not_ge sm]
  have gap' : 1 ≤ 7*(d:ℝ)*g := by
    have := mul_nonneg Hp.le (sub_nonneg.mpr V1)
    rw [de]; exact gap.trans (mul_le_mul_of_nonneg_right (by linarith) gp.le)
  have s1 : 2*(d:ℝ)*(t:ℝ) ≤ (A:ℝ)+U*((B:ℝ)+3) := by
    rw [de]; dsimp [Y] at Yp
    nlinarith only [mul_nonneg Hp.le Yp.le,Ha,Hp.le]
  have s2 : 2*V*(t:ℝ)≤(B:ℝ)+2*V*(t:ℝ) := by linarith
  have l1 := mul_le_mul_of_nonneg_right s1 Xp.le
  have l2 := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right s2 Yp.le)
    (sq_nonneg U)
  rw [xeq] at l1
  rw [yeq] at l2
  have tot : 2*(d:ℝ)*(t:ℝ)*g ≤ (C:ℝ)+(u:ℝ)*(D:ℝ) := by
    dsimp [g]; rw [de] at l1 ⊢
    rw [←u2]; linarith only [l1,l2]
  have last := mul_le_mul_of_nonneg_left gap' Ht
  have fin : (t:ℝ) ≤ 4*((C:ℝ)+(u:ℝ)*(D:ℝ)) := by
    nlinarith only [last,tot,Hc, mul_nonneg (by exact_mod_cast (by omega : 0≤u) : (0:ℝ)≤u) Hd.le]
  exact_mod_cast fin
private def C (u : ℤ) := (4*u-1)^2+16
private theorem cpos (u : ℤ) : 0 < C u := by unfold C; positivity

private theorem edge_formula (a p e y : ℕ) (hp : p.Prime) (ho : p ≠ 2)
    (hy : 0 < y) (hit : step (2^a*p^e)=y) :
    (y : ℤ) = 2+((p:ℤ)-4*(2:ℤ)^a)*↑(∑ i ∈ Finset.range e,p^i) := by
  have nz : 2^a*p^e ≠ 0 := mul_ne_zero (pow_ne_zero _ (by decide)) (pow_ne_zero _ hp.ne_zero)
  simp only [step,nz,↓reduceIte] at hit
  have H := prime_power_identity a p e hp ho
  dsimp only at H
  have eq : 4*((2^a*p^e:ℕ):ℤ)+1-↑((2*(2^a*p^e)).divisors.sum id)=(y:ℤ) := by omega
  rwa [eq] at H

private theorem disc (a p q z : ℕ) (hp : p.Prime) (hq : q.Prime)
    (hpo : p ≠ 2) (hqo : q ≠ 2) (hz : 0 < z)
    (h1 : step (p^2)=2^a*q) (h2 : step (2^a*q)=z^2) :
    (2*(p:ℤ)-3)^2=4*(2:ℤ)^a*(z:ℤ)^2+C ((2:ℤ)^a) := by
  have g := edge_formula 0 p 2 (2^a*q) hp hpo
    (mul_pos (pow_pos (by decide) _) hq.pos) (by simpa using h1)
  have f := edge_formula a q 1 (z^2) hq hqo (pow_pos hz _) (by simpa using h2)
  norm_num [Finset.sum_range_succ] at g f
  unfold C
  linear_combination -4*g - 4*(2:ℤ)^a*f

/-- The first four iterates have the indicated two prime-square returns. -/
def Linked (i j x : ℕ) : Prop := ∃ p q r s t : ℕ,
    x=p^2 ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧ s.Prime ∧
    p≠2 ∧ q≠2 ∧ r≠2 ∧ s≠2 ∧ 0<t ∧
    step x=2^(2*i+1)*q ∧ step (2^(2*i+1)*q)=r^2 ∧
    step (r^2)=2^(2*j+1)*s ∧ step (2^(2*j+1)*s)=t^2


private theorem cost (u M : ℤ) (hu : 1 ≤ u) (hM : u ≤ M) : C u ≤ 32*M^2 := by
  have hh := mul_self_le_mul_self (by omega : 0 ≤ u) hM
  unfold C; nlinarith only [hu,hh,sq_nonneg (u-1)]

/-- After two initial returns, the rest of the orbit is unrestricted. -/
private theorem odd_lifetime_bound (i j H x : ℕ) (hi : 2*i+1 ≤ H) (hj : 2*j+1 ≤ H)
    (links : Linked i j x) : step^[12*H+39] x ≤ 2 := by
  obtain ⟨p,q,r,s,t,rfl,hp,hq,hr,hs,hpo,hqo,hro,hso,ht,e1,e2,e3,e4⟩ := links
  let u := (2:ℤ)^(2*i+1)
  let v := (2:ℤ)^(2*j+1)
  let d := (2:ℤ)^(i+j+1)
  let M := (2:ℤ)^H
  have hu : 1 ≤ u := by dsimp [u]; exact one_le_pow₀ (by decide)
  have hv : 1 ≤ v := by dsimp [v]; exact one_le_pow₀ (by decide)
  have hM : 1 ≤ M := by dsimp [M]; exact one_le_pow₀ (by decide)
  have um : u ≤ M := pow_le_pow_right₀ (by decide) hi
  have vm : v ≤ M := pow_le_pow_right₀ (by decide) hj
  have prod : d^2=u*v := by dsimp [u,v,d]; rw [←pow_mul,←pow_add]; congr 1; omega
  have first := disc _ _ _ _ hp hq hpo hqo hr.pos e1 e2
  have second := disc _ _ _ _ hr hs hro hso ht e3 e4
  change _=4*u*(r:ℤ)^2+C u at first
  have pp := hp.two_le
  have rr := hr.two_le
  have bound := separation u v d (2*(p:ℤ)-3) (2*(r:ℤ)-3) t (C u) (C v)
    hu hv (by dsimp [d]; positivity) prod (by omega) (by omega) (by positivity)
    (cpos _) (cpos _) (by linear_combination first) second
  have b : (t:ℤ) ≤ 256*M^3 := by
    have h1 := cost u M hu um
    have h2 := mul_le_mul_of_nonneg_left (cost v M hv vm) (show 0 ≤ u by omega)
    have h3 := mul_le_mul_of_nonneg_right um (sq_nonneg M)
    have h4 := mul_nonneg (show 0 ≤ M-1 by omega) (sq_nonneg M)
    nlinarith only [h1,h2,h3,h4,bound]
  have root : t ≤ 2^(3*H+8) := by
    have v' : (256:ℤ)*M^3 = 2^(3*H+8) := by
      dsimp [M]; rw [←pow_mul,pow_add, Nat.mul_comm H 3]; ring
    rw [v'] at b; exact_mod_cast b
  have size := Nat.pow_le_pow_left root 2
  rw [←pow_mul,show (3*H+8)*2=6*H+16 by omega] at size
  have orbit : step^[4] (p^2)=t^2 := by
    change step (step (step (step (p^2))))=t^2
    rw [e1,e2,e3,e4]
  by_contra! h
  rw [show 12*H+39=(2*(6*H+17)+1)+4 by omega, Function.iterate_add_apply,orbit] at h
  have decay := pair_decay (6*H+17) (t^2) h
  have lo := Nat.mul_le_mul_left (2^(6*H+17)) (show 12 ≤ step^[2*(6*H+17)] (t^2)+12 by omega)
  have powpos : 0 < (2:ℕ)^(6*H+16) := by positivity
  rw [show 6*H+17=(6*H+16)+1 by omega,pow_succ] at lo decay
  omega

private theorem vtwo (a q : ℕ) (hq : Odd q) :
    (2^a*q).factorization 2 = a := by
  have nz : q ≠ 0 := by obtain ⟨k,h⟩ := hq; omega
  have nd : ¬2 ∣ q := by simpa [←even_iff_two_dvd] using (Nat.not_even_iff_odd.mpr hq)
  rw [Nat.factorization_mul (pow_ne_zero _ (by decide)) nz, Finsupp.add_apply,
    Nat.factorization_pow_self Nat.prime_two,Nat.factorization_eq_zero_of_not_dvd nd,add_zero]

private theorem valuation_odd {n : ℕ} (hx : OddTwoExponent n) :
    ∃ k, n.factorization 2 = 2*k+1 := by
  obtain ⟨k,m,hm,rfl⟩ := hx
  exact ⟨k,vtwo _ _ hm⟩

private theorem forced {a q y : ℕ} (hq : Odd q) (hit : step (2^a*q)=y^2)
    (active : 2 < step^[3] (2^a*q)) : ∃ k, a=2*k+1 := by
  rcases reset_in_two active with hn|hn
  · obtain ⟨k,eq⟩ := valuation_odd hn.2.1
    exact ⟨k,(vtwo a q hq).symm.trans eq⟩
  · obtain ⟨k,eq⟩ := valuation_odd hn.2.1
    rw [hit,Nat.factorization_pow,Finsupp.smul_apply,smul_eq_mul] at eq
    omega

/-- A uniform bound for arbitrary dyadic exponents a and b. All steps
after the two displayed square returns are unrestricted. -/
theorem lifetime_bound (a b p q r s t : ℕ)
    (hp : p.Prime) (hq : q.Prime) (hr : r.Prime) (hs : s.Prime)
    (hpo : p≠2) (hqo : q≠2) (hro : r≠2) (hso : s≠2) (ht : 0<t)
    (e1 : step (p^2)=2^a*q) (e2 : step (2^a*q)=r^2)
    (e3 : step (r^2)=2^b*s) (e4 : step (2^b*s)=t^2) :
    step^[12*max a b+39] (p^2) ≤ 2 := by
  by_contra! h
  have h4 := earlier_active h (j:=4) (by omega)
  have h6 := earlier_active h (j:=6) (by omega)
  change 2 < step^[3] (step (p^2)) at h4
  change 2 < step^[3] (step (step (step (p^2)))) at h6
  rw [e1] at h4
  rw [e1,e2,e3] at h6
  obtain ⟨i,ai⟩ := forced (hq.odd_of_ne_two hqo) e2 h4
  obtain ⟨j,bj⟩ := forced (hs.odd_of_ne_two hso) e4 h6
  subst a; subst b
  have link : Linked i j (p^2) :=
    ⟨p,q,r,s,t,rfl,hp,hq,hr,hs,hpo,hqo,hro,hso,ht,e1,e2,e3,e4⟩
  exact (not_le_of_gt h) (odd_lifetime_bound i j _ _ (le_max_left ..) (le_max_right ..) link)

#print axioms lifetime_bound
end A362684Lifetimes.InitialReturns
