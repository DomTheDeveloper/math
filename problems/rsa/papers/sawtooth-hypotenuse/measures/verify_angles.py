#!/usr/bin/env python3
"""Exact checks of angle identities on fixed supplied prime pairs.

By Dom the Developer. Fixtures end at 97. No arbitrary-input recovery solver.
This file accepts no arguments and uses exact rational arithmetic only.
The analytic angle-precision theorem is a written proof, not a numerical test.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)

def main():
    if len(sys.argv) != 1:
        raise ValueError('This fixed-fixture identity verifier accepts no arguments.')
    pairs = cases = q3_cases = 0
    examples = []
    for i, p in enumerate(PRIMES):
        for j, q in enumerate(PRIMES[:i]):
            if q == 2:
                continue
            N, b, h = p*q, j, p*(q-2)
            K = b*b+h*h
            assert 1 <= b <= (q-1)//2 <= q-2 < q < p
            assert gcd(N, b) == 1 and gcd(N, h) == p
            assert Fraction(h, b) >= p and Fraction(h, b) < N
            assert N*b*b < h*h
            tangent = Fraction(h, b)
            complement = Fraction(b, h)
            sine_squared = Fraction(h*h, K)
            cosine_squared = Fraction(b*b, K)
            apex_sine = Fraction(2*b*h, K)
            apex_cosine = Fraction(h*h-b*b, K)
            apex_tangent = Fraction(2*b*h, h*h-b*b)
            decoders = (
                tangent.numerator,
                complement.denominator,
                sine_squared.numerator,
                cosine_squared.denominator-cosine_squared.numerator,
                apex_sine.numerator,
                apex_cosine.denominator+apex_cosine.numerator,
                apex_tangent.numerator,
            )
            assert all(gcd(N, value) == p for value in decoders)
            assert sine_squared+cosine_squared == 1
            assert apex_sine**2+apex_cosine**2 == 1
            assert apex_sine/apex_cosine == apex_tangent
            assert Fraction(K, 4)*apex_sine == Fraction(b*h, 2)
            assert Fraction(K, 2)*apex_sine == b*h
            assert gcd(N, b*h) == p
            cases += len(decoders)
            pairs += 1
            q3_cases += int(q == 3)
            if N in (15, 21, 51, 91, 143):
                examples.append({
                    'N': N, 'supplied_p': p, 'supplied_q': q,
                    'b': b, 'h': h, 'H_squared': K,
                    'tan_theta': str(tangent), 'tan_phi': str(complement),
                    'sin_squared_theta': str(sine_squared),
                    'cos_squared_theta': str(cosine_squared),
                    'sin_gamma': str(apex_sine), 'cos_gamma': str(apex_cosine),
                    'tan_gamma': str(apex_tangent),
                    'triangle_area': str(Fraction(b*h, 2)),
                    'rectangle_and_super_triangle_area': b*h,
                    'all_seven_fraction_gcd_decoders': p,
                })
    # Whole-tooth quantities have different hypotheses.
    assert Fraction(7*(5-2), 4-2) == Fraction(21, 2)
    assert gcd(21, Fraction(21, 2).numerator) == 21
    result = {
        'title': 'Exact angle and normalized-area checks on supplied toy pairs',
        'byline': 'Dom the Developer',
        'manuscript_date': 'December 6, 2026',
        'prime_fixtures': list(PRIMES),
        'odd_supplied_pairs': pairs,
        'largest_supplied_target': max(p*q for i,p in enumerate(PRIMES) for q in PRIMES[1:i]),
        'rational_factor_decoder_checks': cases,
        'included_q_equal_3_pairs': q3_cases,
        'identity_checks': ['sin²θ+cos²θ=1', 'sin²γ+cos²γ=1',
                            'tanγ=sinγ/cosγ', 'area formulas', 'gcd(N,bh)=p'],
        'whole_tooth_counterexample': {'N':21, 'width':2, 'rise':21,
                                     'slope':'21/2', 'numerator_gcd':21},
        'examples': sorted(examples, key=lambda e:e['N']),
        'scope': 'Exact fixed-fixture checks only; no timing, arbitrary-input solver, or numerical precision experiment.',
        'all_checks_passed': True,
    }
    target = Path(__file__).resolve().with_name('angle_verification.json')
    target.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'pairs':pairs, 'fraction_decoder_checks':cases,
                      'q3_pairs':q3_cases, 'all_checks_passed':True}))

if __name__ == '__main__':
    main()
