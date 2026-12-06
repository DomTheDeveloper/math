#!/usr/bin/env python3
"""Bounded mathematical checks of spectral transfer obligations.

By Dom the Developer. This program has no target or modulus input and performs
no factor recovery. Its only examples are fixed small supplied prime pairs,
first-four-zero derivative identities, and synthetic power-of-two frequencies.
Numerical agreement is not interval certification or analytic theorem checking.
"""
import argparse
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import platform
import resource
import sys
import time
import mpmath as mp

SMALL_LIMIT = 128
KNOWN_PAIRS = ((7, 5), (17, 11), (101, 97), (17, 3), (3, 2))
SYNTHETIC_EXPONENTS = (8, 16, 32, 64, 128, 512, 1024)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def number(value, digits=35):
    return mp.nstr(value, n=digits, strip_zeros=False)


def complex_record(value, digits):
    return {"real": number(mp.re(value), digits),
            "imag": number(mp.im(value), digits)}


def add_polynomial(target, source, multiplier=1):
    for monomial, coefficient in source.items():
        target[monomial] = target.get(monomial, 0) + multiplier * coefficient
        if target[monomial] == 0:
            del target[monomial]


def multiply_linear(left, right):
    product = {}
    for p, a in left.items():
        for q, b in right.items():
            key = tuple(sorted((p, q)))
            product[key] = product.get(key, 0) + a * b
    return product


def exact_dirichlet_coefficients():
    """Compare formal log-prime polynomials by two independent identities.

    Mobius values use the divisor-sum recurrence, not prime-exponent signs.
    Mangoldt values use a separate fixed finite prime-power table.
    Coefficients and comparisons are exact integers; log values are never
    numerically evaluated in this part of the check.
    """
    started = time.perf_counter()
    prime_flags = [True] * (SMALL_LIMIT + 1)
    prime_flags[0] = prime_flags[1] = False
    for candidate in range(2, math.isqrt(SMALL_LIMIT) + 1):
        if prime_flags[candidate]:
            for multiple in range(candidate * candidate, SMALL_LIMIT + 1, candidate):
                prime_flags[multiple] = False
    primes = [p for p in range(2, SMALL_LIMIT + 1) if prime_flags[p]]
    logarithms = [{} for _ in range(SMALL_LIMIT + 1)]
    mangoldt = [{} for _ in range(SMALL_LIMIT + 1)]
    for p in primes:
        power = p
        while power <= SMALL_LIMIT:
            mangoldt[power] = {p: 1}
            for multiple in range(power, SMALL_LIMIT + 1, power):
                logarithms[multiple][p] = logarithms[multiple].get(p, 0) + 1
            power *= p
    mobius = [0] * (SMALL_LIMIT + 1)
    mobius[1] = 1
    for n in range(2, SMALL_LIMIT + 1):
        mobius[n] = -sum(mobius[d] for d in range(1, n) if n % d == 0)
        require(mobius[n] in (-1, 0, 1), "invalid finite Mobius recurrence")
    rows = []
    nonzero = 0
    for n in range(1, SMALL_LIMIT + 1):
        via_mobius, via_mangoldt = {}, {}
        for d in range(1, n + 1):
            if n % d == 0:
                add_polynomial(via_mobius,
                               multiply_linear(logarithms[n // d], logarithms[n // d]),
                               mobius[d])
                add_polynomial(via_mangoldt,
                               multiply_linear(mangoldt[d], mangoldt[n // d]))
        add_polynomial(via_mangoldt, multiply_linear(mangoldt[n], logarithms[n]))
        require(via_mobius == via_mangoldt, f"Dirichlet coefficient mismatch at {n}")
        require(all(value > 0 for value in via_mobius.values()),
                f"negative formal coefficient at {n}")
        if via_mobius:
            nonzero += 1
        rows.append({"n": n, "terms": [
            {"log_primes": list(key), "coefficient": value}
            for key, value in sorted(via_mobius.items())]})
    return {"arithmetic": "exact integer coefficients of formal quadratic log-prime polynomials",
            "range": [1, SMALL_LIMIT], "values_compared": SMALL_LIMIT,
            "nonzero_polynomials": nonzero,
            "all_identities_equal": True, "all_polynomials_nonnegative": True,
            "identities": ["a(n)=sum_{d|n} mu(d)*log(n/d)^2",
                           "a(n)=Lambda(n)*log(n)+sum_{uv=n} Lambda(u)*Lambda(v)"],
            "rows": rows, "measured_wall_seconds": time.perf_counter() - started}


def residue_observations(dps):
    started = time.perf_counter()
    with mp.workdps(dps):
        build_start = time.perf_counter()
        zeros = [mp.zetazero(j) for j in range(1, 5)]
        build_seconds = time.perf_counter() - build_start
        evaluation_start = time.perf_counter()
        rows = []
        tolerance = mp.power(10, -(dps - 10))
        for j, rho in enumerate(zeros, 1):
            gamma = mp.im(rho)
            zeta_first = mp.zeta(rho, derivative=1)
            require(abs(zeta_first) > tolerance, "observed first derivative is too small")
            residue = mp.zeta(rho, derivative=2) / zeta_first
            theta_first = mp.diff(mp.siegeltheta, gamma)
            hardy_first = mp.diff(mp.siegelz, gamma)
            hardy_second = mp.diff(mp.siegelz, gamma, 2)
            formula = -2 * theta_first - mp.j * hardy_second / hardy_first
            difference = abs(residue - formula)
            require(difference < tolerance, "residue identity failed numerical check")
            rows.append({"zero_index": j, "gamma": number(gamma, dps),
                         "residue": complex_record(residue, dps),
                         "formula_value": complex_record(formula, dps),
                         "theta_first_derivative": number(theta_first, dps),
                         "hardy_derivative_ratio": number(hardy_second / hardy_first, dps),
                         "identity_absolute_difference": number(difference, 15)})
        evaluation_seconds = time.perf_counter() - evaluation_start
        return {"decimal_precision": dps, "zero_count": 4,
                "status": "approximate observations, not certified simple-zero enclosures",
                "conditional_identity": "zeta''(rho)/zeta'(rho)=-2*theta'(gamma)-i*HardyZ''(gamma)/HardyZ'(gamma)",
                "identity_hypothesis": "a simple zero rho=1/2+i*gamma; numerical nonzero derivative is not a simplicity proof",
                "comparison_tolerance": number(tolerance, 15), "rows": rows,
                "zero_generation_seconds": build_seconds,
                "derivative_evaluation_seconds": evaluation_seconds,
                "total_measured_wall_seconds": time.perf_counter() - started}


def compare_residue_precisions(low, high):
    with mp.workdps(high["decimal_precision"] + 10):
        differences = []
        ordinate_differences = []
        for a, b in zip(low["rows"], high["rows"], strict=True):
            x, y = a["residue"], b["residue"]
            differences.append(abs(mp.mpc(x["real"], x["imag"]) -
                                   mp.mpc(y["real"], y["imag"])))
            ordinate_differences.append(abs(mp.mpf(a["gamma"]) - mp.mpf(b["gamma"])))
        tolerance = mp.power(10, -(low["decimal_precision"] - 10))
        require(max(differences + ordinate_differences) < tolerance,
                "residue precision comparison failed")
        return {"status": "numerical repeatability only",
                "maximum_residue_absolute_difference": number(max(differences), 20),
                "maximum_ordinate_absolute_difference": number(max(ordinate_differences), 20),
                "comparison_tolerance": number(tolerance, 15), "passed": True}


def coefficient_conditioning_checks():
    started = time.perf_counter()
    rows = []
    with mp.workdps(80):
        tolerance = mp.mpf("1e-65")
        for p, q in KNOWN_PAIRS:
            n = p * q
            root = mp.sqrt(n)
            logarithm = mp.log(n)
            coefficient = 2 * mp.log(p) * mp.log(q)
            gap = mp.log(mp.mpf(p) / q)
            a_max = logarithm ** 2 / 2
            ratio_bound = mp.mpf(2 * p) / q
            D = mp.log(ratio_bound)
            a_min = (logarithm ** 2 - D ** 2) / 2

            def sum_model(a):
                require(a <= a_max, "sum model outside its real domain")
                return 2 * root * mp.cosh(mp.sqrt(logarithm ** 2 - 2 * a) / 2)

            reconstructed_sum = sum_model(coefficient)
            absolute_derivative = root * mp.sinh(gap / 2) / gap
            lower_slope = root / 2
            upper_slope = root * mp.sinh(D / 2) / D
            sufficient_radius = D / (2 * root * mp.sinh(D / 2))
            radius = min(sufficient_radius / 8, (coefficient - a_min) / 4,
                         (a_max - coefficient) / 4)
            require(radius > 0, "nonpositive test radius")
            require(abs(reconstructed_sum - (p + q)) < tolerance,
                    "coefficient-to-sum identity mismatch")
            derivative_numerical = mp.diff(sum_model, coefficient)
            require(abs(derivative_numerical + absolute_derivative) < tolerance,
                    "coefficient derivative mismatch")
            require(lower_slope <= absolute_derivative <= upper_slope,
                    "derivative outside proved bounds")
            perturbed = []
            for sign in (-1, 1):
                estimated = coefficient + sign * radius
                require(a_min < estimated < a_max, "perturbation outside ratio domain")
                actual_error = abs(estimated - coefficient)
                sum_error = abs(sum_model(estimated) - reconstructed_sum)
                require(sum_error + tolerance >= lower_slope * actual_error,
                        "necessary error implication failed")
                require(sum_error <= upper_slope * actual_error + tolerance,
                        "sufficient error bound failed")
                require(sum_error < mp.mpf(1) / 2, "small-radius sum error too large")
                perturbed.append({"sign": sign, "coefficient_error": number(actual_error),
                                  "sum_error": number(sum_error)})
            interval_low = sum_model(coefficient + radius)
            interval_high = sum_model(coefficient - radius)
            require(interval_low - tolerance <= p + q <= interval_high + tolerance,
                    "known sum is not in image interval")
            require(interval_high - interval_low < 1, "image interval width is not below one")
            require(interval_high - interval_low + tolerance >= 2 * lower_slope * radius,
                    "image interval width violates lower slope bound")
            boundary_error = 1 / root
            require(a_min < coefficient - boundary_error, "boundary example outside ratio domain")
            boundary_sum_error = sum_model(coefficient - boundary_error) - reconstructed_sum
            require(boundary_sum_error + tolerance >= mp.mpf(1) / 2,
                    "necessary half-unit threshold failed")
            rows.append({"known_p": p, "known_q": q, "known_product": n,
                         "coefficient": number(coefficient),
                         "known_sum": p + q, "sum_identity_absolute_difference": number(abs(reconstructed_sum-(p+q)),15),
                         "absolute_derivative": number(absolute_derivative),
                         "lower_derivative_bound": number(lower_slope),
                         "ratio_promise_R": number(ratio_bound),
                         "sufficient_coefficient_radius": number(sufficient_radius),
                         "chosen_radius": number(radius), "perturbations": perturbed,
                         "image_interval": [number(interval_low), number(interval_high)],
                         "coefficient_error_at_necessary_boundary": number(boundary_error),
                         "sum_error_at_necessary_boundary": number(boundary_sum_error)})
    return {"status": "approximate arithmetic checks with supplied factors; no factor recovery",
            "decimal_precision": 80, "absolute_tolerance": "1e-65",
            "known_pair_count": len(KNOWN_PAIRS), "interval_cases": len(KNOWN_PAIRS),
            "small_perturbation_cases": 2 * len(KNOWN_PAIRS),
            "necessary_boundary_cases": len(KNOWN_PAIRS), "rows": rows,
            "measured_wall_seconds": time.perf_counter() - started}


def gaussian_resolution_checks():
    started = time.perf_counter()
    rows = []
    with mp.workdps(100):
        tolerance = mp.mpf("1e-85")
        limit = mp.exp(-72)
        for bits in SYNTHETIC_EXPONENTS:
            n = mp.mpf(2) ** bits
            # log1p retains the tiny logarithmic gap even when 1+1/n would round.
            delta = mp.log1p(1 / n)
            epsilon = 1 / mp.sqrt(n)
            threshold_ratio = mp.sqrt(2 * mp.log(1 / epsilon)) / (n * delta)
            fixed_response = mp.exp(-mp.mpf(1) / 2 * (12 * n * delta) ** 2)
            threshold_response = mp.exp(-mp.mpf(1) / 2 * (threshold_ratio * n * delta) ** 2)
            relative_difference = abs(threshold_response / epsilon - 1)
            require(relative_difference < tolerance, "Gaussian threshold equality failed")
            lower_ratio = mp.sqrt(2 * mp.log(1 / epsilon))
            require(threshold_ratio + tolerance >= lower_ratio,
                    "Gaussian scale lower bound failed")
            require(fixed_response + tolerance >= limit,
                    "fixed-scale response violated its limiting lower bound")
            require(delta > 0, "log1p lost the positive adjacent logarithmic gap")
            rows.append({"synthetic_exponent_b": bits, "synthetic_N": "2^"+str(bits),
                         "adjacent_log_gap": number(delta, 45),
                         "requested_frequency_attenuation": number(epsilon, 45),
                         "fixed_tau_over_N": 12,
                         "fixed_scale_adjacent_response": number(fixed_response, 45),
                         "fixed_scale_meets_requested_attenuation": bool(fixed_response <= epsilon),
                         "threshold_tau_over_N": number(threshold_ratio, 45),
                         "lower_bound_sqrt_log_N": number(lower_ratio, 45),
                         "threshold_relative_error": number(relative_difference, 15)})
    return {"status": "approximate response of a specified Gaussian kernel on synthetic frequencies",
            "decimal_precision": 100, "relative_tolerance": "1e-85",
            "case_count": len(rows), "gap_evaluation": "log1p(1/N), never log(1+1/N) or a subtraction of logs",
            "fixed_scale_limit_exp_minus_72": number(limit, 45),
            "scope": "Frequency response only. No assertion that a(N+1) is nonzero for any RSA challenge. No factoring lower bound.",
            "rows": rows, "measured_wall_seconds": time.perf_counter() - started}


def run_checks():
    started = time.perf_counter()
    exact = exact_dirichlet_coefficients()
    low = residue_observations(40)
    high = residue_observations(70)
    comparison_start = time.perf_counter()
    comparison = compare_residue_precisions(low, high)
    comparison_seconds = time.perf_counter() - comparison_start
    conditioning = coefficient_conditioning_checks()
    gaussian = gaussian_resolution_checks()
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_bytes = int(peak if sys.platform == 'darwin' else 1024 * peak)
    return {"schema_version": 1, "author": "Dom the Developer",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "python_version": platform.python_version(), "mpmath_version": mp.__version__,
            "scope": {"actual_factor_attempt": False, "rsa_target_input": False,
                      "supplied_factors_used_only_for_known_tiny_identities": True,
                      "source_second_harmonic_theorem_verified": False,
                      "formal_or_interval_certification": False,
                      "exact_component": "formal Dirichlet-coefficient polynomials for n=1..128",
                      "approximate_components": "zeta derivatives, conditioning, Gaussian frequency responses"},
            "exact_dirichlet_coefficients": exact,
            "residue_identity_runs": [low, high],
            "residue_precision_comparison": comparison,
            "coefficient_conditioning": conditioning,
            "gaussian_resolution": gaussian,
            "timings": {"first_residue_run_seconds": low["total_measured_wall_seconds"],
                        "independent_residue_repeat_and_comparison_seconds": high["total_measured_wall_seconds"] + comparison_seconds,
                        "comparison_seconds": comparison_seconds,
                        "total_wall_seconds": time.perf_counter() - started},
            "storage": {"persistent_lookup_index_bytes": 0,
                        "whole_process_peak_rss_bytes": peak_bytes,
                        "scope": "Interpreter and all working data; zero generation is fresh in each precision run."},
            "all_checks_passed": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('results.json'))
    args = parser.parse_args()
    result = run_checks()
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n', encoding='utf-8')
    print(json.dumps({"output": str(args.output), "all_checks_passed": result['all_checks_passed'],
                      "exact_coefficient_values": result['exact_dirichlet_coefficients']['values_compared'],
                      "zero_count_per_precision": 4,
                      "known_pair_count": len(KNOWN_PAIRS),
                      "gaussian_cases": len(SYNTHETIC_EXPONENTS),
                      "residue_precision_comparison": result['residue_precision_comparison'],
                      "timings": result['timings']}, indent=2))


if __name__ == '__main__':
    main()
