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

/-!
## Waiting to go down while the car passes upward

The following separate model assumes an interior observer (`N > 0`,
`M > 0`). The car starts just after departing the bottom, travels upward,
passes the observer without stopping, turns at the top, and returns down.
Each edge takes `t` ticks; every eligible intermediate stop costs at most
`d` ticks. Waiting ends at the downward arrival, before any final dwell.
The lists below contain floor numbers measured above the bottom.
-/

/-- Upward crossings below the observer: `1, ..., N-1`. -/
def downAscentBelow (N : Nat) : List Nat :=
  (List.range (N - 1)).map (fun i => i + 1)

/-- Upward stops above the observer, including the top: `N+1, ..., N+M`. -/
def downAscentAbove (N M : Nat) : List Nat :=
  (List.range M).map (fun i => N + 1 + i)

/-- Downward stops before arrival: `N+M-1, ..., N+1`. -/
def downDescentAbove (N M : Nat) : List Nat :=
  (List.range (M - 1)).reverse.map (fun i => N + 1 + i)

/-- Ordered floor crossings from bottom departure to downward arrival.
    The two `[N]` entries are the upward pass and the final service arrival. -/
def downBottomCrossings (N M : Nat) : List Nat :=
  downAscentBelow N ++ [N] ++ downAscentAbove N M ++
    downDescentAbove N M ++ [N]

/-- Ordered stops contributing dwell before final boarding. -/
def downBottomStops (N M : Nat) : List Nat :=
  downAscentBelow N ++ downAscentAbove N M ++ downDescentAbove N M

/-- After just missing a downward departure, first descend through
    `N-1, ..., 0`, then follow the bottom-start route. -/
def downGlobalCrossings (N M : Nat) : List Nat :=
  (List.range N).reverse ++ downBottomCrossings N M

def downGlobalStops (N M : Nat) : List Nat :=
  (List.range N).reverse ++ downBottomStops N M

def bottomDownBound (N M t d : Nat) : Nat :=
  (N + 2 * M) * t + (N + 2 * M - 2) * d

def globalDownBound (N M t d : Nat) : Nat :=
  2 * (N + M) * t + (2 * (N + M) - 2) * d

/-- Every listed dwell stop is inside the building and skips the observer. -/
theorem down_bottom_stop_spec (N M floor : Nat)
    (mem : floor ∈ downBottomStops N M) : floor ≠ N ∧ floor ≤ N + M := by
  simp only [downBottomStops, downAscentBelow, downAscentAbove,
    downDescentAbove, List.mem_append, List.mem_map, List.mem_reverse,
    List.mem_range] at mem
  rcases mem with (h | h) | h <;>
    rcases h with ⟨i, hi, heq⟩ <;>
    constructor <;> omega

/-- The stop list is exactly the crossing list with the two observer
    entries filtered out, preserving order and all other multiplicities. -/
theorem down_bottom_stops_filter (N M : Nat) :
    (downBottomCrossings N M).filter (fun floor => floor != N) =
      downBottomStops N M := by
  have keepBelow : (downAscentBelow N).filter (fun floor => floor != N) =
      downAscentBelow N := by
    apply List.filter_eq_self.mpr
    intro floor hf
    have hne := (down_bottom_stop_spec N M floor
      (by simp [downBottomStops, hf])).1
    simpa using hne
  have keepAbove : (downAscentAbove N M).filter (fun floor => floor != N) =
      downAscentAbove N M := by
    apply List.filter_eq_self.mpr
    intro floor hf
    have hne := (down_bottom_stop_spec N M floor
      (by simp [downBottomStops, hf])).1
    simpa using hne
  have keepDescent : (downDescentAbove N M).filter (fun floor => floor != N) =
      downDescentAbove N M := by
    apply List.filter_eq_self.mpr
    intro floor hf
    have hne := (down_bottom_stop_spec N M floor
      (by simp [downBottomStops, hf])).1
    simpa using hne
  simp only [downBottomCrossings, List.filter_append]
  simp [keepBelow, keepAbove, keepDescent, downBottomStops]

theorem down_global_stops_filter (N M : Nat) :
    (downGlobalCrossings N M).filter (fun floor => floor != N) =
      downGlobalStops N M := by
  have keep : ((List.range N).reverse).filter (fun floor => floor != N) =
      (List.range N).reverse := by
    apply List.filter_eq_self.mpr
    intro floor hf
    have hlt : floor < N := by simpa using hf
    have hne : floor ≠ N := by omega
    simpa using hne
  simp [downGlobalCrossings, downGlobalStops, List.filter_append, keep,
    down_bottom_stops_filter]

/-- Explicit list lengths certify the required edge and stop counts. -/
theorem down_bottom_counts (N M : Nat) (hN : 0 < N) (hM : 0 < M) :
    (downBottomCrossings N M).length = N + 2 * M ∧
      (downBottomStops N M).length = N + 2 * M - 2 := by
  simp only [downBottomCrossings, downBottomStops, downAscentBelow,
    downAscentAbove, downDescentAbove, List.length_append, List.length_map,
    List.length_range, List.length_reverse, List.length_cons, List.length_nil]
  constructor <;> omega

theorem down_global_counts (N M : Nat) (hN : 0 < N) (hM : 0 < M) :
    (downGlobalCrossings N M).length = 2 * (N + M) ∧
      (downGlobalStops N M).length = 2 * (N + M) - 2 := by
  have hc := down_bottom_counts N M hN hM
  simp only [downGlobalCrossings, downGlobalStops, List.length_append,
    List.length_reverse, List.length_range]
  constructor <;> omega

/-- Any admissible dwell list is bounded by the counted worst-case total. -/
theorem down_bottom_wait_bound (N M t d : Nat) (dwells : List Nat)
    (hN : 0 < N) (hM : 0 < M)
    (count : dwells.length = (downBottomStops N M).length)
    (bounded : ∀ x ∈ dwells, x ≤ d) :
    (downBottomCrossings N M).length * t + dwells.sum ≤
      bottomDownBound N M t d := by
  have hc := down_bottom_counts N M hN hM
  have hd := bounded_route_sum dwells d bounded
  rw [count, hc.2] at hd
  rw [hc.1]
  exact Nat.add_le_add_left hd _

theorem down_global_wait_bound (N M t d : Nat) (dwells : List Nat)
    (hN : 0 < N) (hM : 0 < M)
    (count : dwells.length = (downGlobalStops N M).length)
    (bounded : ∀ x ∈ dwells, x ≤ d) :
    (downGlobalCrossings N M).length * t + dwells.sum ≤
      globalDownBound N M t d := by
  have hc := down_global_counts N M hN hM
  have hd := bounded_route_sum dwells d bounded
  rw [count, hc.2] at hd
  rw [hc.1]
  exact Nat.add_le_add_left hd _

/-- A call arriving after some elapsed part of the no-boarding interval
    has no greater residual than the complete missed-departure route. -/
theorem down_global_phase_wait_bound (N M t d age : Nat) (dwells : List Nat)
    (hN : 0 < N) (hM : 0 < M)
    (count : dwells.length = (downGlobalStops N M).length)
    (bounded : ∀ x ∈ dwells, x ≤ d) :
    residual ((downGlobalCrossings N M).length * t + dwells.sum) age ≤
      globalDownBound N M t d := by
  exact Nat.le_trans (residual_le_duration _ _)
    (down_global_wait_bound N M t d dwells hN hM count bounded)

/-- Taking every counted dwell at its maximum attains the bottom bound. -/
theorem down_bottom_wait_sharp (N M t d : Nat) (hN : 0 < N) (hM : 0 < M) :
    (downBottomCrossings N M).length * t +
      (List.replicate (downBottomStops N M).length d).sum =
        bottomDownBound N M t d := by
  have hc := down_bottom_counts N M hN hM
  simp only [List.sum_replicate_nat, hc.1, hc.2, bottomDownBound]

theorem down_global_wait_sharp (N M t d : Nat) (hN : 0 < N) (hM : 0 < M) :
    (downGlobalCrossings N M).length * t +
      (List.replicate (downGlobalStops N M).length d).sum =
        globalDownBound N M t d := by
  have hc := down_global_counts N M hN hM
  simp only [List.sum_replicate_nat, hc.1, hc.2, globalDownBound]

/-- An initial remaining bottom dwell adds its actual duration `r`. -/
theorem down_bottom_remaining_dwell (N M t d r : Nat) (dwells : List Nat)
    (hN : 0 < N) (hM : 0 < M)
    (count : dwells.length = (downBottomStops N M).length)
    (bounded : ∀ x ∈ dwells, x ≤ d) (hr : r ≤ d) :
    r + ((downBottomCrossings N M).length * t + dwells.sum) ≤
      bottomDownBound N M t d + r ∧
    r + ((downBottomCrossings N M).length * t + dwells.sum) ≤
      bottomDownBound N M t d + d := by
  have hw := down_bottom_wait_bound N M t d dwells hN hM count bounded
  constructor <;> omega

/-- The missed-downward-departure route prepends exactly `N` travel and
    `N` dwell terms to the bottom-departure route. -/
theorem down_global_eq_bottom_plus (N M t d : Nat) (hN : 0 < N) (hM : 0 < M) :
    globalDownBound N M t d = bottomDownBound N M t d + N * (t + d) := by
  have he : 2 * (N + M) = (N + 2 * M) + N := by omega
  have hs : 2 * (N + M) - 2 = (N + 2 * M - 2) + N := by omega
  have het : 2 * (N + M) * t = (N + 2 * M) * t + N * t := by
    rw [he, Nat.add_mul]
  have hsd : (2 * (N + M) - 2) * d = (N + 2 * M - 2) * d + N * d := by
    rw [hs, Nat.add_mul]
  unfold globalDownBound bottomDownBound
  rw [het, hsd, Nat.mul_add]
  omega

theorem down_global_minus_bottom_departure (N M t d : Nat)
    (hN : 0 < N) (hM : 0 < M) :
    globalDownBound N M t d - bottomDownBound N M t d = N * (t + d) := by
  rw [down_global_eq_bottom_plus N M t d hN hM]
  omega

theorem down_global_minus_bottom_open (N M t d : Nat)
    (hN : 0 < N) (hM : 0 < M) :
    globalDownBound N M t d - (bottomDownBound N M t d + d) =
      N * t + (N - 1) * d := by
  have hn : N - 1 + 1 = N := by omega
  have hnd : (N - 1) * d + d = N * d := by
    calc
      (N - 1) * d + d = (N - 1 + 1) * d := by simp [Nat.add_mul]
      _ = N * d := by rw [hn]
  rw [down_global_eq_bottom_plus N M t d hN hM, Nat.mul_add]
  omega

/-- Relative to the stop-every-floor door-window bound, skipping the
    observer on the upward pass saves exactly one additional dwell. -/
theorem down_skipped_pass_saves_one_dwell (N M t d : Nat)
    (hN : 0 < N) (hM : 0 < M) :
    globalDownBound N M t d + d = cycle N M (t + d) - d := by
  have hl : 2 * (N + M) - 2 + 2 = 2 * (N + M) := by omega
  have hd : (2 * (N + M) - 2) * d + 2 * d = 2 * (N + M) * d := by
    calc
      (2 * (N + M) - 2) * d + 2 * d =
          (2 * (N + M) - 2 + 2) * d := by rw [Nat.add_mul]
      _ = 2 * (N + M) * d := by rw [hl]
  rw [cycle_formula]
  unfold globalDownBound
  rw [Nat.mul_add (2 * (N + M)) t d]
  omega

theorem example_downward_pass_route :
    downBottomCrossings 2 3 = [1, 2, 3, 4, 5, 4, 3, 2] ∧
      downBottomStops 2 3 = [1, 3, 4, 5, 4, 3] ∧
      bottomDownBound 2 3 3 5 = 54 ∧ globalDownBound 2 3 3 5 = 70 := by
  decide

theorem example_downward_smallest_interior :
    downBottomCrossings 1 1 = [1, 2, 1] ∧
      downBottomStops 1 1 = [2] ∧
      bottomDownBound 1 1 3 5 = 14 ∧ globalDownBound 1 1 3 5 = 22 := by
  decide

/-!
## Passing time, all-in stop time, and holding allowances

Here `p` is the ledger cost of one floor crossing, `d` is an EXTRA stop
penalty, and `s = p + d` is the all-in cost of a crossing with a stop.
This `d` need not equal the usable door-open window in the earlier model:
it may include acceleration, braking, and door-cycle costs. Any start or
final-arrival costs not already allocated to calibrated `p` and `s` must
be covered by a separate nonnegative boundary allowance `b`. Additional
holding is covered by a total allowance `H`. These theorems verify the
nonnegative integer ledger, not the physical calibration of those costs.
-/

/-- `m` counts all crossings and `k` counts crossings with a stop.
    Physical use requires `k ≤ m`; passing-only crossings cost `p`, and
    stopped crossings cost the all-in amount `s`. -/
def routeCostAllIn (m k p s : Nat) : Nat := (m - k) * p + k * s

/-- The extra-stop and all-in-stop ledgers agree, without charging the
    passing cost twice on stopped crossings. -/
theorem pass_stop_decomposition (m k p d : Nat) (hk : k ≤ m) :
    m * p + k * d = routeCostAllIn m k p (p + d) := by
  have hparts : (m - k) * p + k * p = m * p := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hk]
  unfold routeCostAllIn
  rw [Nat.mul_add]
  omega

theorem stop_time_at_least_pass (p d : Nat) : p ≤ p + d := by omega

/-- Conversely, an all-in stop budget at least the passing budget has a
    nonnegative extra-stop representation. -/
theorem stop_time_extra_exists (p s : Nat) (hps : p ≤ s) :
    ∃ d : Nat, s = p + d := by
  exact ⟨s - p, by omega⟩

/-- If stopping is no cheaper than passing, allowing more stops cannot
    decrease the worst-case ledger cost at a fixed crossing count. -/
theorem all_in_stop_count_mono (m k K p s : Nat)
    (hkK : k ≤ K) (hKm : K ≤ m) (hps : p ≤ s) :
    routeCostAllIn m k p s ≤ routeCostAllIn m K p s := by
  obtain ⟨d, hd⟩ := stop_time_extra_exists p s hps
  rw [hd, ← pass_stop_decomposition m k p d (Nat.le_trans hkK hKm),
    ← pass_stop_decomposition m K p d hKm]
  exact Nat.add_le_add_left (Nat.mul_le_mul_right d hkK) _

/-- Bounds on each travel and extra-stop item imply the all-in route
    budget. The bound on the total is derived from the two finite lists. -/
theorem pass_stop_budget_bound (travel extra : List Nat) (p d s : Nat)
    (hk : extra.length ≤ travel.length) (hs : s = p + d)
    (travelBound : ∀ x ∈ travel, x ≤ p)
    (extraBound : ∀ x ∈ extra, x ≤ d) :
    travel.sum + extra.sum ≤ routeCostAllIn travel.length extra.length p s := by
  rw [hs, ← pass_stop_decomposition travel.length extra.length p d hk]
  exact Nat.add_le_add (bounded_route_sum travel p travelBound)
    (bounded_route_sum extra d extraBound)

theorem down_bottom_all_in (N M p d s : Nat)
    (hN : 0 < N) (hM : 0 < M) (hs : s = p + d) :
    bottomDownBound N M p d = 2 * p + (N + 2 * M - 2) * s := by
  have hmissing : N + 2 * M - (N + 2 * M - 2) = 2 := by omega
  unfold bottomDownBound
  rw [pass_stop_decomposition (N + 2 * M) (N + 2 * M - 2) p d (by omega)]
  simp only [routeCostAllIn, hmissing, hs]

theorem down_global_all_in (N M p d s : Nat)
    (hN : 0 < N) (hM : 0 < M) (hs : s = p + d) :
    globalDownBound N M p d = 2 * p + (2 * (N + M) - 2) * s := by
  have hmissing : 2 * (N + M) - (2 * (N + M) - 2) = 2 := by omega
  unfold globalDownBound
  rw [pass_stop_decomposition (2 * (N + M)) (2 * (N + M) - 2) p d (by omega)]
  simp only [routeCostAllIn, hmissing, hs]

/-- The complete-stop ledger has `2*L` crossings and `2*L-1` counted
    stops. Reusing the earlier roundTrip notation here is an algebraic
    identity, not an identification of `d` with an open-door window. -/
theorem full_stop_all_in (L p d s : Nat) (hL : 0 < L) (hs : s = p + d) :
    roundTrip L (p + d) - d = p + (2 * L - 1) * s := by
  rw [door_window_correction L p d hL,
    pass_stop_decomposition (2 * L) (2 * L - 1) p d (by omega)]
  have hmissing : 2 * L - (2 * L - 1) = 1 := by omega
  simp only [routeCostAllIn, hmissing, Nat.one_mul, hs]

/-- Total floor count `F` is the number of levels, so `F = N+M+1`.
    The interior-observer assumptions imply `F ≥ 3`. -/
theorem down_global_total_floors (N M F p d s : Nat)
    (hN : 0 < N) (hM : 0 < M) (hF : F = N + M + 1) (hs : s = p + d) :
    globalDownBound N M p d = 2 * p + (2 * F - 4) * s := by
  rw [down_global_all_in N M p d s hN hM hs]
  have hcount : 2 * (N + M) - 2 = 2 * F - 4 := by omega
  rw [hcount]

/-- The complete-stop total-floor formula also applies to the smallest
    building with two floors. -/
theorem full_stop_total_floors (F p d s : Nat) (hF : 2 ≤ F) (hs : s = p + d) :
    roundTrip (F - 1) (p + d) - d = p + (2 * F - 3) * s := by
  rw [full_stop_all_in (F - 1) p d s (by omega) hs]
  have hcount : 2 * (F - 1) - 1 = 2 * F - 3 := by omega
  rw [hcount]

/-- A calibrated base route budget, boundary allowance `b`, and total
    holding allowance `H` give the stated complete finite bound. -/
theorem wait_with_boundary_and_hold_budget
    (actual base boundary b hold H : Nat)
    (hbase : actual ≤ base) (hb : boundary ≤ b) (hhold : hold ≤ H) :
    actual + boundary + hold ≤ base + b + H := by
  exact Nat.add_le_add (Nat.add_le_add hbase hb) hhold

/-- A finite list of extra holds, with each hold at most `perHold`, has
    total holding budget `holds.length * perHold`. Both the number and
    the duration bound are visible in the conclusion. -/
theorem wait_with_finite_holds (actual base boundary b perHold : Nat)
    (holds : List Nat) (hbase : actual ≤ base) (hb : boundary ≤ b)
    (bounded : ∀ x ∈ holds, x ≤ perHold) :
    actual + boundary + holds.sum ≤ base + b + holds.length * perHold := by
  exact wait_with_boundary_and_hold_budget actual base boundary b holds.sum
    (holds.length * perHold) hbase hb (bounded_route_sum holds perHold bounded)

/-- Every proposed bound is defeated by a still-finite hold of `B+1`.
    This does not represent an actually infinite hold as a natural number. -/
theorem arbitrary_finite_hold_exceeds (base B : Nat) : B < base + (B + 1) := by
  omega

theorem no_uniform_bound_for_holds (base : Nat) :
    ¬ ∃ B : Nat, ∀ hold : Nat, base + hold ≤ B := by
  intro bounded
  obtain ⟨B, hB⟩ := bounded
  have hfinite := hB (B + 1)
  have hexceeds := arbitrary_finite_hold_exceeds base B
  omega

theorem example_pass_and_stop_times :
    (2 : Nat) + 8 = 10 ∧
      roundTrip 5 (2 + 8) - 8 = 92 ∧
      globalDownBound 2 3 2 8 = 84 ∧
      bottomDownBound 2 3 2 8 = 64 ∧
      (2 : Nat) + (2 * 6 - 3) * 10 = 92 ∧
      (2 : Nat) * 2 + (2 * 6 - 4) * 10 = 84 := by
  decide

theorem example_endpoint_two_floors :
    roundTrip (2 - 1) (2 + 8) - 8 = 12 ∧
      (2 : Nat) + (2 * 2 - 3) * 10 = 12 := by
  decide

/-- A positive bound on each individual hold does not give a uniform
    total bound when the number of holds is unbounded. In integer ticks,
    `B+1` holds each of duration `eta > 0` already exceed `B`. -/
theorem positive_fixed_hold_count_exceeds (eta B : Nat) (heta : 0 < eta) :
    B < (List.replicate (B + 1) eta).sum := by
  rw [List.sum_replicate_nat]
  have hunit : 1 ≤ eta := by omega
  have hmul := Nat.mul_le_mul_left (B + 1) hunit
  simp only [Nat.mul_one] at hmul
  omega

/-- For a fixed total number of floors, the largest interior-observer
    bottom-start budget occurs one floor above the bottom. -/
theorem bottom_start_total_floors_max (N M F p d s : Nat)
    (hN : 0 < N) (hM : 0 < M) (hF : F = N + M + 1) (hs : s = p + d) :
    bottomDownBound N M p d ≤ 2 * p + (2 * F - 5) * s := by
  rw [down_bottom_all_in N M p d s hN hM hs]
  have hcount : N + 2 * M - 2 ≤ 2 * F - 5 := by omega
  exact Nat.add_le_add_left (Nat.mul_le_mul_right s hcount) _

theorem bottom_start_total_floors_max_sharp (F p d s : Nat)
    (hF : 3 ≤ F) (hs : s = p + d) :
    bottomDownBound 1 (F - 2) p d = 2 * p + (2 * F - 5) * s := by
  rw [down_bottom_all_in 1 (F - 2) p d s (by omega) (by omega) hs]
  have hcount : 1 + 2 * (F - 2) - 2 = 2 * F - 5 := by omega
  rw [hcount]

/-- Illustrative ledger profile, not empirical maxima: passing `3`,
    extra stop `10`, all-in stop `13`, and boundary allowance `7`. -/
theorem example_illustrative_boundary_profile :
    (3 : Nat) + 10 = 13 ∧
      roundTrip 5 (3 + 10) - 10 + 7 = 127 ∧
      globalDownBound 2 3 3 10 + 7 = 117 ∧
      bottomDownBound 2 3 3 10 + 7 = 91 ∧
      roundTrip (2 - 1) (3 + 10) - 10 + 7 = 23 := by
  decide

end Elevator
