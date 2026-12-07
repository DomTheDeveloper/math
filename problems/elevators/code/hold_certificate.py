#!/usr/bin/env python3
"""Exact finite-route holding certificates and independent checks.

By Dom the Developer. Standard library only; all times are rational seconds.
Run ``python3 code/hold_certificate.py`` to regenerate certificate artifacts,
or add ``--check code/certificate_example.json`` to inspect an instance.

Events are numbered 1..n. At state r (0..n), event r has served its queue.
Hold h[r] is AFTER that service; h[0] is an optional initial hold. An opening
at k is delayed by h[0]+...+h[k-1], never h[k]. A final hold h[n] is irrelevant
to these passengers. Direction is the eligible departing direction.

Event quotas are guaranteed to their floor/direction FIFO queues, including
unlisted people ahead. Ranks are distinct within an initial queue. All people
are waiting at time zero. Quotas are service assumptions, not car capacities.
Normal leg bounds include all costs outside discretionary holds. This is a
mathematical prototype, not a deployed or physically verified controller.

Offline checks are exact for the upper-cost route. The online guard credits
measured earlier arrival and assumes zero further discretionary holds; repeated
enforcement preserves feasibility. Faster-leg credit is a Python extension of
the static Lean instance. Uncontrolled overruns are assumption violations.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import random
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

Q = Fraction
COUNTS: Counter[str] = Counter()


class InvalidInstance(ValueError):
    """An ill-formed route, reservation, time or index."""


class AssumptionViolation(ValueError):
    """An observed normal leg exceeds its declared bound."""


def rational(value: Any, label: str = "time") -> Q:
    if isinstance(value, bool) or not isinstance(value, (int, str, Q)):
        raise InvalidInstance(f"{label}: use an integer or rational string")
    try:
        return Q(value)
    except (ValueError, ZeroDivisionError) as error:
        raise InvalidInstance(f"{label}: invalid finite rational") from error


def integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise InvalidInstance(f"{label}: expected an integer")
    return value


def encode(value: Any) -> Any:
    if isinstance(value, Q):
        return value.numerator if value.denominator == 1 else str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


@dataclass(frozen=True)
class Event:
    floor: int
    direction: int
    normal_upper: Q
    quota: int


@dataclass(frozen=True)
class Passenger:
    name: str
    floor: int
    direction: int
    rank: int
    deadline: Q
    reserved_event: int | None = None


@dataclass(frozen=True)
class Reservation:
    passenger: Passenger
    event: int
    normal_prefix: Q


@dataclass(frozen=True)
class Model:
    events: tuple[Event, ...]
    passengers: tuple[Passenger, ...]
    reservations: tuple[Reservation, ...]
    normal_prefixes: tuple[Q, ...]
    initial_floor: int | None = None


def compile_model(events: tuple[Event, ...], passengers: tuple[Passenger, ...],
                  initial_floor: int | None = None) -> Model:
    """Validate structure and reserve the first quota-covered eligible visit."""
    if initial_floor is not None:
        integer(initial_floor, "initial_floor")
    for event in events:
        integer(event.floor, "event floor")
    prefix = [Q(0)]
    for index, event in enumerate(events, 1):
        integer(event.floor, f"event {index} floor")
        integer(event.direction, f"event {index} direction")
        integer(event.quota, f"event {index} quota")
        if event.direction not in (-1, 1) or event.quota < 0:
            raise InvalidInstance(f"event {index}: direction must be +/-1; quota >= 0")
        cost = rational(event.normal_upper, f"event {index} normal_upper")
        if cost < 0:
            raise InvalidInstance(f"event {index}: negative normal upper cost")
        if index < len(events):
            next_floor = events[index].floor
            if (next_floor - event.floor) * event.direction <= 0:
                raise InvalidInstance(f"event {index}: direction disagrees with next opening")
        prefix.append(prefix[-1] + cost)
    names: set[str] = set()
    ranks: set[tuple[int, int, int]] = set()
    reservations: list[Reservation] = []
    for person in passengers:
        if not isinstance(person.name, str) or not person.name or person.name in names:
            raise InvalidInstance("passenger names must be nonempty and unique")
        names.add(person.name)
        integer(person.floor, "passenger floor")
        integer(person.direction, "passenger direction")
        integer(person.rank, "passenger FIFO rank")
        deadline = rational(person.deadline, "passenger deadline")
        person = Passenger(person.name, person.floor, person.direction, person.rank,
                           deadline, person.reserved_event)
        if person.direction not in (-1, 1) or person.rank < 1 or deadline < 0:
            raise InvalidInstance(f"{person.name}: invalid direction, rank or deadline")
        key = (person.floor, person.direction, person.rank)
        if key in ranks:
            raise InvalidInstance("two passengers cannot reserve the same FIFO rank")
        ranks.add(key)
        covered, first = 0, None
        for index, event in enumerate(events, 1):
            if (event.floor, event.direction) == (person.floor, person.direction):
                covered += event.quota
                if covered >= person.rank:
                    first = index
                    break
        if first is None:
            raise InvalidInstance(f"{person.name}: insufficient quota at eligible visits")
        if person.reserved_event is not None:
            claimed = integer(person.reserved_event, "reserved_event")
            if not 1 <= claimed <= len(events):
                raise InvalidInstance(f"{person.name}: reserved event outside route")
            claimed_event = events[claimed - 1]
            if (claimed_event.floor, claimed_event.direction) != (person.floor, person.direction):
                raise InvalidInstance(f"{person.name}: reserved event has wrong floor/direction")
            if claimed != first:
                raise InvalidInstance(f"{person.name}: reserved event is not first guaranteed visit")
        reservations.append(Reservation(person, first, prefix[first]))
    normalized_events = tuple(Event(e.floor, e.direction, rational(e.normal_upper), e.quota) for e in events)
    return Model(normalized_events, tuple(r.passenger for r in reservations),
                 tuple(reservations), tuple(prefix), initial_floor)


def validate_holds(model: Model, holds: tuple[Q, ...]) -> None:
    if len(holds) != len(model.events) + 1:
        raise InvalidInstance("holds_after must have n+1 entries indexed 0..n")
    for hold in holds:
        if rational(hold, "hold") < 0:
            raise InvalidInstance("a hold cannot be negative")


def validate_observed(model: Model, observed: tuple[Q, ...]) -> None:
    if len(observed) != len(model.events):
        raise InvalidInstance("observed_normal must have n entries")
    for index, (cost, event) in enumerate(zip(observed, model.events), 1):
        cost = rational(cost, "observed normal leg")
        if cost < 0:
            raise InvalidInstance("an observed duration cannot be negative")
        if cost > event.normal_upper:
            raise AssumptionViolation(f"normal bound exceeded on leg {index}")


def parse_instance(data: dict[str, Any]) -> tuple[Model, tuple[Q, ...], tuple[Q, ...]]:
    if "instance" in data:
        data = data["instance"]
    events = tuple(Event(integer(e["floor"], "floor"), integer(e["direction"], "direction"),
                         rational(e["normal_upper"], "normal_upper"),
                         integer(e["quota"], "quota")) for e in data["events"])
    people = tuple(Passenger(p["name"], integer(p["floor"], "floor"),
                             integer(p["direction"], "direction"),
                             integer(p["rank"], "rank"), rational(p["deadline"], "deadline"),
                             p.get("reserved_event")) for p in data.get("passengers", []))
    model = compile_model(events, people, data.get("initial_floor"))
    holds = tuple(rational(h, "hold") for h in data.get("holds_after", [0] * (len(events) + 1)))
    observed = tuple(rational(t, "observed normal leg") for t in data.get(
        "observed_normal", [event.normal_upper for event in events]))
    validate_holds(model, holds)
    validate_observed(model, observed)
    return model, holds, observed


def guard(model: Model, current_event: int, elapsed: Q) -> dict[str, Any]:
    """Additional hold admissible now, with remaining normal legs at their bounds.

    Previously served passengers are outside this local guard. The trace checker
    separately verifies their deadlines. A negative limit is INFEASIBLE, not zero.
    """
    integer(current_event, "current_event")
    elapsed = rational(elapsed, "elapsed")
    if not 0 <= current_event <= len(model.events) or elapsed < 0:
        raise InvalidInstance("invalid current event or elapsed time")
    slacks = []
    for reservation in model.reservations:
        if reservation.event > current_event:
            future = reservation.normal_prefix - model.normal_prefixes[current_event]
            slacks.append({"passenger": reservation.passenger.name,
                           "boarding_event": reservation.event,
                           "remaining_normal_upper": future,
                           "deadline": reservation.passenger.deadline,
                           "slack": reservation.passenger.deadline - elapsed - future})
    if not slacks:
        return {"status": "unbounded", "maximum_safe_additional_hold": None,
                "limiting_passenger": None, "outstanding": []}
    limiting = min(slacks, key=lambda item: (item["slack"], item["boarding_event"], item["passenger"]))
    limit = limiting["slack"]
    return {"status": "feasible" if limit >= 0 else "infeasible",
            "maximum_safe_additional_hold": limit,
            "limiting_passenger": limiting["passenger"], "outstanding": slacks}


def hold_allowed(decision: dict[str, Any], hold: Q) -> bool:
    hold = rational(hold, "hold")
    if hold < 0:
        raise InvalidInstance("a hold cannot be negative")
    maximum = decision["maximum_safe_additional_hold"]
    return decision["status"] != "infeasible" and (maximum is None or hold <= maximum)


def _queue_tickets(passengers: tuple[Passenger, ...]) -> dict[tuple[int, int], list[str | None]]:
    """Independent oracle: explicitly place each person and unseen predecessors."""
    queues: dict[tuple[int, int], list[str | None]] = {}
    for person in passengers:
        key = (person.floor, person.direction)
        queue = queues.setdefault(key, [])
        queue.extend([None] * max(0, person.rank - len(queue)))
        queue[person.rank - 1] = person.name
    return queues


def direct_trace(events: tuple[Event, ...], passengers: tuple[Passenger, ...],
                 normal: tuple[Q, ...], holds: tuple[Q, ...]) -> dict[str, Any]:
    """Step-by-step FIFO oracle; does not use reservations or prefix formulas."""
    queues = _queue_tickets(passengers)
    deadlines = {p.name: p.deadline for p in passengers}
    clock = holds[0]
    openings, services = [], []
    for index, (event, cost) in enumerate(zip(events, normal), 1):
        clock += cost
        boarding = []
        queue = queues.get((event.floor, event.direction), [])
        for _ in range(min(event.quota, len(queue))):
            name = queue.pop(0)
            if name is not None:
                boarding.append(name)
                services.append({"passenger": name, "boarding_event": index,
                                 "time": clock, "deadline": deadlines[name],
                                 "deadline_met": clock <= deadlines[name]})
        openings.append({"event": index, "floor": event.floor, "direction": event.direction,
                         "opening_time": clock, "boarded": sorted(boarding),
                         "hold_after": holds[index]})
        clock += holds[index]
    services.sort(key=lambda item: (item["boarding_event"], item["passenger"]))
    failed = next((item for item in services if not item["deadline_met"]), None)
    unserved = sorted(name for queue in queues.values() for name in queue if name is not None)
    return {"openings": openings, "services": services, "first_failed_deadline": failed,
            "unserved": unserved, "finish_including_final_hold": clock,
            "all_deadlines_met": failed is None and not unserved}


def prefix_certificate(model: Model, holds: tuple[Q, ...]) -> dict[str, Any]:
    """Check every passenger's own hold prefix, with an upper-cost witness."""
    holds = tuple(rational(h, "hold") for h in holds)
    validate_holds(model, holds)
    hold_prefix = [Q(0)]
    for hold in holds:
        hold_prefix.append(hold_prefix[-1] + hold)
    checks = []
    for reservation in sorted(model.reservations, key=lambda r: (r.event, r.passenger.name)):
        added = hold_prefix[reservation.event]
        bound = reservation.normal_prefix + added
        checks.append({"passenger": reservation.passenger.name,
                       "boarding_event": reservation.event,
                       "normal_upper_prefix": reservation.normal_prefix,
                       "hold_prefix": added, "service_upper_bound": bound,
                       "deadline": reservation.passenger.deadline,
                       "deadline_met": bound <= reservation.passenger.deadline})
    failed = next((item for item in checks if not item["deadline_met"]), None)
    upper_trace = direct_trace(model.events, model.passengers,
                               tuple(e.normal_upper for e in model.events), holds)
    witness = None if failed is None else {
        **failed, "excess": failed["service_upper_bound"] - failed["deadline"],
        "witness_kind": "all normal legs at their declared upper bounds",
        "trace_service_time": next(s["time"] for s in upper_trace["services"]
                                   if s["passenger"] == failed["passenger"])}
    return {"certified": failed is None,
            "baseline_feasible": all(r.normal_prefix <= r.passenger.deadline for r in model.reservations),
            "checks": checks, "first_failed_deadline": witness,
            "upper_bound_trace": upper_trace}


def online_certificate(model: Model, holds: tuple[Q, ...],
                       observed: tuple[Q, ...]) -> dict[str, Any]:
    """Enforce the guard at every decision, using observed elapsed time."""
    holds = tuple(rational(h, "hold") for h in holds)
    observed = tuple(rational(t, "observed normal leg") for t in observed)
    validate_holds(model, holds)
    validate_observed(model, observed)
    clock, first_failure = Q(0), None
    decisions = []
    for current in range(len(model.events) + 1):
        if current:
            clock += observed[current - 1]
        decision = guard(model, current, clock)
        allowed = hold_allowed(decision, holds[current])
        decisions.append({"after_event": current, "elapsed": clock,
                          "proposed_hold": holds[current], "allowed": allowed, **decision})
        if not allowed and first_failure is None:
            offenders = sorted((item for item in decision["outstanding"]
                                if item["slack"] < holds[current]),
                               key=lambda item: (item["boarding_event"], item["passenger"]))
            first = offenders[0]
            first_failure = {"after_event": current, "passenger": first["passenger"],
                             "boarding_event": first["boarding_event"],
                             "proposed_hold": holds[current],
                             "maximum_safe_additional_hold": decision["maximum_safe_additional_hold"],
                             "possible_service_time": clock + holds[current] + first["remaining_normal_upper"],
                             "deadline": first["deadline"],
                             "witness_kind": "observed past; future normal legs at upper bounds; no further holds"}
        clock += holds[current]
    trace = direct_trace(model.events, model.passengers, observed, holds)
    return {"all_guards_accepted": first_failure is None,
            "first_rejected_decision": first_failure, "decisions": decisions,
            "observed_trace": trace}


def evaluate(model: Model, holds: tuple[Q, ...], observed: tuple[Q, ...]) -> dict[str, Any]:
    return {"offline_upper_bound_certificate": prefix_certificate(model, holds),
            "online_observation_certificate": online_certificate(model, holds, observed)}


def instance_json(model: Model, holds: tuple[Q, ...], observed: tuple[Q, ...]) -> dict[str, Any]:
    return {"initial_floor": model.initial_floor,
            "events": [{"floor": e.floor, "direction": e.direction,
                        "normal_upper": e.normal_upper, "quota": e.quota} for e in model.events],
            "passengers": [{"name": r.passenger.name, "floor": r.passenger.floor,
                            "direction": r.passenger.direction, "rank": r.passenger.rank,
                            "deadline": r.passenger.deadline, "reserved_event": r.event}
                           for r in model.reservations],
            "holds_after": holds, "observed_normal": observed}


def same(actual: Any, expected: Any, label: str) -> None:
    COUNTS["assertions"] += 1
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")


def rejects(action: Any, label: str, kind: type[Exception] = InvalidInstance) -> None:
    COUNTS["invalid_or_violated_inputs"] += 1
    try:
        action()
    except kind:
        same(True, True, label)
    else:
        same(False, True, label)


def direct_future_allowed(model: Model, current: int, elapsed: Q, proposed: Q) -> bool:
    """Oracle restarts a concrete queue walk at a decision, not a prefix formula."""
    queues = _queue_tickets(model.passengers)
    deadlines = {p.name: p.deadline for p in model.passengers}
    clock = elapsed + proposed
    for index, event in enumerate(model.events, 1):
        if index > current:
            clock += event.normal_upper
        queue = queues.get((event.floor, event.direction), [])
        for _ in range(min(event.quota, len(queue))):
            person = queue.pop(0)
            if person is not None and index > current and clock > deadlines[person]:
                return False
    return True


def _walks(length: int, prefix: tuple[int, ...] = (1,)) -> Any:
    if length == 0:
        yield prefix[1:]
    else:
        for step in (-1, 1):
            following = prefix[-1] + step
            if 0 <= following <= 2:
                yield from _walks(length - 1, prefix + (following,))


def test_fifo_reservations() -> None:
    for length in range(1, 6):
        for floors in _walks(length):
            for last in (-1, 1):
                if not 0 <= floors[-1] + last <= 2:
                    continue
                directions = tuple((b > a) * 2 - 1 for a, b in zip(floors, floors[1:])) + (last,)
                for quotas in itertools.product(range(3), repeat=length):
                    events = tuple(Event(f, d, Q(1), c) for f, d, c in zip(floors, directions, quotas))
                    totals: Counter[tuple[int, int]] = Counter()
                    for e in events:
                        totals[e.floor, e.direction] += e.quota
                    people = tuple(Passenger(f"q{f}_{d}_{r}", f, d, r, Q(100))
                                   for (f, d), count in sorted(totals.items())
                                   for r in range(1, count + 1))
                    model = compile_model(events, people, 1)
                    zero = (Q(0),) * (length + 1)
                    oracle = direct_trace(events, people, (Q(1),) * length, zero)
                    assigned = {r.passenger.name: r.event for r in model.reservations}
                    expected = {s["passenger"]: s["boarding_event"] for s in oracle["services"]}
                    same(assigned, expected, "quota assignments versus explicit FIFO tickets")
                    same(oracle["unserved"], [], "every reserved ticket is served")
                    COUNTS["exhaustive_quota_routes"] += 1
                    COUNTS["fifo_passenger_reservations"] += len(people)
                    for floor, direction in itertools.product(range(3), (-1, 1)):
                        person = Passenger("overflow", floor, direction, totals[floor, direction] + 1, Q(100))
                        rejects(lambda e=events, p=person: compile_model(e, (p,), 1), "insufficient eligible quota")


def small_events(costs: tuple[int, ...]) -> tuple[Event, ...]:
    floors, directions, quotas = (1, 2, 1), (1, -1, -1), (2, 1, 2)
    return tuple(Event(floors[i], directions[i], Q(cost), quotas[i]) for i, cost in enumerate(costs))


def small_people(events: tuple[Event, ...], offsets: tuple[int, int]) -> tuple[Passenger, ...] | None:
    last = events[-1]
    first_due = events[0].normal_upper + offsets[0]
    last_due = sum((e.normal_upper for e in events), Q(0)) + offsets[1]
    if min(first_due, last_due) < 0:
        return None
    return (Passenger("early", events[0].floor, events[0].direction, 1, first_due),
            Passenger("late", last.floor, last.direction, 2 if len(events) != 2 else 1, last_due))


def verify_plan_against_trace(model: Model, holds: tuple[Q, ...]) -> None:
    checked = prefix_certificate(model, holds)
    oracle = checked["upper_bound_trace"]
    same(checked["certified"], oracle["all_deadlines_met"], "prefix decision versus direct upper trace")
    same([(x["passenger"], x["boarding_event"], x["service_upper_bound"]) for x in checked["checks"]],
         [(x["passenger"], x["boarding_event"], x["time"]) for x in oracle["services"]],
         "every prefix bound equals independent service time")
    first = checked["first_failed_deadline"]
    oracle_first = oracle["first_failed_deadline"]
    same(None if first is None else (first["passenger"], first["boarding_event"]),
         None if oracle_first is None else (oracle_first["passenger"], oracle_first["boarding_event"]),
         "first deadline counterexample")
    online = online_certificate(model, holds, tuple(e.normal_upper for e in model.events))
    same(online["all_guards_accepted"], checked["certified"], "guard sequence equivalent at upper costs")


def test_exhaustive_prefixes_and_guards() -> None:
    for length in range(1, 4):
        for costs in itertools.product(range(3), repeat=length):
            events = small_events(costs)
            for offsets in itertools.product((-1, 0, 1, 3), repeat=2):
                people = small_people(events, offsets)
                if people is None:
                    continue
                model = compile_model(events, people, 0)
                for raw_holds in itertools.product(range(3), repeat=length + 1):
                    holds = tuple(map(Q, raw_holds))
                    verify_plan_against_trace(model, holds)
                    COUNTS["exhaustive_hold_plans"] += 1
                for current in range(length + 1):
                    for elapsed in range(sum(costs) + 5):
                        decision = guard(model, current, Q(elapsed))
                        maximum = decision["maximum_safe_additional_hold"]
                        proposals = {Q(0), Q(1), Q(2), Q(3)}
                        if maximum is not None and maximum >= 0:
                            proposals.update((maximum, maximum + Q(1, 2)))
                            if maximum >= Q(1, 2):
                                proposals.add(maximum - Q(1, 2))
                        for proposed in proposals:
                            same(hold_allowed(decision, proposed),
                                 direct_future_allowed(model, current, Q(elapsed), proposed),
                                 "local guard versus direct remaining queue walk")
                            COUNTS["exhaustive_guard_proposals"] += 1
                        COUNTS["exhaustive_guard_states"] += 1


def test_bounded_observations() -> None:
    for length in range(1, 4):
        for costs in itertools.product((1, 2), repeat=length):
            events = small_events(costs)
            for offsets in itertools.product((0, 2), repeat=2):
                people = small_people(events, offsets)
                assert people is not None
                model = compile_model(events, people, 0)
                for raw_holds in itertools.product(range(2), repeat=length + 1):
                    holds = tuple(map(Q, raw_holds))
                    offline = prefix_certificate(model, holds)
                    upper = offline["upper_bound_trace"]
                    for raw_observed in itertools.product(*(range(c + 1) for c in costs)):
                        observed = tuple(map(Q, raw_observed))
                        online = online_certificate(model, holds, observed)
                        actual = online["observed_trace"]
                        same(all(a["opening_time"] <= b["opening_time"]
                                 for a, b in zip(actual["openings"], upper["openings"])),
                             True, "componentwise leg bounds imply trace domination")
                        same(not offline["certified"] or actual["all_deadlines_met"],
                             True, "offline certificate refines to bounded actual trace")
                        same(not online["all_guards_accepted"] or actual["all_deadlines_met"],
                             True, "measured-elapsed guard preserves actual deadlines")
                        COUNTS["exhaustive_bounded_actual_traces"] += 1
                        if online["all_guards_accepted"] and not offline["certified"]:
                            COUNTS["observed_credit_acceptances"] += 1


def test_seeded_rational_routes() -> None:
    rng = random.Random(20261206)
    for trial in range(1000):
        length = rng.randrange(4, 21)
        floors, position = [], 0
        for _ in range(length):
            choices = [step for step in (-1, 1) if -3 <= position + step <= 3]
            position += rng.choice(choices)
            floors.append(position)
        last = rng.choice([d for d in (-1, 1) if -3 <= floors[-1] + d <= 3])
        directions = [(b > a) * 2 - 1 for a, b in zip(floors, floors[1:])] + [last]
        quotas = [rng.randrange(4) for _ in floors]
        quotas[0] = max(1, quotas[0])
        events = tuple(Event(f, d, Q(rng.randrange(31), rng.randrange(1, 5)), c)
                       for f, d, c in zip(floors, directions, quotas))
        totals: Counter[tuple[int, int]] = Counter()
        for e in events:
            totals[e.floor, e.direction] += e.quota
        tickets = [(f, d, rank) for (f, d), count in sorted(totals.items())
                   for rank in range(1, count + 1)]
        selected = rng.sample(tickets, min(len(tickets), rng.randrange(1, 9)))
        prototypes = tuple(Passenger(f"p{i}", f, d, rank, Q(100000))
                           for i, (f, d, rank) in enumerate(selected))
        no_hold = (Q(0),) * (length + 1)
        normal = tuple(e.normal_upper for e in events)
        oracle = direct_trace(events, prototypes, normal, no_hold)
        baseline = {s["passenger"]: s["time"] for s in oracle["services"]}
        people = tuple(Passenger(p.name, p.floor, p.direction, p.rank,
                                 max(Q(0), baseline[p.name] + Q(rng.randrange(-10, 41), rng.randrange(1, 5))))
                       for p in prototypes)
        model = compile_model(events, people, 0)
        holds = tuple(Q(rng.randrange(7), rng.randrange(1, 5)) for _ in range(length + 1))
        observed = tuple(e.normal_upper * Q(rng.randrange(5), 4) for e in events)
        verify_plan_against_trace(model, holds)
        online = online_certificate(model, holds, observed)
        same(not online["all_guards_accepted"] or online["observed_trace"]["all_deadlines_met"],
             True, "rational actual trace respects accepted guards")
        for decision in online["decisions"]:
            for proposed in (Q(0), decision["proposed_hold"], Q(17, 3)):
                same(hold_allowed(decision, proposed),
                     direct_future_allowed(model, decision["after_event"], decision["elapsed"], proposed),
                     "rational guard checked by FIFO future simulation")
                COUNTS["seeded_guard_proposals"] += 1
        COUNTS["seeded_rational_routes"] += 1


def six_floor_model() -> Model:
    floors = (-1, -2, -1, 0, 1, 2, 3, 2, 1, 0)
    directions = (-1, 1, 1, 1, 1, 1, -1, -1, -1, -1)
    events = tuple(Event(f, d, Q(10 if i == 0 else 13), 1)
                   for i, (f, d) in enumerate(zip(floors, directions)))
    people = (Passenger("A", -2, 1, 1, Q(33), 2), Passenger("B", 0, -1, 1, Q(157), 10))
    return compile_model(events, people, 0)


def pair_holds(first: Q, seventh: Q) -> tuple[Q, ...]:
    values = [Q(0)] * 11
    values[1], values[7] = first, seventh
    return tuple(values)


def test_examples_and_invalid_inputs() -> dict[str, Any]:
    model = six_floor_model()
    normal = tuple(e.normal_upper for e in model.events)
    accepted = pair_holds(Q(10), Q(20))
    example = evaluate(model, accepted, normal)
    offline = example["offline_upper_bound_certificate"]
    same([(r.event, r.normal_prefix) for r in model.reservations], [(2, Q(23)), (10, Q(127))], "six-floor baselines")
    same([(s["passenger"], s["time"]) for s in offline["upper_bound_trace"]["services"]],
         [("A", Q(33)), ("B", Q(157))], "six-floor exact arrivals")
    same(offline["certified"], True, "shared envelope accepts 30 seconds")
    same(guard(model, 1, Q(10))["maximum_safe_additional_hold"], Q(10), "first guard")
    same(guard(model, 7, Q(98))["maximum_safe_additional_hold"], Q(20), "later released guard")
    negative = []
    for x, y, name, arrival in ((11, 0, "A", 34), (10, 21, "B", 158)):
        report = prefix_certificate(model, pair_holds(Q(x), Q(y)))
        witness = report["first_failed_deadline"]
        same((witness["passenger"], witness["trace_service_time"]), (name, Q(arrival)), "explicit violating hold")
        negative.append({"x": x, "y": y, "witness": witness})
    faster = (Q(6),) + normal[1:]
    credited = evaluate(model, pair_holds(Q(14), Q(20)), faster)
    same(credited["offline_upper_bound_certificate"]["certified"], False, "static checker cannot presume faster first leg")
    same(credited["online_observation_certificate"]["all_guards_accepted"], True, "observed four-second credit")
    same([s["time"] for s in credited["online_observation_certificate"]["observed_trace"]["services"]],
         [Q(33), Q(157)], "credited trace meets original deadlines")
    same(guard(model, 1, Q(6))["maximum_safe_additional_hold"], Q(14), "credit increases current limit")
    empty = compile_model((), ())
    same(guard(empty, 0, Q(0))["maximum_safe_additional_hold"], None, "empty is unbounded")
    same(prefix_certificate(empty, (Q(10**100),))["certified"], True, "empty admits arbitrary finite hold")
    impossible = compile_model((Event(1, 1, Q(2), 1),), (Passenger("late", 1, 1, 1, Q(1)),))
    impossible_guard = guard(impossible, 0, Q(0))
    same(impossible_guard["maximum_safe_additional_hold"], Q(-1), "negative baseline slack is retained")
    same(hold_allowed(impossible_guard, Q(0)), False, "saturating subtraction would wrongly accept zero")
    same(prefix_certificate(impossible, (Q(0), Q(0)))["baseline_feasible"], False, "infeasible baseline rejected")
    same(guard(model, 1, Q(21))["status"], "infeasible", "overspent observed state")
    same(hold_allowed(guard(model, 1, Q(21)), Q(0)), False, "overspent zero hold rejected")
    invalid = [
        ("negative normal bound", lambda: compile_model((Event(1, 1, Q(-1), 1),), ())),
        ("negative quota", lambda: compile_model((Event(1, 1, Q(1), -1),), ())),
        ("fractional quota", lambda: compile_model((Event(1, 1, Q(1), Q(1, 2)),), ())),
        ("invalid direction", lambda: compile_model((Event(1, 0, Q(1), 1),), ())),
        ("direction disagrees with route", lambda: compile_model((Event(1, -1, Q(1), 1), Event(2, 1, Q(1), 1)), ())),
        ("zero FIFO rank", lambda: compile_model(model.events, (Passenger("bad", -2, 1, 0, Q(50)),))),
        ("negative deadline", lambda: compile_model(model.events, (Passenger("bad", -2, 1, 1, Q(-1)),))),
        ("out-of-route reservation", lambda: compile_model(model.events, (Passenger("bad", -2, 1, 1, Q(50), 11),))),
        ("zero reservation index", lambda: compile_model(model.events, (Passenger("bad", -2, 1, 1, Q(50), 0),))),
        ("wrong-direction claimed opening", lambda: compile_model(model.events, (Passenger("bad", 0, -1, 1, Q(200), 4),))),
        ("insufficient quota", lambda: compile_model(model.events, (Passenger("bad", -2, 1, 2, Q(200)),))),
        ("unserved empty route", lambda: compile_model((), (Passenger("bad", 0, 1, 1, Q(100)),))),
        ("duplicate FIFO reservation", lambda: compile_model(model.events, (model.passengers[0], Passenger("duplicate", -2, 1, 1, Q(50))))),
        ("duplicate passenger name", lambda: compile_model(model.events, (model.passengers[0], model.passengers[0]))),
        ("bad state below zero", lambda: guard(model, -1, Q(0))),
        ("bad state above route", lambda: guard(model, 11, Q(0))),
        ("fractional state index", lambda: guard(model, Q(1, 2), Q(0))),
        ("negative elapsed", lambda: guard(model, 1, Q(-1))),
        ("negative hold", lambda: prefix_certificate(model, pair_holds(Q(-1), Q(0)))),
        ("wrong hold length", lambda: prefix_certificate(model, (Q(0),))),
        ("wrong observed length", lambda: online_certificate(model, accepted, (Q(1),))),
        ("negative observed leg", lambda: online_certificate(model, accepted, (Q(-1),) + normal[1:])),
        ("floating time rejected", lambda: rational(0.1)),
        ("boolean time rejected", lambda: rational(True)),
        ("infinite time rejected", lambda: rational("inf")),
        ("zero denominator rejected", lambda: rational("1/0")),
    ]
    for label, action in invalid:
        rejects(action, label)
    repeats = (Event(1, 1, Q(1), 1), Event(2, -1, Q(1), 0), Event(1, 1, Q(1), 1))
    rejects(lambda: compile_model(repeats, (Passenger("bad", 1, 1, 1, Q(100), 3),)),
            "later visit is not the first guaranteed reservation")
    rejects(lambda: online_certificate(model, accepted, (Q(11),) + normal[1:]),
            "physical cost overrun is an assumption violation", AssumptionViolation)
    rational_instance = compile_model((Event(1, 1, "1/3", 1),), (Passenger("rational", 1, 1, 1, "2/3"),))
    same(guard(rational_instance, 0, Q(0))["maximum_safe_additional_hold"], Q(1, 3), "exact fractional slack")
    same(prefix_certificate(rational_instance, (Q(1, 3), Q(0)))["certified"], True, "rational equality accepted")
    serialized = encode(instance_json(model, accepted, normal))
    parsed, parsed_holds, parsed_observed = parse_instance(serialized)
    same(evaluate(parsed, parsed_holds, parsed_observed), example, "JSON instance round trip")
    for spent in range(11):
        decision = guard(model, 1, Q(10 + spent))
        same(decision["maximum_safe_additional_hold"], Q(10 - spent), "repeated hold debits elapsed time")
        same(hold_allowed(decision, Q(1)), spent < 10, "repeated unit holds cannot reset allowance")
        COUNTS["repeated_hold_decisions"] += 1
    finite_witnesses = []
    for power in (0, 3, 12, 30, 100):
        delay = Q(11 + 10**power)
        report = prefix_certificate(model, pair_holds(delay, Q(0)))
        first = report["first_failed_deadline"]
        same(first["trace_service_time"], Q(23) + delay, "arbitrarily large finite hold witness")
        finite_witnesses.append({"hold_after_event_1": delay, "A_service_time": first["trace_service_time"]})
        COUNTS["large_finite_hold_witnesses"] += 1
    for count in range(1, 26):
        total = sum((Q(1) for _ in range(count)), Q(0))
        same(prefix_certificate(model, pair_holds(total, Q(0)))["certified"], count <= 10,
             "per-activation cap alone does not cap accumulated holding")
        COUNTS["fixed_unit_hold_repetitions"] += 1
    final_hold = list(accepted)
    final_hold[-1] = Q(10**100)
    same(prefix_certificate(model, tuple(final_hold))["certified"], True, "post-service final hold is irrelevant")
    after_a = [Q(0)] * 11
    after_a[2] = Q(30)
    same([s["time"] for s in prefix_certificate(model, tuple(after_a))["upper_bound_trace"]["services"]],
         [Q(23), Q(157)], "hold after A boards affects only B")
    return {"example": example, "negative_examples": negative,
            "early_faster_leg_credit": {"first_normal_leg_observed": 6, "first_normal_leg_upper": 10,
                                       "additional_credit": 4, "holds_after_1_and_7": [14, 20],
                                       "evaluation": credited},
            "empty_guard": guard(empty, 0, Q(0)), "infeasible_baseline_guard": impossible_guard,
            "invalid_case_labels": [label for label, _ in invalid],
            "large_finite_hold_witnesses": finite_witnesses}


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(encode(data), indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_verification(output_dir: Path) -> dict[str, Any]:
    COUNTS.clear()
    examples = test_examples_and_invalid_inputs()
    test_fifo_reservations()
    test_exhaustive_prefixes_and_guards()
    test_bounded_observations()
    test_seeded_rational_routes()
    model = six_floor_model()
    holds = pair_holds(Q(10), Q(20))
    normal = tuple(e.normal_upper for e in model.events)
    example_document = {
        "schema_version": 1, "author": "Dom the Developer", "units": "rational seconds",
        "title": "Six-floor direction-aware reserved-service holding certificate",
        "indexing": {"events": "1..n", "holds_after": "0..n; h[0] precedes first opening",
                     "boarding_at_k": "normal legs 1..k plus holds 0..k-1"},
        "instance": instance_json(model, holds, normal),
        "comparison": {"uniform_total_hold_sufficient_cap": 10,
                       "feasible_prefix_envelope_total_hold": 30,
                       "constraints": ["x <= 10", "x + y <= 30", "x >= 0", "y >= 0"],
                       "meaning": "same fixed route, quotas and deadlines; later holding is released after A boards"},
        "evaluation": examples["example"],
        "negative_examples": examples["negative_examples"],
        "early_faster_leg_credit": examples["early_faster_leg_credit"],
        "lean_shared_fixture": {
            "normal_budgets": normal, "post_opening_holds_h1_through_h9": holds[1:-1],
            "claims": [{"boarding_index": 2, "deadline": 33}, {"boarding_index": 10, "deadline": 157}],
            "expected_arrivals": [33, 157], "initial_hold_h0": 0,
            "scope": "static prefix certificate and componentwise bounded normal trace; measured faster-leg guard is a Python extension"},
        "assumptions": ["fixed ordered opening route", "all listed passengers initially waiting",
                        "unique FIFO rank per floor/direction queue", "declared quotas are actually guaranteed",
                        "normal durations stay within supplied upper bounds", "holds are nonnegative and finite"],
        "limits": ["does not infer reserved quota from nominal car capacity",
                   "does not force door closure against an obstruction or override safety interlocks",
                   "does not certify arbitrary dispatcher route changes or uncontrolled overruns",
                   "not a claim of mathematical priority or improved dispatch performance"]}
    output_dir.mkdir(parents=True, exist_ok=True)
    example_path = output_dir / "certificate_example.json"
    results_path = output_dir / "certificate_results.json"
    write_json(example_path, example_document)
    results = {
        "schema_version": 1, "author": "Dom the Developer", "all_checks_passed": True,
        "arithmetic": "fractions.Fraction and integers; no floating-point arithmetic",
        "counts": dict(sorted(COUNTS.items())),
        "exhaustive_domains": {
            "quota_assignment": "all 1..5-step walks from floor 1 in {0,1,2}, legal final direction, each quota in {0,1,2}; all covered FIFO ranks and one beyond every queue",
            "prefix_deadlines": "1..3-event directed routes; every normal cost in {0,1,2}, each hold in {0,1,2}, each passenger slack in {-1,0,1,3} when deadline is nonnegative",
            "local_guard": "every event state, integer elapsed 0..sum(normal)+4, proposals {0,1,2,3} plus exact limit and nearby half-unit probes",
            "actual_refinement": "normal bounds in {1,2}; all integer observed costs from zero through their bounds; holds in {0,1}; initial slacks in {0,2}"},
        "seeded_domain": {"seed": 20261206, "cases": 1000, "events": [4, 20],
                          "floors": [-3, 3], "quota_range": [0, 3], "maximum_listed_passengers": 8,
                          "times": "rational bounds, observed fractions of bounds, rational holds and deadlines"},
        "independent_oracle": "explicit FIFO tickets, unseen predecessors, event-by-event clock advancement; no reservation formula or prefix-sum use in direct_trace/direct_future_allowed",
        "example_summary": {"A": {"eligible_visit": 2, "baseline": 23, "deadline": 33, "arrival": 33},
                            "B": {"eligible_visit": 10, "baseline": 127, "deadline": 157, "arrival": 157},
                            "accepted_holds": {"after_1": 10, "after_7": 20},
                            "uniform_cap": 10, "envelope_total": 30,
                            "negative_examples": examples["negative_examples"],
                            "faster_first_leg": {"upper": 10, "observed": 6, "first_hold_limit": 14,
                                                 "hold_after_7": 20, "A_arrival": 33, "B_arrival": 157,
                                                 "static_upper_certificate_accepts": False, "online_guard_accepts": True}},
        "empty_guard": examples["empty_guard"],
        "infeasible_baseline_guard": examples["infeasible_baseline_guard"],
        "invalid_case_labels": examples["invalid_case_labels"],
        "large_finite_hold_witnesses": examples["large_finite_hold_witnesses"],
        "verification_scope": "finite exhaustive checks and reproducible examples, not a proof for all routes or an empirical physical guarantee",
        "hashes": {"hold_certificate.py": sha256(Path(__file__).resolve()),
                   "certificate_example.json": sha256(example_path)}}
    write_json(results_path, results)
    return {"all_checks_passed": True, "counts": dict(sorted(COUNTS.items())),
            "files": {str(path): sha256(path) for path in (Path(__file__).resolve(), results_path, example_path)}}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, help="check one JSON instance without writing artifacts")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent,
                        help="verification output directory (default: this script's directory)")
    args = parser.parse_args()
    if args.check is not None:
        try:
            model, holds, observed = parse_instance(json.loads(args.check.read_text(encoding="utf-8")))
            result = {"valid_instance": True, **evaluate(model, holds, observed)}
        except (InvalidInstance, AssumptionViolation, KeyError, TypeError, json.JSONDecodeError) as error:
            print(json.dumps({"valid_instance": False,
                              "status": "assumption_violation" if isinstance(error, AssumptionViolation) else "invalid_instance",
                              "error": str(error)}, indent=2, sort_keys=True))
            raise SystemExit(2)
        print(json.dumps(encode(result), indent=2, sort_keys=True))
    else:
        print(json.dumps(run_verification(args.output_dir), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
