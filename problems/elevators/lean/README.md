# Elevator waiting-time proofs

**Author: Dom the Developer**

This is a standalone Lean **4.19.0** project. It imports only Lean's bundled
`Std` library and has no Mathlib or third-party package dependency.

## Reproduce

With Lean's `elan` toolchain manager installed, run these commands in this
directory. The checked-in `lean-toolchain` selects the compiler version.

```sh
lake build
lake env lean Audit.lean
```

`lake build` checks all 109 theorems in `Elevator.lean`. The second command
prints the logical axiom dependencies of every theorem. The observed output,
compiler version, and source SHA-256 are recorded in `verification.txt`.

## Model and scope

`N` and `M` count floors below and above the observer. A neighboring-floor
slot lasts `h` nonnegative integer ticks. A slot may include a bounded dwell
time allocated to its departure floor. A rational-duration model can use a
common tick unit. Physical examples assume `N + M > 0` and `h > 0`; the
algebraic statements also hold in the degenerate zero cases.

`height L k` is the height **above the bottom floor** at opening-state slot
`k`: it equals `k` on the ascent and `2*L-k` on the descent. Within the closed
cycle `0 <= k <= 2*L`, the observer level `N` is reached precisely at
`k=N` and `k=N+2*M`, where `L=N+M`. The formalization proves both the
classification and that adjacent opening states differ by one floor.
Scaling these phases by `h` derives the gaps `2*M*h` and `2*N*h`, including
the latter across the cycle boundary. At the top (`M=0`) the phases
coincide; at the bottom (`N=0`) the second phase is the closing-cycle
duplicate of the initial phase. This is an explicit triangular schedule
abstraction, not a proof about a physical elevator controller.

`outAndBack d h` explicitly lists `d` outward slots followed by `d` return
slots. Its elapsed time is proved to be `2*d*h`. The full sweep cycle is the
upper round trip followed by the lower round trip. `bounded_route_sum`
proves a duration bound from an upper bound on **each slot**, so the bound
on the total is derived rather than supplied as a hypothesis.

A wait is the residual duration of the service interval containing the
call. The sharp discrete examples use the **just-missed-event** convention:
at age zero the previous boarding gate has already been processed, so the
caller waits for the next event. For continuous arrivals strictly after an
instantaneous event, the analogous value is a supremum. The added
door-window lemmas verify the integer cancellation and residual inequality
when a caller arrives after the window closes; they do not formalize a
continuous boarding process. At a terminal floor, the zero-length side is an algebraic
placeholder, not a second distinct physical visit.

## Verified statements

| Theorem | Statement |
| --- | --- |
| `height_le_span` | Every opening-state height in the cycle lies between zero and `L`. |
| `height_level_iff` | The only phases at level `N <= L` are `N` and `2*L-N`. |
| `observer_opening_phases`, `observer_opening_heights` | With `L=N+M`, observer-level openings occur precisely at `N` and `N+2*M`. |
| `adjacent_height` | Consecutive opening states differ by exactly one floor. |
| `endpoint_phase_coincidences` | Captures the top-floor phase collapse and bottom-floor closing-cycle duplicate. |
| `observer_phase_gaps` | The classified phases yield elapsed gaps `2*M*h` and `2*N*h`. |
| `bounded_route_sum` | A list of `k` slot costs, each at most `h`, sums to at most `k*h`. |
| `outAndBack_length`, `outAndBack_cost` | The explicit round-trip list has `2*d` slots and cost `2*d*h`. |
| `bounded_round_trip`, `bounded_cycle` | Slotwise timing bounds imply round-trip and full-cycle bounds. |
| `cycle_formula` | The full directional cycle is `2*(N+M)*h`. |
| `longest_gap` | The larger return gap is `2*max(N,M)*h`. |
| `any_direction_wait_bound` | Either-direction residual wait is at most that larger gap. |
| `directional_wait_bound` | A same-direction residual wait is at most one full cycle. |
| `any_direction_bound_sharp`, `directional_bound_sharp` | These values are attained in the discrete just-missed-event convention. |
| `door_window_correction` | For `d > 0`, `2*d*(tau+delta)-delta = 2*d*tau+(2*d-1)*delta`. |
| `after_door_window_bound`, `round_trip_after_door_bound` | Once `age >= delta`, the residual wait is at most the gap minus the open-door window. |
| `after_door_window_sharp` | At `age = delta`, the residual equals that remaining gap under the discrete just-closed convention. |
| `placement_lower_bound`, `balanced_placement` | For fixed span, the midpoint attains the basic minimax bound when the span is even. |
| `optimal_split`, `split_is_minimax` | For an arbitrary integer span `L`, the optimal side length is `ceil(L/2)`. |
| `batches_cover_caller`, `previous_batches_insufficient` | With positive service capacity `c` and `A` people ahead, `floor(A/c)+1` batches cover the caller, while the preceding batch count does not. |
| `queue_elapsed_bound` | A bounded number of bounded service intervals yields the corresponding elapsed-time bound. |
| `no_uniform_bound_with_unbounded_hold` | An arbitrary initial service hold defeats any proposed bound based solely on floor counts. |
| `example_*` | The paper's `48/80`, `108/120`, `60/120` event-tick examples, the `43/75` door-window correction, and a `7`-ahead, `3`-per-visit batch count are checked by the kernel. |

The queue theorems prove the required **arithmetic and elapsed-time bound**.
FIFO ordering and at least `c` boarding places per visit are model
assumptions; this project does not implement or verify a queue controller.
Similarly, route lists and residual intervals specify the mathematical
sweep model rather than an implementation of a real elevator controller.

The paper's continuous integrals, uniform-phase distributions, stochastic
renewal formulas, continuous open-door distributions, multiple-car phasing, special and
general relativity, and perceived-time illustrations are **not formalized
here**. The accompanying paper gives their derivations and sources.

## Passing upward while the caller wants to go down

A separate route model handles an interior observer (`N > 0`, `M > 0`).
The car leaves the bottom, passes the observer on its upward trip without
stopping, turns at the top, and returns down. Floor numbers in this model
are heights above the bottom, so the observer is at level `N`.

`downBottomCrossings` explicitly lists every adjacent-floor arrival or
crossing, including the upward pass at `N` and the final downward arrival.
`downBottomStops` lists exactly the intervening dwell stops in their travel
order. The filter theorems prove that removing observer-floor entries from
the crossing lists produces exactly the stop lists, preserving order and
multiplicity. Waiting stops at the final arrival before its dwell begins.
The upward pass incurs no dwell at the observer.

For the bottom-departure route the certified counts are `N+2*M` crossings
and `N+2*M-2` stops. The missed-downward-departure route prepends crossings
and stops `N-1, ..., 0`; its counts are `2*(N+M)` and `2*(N+M)-2`.
The following formulas use per-edge travel time `t` and per-stop maximum
`d`. A dwell list with one duration per listed stop, each at most `d`, is
bounded by:

```text
B = (N + 2*M)*t + (N + 2*M - 2)*d
G = 2*(N + M)*t + (2*(N + M) - 2)*d
```

`B` starts **just after bottom departure**. If the car has `r <= d` ticks
of its initial bottom dwell left, its bound is `B+r`, at most `B+d`.
`G` starts **just after missing the downward departure at the observer**.
The residual bound applies when some part of this no-boarding interval
has already elapsed. Filling every counted dwell with `d` attains the
full-route bounds in the discrete event convention.

The comparison identities are verified exactly:

```text
G - B       = N*(t+d)
G - (B+d)   = N*t + (N-1)*d
G + d       = cycle N M (t+d) - d
```

Thus skipping the observer on the upward pass saves one additional dwell
relative to the previous stop-every-floor door-window model. For
`N=2, M=3, t=3, d=5`, the explicit crossing list is
`[1,2,3,4,5,4,3,2]`, the dwell list is `[1,3,4,5,4,3]`, and `B=54`,
`B+d=59`, `G=70`. The smallest interior case `N=M=1` is also checked:
crossings `[1,2,1]`, stops `[2]`, `B=14`, `G=22` for `t=3,d=5`.

New theorem groups are `down_bottom_stop_spec`,
`down_bottom_stops_filter`, `down_global_stops_filter`,
`down_bottom_counts`, `down_global_counts`, `down_bottom_wait_bound`,
`down_global_wait_bound`, `down_global_phase_wait_bound`,
`down_bottom_wait_sharp`, `down_global_wait_sharp`,
`down_bottom_remaining_dwell`, `down_global_eq_bottom_plus`,
`down_global_minus_bottom_departure`, `down_global_minus_bottom_open`,
`down_skipped_pass_saves_one_dwell`, and two `example_downward_*` checks.
The terminal cases `N=0` or `M=0` are excluded from this interior route
model rather than being forced through its formulas.

## Passing time, all-in stop time, and holding

The cost-ledger extension separates these quantities:

| Symbol | Meaning |
| --- | --- |
| `p` | Calibrated budget for one floor crossing without an extra stop penalty. |
| `d` | Nonnegative **extra** stop penalty. |
| `s = p+d` | All-in budget for a crossing with a stop. |
| `b` | Allowance for unallocated initial/final boundary costs. |
| `H` | Total additional holding allowance along the route. |

This `d` is not automatically the usable open-door duration from the earlier
window model. It may include braking, acceleration, and door-cycle costs.
Start acceleration and final door opening must either already be allocated
into calibrated `p` and `s` or be covered by `b`. The proofs verify a
nonnegative integer cost ledger; they do not calibrate physical equipment.
The symbol `roundTrip` is reused in the full-stop algebra, without asserting
that this extra stop penalty is a physical open-door window.

For `m` total crossings and `k <= m` counted stops, the proved identity is

```text
m*p + k*d = (m-k)*p + k*s, where s=p+d.
```

`routeCostAllIn m k p s` is the expression on the right. Passing time is
charged once on a stopped crossing, not once in `m*p` and a second time as
part of `k*s`. A finite-list theorem derives the bound from individual
travel costs at most `p` and individual extra-stop costs at most `d`.
With `s >= p`, increasing the permitted stop count cannot reduce the bound.

The downward-pass route formulas become

```text
Bottom departure: B = 2*p + (N+2*M-2)*s
Missed DOWN departure, skip upward pass: G = 2*p + (2*(N+M)-2)*s
Complete-stop ledger: Gfull = p + (2*L-1)*s, where L=N+M.
```

Since the total number of floors is `F=L+1`, the certified total-floor
formulas are

```text
Skip the observer on the upward pass: 2*p + (2*F-4)*s  (interior, F >= 3)
Complete-stop model:                 p + (2*F-3)*s    (F >= 2).
```

The proof retains the interior assumptions `N>0` and `M>0` for the skipped
upward-pass route. The complete-stop formula includes the two-floor case.
With `p=2`, `d=8`, `s=10`, six total floors give `Gfull=92`, `G=84`;
the bottom-departure example `N=2,M=3` gives `B=64`. Two floors give
`Gfull=p+s=12`. These are kernel-checked integer examples before any
additional `b` or `H` allowance is added.

If the base ledger is at most `W`, actual boundary overhead is at most
`b`, and actual extra holding is at most `H`, then the total is at most
`W+b+H`. For a finite list of holds each at most `h`, its visible total
budget is `number_of_holds*h`; both the count and the per-hold bound matter.

There is **no finite uniform bound when arbitrary finite holding is
allowed**: for any proposed bound `B`, the finite hold `B+1` already makes
`base+(B+1)>B`. `no_uniform_bound_for_holds` proves the corresponding
quantified impossibility. These natural-number theorems do not represent
an actually infinite hold or a never-serviced call as a `Nat`. If the
physical model permits nonservice, its infinite-wait interpretation belongs
to an extended waiting-time model outside this finite-cost formalization.

Added theorem names are `pass_stop_decomposition`,
`stop_time_at_least_pass`, `stop_time_extra_exists`,
`all_in_stop_count_mono`, `pass_stop_budget_bound`, `down_bottom_all_in`,
`down_global_all_in`, `full_stop_all_in`, `down_global_total_floors`,
`full_stop_total_floors`, `wait_with_boundary_and_hold_budget`,
`wait_with_finite_holds`, `arbitrary_finite_hold_exceeds`,
`no_uniform_bound_for_holds`, `example_pass_and_stop_times`, and
`example_endpoint_two_floors`.

### Additional profile and holding-count checks

`example_illustrative_boundary_profile` checks the illustrative budgets
`p=3`, `d=10`, `s=13`, `b=7`: six-floor full-stop total `127`, six-floor
skipped-upward-pass total `117`, the `N=2,M=3` bottom-departure total `91`,
and the two-floor full-stop total `23`. The boundary allowance `7` and
other profile values are **assumed illustrative budgets, not empirically
established maxima**. This common boundary allowance includes any initial
unboardable closing/release and unallocated startup, final braking, and
opening. It can overestimate boundary costs for a car already departed
from the bottom; additive-model sharpness is not physical sharpness.
The earlier numerical profiles remain regression checks for the algebra.

`positive_fixed_hold_count_exceeds` proves that a fixed positive maximum
for an individual hold cannot yield a uniform total bound when the number
of holds is unbounded: for every proposed integer-tick bound `B`, the
finite list of `B+1` holds, each of duration `eta > 0`, has total duration
strictly greater than `B`. This complements the theorem about a single
arbitrarily long hold; neither statement encodes actual infinity as a
natural number.

For fixed total floor count `F >= 3`,
`bottom_start_total_floors_max` and
`bottom_start_total_floors_max_sharp` also prove

```text
B <= 2*p + (2*F-5)*s,
```

with equality for the interior observer one floor above the bottom:
`N=1`, `M=F-2`. This is an attained maximum; uniqueness is not asserted.
A common boundary or holding allowance can be added to both sides.

## Committed-route deadline certificate

The certificate extension adds a generic executable check and proves its
soundness for concrete finite traces. It formalizes classical remaining
slack arithmetic on a committed elevator route; it does not claim that
minimum slack, fixed-route scheduling, or deadline admission is a new idea.

An opening event has a one-based index `b` in a list of nonnegative normal
leg budgets. A `BoardingDeadline` contains its guaranteed boarding index
and deadline. `prefixSum legs b` is the baseline opening time. Hold-list
entry `j-1` is a hold **after** opening `j`, so the arrival at event `b` is

```text
predictedBoardingTime legs holds claim
  = sum(take b legs) + sum(take (b-1) holds).
```

An optional hold after a passenger boards cannot change that passenger's
recorded boarding time. Missing hold entries denote zero future optional
holding, and extra entries after the relevant boarding prefix have no
effect. This Lean interface contains no separate pre-first-opening hold
`h0`; use `h0=0` when comparing with an interface that supports one, or
allocate a bounded initial hold into the first normal leg. A physical
trace must account for every intervening delay in the normal-leg ledger
or the measured hold list.

`boardingCertificateCheck budgets holds claims : Bool` checks every claim:

1. Its event is in `1..budgets.length`.
2. Its baseline is at most its deadline.
3. Its pre-boarding holding prefix is at most `deadline-baseline`.

The baseline check prevents natural-number truncated subtraction from
accepting an already-infeasible deadline at zero holding. The checker
rejects both zero and out-of-range boarding indices. Empty claim lists
impose no boarding-deadline constraint.

`LegCostsBounded actual budgets` requires equal-length normal-leg lists
and bounds each actual leg by its committed budget. The main refinement
theorem, `boarding_certificate_trace_sound`, states that an accepted
certificate implies **every listed passenger's deadline is met on every
such concrete trace**, using the supplied measured hold prefixes.
`boarding_certificate_check_robust_iff` proves the exact equivalence
between acceptance and valid indices plus this robust guarantee.
Necessity for the componentwise uncertainty box uses the all-maxima leg
trace. Applying that necessity to hardware requires the normal-leg maxima
to be jointly attainable; the sufficiency theorem needs only their bounds.

### Direction, quota, and the reservation obligation

`ReservedOpening` records height above the bottom, departure direction,
and a reserved boarding quota. `eligibleReservedQuotas` selects only
openings at the passenger's floor and requested direction. For a positive
FIFO rank, `quotaBoardsAt` checks that the assigned event is the first
prefix whose cumulative eligible quota covers that rank.
`quota_assignment_is_first` proves every earlier prefix insufficient;
`wrong_direction_has_zero_quota` excludes the upward pass for a downward
request. The numerical certificate checks both passengers' assignments.

These are proofs about **given guaranteed quota streams**. The physical
reservation, compatibility between streams, FIFO ordering, and fulfillment
of each reserved seat remain model obligations. The generic deadline
checker accepts boarding indices as inputs; it does not independently
verify a real dispatcher or establish those reservation guarantees.
Changing the committed route or losing a reserved place requires a new
certificate. Mandatory obstructions beyond the normal/holding budgets
invalidate the trace premise.

### Exact optional-hold guard and released slack

At opening `j`, let `H` be holding already spent. The absolute allowance
for pending passengers is

```text
E_j = min { deadline_i - baseline_i : boardingEvent_i > j }.
```

`holdEnvelope` returns `some E_j`, or `none` when nobody remains.
`optional_hold_guard_exact` proves that, with a feasible baseline and
already-boarded deadlines satisfied, admitting a hold `x` and then no
further optional holds meets all deadlines exactly when `H+x <= E_j`.
The spent list has `j-1` entries, one for each earlier opening, including
zero holds. `optional_hold_guard_violation` provides a binding passenger
whose deadline is violated on the all-maxima normal trace if the guard is
exceeded. It is a concrete witness, not merely failure of an upper bound.

`optional_hold_guard_max_extra` gives `x <= E_j-H` only under the explicit
feasibility premise `H <= E_j`. `optional_hold_overspent_impossible` proves
that an overspent state rejects even `x=0`; a saturated subtraction must
not silently accept it. `hold_envelope_stage_mono` proves that removing
boarded passengers cannot reduce the remaining absolute allowance.
`optional_hold_no_pending` proves that `none` imposes no boarding-deadline
restriction on any subsequent finite hold.

This is a static normal-budget envelope. It does not reclaim unused
normal-leg budget from an early actual arrival. A runtime guard based on
measured elapsed time can use that additional slack, but that stronger
dynamic refinement is outside these Lean statements.

### Fully computed example

The route budgets are `[10,13,13,13,13,13,13,13,13,13]`, with two claims:

| Passenger | Guaranteed opening | Baseline | Deadline | Slack |
| --- | ---: | ---: | ---: | ---: |
| Bottom, upward | 2 | 23 | 33 | 10 |
| Observer, downward | 10 | 127 | 157 | 30 |

The concrete hold list is `[10,0,0,0,0,0,20,0,0]`: ten ticks after opening
1, then twenty ticks after opening 7 at the top. The first passenger boards
at `33`; the second boards at `157`. Total holding is `30`. The envelope
is `some 10` at stage 1, becomes `some 30` after passenger 1 boards at stage
2, remains `some 30` at stage 7, and becomes `none` after stage 10.
A single unreleased global cap equal to the initial minimum slack would
allow only `10` total. This comparison demonstrates the certificate's
behavior; it is not a performance benchmark or a claim of a new algorithm.

Increasing the first hold to `11` makes the first arrival `34`, violating
deadline `33`. Keeping the first hold at `10` but increasing the top hold
to `21` preserves the first arrival `33` and makes the second arrival
`158`, violating deadline `157`. The accepted trace, both violations,
directional quota assignments, envelope release, and invalid-input
rejections are five new kernel-checked numerical examples.

The principal declarations are `boarding_certificate_trace_sound`,
`boarding_certificate_check_robust_iff`,
`robust_deadlines_iff_prefix_certificate`, `optional_hold_guard_exact`,
`optional_hold_guard_violation`, `hold_envelope_stage_mono`, and
`optional_hold_no_pending`. `Audit.lean` includes every supporting lemma.

## Verification status

All 109 theorem declarations compile. No `sorry`, `admit`, `native_decide`,
or custom `axiom` declaration is used. The complete axiom audit reports only
Lean's standard `propext` and `Quot.sound` axioms; some statements, including
all fifteen numerical examples, use no axioms at all. This is not a claim that
the whole project is axiom-free.
