# Elevator waiting: literature review and a holding-certificate research contribution

**Dom the Developer · December 6, 2026**

Companion to [*Time Series of Elevators: Waiting Bounds, Scheduling, and Time Dilation*](paper.pdf). The paper remains ten pages and includes sixteen references; this review provides the longer source comparison, access limitations, and a more detailed statement of the contribution.

## Finding and claim

The original sweep bounds are a useful, reproducible synthesis of established ideas. SCAN geometry, round-trip accounting, residual-life averages, maximum-wait objectives, adaptive doors, and formal elevator verification all have prior literature. In particular, **the minimum downstream deadline-slack rule is classical forward time slack**, not a new theorem invented by this project. Existing elevator disclosures also preserve previously assigned passengers' waiting limits when admitting a new request.

Our concrete extension is an **open parametric holding certificate for fixed, direction-eligible, reserved boarding events**, accompanied by Lean proofs, an executable exact-arithmetic checker, admissible counterexample traces, and a worked graphic. It connects a bounded event trace to a passenger's deadline rather than treating an arbitrary formula as a controller guarantee. This is an artifact and integration contribution. **Priority for this particular integration is unconfirmed.** A targeted review cannot establish that no equivalent formalization exists. The project makes no state-of-the-art dispatch-performance claim.

The proposed gap is specific: among the sources inspected, we did not find this particular open, parametric Lean development linking prefix timing budgets, shared optional holds, fixed eligible boarding events, and a concrete-trace deadline theorem. Some close sources were available only as abstracts or partial text. The comparison therefore supports a research direction and a reproducible artifact, not a universal first-ever statement.

## Search and evidence standard

The search cut-off is **December 6, 2026**. This was a targeted, citation-led review, not a systematic review with exhaustive database coverage. Searches covered elevator/lift round-trip time, maximum waiting time, SCAN and cyclic service, reasonable-load dial-a-ride, uncertain passenger arrivals, safe reinforcement learning, timed elevator verification, Isabelle/HOL, adaptive door holding, capacity reservations, and forward time slack. Searches followed author/institutional manuscripts, publisher records, official conference records, and published patent disclosures. Patent documents are included as technical prior art; no legal patentability assessment is made.

The notes distinguish original full text, author manuscripts, abstracts, and bibliographic leads. Printed page numbers and PDF page positions are not interchangeable. A simulation's largest observed wait, a percentile, an expectation, eventual service, a fixed-route robust deadline, and an all-input controller guarantee are different claims. Absence of a result from an abstract is not evidence that the full paper lacks it.

## The certificate we actually implement

### Model and exact statement

Fix a finite sequence of opening events numbered 1 through J. Normal leg r has an upper budget u_r and actual elapsed time a_r with 0 ≤ a_r ≤ u_r. The first leg includes any initial boundary cost. Optional extra hold h_j ≥ 0 occurs **after** opening j. The same hold vector is shared by all passengers.

Passenger i has a fixed direction-eligible reserved boarding index q_i ∈ {1,…,J}, an immutable deadline D_i measured from the plan origin, and a genuine guaranteed place at that event. Define

- B_i = sum of u_r for 1 ≤ r ≤ q_i: the normal-time boarding budget;
- H_i = sum of h_j for 1 ≤ j < q_i: holding before that boarding event;
- S_i = D_i − B_i: the available slack, after rejecting B_i > D_i.

The robust certificate is **H_i ≤ S_i for every passenger**. Under rectangular interval bounds on normal times (a deterministic uncertainty set, not a probabilistic independence assumption), it is both sufficient and necessary for this fixed hold vector to meet every deadline on every admissible normal-time trace.

**Proof.** Actual boarding time is T_i = sum(a_r, r ≤ q_i) + H_i ≤ B_i + H_i ≤ D_i. Conversely, if one certificate inequality fails, choose every normal leg at its allowed upper bound. The corresponding passenger's boarding time is B_i + H_i > D_i. This is an admissible deadline-violation witness. Necessity requires that the normal-time maxima can occur together; sufficiency survives correlations or a smaller uncertainty set.

The Lean development uses integer ticks. Rational inputs can use a common tick unit. The executable Python checker also accepts exact fractions. Neither numerical representation turns illustrative physical timing values into certified equipment limits.

### Runtime form and the classical connection

At opening event j, let t be measured elapsed time and R_i = sum(u_r, j < r ≤ q_i) for each passenger still waiting. An additional hold x ≥ 0, with no further optional holds, preserves all pending deadlines exactly when

    x ≤ min over pending i of (D_i − t − R_i).

This is the zero-scheduled-idle specialization of forward time slack. Exactness for a runtime state assumes the remaining normal-leg maxima are jointly attainable conditional on its observed history; the full rectangular uncertainty model has this property. Sufficiency still holds for a smaller conditional uncertainty set. A negative minimum means the state is already infeasible; it must not be clipped to zero and accepted. If nobody is pending, boarding deadlines impose no hold limit. Reevaluate at every later hold. Quicker normal travel releases additional slack because t is measured, not assumed maximal.

The rule is as permissive as possible **for this fixed plan and uncertainty set**: an extra hold beyond the minimum has a maximal-normal-time violation witness. It does not prove that the route is globally optimal, that a different dispatch plan could not do better, or that energy consumption is improved. New calls, changed routes, changed reservations, and additional sources of delay require a fresh certificate preserving the original admitted deadlines.

### Six-floor instance

Use normal opening floors

    −1, −2, −1, 0, 1, 2, 3, 2, 1, 0

with normal leg budgets (10,13,13,13,13,13,13,13,13,13) seconds. This is the six-floor full-stop cycle starting just after a missed downward departure from floor zero, with p=3, extra stop loss σ=10, and boundary allowance b=7.

| Commitment | Floor/direction | Reserved event | Normal budget | Deadline | Slack |
|---|---|---:|---:|---:|---:|
| A | −2, upward | 2 | 23 s | 33 s | 10 s |
| B | 0, downward | 10 | 127 s | 157 s | 30 s |

Both have queue rank one and a guaranteed place at the indicated event. These are explicitly reserved service opportunities, not an inference from rated car capacity. A can alight at the top before the later hold.

Let x be a hold after event 1 and y a hold after event 7. For the illustrated maximal-time trace, take every normal leg equal to its budget. Then A boards at 23+x and B at 127+x+y. The full feasible set is

    x ≥ 0, y ≥ 0, x ≤ 10, x+y ≤ 30.

Its vertices are (0,0), (10,0), (10,20), and (0,30). Taking x=10 and y=20 yields opening times

    10, 33, 46, 59, 72, 85, 98, 131, 144, 157 seconds.

A boards exactly at 33 seconds; B boards exactly at 157 seconds. The point (11,0) fails the robust certificate: the maximal-time trace misses A's deadline by one second. Similarly, (10,21) misses B's by one second on that trace. Faster traces can meet the deadlines even when this robust certificate rejects a plan.

![Four cabin/passenger scenes and the exact holding polygon](figures/hold-certificate.png)

[Editable SVG](figures/hold-certificate.svg) · [Vector PDF](figures/hold-certificate.pdf) · [Checker](code/hold_certificate.py) · [Machine-readable instance](code/certificate_example.json) · [Recorded checks](code/certificate_results.json)

A fixed global total-hold cap equal to the smallest initial slack would require x+y ≤ 10. The exact envelope permits 30 seconds overall because the late hold cannot delay A's already-completed boarding. That is a comparison of permissible optional holding against a deliberately conservative fixed cap. It is **not** a comparison against a state-of-the-art dispatcher, and it is not a claim that more holding lowers waiting times. The observation is consistent with classical slack accounting.

### Formalization boundary and unresolved work

The Lean kernel checks the static prefix certificate, its Boolean checker, the componentwise normal-trace refinement, the static pending-passenger envelope, and the numerical instance. The runtime rule that reclaims unused normal-leg budget from measured elapsed time is derived in the paper and checked in Python; it is **not** claimed as Lean-formalized.

The certificate assumes a valid fixed boarding index and usable reservation. The executable model checks floor/direction eligibility and FIFO rank against guaranteed quotas. These input quotas still require a real reservation/load invariant that accounts for occupants, destinations, exits, and competing queues. A proof about the declared event trace cannot by itself show that hardware executes the route or that passengers cooperate with boarding.

Unbounded obstruction, a route changed without recertification, missing service, or invalid normal-time bounds can invalidate the guarantee. A permissible optional hold is not permission to override a doorway safety device. An onboard passenger's arrival deadline would be a separate commitment; the present theorem ends at boarding availability.

The remaining research tests are concrete: obtain and audit close proof artifacts, validate a reservation implementation against the event model, calibrate actual upper timing budgets, and compare certificate-enabled controllers under identical traffic and disturbance traces. Performance evaluation should separately report rejected commitments, deadline misses, wait distributions, hold permissiveness, computation time, and energy. The current synthetic example measures only exact feasibility and hold permissiveness.

## Foundational literature: what was already known

The current paper is best described as an educational synthesis with explicit service conventions, reproducible examples, and a discrete Lean development. Its main ingredients already belong to cyclic service, residual-life analysis, elevator round-trip calculations, and dispatch optimization. Neither the use of maximum waiting time nor separating passing time from stop loss is new. A first-ever Lean formalization claim would require a separate, much broader search.

| Current ingredient | Closest established baseline | Appropriate claim |
|---|---|---|
| A car sweeps a line and reverses at endpoints | SCAN analysis [4]; cyclic polling [5] | An explicitly defined deterministic special case, with elevator-specific direction conventions |
| Supremum equals the largest eligible service gap | Elementary residual-gap geometry; related residual-life analysis [6] | A named explanatory lemma proved here; the name does not establish a new mathematical principle |
| Mean wait is `sum(g_i^2)/(2 sum(g_i))` | Renewal-reward / residual-life calculation [6] | A periodic specialization, requiring only uniform phase; do not imply IID gaps are needed for this periodic identity |
| Directional asymmetry near an endpoint | Historical Gamow–Stern elevator literature; Knuth [10] is a primary bibliographic lead | Cite the historical problem if discussed; exact equivalence to Knuth's formulas remains unverified in this review |
| Travel plus stop-loss accounting; probable stop counts | Elevator round-trip analysis [1–3]; simulation dynamics [7] | A transparent deterministic route ledger with chosen boundary conventions |
| Maximum/squared waiting time as a dispatch objective | Explicit objectives in [7–8] | Established objectives; the paper does not propose or benchmark a new dispatcher |
| Finite bounds need service/load assumptions; unfair policies can defer forever | Reasonable-load analysis [9], extended in [11] | Clear assumptions and elementary counterexamples, not a new general impossibility result |
| FIFO queue certificate and equal phase spacing | Elementary counting and maximum-gap optimization | Useful derived certificates; avoid claims of a new queueing or fleet-control theory |

The strongest substantive comparison is between the paper's **given cyclic schedule with bounded costs and guaranteed places** and the literature's **choice of a schedule under uncertain arrivals and capacity constraints**. A deterministic sweep deadline is not a proof that the sweep minimizes maximum waiting over all dispatchers. A traffic-design mean interval is also not a worst-case passenger deadline.

### Annotated foundational sources

Each entry contains at most 25 quoted words from its source. Page numbers below distinguish printed pages from PDF positions. Where only an abstract was accessible, that limitation is stated rather than inventing a page for the excerpt.

#### [1] Classic traffic-design framework

**G. C. Barney and S. M. dos Santos.** “Improved traffic design methods for lift systems.” *Building Science* **10**(4), 277–285 (1975). DOI: [10.1016/0007-3628(75)90040-7](https://doi.org/10.1016/0007-3628(75)90040-7).

- [Publisher record and abstract](https://www.sciencedirect.com/science/article/pii/0007362875900407).
- Evidence: the authors present UMIST-derived design procedures covering major traffic conditions, including manual and computer-assisted calculations.
- Short excerpt: “All major traffic conditions are considered” (publisher abstract, unpaginated; article pp. 277–285).
- **Access limit:** original body not inspected. Do not attribute a particular numbered RTT equation to this article solely from the abstract. It is useful historical context; [2–3] provide more inspectable mathematical support.

#### [2] Stops, reversals, interval and capacity

**R. D. Peters.** “Lift traffic analysis: Formulae for the general case.” *Building Services Engineering Research & Technology* **11**(2), 65–67 (1990). DOI: [10.1177/014362449001100204](https://doi.org/10.1177/014362449001100204).

- [Publisher](https://journals.sagepub.com/doi/10.1177/014362449001100204); [author's PDF](https://download.peters-research.com/library/Lift_Traffic_Analysis_Formulae_for_the_General_Case.pdf); [author's HTML version](https://www.joomla.peters-research.com/index.php/support/articles-and-papers/56-lift-traffic-analysis-formulae-for-the-general-case).
- **Locator:** printed p. 65, Summary and §1; PDF first page. The indexed PDF's first page was readable through search; direct PDF retrieval returned a server error.
- Short excerpt: “The probable number of stops and probable reversal floors are calculated”.
- Uses a Poisson approximation of landing arrivals to obtain stops/reversal quantities and then round-trip time, interval and capacity. This is a stochastic traffic-design baseline, substantially broader than a fixed all-floors sweep but with different assumptions and objectives.

#### [3] Explicit RTT cost decomposition and the classic stop formula

**Lutfi Al-Sharif.** “The effect of multiple entrances on the elevator round trip time under up-peak traffic.” *Mathematical and Computer Modelling* **52**(3–4), 545–555 (2010). DOI: [10.1016/j.mcm.2010.03.053](https://doi.org/10.1016/j.mcm.2010.03.053).

- [Publisher](https://www.sciencedirect.com/science/article/pii/S0895717710001718); [author-posted journal text](https://www.academia.edu/9666027/The_effect_of_multiple_entrances_on_the_elevator_round_trip_time_under_up_peak_traffic).
- **Exact locators:** p. 545, Eq. (1); p. 546, definitions and Eqs. (2–3); p. 555, references.
- Eq. (1) combines cruise travel `2H d_f/v`, per-stop loss `(S+1)(t_f-d_f/v+t_do+t_dc+t_sd-t_ao)`, and passenger transfer `P(t_pi+t_po)`.
- Eq. (2): `S=N[1-(1-1/N)^P]` for equal floor probabilities; Eq. (3): `S=N-sum_i(1-U_i/U)^P` for unequal populations. These are **expected** stop counts, not worst-case stop counts. Its `N` is upper destination floors, unlike the present paper's floors below the observer.
- Short excerpt: “The probable number of stops S for equal floor populations was first derived in [3].” (p. 546).
- Reference [3] identifies **Basset Jones**, “The probable number of stops made by an elevator,” *General Electric Review* **26**(8), 583–587 (1923). The original 1923 article was not inspected; cite Al-Sharif for the verified formula, and qualify the historical attribution accordingly. No DOI for Jones was verified.

#### [4] SCAN is established scheduling theory

**E. G. Coffman, Jr., and Micha Hofri.** “On the Expected Performance of Scanning Disks.” *SIAM Journal on Computing* **11**(1), 60–70 (1982). DOI: [10.1137/0211005](https://doi.org/10.1137/0211005).

- [Publisher](https://epubs.siam.org/doi/10.1137/0211005); [author's publication list](https://www.cs.columbia.edu/~coffman/publications.php), Auxiliary Storage item 3.
- Short excerpt: “This paper describes and analyzes the SCAN policy” (publisher abstract, unpaginated; article pp. 60–70).
- The abstract explicitly describes location-dependent queues, Poisson arrivals, mean waiting at each cylinder, and extensions including skipped cylinders. The elevator paper borrows the scan geometry; it does not reproduce the paper's stochastic queue analysis.
- **Date caution:** 1982 is the journal year; the publisher's 2006 online date is digitization metadata. Full article body was not inspected in this review.

#### [5] Cyclic polling with nonzero movement/setup costs

**Martin Eisenberg.** “Queues with Periodic Service and Changeover Time.” *Operations Research* **20**(2), 440–451 (1972). DOI: [10.1287/opre.20.2.440](https://doi.org/10.1287/opre.20.2.440).

- [Publisher and abstract](https://pubsonline.informs.org/doi/10.1287/opre.20.2.440).
- Short excerpt: “A changeover time is required whenever the server switches from one queue to another.” (publisher abstract, unpaginated; article pp. 440–451).
- A single server visits queues in a fixed order, empties each queue, and incurs changeover time. It derives stationary waiting/intervisit distributions and moments. This establishes the surrounding cyclic-service framework; exhaustive service and stochastic queues differ from the paper's fixed visit budget.
- **Access limit:** abstract inspected; subscription PDF redirected to the abstract. Do not report a specific interior theorem as inspected.

#### [6] Residual-life mean and length-biased waiting

**Robert G. Gallager.** *Discrete Stochastic Processes*, MIT 6.262 course notes, Chapter 4, “Renewal Processes” (Spring 2011).

- [Official MIT PDF](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/931ffa0940899c27f34b71ad64fd2bb0_MIT6_262S11_chap04.pdf).
- **Exact locator:** §4.4, printed pp. 168–169 (PDF pages 13–14), especially Eq. (4.15), p. 169.
- Short excerpt: “the time-average residual life is at least half the expected inter-renewal interval” (p. 169).
- The time-average residual life is `E[X²]/(2E[X])`. The present paper's periodic mean is the same triangular-area argument applied to a fixed finite list of cyclic gaps. For a renewal interpretation, IID and moment assumptions matter; a deterministic periodic calculation does not need them. This is an author-written teaching source for established theory, not evidence that the formula originated in 2011.

#### [7] Passenger-elevator control already separates floor and stop times

**Robert H. Crites and Andrew G. Barto.** “Elevator Group Control Using Multiple Reinforcement Learning Agents.” *Machine Learning* **33**(2–3), 235–262 (1998). DOI: [10.1023/A:1007518724497](https://doi.org/10.1023/A:1007518724497).

- [Publisher](https://link.springer.com/article/10.1023/A:1007518724497); [publisher PDF](https://link.springer.com/content/pdf/10.1023/A%3A1007518724497.pdf).
- **Exact locators:** §3.3.1, p. 244 (PDF page 10), simulation dynamics; §3.4, pp. 245–246 (PDF pages 11–12), objectives.
- Their simulated system uses 1.45 seconds per floor at full speed, a separate 7.19-second stop cost for deceleration/doors/acceleration, a 1-second turn cost, and random passenger transfer times. These are that simulator's assumptions, not universal real-building timings.
- Short excerpt: “minimize the average squared wait time” (p. 246).
- They explicitly motivate squared waiting by fairness, use one RL agent per car, and evaluate simulated performance against heuristic controllers. This is a closer **passenger-dispatch** baseline than the unit-capacity cargo studies below. The current paper supplies no comparative dispatch-performance result.

#### [8] Explicit maximum waiting-time optimization

**Philipp Friese and Jörg Rambau.** “Online-optimization of multi-elevator transport systems with reoptimization algorithms based on set-partitioning models.” *Discrete Applied Mathematics* **154**(13), 1908–1931 (2006). DOI: [10.1016/j.dam.2006.03.034](https://doi.org/10.1016/j.dam.2006.03.034).

- [Publisher](https://www.sciencedirect.com/science/article/pii/S0166218X06001466); [institutional bibliographic record](https://eref.uni-bayreuth.de/id/eprint/764/); [complete ZIB-Report 05-03, January 2005](https://webdoc.sub.gwdg.de/ebook/serien/ah/reports/ZIBreport/ZR-05-03.pdf).
- **Exact inspected locators:** preprint p. 5 (PDF page 6), capacity-one model; preprint p. 7 (PDF page 8), §3.1 objectives; preprint pp. 14–20, simulation comparisons. Do not substitute journal page numbers for these preprint locators.
- Short excerpt: “The maximum waiting time of a transportation protocol” (preprint p. 7).
- They explicitly define `max_r[start_of_transport(r)-release(r)]`, alongside average and root-mean-square waiting. Integrated assignment/scheduling and column generation improve simulated results under their Poisson-input experiments. The system models cargo/pallet elevators of capacity one with waiting queues, not ordinary passenger cars. This decisively rules out framing maximum wait or squared-wait dispatch objectives as new.

#### [9] Existing worst-case delay guarantee under an input-load condition

**Dietrich Hauptmeier, Sven O. Krumke and Jörg Rambau.** “The Online Dial-a-Ride Problem under Reasonable Load.” In *Algorithms and Complexity*, CIAC 2000, LNCS **1767**, 125–136 (2000). DOI: [10.1007/3-540-46521-9_11](https://doi.org/10.1007/3-540-46521-9_11).

- [Official proceedings](https://link.springer.com/chapter/10.1007/3-540-46521-9_11); [complete ZIB preprint SC 99-08, March 1999](https://edocs.tib.eu/files/e001/322513405.pdf).
- **Exact inspected locators:** preprint p. 4 (PDF page 6), Definitions 3.1 and 3.3; p. 5 (PDF page 7), Theorem 4.3; pp. 6–8 (PDF pages 8–10), REPLAN counterexample.
- Short excerpt: “a maximal flow time of no more than 2∆₀” (Theorem 4.3, p. 5, mathematical glyph normalized).
- Under their `∆₀`-reasonable request-load condition, batched **IGNORE** completes each request within `2∆₀`; the condition bounds optimal work released in long enough intervals. **REPLAN** can have unbounded delay even under a reasonable load. **Flow time includes transport**, unlike waiting to board; since waiting is nonnegative and at most flow time, the completion bound also controls waiting. Do not apply this theorem to an arbitrary elevator without its routing/load assumptions.

### Historical lead and stronger follow-up

#### [10] Knuth and the Gamow–Stern problem: metadata verified, body not inspected

**Donald E. Knuth.** “The Gamow-Stern elevator problem.” *Journal of Recreational Mathematics* **2**, 131–137 (1969). Reprinted with an addendum as Chapter 12 of *Selected Papers on Fun and Games*, CSLI Lecture Notes 192 (2011).

- [Knuth's Stanford CV](https://cap.stanford.edu/profiles/viewCV?facultyId=41803&name=Donald_Knuth), p. 18, entry P35; [official CSLI book contents](https://web.stanford.edu/group/cslipublications/cslipublications/site/9781575865843.shtml).
- Short excerpt: “The Gamow-Stern elevator problem.” (CV, p. 18).
- No DOI was verified. The original article and its addendum were not retrieved, so exact probability formulas, multi-car corrections, and reprint page numbers should not be claimed as checked.
- **George Gamow and Marvin Stern, *Puzzle-Math* (1958)** is the earlier historical lead. Its original text and exact prologue page were not inspected here. Do not turn secondary descriptions of it into a primary-source quotation.

#### [11] Strong stability, fairness and constrained reoptimization

**Sven Oliver Krumke and Jörg Rambau.** “Stability with Uniform Bounds for On-line Dial-a-Ride Problems under Reasonable Load.” In *Distributed Decision Making and Control*, LNCIS **417**, 387–412 (2012). DOI: [10.1007/978-1-4471-2265-4_17](https://doi.org/10.1007/978-1-4471-2265-4_17).

- [Publisher](https://link.springer.com/chapter/10.1007/978-1-4471-2265-4_17); [author's complete 2011 manuscript](https://epub.uni-bayreuth.de/id/eprint/341/1/Krumke_Rambau.pdf).
- **Exact inspected locators:** manuscript pp. 1–5, motivation and scope; p. 23, Theorems 7–9. Manuscript and final chapter pagination differ.
- Short excerpt: “guarantee uniformly bounded flow times” (manuscript p. 1).
- The chapter distinguishes mean-rate stability from uniform queue/delay bounds and studies constrained replanning under reasonable-load conditions. Its later theorems include `2∆` and `4∆` flow-time guarantees for specified algorithms and assumptions. This is a useful advanced baseline if future work turns the present explanatory paper into a controller-verification or fairness contribution.


## Current dispatch and verification literature

#### 1. Safe reinforcement learning and resilience, 2026

Tingjie Zhang, Tiantian Zhang, Hao Zou, Chuanjiang Li, Jun Huang. *Energy-Efficient Resilience Scheduling for Elevator Group Control via Queueing-Based Planning and Safe Reinforcement Learning*. Machines 14(3), 352, 21 March 2026. DOI: [10.3390/machines14030352](https://doi.org/10.3390/machines14030352). [Publisher full text](https://www.mdpi.com/2075-1702/14/3/352).

**Locators:** §3.3.1, equations (6)–(7); §5.1, equations (12)–(13); Algorithm 2, lines 3 and 9–12; §6.4, Table 4. Publisher reports 37 pages; PDF pagination was not accessible, so use these section locators.

**Already present:** scenario-based SAA/CVaR planning, action masking, a fallback action, and online Lagrangian learning under service/power constraints. Door degradation, capacity loss and outages motivate disturbances.

**Guarantee actually specified:** equation (6) measures the fraction of time windows in which the rolling 90th percentile is below a threshold. Equation (12) constrains expected discounted violation cost. Table 4 reports empirical SLA coverage, including 0.411 and 0.456 for two proposed-method scenarios.

**Distinction:** these are distributional and empirical service measures, not a theorem that every admitted passenger boards by an immutable deadline for every bounded disturbance trace. The architecture is close; its quantified property differs from the proposed certificate.

#### 2. SMT verification of elevator scheduling, 2026 — actual paper inspected

Huan Zhang, Haoyang Lu, Long Cheng, Hao Wu. *Verifying an Elevator Scheduling Control System*. ICST Workshops / ITEQS 2026. DOI: [10.1109/ICSTW72326.2026.00036](https://doi.org/10.1109/ICSTW72326.2026.00036). [Author PDF, 10 pages](https://classicwuhao.github.io/pdf/iteqs2026.pdf). [Official conference record](https://conf.researchr.org/details/icst-2026/iteqs-2026-papers/2/Verifying-an-Elevator-Scheduling-Control-System).

**Locators:** PDF p. 1 contributions; p. 3 footnote 1; p. 4 §III-B; pp. 6–8 limitations and Tables III–VI.

**Already present:** state-machine-to-SMT translation, bounded checks of floor reachability and direction-switching properties, integer/bit-vector encodings, and scenario tests up to 50 floors. The paper distinguishes small-model verification from larger-model testing.

**Explicit scope exclusion:** p. 3 omits door opening/closing; pp. 7–8 state that physical motion, weight limits, timing and door dynamics are abstracted. Real-time constraints and delay control are proposed extensions on p. 6.

**Distinction:** this paper does not establish a physical-time per-passenger deadline certificate with reserved capacity and a door-hold budget. Do not cite its “50 floors” testing result as exhaustive verification of all 50-floor behaviors. Its main properties concern request servicing and deterministic scheduling logic.

#### 3. Industrial robustness under passenger uncertainty, 2022

Liping Han, Shaukat Ali, Tao Yue, Aitor Arrieta, Maite Arratibel. *Uncertainty-aware Robustness Assessment of Industrial Elevator Systems*. Simula technical report, 16 March 2022. [Primary PDF, 43 pages](https://cms.simula.no/sites/default/files/publications/files/tr_mutants.pdf).

**Locators:** PDF pp. 4–5, metric definitions; pp. 9–10 and Table 5, uncertainty ranges and experiments; p. 22, capacity effects; p. 36, hardware uncertainty discussion.

**Already present:** an industrial Orona controller, 89 mutated versions, uncertain passenger mass, effective capacity and loading/unloading times, and statistical robustness evaluation. The examples model denied boarding when available capacity is insufficient. Maximum waiting time is measured within a simulated interval, alongside passenger-level records.

**Distinction:** a maximum observed over sampled traffic profiles is not a universal worst-case bound. This report supplies realistic uncertainty and capacity mechanisms that a certificate model should represent, but the inspected methodology does not provide an online proof certificate for every admitted passenger under every admissible disturbance.

#### 4. Fixed assignments and objective-loss bounds, October 2026

JangHo Seo, Joonwoo Lee. *Fixed Hall-Call Assignments and Floor-Ordered Pair Costs in Elevator Dispatch*. Mathematics 14(20), 3829, 21 October 2026. DOI: [10.3390/math14203829](https://doi.org/10.3390/math14203829). [Publisher full text](https://www.mdpi.com/2227-7390/14/20/3829).

**Locators:** analytical propositions/corollaries; §5.3, Table 5; §5.6; Appendix E. PDF pagination not verified.

**Already present:** analysis of interactions with fixed assignments and bounds on loss from omitting them in dispatch objectives. Numerical evaluation includes tail statistics. Appendix E uses a penalty for elapsed plus predicted waiting exceeding 60 seconds.

**Distinction:** an objective-loss bound or a finite penalty is not a hard per-passenger waiting limit. Table 5's P95 is an average of run-level quantiles. §5.6 scopes the analysis and synthetic experiments. This is useful contemporary context for maintaining existing commitments during reassignment, without equating optimization quality with deadline feasibility.

#### 5. Isabelle/HOL elevator verification, 2026 — partial access

Heng Zhang, Long Cao. *Formal verification of the correctness of elevator control systems based on the Isabelle/HOL theorem prover*. Networking; accepted 4 February 2026. DOI: [10.2738/NET.2026.0003](https://doi.org/10.2738/NET.2026.0003). [Publisher PDF](https://journal.hep.com.cn/networking/EN/PDF/10.2738/NET.2026.0003).

**Access status:** the search index exposed publisher PDF pp. 1, 3 and 9; repeat full-PDF retrieval failed. The indexed layout retains provisional issue/page fields. Do not invent final bibliographic pagination.

**Established from the abstract/conclusion:** refinement-based modeling of elevator states, passenger requests and rules, with Isabelle/HOL verification of safety, liveness and fairness.

**Unresolved:** the accessible text is insufficient to audit every theorem or determine whether a quantitative time bound is proved. Therefore this note does **not** assert that the paper lacks one. It is already enough to rule out “first proof-assistant verification of elevators” as a defensible claim. Full theorem/proof-artifact inspection remains a priority check before making a narrower priority assertion.

#### 6. Robust destination dispatch under uncertain arrivals, 2018

Janne Sorsa, Harri Ehtamo, Juha-Matti Kuusinen, Mirko Ruokokoski, Marja-Liisa Siikonen. *Modeling uncertain passenger arrivals in the elevator dispatching problem with destination control*. Optimization Letters 12(1), 171–185 (2018). DOI: [10.1007/s11590-017-1130-0](https://doi.org/10.1007/s11590-017-1130-0). [Primary institutional record](https://research.aalto.fi/en/publications/modeling-uncertain-passenger-arrivals-in-the-elevator-dispatching/).

**Access status:** author-institution abstract and metadata inspected; article full text not retrieved.

**Already present:** uncertain arrival models, including Poisson/geometric Poisson arrivals, and comparison of certainty-equivalent and multi-scenario robust dispatch policies.

**Distinction supported by the available text:** robustness to sampled arrival scenarios and service variation is an established elevator topic. The abstract alone cannot establish either the presence or absence of a deterministic passenger-specific hard-deadline theorem. Do not describe the proposed work as the first robust elevator controller.

### Earlier work that rules out broad novelty claims

#### 7. Per-passenger admission checks and capacity reservations, 2005

Miroslav Kostka / Inventio AG. *Method for energy-saving elevator control and elevator installation*. [US20050263355A1](https://patents.google.com/patent/US20050263355A1/en), published 1 December 2005; priority listed as 6 January 2004. Also published as US7416057B2.

**Locators:** claims 6, 7 and 9; description paragraphs concerning theoretical waiting time, load measurement, reservations and the allocation of a new destination call. HTML is inspected; claim numbers are stable locators.

**Already present:** predict each assigned passenger's elapsed plus remaining waiting time, include delays from intermediate stops and the new assignment, and admit only allocations that keep existing calls within tolerable waiting limits. Claim 6 checks the route load; the description explicitly uses passenger reservations. Claim 7 checks the impact of a new allocation on each affected passenger's waiting time. Claim 9 covers time to destination.

**Implication:** “admission guard preserving existing passengers' waiting limits and capacity” is established technical disclosure. A different term such as “certificate” does not erase that overlap. The inspected disclosure does not supply a Lean proof or the proposed adversarial shared-hold-envelope theorem. Do not treat its engineering prediction as a verified physical uncertainty bound.

#### 8. Filter candidate elevator plans by maximum allowed wait

KONE. *Elevator installation and a method for controlling elevators*. [EP3010844B2, primary patent PDF](https://patentimages.storage.googleapis.com/a8/60/36/bd60d738b8d69a/EP3010844B2.pdf), 29 pages. B2 publication is 3 August 2022, but the underlying PCT filing dates to 2013 and publication to 2015; this is not a 2022-origin idea.

**Locator:** PDF p. 5, paragraph [0025], with the preceding load-estimation discussion.

**Already present:** reject candidate plans whose predicted waits exceed an allowed maximum, then optimize electrical-power variation among remaining plans. Load estimates and measured load appear in the planning model.

**Distinction:** filtering for service feasibility before optimizing another objective is established. The inspected passage does not prove a robust guarantee over all bounded disturbance traces or provide a proof-assistant artifact.

#### 9. Adaptive door control already exists

Kilian Schuster / Inventio AG. *Elevator system with adaptive door control*. [EP3261973A1](https://patents.google.com/patent/EP3261973A1/en). **Publication: 3 January 2018**, priority listed as 23 February 2015; do not cite this publication as a 2017 paper.

**Locators:** claim 1; description of steps S9–S12. The English HTML is a translation of the German disclosure.

**Already present:** destination requests predict boarding/alighting counts; sensors observe passenger flow; the door can close independently of the originally set holding time when the intended transfer is complete. The description retains the safety device's door-release condition.

**Distinction:** adaptive holding based on people and reservations is not novel. The relevant proposed increment is a mathematically audited allocation of permissible extra delay across future commitments, conditional on physical and service assumptions. It must not override an occupied-doorway safety interlock.

#### 10. General timed runtime shields, 2020

Roderick Bloem, Peter Gjøl Jensen, Bettina Könighofer, Kim Guldstrand Larsen, Florian Lorber, Alexander Palmisano. *It's Time to Play Safe: Shield Synthesis for Timed Systems* (2020). [Author preprint](https://arxiv.org/abs/2006.16688); [PDF, 19 pages](https://arxiv.org/pdf/2006.16688).

**Locators:** PDF pp. 6–8, timed safety games and post-shields; pp. 12–14, recovery and pre-shields; Theorems 1–4.

**Already present:** a separate mechanism constrains or corrects a controller, including a learned controller, to preserve timed specifications while limiting interference. Timed-game construction distinguishes controllable actions from environment behavior and supports recovery guarantees.

**Distinction:** a separate runtime layer enforcing timed requirements is established architecture. An elevator checker could be an efficient domain-specific specialization. The proposed work would need to show its reservation/hold invariant refines to a timed safety property and that the allowed-action set remains viable. The application in this paper is platooning, not the proposed elevator capacity model.

#### 11. Formal bounded elevator response, 1993

Ying Zhang, Alan K. Mackworth. *Design and Analysis of Embedded Real-Time Systems: An Elevator Case Study*. UBC TR-93-04, February 1993. [Institutional record](https://www.cs.ubc.ca/tr/1993/tr-93-04); [primary PDF, 44 pages](https://www.cs.ubc.ca/sites/default/files/tr/1993/TR-93-04_0.pdf).

**Locators:** PDF p. 18, §6 and Figure 12; §7 verification follows. The report contains executable-model material in an appendix.

**Already present:** an elevator modeled using constraint nets with timed-automaton specifications. Example requirements include serving a floor-2 internal request within 7 time units and a floor-2 upward call within 11 units.

**Implication:** formal finite response requirements for elevator calls substantially predate the proposed artifact. The model-specific guarantees do not establish the modern proposed combination of per-passenger reservations and a shared holding envelope, but “first formal worst-wait proof for elevators” is untenable.

#### 12. Forward time slack and online route insertion

Arne Schulz, Christian Pfeiffer. *Efficient insertion and reoptimization algorithms for a customer-oriented dynamic dial-a-ride problem*. OR Spectrum 48, 541–586 (2026), published 2 February. DOI: [10.1007/s00291-026-00847-0](https://doi.org/10.1007/s00291-026-00847-0). [Primary full text](https://link.springer.com/article/10.1007/s00291-026-00847-0).

**Locator:** Appendix B, equation (8) and the preceding definition of forward time slack. This primary research paper defines a downstream minimum of slack plus intervening waiting, and uses it to test whether route insertions preserve later time windows. It credits Savelsbergh (1992) and constant-time feasibility checks by Gschwind and Drexl (2019).

**Implication:** the minimum downstream slack rule and maintaining accepted customers' constraints under insertion are established scheduling ideas. Under zero scheduled idle time, its formula reduces directly to the minimum of later deadline slack. Adding elevator terminology is not a mathematical novelty claim.

For additional equation-level exposition, Thibaut Vidal, Teodor Gabriel Crainic, Michel Gendreau and Christian Prins, *A Unifying View on Timing Problems and Algorithms*, CIRRELT-2011-43, [author report](https://www.cirrelt.ca/documentstravail/cirrelt-2011-43.pdf), PDF pp. 18–19, equations (22)–(24), presents earliest feasible timing, accumulated idle time and forward slack. This is an author-written synthesis; historical attribution to Savelsbergh is not a substitute for inspecting his original paper if an exact priority claim is contemplated.


## How to use these citations in the ten-page paper

The paper's sixteen references retain the original SCAN, RTT, renewal, clock, and timing-specification sources, and add passenger dispatch, maximum-wait optimization, reasonable-load theory, early timed verification, admission/load checking, robust dispatch, recent safe RL and SMT verification, and forward time slack. The longer historical and current-source comparisons above are deliberately kept outside the ten-page limit.

The standalone [Lean guide](lean/README.md), [axiom audit](lean/verification.txt), and [verification record](verification.json) state the exact proved inventory and current build results. Finite Python enumeration independently checks examples and edge cases; it is not a replacement for the parametric proofs. Source access limitations remain relevant even when an artifact compiles.
