#!/usr/bin/env python3
"""Audit structural bounds on a pinned file of public known-factor fixtures.

By Dom the Developer. This accepts no target or command-line arguments. It does
not evaluate selector products, run Fermat search, or recover any unknown factor.
The standard-library verifier uses p,q only as explicit checking witnesses; its
public interval construction takes N and k alone.
"""

from __future__ import annotations

from collections import Counter
from decimal import Decimal, localcontext
import hashlib
import json
import math
from pathlib import Path
import platform
import statistics
import sys
import time


COUNT, K, BITS, E = 100, 1024, 2048, 65537
ROOT = Path(__file__).resolve().parent
FIXTURE_FILE = ROOT / "disposable-rsa2048-fixtures.json"
EXPECTED_FIXTURE_SHA256 = "cb13fe8a72cc19a0c30a99313f720baa5a0fa0c1f31664fb12685fdb81d5e3ec"
CHECKS: Counter[str] = Counter()


def check(condition: bool, label: str, context: object) -> None:
    if not condition:
        raise AssertionError(f"{label}: {context!r}")
    CHECKS[label] += 1


def ceil_sqrt(n: int) -> int:
    root = math.isqrt(n)
    return root if root * root == n else root + 1


def _public_shape_from_N_and_k(N: int, k: int) -> dict[str, int]:
    """Pure structural arithmetic: no witnesses, candidate search or products."""
    A = ceil_sqrt(1 << (2 * k - 1))
    P = (1 << k) - 1
    G = 1 << (k - 100)
    g = G + 2
    B = math.isqrt(N)
    L = max(A, (N + P - 1) // P)
    U = (math.isqrt(g * g + 4 * N) - g) // 2
    old_H = (B + 1) // 2 - L // 2
    gap_H = (U + 1) // 2 - L // 2
    return {
        "A": A, "P": P, "G": G, "g": g,
        "B": B, "L": L, "U": U,
        "old_odd_count_H": old_H,
        "gap_aware_odd_count_H": gap_H,
        "full_odd_count": (B + 1) // 2,
        "removed_odd_terms": old_H - gap_H,
        "endpoint_shift_B_minus_U": B - U,
        "old_width_B_minus_L": B - L,
        "gap_width_U_minus_L": U - L,
        "D": P * P - N,
        "E_gap_defect": P * (P - g) - N,
    }


def decimal_ratio(numerator: int, denominator: int) -> str:
    with localcontext() as ctx:
        ctx.prec = 100
        return format(Decimal(numerator) / Decimal(denominator), ".70E")


def log2_one_plus_ratio(numerator: int, denominator_log2: float) -> float:
    if numerator == 0:
        return 0.0
    log2_ratio = math.log2(numerator) - denominator_log2
    if log2_ratio > 0:
        return log2_ratio + math.log2(1 + 2 ** (-log2_ratio))
    return math.log2(1 + 2 ** log2_ratio)


def scientific_from_log2(log2_value: float) -> str:
    log10_value = log2_value * math.log10(2)
    exponent = math.floor(log10_value)
    return f"{10 ** (log10_value - exponent):.12f}e{exponent:+d}"


def illustrative_models(N: int, shape: dict[str, int], fermat_increments: int) -> dict[str, object]:
    """Approximate models only. Their floating values do not control checks."""
    log2_N, log2_D = math.log2(N), math.log2(shape["D"])
    D_ratio_log2 = log2_D - 0.75 * log2_N
    return {
        "interpretation": "Approximate structural scales, not timings, calibrated operation counts, or factor-recovery results.",
        "log2_N": log2_N,
        "log2_old_H": math.log2(shape["old_odd_count_H"]),
        "log2_gap_aware_H": math.log2(shape["gap_aware_odd_count_H"]),
        "log2_sqrt_old_H": 0.5 * math.log2(shape["old_odd_count_H"]),
        "log2_sqrt_gap_aware_H": 0.5 * math.log2(shape["gap_aware_odd_count_H"]),
        "log2_sqrt_full_odd_count": 0.5 * math.log2(shape["full_odd_count"]),
        "sqrt_gap_H_over_full_odd_count_proxy": math.sqrt(shape["gap_aware_odd_count_H"] / shape["full_odd_count"]),
        "log2_one_plus_old_width_over_N_quarter": log2_one_plus_ratio(shape["old_width_B_minus_L"], 0.25 * log2_N),
        "log2_one_plus_gap_width_over_N_quarter": log2_one_plus_ratio(shape["gap_width_U_minus_L"], 0.25 * log2_N),
        "log2_D": log2_D,
        "log2_D_over_N_three_quarters": D_ratio_log2,
        "D_over_N_three_quarters_scientific": scientific_from_log2(D_ratio_log2),
        "log2_Fermat_increments_from_witnesses": math.log2(fermat_increments),
        "gap_terms_removed_fraction_of_old_H_decimal": decimal_ratio(shape["removed_odd_terms"], shape["old_odd_count_H"]),
        "gap_endpoint_shift_fraction_of_B_decimal": decimal_ratio(shape["endpoint_shift_B_minus_U"], shape["B"]),
        "fraction_precision_note": "Fractions are computed directly from exact integer differences with Decimal arithmetic, never by subtracting two rounded nearly equal floating values.",
    }


def summarize_float(values: list[float]) -> dict[str, float]:
    return {"min": min(values), "median": statistics.median(values), "mean": statistics.mean(values), "max": max(values)}


def summarize_decimal(values: list[str]) -> dict[str, str]:
    with localcontext() as ctx:
        ctx.prec = 100
        parsed = [Decimal(value) for value in values]
        return {
            "min": format(min(parsed), ".60E"),
            "median": format(statistics.median(parsed), ".60E"),
            "mean": format(statistics.mean(parsed), ".60E"),
            "max": format(max(parsed), ".60E"),
        }


def write_report(result: dict[str, object]) -> str:
    summary = result["illustrative_model_summary"]
    generator = result["generation_record"]["generator"]
    selection = result["generation_record"]["selection"]
    timings = result["generation_record"]["timings"]
    old_sqrt = summary["log2_sqrt_old_H"]
    gap_sqrt = summary["log2_sqrt_gap_aware_H"]
    removed = result["decimal_fraction_summary"]["gap_terms_removed_fraction_of_old_H_decimal"]
    lines = [
        "# Structural cost audit on 100 disposable RSA-2048 fixtures", "", "By Dom the Developer.", "",
        "## Outcome and scope", "",
        f"**PASS: {result['total_exact_assertions']:,} exact integer assertions, zero failures.** All 100 fixtures have a 2048-bit product, two distinct 1024-bit odd factors, the stated public prime bounds and separation, and exponent 65537 coprime to both factor-minus-one values. Every fixture includes its generating factors as public checking witnesses. No unknown factor was recovered, no selector product was expanded, and no Fermat search was run.", "",
        "The new upper endpoint derived from the public minimum separation is valid for every fixture and removes a positive number of terms. Its relative effect is extremely small at these parameters. Both interval constructions still have an exponentially large dense-batch size proxy; these tests do not establish a factoring record or a new general exponent.", "",
        "## Generation evidence", "",
        f"The fixtures were generated using `cryptography` {generator['library_version']} with {generator['backend']}, calling `rsa.generate_private_key(public_exponent=65537, key_size=2048)`. The generator used its standard secure random source with no caller-supplied seed. There were {selection['attempts']} candidate key pairs, {selection['accepted']} accepted fixtures, and {selection['rejected']} key-pair rejections by our checking harness. These counts and recorded retry events do not include the library's internal prime candidate screening.", "",
        "The library's generation procedure supplies primality evidence. This audit does not supply formal primality certificates, assert a validated FIPS module, or assess complete FIPS key-generation compliance. Numerical checks alone do not establish those claims. Public disclosure of the witness factors makes these disposable fixtures unsuitable for use as keys.", "",
        f"Generation took {timings['key_generation_seconds']:.6f} seconds, and numerical filtering took {timings['filtering_seconds']:.6f} seconds in this run. The separate structural verification took {result['verification_timing_seconds_before_serialization']:.6f} seconds. These are generation/audit timings only and must not be described as factoring runtimes.", "",
        "## Public interval construction", "",
        r"Let \(k=1024\), \(A=\lceil\sqrt{2^{2047}}\rceil\), \(P=2^{1024}-1\), and \(B=\lfloor\sqrt N\rfloor\). The numerical family satisfies \(A\le q<p\le P\) and \(\Delta=p-q>G=2^{924}\). Define", "",
        r"\[L=\max(A,\lceil N/P\rceil),\qquad g=G+2,\qquad U=\left\lfloor\frac{\lfloor\sqrt{g^2+4N}\rfloor-g}{2}\right\rfloor.\]", "",
        r"The strict gap bound and evenness of the odd-prime gap imply \(\Delta\ge g\). Since \(q(q+g)\le q(q+\Delta)=N\), the positive quadratic root gives \(q\le U\). The old lower-bound argument gives \(L\le q\). Thus \(L\le q\le U<B<p\). The construction function takes only \(N,k\); it receives no witness factors.", "",
        r"The old and gap-aware odd counts are exactly", "",
        r"\[H_B=\left\lfloor\frac{B+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor,\qquad H_U=\left\lfloor\frac{U+1}{2}\right\rfloor-\left\lfloor\frac L2\right\rfloor.\]", "",
        "Only these counts and endpoint inequalities are evaluated. Neither product is constructed. A hypothetical dense-batch evaluator has leading size proportional to the square root of its term count, up to the usual arithmetic and logarithmic factors; that model is not an implemented runtime here.", "",
        "## Structural scales", "",
        "| Approximate model | Minimum | Median | Maximum |",
        "| --- | ---: | ---: | ---: |",
        f"| log2(sqrt(old H)) | {old_sqrt['min']:.6f} | {old_sqrt['median']:.6f} | {old_sqrt['max']:.6f} |",
        f"| log2(sqrt(gap-aware H)) | {gap_sqrt['min']:.6f} | {gap_sqrt['median']:.6f} | {gap_sqrt['max']:.6f} |",
    ]
    for key, label in (
        ("log2_one_plus_old_width_over_N_quarter", "log2(1 + (B-L)/N^(1/4))"),
        ("log2_D_over_N_three_quarters", "log2(D/N^(3/4))"),
        ("log2_Fermat_increments_from_witnesses", "log2(Fermat increments from witnesses)"),
    ):
        item = summary[key]
        lines.append(f"| {label} | {item['min']:.6f} | {item['median']:.6f} | {item['max']:.6f} |")
    lines.extend([
        "", f"The fraction of old odd terms removed by the gap-aware upper bound ranges from `{removed['min']}` to `{removed['max']}`, with median `{removed['median']}`. These fractions were computed directly from the exact difference `H_B-H_U` using Decimal arithmetic. Computing `1-float(H_U/H_B)` would lose this improvement to rounding; the floating logarithms can also print identically despite the exact positive difference.", "",
        "## Exact defect inequalities", "",
        r"Write \(D=P^2-N\). The identity", "",
        r"\[D-P\Delta=(P-p)(P+q)\ge0\]", "",
        r"proves \(D\ge P\Delta\). Since \(\Delta>2^{924}\) and \(P<2^{1024}\),", "",
        r"\[D>P2^{924}>P^2/2^{100}\ge N/2^{100}.\]", "",
        r"Together with \(N\ge2^{2047}>2^{2000}\), this gives the coefficient-one inequality", "",
        r"\[D^{20}>N^{20}/2^{2000}>N^{19}.\]", "",
        r"The verifier checks these statements as exact integer comparisons. In particular, this defect exceeds \(N^{19/20}\) on the stated family. A proposed small-defect argument requiring \(D\le N^{3/4}\) cannot be applied to this particular defect. This does not rule out other coordinates, lattices, or factoring methods.", "",
        r"The separation-aware defect is \(E=P(P-g)-N=D-Pg\). Because \(\Delta\ge g\) and \(D\ge P\Delta\), \(E\ge0\). This nonnegativity is also checked exactly for every fixture.", "",
        "## Terminal-window and Fermat certificates", "",
        r"For \(w=2048^2\), all fixtures satisfy \(q<B-w\le B<2q\) and \(B<p\). The terminal interval therefore contains no multiple of either prime; its product would have gcd 1 with \(N\). This conclusion is certified from endpoints, without expanding the product. The stronger bound \(B-q>2^{922}\) is checked as well.", "",
        r"With the explicit witnesses, let \(S=(p+q)/2\). Consecutive Fermat search would need exactly \(T=S-\lceil\sqrt N\rceil\) increments, or \(T+1\) candidate tests including its initial value. The verifier checks the identity \(4(S^2-N)=\Delta^2\), computes this count directly, and checks \(T\ge2^{821}\). It executes zero Fermat iterations. These counts apply to that specified search, not to every factoring algorithm or to RSA security strength.", "",
        "## Reproduction", "",
        "Run `python3 verify_cost_shapes.py` without arguments beside the retained fixture JSON. The verifier checks the exact fixture-file SHA-256 before loading the fixed data. Re-running verification requires only the Python standard library; generating new random fixtures is a separate action and cannot reproduce the original random draws. The generator refuses to overwrite the recorded witnesses.", "",
        f"Fixture SHA-256: `{result['fixture_file_sha256']}`.", "",
        f"Verifier SHA-256: `{result['verifier_sha256']}`.", "",
    ])
    return "\n".join(lines)


def main() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("This pinned fixed-fixture structural verifier accepts no arguments.")
    audit_start = time.perf_counter()
    fixture_bytes = FIXTURE_FILE.read_bytes()
    fixture_sha = hashlib.sha256(fixture_bytes).hexdigest()
    check(fixture_sha == EXPECTED_FIXTURE_SHA256, "pinned_fixture_file_sha256", fixture_sha)
    source = json.loads(fixture_bytes)
    fixtures = source["fixtures"]
    check(len(fixtures) == COUNT == source["count"], "fixed_fixture_count", len(fixtures))
    check(len({fixture["N"] for fixture in fixtures}) == COUNT, "unique_fixture_moduli", COUNT)
    check([fixture["id"] for fixture in fixtures] == [f"disposable-{i:03d}" for i in range(1, COUNT + 1)], "fixed_fixture_ids", COUNT)
    rows = []
    for fixture in fixtures:
        fixture_id = fixture["id"]
        N, p, q, e = int(fixture["N"]), int(fixture["p"]), int(fixture["q"]), fixture["e"]
        # Witnesses are intentionally not arguments of this construction.
        shape = _public_shape_from_N_and_k(N, K)
        A, P, B, L, U = (shape[name] for name in ("A", "P", "B", "L", "U"))
        G, g, D, E_gap = (shape[name] for name in ("G", "g", "D", "E_gap_defect"))
        Delta = p - q
        check(N == p * q, "known_witness_product", fixture_id)
        check(q < p and q % 2 == p % 2 == 1, "distinct_ordered_odd_witnesses", fixture_id)
        check(p.bit_length() == q.bit_length() == K, "factor_bit_lengths", fixture_id)
        check(N.bit_length() == BITS, "modulus_bit_length", fixture_id)
        check((A - 1) ** 2 < 1 << (2 * K - 1) <= A * A, "exact_A_ceiling", fixture_id)
        check(A <= q < p <= P, "factor_numerical_bounds", fixture_id)
        check(Delta > G, "strict_separation", fixture_id)
        check(Delta % 2 == 0 and Delta >= g, "even_gap_refinement", fixture_id)
        check(e == E, "fixed_public_exponent", fixture_id)
        check(math.gcd(e, p - 1) == 1, "exponent_coprime_to_p_minus_one", fixture_id)
        check(math.gcd(e, q - 1) == 1, "exponent_coprime_to_q_minus_one", fixture_id)
        lam = math.lcm(p - 1, q - 1)
        canonical_d = pow(e, -1, lam)
        check((e * canonical_d - 1) % lam == 0, "canonical_d_inverse_mod_lambda", fixture_id)
        check((1 << K) < canonical_d < lam, "canonical_d_size_bounds", fixture_id)
        check((1 << (BITS - 1)) <= N < (1 << BITS), "exact_modulus_size_interval", fixture_id)
        check(B * B <= N < (B + 1) ** 2, "exact_integer_square_root", fixture_id)
        check(L <= q <= B < p, "old_public_interval_contains_q", fixture_id)
        check(U * (U + g) <= N < (U + 1) * (U + 1 + g), "exact_public_quadratic_upper_endpoint", fixture_id)
        check(L <= q <= U < B < p, "gap_aware_public_interval_contains_q", fixture_id)
        first_odd = L if L % 2 else L + 1
        check(shape["old_odd_count_H"] == (B - first_odd) // 2 + 1, "old_odd_count_exact", fixture_id)
        check(shape["gap_aware_odd_count_H"] == (U - first_odd) // 2 + 1, "gap_aware_odd_count_exact", fixture_id)
        check(1 <= shape["gap_aware_odd_count_H"] < shape["old_odd_count_H"] <= shape["full_odd_count"], "positive_strict_term_reduction", fixture_id)
        check(D - P * Delta == (P - p) * (P + q), "D_gap_identity", fixture_id)
        check(D >= P * Delta, "D_at_least_P_times_gap", fixture_id)
        check(D * (1 << 100) > N, "D_greater_than_N_over_2_to_100", fixture_id)
        check(D**20 > N**19, "coefficient_one_D_power_20_greater_N_power_19", fixture_id)
        check(D**4 > N**3, "D_greater_than_N_three_quarters_exact", fixture_id)
        check(E_gap == D - P * g and E_gap >= 0, "gap_defect_nonnegative", fixture_id)
        check(B - q > 1 << (K - 102), "distance_from_terminal_endpoint", fixture_id)
        w = BITS * BITS
        check(q < B - w <= B < 2 * q and B < p, "terminal_b_squared_window_misses_certificate", fixture_id)
        S = (p + q) // 2
        check(4 * (S * S - N) == Delta * Delta, "Fermat_difference_of_squares_identity", fixture_id)
        fermat_increments = S - ceil_sqrt(N)
        check(fermat_increments >= 1 << (K - 203), "Fermat_increment_lower_bound", fixture_id)
        rows.append({
            "id": fixture_id, "N": str(N), "p": str(p), "q": str(q), "e": e,
            "witness_annotation": "Disposable public generating factors supplied to verification; not outputs of factor recovery.",
            "public_only_exact_features": {name: str(value) for name, value in shape.items()},
            "witness_only_exact_validation_features": {
                "Delta": str(Delta), "canonical_d_bit_length": canonical_d.bit_length(),
                "B_minus_q": str(B - q), "terminal_width_b_squared": w,
                "terminal_product_gcd_inferred_from_bounds": 1,
                "S_factor_half_sum": str(S),
                "Fermat_increments_not_executed": str(fermat_increments),
                "Fermat_candidate_tests_not_executed": str(fermat_increments + 1),
            },
            "illustrative_models": illustrative_models(N, shape, fermat_increments),
        })
    numeric_fields = [key for key, value in rows[0]["illustrative_models"].items() if isinstance(value, float)]
    fraction_fields = ["gap_terms_removed_fraction_of_old_H_decimal", "gap_endpoint_shift_fraction_of_B_decimal"]
    result = {
        "author": "Dom the Developer", "status": "PASS", "failed_exact_assertions": 0,
        "total_exact_assertions": sum(CHECKS.values()), "exact_assertions_by_group": dict(sorted(CHECKS.items())),
        "fixture_count": COUNT, "fixture_file_sha256": fixture_sha,
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "verification_python_version": platform.python_version(),
        "scope": "Known-factor structural auditing only. Floating and Decimal models are outputs, never inputs to exact pass/fail decisions.",
        "operations_not_performed": {"unknown_factor_recoveries": 0, "selector_products_expanded": 0, "Fermat_iterations_executed": 0},
        "generation_record": {key: source[key] for key in ("generator", "selection", "timings")},
        "illustrative_model_summary": {key: summarize_float([row["illustrative_models"][key] for row in rows]) for key in numeric_fields},
        "decimal_fraction_summary": {key: summarize_decimal([row["illustrative_models"][key] for row in rows]) for key in fraction_fields},
        "fixtures": rows,
        "verification_timing_seconds_before_serialization": time.perf_counter() - audit_start,
        "verification_timing_interpretation": "Structural auditing of given witnesses only; not factoring or solver runtime.",
    }
    (ROOT / "rsa2048-cost-verification.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (ROOT / "rsa2048-cost-report.md").write_text(write_report(result), encoding="utf-8")
    print(json.dumps({
        "status": "PASS", "fixtures": COUNT,
        "exact_assertions": result["total_exact_assertions"],
        "failed_assertions": 0,
        "verification_seconds_not_factoring": result["verification_timing_seconds_before_serialization"],
        "log2_sqrt_gap_H_summary": result["illustrative_model_summary"]["log2_sqrt_gap_aware_H"],
        "removed_fraction_summary": result["decimal_fraction_summary"]["gap_terms_removed_fraction_of_old_H_decimal"],
    }, indent=2))


if __name__ == "__main__":
    main()
