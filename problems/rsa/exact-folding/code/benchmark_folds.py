"""Reproducible exact-fold benchmarks at 2048, 4096, and 8192 bits.

Public byline: Dom the Developer. Standard library only.
This program evaluates a known arithmetic function. It does not search for
unknown factors, prime-product indices, private keys, or cryptographic targets.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import struct
from pathlib import Path
from statistics import median
from time import get_clock_info, perf_counter_ns

from exact_tent import __version__, tent_fold_numerator

FIXTURE_LABELS = (
    "power_of_two", "lower_endpoint_plus_one", "upper_endpoint",
    "upper_endpoint_minus_one", "alternating_bits_odd",
    "deterministic_hash_even", "deterministic_hash_odd_a", "deterministic_hash_odd_b",
)
DEPTH_LABELS = ("bit_length", "10^12", "2^b+1")
SEED_PREFIX = "Dom the Developer | exact-tent-fold | benchmark-v1"


def deterministic_denominator(bits: int, label: str) -> int:
    """Create an exact-bit-length test integer, without a primality assumption."""
    if bits < 3:
        raise ValueError("benchmark fixtures require at least three bits")
    lower, upper = 1 << (bits - 1), (1 << bits) - 1
    if label == "power_of_two":
        value = lower
    elif label == "lower_endpoint_plus_one":
        value = lower + 1
    elif label == "upper_endpoint":
        value = upper
    elif label == "upper_endpoint_minus_one":
        value = upper - 1
    elif label == "alternating_bits_odd":
        value = int(("10" * ((bits + 1) // 2))[:bits], 2) | 1
    elif label.startswith("deterministic_hash_"):
        seed = f"{SEED_PREFIX} | {bits} | {label}".encode("ascii")
        raw = hashlib.shake_256(seed).digest((bits + 7) // 8)
        value = (int.from_bytes(raw, "big") & upper) | lower
        value = value & ~1 if label.endswith("even") else value | 1
    else:
        raise ValueError(f"unknown denominator label: {label}")
    if value.bit_length() != bits:
        raise AssertionError("fixture does not have its advertised bit length")
    return value


def make_depth(bits: int, label: str) -> int:
    if label == "bit_length":
        return bits
    if label == "10^12":
        return 10**12
    if label == "2^b+1":
        return (1 << bits) + 1
    raise ValueError(f"unknown depth label: {label}")


def independent_binary_modexp(base: int, exponent: int, modulus: int):
    """Reference square-and-multiply, without Python's three-argument pow."""
    result = 1 % modulus
    value = base % modulus
    remaining = exponent
    multiplications = squarings = 0
    while remaining:
        if remaining & 1:
            result = result * value % modulus
            multiplications += 1
        remaining >>= 1
        if remaining:
            value = value * value % modulus
            squarings += 1
    return result, squarings, multiplications


def reference_fold_from_residue(a: int, denominator: int, power: int) -> int:
    """For depth >= 1, use modulo d and a different folding expression."""
    residue = a * power % denominator
    return 2 * min(residue, denominator - residue)


def iterate_integer_recurrence(a: int, denominator: int, steps: int) -> int:
    """Literal defining recurrence, used only for a short verification prefix."""
    value = a
    for _ in range(steps):
        value = 2 * value if 2 * value <= denominator else 2 * (denominator - value)
    return value


def verify_case(a: int, denominator: int, depth: int, answer: int):
    """Independent modular check, composition, endpoints, and interior values."""
    checks = 0
    if not 0 <= answer <= denominator:
        raise AssertionError("fold result lies outside [0, d]")
    checks += 1

    # This computes 2**(depth-1) modulo d, whereas production computes
    # 2**depth modulo 2*d. It independently checks both exponentiation
    # and the equivalent folded-residue expression.
    reference_power, squares, products = independent_binary_modexp(2, depth - 1, denominator)
    if answer != reference_fold_from_residue(a, denominator, reference_power):
        raise AssertionError("independent modular reference disagrees")
    checks += 1

    split_steps = min(17, depth)
    first = iterate_integer_recurrence(a, denominator, split_steps)
    composed = tent_fold_numerator(first, denominator, depth - split_steps)
    if composed != answer:
        raise AssertionError("composition identity disagrees")
    checks += 1

    additional_inputs = tuple(dict.fromkeys((0, denominator, denominator // 2, denominator - 1)))
    representative_checks = []
    for numerator in additional_inputs:
        value = tent_fold_numerator(numerator, denominator, depth)
        expected = reference_fold_from_residue(numerator, denominator, reference_power)
        if value != expected:
            raise AssertionError("representative input disagrees with independent reference")
        representative_checks.append({
            "input_numerator_hex": hex(numerator),
            "output_numerator_hex": hex(value),
            "passed": True,
        })
        checks += 1

    return {
        "all_passed": True,
        "checks": checks,
        "independent_reference_modulus": "denominator d, not 2d",
        "independent_reference_exponent": "depth - 1",
        "independent_reference_power_hex": hex(reference_power),
        "reference_squarings": squares,
        "reference_multiplications": products,
        "reference_modular_products": squares + products,
        "composition_literal_prefix_steps": split_steps,
        "representative_inputs": representative_checks,
        "operation_count_note": "Counts describe the reference binary algorithm, not CPython pow internals.",
    }


def source_hashes():
    base = Path(__file__).resolve().parent
    names = ("exact_tent.py", "benchmark_folds.py", "test_exact_tent.py")
    return {name: hashlib.sha256((base / name).read_bytes()).hexdigest() for name in names}


def load_known_factor_fixture(path: Path):
    """Optional public, previously constructed arithmetic example; no search."""
    document = json.loads(path.read_text(encoding="utf-8"))
    fixture = document.get("known_factor_example", document)
    if fixture.get("constructed_from_known_factors") is not True:
        raise ValueError("optional fixture must explicitly identify its known-factor construction")
    p = int(fixture["p_hex"], 16)
    q = int(fixture["q_hex"], 16)
    denominator = int(fixture["N_hex"], 16)
    if p * q != denominator or denominator.bit_length() != 2048:
        raise ValueError("optional fixture must contain a matching 2048-bit public product")
    return denominator, {
        "constructed_from_known_factors": True,
        "previously_unknown_factors_recovered": False,
        "source_fixture_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "source_urls": document.get("sources", {}),
        "purpose": "Optional arithmetic test input with factors already disclosed.",
    }


def build_summary(cases):
    groups = []
    for bits in sorted({case["denominator_bits"] for case in cases}):
        for label in DEPTH_LABELS:
            members = [case for case in cases
                       if case["denominator_bits"] == bits and case["depth_label"] == label]
            if not members:
                continue
            medians = [case["online_median_ns"] for case in members]
            groups.append({
                "denominator_bits": bits,
                "depth_label": label,
                "denominator_count": len(members),
                "median_of_case_medians_ns": median(medians),
                "minimum_case_median_ns": min(medians),
                "maximum_case_median_ns": max(medians),
                "all_verification_passed": all(case["verification"]["all_passed"] for case in members),
            })
    return {
        "benchmark_cases": len(cases),
        "online_calls": sum(len(case["online_samples_ns"]) for case in cases),
        "large_correctness_checks": sum(case["verification"]["checks"] for case in cases),
        "repeat_consistency_checks": sum(len(case["online_samples_ns"]) - 1 for case in cases),
        "groups": groups,
    }


def save_outputs(prefix: Path, metadata, cases, complete: bool):
    prefix.parent.mkdir(parents=True, exist_ok=True)
    payload = dict(metadata, complete=complete, summary=build_summary(cases), cases=cases)
    json_path = prefix.with_suffix(".json")
    temporary = json_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    temporary.replace(json_path)

    fields = (
        "case_id", "denominator_bits", "denominator_label", "depth_label", "depth_bits",
        "input_numerator_hex", "denominator_hex", "depth_hex", "output_numerator_hex",
        "output_denominator_hex", "run_number", "online_ns", "fixture_build_ns",
        "case_setup_ns", "verification_ns", "verification_passed",
    )
    csv_path = prefix.with_suffix(".csv")
    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for case in cases:
            for run, duration in enumerate(case["online_samples_ns"], start=1):
                row = {key: case[key] for key in fields if key in case}
                row.update(run_number=run, online_ns=duration,
                           verification_passed=case["verification"]["all_passed"])
                writer.writerow(row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, nargs="+", default=[2048, 4096, 8192])
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--known-factor-json", type=Path,
                        help="optional public known-factor 2048-bit fixture, never a recovery target")
    args = parser.parse_args()
    if args.repeats < 1 or any(bits < 3 for bits in args.bits):
        parser.error("require repeats >= 1 and all bit lengths >= 3")

    clock = get_clock_info("perf_counter")
    metadata = {
        "schema_version": 1,
        "author_label": "Dom the Developer",
        "claim_scope": "Exact tent-fold evaluation at specified rational inputs; no factor or index recovery.",
        "module_version": __version__,
        "runtime": {
            "implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "pointer_bits": struct.calcsize("P") * 8,
        },
        "clock": {"name": "perf_counter_ns", "monotonic": clock.monotonic,
                  "resolution_seconds": clock.resolution},
        "fixture_seed_prefix": SEED_PREFIX,
        "source_sha256": source_hashes(),
        "timing_definitions": {
            "fixture_build_ns": "Construct a denominator once; shared by its three depth cases.",
            "case_setup_ns": "Construct depth and the case identifier; excludes fixture build.",
            "online_samples_ns": "Each exact fold call only; no serialization, verification, or input construction.",
            "verification_ns": "Independent binary modular exponentiation, composition, endpoints, and interior checks.",
            "first_answer_accounted_ns": "fixture build + case setup + first online call + all verification; excludes repeat timing calls.",
        },
        "storage": {"answer_index_precomputed": False, "peak_memory_measured": False},
        "interpretation": [
            "Measured elapsed times apply to this runtime and these fixtures, not every integer of a given size.",
            "The algebraic correctness and bit-complexity statements cover all valid integer inputs.",
            "Depth is represented in binary; 2^b+1 has b+1 bits.",
            "Deterministic hash fixtures have no asserted primality or cryptographic-key status.",
            "No unknown factor, private key, or prime-product sawtooth index is recovered.",
        ],
    }

    cases = []
    for bits in args.bits:
        fixtures = []
        for denominator_label in FIXTURE_LABELS:
            start = perf_counter_ns()
            denominator = deterministic_denominator(bits, denominator_label)
            build_ns = perf_counter_ns() - start
            fixtures.append((denominator_label, denominator, build_ns, None))
        if bits == 2048 and args.known_factor_json:
            start = perf_counter_ns()
            denominator, provenance = load_known_factor_fixture(args.known_factor_json)
            build_ns = perf_counter_ns() - start
            fixtures.append(("optional_public_known_factor_product", denominator, build_ns, provenance))

        for denominator_label, denominator, build_ns, provenance in fixtures:
            for depth_label in DEPTH_LABELS:
                setup_start = perf_counter_ns()
                depth = make_depth(bits, depth_label)
                numerator = 1
                case_id = f"b{bits}:{denominator_label}:{depth_label}"
                setup_ns = perf_counter_ns() - setup_start

                online_samples = []
                answer = None
                for _ in range(args.repeats):
                    start = perf_counter_ns()
                    value = tent_fold_numerator(numerator, denominator, depth)
                    online_samples.append(perf_counter_ns() - start)
                    if answer is None:
                        answer = value
                    elif value != answer:
                        raise AssertionError("repeated exact evaluations disagree")

                verify_start = perf_counter_ns()
                verification = verify_case(numerator, denominator, depth, answer)
                verification_ns = perf_counter_ns() - verify_start
                case = {
                    "case_id": case_id,
                    "denominator_bits": bits,
                    "denominator_label": denominator_label,
                    "denominator_parity": "odd" if denominator % 2 else "even",
                    "input_numerator_hex": hex(numerator),
                    "denominator_hex": hex(denominator),
                    "depth_label": depth_label,
                    "depth_hex": hex(depth),
                    "depth_bits": depth.bit_length(),
                    "output_numerator_hex": hex(answer),
                    "output_denominator_hex": hex(denominator),
                    "output_numerator_bits": answer.bit_length(),
                    "fixture_build_ns": build_ns,
                    "case_setup_ns": setup_ns,
                    "online_samples_ns": online_samples,
                    "online_median_ns": median(online_samples),
                    "online_min_ns": min(online_samples),
                    "online_max_ns": max(online_samples),
                    "verification_ns": verification_ns,
                    "first_answer_accounted_ns": build_ns + setup_ns + online_samples[0] + verification_ns,
                    "verification": verification,
                }
                if provenance:
                    case["provenance"] = provenance
                cases.append(case)
                save_outputs(args.output_prefix, metadata, cases, complete=False)
                print(json.dumps({"case": case_id, "median_ms": case["online_median_ns"] / 1e6,
                                  "verification_ms": verification_ns / 1e6,
                                  "passed": True}), flush=True)

    save_outputs(args.output_prefix, metadata, cases, complete=True)
    print(json.dumps(build_summary(cases), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
