# Time Series of Elevators

## Waiting Bounds, Scheduling, and Time Dilation

**By Dom the Developer · December 6, 2026**

A ten-page mathematical model of elevator waiting: sharp bounds for a full
up-and-down sweep, residual waiting time series, open-door intervals, queue
capacity, multiple cars, separate passing/stopping costs, bounded and unbounded
holding, and physical and illustrative perceived-time clocks.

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


## A down call: the diagram and sharp counting proof

![Successive elevator cabins and the same person waiting at floor zero](figures/downward-wait.png)

[Full-size SVG](figures/downward-wait.svg) · [Vector PDF](figures/downward-wait.pdf)

Assume N,M ≥ 1 and that the elevator skips your floor on its upward pass.
Every other visited floor may stop for up to δ seconds; every floor crossing
takes up to τ. Space is available at your first downward opening.

Starting just after departure from the bottom, the car crosses N+M intervals
to reach the top, then M to reach you: **N+2M travel intervals**. Its stops
are N−1 below you on the ascent, M above you including the top, and M−1
above you on descent: **N+2M−2 stops**. The final opening ends your wait.

The sharp bottom-departure bound is therefore

**B = (N+2M)τ + (N+2M−2)δ.**

If r ≤ δ seconds of the bottom stop remain, add r; the largest bottom-start
wait is B+δ. Taking every allowed stop and crossing at its maximum proves
sharpness.

The global worst phase starts when you just miss the downward departure
at your own floor. Prepend N crossings and N stops down to and including
the bottom turn:

**G = B + N(τ+δ) = 2(N+M)τ + [2(N+M)−2]δ.**

Every other phase outside your downward boarding window leaves a suffix
of this cycle. Consequently it has no larger route budget. For positive
door windows the maximum is attained at closure; for instantaneous events
the corresponding continuous-time value is a supremum.

For N=2, M=3, τ=3 s, δ=5 s:

| Starting condition | Crossings | Stops before boarding | Sharp wait |
| --- | ---: | ---: | ---: |
| Bottom just departed upward | 8 | 6 | 54 s |
| Full bottom stop still remaining | 8 | 7 | 59 s |
| Just missed downward departure at your floor | 10 | 8 | 70 s |
| Same missed departure, with an additional upward stop at your floor | 10 | 9 | 75 s |

The 70-second variant deliberately removes one upward dwell at your floor.
An upward stop for passengers already inside the car restores the earlier
75-second full-stop bound. Endpoint floors require their own service
convention; these new counting formulas assume an interior floor.

## A basic example: the full-stop baseline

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

## Passing, stopping, and holding

![Passing and stopping costs, waiting bounds by total floor count, and the three holding cases](figures/pass-stop-hold.png)

[Full-size SVG](figures/pass-stop-hold.svg) · [Vector PDF](figures/pass-stop-hold.pdf)

Let **p** be the base floor-crossing time and **σ ≥ 0** the extra stop penalty.
The all-in crossing-plus-stop time is **s = p + σ**. Here σ can include
braking/restart loss and the door/service cycle; it is distinct from the earlier
pure open-door duration δ. Let **b** cover the unallocated initial unboardable
closing/release, startup, final braking and final opening, once. Let **H** be
total extra holding before boarding.

For m crossings and k counted intermediate stops, nonoverlapping budgets give

**W ≤ mp + kσ + b + H = (m−k)p + ks + b + H.**

The s term already includes p. Using mp + ks would double-count travel.
The m−k crossings without a charged intermediate-stop penalty include final
arrival; its remaining motion/opening costs belong in b.

### Sharp route counts for F total floors

Write **F = N + M + 1**. Just missing your desired-direction boarding window
leaves 2F−2 crossings and, under the full-stop sweep, 2F−3 intermediate stops.
The final opening ends the wait. Therefore

**Wfull(F) ≤ p + (2F−3)s + b + H, for F ≥ 2.**

Any later phase leaves a suffix with nonnegative costs. Taking every allowed
component at its maximum attains the additive route budget. This is a sharp
model bound; a real guarantee needs actual component upper limits and capacity.
At an endpoint, use its sole feasible departure direction.

Skipping the upward stop at an interior observation floor removes one σ:

**Wskip(F) ≤ 2p + (2F−4)s + b + H, for N,M ≥ 1.**

For the bottom-departure scenario, with your upward stop skipped,

**B ≤ 2p + (N+2M−2)s + b + H.**

Among interior positions in a fixed F-floor building, this is largest at
N=1, M=F−2, giving **2p + (2F−5)s + b + H**. Any residual initial bottom
service must be included separately. Reusing a common b may be conservative
after actual bottom departure.

### Representative timing inputs

WMU's traction-elevator guidelines [5] give a 6.1-second brake-to-brake trip
for a 10-foot floor at 200 feet/minute, with 1.5-second opening and
2.1-second closing for a 36-inch center-opening door. Cruise travel alone
would take 3 seconds. Choose the 3-second short door-open dwell listed in
a separate school-district specification [6]. Combining these as an explicit
example gives s=6.1+1.5+3+2.1=12.7 seconds, σ=9.7 seconds, and a boundary
example b=2.1+(6.1−3)+1.5=6.7 seconds.

The rounded illustrative profile is **p=3 s, σ=10 s, s=13 s, b=7 s**.
These are synthetic inputs from different component specifications, not
measured averages or certified limits. Reusing the 3.1-second motion overhead
is a constant-run approximation; component measurement endpoints must be
compatible and nonoverlapping. Extra start delays require recalibration.

The full-stop formula becomes **Wfull ≤ 26F−29+H seconds**.

| Total floors F | Full-stop bound, H=0 | Skip your upward stop, H=0 |
| --- | ---: | ---: |
| 2 | 23 s | No interior floor |
| 3 | 49 s | 39 s |
| 6 | 127 s | 117 s |
| 10 | 231 s | 221 s |
| 20 | 491 s | 481 s |
| 30 | 751 s | 741 s |

For N=2, M=3, bottom departure has the common-allowance budget
2×3+6×13+7=**91 s**. The maximum bottom-start interior placement in a
six-floor building gives **104 s** at N=1, M=4. Earlier 54/70/75-second
examples remain examples of the distinct pure-dwell baseline.

### What “infinite waiting” means

- **Bounded total holding:** if H≤Hmax, add Hmax once. Six floors with a
  60-second total allowance gives 127+60=187 seconds.
- **A cumulative limit at each visited stop:** if holding occurs only at k
  counted stops and each visit's total extra holding is at most η, then H≤kη.
  Nine visits at 30 seconds each give 127+270=397 seconds. A per-activation
  limit is insufficient when the activation count is unbounded.
- **Arbitrary finite holds:** for any proposed bound Q, an allowed hold
  elsewhere lasting Q+1 seconds defeats it. Every individual wait may be
  finite, but the supremum over allowed waits is infinite.
- **Permanent nonservice:** define W as the first usable boarding time after
  the call, with W=+∞ if no such time exists. A car held elsewhere forever
  produces this outcome if the model permits it. This does not assert that
  a particular real controller allows it. Holding after boarding is already
  available does not increase this passenger's wait.

The web page also derives a physical interpretation using ideal triangular
and trapezoidal acceleration profiles. That derivation and its rational
numerical checks are distinct from the Lean proofs of the integer cost ledger.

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

To regenerate the standalone graphics from the problem directory, run
python3 figures/make_downward_wait.py and python3 figures/make_pass_stop_hold.py.
SVG generation uses the standard library; PDF and PNG export require Inkscape.

The checker independently constructs floor walks and their direction-specific
events, then evaluates piecewise waits using exact rational arithmetic.
It checks **8,800 route models**, including **800 endpoint cases**,
**25,600 eligible schedules**, **280,916 rational arrival-phase samples**,
**220,000 tail-probability comparisons**, and **4,040 FIFO cases**.
The recorded run passes **2,247,789 assertions**. Decimal calculations for the
clock examples are separately identified as approximate physical models.
The extension also checks 8,000 skipped-observer route models, 707,794 additional rational phases, and 20,800 remaining-bottom-dwell cases. Finite checks do not replace all-input proofs.

## What the 78 Lean theorems cover

| Area | Selected declarations |
| --- | --- |
| Triangular motion and exact observer-event phases | height_level_iff, observer_opening_phases, adjacent_height, observer_phase_gaps |
| Explicit route-list cost and local timing budgets | outAndBack_cost, bounded_route_sum, bounded_cycle |
| Cycle and largest return gap | cycle_formula, longest_gap |
| Residual waiting bounds and discrete sharpness | any_direction_wait_bound, directional_wait_bound, any_direction_bound_sharp |
| Door-window cancellation in natural-number ticks | door_window_correction, after_door_window_bound, round_trip_after_door_bound |
| Middle-floor minimax arithmetic, including odd spans | placement_lower_bound, optimal_split, split_is_minimax |
| FIFO batch and elapsed-time arithmetic | batches_cover_caller, previous_batches_insufficient, queue_elapsed_bound |
| Ordered skipped-observer routes and sharp bounds | down_bottom_counts, down_global_counts, down_global_wait_sharp |
| Passing/stopping cost identity and budgets | pass_stop_decomposition, pass_stop_budget_bound, full_stop_total_floors |
| Fixed-building bottom-start maximum | bottom_start_total_floors_max, bottom_start_total_floors_max_sharp |
| Holding budgets and obstruction | wait_with_finite_holds, no_uniform_bound_for_holds, positive_fixed_hold_count_exceeds |
| Numerical examples | ten example declarations, including the separate pass/stop profile |

All 78 compile. The audit reports only Lean's standard propext and
Quot.sound among theorem axiom dependencies; the ten numerical examples are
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
| index.html | Responsive publication page and down-call proof |
| figures/downward-wait.svg, .png, .pdf | Left-to-right cabin-and-person storyboards |
| figures/make_downward_wait.py | Reproducible diagram generator with route assertions |
| figures/pass-stop-hold.svg, .png, .pdf | Passing/stopping bars, floor-count graph, and holding distinctions |
| figures/make_pass_stop_hold.py | Reproducible timing graphic with exact arithmetic assertions |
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
5. Western Michigan University. *Design Guidelines, Division 14: Conveying
   Equipment*, March 2021, traction elevators, §§3.2–3.4, PDF pp. 34–35.
   [Institutional specification](https://files.wmich.edu/s3fs-public/attachments/u238/2021/WMU%20Guidelines_14%200000_Div%2014%20Comprehensive__2021%2003.pdf).
6. San Ramon Valley Unified School District. *Elevator Maintenance, RFB 642*,
   2014, performance criteria, PDF p. 22.
   [Maintenance specification](https://www.srvusd.net/documents/Departments/Business-Services/Purchasing/Prior-Bids-Posting/ELEVATOR-MAINTENANCE-BID-642final.pdf.pdf).
