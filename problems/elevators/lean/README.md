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

`lake build` checks all 58 theorems in `Elevator.lean`. The second command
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

## Verification status

All 58 theorem declarations compile. No `sorry`, `admit`, `native_decide`,
or custom `axiom` declaration is used. The complete axiom audit reports only
Lean's standard `propext` and `Quot.sound` axioms; some statements, including
all seven numerical examples, use no axioms at all. This is not a claim that
the whole project is axiom-free.
