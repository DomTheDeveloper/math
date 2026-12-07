#!/usr/bin/env python3
"""Finite checks for compressed polynomial targets. Author: Dom the Developer.

Run without arguments. This standard-library supplement uses only the fixed
fixtures below. Exact integer binomials are small reference calculations;
this script does not implement a fast coefficient or binomial-residue oracle.
"""

from __future__ import annotations

import hashlib
import json
import sys
from itertools import combinations
from math import comb, gcd, isqrt
from pathlib import Path


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
INTERVAL_START, INTERVAL_STOP = 2, 512
MAXIMUM_N = 3127


def polynomial_coefficients(modulus):
    """Explicit toy coefficients of (1+X)^N-1-X^N over Z/NZ."""
    coefficients = [comb(modulus, k) % modulus for k in range(modulus + 1)]
    coefficients[0] = (coefficients[0] - 1) % modulus
    coefficients[-1] = (coefficients[-1] - 1) % modulus
    return coefficients


def check_all_derivative_coefficients(modulus, coefficients):
    """Check every coefficient of the first ordinary formal derivative.

    Its being zero implies that all higher ordinary derivatives are zero.
    This statement concerns formal polynomials over the residue ring.
    """
    for k in range(1, len(coefficients)):
        residue = k * coefficients[k] % modulus
        assert residue == 0, (
            f"Nonzero ordinary derivative coefficient: N={modulus}, "
            f"source_degree={k}, residue={residue}"
        )
    return len(coefficients) - 1


def first_nonzero_term(coefficients):
    return next(((k, value) for k, value in enumerate(coefficients) if value), None)


def halving_chain(upper):
    bounds = []
    while upper > 0:
        bounds.append(upper)
        upper //= 2
    return bounds


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Run without arguments; this supplement has fixed small fixtures only.")
    if not __debug__:
        raise SystemExit("Run without -O so every finite-check assertion is enabled.")
    assert len(PRIMES) == 17, "The fixed corpus must contain exactly 17 primes."
    assert all(all(p % d for d in range(2, isqrt(p) + 1)) for p in PRIMES), (
        "A listed fixture label is not prime."
    )

    counts = {
        "integer_interval_polynomials": 0,
        "integer_interval_composite_first_terms": 0,
        "integer_interval_prime_zero_polynomials": 0,
        "integer_interval_ordinary_derivative_coefficients": 0,
        "semiprime_polynomials": 0,
        "semiprime_first_terms": 0,
        "semiprime_ordinary_derivative_coefficients": 0,
        "prefix_flags_vs_floor_difference_hilo": 0,
        "signed_binomial_plateau_congruences": 0,
        "first_plateau_factor_certificates": 0,
        "halving_chain_gcd_identities": 0,
        "halving_chain_residue_lookups": 0,
        "N115_regressions": 0,
        "N221_cyclic_fold_coefficients": 0,
        "N221_cyclic_fold_coefficient_gcds": 0,
        "N561_scalar_zero_evaluations": 0,
        "N561_first_nonzero_terms": 0,
    }
    interval_examples = []
    for modulus in range(INTERVAL_START, INTERVAL_STOP + 1):
        # Independent bounded trial division supplies expected fixture labels.
        least_divisor = next(
            (d for d in range(2, isqrt(modulus) + 1) if modulus % d == 0),
            modulus,
        )
        coefficients = polynomial_coefficients(modulus)
        first = first_nonzero_term(coefficients)
        counts["integer_interval_polynomials"] += 1
        counts["integer_interval_ordinary_derivative_coefficients"] += (
            check_all_derivative_coefficients(modulus, coefficients)
        )
        if least_divisor == modulus:
            assert first is None, f"Prime fixture has a nonzero polynomial: N={modulus}."
            counts["integer_interval_prime_zero_polynomials"] += 1
        else:
            expected = (least_divisor, modulus // least_divisor)
            assert first == expected, (
                f"Wrong first nonzero term: N={modulus}, got={first}, expected={expected}."
            )
            counts["integer_interval_composite_first_terms"] += 1
        if modulus in (2, 4, 8, 9, 12, 35, 49, 115, 221, 512):
            interval_examples.append({
                "N": modulus,
                "is_prime": least_divisor == modulus,
                "first_nonzero_degree": None if first is None else first[0],
                "first_nonzero_coefficient_mod_N": None if first is None else first[1],
            })

    fixtures = []
    residues_115 = None
    for q, p in combinations(PRIMES, 2):
        modulus, upper = p * q, isqrt(p * q)
        assert modulus <= MAXIMUM_N and q <= upper < p, (
            f"Fixture outside the promised corpus: N={modulus}, p={p}, q={q}."
        )
        coefficients = polynomial_coefficients(modulus)
        assert first_nonzero_term(coefficients) == (q, p), (
            f"Wrong semiprime first nonzero term: N={modulus}, expected=({q}, {p})."
        )
        counts["semiprime_polynomials"] += 1
        counts["semiprime_first_terms"] += 1
        counts["semiprime_ordinary_derivative_coefficients"] += (
            check_all_derivative_coefficients(modulus, coefficients)
        )

        # These exact, bounded binomials are a reference table, not an oracle.
        signed_residues = [
            (-1) ** bound * comb(modulus - 1, bound) % modulus
            for bound in range(upper + 1)
        ]
        prefix_has_nonzero = False
        fixture_lookups = 0
        for bound, residue in enumerate(signed_residues):
            prefix_has_nonzero |= coefficients[bound] != 0
            # This independent arithmetic reference does not use p or q.
            floor_detector = sum(
                modulus // d - (modulus - 1) // d for d in range(2, bound + 1)
            )
            assert floor_detector in (0, 1), (
                f"Floor reference is not Boolean: N={modulus}, B={bound}."
            )
            assert int(prefix_has_nonzero) == floor_detector == int(q <= bound), (
                f"Prefix/HILO disagreement: N={modulus}, B={bound}."
            )
            counts["prefix_flags_vs_floor_difference_hilo"] += 1

            block = bound // q
            expected_mod_q = (-1) ** block * comb(p - 1, block) % q
            assert residue % p == 1 and residue % q == expected_mod_q, (
                f"Signed-binomial plateau disagreement: N={modulus}, B={bound}."
            )
            if bound < q:
                assert residue == 1, f"Initial plateau disagreement: N={modulus}, B={bound}."
            if q <= bound < 2 * q:
                assert gcd(modulus, residue - 1) == p, (
                    f"First-plateau gcd disagreement: N={modulus}, B={bound}."
                )
                counts["first_plateau_factor_certificates"] += 1
            counts["signed_binomial_plateau_congruences"] += 1

            bounds = halving_chain(bound)
            aggregate = modulus
            for current in bounds:
                aggregate = gcd(aggregate, signed_residues[current] - 1)
            expected_gcd = p if q <= bound else modulus
            assert aggregate == expected_gcd, (
                f"Halving-chain gcd disagreement: N={modulus}, B={bound}, "
                f"got={aggregate}, expected={expected_gcd}."
            )
            assert modulus // aggregate == (q if q <= bound else 1), (
                f"Halving-chain quotient disagreement: N={modulus}, B={bound}."
            )
            assert int(aggregate < modulus) == floor_detector, (
                f"Halving-chain/HILO disagreement: N={modulus}, B={bound}."
            )
            counts["halving_chain_gcd_identities"] += 1
            counts["halving_chain_residue_lookups"] += len(bounds)
            fixture_lookups += len(bounds)

        fixtures.append({
            "N": modulus, "known_p": p, "known_q": q, "S": upper,
            "bounds_checked_including_zero": upper + 1,
            "halving_chain_residue_lookups": fixture_lookups,
        })
        if modulus == 115:
            residues_115 = signed_residues

    assert residues_115 == [1] * 5 + [93] * 5 + [1], (
        f"The N=115 endpoint-return regression changed: {residues_115}."
    )
    regression_bounds = halving_chain(10)
    regression_values = [residues_115[b] for b in regression_bounds]
    regression_gcd = gcd(115, *(value - 1 for value in regression_values))
    assert regression_bounds == [10, 5, 2, 1], "Wrong N=115 regression chain."
    assert regression_values == [1, 93, 1, 1], "Wrong N=115 regression residues."
    assert gcd(115, residues_115[10] - 1) == 115 and regression_gcd == 23, (
        "The endpoint must miss the factor and the halving chain must recover it."
    )
    counts["N115_regressions"] = 1

    # Fixed witness against the particular rule r=bitlength(N), followed by
    # gcd(N,c) for each coefficient c of P_N modulo X^r-1. Other small-r
    # methods are not evaluated or ruled out by this example.
    fold_modulus = 221
    fold_degree = fold_modulus.bit_length()
    folded = [0] * fold_degree
    for k in range(1, fold_modulus):
        folded[k % fold_degree] = (
            folded[k % fold_degree] + comb(fold_modulus, k)
        ) % fold_modulus
    assert fold_degree == 8, "Wrong N=221 cyclic-fold degree."
    assert folded == [199, 14, 58, 58, 14, 199, 186, 186], (
        f"Wrong N=221 folded coefficients: {folded}."
    )
    folded_gcds = [gcd(fold_modulus, coefficient) for coefficient in folded]
    assert folded_gcds == [1] * 8, f"Wrong N=221 coefficient gcds: {folded_gcds}."
    counts["N221_cyclic_fold_coefficients"] = len(folded)
    counts["N221_cyclic_fold_coefficient_gcds"] = len(folded_gcds)

    # This separate composite example is outside the distinct-semiprime promise.
    # Scalar evaluations cannot distinguish this nonzero formal polynomial
    # from zero. This checks only the fixed N=561 example, not general PIT.
    carmichael_prefix = [comb(561, k) % 561 for k in range(1, 4)]
    assert carmichael_prefix == [0, 0, 187], "Wrong N=561 first nonzero term."
    counts["N561_first_nonzero_terms"] = 1
    for value in range(561):
        evaluation = (pow(1 + value, 561, 561) - 1 - pow(value, 561, 561)) % 561
        assert evaluation == 0, f"Nonzero N=561 scalar evaluation at a={value}."
        counts["N561_scalar_zero_evaluations"] += 1

    assert counts["integer_interval_polynomials"] == 511, "Wrong interval size."
    assert counts["integer_interval_composite_first_terms"] == 414, "Wrong composite count."
    assert counts["integer_interval_prime_zero_polynomials"] == 97, "Wrong prime count."
    assert counts["semiprime_polynomials"] == 136, "Wrong fixed prime-pair count."
    assert max(row["N"] for row in fixtures) == MAXIMUM_N, "Wrong maximum fixture."
    for name in (
        "prefix_flags_vs_floor_difference_hilo",
        "signed_binomial_plateau_congruences",
        "halving_chain_gcd_identities",
    ):
        assert counts[name] == 3045, f"Wrong bound count for {name}: {counts[name]}."
    assert counts["halving_chain_residue_lookups"] == 11666, "Wrong halving-chain lookup count."

    source = Path(__file__).resolve()
    results = {
        "author": "Dom the Developer",
        "status": "PASS",
        "scope": "Finite correctness checks on fixed small fixtures; no benchmark or exponent claim.",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "maximum_N": MAXIMUM_N,
        "integer_interval_inclusive": [INTERVAL_START, INTERVAL_STOP],
        "semiprime_fixture_primes": list(PRIMES),
        "counts": counts,
        "definitions": {
            "P_N": "(1+X)^N - 1 - X^N in (Z/NZ)[X]",
            "prefix_flag": "1 iff some coefficient of P_N in degrees 0..B is nonzero",
            "floor_difference_hilo": "sum(N//d - (N-1)//d for d=2..B), for B<=floor(sqrt(N))",
            "signed_binomial_F_N_B": "(-1)^B * binom(N-1,B) modulo N",
            "halving_chain": "B, floor(B/2), floor(B/4), ... through the positive bounds",
            "aggregate_gcd": "gcd(N, F_N(b)-1 for every positive halving-chain bound b)",
            "cyclic_fold": "P_N modulo (X^r-1,N), represented in degrees 0..r-1",
        },
        "limits": [
            "Only the hardcoded fixtures are accepted; the script takes no target arguments.",
            "Exact integer binomial coefficients provide bounded reference calculations only.",
            "No efficient modular-binomial oracle, coefficient extractor, or truncated identity tester is implemented.",
            "The ordinary-derivative check examines all coefficients of the first formal derivative; its vanishing implies that all higher ordinary derivatives vanish.",
            "The interval and semiprime derivative counts are separate and include overlapping moduli.",
            "Halving-chain residue lookups count repeated accesses to the precomputed reference tables, not fast oracle evaluations.",
            "The N=221 cyclic-fold regression defeats the particular r=bitlength(N) coefficient-gcd rule; it does not rule out other small-r methods.",
            "The N=561 scalar-evaluation example is outside the distinct-semiprime promise.",
            "Finite checks support the stated identities on these fixtures and do not replace their proofs or establish a complexity improvement.",
        ],
        "examples": {
            "first_nonzero_terms": interval_examples,
            "N115": {
                "N": 115, "known_p": 23, "known_q": 5,
                "residues_for_B_0_through_10": residues_115,
                "endpoint_B": 10, "endpoint_gcd": gcd(115, residues_115[10] - 1),
                "halving_chain": regression_bounds,
                "halving_chain_residues": regression_values,
                "aggregate_gcd": regression_gcd,
                "N_divided_by_aggregate_gcd": 115 // regression_gcd,
            },
            "N221": {
                "N": fold_modulus, "known_factors": [13, 17], "r": fold_degree,
                "r_rule": "bitlength(N)", "folded_coefficients": folded,
                "coefficient_gcds_with_N": folded_gcds,
            },
            "N561": {
                "N": 561, "outside_distinct_semiprime_promise": True,
                "first_nonzero_degree": 3, "first_nonzero_coefficient_mod_N": 187,
                "all_561_scalar_residues_evaluate_to_zero": True,
            },
        },
        "semiprime_fixtures": fixtures,
    }
    output = source.with_name("polynomial_targets_results.json")
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "maximum_N": MAXIMUM_N, "counts": counts}, indent=2))


if __name__ == "__main__":
    main()
