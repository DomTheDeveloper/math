#!/usr/bin/env python3
"""Fixed, exact checks of finite residue identities.

Author: Dom the Developer

There is no arbitrary-target input, integer-factor search, or factor recovery.
The only enumerations are the fixed small finite sets declared below. Larger
scale rows are products of local cardinalities, never enumerated CRT sets.
All pass/fail decisions use integer or set equality. Floating-point logarithms
appear only in CSV columns explicitly marked illustrative.
"""

from __future__ import annotations

import csv
import hashlib
import itertools
import json
import math
import platform
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path


AUTHOR = "Dom the Developer"
ODD_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107,
    109, 113, 127, 131, 137,
)
FIELD_PRIMES = tuple(ell for ell in ODD_PRIMES if ell <= 47)
CRT_FACTOR_SETS = (
    (3,), (5,), (7,), (11,),
    (3, 5), (3, 7), (3, 11), (5, 7), (5, 11), (7, 11),
    (3, 5, 7), (3, 5, 11), (3, 7, 11), (5, 7, 11),
    (3, 5, 7, 11),
)
OUTPUT_DIRECTORY = Path(__file__).resolve().parent


class ExactChecks:
    def __init__(self) -> None:
        self.passed: Counter[str] = Counter()
        self.failed: Counter[str] = Counter()
        self.failure_examples: list[dict] = []

    def require(self, condition: bool, name: str, **context: int) -> None:
        if condition:
            self.passed[name] += 1
        else:
            self.failed[name] += 1
            if len(self.failure_examples) < 50:
                self.failure_examples.append({"check": name, "context": context})

    def summary(self) -> dict:
        names = sorted(set(self.passed) | set(self.failed))
        return {
            "passed": sum(self.passed.values()),
            "failed": sum(self.failed.values()),
            "by_name": {
                name: {"passed": self.passed[name], "failed": self.failed[name]}
                for name in names
            },
            "failure_examples": self.failure_examples,
            "failure_examples_truncated": sum(self.failed.values()) > 50,
        }


def verify_fixed_prime_list(checks: ExactChecks) -> None:
    """Independently check the fixed list by a bounded Eratosthenes sieve."""
    prime = [True] * 138
    prime[0] = prime[1] = False
    for d in range(2, math.isqrt(137) + 1):
        if prime[d]:
            for multiple in range(d * d, 138, d):
                prime[multiple] = False
    expected = tuple(i for i in range(3, 138, 2) if prime[i])
    checks.require(ODD_PRIMES == expected, "fixed_prime_list_is_complete")
    checks.require(len(ODD_PRIMES) == 32, "fixed_prime_list_has_32_entries")
    for i, ell in enumerate(ODD_PRIMES, 1):
        checks.require(ell >= 2 * i + 1, "ordered_odd_prime_bound", index=i, ell=ell)


def verify_fields(checks: ExactChecks) -> tuple[dict, dict]:
    local_images: dict[tuple[int, int], set[int]] = {}
    coverage = {
        "prime_moduli": list(FIELD_PRIMES),
        "nonzero_parameter_cases": 0,
        "ordered_unit_pair_instances": 0,
        "discriminant_positions_checked": 0,
        "involution_elements_checked": 0,
        "quadratic_residue_parameter_cases": 0,
        "quadratic_nonresidue_parameter_cases": 0,
    }
    for ell in FIELD_PRIMES:
        units = set(range(1, ell))
        inverses = {x: pow(x, -1, ell) for x in units}
        squares = {x * x % ell for x in range(ell)}
        checks.require(0 in squares, "field_square_set_includes_zero", ell=ell)
        pairs_by_parameter: dict[int, set[tuple[int, int]]] = defaultdict(set)
        for x in range(ell):
            for y in range(ell):
                product = x * y % ell
                if product:
                    pairs_by_parameter[product].add((x, y))
        for a in range(1, ell):
            context = {"ell": ell, "a": a}
            pairs = pairs_by_parameter[a]
            involution = {x: a * inverses[x] % ell for x in units}
            graph = {(x, involution[x]) for x in units}
            checks.require(pairs == graph, "field_unit_pair_graph", **context)
            checks.require(len(pairs) == ell - 1, "field_unit_pair_count", **context)
            checks.require({x for x, _ in pairs} == units,
                           "field_first_unit_projection", **context)
            checks.require({y for _, y in pairs} == units,
                           "field_second_unit_projection", **context)

            pair_traces = {(x + y) % ell for x, y in pairs}
            trace_image = {(x + involution[x]) % ell for x in units}
            discriminant_image = {
                s for s in range(ell) if (s * s - 4 * a) % ell in squares
            }
            checks.require(pair_traces == trace_image, "field_trace_projection", **context)
            checks.require(trace_image == discriminant_image,
                           "field_discriminant_equivalence", **context)

            chi = 1 if a in squares else -1
            checks.require(pow(a, (ell - 1) // 2, ell) == chi % ell,
                           "field_legendre_symbol_euler_check", **context)
            checks.require(2 * len(trace_image) == ell + chi,
                           "field_exact_trace_count", **context)

            fixed = {x for x in units if involution[x] == x}
            zero_discriminants = {
                s for s in range(ell) if (s * s - 4 * a) % ell == 0
            }
            checks.require(len(fixed) == 1 + chi,
                           "field_involution_fixed_count", **context)
            checks.require(len(zero_discriminants) == 1 + chi,
                           "field_zero_discriminant_count", **context)
            checks.require(zero_discriminants <= trace_image,
                           "field_zero_discriminants_are_allowed", **context)
            checks.require(2 * len(trace_image) == len(units) + len(fixed),
                           "field_involution_orbit_count", **context)

            fibres: dict[int, set[int]] = defaultdict(set)
            for x in units:
                fibres[(x + involution[x]) % ell].add(x)
            for x in units:
                checks.require(involution[involution[x]] == x,
                               "field_involution_identity", x=x, **context)
                checks.require(fibres[(x + involution[x]) % ell] == {x, involution[x]},
                               "field_trace_fibre_is_involution_orbit", x=x, **context)

            local_images[(ell, a)] = trace_image
            coverage["nonzero_parameter_cases"] += 1
            coverage["ordered_unit_pair_instances"] += len(pairs)
            coverage["discriminant_positions_checked"] += ell
            coverage["involution_elements_checked"] += len(units)
            key = ("quadratic_residue_parameter_cases" if chi == 1
                   else "quadratic_nonresidue_parameter_cases")
            coverage[key] += 1
    return local_images, coverage


def check_cardinality_bounds(checks: ExactChecks, r: int, modulus: int,
                             t: int, prefix: str, **context: int) -> None:
    checks.require(r >= math.factorial(t), prefix + "_class_count_at_least_t_factorial",
                   modulus=modulus, t=t, **context)
    checks.require(r * (1 << t) * (t + 1) >= modulus,
                   prefix + "_density_lower_bound", modulus=modulus, t=t, **context)
    checks.require(r * (1 << (t + 1)) <= modulus * (t + 2),
                   prefix + "_density_upper_bound", modulus=modulus, t=t, **context)


def verify_small_crt(checks: ExactChecks, local_images: dict) -> tuple[dict, set[int]]:
    coverage = {"modulus_cases": [], "coprime_parameter_cases": 0,
                "unit_elements_examined": 0, "discriminant_positions_checked": 0,
                "crt_tuples_enumerated": 0, "largest_enumerated_modulus": 0}
    counterexample_image: set[int] = set()
    for prime_factors in CRT_FACTOR_SETS:
        modulus = math.prod(prime_factors)
        t = len(prime_factors)
        checks.require(len(set(prime_factors)) == t,
                       "crt_modulus_has_distinct_declared_primes", modulus=modulus)
        checks.require(all(ell in FIELD_PRIMES for ell in prime_factors),
                       "crt_declared_primes_have_field_checks", modulus=modulus)
        checks.require(modulus <= 1155, "crt_enumeration_is_bounded", modulus=modulus)
        units = {x for x in range(modulus) if math.gcd(x, modulus) == 1}
        inverses = {x: pow(x, -1, modulus) for x in units}
        squares = {x * x % modulus for x in range(modulus)}
        weights = [
            (modulus // ell) * pow(modulus // ell, -1, ell) % modulus
            for ell in prime_factors
        ]
        cases = 0
        local_min = math.prod((ell - 1) // 2 for ell in prime_factors)
        local_max = math.prod((ell + 1) // 2 for ell in prime_factors)
        observed_counts = []
        for a in sorted(units):
            local_sets = [local_images[(ell, a % ell)] for ell in prime_factors]
            expected_count = math.prod(len(s) for s in local_sets)
            induced_image = {
                sum(residue * weight for residue, weight in zip(residues, weights)) % modulus
                for residues in itertools.product(*(sorted(s) for s in local_sets))
            }
            direct_image = {(x + a * inverses[x]) % modulus for x in units}
            discriminant_image = {
                s for s in range(modulus) if (s * s - 4 * a) % modulus in squares
            }
            context = {"modulus": modulus, "a": a}
            checks.require(len(induced_image) == expected_count,
                           "crt_cardinality_product", **context)
            checks.require(induced_image == direct_image,
                           "crt_image_equals_direct_trace", **context)
            checks.require(direct_image == discriminant_image,
                           "crt_discriminant_equivalence", **context)
            checks.require(local_min <= len(direct_image) <= local_max,
                           "crt_local_extremal_bounds", **context)
            check_cardinality_bounds(checks, len(direct_image), modulus, t, "crt", a=a)
            observed_counts.append(len(direct_image))
            coverage["unit_elements_examined"] += len(units)
            coverage["discriminant_positions_checked"] += modulus
            coverage["crt_tuples_enumerated"] += expected_count
            cases += 1
            if modulus == 15 and a == 1:
                counterexample_image = direct_image
        checks.require(min(observed_counts) == local_min,
                       "crt_minimum_attained_over_all_unit_parameters", modulus=modulus)
        checks.require(max(observed_counts) == local_max,
                       "crt_maximum_attained_over_all_unit_parameters", modulus=modulus)
        coverage["modulus_cases"].append({
            "modulus": modulus, "declared_prime_factors": list(prime_factors),
            "coprime_parameter_cases": cases, "observed_minimum_class_count": min(observed_counts),
            "observed_maximum_class_count": max(observed_counts),
        })
        coverage["coprime_parameter_cases"] += cases
        coverage["largest_enumerated_modulus"] = max(
            coverage["largest_enumerated_modulus"], modulus)
    return coverage, counterexample_image


def verify_counterexample(checks: ExactChecks, allowed: set[int]) -> dict:
    expected = {2, 5, 7, 8, 10, 13}
    checks.require(allowed == expected, "counterexample_allowed_residues")
    windows = []
    for start, stop, expected_count in ((3, 4, 0), (7, 8, 2)):
        count = sum(x % 15 in allowed for x in range(start, stop + 1))
        checks.require(count == expected_count, "counterexample_window_count",
                       start=start, stop=stop)
        windows.append({"inclusive_start": start, "inclusive_stop": stop,
                        "integer_width": stop - start + 1, "allowed_count": count})
    return {"a": 1, "modulus": 15, "allowed_residues": sorted(allowed),
            "global_period_class_count": 6, "global_period_size": 15,
            "global_period_density_reduced": "2/5", "windows": windows,
            "meaning": "Global-period density does not determine a particular short-window count."}


def write_scale_data(checks: ExactChecks) -> dict:
    path = OUTPUT_DIRECTORY / "scale-data.csv"
    columns = (
        "t", "last_odd_prime", "modulus", "unit_pair_count",
        "minimum_class_count", "maximum_class_count", "t_factorial",
        "minimum_density_numerator", "minimum_density_denominator",
        "maximum_density_numerator", "maximum_density_denominator",
        "universal_density_lower_numerator", "universal_density_lower_denominator",
        "universal_density_upper_numerator", "universal_density_upper_denominator",
        "log2_modulus_illustrative", "log2_minimum_class_count_illustrative",
        "log2_maximum_class_count_illustrative", "log2_minimum_density_illustrative",
        "log2_maximum_density_illustrative",
    )
    modulus = minimum = maximum = unit_pairs = 1
    last_row = {}
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        for t, ell in enumerate(ODD_PRIMES, 1):
            modulus *= ell
            minimum *= (ell - 1) // 2
            maximum *= (ell + 1) // 2
            unit_pairs *= ell - 1
            checks.require(minimum <= maximum <= modulus,
                           "scale_class_counts_within_period", t=t)
            checks.require(minimum * (1 << t) == unit_pairs,
                           "scale_minimum_equals_unit_count_divided_by_two_power", t=t)
            check_cardinality_bounds(checks, minimum, modulus, t, "scale_minimum")
            check_cardinality_bounds(checks, maximum, modulus, t, "scale_maximum")
            minimum_density = Fraction(minimum, modulus)
            maximum_density = Fraction(maximum, modulus)
            lower = Fraction(1, (1 << t) * (t + 1))
            upper = Fraction(t + 2, 1 << (t + 1))
            log_modulus = math.log2(modulus)
            log_minimum = math.log2(minimum)
            log_maximum = math.log2(maximum)
            last_row = {
                "t": t, "last_odd_prime": ell, "modulus": modulus,
                "unit_pair_count": unit_pairs,
                "minimum_class_count": minimum, "maximum_class_count": maximum,
                "t_factorial": math.factorial(t),
                "minimum_density_numerator": minimum_density.numerator,
                "minimum_density_denominator": minimum_density.denominator,
                "maximum_density_numerator": maximum_density.numerator,
                "maximum_density_denominator": maximum_density.denominator,
                "universal_density_lower_numerator": lower.numerator,
                "universal_density_lower_denominator": lower.denominator,
                "universal_density_upper_numerator": upper.numerator,
                "universal_density_upper_denominator": upper.denominator,
                "log2_modulus_illustrative": f"{log_modulus:.12f}",
                "log2_minimum_class_count_illustrative": f"{log_minimum:.12f}",
                "log2_maximum_class_count_illustrative": f"{log_maximum:.12f}",
                "log2_minimum_density_illustrative": f"{log_minimum - log_modulus:.12f}",
                "log2_maximum_density_illustrative": f"{log_maximum - log_modulus:.12f}",
            }
            writer.writerow(last_row)
    return {"file": path.name, "row_count": len(ODD_PRIMES),
            "odd_primes": list(ODD_PRIMES), "last_row": last_row,
            "method": "Exact products of (ell-1)/2 and (ell+1)/2; no large CRT sets enumerated.",
            "logarithm_policy": "Illustrative only; never used in pass/fail decisions."}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_report(evidence: dict, script_hash: str, csv_hash: str) -> None:
    fields = evidence["finite_fields"]
    crt = evidence["small_crt"]
    summary = evidence["checks"]
    last = evidence["scale_data"]["last_row"]
    modulus_rows = "\n".join(
        f"| {row['modulus']} | {row['coprime_parameter_cases']} | "
        f"{row['observed_minimum_class_count']} | {row['observed_maximum_class_count']} |"
        for row in crt["modulus_cases"]
    )
    report = f"""# Fixed residue-count verification

Author: {AUTHOR}

**Status: {evidence['status']}.** {summary['passed']:,} exact assertions passed;
{summary['failed']:,} failed. Run completed at {evidence['completed_at_utc']}.

## Scope

This is a bounded mathematical verifier. It accepts no input arguments and uses
only the Python standard library. It contains no search for factors, recovery of
factors, or cryptographic target. The parameter `a` is a nonzero residue in a
fixed small finite field, or a unit residue in a fixed small residue ring.

All assertions use exact integers, exact rational cross-multiplication, or exact
finite sets. Floating-point logarithms occur only in CSV columns marked
`illustrative`; they do not determine any pass/fail result.

The finite computations support the identities below on their stated fixed
cases. They are not a machine-checked proof for all primes or moduli, a runtime
benchmark, or a claim of a new factoring method.

## Finite fields

Every nonzero `a` was checked for every odd prime at most 47:
{', '.join(map(str, FIELD_PRIMES))}.
This gives **{fields['nonzero_parameter_cases']} field-parameter cases**,
{fields['ordered_unit_pair_instances']:,} ordered unit-pair instances,
{fields['discriminant_positions_checked']:,} discriminant positions, and
{fields['involution_elements_checked']:,} involution elements.

The verifier independently enumerates the solutions to `xy = a` in each field.
Both coordinate projections contain every unit. It compares their sum image to
`x + a/x`, and to the residues `s` for which `s^2 - 4a` is a square, **including
zero**. With `chi(a)` the Legendre symbol, the exact trace count is
`(ell + chi(a))/2`. The map `x -> a/x` is an involution with `1 + chi(a)` fixed
points; its orbits are exactly the fibres of the trace map.

The mechanism has an elementary general proof: a trace determines the roots of
`X^2 - sX + a`; the involution exchanges the two roots, while fixed points solve
`X^2 = a`. Counting the one- and two-element orbits gives the stated formula.
This explanation and the bounded checks have distinct scopes.

## Fixed small CRT cases

For each listed modulus, every unit parameter `a` was checked. Direct trace
images, direct discriminant-square sets, and CRT combinations of local trace
sets agree. All moduli have their small prime factors declared in the source;
there is no factorization routine. The largest enumerated modulus is 1155.

| Modulus | Unit parameters | Minimum class count | Maximum class count |
|---:|---:|---:|---:|
{modulus_rows}

Total: **{crt['coprime_parameter_cases']:,} CRT-parameter cases** and
{crt['crt_tuples_enumerated']:,} enumerated CRT tuples. This fixed list does not
claim to exhaust every odd squarefree integer below 1155.

For `t` distinct odd primes and `R` complete-period trace classes, the verifier
checks the following with integer arithmetic in every small CRT case:

- `R >= t!`.
- `R * 2^t * (t+1) >= M`.
- `R * 2^(t+1) <= M * (t+2)`.

The last two inequalities are exactly
`1/[2^t(t+1)] <= R/M <= (t+2)/2^(t+1)`.
They concern complete-period densities and explicit class counts. They do not
bound the work of every implicit representation or a specific short interval.

## Short-window counterexample

For `a = 1` and `M = 15`, the allowed residues are exactly
`{{2, 5, 7, 8, 10, 13}}`. The complete-period density is `6/15 = 2/5`.

| Inclusive window | Integer width | Allowed count |
|---|---:|---:|
| `[3, 4]` | 2 | 0 |
| `[7, 8]` | 2 | 2 |

Thus the global density does not determine a particular short-window count.

## Formula-derived scale data

`scale-data.csv` has 32 rows for the first `t = 1, ..., 32` odd primes, ending
at 137. Each row is obtained **only by multiplying local class counts**:
minimum `product((ell-1)/2)`, maximum `product((ell+1)/2)`.
No large CRT residue set is enumerated. The extrema are attainable across unit
parameters: CRT permits independently choosing local square or nonsquare
parameters. All displayed densities are also supplied as exact reduced
numerator/denominator pairs. Both extrema pass the integer bounds above.

At `t = 32`, the exact data are:

- Period `M = {last['modulus']}`.
- Minimum class count `{last['minimum_class_count']}`.
- Maximum class count `{last['maximum_class_count']}`.
- `32! = {last['t_factorial']}`.

These scale rows use the mathematical cardinality formula; they are not an
exhaustive enumeration at their large moduli. The script separately verifies
that its 32 listed odd primes form the complete list through 137, using a fixed
bounded prime sieve.

## Source and provenance

The trace-set formula, CRT identity, and odd-modulus discriminant equivalence
are established results: Markus Hittmeir, *Integer factorization as subset-sum
problem*, Lemmas 3.4, 3.6, and 4.2,
[primary manuscript](https://arxiv.org/pdf/2205.10074),
[publication and version information](https://arxiv.org/abs/2205.10074).
This report claims verification of the listed finite cases, not novelty of
those identities.

Runtime: Python {evidence['runtime']['python_version']}
({evidence['runtime']['implementation']}); standard library only.

- Verifier SHA-256: `{script_hash}`.
- Scale CSV SHA-256: `{csv_hash}`.
- `verification.json` records assertion counts, failures, fixed case coverage,
  the counterexample, scale metadata, and hashes of the script, CSV, and report.

To reproduce these same fixed cases, run `python verify_residue_counts.py` from
this directory. It regenerates the three companion files and exits nonzero if
an exact assertion fails. No arguments are accepted.
"""
    (OUTPUT_DIRECTORY / "report.md").write_text(report, encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 1:
        raise SystemExit("This fixed finite-residue verifier accepts no arguments.")
    checks = ExactChecks()
    verify_fixed_prime_list(checks)
    local_images, fields = verify_fields(checks)
    crt, example_image = verify_small_crt(checks, local_images)
    counterexample = verify_counterexample(checks, example_image)
    scale = write_scale_data(checks)
    summary = checks.summary()
    evidence = {
        "schema_version": 1,
        "author": AUTHOR,
        "status": "PASS" if summary["failed"] == 0 else "FAIL",
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "runtime": {"python_version": platform.python_version(),
                    "implementation": platform.python_implementation(),
                    "dependencies": "Python standard library only"},
        "scope": {
            "fixed_input_only": True,
            "arbitrary_target_input": False,
            "factor_recovery": False,
            "all_pass_fail_decisions_exact": True,
            "large_crt_sets_enumerated": False,
            "formal_proof_for_all_moduli": False,
        },
        "checks": summary,
        "finite_fields": fields,
        "small_crt": crt,
        "counterexample": counterexample,
        "scale_data": scale,
    }
    script_hash = sha256_file(Path(__file__).resolve())
    csv_hash = sha256_file(OUTPUT_DIRECTORY / "scale-data.csv")
    write_report(evidence, script_hash, csv_hash)
    evidence["artifact_sha256"] = {
        "verify_residue_counts.py": script_hash,
        "scale-data.csv": csv_hash,
        "report.md": sha256_file(OUTPUT_DIRECTORY / "report.md"),
    }
    evidence["hash_policy"] = "Hashes cover the three companion artifacts; no self-hash of verification.json."
    (OUTPUT_DIRECTORY / "verification.json").write_text(
        json.dumps(evidence, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": evidence["status"], "assertions_passed": summary["passed"],
        "assertions_failed": summary["failed"],
        "field_parameter_cases": fields["nonzero_parameter_cases"],
        "crt_parameter_cases": crt["coprime_parameter_cases"],
        "scale_rows": scale["row_count"], "output_directory": str(OUTPUT_DIRECTORY),
    }, sort_keys=True))
    return 0 if evidence["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
