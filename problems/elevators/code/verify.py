#!/usr/bin/env python3
"""Exact reproducibility checks for Time Series of Elevators.

By Dom the Developer.

Run with Python 3 (standard library only):
    python3 code/verify.py

The oracle first builds a directed walk through actual integer floors. It
extracts service events from that walk, then integrates the resulting waiting
functions piece by piece using rational arithmetic. The closed formulas are
checked against those independently constructed events. Finite checks support
the examples; they are not a substitute for the paper's general proofs.

Boarding windows are half-open [opening, closing). A zero-duration stop is an
instantaneous opportunity at its event time. Thus event waits have a sharp
supremum, while a positive-duration window can attain its bound at closing.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


Q = Fraction
COUNTS: Counter[str] = Counter()


def equal(actual: object, expected: object, context: str) -> None:
    COUNTS["assertions"] += 1
    if actual != expected:
        raise AssertionError(f"{context}: {actual!r} != {expected!r}")


def require(condition: bool, context: str) -> None:
    equal(condition, True, context)


def directed_route(n: int, m: int) -> list[int]:
    """One cycle of departure floors, without duplicating its final endpoint."""
    if n < 0 or m < 0 or n + m == 0:
        raise ValueError("Need N,M >= 0 and N+M > 0")
    floor = -n
    direction = 1
    route: list[int] = []
    while True:
        route.append(floor)
        if floor == m:
            direction = -1
        floor += direction
        if floor == -n:
            break
    return route


def events_from_route(
    route: list[int], step: Q, direction: int | None = None
) -> list[Q]:
    events = []
    for index, floor in enumerate(route):
        outgoing = route[(index + 1) % len(route)] - floor
        if floor == 0 and (direction is None or outgoing == direction):
            events.append(index * step)
    return events


def cyclic_gaps(events: list[Q], cycle: Q) -> list[Q]:
    if not events:
        raise ValueError("No eligible service events")
    events = sorted(set(events))
    return [
        events[index + 1] - event
        if index + 1 < len(events)
        else events[0] + cycle - event
        for index, event in enumerate(events)
    ]


def wait_at(events: list[Q], cycle: Q, phase: Q, dwell: Q = Q(0)) -> Q:
    """Direct modular search for the next opening, allowing an open window."""
    phase %= cycle
    for event in events:
        elapsed = (phase - event) % cycle
        if elapsed == 0 or (dwell > 0 and elapsed < dwell):
            return Q(0)
    return min((event - phase) % cycle for event in events)


def partition(events: list[Q], cycle: Q, dwell: Q) -> list[Q]:
    points = {Q(0), cycle, *events}
    for event in events:
        points.add((event + dwell) % cycle)
    return sorted(points)


def integrated_mean(events: list[Q], cycle: Q, dwell: Q) -> Q:
    """Exact midpoint integration on every affine or constant piece."""
    points = partition(events, cycle, dwell)
    area = Q(0)
    for left, right in zip(points, points[1:]):
        middle = (left + right) / 2
        area += (right - left) * wait_at(events, cycle, middle, dwell)
    return area / cycle


def integrated_tail(events: list[Q], cycle: Q, dwell: Q, threshold: Q) -> Q:
    """Measure {phase: waiting time > threshold}, from the actual segments."""
    points = partition(events, cycle, dwell)
    length = Q(0)
    for left, right in zip(points, points[1:]):
        middle = (left + right) / 2
        value = wait_at(events, cycle, middle, dwell)
        if value > 0:
            left_limit = value + middle - left
            length += max(Q(0), min(right - left, left_limit - threshold))
    return length / cycle


def audit_schedule(
    events: list[Q], cycle: Q, dwell: Q, expected_gaps: list[Q], label: str
) -> None:
    COUNTS["eligible_schedules"] += 1
    actual_gaps = cyclic_gaps(events, cycle)
    positive_gaps = [gap for gap in expected_gaps if gap > 0]
    equal(sorted(actual_gaps), sorted(positive_gaps), label + " gaps")
    equal(sum(actual_gaps), cycle, label + " cycle partition")
    bound = max(expected_gaps)
    window_bound = bound - dwell
    event_mean = sum(gap * gap for gap in expected_gaps) / (2 * cycle)
    window_mean = sum(max(Q(0), gap - dwell) ** 2 for gap in expected_gaps) / (2 * cycle)
    equal(integrated_mean(events, cycle, Q(0)), event_mean, label + " event mean")
    equal(integrated_mean(events, cycle, dwell), window_mean, label + " window mean")

    epsilon = Q(1, 1000)
    phases = {Q(0), cycle / 3, cycle / 2, cycle - epsilon}
    for event in events:
        phases.update(
            {
                event,
                (event - epsilon) % cycle,
                (event + epsilon) % cycle,
                (event + dwell / 2) % cycle,
                (event + dwell) % cycle,
                (event + dwell + epsilon) % cycle,
            }
        )
    for phase in sorted(phases):
        COUNTS["rational_phase_samples"] += 1
        event_wait = wait_at(events, cycle, phase)
        window_wait = wait_at(events, cycle, phase, dwell)
        require(Q(0) <= event_wait <= bound, label + " sampled event bound")
        require(Q(0) <= window_wait <= window_bound, label + " sampled window bound")
        require(window_wait <= event_wait, label + " windows cannot delay service")

    for index, gap in enumerate(actual_gaps):
        if gap == bound:
            start = events[index]
            equal(wait_at(events, cycle, start + epsilon), bound - epsilon, label + " sharp event witness")
            equal(wait_at(events, cycle, start + dwell + epsilon, dwell), window_bound - epsilon, label + " sharp window witness")
            if dwell > 0:
                equal(wait_at(events, cycle, start + dwell, dwell), window_bound, label + " closing-time maximum")
            break

    thresholds = {Q(0), min(actual_gaps) / 2, bound / 2, bound, bound + 1}
    for threshold in thresholds:
        COUNTS["tail_probability_checks"] += 2
        expected_event = sum(max(Q(0), gap - threshold) for gap in expected_gaps) / cycle
        expected_window = sum(max(Q(0), gap - dwell - threshold) for gap in expected_gaps) / cycle
        equal(integrated_tail(events, cycle, Q(0), threshold), expected_event, label + " event tail")
        equal(integrated_tail(events, cycle, dwell, threshold), expected_window, label + " window tail")


def exhaust_routes() -> None:
    for n in range(21):
        for m in range(21):
            if n + m == 0:
                continue
            route = directed_route(n, m)
            equal(len(route), 2 * (n + m), "route length")
            equal(min(route), -n, "lower endpoint")
            equal(max(route), m, "upper endpoint")
            for index, floor in enumerate(route):
                equal(abs(route[(index + 1) % len(route)] - floor), 1, "adjacent floors")
            for travel in range(1, 5):
                for stop in range(5):
                    COUNTS["route_models"] += 1
                    if n == 0 or m == 0:
                        COUNTS["endpoint_models"] += 1
                    else:
                        COUNTS["interior_models"] += 1
                    step = Q(travel + stop)
                    dwell = Q(stop)
                    cycle = len(route) * step
                    events = events_from_route(route, step)
                    label = f"N={n},M={m},travel={travel},dwell={stop}"
                    expected_gaps = [2 * n * step, 2 * m * step]
                    audit_schedule(events, cycle, dwell, expected_gaps, label + ",any")
                    formula_mean = step * Q(n * n + m * m, n + m)
                    equal(integrated_mean(events, cycle, Q(0)), formula_mean, label + " floor mean")
                    for direction in (-1, 1):
                        directional_events = events_from_route(route, step, direction)
                        if not directional_events:
                            COUNTS["infeasible_endpoint_directions"] += 1
                            continue
                        COUNTS["directional_schedules"] += 1
                        equal(len(directional_events), 1, label + " one event per direction")
                        audit_schedule(directional_events, cycle, dwell, [cycle], label + f",direction={direction}")


def exact_number(value: Q) -> dict[str, str | float]:
    return {"exact": str(value), "decimal": float(value)}


def worked_example() -> dict[str, object]:
    n, m, travel, dwell = 2, 3, 3, 5
    step = Q(travel + dwell)
    route = directed_route(n, m)
    cycle = len(route) * step
    events = events_from_route(route, step)
    directional = events_from_route(route, step, 1)
    values = {
        "event_any_supremum_seconds": max(cyclic_gaps(events, cycle)),
        "event_directional_supremum_seconds": cycle,
        "window_any_maximum_seconds": max(cyclic_gaps(events, cycle)) - dwell,
        "window_directional_maximum_seconds": cycle - dwell,
        "event_any_mean_seconds": integrated_mean(events, cycle, Q(0)),
        "event_directional_mean_seconds": integrated_mean(directional, cycle, Q(0)),
        "window_any_mean_seconds": integrated_mean(events, cycle, Q(dwell)),
        "window_directional_mean_seconds": integrated_mean(directional, cycle, Q(dwell)),
    }
    expected = [Q(48), Q(80), Q(43), Q(75), Q(104, 5), Q(40), Q(1289, 80), Q(1125, 32)]
    equal(list(values.values()), expected, "worked example requested in paper")
    return {
        "N": n,
        "M": m,
        "travel_seconds": travel,
        "dwell_seconds": dwell,
        "route_floors": route,
        "opening_phases_seconds": [str(event) for event in events],
        "cyclic_gaps_seconds": [str(gap) for gap in cyclic_gaps(events, cycle)],
        **{key: exact_number(value) for key, value in values.items()},
    }


def queue_checks() -> dict[str, object]:
    cycle = Q(80)
    for ahead in range(101):
        for quota in range(1, 11):
            visits_formula = ahead // quota + 1
            for phase in (Q(0), Q(1, 3), Q(79), Q(1, 1000)):
                COUNTS["fifo_cases"] += 1
                # Direct batch service simulation, counting the tagged rank down.
                remaining_rank = ahead + 1
                wait = (-phase) % cycle
                visits = 1
                while remaining_rank > quota:
                    remaining_rank -= quota
                    wait += cycle
                    visits += 1
                equal(visits, visits_formula, "FIFO visit count")
                require(wait <= visits_formula * cycle, "FIFO time bound")
                if phase == Q(1, 1000):
                    equal(wait, visits_formula * cycle - phase, "FIFO sharp witness")
    return {
        "assumptions": "FIFO; at least c members of this floor's queue board at each eligible event; no overtaking.",
        "A_range": [0, 100],
        "c_range": [1, 10],
        "cycle_seconds": 80,
        "example": {
            "passengers_ahead": 10,
            "minimum_queue_service_per_visit": 4,
            "visits_required": 3,
            "sharp_supremal_wait_seconds": 240,
        },
    }


def multiple_car_checks() -> dict[str, object]:
    route = directed_route(2, 2)
    step = Q(8)
    cycle = len(route) * step
    one_any = events_from_route(route, step)
    one_up = events_from_route(route, step, 1)
    shifted_any = [(event + cycle / 2) % cycle for event in one_any]
    both_any = sorted(set(one_any + shifted_any))
    both_up = sorted(set(one_up + [(event + cycle / 2) % cycle for event in one_up]))
    equal(both_any, one_any, "two cars can duplicate all physical visits")
    equal(max(cyclic_gaps(both_any, cycle)), cycle / 2, "two-car any-direction counterexample")
    equal(max(cyclic_gaps(both_up, cycle)), cycle / 2, "two-car directional improvement")
    for cars in range(1, 13):
        COUNTS["equal_spacing_cases"] += 1
        events = [Q(index, cars) * cycle for index in range(cars)]
        equal(cyclic_gaps(events, cycle), [cycle / cars] * cars, "equally spaced directional events")
        equal(integrated_mean(events, cycle, Q(0)), cycle / (2 * cars), "equal spacing mean")
    return {
        "N": 2,
        "M": 2,
        "step_seconds": 8,
        "cycle_seconds": int(cycle),
        "second_car_phase_shift_seconds": str(cycle / 2),
        "single_car_any_opening_phases_seconds": [str(event) for event in one_any],
        "two_car_any_opening_phases_seconds": [str(event) for event in both_any],
        "any_direction_event_supremum_seconds": str(cycle / 2),
        "directional_event_supremum_seconds": str(cycle / 2),
        "conclusion": "A half-cycle shift halves directional waiting but does not improve any-direction waiting at the middle floor.",
    }


def timed_route(n: int, m: int, travel: Q, dwell: Q, skip_up: bool):
    """Visit actual floors, optionally skipping the upward observer stop.

    Each tuple is (floor, outgoing direction, arrival, departure, stops).
    A skipped visit has no boarding event even when dwell is zero.
    """
    route = directed_route(n, m)
    elapsed = Q(0)
    states = []
    for index, floor in enumerate(route):
        outgoing = route[(index + 1) % len(route)] - floor
        stops = not (skip_up and floor == 0 and outgoing == 1)
        departure = elapsed + (dwell if stops else Q(0))
        states.append((floor, outgoing, elapsed, departure, stops))
        elapsed = departure + travel
    return states, elapsed


def skip_upward_observer_checks() -> dict[str, object]:
    """Independently check the interior-floor DOWN-call scenario."""
    epsilon = Q(1, 1000)
    for n in range(1, 21):
        for m in range(1, 21):
            for travel_value in range(1, 5):
                for dwell_value in range(5):
                    COUNTS["skip_up_route_models"] += 1
                    travel, dwell = Q(travel_value), Q(dwell_value)
                    states, cycle = timed_route(n, m, travel, dwell, True)
                    targets = [(i, s) for i, s in enumerate(states) if s[0] == 0 and s[1] == -1]
                    equal(len(targets), 1, "skip-up one eligible DOWN event")
                    target_index, target = targets[0]
                    target_time = target[2]
                    bottom_departure = states[0][3]
                    # Exclude both the departed bottom and target's future dwell.
                    edge_count = len(states[:target_index])
                    stop_count = sum(s[4] for s in states[1:target_index])
                    equal(edge_count, n + 2 * m, "bottom-to-DOWN edge count")
                    equal(stop_count, n + 2 * m - 2, "bottom-to-DOWN stop count")
                    bottom_wait = target_time - bottom_departure
                    equal(bottom_wait, edge_count * travel + stop_count * dwell, "bottom route costs")
                    equal(bottom_wait, (n + 2 * m) * travel + (n + 2 * m - 2) * dwell, "bottom-departed formula")

                    # Remove the already-completed DOWN dwell and skipped UP stop.
                    global_stop_count = sum(s[4] for i, s in enumerate(states) if i != target_index)
                    equal(len(states), 2 * (n + m), "global skip-up edge count")
                    equal(global_stop_count, 2 * (n + m) - 2, "global skip-up stop count")
                    global_wait = target_time + cycle - target[3]
                    equal(global_wait, 2 * (n + m) * travel + (2 * (n + m) - 2) * dwell, "global skip-up formula")
                    equal(cycle, global_wait + dwell, "DOWN opening-to-opening cycle")
                    require(bottom_wait + dwell <= global_wait, "bottom-open wait fits global bound")
                    for residual in {Q(0), dwell / 2, dwell}:
                        COUNTS["skip_up_bottom_residual_cases"] += 1
                        phase = bottom_departure - residual
                        equal(wait_at([target_time], cycle, phase, dwell), bottom_wait + residual, "remaining bottom dwell")

                    phases = {Q(0), cycle / 3, cycle / 2, target_time,
                              target[3], target[3] + epsilon, target_time - epsilon}
                    for state in states:
                        phases.add(state[2])
                        phases.add(state[3] + travel / 2)
                    for phase in phases:
                        COUNTS["skip_up_rational_phase_samples"] += 1
                        actual_wait = wait_at([target_time], cycle, phase, dwell)
                        require(Q(0) <= actual_wait <= global_wait, "sampled global skip-up bound")
                    equal(wait_at([target_time], cycle, target[3] + epsilon, dwell), global_wait - epsilon, "global skip-up sharp witness")
                    if dwell > 0:
                        equal(wait_at([target_time], cycle, target[3], dwell), global_wait, "global skip-up maximum at closure")
                    full_states, full_cycle = timed_route(n, m, travel, dwell, False)
                    full_target = next(s for s in full_states if s[0] == 0 and s[1] == -1)
                    full_global = full_target[2] + full_cycle - full_target[3]
                    equal(full_global, 2 * (n + m) * (travel + dwell) - dwell, "prior full-stop formula")
                    equal(full_global - global_wait, dwell, "skip removes one observer dwell")

    n, m, travel, dwell = 2, 3, Q(3), Q(5)
    states, cycle = timed_route(n, m, travel, dwell, True)
    target_index = next(i for i, s in enumerate(states) if s[0] == 0 and s[1] == -1)
    target = states[target_index]
    bottom_departure = states[0][3]
    bottom_wait = target[2] - bottom_departure
    global_wait = target[2] + cycle - target[3]
    equal((bottom_wait, bottom_wait + dwell, global_wait, global_wait + dwell),
          (Q(54), Q(59), Q(70), Q(75)), "new requested DOWN-call example")
    timeline = [{"floor": -n, "event": "bottom_departure", "time_seconds": "0", "outgoing_direction": "up"}]
    for floor, outgoing, arrival, departure, stops in states[1:target_index + 1]:
        timeline.append({
            "floor": floor,
            "event": "doors_open" if stops else "pass_without_stopping",
            "time_seconds": str(arrival - bottom_departure),
            "outgoing_direction": "up" if outgoing == 1 else "down",
            "dwell_before_next_move_seconds": str(dwell if stops else Q(0)),
        })
    return {
        "assumptions": "N,M>=1; full sweeps; fixed or bounded adjacent-floor travel and dwell; skip floor 0 only on the upward pass; available capacity for the tagged DOWN caller.",
        "ranges": {"N": [1, 20], "M": [1, 20], "travel_seconds": [1, 4], "dwell_seconds": [0, 4]},
        "bottom_departed_formula": "(N+2*M)*tau+(N+2*M-2)*delta",
        "bottom_remaining_dwell_formula": "bottom_departed_wait+r, where 0<=r<=delta",
        "global_skip_up_formula": "2*(N+M)*tau+(2*(N+M)-2)*delta",
        "global_full_stop_formula": "2*(N+M)*(tau+delta)-delta",
        "endpoint_exclusions": "N=0 has no lower destination. M=0 merges upward arrival with the downward turning service, so this observer visit cannot be independently skipped.",
        "worked_example": {
            "N": n, "M": m, "travel_seconds": int(travel), "dwell_seconds": int(dwell),
            "bottom_just_departed_wait_seconds": int(bottom_wait),
            "bottom_just_opened_wait_seconds": int(bottom_wait + dwell),
            "global_skip_up_maximum_seconds": int(global_wait),
            "global_full_stop_maximum_seconds": int(global_wait + dwell),
            "skip_up_cycle_seconds": int(cycle),
            "route_from_bottom_departure": timeline,
            "target_boarding_note": "The target's dwell begins after boarding becomes possible and is not included in waiting time.",
        },
    }


def route_cost_counts(n: int, m: int, skip_up: bool, origin: str):
    """Count crossings and charged stops by walking to the next DOWN opening.

    This is a cost ledger, not a claim that an incremental stopping penalty
    is an open-door boarding window. Initial and final physical allowances
    are supplied separately as b.
    """
    if n < 1 or m < 0 or (skip_up and m == 0):
        raise ValueError("A DOWN call needs N>=1; skipping UP requires M>=1")
    if origin not in {"bottom", "observer_departure"}:
        raise ValueError("Unknown route origin")
    floors = directed_route(n, m)
    target = next(i for i, floor in enumerate(floors)
                  if floor == 0 and floors[(i + 1) % len(floors)] < floor)
    start = 0 if origin == "bottom" else target
    crossings = (target - start) % len(floors)
    if crossings == 0:
        crossings = len(floors)
    stop_floors = []
    runs = []
    current_run = 0
    for offset in range(1, crossings + 1):
        index = (start + offset) % len(floors)
        floor = floors[index]
        outgoing = floors[(index + 1) % len(floors)] - floor
        final = offset == crossings
        stop = not (skip_up and floor == 0 and outgoing == 1)
        current_run += 1
        if final or stop:
            runs.append(current_run)
            current_run = 0
        if stop and not final:
            stop_floors.append(floor)
    equal(sum(runs), crossings, "cost ledger accounts for every crossing")
    equal(len(runs), len(stop_floors) + 1, "stationary endpoint motion runs")
    return {"crossings": crossings, "stop_floors": stop_floors, "run_floor_counts": runs}


def ledger_cost(ledger, p: Q, d: Q, boundary: Q) -> Q:
    if p <= 0 or d < 0 or boundary < 0:
        raise ValueError("Require p>0, d>=0, and b>=0")
    # Separate per-crossing and per-stop lists make the charged costs explicit.
    return sum([p] * ledger["crossings"], Q(0)) + sum(
        [d for _ in ledger["stop_floors"]], Q(0)) + boundary


def crossing_stop_budget_checks() -> dict[str, object]:
    passage_values = [Q(1, 2), Q(1), Q(3), Q(7, 2)]
    extra_values = [Q(0), Q(1, 3), Q(2), Q(10)]
    boundary_values = [Q(0), Q(1, 2), Q(5)]
    for floors in range(2, 25):
        positions = []
        for n in range(1, floors):
            m = floors - 1 - n
            full = route_cost_counts(n, m, False, "observer_departure")
            equal((full["crossings"], len(full["stop_floors"])),
                  (2 * floors - 2, 2 * floors - 3), "full global cost counts")
            skip = bottom = None
            if m > 0:
                skip = route_cost_counts(n, m, True, "observer_departure")
                bottom = route_cost_counts(n, m, True, "bottom")
                equal((skip["crossings"], len(skip["stop_floors"])),
                      (2 * floors - 2, 2 * floors - 4), "skip global cost counts")
                equal((bottom["crossings"], len(bottom["stop_floors"])),
                      (n + 2 * m, n + 2 * m - 2), "bottom cost counts")
            positions.append((n, m, full, skip, bottom))
        for p in passage_values:
            for d in extra_values:
                s = p + d
                for boundary in boundary_values:
                    bottom_values = []
                    for n, m, full, skip, bottom in positions:
                        for name, ledger, expected in [
                            ("full", full, p + (2 * floors - 3) * s + boundary),
                            ("skip", skip, 2 * p + (2 * floors - 4) * s + boundary),
                            ("bottom", bottom, 2 * p + (n + 2 * m - 2) * s + boundary),
                        ]:
                            if ledger is None:
                                continue
                            COUNTS["crossing_stop_budget_cases"] += 1
                            COUNTS[f"crossing_stop_{name}_cases"] += 1
                            value = ledger_cost(ledger, p, d, boundary)
                            crossings, stops = ledger["crossings"], len(ledger["stop_floors"])
                            equal(value, crossings * p + stops * d + boundary, "additive stop-loss ledger")
                            equal(value, (crossings - stops) * p + stops * s + boundary, "all-in stopping-slot conversion")
                            equal(value, expected, "total-floor cost formula")
                            if name == "bottom":
                                bottom_values.append((n, value))
                    if bottom_values:
                        COUNTS["fixed_floor_bottom_optimization_cases"] += 1
                        largest = max(value for _, value in bottom_values)
                        equal(largest, 2 * p + (2 * floors - 5) * s + boundary, "fixed-F bottom maximum")
                        equal([n for n, value in bottom_values if value == largest], [1], "unique bottom maximum at N=1")

    p, d, boundary = Q(3), Q(10), Q(7)
    full = route_cost_counts(2, 3, False, "observer_departure")
    skip = route_cost_counts(2, 3, True, "observer_departure")
    bottom = route_cost_counts(2, 3, True, "bottom")
    endpoint = route_cost_counts(1, 0, False, "observer_departure")
    maximum_bottom = route_cost_counts(1, 4, True, "bottom")
    baseline = [ledger_cost(ledger, p, d, Q(0)) for ledger in [full, skip, bottom]]
    budgeted = [ledger_cost(ledger, p, d, boundary) for ledger in [full, skip, bottom]]
    equal(baseline, [Q(120), Q(110), Q(84)], "chosen profile baseline ledgers")
    equal(budgeted, [Q(127), Q(117), Q(91)], "chosen profile boundary-inclusive budgets")
    equal(ledger_cost(endpoint, p, d, boundary), Q(23), "two-floor top endpoint")
    equal(ledger_cost(maximum_bottom, p, d, boundary), Q(104), "six-floor maximum bottom budget")
    calibration_s = Q(127, 10)
    calibration_sigma = calibration_s - p
    calibration_boundary = Q(21, 10) + (Q(61, 10) - p) + Q(15, 10)
    equal(calibration_sigma, Q(97, 10), "component-calibration incremental loss")
    equal(calibration_boundary, Q(67, 10), "component-calibration boundary allowance")
    return {
        "model": "W <= m*p+k*d+b+H; s=p+d gives (m-k)*p+k*s+b+H.",
        "scope": "Uniform ideal cost ledger or componentwise upper budgets; not measured elevator performance or an empirical guarantee.",
        "parameter_distinction": "The incremental loss d may include acceleration/deceleration and door-cycle costs. It is not the pure door-open dwell delta used in earlier models, and is not a usable boarding-window length.",
        "boundary_scope": "b covers unallocated start/final motion and terminal opening. If waiting starts at boarding cutoff before departure, also budget any initial unboardable closing/release time.",
        "tested_total_floors": [2, 24],
        "passage_values_seconds": [str(value) for value in passage_values],
        "extra_stop_values_seconds": [str(value) for value in extra_values],
        "boundary_values_seconds": [str(value) for value in boundary_values],
        "global_full_formula": "p+(2*F-3)*s+b, F>=2 and DOWN feasible",
        "global_skip_formula": "2*p+(2*F-4)*s+b, interior observer and F>=3",
        "bottom_skip_formula": "2*p+(N+2*M-2)*s+b, N,M>=1",
        "fixed_F_maximum_bottom_formula": "2*p+(2*F-5)*s+b, attained at N=1,M=F-2",
        "chosen_illustration": {
            "description": "Chosen rounded component budgets, not universal typical limits or measured observations. The common b=7 bounds whatever boundary costs remain; it can be conservative after actual bottom departure and is not claimed minimal.",
            "p_seconds": 3, "d_seconds": 10, "s_seconds": 13, "b_seconds": 7,
            "F": 6, "N": 2, "M": 3,
            "baseline_full_seconds": 120, "baseline_skip_seconds": 110, "baseline_bottom_seconds": 84,
            "boundary_inclusive_full_seconds": 127, "boundary_inclusive_skip_seconds": 117,
            "boundary_inclusive_bottom_seconds": 91,
            "two_floor_full_endpoint_seconds": 23,
            "fixed_six_floor_maximum_bottom_seconds": int(ledger_cost(maximum_bottom, p, d, boundary)),
        },
        "component_calibration": {
            "scope": "Supplied component illustration under a constant motion-run-overhead approximation; not independently certified timing limits.",
            "passage_p_seconds_exact": str(p),
            "all_in_s_seconds_exact": str(calibration_s),
            "incremental_sigma_seconds_exact": str(calibration_sigma),
            "boundary_seconds_exact": str(calibration_boundary),
            "boundary_components": "initial closing 21/10 + (motion reference 61/10 - cruise proxy 3) + final opening 15/10 = 67/10 seconds",
            "constant_overhead_assumption": "The motion reference minus cruise proxy, 31/10 seconds, is reused as a run overhead; this is an explicit approximation, not a guarantee for arbitrary motion profiles.",
            "measurement_endpoint_caveat": "Use the motion, closing, and opening components together only when their measurement endpoints are compatible and do not overlap; otherwise reallocate or remeasure to avoid double counting.",
        },
    }


def holding_budget_checks() -> dict[str, object]:
    for n, m in [(1, 1), (2, 3), (1, 8), (8, 1)]:
        for skip in [False, True]:
            ledger = route_cost_counts(n, m, skip, "observer_departure")
            stops = len(ledger["stop_floors"])
            base = ledger_cost(ledger, Q(3), Q(10), Q(5))
            for per_stop in [Q(0), Q(1, 3), Q(2), Q(10)]:
                # Mixed allocations and saturation check an actual charged-stop
                # list. Holds at the final boarding event are not charged.
                for holds in [[per_stop * Q(index % 3, 2) for index in range(stops)],
                              [per_stop] * stops]:
                    COUNTS["per_stop_holding_cases"] += 1
                    require(all(Q(0) <= hold <= per_stop for hold in holds), "individual stationary hold bounds")
                    actual_total = sum(holds, Q(0))
                    require(base + actual_total <= base + stops * per_stop, "bounded count of bounded holds")
                equal(sum([per_stop] * stops, Q(0)), stops * per_stop, "per-stop holding saturation")
            for total_budget in [Q(0), Q(1, 2), Q(7), Q(100)]:
                for holds in [[total_budget] + [Q(0)] * (stops - 1),
                              [total_budget / stops] * stops,
                              [Q(0)] * (stops - 1) + [total_budget]]:
                    COUNTS["total_holding_budget_cases"] += 1
                    equal(sum(holds, Q(0)), total_budget, "explicit total-hold allocation")
                    equal(base + sum(holds, Q(0)), base + total_budget, "additive holding budget")
    thresholds = [Q(0), Q(1, 3), Q(1), Q(2), Q(25), Q(1000), Q(10**12)]
    for proposed in thresholds:
        COUNTS["arbitrary_finite_hold_witnesses"] += 1
        hold = proposed + 1
        require(Q(115) + hold > proposed, "finite hold defeats proposed total-wait ceiling")
        for per_hold in [Q(1, 4), Q(1), Q(3), Q(10)]:
            COUNTS["repeated_bounded_hold_witnesses"] += 1
            count = proposed // per_hold + 1
            require(count * per_hold > proposed, "unbounded event count defeats per-hold limit")
            require(count >= 1, "positive number of finite holds")
    return {
        "total_budget_rule": "W <= W_base+H_total when all extra holding before boarding sums to at most H_total.",
        "per_stop_rule": "W <= W_base+k*eta for k charged stops with at most eta additional holding at each stop.",
        "finite_hold_witness": "For any proposed bound B, allow one finite hold H=B+1 at an intermediate stop.",
        "repeated_hold_witness": "For fixed eta>0 and threshold B, q=floor(B/eta)+1 holds of length eta produce q*eta>B. A bound on each event alone does not bound their total count.",
        "infinite_wait_scope": "Permanent holding elsewhere, starvation, or permanent capacity denial can define a trajectory with no eligible boarding time. Finite sampled witnesses do not prove an infinite trajectory by testing.",
        "counting_scope": "Only holds before boarding are charged. A subsequent target-floor dwell is not part of waiting.",
    }


def flight_boundary_checks() -> dict[str, object]:
    """Pure constant-acceleration model; no empirical speed/door guarantees."""
    speeds = [Q(1), Q(3, 2), Q(2), Q(3)]
    accelerations = [Q(1, 2), Q(1), Q(3, 2), Q(2)]
    for speed in speeds:
        for acceleration in accelerations:
            transition_distance = speed * speed / acceleration
            distances = {Q(1, 4), Q(1), Q(3), Q(10), Q(50)}
            distances.update(ratio * transition_distance for ratio in
                             [Q(1, 16), Q(1, 4), Q(1, 2), Q(1), Q(2), Q(4), Q(16)])
            for distance in distances:
                COUNTS["flight_budget_cases"] += 1
                cruise_budget = distance / speed + speed / acceleration
                triangular_time_squared = 4 * distance / acceleration
                # Both sides being nonnegative, the exact square comparison
                # avoids floating-point square roots even for irrational times.
                equal(cruise_budget**2 - triangular_time_squared,
                      (distance / speed - speed / acceleration)**2,
                      "triangular flight AM-GM square identity")
                require(cruise_budget**2 >= triangular_time_squared, "triangular flight bounded by cruise budget")
                if distance <= transition_distance:
                    COUNTS["triangular_flight_cases"] += 1
                else:
                    COUNTS["cruise_reaching_flight_cases"] += 1
                if distance == transition_distance:
                    equal(cruise_budget, 2 * speed / acceleration, "flight branches meet at threshold")

    for n, m, skip, origin in [(1, 0, False, "observer_departure"),
                               (2, 3, False, "observer_departure"),
                               (2, 3, True, "observer_departure"),
                               (2, 3, True, "bottom")]:
        ledger = route_cost_counts(n, m, skip, origin)
        crossings, stops = ledger["crossings"], len(ledger["stop_floors"])
        for floor_height in [Q(1, 2), Q(3), Q(5)]:
            for speed in [Q(1), Q(2)]:
                for acceleration in [Q(1, 2), Q(2)]:
                    for door_cycle in [Q(0), Q(5)]:
                        for final_opening in [Q(0), Q(1)]:
                            COUNTS["physical_boundary_aggregation_cases"] += 1
                            distances = [steps * floor_height for steps in ledger["run_floor_counts"]]
                            movement_budget = sum((distance / speed + speed / acceleration for distance in distances), Q(0))
                            total_budget = movement_budget + stops * door_cycle + final_opening
                            p = floor_height / speed
                            d = speed / acceleration + door_cycle
                            boundary = speed / acceleration + final_opening
                            equal(total_budget, crossings * p + stops * d + boundary,
                                  "k+1 motion runs require one extra boundary allowance")
                            equal(total_budget, ledger_cost(ledger, p, d, boundary),
                                  "physical run budget agrees with cost ledger")
                            if all(distance >= speed * speed / acceleration for distance in distances):
                                COUNTS["all_runs_reach_cruise_cases"] += 1
                            else:
                                COUNTS["some_runs_triangular_cases"] += 1
    return {
        "assumptions": "Ideal symmetric constant acceleration magnitude a>0, speed cap v>0, stationary endpoints for each motion run, no jerk limit; prescribed intermediate door cycles and terminal opening delay.",
        "flight_formula": "T(x)=2*sqrt(x/a) for x<=v^2/a; T(x)=x/v+v/a otherwise.",
        "upper_bound_identity": "(x/v+v/a)^2-4*x/a=(x/v-v/a)^2>=0, so the cruise expression also bounds triangular flights.",
        "allocation": "p=ell/v; d=v/a+doorCycle; b=v/a+finalDoorOpen.",
        "boundary_reason": "k intermediate stops create k+1 stationary-endpoint motion runs. The extra v/a belongs in b, not in a fictitious extra intermediate stop.",
        "exactness": "The sum is exact in this ideal model if every run reaches cruise speed; it is conservative when some runs are triangular.",
        "boarding_cutoff_caveat": "The allocation starts at actual departure. If a passenger becomes unable to board earlier during door closing, add that initial unboardable closing/release delay to b.",
        "empirical_scope": "These algebraic checks certify neither actual building timing nor controller, acceleration, door, or holding limits.",
    }


def clock_examples() -> dict[str, object]:
    with localcontext() as context:
        context.prec = 60
        c = Decimal(299792458)
        g = Decimal("9.80665")
        height = Decimal(30)
        speed = Decimal(2)
        duration = Decimal(60)
        special_exact = duration * ((1 - speed * speed / (c * c)).sqrt() - 1)
        special_first_order = -duration * speed * speed / (2 * c * c)
        gravitational_first_order = duration * g * height / (c * c)
        combined_first_order = gravitational_first_order + special_first_order
        # Idealized closed trip: constant speed up, instant reversal, same speed
        # down. Its mean height is H/2 and its total duration is 2H/v.
        trip_duration = 2 * height / speed
        trip_average_height = height / 2
        trip_gravity = trip_duration * g * trip_average_height / (c * c)
        trip_motion = -trip_duration * speed * speed / (2 * c * c)
        trip_net = trip_gravity + trip_motion
        require(special_exact < 0, "moving clock loses proper time")
        require(gravitational_first_order > 0, "higher stationary clock gains time")
        require(abs(special_exact - special_first_order) < Decimal("1e-30"), "small-speed expansion accuracy")
        physics = {
            "c_m_per_s": str(c),
            "assumed_g_m_per_s_squared": str(g),
            "duration_seconds": str(duration),
            "illustrative_speed_m_per_s": str(speed),
            "illustrative_height_difference_m": str(height),
            "special_relativistic_moving_clock_minus_reference_seconds": format(special_exact, ".12E"),
            "special_relativistic_first_order_seconds": format(special_first_order, ".12E"),
            "gravitational_stationary_high_clock_minus_low_seconds_first_order": format(gravitational_first_order, ".12E"),
            "gravitational_stationary_difference_picoseconds_first_order": format(gravitational_first_order * Decimal("1e12"), ".12f"),
            "special_relativistic_difference_femtoseconds": format(special_exact * Decimal("1e15"), ".12f"),
            "combined_constant_height_speed_seconds_first_order": format(combined_first_order, ".12E"),
            "closed_triangular_path": {
                "maximum_height_m": str(height),
                "speed_m_per_s": str(speed),
                "duration_seconds": str(trip_duration),
                "average_height_m": str(trip_average_height),
                "gravity_seconds_first_order": format(trip_gravity, ".12E"),
                "motion_seconds_first_order": format(trip_motion, ".12E"),
                "net_seconds_first_order": format(trip_net, ".12E"),
                "gravity_femtoseconds_first_order": format(trip_gravity * Decimal("1e15"), ".11f"),
                "motion_femtoseconds_first_order": format(trip_motion * Decimal("1e15"), ".11f"),
                "net_femtoseconds_first_order": format(trip_net * Decimal("1e15"), ".11f"),
                "assumptions": "Ideal constant-speed up/down path with instantaneous reversal, no dwells, weak uniform gravity and first-order clock correction relative to a stationary clock at z=0.",
            },
            "scope": "Illustrative clock comparisons, not empirical elevator measurements. The gravitational and combined expressions use a weak-field first-order model; a real trajectory requires time integration.",
        }
    kappa = Q(1, 50)
    perception = {
        "model": "alpha(t)=1+kappa*t; perceived_duration(W)=W+kappa*W^2/2",
        "kappa_per_second": str(kappa),
        "scope": "A stipulated perception model, not a measured psychological law or a relativistic effect.",
        "examples": [
            {"clock_seconds": seconds, "perceived_seconds": exact_number(Q(seconds) + kappa * seconds * seconds / 2)}
            for seconds in (30, 43, 60, 75, 80)
        ],
    }
    return {"relativity": physics, "perceived_time": perception}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    exhaust_routes()
    example = worked_example()
    queue = queue_checks()
    multiple_cars = multiple_car_checks()
    skip_upward_observer = skip_upward_observer_checks()
    crossing_stop_budgets = crossing_stop_budget_checks()
    holding_budgets = holding_budget_checks()
    flight_boundaries = flight_boundary_checks()
    clocks = clock_examples()
    result = {
        "title": "Time Series of Elevators: independent exact verification",
        "byline": "Dom the Developer",
        "status": "passed",
        "method": "Integer-floor route enumeration; Fraction-based event, window, distribution and FIFO checks; Decimal clock illustrations.",
        "scope": "Finite reproducibility checks. General guarantees require the stated mathematical assumptions and proofs.",
        "ranges": {"N": [0, 20], "M": [0, 20], "travel_seconds": [1, 4], "dwell_seconds": [0, 4], "excluded": "N=M=0"},
        "boarding_boundary_convention": "Doors open on [event,event+dwell); an instantaneous event is immediately serviceable at its exact time.",
        "counts": dict(sorted(COUNTS.items())),
        "worked_example": example,
        "fifo": queue,
        "multiple_cars": multiple_cars,
        "skip_upward_observer": skip_upward_observer,
        "crossing_stop_budgets": crossing_stop_budgets,
        "holding_budgets": holding_budgets,
        "flight_boundaries": flight_boundaries,
        **clocks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "passed", "counts": result["counts"], "output": str(args.output)}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
