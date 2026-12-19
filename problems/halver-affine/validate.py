#!/usr/bin/env python3
"""Independent small-domain validation for the affine binary Halver.

The reference model uses exhaustive truth-table intersections, not elimination.
For each width, it discovers every distinct nonempty affine candidate set by
closure under all linear equations. It tests every next equation from one
canonical construction of each set. This is not enumeration of every syntactic
equation sequence. A separate fixture checks every permutation of seven rows.

No factorization problem or cryptographic target is encoded by this program.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys
import time

from halver import AffineHalver


def require(condition: bool, message: str) -> None:
    """Use explicit checks so validation remains active under python -O."""
    if not condition:
        raise AssertionError(message)


def expect_exception(kind: type[Exception], function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except kind:
        return
    except Exception as exc:
        raise AssertionError(
            f"Expected {kind.__name__}; received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"Expected {kind.__name__}; no exception was raised")


def members(bitset: int):
    while bitset:
        low = bitset & -bitset
        yield low.bit_length() - 1
        bitset ^= low


def equation_truth_set(width: int, mask: int, rhs: int) -> int:
    result = 0
    for value in range(1 << width):
        if ((value & mask).bit_count() & 1) == rhs:
            result |= 1 << value
    return result


def gaussian_binomial(n: int, k: int) -> int:
    """Independent exact count of k-dimensional binary linear subspaces."""
    value = Fraction(1)
    for i in range(k):
        value *= Fraction((1 << (n - i)) - 1, (1 << (k - i)) - 1)
    require(value.denominator == 1, "Gaussian binomial must be integral")
    return value.numerator


def discover_affine_sets(width: int, equations):
    full = (1 << (1 << width)) - 1
    paths = {full: ()}
    queue = deque([full])
    while queue:
        current = queue.popleft()
        path = paths[current]
        for mask, rhs, accepted in equations:
            following = current & accepted
            if following and following not in paths:
                paths[following] = path + ((mask, rhs),)
                queue.append(following)
    return paths


def validate_width(width: int) -> dict:
    started = time.perf_counter()
    equations = [
        (mask, rhs, equation_truth_set(width, mask, rhs))
        for mask in range(1 << width)
        for rhs in (0, 1)
    ]
    paths = discover_affine_sets(width, equations)
    statuses = Counter()
    rank_histogram = Counter()
    witness_checks = 0
    witness_candidate_checks = 0
    solutions_checked = 0
    absorbing_checks = 0
    transition_digest = hashlib.sha256()
    set_bytes = max(1, ((1 << width) + 7) // 8)
    row_bytes = max(1, (width + 7) // 8)
    transition_digest.update(width.to_bytes(4, "little"))

    for current in sorted(paths):
        path = paths[current]
        current_members = tuple(members(current))
        before_count = len(current_members)
        require(before_count & (before_count - 1) == 0, "Affine size is not a power of two")
        before_rank = width - (before_count.bit_length() - 1)
        rank_histogram[before_rank] += 1
        solver = AffineHalver(width)
        for mask, rhs in path:
            solver.add(mask, rhs)
        require(solver.is_consistent, "Canonical nonempty state marked inconsistent")
        require(solver.rank == before_rank, "Rank disagrees with reference cardinality")
        require(solver.candidate_count == before_count, "Initial count disagrees")
        require(bool(current & (1 << solver.solution())), "Initial solution is invalid")

        for mask, rhs, accepted in equations:
            following = current & accepted
            after_count = following.bit_count()
            if not following:
                expected_status = "inconsistent"
                expected_rank = before_rank
            elif following == current:
                expected_status = "redundant"
                expected_rank = before_rank
            else:
                expected_status = "independent"
                expected_rank = before_rank + 1
                require(2 * after_count == before_count, "Independent reference cut is not a half")

            child = solver.copy()
            step = child.add(mask, rhs, certificate=True)
            require(step.status == expected_status, "Insertion status disagrees with truth table")
            require(step.rank == expected_rank, "Reported insertion rank is incorrect")
            require(step.free_bits == width - expected_rank, "Reported free-bit metadata is incorrect")
            require(child.rank == expected_rank, "Stored rank is incorrect")
            require(child.is_consistent == bool(following), "Consistency flag disagrees")
            require(child.candidate_count == after_count, "Candidate count disagrees")
            require(solver.rank == before_rank, "Copy mutation changed parent rank")
            require(solver.candidate_count == before_count, "Copy mutation changed parent count")
            require(solver.is_consistent, "Copy mutation changed parent consistency")

            if expected_status == "independent":
                witness = step.witness
                require(type(witness) is int, "Missing integer pairing witness")
                require(0 < witness < (1 << width), "Pairing witness out of range")
                require(((mask & witness).bit_count() & 1) == 1, "Witness does not flip new equation")
                for old_mask, _ in path:
                    require(((old_mask & witness).bit_count() & 1) == 0, "Witness not in previous kernel")
                for value in current_members:
                    paired = value ^ witness
                    require(paired != value, "Witness pairing has a fixed point")
                    require(bool(current & (1 << paired)), "Witness leaves current candidate set")
                    require(
                        bool(accepted & (1 << value)) != bool(accepted & (1 << paired)),
                        "Witness does not exchange accepted/rejected candidates",
                    )
                    witness_candidate_checks += 1
                witness_checks += 1
            else:
                require(step.witness is None, "Unexpected witness on a non-halving step")

            if following:
                answer = child.solution()
                require(type(answer) is int and 0 <= answer < (1 << width), "Solution out of range")
                require(bool(following & (1 << answer)), "Extracted solution fails reference conditions")
                solutions_checked += 1
            else:
                expect_exception(ValueError, child.solution)
                absorbed = child.add(0, 0, certificate=True)
                require(absorbed.status == "inconsistent", "Inconsistent state was not absorbing")
                require(absorbed.rank == expected_rank, "Absorbing update changed rank")
                require(absorbed.witness is None, "Absorbing update returned witness")
                require(child.candidate_count == 0 and not child.is_consistent, "Absorbing update restored candidates")
                absorbing_checks += 1

            statuses[expected_status] += 1
            transition_digest.update(current.to_bytes(set_bytes, "little"))
            transition_digest.update(mask.to_bytes(row_bytes, "little"))
            transition_digest.update(bytes([rhs]))
            transition_digest.update(following.to_bytes(set_bytes, "little"))

    expected_histogram = {
        rank: gaussian_binomial(width, rank) * (1 << rank)
        for rank in range(width + 1)
    }
    require(dict(rank_histogram) == expected_histogram, "Affine-set census disagrees with Gaussian-binomial counts")
    expected_dependent_per_kind = sum(
        count * (1 << rank) for rank, count in expected_histogram.items()
    )
    total_transitions = len(paths) * len(equations)
    require(statuses["redundant"] == expected_dependent_per_kind, "Redundant count formula mismatch")
    require(statuses["inconsistent"] == expected_dependent_per_kind, "Inconsistent count formula mismatch")
    require(
        statuses["independent"] == total_transitions - 2 * expected_dependent_per_kind,
        "Independent count formula mismatch",
    )
    return {
        "width": width,
        "nonempty_affine_states": len(paths),
        "equations_per_state": len(equations),
        "state_equation_transitions": total_transitions,
        "statuses": dict(sorted(statuses.items())),
        "states_by_rank": {str(k): v for k, v in sorted(rank_histogram.items())},
        "pairing_witnesses_checked": witness_checks,
        "witness_candidate_checks": witness_candidate_checks,
        "solutions_checked": solutions_checked,
        "absorbing_updates_checked": absorbing_checks,
        "reference_transition_sha256": transition_digest.hexdigest(),
        "elapsed_seconds": time.perf_counter() - started,
        "passed": True,
    }


FIXTURE_ROWS = (
    (0b000011, 1),
    (0b000110, 0),
    (0b000101, 1),
    (0b001100, 1),
    (0b011000, 0),
    (0b110000, 1),
    (0b000001, 1),
)


def validate_fixture() -> dict:
    width = 6
    expected_answer = 0b011001  # (x0,...,x5) = (1,0,0,1,1,0)
    solver = AffineHalver(width)
    counts = [solver.candidate_count]
    ranks = [solver.rank]
    status = []
    for mask, rhs in FIXTURE_ROWS:
        step = solver.add(mask, rhs, certificate=True)
        counts.append(solver.candidate_count)
        ranks.append(solver.rank)
        status.append(step.status)
    require(counts == [64, 32, 16, 16, 8, 4, 2, 1], "Six-bit count trace mismatch")
    require(ranks == [0, 1, 2, 2, 3, 4, 5, 6], "Six-bit rank trace mismatch")
    require(solver.solution() == expected_answer, "Six-bit solution mismatch")
    truths = [equation_truth_set(width, *row) for row in FIXTURE_ROWS[:3]]
    single_counts = [t.bit_count() for t in truths]
    pair_counts = [(truths[i] & truths[j]).bit_count() for i, j in itertools.combinations(range(3), 2)]
    joint_count = (truths[0] & truths[1] & truths[2]).bit_count()
    require(single_counts == [32, 32, 32], "Fixture masks not individually balanced")
    require(pair_counts == [16, 16, 16], "Fixture masks not pairwise independent")
    require(joint_count == 16, "Fixture joint redundancy mismatch")

    permutations = 0
    for permutation in itertools.permutations(FIXTURE_ROWS):
        permuted = AffineHalver(width)
        statuses = Counter(permuted.add(mask, rhs).status for mask, rhs in permutation)
        require(permuted.is_consistent and permuted.rank == width, "Reordering changed consistency/rank")
        require(permuted.solution() == expected_answer, "Reordering changed the unique answer")
        require(statuses == {"independent": 6, "redundant": 1}, "Reordering changed number of independent rows")
        permutations += 1
    return {
        "width": width,
        "rows": [{"mask": mask, "rhs": rhs} for mask, rhs in FIXTURE_ROWS],
        "candidate_counts": counts,
        "ranks": ranks,
        "statuses": status,
        "solution_integer": expected_answer,
        "solution_bits_x0_first": [(expected_answer >> j) & 1 for j in range(width)],
        "individual_filter_counts": single_counts,
        "pairwise_intersection_counts": pair_counts,
        "three_way_intersection_count": joint_count,
        "row_permutations_checked": permutations,
        "passed": True,
    }


def validate_bad_inputs() -> dict:
    checks = 0
    for value in (True, False, 1.0, "3", None):
        expect_exception(TypeError, AffineHalver, value)
        checks += 1
    expect_exception(ValueError, AffineHalver, -1)
    checks += 1
    solver = AffineHalver(3)
    for value in (True, 1.0, "1", None):
        expect_exception(TypeError, solver.add, value, 0)
        checks += 1
    for value in (-1, 8):
        expect_exception(ValueError, solver.add, value, 0)
        checks += 1
    for value in (True, 0.0, "0", None):
        expect_exception(TypeError, solver.add, 1, value)
        checks += 1
    for value in (-1, 2):
        expect_exception(ValueError, solver.add, 1, value)
        checks += 1
    for value in (1, 0, None, "yes"):
        expect_exception(TypeError, solver.add, 1, 0, certificate=value)
        checks += 1
    solver.add(0, 1)
    expect_exception(ValueError, solver.add, 8, 0)
    checks += 1
    expect_exception(ValueError, solver.solution)
    checks += 1
    return {"exception_checks": checks, "passed": True}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-width", type=int, default=5, choices=range(0, 6))
    parser.add_argument("--output", type=Path, default=Path("results/validation.json"))
    args = parser.parse_args()
    started = time.perf_counter()
    per_width = []
    for width in range(args.max_width + 1):
        result = validate_width(width)
        per_width.append(result)
        print(
            f"width={width}: {result['nonempty_affine_states']} states, "
            f"{result['state_equation_transitions']} transitions, PASS "
            f"({result['elapsed_seconds']:.3f}s)",
            flush=True,
        )
    fixture = validate_fixture()
    bad_inputs = validate_bad_inputs()
    here = Path(__file__).resolve().parent
    totals = {
        key: sum(row[key] for row in per_width)
        for key in (
            "nonempty_affine_states", "state_equation_transitions",
            "pairing_witnesses_checked", "witness_candidate_checks",
            "solutions_checked", "absorbing_updates_checked",
        )
    }
    result = {
        "schema_version": 1,
        "scope": "Generic affine binary systems only; no integer factorization inputs.",
        "reference_method": "Enumerated truth-table intersections, independent of elimination.",
        "coverage": (
            "All distinct nonempty affine candidate sets through max_width, and every next "
            "linear equation, from one canonical construction of each set. Not all syntactic "
            "equation sequences. Separately, every permutation of the disclosed seven-row fixture."
        ),
        "max_width": args.max_width,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "core_sha256": hashlib.sha256((here / "halver.py").read_bytes()).hexdigest(),
        "validator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "per_width": per_width,
        "totals": totals,
        "six_bit_fixture": fixture,
        "input_validation": bad_inputs,
        "elapsed_seconds": time.perf_counter() - started,
        "passed": True,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"totals": totals, "row_permutations": fixture["row_permutations_checked"], "passed": True}))


if __name__ == "__main__":
    main()
