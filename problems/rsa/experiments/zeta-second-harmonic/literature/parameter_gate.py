#!/usr/bin/env python3
"""Audit one published parameter guard using exact arithmetic.

By Dom the Developer.

This checks Appendix A.1--A.2 (printed page 18) of KeyBreak's December 2,
2026 Part III paper. It accepts no modulus, performs no factor search, and
evaluates only the eight fixed bit lengths below. A failed guard concerns
this particular published schedule; it is not a refutation of the theorem,
a factoring-hardness result, or an estimate of the algorithm's running time.

Run this file to regenerate parameter_gate.json beside it. Large integer
constants, rational components, and e_R are encoded as decimal strings so
JSON consumers using binary64 numbers do not silently round those values.
"""

from fractions import Fraction
import json
from pathlib import Path


BIT_LENGTHS = (128, 256, 512, 928, 1024, 2048, 4096, 8192)
DECIMAL_CONSTANTS = {
    "C_star": "1.943136523798923759",
    "A": "0.8505916474054201826709022",
    "delta": "1.0145263710679177180882196",
    "kappa": "0.6035533905932737622004222",
}
CONSTANTS = {name: Fraction(value) for name, value in DECIMAL_CONSTANTS.items()}
R = 10**24
MESH_SIZE = 2**72

SOURCE = {
    "title": "Provable Integer Factorization via Multilevel Descent III",
    "author": "The KeyBreak Cryptanalysis Agent",
    "paper_date": "2026-12-02",
    "retrieved_date": "2026-12-06",
    "url": (
        "https://github.com/ai4crypt/factoring/blob/main/"
        "factoring_multilevel_1.9431.pdf"
    ),
    "sections": ["Appendix A.1", "Appendix A.2"],
    "printed_page": 18,
    "pdf_page_index_zero_based": 17,
    "repository": "ai4crypt/factoring",
    "repository_commit_sha": "989ffd080926a99a8202f0a30639a2e9068b67d1",
    "commit_note": "The source directory at this commit confirms the recorded PDF blob.",
    "git_blob_sha1": "fa1503cf7a900f2fbfd8521e5e3b95ae10db3335",
    "pdf_sha256": "b35358ba44487ab537edc3fa9dac39357249743933fd5ccd7be5ef47d3afeab9",
    "pdf_size_bytes": 655268,
    "source_checks": [
        "PDF retrieved through the GitHub connector.",
        "Printed page 18 visually inspected, including R = 10^24 and m = 2^72.",
        "Git blob SHA-1 independently recomputed from the downloaded PDF bytes.",
        "PDF SHA-256 independently computed from the downloaded PDF bytes.",
    ],
}


def ceil_fraction(value: Fraction) -> int:
    """Return the mathematical ceiling without floating-point conversion."""
    return -((-value.numerator) // value.denominator)


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def evaluate_fixed_bit_length(n: int) -> dict:
    check(n in BIT_LENGTHS, "Only the fixed audit bit lengths are permitted.")
    delta = CONSTANTS["delta"]
    kappa = CONSTANTS["kappa"]
    a = CONSTANTS["A"]
    mb = n.bit_length()
    d = 3
    while d**3 * mb < delta**3 * n:
        d += 2
    t = d * mb
    k0 = ceil_fraction(kappa * d)
    e_a = ceil_fraction(a * t / delta)
    e_r = ceil_fraction(Fraction(R * t) / delta)
    e0 = (n - 5) // (2 * k0) - 1

    # Check the rounding inequalities and the minimal allowed odd degree.
    check(d >= 3 and d % 2 == 1, "Degree must be odd and at least three.")
    check(d**3 * mb >= delta**3 * n, "Degree lower guard failed.")
    check(d == 3 or (d - 2)**3 * mb < delta**3 * n, "Degree is not minimal.")
    for label, exact, rounded in (
        ("k0", kappa * d, k0),
        ("e_A", a * t / delta, e_a),
        ("e_R", Fraction(R * t) / delta, e_r),
    ):
        check(rounded - 1 < exact <= rounded, f"Incorrect ceiling for {label}.")
    exact_e0_plus_one = Fraction(n - 5, 2 * k0)
    check(e0 + 1 <= exact_e0_plus_one < e0 + 2, "Incorrect floor for e0.")

    guards = {
        "e0_gt_e_R": e0 > e_r,
        "e_R_ge_e_A": e_r >= e_a,
        "e_A_ge_1": e_a >= 1,
    }
    return {
        "input_bit_length": n,
        "m_b": mb,
        "d": d,
        "t": t,
        "k0": k0,
        "e_A": e_a,
        "e_R": str(e_r),
        "e0": e0,
        "guards": guards,
        "published_schedule_gate_passes": all(guards.values()),
        "rounding_checks_passed": True,
    }


def build_report() -> dict:
    cases = [evaluate_fixed_bit_length(n) for n in BIT_LENGTHS]
    case_928 = next(case for case in cases if case["input_bit_length"] == 928)
    expected_928 = {
        "m_b": 10,
        "d": 5,
        "t": 50,
        "k0": 4,
        "e_A": 42,
        "e_R": "49284081149481266337878756",
        "e0": 114,
        "published_schedule_gate_passes": False,
    }
    for name, expected in expected_928.items():
        check(case_928[name] == expected, f"Reviewed 928-bit value differs: {name}.")

    return {
        "schema_version": 1,
        "author": "Dom the Developer",
        "audit_kind": "exact arithmetic evaluation of a published parameter guard",
        "scope": (
            "Fixed bit lengths only; no target integer, factor search, or "
            "factor-recovery routine is present."
        ),
        "interpretation": (
            "A failed gate means that the specific published schedule does not "
            "satisfy this necessary large-input guard at that bit length. It does "
            "not refute the asymptotic theorem, establish factoring hardness, "
            "rule out other schedules, or predict runtime."
        ),
        "theorem_status": (
            "The paper's claimed bound assumes Dirichlet GRH, including RH. "
            "This audit does not verify the analytic theorem."
        ),
        "source": SOURCE,
        "arithmetic": "Python standard-library fractions.Fraction; no floating point",
        "large_integer_encoding": (
            "R, mesh_size, rational numerators and denominators, and e_R are "
            "decimal strings. Other integer fields fit exactly in binary64."
        ),
        "exact_decimal_constants": {
            name: {
                "decimal": decimal,
                "numerator": str(CONSTANTS[name].numerator),
                "denominator": str(CONSTANTS[name].denominator),
            }
            for name, decimal in DECIMAL_CONSTANTS.items()
        },
        "R": str(R),
        "mesh_size": str(MESH_SIZE),
        "definitions": {
            "m_b": "bit_length(n)",
            "d": "least odd integer d >= 3 satisfying d^3*m_b >= delta^3*n",
            "t": "d*m_b",
            "k0": "ceil(kappa*d)",
            "e_A": "ceil(A*t/delta)",
            "e_R": "ceil(R*t/delta)",
            "e0": "floor((n-5)/(2*k0))-1",
            "gate": "e0 > e_R >= e_A >= 1",
        },
        "cases": cases,
        "summary": {
            "case_count": len(cases),
            "passing_gate_count": sum(case["published_schedule_gate_passes"] for case in cases),
            "failing_gate_count": sum(not case["published_schedule_gate_passes"] for case in cases),
            "all_rounding_checks_passed": all(case["rounding_checks_passed"] for case in cases),
            "reviewed_928_bit_values_matched": True,
        },
    }


def main() -> None:
    report = build_report()
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"report": str(output.resolve()), **report["summary"]}, indent=2))


if __name__ == "__main__":
    main()
