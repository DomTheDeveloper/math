#!/usr/bin/env python3
"""Exact bounded controls for certified selected-measurement theorems.

Dom the Developer. December 7, 2026.
All targets use fixed supplied primes through 97. No arguments, unknown-input
solver, candidate-interval search, floating-point arithmetic, timings, or
cryptographic-size experiment are supported. General results are written proofs.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import json
import sys

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
INDEX = {p: i+1 for i, p in enumerate(PRIMES)}
PAIRS = tuple((p, q) for i, p in enumerate(PRIMES) for q in PRIMES[1:i])


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def floor(value):
    value = F(value)
    return value.numerator // value.denominator


def ceil(value):
    return -floor(-F(value))


def lower_tie_round(value, residue):
    """Exact spacing-four lattice rounding; a midpoint chooses the lower point."""
    return residue+4*ceil((F(value)-residue-2)/4)


def exact(value):
    if isinstance(value, F):
        return value.numerator if value.denominator == 1 else str(value)
    if isinstance(value, dict):
        return {k: exact(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [exact(v) for v in value]
    return value


def open_interval_counts(center, radius, root_floor):
    """Only endpoint arithmetic: no integer in the interval is enumerated."""
    lower, upper = F(center)-radius, F(center)+radius
    first, last = floor(lower)+1, ceil(upper)-1
    count = max(0, last-first+1)
    odd_first = first if first % 2 else first+1
    odd_last = last if last % 2 else last-1
    odd_count = max(0, (odd_last-odd_first)//2+1)
    clipped_first, clipped_last = max(first, 3), min(last, root_floor)
    return {
        'lower_open': lower, 'upper_open': upper,
        'integer_count': count, 'odd_count': odd_count,
        'clipped_first': clipped_first, 'clipped_last': clipped_last,
        'clipped_count': max(0, clipped_last-clipped_first+1),
    }


def main():
    check(len(sys.argv) == 1, 'This fixed-fixture verifier accepts no arguments.')
    check(len(PAIRS) == 276, 'shared supplied-pair domain')
    counts = dict.fromkeys((
        'rank_margin_endpoints', 'full_sqrt_radius_n_over_2',
        'full_sqrt_refined_radius', 'scaled_sqrt_endpoint_bounds',
        'rational_floor_perturbations', 'open_interval_lattice_counts',
        'perimeter_excess_bounds', 'height_lattice_tie_conventions',
        'perimeter_rational_error_endpoints', 'perimeter_integer_outputs',
        'perimeter_integer_excluded_neighbors', 'general_perimeter_error_intervals',
    ), 0)
    area_examples, perimeter_examples, general_examples = [], [], []
    attained_excess_inputs = []
    for p, q in PAIRS:
        N, b = p*q, INDEX[q]-1
        h, E = p*(q-2), b*p*(q-2)
        n, s = N.bit_length(), isqrt(N)
        check(s*s < N, 'distinct supplied primes give a nonsquare')
        L, U = E-(b-1)*N, b*N-E
        check(L > 0 and L*L > N, 'full lower rank margin')
        check(U > 0 and U*U > N, 'full upper rank margin')
        counts['rank_margin_endpoints'] += 2
        radii = (F(n, 2), max(F(2), F(n, 5)))
        for i, radius in enumerate(radii):
            check((q+radius)**2*N < (2*b*p*radius)**2,
                  'full irrational positive area endpoint')
            counts[('full_sqrt_radius_n_over_2', 'full_sqrt_refined_radius')[i]] += 1
            for alpha in (F(1, 4), F(1, 2)):
                check((q+alpha*radius)**2*N < (2*b*p*radius)**2,
                      'scaled irrational endpoint with alpha positive')
                counts['scaled_sqrt_endpoint_bounds'] += 1
        for alpha in (F(-1), F(-1, 2), F(0), F(1, 2), F(1)):
            M = E+alpha*s
            beta = ceil(M/N)
            p_est = F(beta*N-M, 2*beta)
            q_est = F(N)/p_est
            check(beta == b and p_est > 0, 'finite floor perturbation preserves base')
            check(abs(q_est-q) < radii[0] and abs(q_est-q) < radii[1],
                  'known supplied q lies within both strict radius bounds')
            if alpha == 0:
                check(p_est == p and q_est == q, 'zero error gives exact identities')
            counts['rational_floor_perturbations'] += 1
            intervals = []
            for radius in radii:
                interval = open_interval_counts(q_est, radius, s)
                check(interval['lower_open'] < q < interval['upper_open'],
                      'known q belongs to open interval')
                check(interval['clipped_first'] <= q <= interval['clipped_last'],
                      'physical clipping retains known q')
                check(interval['integer_count'] <= ceil(2*radius), 'open integer count')
                check(interval['odd_count'] <= ceil(radius), 'open odd-lattice count')
                counts['open_interval_lattice_counts'] += 1
                intervals.append({'radius': radius, **interval})
            if N in (15, 21, 35, 77, 91, 8633):
                area_examples.append({'N': N, 'supplied_p': p, 'supplied_q': q,
                                      'b': b, 'E': E, 'alpha': alpha, 'M': M,
                                      'q_estimate': q_est, 'intervals': intervals})

        C = 2*(s+1)
        delta, R = F(b, C), h+F(b, C)
        check(0 < delta <= F(1, 6), 'sharp perimeter excess range')
        counts['perimeter_excess_bounds'] += 1
        if delta == F(1, 6):
            attained_excess_inputs.append(N)
        residue = (N-2) % 4
        check(h % 4 == residue, 'known height residue')
        check(lower_tie_round(h+2, residue) == h, 'upper tie chooses lower height')
        check(lower_tie_round(h-2, residue) == h-4, 'lower tie is outside height cell')
        counts['height_lattice_tie_conventions'] += 2
        for eta in (F(-23, 12), F(23, 12)):
            estimate = R+eta
            centered = estimate-F(1, 12)
            check(-2 < centered-h <= 2, 'rational endpoint in half-open height cell')
            check(lower_tie_round(centered, residue) == h, 'rational endpoint recovery')
            counts['perimeter_rational_error_endpoints'] += 1
        for offset in (-1, 0, 1, 2):
            estimate = h+offset
            check(abs(estimate-R) <= 2, 'admissible integer-output error')
            check(abs(F(estimate)-F(1, 2)-h) < 2, 'integer centered strict margin')
            check(lower_tie_round(F(estimate)-F(1, 2), residue) == h,
                  'integer-output known-height recovery')
            counts['perimeter_integer_outputs'] += 1
        for offset in (-2, 3):
            check(abs(h+offset-R) > 2, 'neighboring integer output is inadmissible')
            counts['perimeter_integer_excluded_neighbors'] += 1

        for epsilon in (F(0), F(1, 4), F(23, 12), F(2), F(4), F(n*n)):
            for estimate in sorted({R-epsilon, R, R+epsilon}):
                lower, upper = estimate-epsilon-F(1, 6), estimate+epsilon
                first_index = ceil((lower-residue)/4)
                last_index = ceil((upper-residue)/4)-1
                count = max(0, last_index-first_index+1)
                K = ceil(epsilon/2+F(1, 24))
                known_index = (h-residue)//4
                check(lower <= h < upper, 'known height in general half-open interval')
                check(first_index <= known_index <= last_index, 'height lattice endpoints')
                check(count <= K, 'general perimeter lattice count')
                physical_first = ceil(F(1-residue, 4))
                physical_last = floor(F(N-1-residue, 4))
                clipped_first = max(first_index, physical_first)
                clipped_last = min(last_index, physical_last)
                clipped_count = max(0, clipped_last-clipped_first+1)
                check(clipped_first <= known_index <= clipped_last, 'physical height clipping')
                check(clipped_count <= count, 'clipping does not increase lattice count')
                counts['general_perimeter_error_intervals'] += 1
                if N in (15, 35, 77, 91, 8633) and epsilon in (2, n*n) and estimate == R:
                    general_examples.append({'N': N, 'epsilon': epsilon, 'estimate': estimate,
                                             'lower_inclusive': lower, 'upper_exclusive': upper,
                                             'known_height': h, 'lattice_count': count,
                                             'proved_count_bound': K, 'clipped_count': clipped_count})
        if N in (15, 35, 77, 91, 143, 8633):
            perimeter_examples.append({'N': N, 'supplied_p': p, 'supplied_q': q,
                                       'b': b, 'h': h, 'C': C, 'delta': delta, 'R': R})

    check(sorted(attained_excess_inputs) == [35, 77, 143, 221, 323, 437],
          'finite equality cases agree with written classification')
    small_prime_table = []
    for q in PRIMES[2:15]:
        b = INDEX[q]-1
        ratio = F(q, 2*b-1)
        check(ratio < 2, 'complete small-prime refinement table')
        small_prime_table.append({'q': q, 'b': b, 'ratio': ratio})

    tie_examples = []
    for p, q in ((7, 5), (11, 7)):
        N, b = p*q, INDEX[q]-1
        h, residue = p*(q-2), (p*q-2) % 4
        R = h+F(b, 2*(isqrt(N)+1))
        estimate = R+F(23, 12)
        tie_value = estimate-F(1, 12)
        check(tie_value == h+2 and lower_tie_round(tie_value, residue) == h,
              'specified upper tie succeeds')
        increment = F(1, 120)
        wrong_height = lower_tie_round(tie_value+increment, residue)
        check(wrong_height == h+4, 'just-above-budget centered rule changes height')
        output = (N-wrong_height)//2
        check(output == (5 if N == 35 else 9), 'specified direct-output negative control')
        check((N % output == 0) == (N == 35), 'N35 coincidence and N77 actual nonfactor')
        tie_examples.append({'N': N, 'h': h, 'R': R, 'permitted_estimate': estimate,
                             'centered_upper_tie': tie_value, 'tie_output': h,
                             'extra_error': increment, 'wrong_height_above_budget': wrong_height,
                             'resulting_direct_output': output, 'output_divides_N': N % output == 0})

    # A rational estimate does not satisfy the separate integer-output promise.
    N, h, R = 77, 55, F(331, 6)
    rational_estimate = R-2
    wrong_integer_protocol = lower_tie_round(rational_estimate-F(1, 2), (N-2) % 4)
    check(rational_estimate.denominator != 1 and wrong_integer_protocol == 51,
          'integer protocol must not be applied to an arbitrary rational estimate')
    check((N-wrong_integer_protocol)//2 == 13 and N % 13 != 0,
          'fixed rational-protocol distinction gives a nonfactor')

    # These are symbolic rational constants, not generated large primes or keys.
    log2_series_upper = F(56, 81)+F(1, 540)
    check(log2_series_upper == F(1123, 1620), 'exact logarithm series constant')
    exp07_lower = sum(F(7, 10)**j/factorial(j) for j in range(5))
    exp4_lower = sum(F(4)**j/factorial(j) for j in range(9))
    check(exp07_lower == F(482921, 240000) > 2, 'finite exponential lower sum')
    check(exp4_lower == F(16831, 315) > 53, 'finite exponential lower sum')
    area_radius_upper = 1024*log2_series_upper/(2-F(42, 2**20))
    check(area_radius_upper == F(150726508544, 424664775) < 355,
          'symbolic 2048 radius comparison')
    balanced_excess_upper = F(62753, 68200000)
    check(balanced_excess_upper < F(1, 1024), 'symbolic balanced excess comparison')
    check(F(4095, 2048)+F(1, 2048) == 2, 'balanced centered error budget')
    check(ceil(2*F(2048, 5)) == 820 and ceil(F(2048, 5)) == 410,
          'general 2048 open-interval counts')
    check(ceil(2*F(355)) == 710 and ceil(F(355)) == 355,
          'specialized open-interval counts')
    check(15 < 4**2 and 21 < 5**2 and 25*21 < 28**2,
          'exact smallest-input endpoint constants')
    check(ceil(F(35, 35)) == 1 and F((42-35)**2, 35) == F(7, 5),
          'restricted rank-ceiling endpoint sharpness example')

    expected = {
        'rank_margin_endpoints': 552,
        'full_sqrt_radius_n_over_2': 276,
        'full_sqrt_refined_radius': 276,
        'scaled_sqrt_endpoint_bounds': 1104,
        'rational_floor_perturbations': 1380,
        'open_interval_lattice_counts': 2760,
        'perimeter_excess_bounds': 276,
        'height_lattice_tie_conventions': 552,
        'perimeter_rational_error_endpoints': 552,
        'perimeter_integer_outputs': 1104,
        'perimeter_integer_excluded_neighbors': 552,
        'general_perimeter_error_intervals': 4416,
    }
    check(counts == expected, 'complete declared fixed-fixture coverage')
    report = {
        'title': 'Exact bounded controls for certified selected measurements',
        'byline': 'Dom the Developer', 'manuscript_date': 'December 7, 2026',
        'prime_fixtures': PRIMES, 'shared_supplied_odd_prime_pairs': len(PAIRS),
        'largest_supplied_target': max(p*q for p, q in PAIRS), 'counts': counts,
        'scope': {
            'inputs': 'Every target uses fixed supplied primes through 97. All categories share the same 276 odd-prime pairs.',
            'arithmetic': 'Only standard-library integers, Fraction, factorial, and isqrt; no floating-point arithmetic.',
            'full_irrational_endpoints': 'Squared positive inequalities check the worst full sqrt(N) endpoint without approximating its radical. The negative endpoint is smaller by the written identity.',
            'intervals': 'Known supplied q or h is checked against endpoints. Counts use integer/lattice endpoint formulas only; no candidate interval is enumerated or searched.',
            'general_perimeter': 'Six declared error budgets, using each distinct estimate among R-epsilon, R, R+epsilon; epsilon zero contributes one estimate.',
            'symbolic_2048': 'Only rational constants and analytical interval counts are checked. No 2048-bit primes, moduli, or targets are constructed or factored.',
            'counting': 'Category counts are checks on shared fixtures, not extra distinct inputs, success rates, timings, or universal proofs.',
            'limitations': 'No unknown-input solver, selected-measurement evaluator, search, cryptographic-size run, or new formal proof. General theorems and external analytic bounds are written arguments.',
        },
        'area_examples': area_examples, 'perimeter_examples': perimeter_examples,
        'general_perimeter_examples': general_examples,
        'small_prime_refinement_table': small_prime_table,
        'excess_equality_inputs': sorted(attained_excess_inputs),
        'tie_and_just_above_examples': tie_examples,
        'integer_protocol_negative_control': {
            'N': 77, 'supplied_h': 55, 'rational_estimate': rational_estimate,
            'absolute_error': 2, 'misapplied_integer_protocol_height': wrong_integer_protocol,
            'resulting_nonfactor': 13,
        },
        'restricted_ceiling_endpoint': {'N': 35, 'b': 2, 'E': 42, 'M': 35,
                                       'wrong_ceiling': 1, 'squared_error_over_N': F(7, 5)},
        'symbolic_constants': {
            'log2_series_upper': log2_series_upper,
            'exp07_lower_partial_sum': exp07_lower, 'exp4_lower_partial_sum': exp4_lower,
            'area_2048_radius_upper': area_radius_upper,
            'distance_below_355': F(355)-area_radius_upper,
            'area_2048_open_integer_count_bound': 710,
            'area_2048_open_odd_count_bound': 355,
            'normalized_area_error_binary_exponent': -1024,
            'balanced_perimeter_excess_upper': balanced_excess_upper,
            'balanced_excess_target': F(1, 1024),
            'balanced_rational_error_allowance': F(4095, 2048),
            'balanced_center': F(1, 2048),
            'scope': 'Exact rational arithmetic verifies constants used by written proofs, not the external prime-counting theorem or a cryptographic experiment.',
        },
        'all_checks_passed': True,
    }
    out = Path(__file__).resolve().with_name('verification.json')
    out.write_text(json.dumps(exact(report), indent=2)+'\n', encoding='utf-8')
    print('All exact bounded certified-measurement controls passed.')
    print(json.dumps({'shared_supplied_pairs': len(PAIRS), 'counts': counts,
                      'tie_examples': len(tie_examples), 'symbolic_2048_only': True}, indent=2))


if __name__ == '__main__':
    main()
