#!/usr/bin/env python3
"""Exact fixed-fixture controls for the selected-measurement continuation.

By Dom the Developer. December 7, 2026.
Every target is constructed from the fixed supplied prime list through 97.
No arguments, unknown-input search, candidate-interval enumeration, timing,
floating-point arithmetic, or cryptographic-size experiment is supported.
General accuracy and complexity theorems are written proofs in the notes.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json
import sys

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
INDEX = {p: i + 1 for i, p in enumerate(PRIMES)}
PAIRS = tuple((p, q) for i, p in enumerate(PRIMES)
              for q in PRIMES[1:i])


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(value):
    value = F(value)
    return value.numerator if value.denominator == 1 else str(value)


def ceiling(value):
    value = F(value)
    return -((-value.numerator) // value.denominator)


def nearest_lattice(value, residue, spacing):
    """Ordinary rational rounding utility, with ties rejected explicitly."""
    value = F(value)
    scaled = (value-residue)/spacing
    lower = residue + spacing*(scaled.numerator//scaled.denominator)
    upper = lower + spacing
    dl, du = abs(value-lower), abs(value-upper)
    check(dl != du, 'rounding fixture must not lie at a lattice tie')
    return lower if dl < du else upper


def main():
    check(len(sys.argv) == 1, 'This fixed-fixture verifier accepts no arguments.')
    check(len(PAIRS) == 276, 'expected shared supplied-pair domain')
    counts = {
        'selected_normalization': 0,
        'direct_area_perturbations': 0,
        'relative_area_endpoint_perturbations': 0,
        'coarse_area_floor_perturbations': 0,
        'rational_perimeter_targets': 0,
        'rational_perimeter_endpoint_perturbations': 0,
        'height_lattice_identities': 0,
        'centered_hybrid_error_corners': 0,
        'triangle_moment_indices': 0,
        'rectangle_moment_indices': 0,
        'super_triangle_even_moments': 0,
        'super_triangle_odd_zero_moments': 0,
        'normalized_parabola_samples': 0,
    }
    selected_examples = []
    moment_examples = []
    for p, q in PAIRS:
        N, b = p*q, INDEX[q]-1
        h, E, S = N-2*p, b*(N-2*p), b+N-2*p
        n, root_floor = N.bit_length(), isqrt(N)
        check(root_floor*root_floor < N, 'distinct prime product is nonsquare')
        root_ceil = root_floor+1
        mu = F(E, N)
        check(mu == F(b*(q-2), q), 'normalized area cancels p')
        check(b-1 < mu < b and ceiling(mu) == b, 'normalized rank cell')
        check(mu.denominator == q, 'normalized reduced denominator is q')
        check(E-(b-1)*N == p*(q-2*b) > 2*b, 'lower area-cell margin')
        check(b*N-E == 2*b*p > 2*b, 'upper area-cell margin')
        check((E-b*(N-2)) % (4*b) == 0, 'selected area lattice')
        counts['selected_normalization'] += 1

        for multiple in (F(-3, 2), F(-1, 2), F(0), F(1, 2), F(3, 2)):
            Ehat = E+multiple*b
            known_base = ceiling(Ehat/N)
            check(known_base == b, 'direct area perturbation preserves base')
            p_estimate = F(known_base*N-Ehat, 2*known_base)
            check(abs(p_estimate-p) < 1, 'direct area odd-prime error')
            check(nearest_lattice(p_estimate, 1, 2) == p, 'odd-prime lattice rounding')
            counts['direct_area_perturbations'] += 1
        for sign in (-1, 1):
            Ehat = E+sign*F(2*E, N)
            check(abs(Ehat-E) < 2*b, 'relative endpoint has strict absolute margin')
            known_base = ceiling(Ehat/N)
            check(known_base == b, 'relative area endpoint preserves base')
            p_estimate = F(known_base*N-Ehat, 2*known_base)
            check(nearest_lattice(p_estimate, 1, 2) == p, 'relative area odd-prime rounding')
            counts['relative_area_endpoint_perturbations'] += 1

        coarse = []
        for alpha in (F(-1), F(-1, 2), F(0), F(1, 2), F(1)):
            M = E+alpha*F(root_floor, 2)
            known_base = ceiling(M/N)
            check(known_base == b, 'coarse floor-bounded estimate preserves base')
            p_estimate = F(known_base*N-M, 2*known_base)
            q_estimate = F(N)/p_estimate
            check(p_estimate > F(3*p, 4), 'positive coarse p estimate')
            check(abs(q_estimate-q) < F(q, 3*b), 'coarse arithmetic error bound')
            check(abs(q_estimate-q) < F(n, 2), 'known q lies in proved short interval')
            # No integers in this interval are enumerated or searched.
            counts['coarse_area_floor_perturbations'] += 1
            if N in (91, 291, 8633):
                coarse.append({'alpha': exact(alpha), 'area_estimate': exact(M),
                               'q_estimate': exact(q_estimate),
                               'known_q_error': exact(abs(q_estimate-q)),
                               'interval_radius': exact(F(n, 2))})

        C = 2*root_ceil
        R = h+F(b, C)
        check(0 < R-h < F(1, 4), 'normalized rational perimeter excess')
        counts['rational_perimeter_targets'] += 1
        for sign in (-1, 1):
            Rhat = R+sign*F(1, 4)
            check(abs(Rhat-h) < F(1, 2), 'rational target rounding margin')
            check(nearest_lattice(Rhat, 0, 1) == h, 'rational target known-height rounding')
            counts['rational_perimeter_endpoint_perturbations'] += 1

        residue = (N-2) % 4
        check(h % 4 == residue, 'known height lattice')
        check(S-F(E, N) == h+F(2*b, q), 'hybrid perimeter-area identity')
        check(abs(F(2*b, q)-F(1, 2)) < F(1, 2), 'strict intrinsic hybrid margin')
        counts['height_lattice_identities'] += 1
        for sign_S in (-1, 1):
            for sign_E in (-1, 1):
                Shat = S+sign_S*F(3, 4)
                Ehat = E+sign_E*F(3*N, 4)
                centered = Shat-Ehat/N-F(1, 2)
                check(abs(centered-h) < 2, 'hybrid corner lies in height lattice cell')
                check(nearest_lattice(centered, residue, 4) == h, 'hybrid lattice rounding')
                counts['centered_hybrid_error_corners'] += 1

        for r in range(4):
            for s in range(4):
                power = b**(r+1)*h**(s+1)
                beta_expansion = sum(((-1)**k)*comb(s+1, k)*F(1, r+k+1)
                                     for k in range(s+2))
                expanded = F(power, s+1)*beta_expansion
                closed = F(factorial(r)*factorial(s), factorial(r+s+2))*power
                check(expanded == closed, 'finite binomial integral equals factorial moment')
                denominator = factorial(r)*factorial(s)
                check(factorial(r+s+2) % denominator == 0, 'moment multiplier is integer')
                multiplier = factorial(r+s+2)//denominator
                cleared = multiplier*expanded
                check(cleared.denominator == 1 and cleared == power, 'cleared triangle moment')
                check(gcd(N, cleared.numerator) == p, 'triangle monomial gcd')
                counts['triangle_moment_indices'] += 1

                rectangle = F(b**(r+1), r+1)*F(h**(s+1), s+1)
                check(rectangle == F(power, (r+1)*(s+1)), 'rectangle product integral')
                cleared_rectangle = rectangle*(r+1)*(s+1)
                check(cleared_rectangle == power and gcd(N, int(cleared_rectangle)) == p,
                      'cleared rectangle moment gcd')
                counts['rectangle_moment_indices'] += 1
                super_moment = expanded+((-1)**r)*expanded
                if r % 2:
                    check(super_moment == 0, 'odd super-triangle moment vanishes')
                    counts['super_triangle_odd_zero_moments'] += 1
                else:
                    check(super_moment == 2*closed, 'even super-triangle moment doubles')
                    cleared_super = multiplier*super_moment
                    check(cleared_super.denominator == 1 and gcd(N, cleared_super.numerator) == p,
                          'cleared even super-triangle moment gcd')
                    counts['super_triangle_even_moments'] += 1
                if N == 91:
                    moment_examples.append({'r': r, 's': s, 'moment': exact(expanded),
                                            'integer_multiplier': multiplier,
                                            'cleared_moment_gcd': p})
        for u in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            y = u*h
            area = 2*b*y-F(b, h)*y*y
            check(area/E == 2*u-u*u, 'normalized cumulative parabola')
            check(2*b-2*F(b, h)*y == 2*b*(1-u) >= 0, 'parabola derivative')
            counts['normalized_parabola_samples'] += 1
        if N in (15, 21, 91, 143, 291, 8633):
            selected_examples.append({'N': N, 'supplied_p': p, 'supplied_q': q,
                                      'b': b, 'h': h, 'E': E, 'mu': exact(mu),
                                      'C': C, 'rational_target': exact(R),
                                      'height_mod_4': residue, 'coarse_controls': coarse})

    prime_gaps = []
    for lower, upper in zip(PRIMES[1:-1], PRIMES[2:]):
        lower_mu = F((INDEX[lower]-1)*(lower-2), lower)
        upper_mu = F((INDEX[upper]-1)*(upper-2), upper)
        gap = upper_mu-lower_mu
        check(gap >= F(13, 15), 'normalized prime-index gap bound')
        prime_gaps.append({'q': lower, 'next_q': upper, 'gap': exact(gap)})
    check(prime_gaps[0]['gap'] == '13/15', 'sharp supplied gap at 3 and 5')

    N, x, b = 91, F(13), 3
    left_slope = -2*b-F(N)*(N-2*x)/(4*x*x)
    right_slope = -2*b-F(N)*(N-2*x)/(2*x*x)
    derivative_jump = right_slope-left_slope
    check(derivative_jump == F(-35, 4), 'N91 downward derivative jump')
    check((N-2*x)*(3+(F(N)/x-7)/4) == 195, 'left analytic segment value')
    check((N-2*x)*(2+(F(N)/x-5)/2) == 195, 'right analytic segment value')
    jump_example = {'N': 91, 'x': 13, 'selected_area': 195,
                    'left_derivative': exact(left_slope),
                    'right_derivative': exact(right_slope),
                    'derivative_jump': exact(derivative_jump)}

    # Each row names its supplied target factors and one fixed candidate prime.
    candidate_fixtures = (
        (17, 3, 13), (17, 3, 17), (17, 3, 19), (17, 3, 23),
        (83, 3, 79), (43, 3, 41), (41, 3, 43), (71, 3, 73),
        (13, 7, 13),
    )
    candidate_examples = []
    for p, q, m in candidate_fixtures:
        check((p, q) in PAIRS and m in PRIMES, 'candidate fixture belongs to fixed bank')
        N, rank_m = p*q, INDEX[m]
        row_primes = PRIMES[:rank_m-1]
        check(m*m > N and 2*m < N <= m*row_primes[-1], 'admissible fixed candidate row')
        brackets = [(i, lo, hi) for i, (lo, hi) in
                    enumerate(zip(row_primes, row_primes[1:]))
                    if m*lo <= N <= m*hi]
        check(bool(brackets), 'fixed row must contain a crossing segment')
        i, lo, hi = brackets[0]  # At a sample, choose its left segment.
        gamma, K = hi-lo, i*(hi-lo)-lo
        base = F(N+m*K, m*gamma)
        area = base*(N-2*m)
        expression = F(N*N, m)+N*(K-2)-2*K*m
        check(gamma*area == expression, 'scaled candidate area decomposition')
        scaled_fraction = gamma*area-(gamma*area).numerator//(gamma*area).denominator
        check(scaled_fraction == F(N*N % m, m), 'candidate quadratic residue recoding')
        check((area.denominator == 1) == (N % m == 0), 'candidate integrality membership')
        if N % m:
            check(area.denominator % m == 0, 'wrong candidate retains row-prime denominator')
        near = nearest_lattice(area, 0, 1)
        candidate_examples.append({
            'N': N, 'supplied_p': p, 'supplied_q': q, 'candidate_m': m,
            'bracket': [lo, hi], 'gap': gamma, 'base': exact(base),
            'candidate_area': exact(area), 'scaled_fraction': exact(scaled_fraction),
            'N_squared_mod_m': N*N % m, 'integral': area.denominator == 1,
            'nearest_integer_residual': exact(area-near),
        })
    wrong249 = next(v for v in candidate_examples if v['N'] == 249)
    check(wrong249['candidate_area'] == '7735/79', 'fixed close false area')
    check(abs(F(wrong249['nearest_integer_residual'])) < F(1, 10),
          'fixed wrong area lies within one tenth of integer')

    smaller_fixtures = (
        (5, 3, 3), (7, 3, 3),
        (17, 3, 3), (17, 3, 5), (17, 3, 7),
        (13, 7, 3), (13, 7, 5), (13, 7, 7),
        (13, 11, 3), (13, 11, 5), (13, 11, 7), (13, 11, 11),
    )
    smaller_examples = []
    for p, q, t in smaller_fixtures:
        N, bt = p*q, INDEX[t]-1
        check((p, q) in PAIRS and t*t < N, 'fixed smaller-prime candidate')
        value = N*bt*F(t-2, t)
        residue = (-2*N*bt) % t
        fractional = value-value.numerator//value.denominator
        check(fractional == F(residue, t), 'smaller-candidate residue recoding')
        check((pow(-2*bt, -1, t)*residue) % t == N % t, 'residue recoding is invertible')
        check(value.denominator == (1 if N % t == 0 else t), 'smaller-candidate denominator')
        smaller_examples.append({'N': N, 'supplied_p': p, 'supplied_q': q,
                                 'candidate_t': t, 'candidate_area': exact(value),
                                 'fractional_part': exact(fractional),
                                 'original_residue': N % t,
                                 'recoded_residue': residue})

    polynomial_mod3 = []
    for c in range(3):
        first, second = gcd(15, 1+c*5), gcd(21, 1+c*7)
        residues = [(1+2*c) % 3, (1+c) % 3]
        check((first, second) in ((1, 1), (3, 1), (1, 3)), 'mod3 weight outcomes')
        check(first == 1 or second == 1, 'every constant residue fails on a supplied input')
        polynomial_mod3.append({'f_zero_mod_3': c, 'argument_residues_mod_3': residues,
                                'gcd_for_N15': first, 'gcd_for_N21': second})
    check([(x['gcd_for_N15'], x['gcd_for_N21']) for x in polynomial_mod3]
          == [(1, 1), (3, 1), (1, 3)], 'complete mod3 table')

    p, q = 71, 67
    N, b, h = p*q, INDEX[q]-1, p*(q-2)
    check((p, q) in PAIRS and p.bit_length() == q.bit_length() == 7,
          'same-bit supplied finite-bank example')
    bank = (('1', 1), ('X', N), ('X+1', N+1),
            ('X^2+2', N*N+2), ('X^3+3', N*N*N+3))
    bank_results = []
    for label, weight in bank:
        result = gcd(N, b+weight*h)
        check(result == 1, 'fixed polynomial bank misses supplied balanced pair')
        bank_results.append({'polynomial': label, 'weight_mod_q': weight % q,
                             'gcd': result})
    balanced_example = {
        'N': N, 'supplied_p': p, 'supplied_q': q, 'factor_bits': 7,
        'b': b, 'h': h, 'bank': bank_results,
        'scope': 'One predeclared fixed bank and supplied pair; not a finite proof of the general infinitude theorem.',
    }

    expected = {
        'selected_normalization': 276,
        'direct_area_perturbations': 1380,
        'relative_area_endpoint_perturbations': 552,
        'coarse_area_floor_perturbations': 1380,
        'rational_perimeter_targets': 276,
        'rational_perimeter_endpoint_perturbations': 552,
        'height_lattice_identities': 276,
        'centered_hybrid_error_corners': 1104,
        'triangle_moment_indices': 4416,
        'rectangle_moment_indices': 4416,
        'super_triangle_even_moments': 2208,
        'super_triangle_odd_zero_moments': 2208,
        'normalized_parabola_samples': 1380,
    }
    check(counts == expected, 'all requested categories have complete fixed-fixture coverage')
    report = {
        'title': 'Exact bounded controls for coarse selected measurements',
        'byline': 'Dom the Developer',
        'manuscript_date': 'December 7, 2026',
        'prime_fixtures': list(PRIMES),
        'shared_supplied_odd_prime_pairs': len(PAIRS),
        'largest_supplied_target': max(p*q for p, q in PAIRS),
        'counts': counts,
        'scope': {
            'arithmetic': 'Python standard-library integers, Fraction, gcd, isqrt, comb, and factorial; no floating-point arithmetic.',
            'inputs': 'Every target is constructed from fixed supplied primes through 97. Categories share the same 276 pairs.',
            'counting': 'Per-category counts are identity/perturbation cases, not additional distinct inputs or measured success rates.',
            'coarse_area': 'Five exact perturbations per pair use alpha*isqrt(N)/2 for alpha=-1,-1/2,0,1/2,1. They check the known q against the interval and never enumerate or search it.',
            'full_square_root_bound': 'The written theorem also allows sqrt(N)/2; these floor-based rational fixtures do not test all real endpoints or establish the general theorem.',
            'moments': 'Triangle moments compare a finite binomial expansion of the integral with its factorial formula for fixed r,s in {0,1,2,3}.',
            'general_proofs': 'General guarantees, Rosser-Schoenfeld bounds, Maynard bounded-gap consequences, and fixed-bank infinitude are written arguments, not established by these finite checks.',
            'limitations': 'No arbitrary-input solver, selected-measurement evaluator, candidate-interval enumeration, numerical precision benchmark, timing, cryptographic-size run, or new formal proof.',
        },
        'selected_examples': selected_examples,
        'N91_moment_examples': moment_examples,
        'normalized_prime_gap_checks': {
            'count': len(prime_gaps), 'minimum_observed_gap': '13/15',
            'sharp_supplied_pair': [3, 5], 'cases': prime_gaps,
        },
        'candidate_row_controls': {
            'count': len(candidate_examples), 'cases': candidate_examples,
        },
        'smaller_candidate_controls': {
            'count': len(smaller_examples), 'cases': smaller_examples,
        },
        'N91_derivative_jump': jump_example,
        'polynomial_weight_mod3_table': polynomial_mod3,
        'same_bit_fixed_bank_example': balanced_example,
        'all_checks_passed': True,
    }
    output = Path(__file__).resolve().with_name('verification.json')
    output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print('All exact fixed-fixture continuation checks passed.')
    print(json.dumps({'shared_supplied_pairs': len(PAIRS), 'counts': counts,
                      'candidate_row_controls': len(candidate_examples),
                      'smaller_candidate_controls': len(smaller_examples),
                      'normalized_prime_gap_controls': len(prime_gaps)}, indent=2))


if __name__ == '__main__':
    main()
