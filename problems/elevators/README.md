# Time Series of Elevators

## Waiting Bounds, Scheduling, and Time Dilation

**By Dom the Developer · December 6, 2026**

A ten-page mathematical model of elevator waiting: sharp bounds for a full
up-and-down sweep, residual waiting time series, open-door intervals, queue
capacity, multiple cars, and physical and illustrative perceived-time clocks.

[Read the paper](paper.pdf) · [LaTeX](paper.tex) ·
[Publication page](https://domthedeveloper.com/math/problems/elevators/) ·
[Lean proofs](lean/Elevator.lean) · [Formal audit](lean/verification.txt) ·
[Exact numerical checks](code/results.json) · [Publication checks](verification.json)

## The main answer

Number floors −N, …, 0, …, M; the observer is on floor zero.
There are N + M + 1 floors and L = N + M ≥ 1 adjacent-floor intervals.

Floor counts alone provide **no finite universal waiting bound**. The finite
formulas below assume one car repeatedly sweeps from bottom to top and back,
stops at every floor, reverses only at the endpoints, and has space for the
passenger. Travel between adjacent floors takes τ > 0 seconds, each
open-door interval takes δ ≥ 0, and h = τ + δ.

For an interior observation floor, opening events are separated by the two
excursions U = 2Mh and D = 2Nh; the cycle is C = U + D = 2Lh.

| Quantity | Instantaneous service events | Boarding throughout the open-door window |
| --- | --- | --- |
| Sharp worst wait, either direction | 2 max(N,M) h | 2 max(N,M) h − δ |
| Sharp worst wait, a fixed feasible direction | C | C − δ |
| Uniform-phase mean, either direction, interior floor | (U² + D²)/(2C) | ((U−δ)² + (D−δ)²)/(2C) |
| Uniform-phase mean, a fixed feasible direction | C/2 | (C−δ)²/(2C) |

At an endpoint, use the single positive gap C and its sole feasible outgoing
direction. The mean for either direction then equals the directional mean.
The floor with N=M=0 is excluded from the moving sweep.

An event model permits immediate service exactly at each event and uses a
**supremum** for the continuous-time worst wait. Open windows are half-open
[opening, closing); for positive dwell, arrival exactly at closing attains
the window maximum. When δ=0, retain an instantaneous service event.
Waiting ends at boarding availability, not arrival at the passenger's destination.

The elementary **Return-Gap Principle** is that the supremal residual wait for
a periodic sequence of instantaneous opportunities equals its largest gap.
The mean is the sum of squared gaps divided by twice the period under uniform
arrival phase. The title and organization are an educational synthesis;
no novelty claim is made for SCAN, residual-life theory, or relativity.

## A basic example

Take **two floors below**, **three above**, **3-second travel**, and
**5-second open stops**. Then h=8, C=80, and the two gaps are 48 and 32.

| Wait at floor zero | Either direction | Chosen direction |
| --- | ---: | ---: |
| Event supremum | 48 s | 80 s |
| Open-window maximum | 43 s | 75 s |
| Event mean | 20.8 s | 40 s |
| Open-window mean | 16.1125 s | 35.15625 s |

If an upward opening is at time zero, the next downward opening is at
48 seconds and the next upward opening at 80 seconds. The initial doors close
at 5 seconds. Arrival at closure therefore leaves 43 or 75 seconds.

With A people ahead and a guaranteed quota of c > 0 people served from
this floor's FIFO queue at each eligible visit, at most floor(A/c)+1 visits
are required. If eligible intervals are bounded by Cmax, the wait is at most
(floor(A/c)+1)Cmax. Nominal car capacity alone does not establish this quota.

## Three clocks

- **Operational time:** travel, doors, service events, and queue waiting,
  measured by the reference clock at floor zero.
- **Physical proper time:** an onboard clock's leading difference from that
  reference is the path integral of (gz − v²/2)/c². Examples use
  c=299792458 m/s and g=9.80665 m/s²; they are calculated illustrations,
  not observed elevator data.
- **Perceived time:** the stipulated model P(W)=W+κW²/2, with
  κ=0.02 per second in examples. This is not a measured psychological law.

## Reproduce

The Python checker requires only the standard library. The Lean project pins
**Lean 4.19.0** and imports only its bundled Std; Mathlib is not needed.
Tectonic compiles the self-contained LaTeX and TikZ source.

From this directory:

    tectonic paper.tex
    python3 code/verify.py
    cd lean
    lake build
    lake env lean Audit.lean

The checker independently constructs floor walks and their direction-specific
events, then evaluates piecewise waits using exact rational arithmetic.
It checks **8,800 route models**, including **800 endpoint cases**,
**25,600 eligible schedules**, **280,916 rational arrival-phase samples**,
**220,000 tail-probability comparisons**, and **4,040 FIFO cases**.
The recorded run passes **1,290,509 assertions**. Decimal calculations for the
clock examples are separately identified as approximate physical models.
Finite checks do not replace all-input proofs.

## What the 41 Lean theorems cover

| Area | Selected declarations |
| --- | --- |
| Triangular motion and exact observer-event phases | height_level_iff, observer_opening_phases, adjacent_height, observer_phase_gaps |
| Explicit route-list cost and local timing budgets | outAndBack_cost, bounded_route_sum, bounded_cycle |
| Cycle and largest return gap | cycle_formula, longest_gap |
| Residual waiting bounds and discrete sharpness | any_direction_wait_bound, directional_wait_bound, any_direction_bound_sharp |
| Door-window cancellation in natural-number ticks | door_window_correction, after_door_window_bound, round_trip_after_door_bound |
| Middle-floor minimax arithmetic, including odd spans | placement_lower_bound, optimal_split, split_is_minimax |
| FIFO batch and elapsed-time arithmetic | batches_cover_caller, previous_batches_insufficient, queue_elapsed_bound |
| Arbitrary-hold obstruction and numerical examples | no_uniform_bound_with_unbounded_hold, the five example declarations |

All 41 compile. The audit reports only Lean's standard propext and
Quot.sound among theorem axiom dependencies; the five numerical examples are
axiom-free. There are no unproved placeholders, native-decision shortcuts,
or custom axiom declarations.

The triangular height sequence is encoded explicitly. Lean proves that it moves
one floor per step, classifies the observer-opening phases, handles endpoint
coincidences, and derives the two time gaps from those phases.

**Formalization boundary:** physical route-to-slot correspondence, actual
controller fairness and FIFO enforcement are modeling assumptions.
The continuous supremum argument, distributions, integrals, multi-car
phasing, and physical or perceived-time dynamics are not claimed as Lean
theorems. Door-window formalization covers integer arithmetic and residual
inequalities, not the continuous boarding process. The discrete sharpness
convention starts immediately after processing a service event.

## Files

| File | Purpose |
| --- | --- |
| paper.tex, paper.pdf | Complete ten-page paper, including vector arrow diagrams and references |
| index.html | Responsive publication page |
| lean/Elevator.lean | Discrete mathematical development |
| lean/Audit.lean, lean/verification.txt | Complete theorem axiom audit and actual build record |
| lean/lean-toolchain, lean/lakefile.toml | Pinned standalone build configuration |
| code/verify.py, code/results.json | Independent exact checks and computed examples |
| verification.json | Final publication checks and source hashes |

## Primary references

1. E. G. Coffman, Jr., and M. Hofri. “On the Expected Performance of Scanning
   Disks.” *SIAM Journal on Computing* 11(1), 60–70 (1982).
   [DOI](https://doi.org/10.1137/0211005).
2. L. Al-Sharif, H. M. Aldahiyat, and L. M. Alkurdi. “The use of Monte Carlo
   simulation in evaluating the elevator round trip time under up-peak traffic
   conditions and conventional group control.” *Building Services Engineering
   Research & Technology* 33(3), 319–338 (2012).
   [DOI](https://doi.org/10.1177/0143624411414837).
3. R. G. Gallager. *Discrete Stochastic Processes*, MIT 6.262 course notes,
   Spring 2011, chapter 4, §4.4, equation (4.15).
   [MIT OpenCourseWare](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/pages/course-notes/).
4. C. W. Chou, D. B. Hume, T. Rosenband, and D. J. Wineland. “Optical Clocks
   and Relativity.” *Science* 329(5999), 1630–1633 (2010).
   [DOI](https://doi.org/10.1126/science.1192720).
