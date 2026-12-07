#!/usr/bin/env python3
"""Bounded exact checks of public factor intervals and dyadic splitting.

By Dom the Developer. Fixed fixtures only; no command-line inputs, factoring
API, live targets, timing measurements, or RSA-size factor recovery.
"""

from __future__ import annotations

from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import statistics
import sys


K_VALUES = tuple(range(3, 11))
CHECKS: Counter[str] = Counter()


def check(condition: bool, label: str, context: object) -> None:
    if not condition:
        raise AssertionError(f"{label}: {context!r}")
    CHECKS[label] += 1


def fixture_primes(k: int) -> list[int]:
    return [
        n for n in range(1 << (k - 1), 1 << k)
        if n % 2 and all(n % d for d in range(2, math.isqrt(n) + 1))
    ]


def residue_over_fixture(values: list[int], modulus: int) -> int:
    accumulator = 1
    for value in values:
        accumulator = accumulator * value % modulus
    return accumulator


def odd_count(L: int, B: int) -> int:
    return max(0, (B + 1) // 2 - L // 2)


def numerical_summary(values: list[float]) -> dict[str, float]:
    return {
        "min": min(values),
        "median": statistics.median(values),
        "mean": statistics.mean(values),
        "max": max(values),
    }


def summarize(rows: list[dict[str, object]]) -> dict[str, object]:
    fields = (
        "full_factorial_terms", "full_odd_terms", "upper_half_terms",
        "upper_half_odd_terms", "tightened_terms", "tightened_odd_terms",
    )
    result = {"non_square_fixture_count": len(rows)}
    if not rows:
        return result
    result["term_counts"] = {
        field: numerical_summary([float(row[field]) for row in rows])
        for field in fields
    }
    result["tightened_odd_term_ratios"] = {
        field: numerical_summary([row["tightened_odd_terms"] / row[field] for row in rows])
        for field in fields if field != "tightened_odd_terms"
    }
    result["sqrt_count_proxy_ratios"] = {
        field: numerical_summary([math.sqrt(row["tightened_odd_terms"] / row[field]) for row in rows])
        for field in fields if field != "tightened_odd_terms"
    }
    result["max_tightened_odd_term_fixture"] = max(rows, key=lambda row: row["tightened_odd_terms"])
    result["largest_proxy_ratio_vs_full_odd_fixture"] = max(
        rows, key=lambda row: row["tightened_odd_terms"] / row["full_odd_terms"]
    )
    return result


def audit_fixture_domain() -> tuple[dict[str, object], set[int]]:
    domain = []
    all_rows = []
    counts_seen = set()
    squares = 0
    factorials = [1]
    for integer in range(1, 1 << max(K_VALUES)):
        factorials.append(factorials[-1] * integer)

    for k in K_VALUES:
        primes = fixture_primes(k)
        a, P = 1 << (k - 1), (1 << k) - 1
        rows = []
        for qi, q in enumerate(primes):
            for p in primes[qi:]:
                N = p * q
                B = math.isqrt(N)
                context = {"k": k, "q": q, "p": p, "N": N}
                if p == q:
                    squares += 1
                    check(B * B == N and B == q, "square_shortcut", context)
                    continue
                check(B * B != N, "nonsquare_fixture", context)
                L = max(a, (N + P - 1) // P)
                check(L <= q <= B < p, "public_interval_contains_q_excludes_p", context)
                m = B // 2
                check(m < L, "public_interval_is_inside_upper_half", context)
                full = list(range(1, B + 1))
                full_odd = [value for value in full if value % 2]
                upper_half = list(range(m + 1, B + 1))
                upper_half_odd = [value for value in upper_half if value % 2]
                tightened = list(range(L, B + 1))
                tightened_odd = [value for value in tightened if value % 2]
                product_lists = {
                    "full_factorial": full,
                    "full_odd": full_odd,
                    "upper_half": upper_half,
                    "upper_half_odd": upper_half_odd,
                    "tightened": tightened,
                    "tightened_odd": tightened_odd,
                }
                for name, values in product_lists.items():
                    residue = residue_over_fixture(values, N)
                    check(math.gcd(N, residue) == q, f"gcd_recovery_{name}", context)
                A = factorials[B] // factorials[m] ** 2
                check(math.gcd(N, A) == q, "binomial_selector_equivalence", context)
                check(math.gcd(N, factorials[m]) == 1, "upper_half_denominator_is_unit", context)
                check(len(full_odd) == (B + 1) // 2, "full_odd_exact_count", context)
                check(len(upper_half) == B - m, "upper_half_exact_count", context)
                check(len(upper_half_odd) == odd_count(m + 1, B), "upper_half_odd_exact_count", context)
                check(len(tightened) == B - L + 1, "tightened_exact_count", context)
                check(len(tightened_odd) == odd_count(L, B), "tightened_odd_exact_count", context)
                check(len(tightened_odd) <= len(upper_half_odd), "tightened_subset_count", context)
                check(N <= P * L, "public_lower_bound_ceiling", context)

                row = {
                    **context, "b": N.bit_length(), "a": a, "P": P,
                    "B": B, "L": L,
                    "full_factorial_terms": len(full),
                    "full_odd_terms": len(full_odd),
                    "upper_half_terms": len(upper_half),
                    "upper_half_odd_terms": len(upper_half_odd),
                    "tightened_terms": len(tightened),
                    "tightened_odd_terms": len(tightened_odd),
                }
                rows.append(row)
                counts_seen.add(len(tightened_odd))
        all_rows.extend(rows)
        domain.append({
            "k": k, "prime_count": len(primes), "primes": primes,
            "square_fixtures": len(primes),
            "all_nonsquares": summarize(rows),
            "exactly_2k_bit_products": summarize([row for row in rows if row["b"] == 2 * k]),
        })
    check(squares == 170, "fixed_fixture_counts", "170 square fixtures")
    check(len(all_rows) == 4042, "fixed_fixture_counts", "4042 non-square fixtures")
    return {
        "domain": "All unordered pairs of odd k-bit primes for each k in 3..10; both (2k-1)-bit and 2k-bit products are included and separately summarized.",
        "square_fixtures_shortcut": squares,
        "non_square_fixtures": len(all_rows),
        "total_fixtures": squares + len(all_rows),
        "per_k": domain,
        "all_nonsquares": summarize(all_rows),
        "exactly_2k_bit_products": summarize([row for row in all_rows if row["b"] == 2 * row["k"]]),
    }, counts_seen


def audit_dyadic_partition(m: int) -> dict[str, object]:
    """Audit splitting fixed index sets; this does not factor an input integer."""
    # A state (start, stride, count) represents count indices in an arithmetic
    # progression. Its two children retain even and odd positions respectively.
    states = [(0, 1, m)]
    levels = []
    nodes = 1
    while True:
        sizes = [count for _, _, count in states]
        indices = sorted(start + stride * j for start, stride, count in states for j in range(count))
        check(sum(sizes) == m, "dyadic_child_total_preserved", {"m": m, "depth": len(levels)})
        check(indices == list(range(m)), "dyadic_index_partition_exact", {"m": m, "depth": len(levels)})
        proxy = sum(math.sqrt(count) for count in sizes)
        # Together with sum(sizes)==m above, positivity is an exact certificate:
        # (sum sqrt(c_i))^2 = m + 2*sum_{i<j} sqrt(c_i*c_j) >= m.
        # The floating proxy is output for illustration only, never asserted.
        check(all(type(count) is int and count > 0 for count in sizes), "dyadic_sqrt_proxy_exact_positivity_certificate", {"m": m, "depth": len(levels)})
        levels.append({
            "depth": len(levels), "interval_count": len(states),
            "total_child_terms": sum(sizes),
            "child_size_frequency": dict(sorted(Counter(sizes).items())),
            "sum_sqrt_child_counts_proxy": proxy,
        })
        if all(count == 1 for count in sizes):
            break
        children = []
        for start, stride, count in states:
            if count == 1:
                children.append((start, stride, count))
            else:
                children.extend(((start, 2 * stride, (count + 1) // 2), (start + stride, 2 * stride, count // 2)))
                nodes += 2
        states = children
    check(nodes == 2 * m - 1, "dyadic_tree_node_count", m)
    check(len(states) == m, "dyadic_leaf_count", m)
    check(len(levels) - 1 == (m - 1).bit_length(), "dyadic_depth", m)
    return {
        "initial_terms": m,
        "depth": len(levels) - 1,
        "leaves": len(states),
        "binary_tree_nodes": nodes,
        "scalar_multiplications_to_combine_leaves": m - 1,
        "levels": levels,
    }


def audit_fixed_algebra_counterexamples() -> dict[str, object]:
    """Two specified algebra examples; no arbitrary target is accepted."""
    N, q, p, d, x = 187, 11, 17, 3, 2
    K = (N - 1) // d
    u = pow(x, -K, N)
    character_power = pow(u, d, N)
    check(N == q * p and (N - 1) % d == 0, "composite_character_fixture", "187=11*17; 3 divides 186")
    check(K == 62 and u == 157, "composite_character_exponent_and_residue", {"K": K, "u": u})
    check(math.gcd(x, N) == 1, "composite_character_x_is_unit", x)
    check(math.gcd(u, N) == 1, "composite_character_u_is_unit", u)
    check(character_power == 115 and character_power != 1, "composite_character_root_of_unity_failure", character_power)
    check(math.gcd(character_power - 1, N) == 1, "composite_character_gcd_failure", character_power - 1)

    cyclo_N, cyclo_q, cyclo_p, divisor = 35, 5, 7, 13
    phi3_N = cyclo_N * cyclo_N + cyclo_N + 1
    phi3_q = cyclo_q * cyclo_q + cyclo_q + 1
    phi3_p = cyclo_p * cyclo_p + cyclo_p + 1
    check(cyclo_N == cyclo_q * cyclo_p and phi3_N == 1261, "cyclotomic_fixture", "Phi3(35)=1261")
    check(phi3_N % divisor == 0 and phi3_N // divisor == 97, "cyclotomic_product_divisibility", phi3_N)
    check(phi3_q == 31 and phi3_q % divisor != 0, "cyclotomic_q_nondivisibility", phi3_q)
    check(phi3_p == 57 and phi3_p % divisor != 0, "cyclotomic_p_nondivisibility", phi3_p)
    check((cyclo_q**3 - 1) % divisor != 0, "cyclotomic_q_order_not_dividing_three", cyclo_q)
    check((cyclo_p**3 - 1) % divisor != 0, "cyclotomic_p_order_not_dividing_three", cyclo_p)
    return {
        "composite_modulus_character_counterexample": {
            "N": N, "known_q": q, "known_p": p, "d": d, "x": x,
            "K": K, "definition_of_u": "x^(-K) mod N", "u": u,
            "gcd_x_N": math.gcd(x, N), "gcd_u_N": math.gcd(u, N),
            "u_to_d_mod_N": character_power,
            "gcd_u_to_d_minus_one_N": math.gcd(character_power - 1, N),
            "rejected_inference": "d divides N-1 and x is a unit do not imply (x^(-(N-1)/d))^d = 1 modulo composite N.",
        },
        "cyclotomic_product_counterexample": {
            "N": cyclo_N, "known_q": cyclo_q, "known_p": cyclo_p,
            "divisor": divisor, "Phi3_definition": "Phi3(z)=z^2+z+1",
            "Phi3_N": phi3_N, "Phi3_q": phi3_q, "Phi3_p": phi3_p,
            "Phi3_N_mod_divisor": phi3_N % divisor,
            "Phi3_q_mod_divisor": phi3_q % divisor,
            "Phi3_p_mod_divisor": phi3_p % divisor,
            "q_cubed_minus_one_mod_divisor": (cyclo_q**3 - 1) % divisor,
            "p_cubed_minus_one_mod_divisor": (cyclo_p**3 - 1) % divisor,
            "rejected_inference": "A divisor of Phi3(p*q) need not divide Phi3(p), Phi3(q), p^3-1, or q^3-1.",
        },
    }


def make_report(results: dict[str, object]) -> str:
    domain = results["interval_experiment"]
    lines = [
        "# Public factor intervals: bounded exact audit", "", "By Dom the Developer.", "",
        "## Result", "",
        "For products of two odd primes of the same known bit length, the public lower bound shortens the guaranteed factor interval. Every fixed test passed. The shortening improves the number of product terms; it does not establish an improved asymptotic exponent or a measured speedup.", "",
        "## Recovery theorem", "",
        "Let `N=pq`, `q<p`, with both primes of bit length `k`. Put `a=2^(k-1)`, `P=2^k-1`, `B=floor(sqrt(N))`, and `L=max(a,ceil(N/P))`. Then `p<=P` gives `q=N/p>=N/P`, and the known factor size gives `q>=a`. Thus `L<=q<=B<p`. The interval product contains `q` and no multiple of `p`; odd filtering retains `q`. Its gcd with `N` is exactly `q`. Prime squares are handled by an exact integer-square-root check before this comparison.", "",
        "The existing balanced binomial selector also permits the product over `(floor(B/2),B]`: its denominator is coprime to `N`. Since `B<P<2a`, we have `floor(B/2)<a<=L`; the tightened interval lies inside that upper half.", "",
        "## Exact term counts", "",
        "Writing `m=floor(B/2)`, the counts are:", "",
        "| Product | Exact number of terms |", "| --- | ---: |",
        "| Full factorial, including the harmless factor 1 | `B` |",
        "| Full odd factorial, including 1 | `floor((B+1)/2)` |",
        "| Upper-half numerator | `B-m` |",
        "| Odd upper-half numerator | `floor((B+1)/2)-floor((m+1)/2)` |",
        "| Tightened interval | `B-L+1` |",
        "| Odd tightened interval | `floor((B+1)/2)-floor(L/2)` |", "",
        "For a dense batch evaluation of a product with `H` terms, `sqrt(H)` is the leading size proxy. It suppresses polynomial factors in the input length, logarithmic overhead, constants, and memory effects. It is not an observed runtime.", "",
        "## Bounded verification", "",
        f"Result: **PASS — {results['total_checks']:,} exact assertions, zero failures.** Floating square-root values appear only as illustrative model outputs; the non-improvement inequality is certified using exact positive integer counts and the square expansion described below.", "",
        f"The fixed domain contains {domain['total_fixtures']:,} unordered equal-bit prime pairs for `k=3..10`. Of these, {domain['square_fixtures_shortcut']} squares pass the explicit square-root shortcut and {domain['non_square_fixtures']:,} distinct pairs are checked against all six product variants. Known fixture factors are used only to verify expected answers. The program accepts no input modulus.", "",
        "| Factor bits k | Distinct pairs | Largest odd tightened count | Median sqrt-count ratio versus full odd product | Maximum ratio |",
        "| ---: | ---: | ---: | ---: | ---: |",
    ]
    for group in domain["per_k"]:
        summary = group["all_nonsquares"]
        ratio = summary["sqrt_count_proxy_ratios"]["full_odd_terms"]
        maximum = int(summary["term_counts"]["tightened_odd_terms"]["max"])
        lines.append(f"| {group['k']} | {summary['non_square_fixture_count']} | {maximum} | {ratio['median']:.6f} | {ratio['max']:.6f} |")
    lines.extend([
        "", "A smaller ratio means a smaller structural proxy only. It must not be described as a benchmark speedup. The JSON separately summarizes products with exactly `2k` bits.", "",
        "## What changes asymptotically", "",
        "Let `r=a/P`. Since `max(a,N/P)>=sqrt(a*N/P)`, the interval bound implies `L>=sqrt(N)*sqrt(r)`. Hence the odd count `H` satisfies `H <= B*(1-sqrt(r))/2 + 1`. As `k` grows, `r` approaches 1/2. The limiting worst-envelope term fraction relative to `B` is `(1-1/sqrt(2))/2`, approximately 0.146447. Relative to the full odd product, the leading term fraction is at most `1-1/sqrt(2)`, approximately 0.292893, giving a square-root proxy ratio of approximately 0.541196. These are asymptotic envelope calculations with rounding terms; the finite table retains exact counts.", "",
        "The count remains on the order of `sqrt(N)` whenever `B-L` is a fixed positive fraction of `sqrt(N)`. For example, take distinct primes in `[23a/16,3a/2]` for growing powers of two `a`. These products have exactly `2k` bits. For sufficiently large `a`, `B>=23a/16` and `L<=9a/8+1`, so `B-L>=5a/16-1` and the odd count is at least `5a/32-1`. The prime number theorem supplies distinct primes in such fixed relative intervals for sufficiently large `a`. Therefore the guaranteed worst-case dense-batch exponent remains `N^(1/4)` up to logarithmic factors. The improvement is in the input interval and constants, not a new general exponent.", "",
        "## Dyadic splitting audit", "",
        "The superficially short recurrence splits an arithmetic-progression product of `H` terms into its even-index and odd-index subsequences. The child counts are `ceil(H/2)` and `floor(H/2)`, summing exactly to `H`. At every depth the represented terms still total `H`; the fully expanded tree has `H` leaves and `2H-1` nodes, although its depth is only `ceil(log2(H))`.", "",
        "Evaluating each child separately with the same dense-batch proxy gives `sqrt(ceil(H/2))+sqrt(floor(H/2))`, which is strictly greater than `sqrt(H)` for `H>=2`. At depth `j` with equal groups the total is `sqrt(2^j*H)`. Literal dyadic splitting therefore supplies no work reduction. A future algorithm sharing work between unequal evaluation points would require a different analysis; this audit is not a general lower bound against all compressed evaluators.", "",
        "The verifier uses an exact certificate for this comparison: each child count `c_i` is a positive integer and their sum is `H`. Expanding the square gives `(sum sqrt(c_i))^2 = H + 2*sum_(i<j) sqrt(c_i*c_j) >= H`. Thus no floating-point comparison is counted as an exact assertion. Floating square roots in the JSON only illustrate the already established inequality.", "",
        f"The dyadic audit checked {results['dyadic_experiment']['tested_size_count']} fixed sizes, including every distinct tightened odd count observed in the prime-pair domain and additional examples through 1023 terms. All partition, depth, leaf, node, and proxy checks passed.", "",
        "## Two fixed algebra counterexamples", "",
        "**A composite modulus does not support the claimed finite-field character formula.** Set `N=187=11*17`, `d=3`, `K=(N-1)/d=62`, and `x=2`. The inverse-power residue is `u=2^(-62) mod 187=157`. Both `gcd(x,N)` and `gcd(u,N)` are 1, yet `u^3 mod 187=115`, not 1. Furthermore, `gcd(115-1,187)=1`. The facts that `d` divides `N-1` and `x` is invertible do not make `u` a d-th root of unity modulo a composite `N`. This refutes that specific transfer of finite-field character algebra; it does not rule out all character-based constructions.", "",
        "**Cyclotomic divisibility of a product need not pass to either factor.** Define `Phi3(z)=z^2+z+1`. For `N=35=5*7` and `d=13`, `Phi3(35)=1261=13*97`, while `Phi3(5)=31` and `Phi3(7)=57` are both nonzero modulo 13. Also, `5^3-1` and `7^3-1` have respective remainders 7 and 4 modulo 13. Thus a divisor of `Phi3(p*q)` need not divide either factor's cyclotomic value or either `p^3-1` or `q^3-1`.", "",
        "## Reproduction", "",
        "Run `python3 verify_factor_intervals.py` without arguments. It writes `factor-interval-results.json` and this report. No timings, arbitrary-target factoring, or RSA-size recovery are performed.", "",
    ])
    return "\n".join(lines)


def main() -> None:
    if len(sys.argv) != 1:
        raise SystemExit("This fixed-fixture verifier accepts no arguments.")
    interval_results, counts_seen = audit_fixture_domain()
    recurrence_sizes = sorted(counts_seen | {1, 2, 3, 5, 8, 13, 31, 64, 127, 256, 1023})
    recurrence_results = [audit_dyadic_partition(count) for count in recurrence_sizes]
    algebra_results = audit_fixed_algebra_counterexamples()
    results = {
        "author": "Dom the Developer",
        "status": "PASS", "failed_checks": 0,
        "total_checks": sum(CHECKS.values()),
        "checks_by_group": dict(sorted(CHECKS.items())),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "Bounded exact arithmetic on fixed known-factor fixtures. All square-root cost values are structural models, never timings or calibrated operation counts.",
        "interval_experiment": interval_results,
        "fixed_algebra_counterexamples": algebra_results,
        "dyadic_experiment": {
            "tested_size_count": len(recurrence_sizes),
            "sizes": recurrence_sizes,
            "conclusion": "Literal two-child splitting preserves the total term count and does not reduce the sum of independent sqrt(count) batch proxies. Logarithmic depth is not logarithmic total work.",
            "examples": recurrence_results,
        },
    }
    output_dir = Path(__file__).resolve().parent
    (output_dir / "factor-interval-results.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (output_dir / "factor-interval-report.md").write_text(make_report(results), encoding="utf-8")
    print(f"PASS: {results['total_checks']} exact checks, {interval_results['non_square_fixtures']} non-square fixtures, {interval_results['square_fixtures_shortcut']} squares.")
    print("Wrote factor-interval-results.json and factor-interval-report.md; no timings measured.")


if __name__ == "__main__":
    main()
