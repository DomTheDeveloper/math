#!/usr/bin/env python3
"""Verify a binary multiplication constraint formation on four fixed toy inputs.

The logical formation is constructed from N and m alone. Internal states are
computed forward for a static arithmetic audit, never by annealing or an
unknown-large-factor search. The only CLI modes are --write and --check.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product
import json
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "binary-formation-checks.json"
FIXED_CASES = ((35, 3), (143, 4), (899, 5), (3599, 6))
MAX_TOY_WIDTH = 6
ZERO = -1


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def count_formulas(m: int) -> tuple[int, int]:
    require(m >= 1, "Bit width must be positive.")
    return 5 * m * m + 2 * m, 3 * m * m + 2 * m + 4


def and_penalty(a: int, b: int, z: int) -> int:
    return a * b - 2 * a * z - 2 * b * z + 3 * z


def full_adder_penalty(a: int, b: int, c: int, t: int, u: int) -> int:
    return (a + b + c - t - 2 * u) ** 2


def truth_tables() -> dict:
    and_rows, adder_rows = [], []
    for a, b, z in product((0, 1), repeat=3):
        energy = and_penalty(a, b, z)
        require(energy >= 0 and (energy == 0) == (z == a * b),
                "AND penalty truth table failed.")
        and_rows.append({"a": a, "b": b, "z": z, "energy": energy})
    for a, b, c, t, u in product((0, 1), repeat=5):
        energy = full_adder_penalty(a, b, c, t, u)
        require(energy >= 0 and (energy == 0) == (a + b + c == t + 2 * u),
                "Full-adder penalty truth table failed.")
        adder_rows.append({"a": a, "b": b, "c": c, "t": t, "u": u,
                           "energy": energy})
    for a, b in product((0, 1), repeat=2):
        require(sum(and_penalty(a, b, z) == 0 for z in (0, 1)) == 1,
                "An AND input must have exactly one zero-energy output.")
    for a, b, c in product((0, 1), repeat=3):
        require(sum(full_adder_penalty(a, b, c, t, u) == 0
                    for t, u in product((0, 1), repeat=2)) == 1,
                "A full-adder input must have exactly one zero-energy output.")
    return {"AND_cases": and_rows, "full_adder_cases": adder_rows,
            "AND_case_count": len(and_rows), "full_adder_case_count": len(adder_rows),
            "zero_energy_outputs_unique_for_each_gate_input": True}


@dataclass
class Formation:
    N: int
    m: int
    variable_names: tuple[str, ...]
    p_bits: tuple[int, ...]
    q_bits: tuple[int, ...]
    partials: tuple[tuple[int, ...], ...]
    accumulators: tuple[tuple[int, ...], ...]
    carries: tuple[tuple[int, ...], ...]
    and_gates: tuple[tuple[int, int, int], ...]
    adders: tuple[tuple[int, int, int, int, int], ...]
    input_pins: tuple[tuple[int, int], ...]
    output_pins: tuple[tuple[int, int], ...]

    @staticmethod
    def wire(state: list[int], index: int) -> int:
        return 0 if index == ZERO else state[index]

    def energy(self, state: list[int]) -> dict[str, int]:
        require(len(state) == len(self.variable_names) and
                all(v in (0, 1) for v in state), "A state must assign every binary variable.")
        get = lambda index: self.wire(state, index)
        return {
            "AND": sum(and_penalty(*(get(i) for i in gate)) for gate in self.and_gates),
            "full_adder": sum(full_adder_penalty(*(get(i) for i in gate)) for gate in self.adders),
            "input_pins": sum((get(i) - target) ** 2 for i, target in self.input_pins),
            "output_pins": sum((get(i) - target) ** 2 for i, target in self.output_pins),
        }

    def forward_state(self, p: int, q: int) -> list[int]:
        """Calculate gate outputs for a supplied toy input pair; not an energy solver."""
        require(0 <= p < 1 << self.m and 0 <= q < 1 << self.m,
                "Input values must fit the fixed toy registers.")
        state = [0] * len(self.variable_names)
        for i in range(self.m):
            state[self.p_bits[i]] = (p >> i) & 1
            state[self.q_bits[i]] = (q >> i) & 1
        for i in range(self.m):
            for j in range(self.m):
                state[self.partials[i][j]] = state[self.p_bits[i]] * state[self.q_bits[j]]
        for r in range(1, self.m + 1):
            j = r - 1
            for k in range(2 * self.m):
                shifted = self.partials[k - j][j] if 0 <= k - j < self.m else ZERO
                total = (self.wire(state, self.accumulators[r - 1][k]) +
                         self.wire(state, shifted) + self.wire(state, self.carries[r][k]))
                state[self.accumulators[r][k]] = total & 1
                state[self.carries[r][k + 1]] = total >> 1
        return state


def construct(N: int, m: int) -> Formation:
    """Construct the literal bounded toy architecture from N and m alone."""
    require(1 <= m <= MAX_TOY_WIDTH and 0 <= N < 1 << (2 * m),
            "Only bounded toy formations of at most six factor bits are constructed.")
    names = []

    def fresh(name: str) -> int:
        names.append(name)
        return len(names) - 1

    p_bits = tuple(fresh(f"p[{i}]") for i in range(m))
    q_bits = tuple(fresh(f"q[{i}]") for i in range(m))
    partials = tuple(tuple(fresh(f"z[{i},{j}]") for j in range(m)) for i in range(m))
    accumulators = ((ZERO,) * (2 * m),) + tuple(
        tuple(fresh(f"A[{r},{k}]") for k in range(2 * m)) for r in range(1, m + 1))
    carries = ((ZERO,) * (2 * m + 1),) + tuple(
        (ZERO,) + tuple(fresh(f"C[{r},{k}]") for k in range(1, 2 * m + 1))
        for r in range(1, m + 1))
    and_gates = tuple((p_bits[i], q_bits[j], partials[i][j])
                      for i in range(m) for j in range(m))
    adders = []
    for r in range(1, m + 1):
        j = r - 1
        for k in range(2 * m):
            shifted = partials[k - j][j] if 0 <= k - j < m else ZERO
            adders.append((accumulators[r - 1][k], shifted, carries[r][k],
                           accumulators[r][k], carries[r][k + 1]))
    input_pins = ((p_bits[0], 1), (p_bits[m - 1], 1),
                  (q_bits[0], 1), (q_bits[m - 1], 1))
    output_pins = tuple((accumulators[m][k], (N >> k) & 1) for k in range(2 * m))
    expected_variables, expected_penalties = count_formulas(m)
    require(len(names) == len(set(names)) == expected_variables, "Variable count mismatch.")
    require(len(and_gates) + len(adders) + len(input_pins) + len(output_pins)
            == expected_penalties, "Penalty count mismatch.")
    return Formation(N, m, tuple(names), p_bits, q_bits, partials, accumulators,
                     carries, and_gates, tuple(adders), input_pins, output_pins)


def integer_from_wires(state: list[int], wires: tuple[int, ...]) -> int:
    return sum(Formation.wire(state, index) << k for k, index in enumerate(wires))


def histogram(counter: Counter) -> dict[str, int]:
    return {str(k): counter[k] for k in sorted(counter)}


def audit_case(N: int, m: int) -> dict:
    formation = construct(N, m)
    zero_states = []
    energies = Counter()
    terminal_carries_checked = 0
    for p, q in product(range(1 << m), repeat=2):
        state = formation.forward_state(p, q)
        parts = formation.energy(state)
        energy = sum(parts.values())
        require(parts["AND"] == parts["full_adder"] == 0, "Forward gate constraints failed.")
        require(integer_from_wires(state, formation.accumulators[m]) == p * q,
                "Forward accumulator is not the product.")
        require(all(state[formation.carries[r][2 * m]] == 0 for r in range(1, m + 1)),
                "A bounded multiplication unexpectedly overflowed.")
        terminal_carries_checked += m
        expected_zero = (p * q == N and p % 2 == q % 2 == 1
                         and p >= 1 << (m - 1) and q >= 1 << (m - 1))
        require((energy == 0) == expected_zero, "Zero-energy characterization failed.")
        expected_pins = (int(p % 2 == 0) + int(q % 2 == 0) +
                         int(p < 1 << (m - 1)) + int(q < 1 << (m - 1)))
        require(parts["input_pins"] == expected_pins and
                parts["output_pins"] == (p * q ^ N).bit_count(),
                "Pin energies differ from exact mismatch counts.")
        energies[energy] += 1
        if energy == 0:
            larger, smaller = sorted((p, q), reverse=True)
            require(larger > smaller >= 2 and larger * smaller == N,
                    "Toy zero state is not a distinct nontrivial factor pair.")
            J = (larger - 2) * (larger - 3) // 2 + smaller - 1
            flip_energies = Counter()
            for index in range(len(state)):
                flipped = state.copy()
                flipped[index] ^= 1
                flip_energy = sum(formation.energy(flipped).values())
                require(flip_energy >= 1, "A single-bit flip retained zero energy.")
                flip_energies[flip_energy] += 1
            zero_states.append({
                "input_p": p, "input_q": q,
                "full_state_bits_in_variable_order": "".join(map(str, state)),
                "energy": energy,
                "readout": {"larger_factor": larger, "smaller_factor": smaller,
                            "exact_product": N, "J": J, "interval_A": J,
                            "interval_B": J, "interval_width": 0, "isqrt_N": isqrt(N)},
                "single_variable_flips_checked": len(state),
                "single_flip_energy_histogram": histogram(flip_energies),
            })
    require(sum(energies.values()) == 1 << (2 * m), "Input enumeration count changed.")
    require(len(zero_states) == 2, "Each fixed distinct-prime example has two ordered zeros.")
    examples = []
    for p, q in ((0, 0), ((1 << m) - 1, (1 << m) - 1),
                 (1 << (m - 1), 1 << (m - 1)),
                 ((1 << (m - 1)) + 1, (1 << (m - 1)) + 1)):
        parts = formation.energy(formation.forward_state(p, q))
        require(sum(parts.values()) > 0, "The wrong-input audit example became a zero.")
        examples.append({"p": p, "q": q, "energy_components": parts,
                         "total_energy": sum(parts.values())})
    return {
        "N": N, "factor_bits_m": m, "N_bits": N.bit_length(),
        "constructed_from": ["N", "m"],
        "variable_count": len(formation.variable_names),
        "penalty_count": sum(map(len, (formation.and_gates, formation.adders,
                                      formation.input_pins, formation.output_pins))),
        "variable_groups": {"input_bits": 2 * m, "AND_partials": m * m,
                            "accumulator_bits": 2 * m * m, "carry_bits": 2 * m * m},
        "penalty_groups": {"AND": m * m, "full_adder": 2 * m * m,
                           "output_pins": 2 * m, "input_pins": 4},
        "variable_order": list(formation.variable_names),
        "canonical_input_assignments_checked": 1 << (2 * m),
        "canonical_inputs_include_leading_zero_and_even_values": True,
        "canonical_energy_histogram": histogram(energies),
        "terminal_carry_zeros_checked": terminal_carries_checked,
        "all_zero_states_via_functional_gate_characterization": zero_states,
        "representative_wrong_inputs": examples,
    }


def verify_all() -> dict:
    tables = truth_tables()
    cases = [audit_case(N, m) for N, m in FIXED_CASES]
    m = 2048
    variables, penalties = count_formulas(m)
    return {
        "schema_version": 1,
        "evidence_kind": "Exact static logical checks of a fixed toy binary multiplication formation",
        "local_truth_tables": tables,
        "cases": cases,
        "totals": {
            "toy_formations": len(cases),
            "canonical_input_assignments_checked":
                sum(c["canonical_input_assignments_checked"] for c in cases),
            "zero_states": sum(len(c["all_zero_states_via_functional_gate_characterization"]) for c in cases),
            "single_variable_flips_checked":
                sum(z["single_variable_flips_checked"] for c in cases
                    for z in c["all_zero_states_via_functional_gate_characterization"]),
            "terminal_carry_zeros_checked": sum(c["terminal_carry_zeros_checked"] for c in cases),
        },
        "count_only_large_width": {
            "factor_bits_m": m, "maximum_product_bits": 2 * m,
            "variable_formula": "5*m^2 + 2*m", "variables": variables,
            "penalty_formula": "3*m^2 + 2*m + 4", "penalties": penalties,
            "circuit_constructed": False, "state_enumeration_performed": False,
        },
        "scope": {
            "construction_uses_only_N_and_m": True,
            "canonical_internal_states_computed_forward_for_audit": True,
            "all_input_bitstrings_enumerated_for_toy_cases": True,
            "all_internal_bitstrings_exhaustively_enumerated": False,
            "zero_state_completeness_uses_unique_local_gate_outputs_and_feed_forward_order": True,
            "single_flip_tests_prove_global_convergence": False,
            "annealing_or_physical_dynamics_simulated": False,
            "hardware_built": False,
            "unknown_large_factor_retrieval_performed": False,
            "performance_or_polynomial_convergence_claimed": False,
            "formal_kernel_check_claimed": False,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="regenerate the fixed toy evidence")
    mode.add_argument("--check", action="store_true", help="verify the packaged evidence (default)")
    args = parser.parse_args()
    result = verify_all()
    if args.write:
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        DATA_PATH.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    else:
        saved = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        require(saved == result, "Packaged binary-formation evidence differs from regeneration.")
    print(json.dumps({"status": "written" if args.write else "passed",
                      **result["totals"],
                      "large_circuit_constructed": False,
                      "dynamics_or_convergence_claimed": False}, indent=2))


if __name__ == "__main__":
    main()
