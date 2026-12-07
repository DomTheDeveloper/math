#!/usr/bin/env python3
"""Bounded exact geometry verification for Selecting the Sawtooth.

By Dom the Developer. Every N is constructed from fixed supplied odd primes
through 97. 101 is only a next-prime sentinel. No arbitrary-N solver, command
arguments, timings, floating-point calculations, or angle-oracle code.
The separate verify_angles.py checks the rational trigonometric reductions.
"""

from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
CHAIN = PRIMES + (101,)
INDEX = {p: j for j, p in enumerate(PRIMES, 1)}
PAIRS = tuple((p, q) for p in PRIMES[2:]
              for q in PRIMES[1:INDEX[p]-1])


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(value):
    value = F(value)
    return value.numerator if value.denominator == 1 else str(value)


def area(points):
    return abs(sum(F(x)*v-F(y)*u for (x, y), (u, v)
                   in zip(points, points[1:]+points[:1])))/2


def distance_squared(A, B):
    return (F(A[0])-B[0])**2+(F(A[1])-B[1])**2


def row(p):
    check(p in PRIMES[2:], 'row must be a fixed fixture prime at least 5')
    r = INDEX[p]
    offset = (r-1)*(r-2)//2
    samples = [(offset+j, p*t)
               for j, t in enumerate(PRIMES[:r-1], 1)]
    return {'p': p, 'rank': r, 'offset': offset,
            'previous': PRIMES[r-2], 'following': CHAIN[r],
            'samples': samples, 'L': samples[0], 'T': samples[-1],
            'R': (samples[-1][0]+1, 2*CHAIN[r])}


def check_selected(p, q):
    check((p, q) in PAIRS, 'only supplied fixture pairs are accepted')
    N = p*q
    data = row(p)
    b, h = INDEX[q]-1, N-2*p
    H2 = b*b+h*h
    V = data['samples'][INDEX[q]-1]
    check(V[1] == N and V[0]-data['L'][0] == b, 'selected coordinate identity')
    check(V[1]-data['L'][1] == h == p*(q-2), 'selected height identity')
    check(1 <= b <= (q-1)//2 < q < p, 'selected base bound')
    check(gcd(N, b) == 1 and gcd(N, h) == p, 'base/height gcd identities')
    check(gcd(N, b*h) == p, 'selected doubled-area gcd identity')
    check((N-h)//2 == p and N-h == 2*p, 'height inversion')

    O, B, T = (0, 0), (b, 0), (0, h)
    tri = [O, B, T]
    rectangle = [O, B, (b, h), T]
    super_tri = [(-b, 0), (b, 0), T]
    square = [O, B, (b, b), (0, b)]
    check(distance_squared(B, T) == H2, 'Pythagorean length')
    check(area(tri) == F(b*h, 2), 'right-triangle area')
    check(area(rectangle) == b*h == 2*area(tri), 'rectangle area')
    check(area(super_tri) == b*h, 'super-triangle area')
    check(area(square) == b*b, 'square area')

    midpoint = (F(b, 2), F(h, 2))
    def half_turn(point):
        return (2*midpoint[0]-point[0], 2*midpoint[1]-point[1])
    reflected = [half_turn(point) for point in tri]
    check(set(reflected) == {(b, h), (0, h), (b, 0)}, 'midpoint half-turn vertices')
    check(all(half_turn(half_turn(point)) == point for point in tri), 'half-turn involution')
    line_reflected = [(-x, y) for x, y in tri]
    check(set(line_reflected) == {O, (-b, 0), T}, 'altitude-line reflection vertices')
    check(area(reflected) == area(line_reflected) == area(tri), 'reflection preserves area')

    check((2*b)//2 == b and (4*b)//4 == b, 'scaled-base inversion')
    check(isqrt(b*b) == b, 'square-area base inversion')
    check(isqrt(4*b*b)//2 == b, 'side-2b square inversion')
    check(gcd(N, 2*b) == gcd(N, 4*b) == gcd(N, b*b) == 1,
          'scaled bases and square area remain coprime')

    # These integer enclosures certify floors without evaluating an irrational.
    check(h*h < H2 < (h+1)**2, 'selected hypotenuse enclosure')
    check(64*b*b < 16*h+1, 'strict one-eighth hypotenuse excess')
    floor_H = isqrt(H2)
    floor_2H = isqrt(4*H2)
    check(floor_H == h and floor_2H == 2*h, 'hypotenuse floor identities')
    P_rect = 2*(b+h)
    floor_P_tri = b+h+floor_H
    floor_P_super = 2*b+floor_2H
    floor_half_P_super = b+floor_H
    check(floor_P_tri == b+2*h, 'triangle perimeter floor')
    check(floor_P_super == P_rect, 'super perimeter floor equals rectangle perimeter')
    check(floor_P_tri-floor_half_P_super == h, 'height from perimeter floors')

    # Formal pairs represent c0+c1*H. No floating-point perimeter is used.
    P_tri_symbolic = (F(b+h), F(1))
    P_super_symbolic = (F(2*b), F(2))
    difference = tuple(a-z/2 for a, z in zip(P_tri_symbolic, P_super_symbolic))
    check(difference == (F(h), F(0)), 'P_triangle-P_super/2 = h symbolically')
    return {'N': N, 'supplied_p': p, 'supplied_q': q, 'b': b, 'h': h,
            'H_squared': H2, 'right_triangle_area': exact(area(tri)),
            'rectangle_super_area': b*h, 'rectangle_perimeter': P_rect,
            'super_base': 2*b, 'square_perimeter': 4*b, 'square_area': b*b,
            'floor_H': floor_H, 'floor_triangle_perimeter': floor_P_tri,
            'floor_super_perimeter': floor_P_super,
            'height_from_symbolic_perimeter_difference': h,
            'all_checks_passed': True}


def check_whole_row(p):
    data = row(p)
    L, T, R = data['L'], data['T'], data['R']
    pts = data['samples']
    w = INDEX[p]-2
    g = p*(data['previous']-2)
    d = 2*(data['following']-p)
    check(T[0]-L[0] == w and T[1]-L[1] == g, 'whole-row span and rise')
    check(R[0]-L[0] == w+1 and R[1]-L[1] == d, 'reset endpoint displacement')
    A_chord = area([L, T, (T[0], L[1])])
    A_actual = sum(F((y0-L[1])+(y1-L[1]), 2)*(x1-x0)
                   for (x0, y0), (x1, y1) in zip(pts, pts[1:]))
    smaller = PRIMES[:INDEX[p]-1]
    J = (smaller[-1]-2)+2*sum(t-2 for t in smaller[1:-1])
    check(A_chord == F(w*g, 2), 'whole endpoint right-triangle area')
    check(A_actual == F(p*J, 2), 'whole actual trapezoidal area formula')
    check(A_actual == area(pts+[(T[0], L[1])]), 'ascending area by shoelace')
    A_LTR = area([L, T, R])
    A_polygon = area(pts+[R])
    D_LTR = (w+1)*g-w*d
    D_polygon = 2*A_actual+g-w*d
    check(D_LTR > 0 and D_polygon > 0, 'positive fixture orientations')
    check(2*A_LTR == D_LTR, 'peak/reset triangle determinant')
    check(2*A_polygon == D_polygon, 'closed actual polygon determinant')
    check(A_LTR-A_polygon == A_chord-A_actual, 'same chord-replacement area difference')
    check(D_LTR % p == D_polygon % p == (-2*w*data['following']) % p,
          'whole reset area residue modulo row prime')
    check(D_LTR % p != 0 and D_polygon % p != 0,
          'reset areas do not inherit selected-row area factor p')
    check(distance_squared(L, T) == w*w+g*g, 'whole ascending chord square')
    check(distance_squared(T, R) == 1+(g-d)**2, 'reset chord square')
    check(distance_squared(L, R) == (w+1)**2+d*d, 'closing chord square')
    return {'p': p, 'w': w, 'g': g, 'reset_rise': d,
            'samples': [list(pt) for pt in pts], 'R': list(R),
            'endpoint_right_triangle_area': exact(A_chord),
            'rectangle_area': w*g, 'actual_ascending_area': exact(A_actual),
            'ascending_coefficient_J': J, 'triangle_LTR_area': exact(A_LTR),
            'actual_closed_polygon_area': exact(A_polygon),
            'twice_LTR_area': exact(D_LTR), 'twice_closed_polygon_area': exact(D_polygon),
            'endpoint_chord_squared': w*w+g*g,
            'reset_chord_squared': 1+(g-d)**2,
            'closing_chord_squared': (w+1)**2+d*d,
            'all_checks_passed': True}


def false_crossing_control():
    N, p, q, m = 51, 17, 3, 13
    check((p, q) in PAIRS, 'N51 supplied fixture')
    x, candidate_L = F(162, 13), row(m)['L']
    a, hh = x-candidate_L[0], N-candidate_L[1]
    check(a == F(19, 13) and hh == 25, 'N51 false-crossing legs')
    A2, tangent = a*hh, F(hh)/a
    check(A2 == F(475, 13) and tangent == F(325, 19), 'N51 false area and tangent')
    check(gcd(N, A2.numerator) == gcd(N, tangent.numerator) == 1,
          'false-crossing rational numerators do not recover the factor')
    selected_b, selected_h = INDEX[q]-1, N-2*p
    selected_A2, selected_tangent = selected_b*selected_h, F(selected_h, selected_b)
    check(selected_A2 == selected_tangent == 17, 'N51 selected measurements')
    check(gcd(N, selected_A2) == gcd(N, selected_tangent.numerator) == 17,
          'N51 selected measurements recover supplied factor')
    return {'N': N, 'supplied_p': p, 'supplied_q': q, 'candidate_m': m,
            'candidate_crossing_x': exact(x), 'candidate_base': exact(a),
            'candidate_height': hh, 'candidate_right_triangle_area': exact(A2/2),
            'candidate_rectangle_super_area': exact(A2), 'candidate_tangent': exact(tangent),
            'candidate_area_numerator_gcd': 1, 'candidate_tangent_numerator_gcd': 1,
            'selected_base': selected_b, 'selected_height': selected_h,
            'selected_right_triangle_area': exact(F(selected_A2, 2)),
            'selected_rectangle_super_area': selected_A2,
            'selected_tangent': exact(selected_tangent), 'selected_decoder_gcd': 17,
            'all_checks_passed': True}


def main():
    check(len(sys.argv) == 1, 'This fixed-fixture verifier accepts no arguments.')
    selected = [check_selected(p, q) for p, q in PAIRS]
    rows = {p: check_whole_row(p) for p in sorted({p for p, q in PAIRS})}
    ascent_gcds = {'p': 0, 'N': 0}
    endpoint_gcds = {'p': 0, 'N': 0}
    for p, q in PAIRS:
        N, data = p*q, rows[p]
        A_actual = F(data['actual_ascending_area'])
        actual_gcd = gcd(N, int(2*A_actual))
        endpoint_gcd = gcd(N, data['rectangle_area'])
        check(actual_gcd == p*gcd(q, data['ascending_coefficient_J']),
              'whole ascending area gcd formula')
        check(endpoint_gcd == p*gcd(q, data['w']*(row(p)['previous']-2)),
              'whole endpoint-triangle doubled-area gcd formula')
        check(actual_gcd in (p, N) and endpoint_gcd in (p, N), 'whole ascending gcd outcomes')
        ascent_gcds['p' if actual_gcd == p else 'N'] += 1
        endpoint_gcds['p' if endpoint_gcd == p else 'N'] += 1
    data13 = rows[13]
    check(gcd(39, int(2*F(data13['actual_ascending_area']))) == 39,
          'N39 whole ascending doubled area can give the full N')
    check(data13['twice_LTR_area'] == 553 and gcd(39, 553) == 1,
          'N39 whole peak/reset triangle can give gcd1')
    check(gcd(91, 553) == 7 and gcd(91, data13['twice_closed_polygon_area']) == 1,
          'N91 whole closed shapes differ in their gcds')
    report = {
        'title': 'Exact bounded checks of triangle measures and reflected shapes',
        'byline': 'Dom the Developer', 'manuscript_date': 'December 6, 2026',
        'prime_fixtures': list(PRIMES), 'next_prime_sentinel': 101,
        'supplied_odd_target_pairs': len(PAIRS), 'largest_supplied_target': max(p*q for p, q in PAIRS),
        'evidence_scope': {
            'exact_arithmetic': 'Integers, Fraction, gcd, isqrt, shoelace/trapezoidal areas, and symbolic c0+c1*H coefficients.',
            'numerical_illustrations': 'None in this verifier. Decimal angle and hypotenuse labels belong to illustrative_measures.json.',
            'general_claims': 'Written proofs are separate; finite checks do not prove asymptotic runtime.',
            'counting_note': 'The geometry categories share the same 276 supplied targets. Do not sum them as unique inputs. Each of 23 whole rows is checked once.',
            'angle_companion': 'verify_angles.py and angle_verification.json separately check rational angle reductions; this script includes only the named N51 tangent control.',
            'limitations': 'No arbitrary-N solver, large-input run, angle oracle implementation, or timing benchmark.'},
        'selected_geometry': {'base_height_cases': len(selected), 'gcd_identity_cases': len(selected),
                              'area_and_reflection_cases': len(selected),
                              'base_scaling_and_square_cases': len(selected),
                              'exact_perimeter_relation_cases': len(selected),
                              'all_checks_passed': True},
        'whole_tooth': {'distinct_rows_checked': len(rows), 'target_gcd_cases': len(PAIRS),
                       'actual_ascending_gcd_outcomes': ascent_gcds,
                       'endpoint_triangle_doubled_area_gcd_outcomes': endpoint_gcds,
                       'all_checks_passed': True},
        'N91_selected_example': next(x for x in selected if x['N'] == 91),
        'N91_whole_tooth_example': data13,
        'N51_false_crossing_control': false_crossing_control(),
        'N39_whole_tooth_counterexample': {'N': 39, 'supplied_p': 13, 'supplied_q': 3,
            'twice_actual_ascending_area': 351, 'ascending_area_gcd': 39,
            'twice_endpoint_right_triangle_area': 468, 'endpoint_triangle_area_gcd': 39,
            'twice_triangle_LTR_area': 553, 'triangle_LTR_area_gcd': 1,
            'all_checks_passed': True},
        'all_checks_passed': True,
    }
    output = Path(__file__).resolve().with_name('geometry_verification.json')
    output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print('All bounded exact geometry checks passed; wrote geometry_verification.json.')
    print(json.dumps({'supplied_odd_pairs': len(PAIRS), 'distinct_whole_rows': len(rows),
                      'actual_ascending_gcd_outcomes': ascent_gcds,
                      'endpoint_triangle_gcd_outcomes': endpoint_gcds}, indent=2))


if __name__ == '__main__':
    main()
