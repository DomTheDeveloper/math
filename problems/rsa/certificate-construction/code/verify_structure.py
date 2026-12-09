#!/usr/bin/env python3
"""Verify N-only recovery on the already published shared-base fixtures.

The only input to recover_published_format is N. The PUBLIC FORMAT PROMISE
determines B = 2**(bit_length(N)//2 - 32). Reference factors and their prime
certificates are consulted only after recovery returns.

This fixed evidence generator has no arbitrary-input factoring interface.
The shared-base promise is restrictive; success here is not general RSA
factor retrieval. All inputs are public constructed mathematical fixtures.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from math import isqrt
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIXTURES = DATA / "public-proth-fixtures.json"
REPORT = DATA / "structure-checks.json"
PRODUCT_WIDTHS = (128, 256, 512, 1024, 2048, 4096)
COEFFICIENT_BITS = 32


def require(condition: bool, message: str) -> None:
    """Keep certificate checks active under Python optimization."""
    if not condition:
        raise AssertionError(message)


def _decode_shared_base(n: int, base: int) -> dict[str, int]:
    """Exact algebra for the promise N=(aB+1)(bB+1), 0<a,b<B.

    This helper is used only by the fixed public format and the bounded toy
    identity census below. Equal coefficients are allowed in the toy census.
    """
    require(isinstance(n, int) and n > 1, "Expected a positive product.")
    require(isinstance(base, int) and base >= 2, "Expected base at least two.")
    quotient, residue = divmod(n - 1, base)
    require(residue == 0, "The advertised shared-base residue is absent.")
    high, low = divmod(quotient, base)
    threshold = base * low
    require(high != threshold, "Equality contradicts the positive-coefficient promise.")
    carry = int(high > threshold)
    coefficient_sum = low + carry * base
    coefficient_product = high - carry
    discriminant = coefficient_sum * coefficient_sum - 4 * coefficient_product
    require(discriminant >= 0, "The reconstructed discriminant is negative.")
    difference = isqrt(discriminant)
    require(difference * difference == discriminant,
            "The reconstructed discriminant is not a square.")
    require((coefficient_sum - difference) % 2 == 0,
            "The coefficient reconstruction has incorrect parity.")
    a = (coefficient_sum + difference) // 2
    b = (coefficient_sum - difference) // 2
    require(0 < b <= a < base, "Coefficients violate the advertised bound.")
    require(a + b == coefficient_sum and a * b == coefficient_product,
            "Coefficient sum/product verification failed.")
    p, q = a * base + 1, b * base + 1
    require(p * q == n, "The reconstructed product differs from N.")
    return {
        "base": base, "quotient_T": quotient, "low_digit_R": low,
        "high_digit_H": high, "carry_c": carry,
        "coefficient_sum_S": coefficient_sum,
        "coefficient_product_P": coefficient_product,
        "discriminant_D": discriminant, "coefficient_difference_d": difference,
        "larger_coefficient_a": a, "smaller_coefficient_b": b,
        "p": p, "q": q,
    }


def recover_published_format(n: int) -> dict[str, int]:
    """Recover one fixed-cohort-format product from N and the PUBLIC promise.

    No fixture object, reference coefficient, factor, or prime certificate is
    accepted or accessed here. Primality is verified separately afterwards.
    """
    require(isinstance(n, int) and n > 1, "Expected a positive product.")
    width = n.bit_length()
    require(width in PRODUCT_WIDTHS, "This verifier is restricted to its fixed widths.")
    exponent = width // 2 - COEFFICIENT_BITS
    recovered = _decode_shared_base(n, 1 << exponent)
    a = recovered["larger_coefficient_a"]
    b = recovered["smaller_coefficient_b"]
    lower, upper = 3 << (COEFFICIENT_BITS - 2), 1 << COEFFICIENT_BITS
    require(lower <= b < a < upper and a % 2 == b % 2 == 1,
            "The recovered coefficients do not match the published format.")
    p, q = recovered["p"], recovered["q"]
    require(p.bit_length() == q.bit_length() == width // 2,
            "Recovered factor bit lengths differ from the format.")
    coordinate = (p - 2) * (p - 3) // 2 + q - 1
    recovered.update({
        "N_bits": width, "base_exponent": exponent, "J": coordinate,
        "interval_lower": coordinate, "interval_upper": coordinate,
    })
    return recovered


def verify_reference_prime(certificate: dict) -> int:
    """Check a stored Proth certificate after the N-only function returned."""
    value = int(certificate["value"])
    coefficient = int(certificate["k"])
    exponent, witness = certificate["exponent"], certificate["witness"]
    require(isinstance(exponent, int) and exponent >= 1, "Invalid certificate exponent.")
    require(0 < coefficient < 1 << exponent and coefficient % 2 == 1,
            "Invalid Proth coefficient.")
    require(value == (coefficient << exponent) + 1, "Prime certificate formula mismatch.")
    require(value.bit_length() == certificate["factor_bits"], "Prime width mismatch.")
    require(pow(witness, (value - 1) // 2, value) == value - 1,
            "The stored Proth witness does not verify.")
    return value


def bounded_toy_checks() -> dict:
    count = equal = carry_zero = carry_one = 0
    for base in range(2, 33):
        for a in range(1, base):
            for b in range(1, base):
                n = (a * base + 1) * (b * base + 1)
                recovered = _decode_shared_base(n, base)
                require((recovered["larger_coefficient_a"],
                         recovered["smaller_coefficient_b"]) == (max(a, b), min(a, b)),
                        "Toy coefficient recovery failed.")
                require(recovered["carry_c"] == (a + b) // base,
                        "Toy carry classification failed.")
                require(recovered["coefficient_sum_S"] == a + b and
                        recovered["coefficient_product_P"] == a * b,
                        "Toy digit identities failed.")
                equal += int(a == b)
                carry_zero += int(recovered["carry_c"] == 0)
                carry_one += int(recovered["carry_c"] == 1)
                count += 1
    require((count, equal, carry_zero, carry_one) == (10416, 496, 4960, 5456),
            "The bounded toy census changed.")
    examples = []
    for n, base in ((341, 10), (2201, 10)):
        result = _decode_shared_base(n, base)
        examples.append({"N": n, "base": base,
                         **{key: result[key] for key in (
                             "low_digit_R", "high_digit_H", "carry_c",
                             "coefficient_sum_S", "coefficient_product_P",
                             "discriminant_D", "coefficient_difference_d", "p", "q")}})
    return {
        "base_minimum": 2, "base_maximum": 32,
        "coefficient_domain": "All ordered positive a,b < B; equal coefficients included.",
        "ordered_pairs": count, "equal_coefficient_cases": equal,
        "carry_zero_cases": carry_zero, "carry_one_cases": carry_one,
        "all_exact_identities_passed": True, "worked_examples": examples,
    }


def build_report(fixture_bytes: bytes) -> dict:
    source = json.loads(fixture_bytes)
    fixture_rows = source["fixtures"]
    require(len(fixture_rows) == 12, "The fixed public cohort must contain 12 products.")
    rows = []
    for fixture in fixture_rows:
        # This is the only fixture field used before the N-only call returns.
        n = int(fixture["N"])
        recovered = recover_published_format(n)

        # Reference factors and certificates are first consulted AFTER recovery.
        reference_p = verify_reference_prime(fixture["p_certificate"])
        reference_q = verify_reference_prime(fixture["q_certificate"])
        p, q = recovered["p"], recovered["q"]
        require((p, q) == (reference_p, reference_q),
                "N-only reconstruction differs from the published references.")
        require(p > q >= 2 and p * q == n, "Distinct factor/product check failed.")
        require(n.bit_length() == fixture["N_bits"], "Advertised product width mismatch.")
        require(recovered["base_exponent"] == fixture["p_certificate"]["exponent"] ==
                fixture["q_certificate"]["exponent"], "The common-base exponent differs.")
        require(recovered["larger_coefficient_a"] == int(fixture["p_certificate"]["k"]) and
                recovered["smaller_coefficient_b"] == int(fixture["q_certificate"]["k"]),
                "Recovered coefficients differ from the references.")
        expected_carry = 1 if n.bit_length() == 128 else 0
        require(recovered["carry_c"] == expected_carry, "The fixed carry cases changed.")
        j = recovered["J"]
        reference_j = (reference_p - 2) * (reference_p - 3) // 2 + reference_q - 1
        require(j == reference_j, "Selected-coordinate verification failed.")
        require(recovered["interval_lower"] == recovered["interval_upper"] == j,
                "The selected coordinate certificate is not a singleton.")
        row_r = (1 + isqrt(8 * j - 7)) // 2
        decoded_p = row_r + 2
        decoded_q = j - row_r * (row_r - 1) // 2 + 1
        require((decoded_p, decoded_q) == (p, q), "Coordinate round trip failed.")
        rows.append({
            "label": fixture["label"], "N_bits": n.bit_length(),
            "N_only_recovery_passed": True, "base_exponent": recovered["base_exponent"],
            "carry_c": recovered["carry_c"],
            "reconstructed": {
                key: str(recovered[key]) for key in (
                    "low_digit_R", "high_digit_H", "coefficient_sum_S",
                    "coefficient_product_P", "discriminant_D", "coefficient_difference_d",
                    "larger_coefficient_a", "smaller_coefficient_b", "p", "q", "J")
            },
            "bit_lengths": {
                key: recovered[key].bit_length() for key in (
                    "coefficient_sum_S", "coefficient_product_P", "discriminant_D",
                    "coefficient_difference_d", "p", "q", "J")
            },
            "coordinate_interval": {
                "lower": str(j), "upper": str(j), "width": 0,
                "contains_selected_J": True, "width_at_most_isqrt_N": True,
            },
            "reference_access_after_recovery": True,
            "both_reference_prime_certificates_verified": True,
            "exact_product_verified": True, "coordinate_round_trip_verified": True,
        })
    require([r["N_bits"] for r in rows] == [w for w in PRODUCT_WIDTHS for _ in range(2)],
            "The fixed cohort width order changed.")
    return {
        "schema_version": 1,
        "evidence_kind": "Exact N-only reconstruction on an explicitly restricted public family",
        "source_fixture_file": "data/public-proth-fixtures.json",
        "source_fixture_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
        "public_format_promise": {
            "product_bits": list(PRODUCT_WIDTHS), "pairs_per_width": 2,
            "base": "B = 2^(bit_length(N)/2 - 32)",
            "factor_form": "N = (aB+1)(bB+1)",
            "coefficient_bounds": "3*2^30 <= b < a < 2^32; a,b odd; 0<a,b<B",
            "primality": "The fixed public references have separately verified Proth certificates.",
        },
        "recovery_input": {
            "function": "recover_published_format", "arguments": ["N"],
            "reference_factors_or_certificates_used": False,
            "format_promise_is_additional_domain_information": True,
        },
        "cohort_size": len(rows), "certified_reference_primes": 2 * len(rows),
        "maximum_product_bits": max(row["N_bits"] for row in rows),
        "successful_singleton_certificates": len(rows),
        "bounded_toy_checks": bounded_toy_checks(), "cases": rows,
        "operation_accounting": {
            "integer_square_roots_in_factor_reconstruction_per_case": 1,
            "carry_comparisons_in_factor_reconstruction_per_case": 1,
            "carry_hypotheses_enumerated": 0,
            "candidate_divisor_scan_performed": False,
            "prime_certificate_checks_per_case_after_recovery": 2,
            "coordinate_inverse_checks_per_case_after_recovery": 1,
            "timing_benchmark_performed": False,
            "scope": "Operation counts distinguish reconstruction from later reference validation.",
        },
        "scope": {
            "large_inputs_are_previously_published_constructed_fixtures": True,
            "new_large_fixture_population_generated": False,
            "recovery_uses_N_alone_under_the_public_format_promise": True,
            "general_semiprime_retrieval_established": False,
            "ordinary_RSA_security_or_retrieval_benchmark": False,
            "physical_apparatus_tested": False, "formal_kernel_check_claimed": False,
            "explanation": (
                "The common base and small coefficients expose their sum and product in N. "
                "This restricted-family success does not establish a general N-only "
                "coordinate constructor or general RSA factor retrieval."
            ),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="write the fixed exact evidence")
    mode.add_argument("--check", action="store_true", help="check saved evidence (default)")
    args = parser.parse_args()
    report = build_report(FIXTURES.read_bytes())
    if args.write:
        REPORT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    else:
        require(json.loads(REPORT.read_text(encoding="utf-8")) == report,
                "Saved structure evidence differs from exact regeneration.")
    print(json.dumps({
        "status": "written" if args.write else "passed",
        "public_constructed_products": report["cohort_size"],
        "singleton_certificates": report["successful_singleton_certificates"],
        "verified_reference_prime_certificates": report["certified_reference_primes"],
        "maximum_product_bits": report["maximum_product_bits"],
        "bounded_toy_pairs": report["bounded_toy_checks"]["ordered_pairs"],
        "general_semiprime_retrieval_established": False,
    }, indent=2))


if __name__ == "__main__":
    main()
