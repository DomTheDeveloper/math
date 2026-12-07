import Std

/-!
# Time Series of Elevators: a finite event/tick model

Author: Dom the Developer

`N` floors lie below the observer and `M` above. Each adjacent-floor slot
has duration `h` ticks, including any dwell allocated to that slot. Boarding
opportunities are instantaneous events. An actual open-door interval is a
different model, discussed in the paper and not silently assumed here.

We formalize triangular opening-state heights, route costs, interval
residuals, the largest of the two return
gaps, a cycle bound, optimal placement arithmetic, queue batch counts,
and the natural-number arithmetic of subtracting a door-open window.
These results do not formalize stochastic arrivals, integration, relativity,
or a physical elevator controller. No Mathlib dependency is required.
-/

namespace Elevator

/-- Height above the bottom floor at the `k`th opening-state slot of a
    triangular sweep. Physical interpretation restricts `k` to `0 .. 2*L`.
    This is a schedule abstraction, not a verified physical controller. -/
def height (L k : Nat) : Nat :=
  if k ≤ L then k else 2 * L - k

/-- Heights are naturally nonnegative and do not exceed the span. -/
theorem height_le_span (L k : Nat) (hk : k ≤ 2 * L) :
    height L k ≤ L := by
  unfold height
  split <;> omega

/-- Every level is visited at exactly its ascending and descending phases,
    allowing the two terminal-phase coincidences. -/
theorem height_level_iff (L N k : Nat) (hN : N ≤ L) (hk : k ≤ 2 * L) :
    height L k = N ↔ k = N ∨ k = 2 * L - N := by
  unfold height
  split
  · constructor
    · intro hheight
      exact Or.inl hheight
    · intro hphase
      rcases hphase with hfirst | hsecond
      · exact hfirst
      · omega
  · constructor
    · intro hheight
      right
      omega
    · intro hphase
      rcases hphase with hfirst | hsecond <;> omega

/-- With the observer `N` floors above the bottom and `M` below the top,
    the only opening phases in the closed cycle are `N` and `N + 2*M`. -/
theorem observer_opening_phases (N M k : Nat) (hk : k ≤ 2 * (N + M)) :
    height (N + M) k = N ↔ k = N ∨ k = N + 2 * M := by
  have phases := height_level_iff (N + M) N k (by omega) hk
  have hphase : 2 * (N + M) - N = N + 2 * M := by omega
  simpa [hphase] using phases

theorem observer_opening_heights (N M : Nat) :
    height (N + M) N = N ∧ height (N + M) (N + 2 * M) = N := by
  constructor <;> unfold height <;> split <;> omega

/-- Consecutive opening states differ by exactly one floor until the
    closing endpoint of the cycle. -/
theorem adjacent_height (L k : Nat) (hk : k < 2 * L) :
    height L (k + 1) = height L k + 1 ∨
      height L k = height L (k + 1) + 1 := by
  unfold height
  split <;> split <;> omega

/-- At the top, both observer phases collapse to one slot. At the bottom,
    the second phase is the closing-cycle duplicate of the initial slot. -/
theorem endpoint_phase_coincidences (N M : Nat) :
    ((N + 2 * M = N) ↔ M = 0) ∧
      ((N + 2 * M = 2 * (N + M)) ↔ N = 0) := by
  constructor <;> constructor <;> intro heq <;> omega

/-- A round trip across `d` adjacent-floor edges. -/
def roundTrip (d h : Nat) : Nat := 2 * d * h

/-- Scaling the two classified opening phases by the slot duration yields
    the upper gap and, across the cycle boundary, the lower gap. -/
theorem observer_phase_gaps (N M h : Nat) :
    (N + 2 * M) * h - N * h = roundTrip M h ∧
      (2 * (N + M) * h - (N + 2 * M) * h) + N * h = roundTrip N h := by
  simp only [roundTrip, Nat.add_mul, Nat.mul_add, Nat.mul_assoc]
  constructor <;> omega

/-- One upward and one downward sweep, starting at the observer. -/
def cycle (N M h : Nat) : Nat := roundTrip M h + roundTrip N h

/-- Longest return gap if either service direction is acceptable. -/
def worstAny (N M h : Nat) : Nat := roundTrip (max N M) h

/-- Time left in an interval after `age` ticks have elapsed. -/
def residual (duration age : Nat) : Nat := duration - age

/-- An explicit list of the `d` outward and `d` return slot durations. -/
def outAndBack (d h : Nat) : List Nat :=
  List.replicate d h ++ List.replicate d h

theorem sum_append_nat (xs ys : List Nat) :
    (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, Nat.add_assoc]

theorem bounded_route_sum (costs : List Nat) (h : Nat)
    (bounded : ∀ x ∈ costs, x ≤ h) : costs.sum ≤ costs.length * h := by
  induction costs with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ h := bounded x (by simp)
    have hs : xs.sum ≤ xs.length * h :=
      ih (by
        intro y hy
        exact bounded y (by simp [hy]))
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem outAndBack_length (d h : Nat) :
    (outAndBack d h).length = 2 * d := by
  simp [outAndBack]
  omega

theorem outAndBack_cost (d h : Nat) :
    (outAndBack d h).sum = roundTrip d h := by
  simp only [outAndBack, sum_append_nat, List.sum_replicate_nat, roundTrip]
  rw [show 2 * d = d + d by omega, Nat.add_mul]

/-- The route bound follows from a bound on every slot, not from assuming
    the desired bound on the total duration. -/
theorem bounded_round_trip (costs : List Nat) (d h : Nat)
    (length_eq : costs.length = 2 * d)
    (bounded : ∀ x ∈ costs, x ≤ h) : costs.sum ≤ roundTrip d h := by
  have hs := bounded_route_sum costs h bounded
  simpa [length_eq, roundTrip] using hs

theorem cycle_formula (N M h : Nat) :
    cycle N M h = 2 * (N + M) * h := by
  simp [cycle, roundTrip, Nat.mul_add, Nat.add_mul]
  omega

theorem roundTrip_mono {a b : Nat} (h : Nat) (hab : a ≤ b) :
    roundTrip a h ≤ roundTrip b h := by
  exact Nat.mul_le_mul_right h (Nat.mul_le_mul_left 2 hab)

theorem longest_gap (N M h : Nat) :
    max (roundTrip N h) (roundTrip M h) = worstAny N M h := by
  by_cases hNM : N ≤ M
  · have hgap := roundTrip_mono h hNM
    simp [worstAny, Nat.max_eq_right hNM, Nat.max_eq_right hgap]
  · have hMN : M ≤ N := by omega
    have hgap := roundTrip_mono h hMN
    simp [worstAny, Nat.max_eq_left hMN, Nat.max_eq_left hgap]

theorem lower_gap_le_worst (N M h : Nat) :
    roundTrip N h ≤ worstAny N M h := by
  exact roundTrip_mono h (Nat.le_max_left N M)

theorem upper_gap_le_worst (N M h : Nat) :
    roundTrip M h ≤ worstAny N M h := by
  exact roundTrip_mono h (Nat.le_max_right N M)

theorem residual_le_duration (duration age : Nat) :
    residual duration age ≤ duration := by
  exact Nat.sub_le duration age

theorem residual_plus_age (duration age : Nat) (valid : age ≤ duration) :
    residual duration age + age = duration := by
  exact Nat.sub_add_cancel valid

/-- Cancelling the observer's open-door window removes exactly one dwell.
    `d > 0` is required: the zero-gap endpoint placeholder is not a visit. -/
theorem door_window_correction (d tau delta : Nat) (hd : 0 < d) :
    roundTrip d (tau + delta) - delta =
      2 * d * tau + (2 * d - 1) * delta := by
  have hcount : 2 * d - 1 + 1 = 2 * d := by omega
  have hslots : (2 * d - 1) * delta + delta = 2 * d * delta := by
    calc
      (2 * d - 1) * delta + delta = (2 * d - 1 + 1) * delta := by
        simp [Nat.add_mul]
      _ = 2 * d * delta := by rw [hcount]
  unfold roundTrip
  rw [Nat.mul_add]
  omega

/-- Once the door-open interval has elapsed, the residual is at most the
    service gap minus that interval. This is natural-number arithmetic. -/
theorem after_door_window_bound (duration delta age : Nat)
    (closed : delta ≤ age) : residual duration age ≤ duration - delta := by
  unfold residual
  omega

/-- Under the discrete just-closed convention, arrival at the close time
    has precisely the remaining gap. No continuous supremum is claimed. -/
theorem after_door_window_sharp (duration delta : Nat) :
    residual duration delta = duration - delta := by
  rfl

theorem round_trip_after_door_bound (d tau delta age : Nat)
    (hd : 0 < d) (closed : delta ≤ age) :
    residual (roundTrip d (tau + delta)) age ≤
      2 * d * tau + (2 * d - 1) * delta := by
  rw [← door_window_correction d tau delta hd]
  exact after_door_window_bound _ _ _ closed

inductive Side where
  | below
  | above
  deriving DecidableEq

def gapFor (N M h : Nat) : Side → Nat
  | .below => roundTrip N h
  | .above => roundTrip M h

def waitWithinGap (N M h : Nat) (side : Side) (age : Nat) : Nat :=
  residual (gapFor N M h side) age

theorem any_direction_wait_bound (N M h age : Nat) (side : Side) :
    waitWithinGap N M h side age ≤ 2 * max N M * h := by
  have hr := residual_le_duration (gapFor N M h side) age
  cases side with
  | below =>
    exact Nat.le_trans hr (lower_gap_le_worst N M h)
  | above =>
    exact Nat.le_trans hr (upper_gap_le_worst N M h)

theorem directional_wait_bound (N M h age : Nat) :
    residual (cycle N M h) age ≤ 2 * (N + M) * h := by
  rw [← cycle_formula]
  exact residual_le_duration _ _

/-- In the discrete just-missed-event convention the largest return gap
    is attained by choosing the longer side and age zero. The continuous
    paper treats the corresponding value as a supremum. -/
theorem any_direction_bound_sharp (N M h : Nat) :
    ∃ side : Side, waitWithinGap N M h side 0 = worstAny N M h := by
  by_cases hNM : N ≤ M
  · refine ⟨.above, ?_⟩
    simp [waitWithinGap, residual, gapFor, worstAny, Nat.max_eq_right hNM]
  · refine ⟨.below, ?_⟩
    have hMN : M ≤ N := by omega
    simp [waitWithinGap, residual, gapFor, worstAny, Nat.max_eq_left hMN]

theorem directional_bound_sharp (N M h : Nat) :
    residual (cycle N M h) 0 = 2 * (N + M) * h := by
  simp [residual, cycle_formula]

/-- A slotwise bound yields a bound for an entire two-part cycle. -/
theorem bounded_cycle (upper lower : List Nat) (N M h : Nat)
    (hu : upper.length = 2 * M) (hl : lower.length = 2 * N)
    (bu : ∀ x ∈ upper, x ≤ h) (bl : ∀ x ∈ lower, x ≤ h) :
    (upper ++ lower).sum ≤ 2 * (N + M) * h := by
  have hup := bounded_round_trip upper M h hu bu
  have hlo := bounded_round_trip lower N h hl bl
  rw [sum_append_nat, ← cycle_formula]
  exact Nat.add_le_add hup hlo

/-- The best location cannot beat half of the building's span in gap units. -/
theorem placement_lower_bound (N M h : Nat) :
    (N + M) * h ≤ worstAny N M h := by
  have hn := Nat.le_max_left N M
  have hm := Nat.le_max_right N M
  have hsum : N + M ≤ 2 * max N M := by omega
  exact Nat.mul_le_mul_right h hsum

theorem balanced_placement (N h : Nat) :
    worstAny N N h = 2 * N * h := by
  simp [worstAny, roundTrip]

theorem optimal_split (L : Nat) :
    max (L / 2) (L - L / 2) = (L + 1) / 2 := by
  omega

theorem split_is_minimax (N M : Nat) :
    (N + M + 1) / 2 ≤ max N M := by
  have hn := Nat.le_max_left N M
  have hm := Nat.le_max_right N M
  omega

/-- A caller with `ahead` people ahead needs this many service batches,
    if each visit serves at least `capacity` waiting people in FIFO order. -/
def requiredBatches (ahead capacity : Nat) : Nat := ahead / capacity + 1

theorem batches_cover_caller (ahead capacity : Nat) (hc : 0 < capacity) :
    ahead + 1 ≤ requiredBatches ahead capacity * capacity := by
  have hmod := Nat.mod_lt ahead hc
  have hdiv : ahead % capacity + (ahead / capacity) * capacity = ahead := by
    simpa [Nat.mul_comm] using Nat.mod_add_div ahead capacity
  simp only [requiredBatches, Nat.add_mul, Nat.one_mul]
  omega

theorem previous_batches_insufficient (ahead capacity : Nat) :
    (ahead / capacity) * capacity ≤ ahead := by
  exact Nat.div_mul_le_self ahead capacity

/-- Waiting through at most `b` bounded cycle intervals costs at most `b*C`. -/
theorem queue_elapsed_bound (intervals : List Nat) (ahead capacity C : Nat)
    (count_bound : intervals.length ≤ requiredBatches ahead capacity)
    (duration_bound : ∀ x ∈ intervals, x ≤ C) :
    intervals.sum ≤ requiredBatches ahead capacity * C := by
  exact Nat.le_trans (bounded_route_sum intervals C duration_bound)
    (Nat.mul_le_mul_right C count_bound)

/-- Even fixed floor counts cannot impose a time bound if an arbitrary
    initial service hold is permitted. -/
theorem no_uniform_bound_with_unbounded_hold (N M h B : Nat) :
    ∃ hold : Nat, B < hold + cycle N M h := by
  refine ⟨B + 1, ?_⟩
  omega

/- Basic, kernel-checked numeric examples. -/
theorem example_two_below_three_above :
    worstAny 2 3 (3 + 5) = 48 ∧ cycle 2 3 (3 + 5) = 80 := by decide

theorem example_near_bottom :
    worstAny 1 9 6 = 108 ∧ cycle 1 9 6 = 120 := by decide

theorem example_center :
    worstAny 5 5 6 = 60 ∧ cycle 5 5 6 = 120 := by decide

theorem example_queue : requiredBatches 7 3 = 3 := by decide

theorem example_door_windows :
    worstAny 2 3 (3 + 5) - 5 = 43 ∧
      cycle 2 3 (3 + 5) - 5 = 75 := by decide

end Elevator
