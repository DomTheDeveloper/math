#!/usr/bin/env python3
"""Bounded exact verification for Selecting the Sawtooth.

Byline: Dom the Developer.
Fixed prime fixtures end at 97; 101 is only a next-prime sentinel.
Every target is constructed from supplied factors. No arbitrary-N solver or
inputs are provided. Uses exact arithmetic and reports no timings.
Run: python verify_triangles.py
Output: verification.json beside this script.
"""

from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys

BYLINE = "Dom the Developer"
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
          43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
SENTINEL = 101
CHAIN = PRIMES + (SENTINEL,)
INDEX = {p: i for i, p in enumerate(PRIMES, 1)}
PAIRS = tuple((p, q) for p in PRIMES for q in PRIMES[:INDEX[p]-1])


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def exact(x):
    x = F(x)
    return x.numerator if x.denominator == 1 else str(x)


def row(m):
    check(m in PRIMES[1:], "nonempty fixed fixture row required")
    r = INDEX[m]
    B = (r-1)*(r-2)//2
    C = B+r-1
    return {"m": m, "r": r, "B": B, "C": C,
            "previous": PRIMES[r-2], "following": CHAIN[r],
            "L": (B+1, 2*m), "T": (C, m*PRIMES[r-2]),
            "R": (C+1, 2*CHAIN[r])}


def vertex(p, q):
    check((p, q) in PAIRS, "target must have supplied fixture factors")
    return row(p)["B"]+INDEX[q], p*q


def samples(m):
    B = row(m)["B"]
    return tuple((B+j, m*t) for j, t in enumerate(PRIMES[:INDEX[m]-1], 1))


def crossing(N, m):
    points = samples(m)
    check(points[0][1] <= N <= points[-1][1], "height outside row")
    for x, y in points:
        if y == N:
            return F(x)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if y0 < N < y1:
            return F(x0)+F(N-y0, y1-y0)*(x1-x0)
    raise AssertionError("missing crossing")


def dist2(A, B):
    return (F(A[0])-B[0])**2+(F(A[1])-B[1])**2


def floor_root(z):
    z = F(z)
    check(z >= 0, "nonnegative square-root input required")
    k = isqrt(z.numerator//z.denominator)
    check(k*k <= z < (k+1)**2, "exact square-root enclosure")
    return k


def round_root(z):
    z = F(z)
    k = floor_root(z)
    comparison = 4*z-(2*k+1)**2
    check(comparison != 0, "fixtures must avoid rounding ties")
    return k+1 if comparison > 0 else k


def contrast(A, B, x, N):
    measured = dist2((x, N), A)-dist2((x, N), B)
    vertical = (N-A[1])**2-(N-B[1])**2
    result = measured-vertical
    check(result == (B[0]-A[0])*(2*F(x)-A[0]-B[0]),
          "horizontal contrast expansion")
    return result


def direction(k):
    return "earlier" if k < 0 else "later" if k > 0 else "midline"


def same_row_checks():
    count = q2_count = adjacent_count = 0
    sharp_equalities = []
    for p, q in PAIRS:
        N = p*q
        for j, t in enumerate(PRIMES[:INDEX[p]-1], 1):
            if t == q:
                continue
            a, b = abs(j-INDEX[q]), p*abs(t-q)
            H2 = a*a+b*b
            check(a > 0 and b >= 5, "nonzero same-row chord")
            # Exactly H-b < 1/8 after squaring positive sides.
            check(64*a*a < 16*b+1, "same-row 1/8 excess bound")
            check(isqrt(H2) == b, "same-row floor recovery")
            check(round_root(H2) == b, "same-row nearest-integer recovery")
            check(gcd(N, isqrt(H2)) == p, "same-row gcd recovery")
            # For integer a>=1 and b>=5 this is equivalent to
            # H-b <= sqrt(26)-5: a*a+10*b-51 is nonnegative,
            # so both squarings preserve the inequality.
            sharp_left = (a*a+10*b-51)**2
            sharp_right = 104*(b-5)**2
            check(sharp_left <= sharp_right, "sharp same-row excess bound")
            if sharp_left == sharp_right:
                check(p == 5 and {q, t} == {2, 3}, "sharp equality case")
                sharp_equalities.append({"p": p, "q": q, "anchor_prime": t})
            if a == 1:
                check(H2 == b*b+1, "adjacent one-unit identity")
                adjacent_count += 1
            q2_count += int(q == 2)
            count += 1
    return {"target_pairs": len(PAIRS), "nonzero_chords_checked": count,
            "chords_with_q_equal_to_2": q2_count,
            "adjacent_chords_checked": adjacent_count,
            "gap_check": "64*a^2 < 16*b+1",
            "sharp_gap_check": "(a^2+10*b-51)^2 <= 104*(b-5)^2, integer a>=1,b>=5",
            "sharp_equality_cases": sharp_equalities,
            "gcd_check": "gcd(N,isqrt(a^2+b^2)) == supplied p",
            "all_checks_passed": True}


def crossing_checks():
    correct = false = target_count = anchor_count = accidental = 0
    first_false = None
    gcd_counts = {"1": 0, "p": 0, "q": 0, "N": 0}
    for p, q in PAIRS:
        if q == 2:
            continue
        target_count += 1
        N = p*q
        for m in PRIMES[1:]:
            data = row(m)
            if not data["L"][1] <= N <= data["T"][1]:
                continue
            W = crossing(N, m)
            a, b = W-data["L"][0], N-2*m
            H2 = a*a+b*b
            check((H2.denominator == 1) == (W.denominator == 1) == (N % m == 0),
                  "squared-length/address/divisibility membership equivalence")
            check(a > 0 and b > 0, "odd-target left triangle")
            check(64*a*a < 16*b+1, "interpolated left excess bound")
            check(floor_root(H2) == N-2*m, "interpolated left floor")
            check(round_root(H2) == b, "interpolated left rounding")
            if m == p:
                check(W == vertex(p, q)[0] and gcd(N, b) == p,
                      "selected left-cavity row")
                correct += 1
            else:
                check(gcd(N, b) == 1, "false left-cavity row")
                false += 1
                if first_false is None:
                    first_false = {"N": N, "supplied_p": p, "supplied_q": q,
                                   "candidate_m": m, "crossing_x": exact(W),
                                   "horizontal_leg": exact(a), "vertical_leg": b,
                                   "hypotenuse_squared": exact(H2), "gcd": 1}
            # Convex-extension check for EVERY sample anchor on this row.
            for t in PRIMES[:INDEX[m]-1]:
                A = (data["B"]+INDEX[t], m*t)
                aa, bb = abs(W-A[0]), abs(N-A[1])
                HH2 = aa*aa+bb*bb
                check(64*aa*aa < 16*bb+1, "any-anchor interpolated gap")
                check(floor_root(HH2) == bb and round_root(HH2) == bb,
                      "any-anchor interpolated integer recovery")
                result = gcd(N, floor_root(HH2))
                check(result == gcd(N, m*t), "any-anchor gcd identity")
                category = {1: "1", p: "p", q: "q", N: "N"}[result]
                gcd_counts[category] += 1
                accidental += int(m != p and result in (p, q))
                anchor_count += 1
    return {"odd_target_pairs": target_count,
            "candidate_rule": "fixed m<=97 with 2*m<=N<=m*previous_prime(m)",
            "correct_rows_checked": correct, "false_rows_checked": false,
            "total_crossings_checked": correct+false,
            "integrality_membership_checks": correct+false,
            "integrality_check": "H_L(W)^2 integral iff W.x integral iff m divides N",
            "first_false_left_row": first_false,
            "all_sample_anchor_diagonals_checked": anchor_count,
            "anchor_gcd_results": gcd_counts,
            "nontrivial_gcds_on_wrong_rows": accidental,
            "all_checks_passed": True}


def right_counterexample():
    p, q, N = 7, 3, 21
    V, R = vertex(p, q), row(p)["R"]
    a, b = abs(R[0]-V[0]), abs(R[1]-V[1])
    H2 = dist2(V, R)
    check(V == (5, 21) and R == (7, 22), "N21 coordinates")
    check((a, b, H2) == (2, 1, 5), "N21 right triangle")
    check(not 64*a*a < 16*b+1, "R must violate same-row gap bound")
    check(round_root(H2) == 2 and round_root(H2) != b, "R rounding failure")
    check(gcd(N, b) == 1, "R vertical-leg gcd")
    return {"N": N, "supplied_p": p, "supplied_q": q,
            "V": list(V), "R": list(R), "horizontal_leg": a, "vertical_leg": b,
            "hypotenuse_squared": exact(H2), "rounded_hypotenuse": 2,
            "vertical_leg_gcd": 1, "violates_same_row_gap": True,
            "all_checks_passed": True}


def anchor_checks():
    selected = wrong = 0
    examples = []
    candidates = tuple(m for m in PRIMES if m > 7)
    for p, q in PAIRS:
        V = vertex(p, q)
        for m in candidates:
            data = row(m)
            K = {t: dist2(V, (data["B"]+INDEX[t], m*t)) for t in (3, 5, 7)}
            C = K[3]-2*K[5]+K[7]
            check(C == 2+8*m*m, "three-anchor candidate-row identity")
            check(C.denominator == 1, "integer three-anchor invariant")
            if m == p:
                selected += 1
            else:
                wrong += 1
            if (p, q) == (13, 7) and m in (13, 17):
                examples.append({"N": p*q, "true_x": V[0], "candidate_m": m,
                                 "candidate_is_selected": m == p,
                                 "K3": exact(K[3]), "K5": exact(K[5]),
                                 "K7": exact(K[7]), "combination": exact(C),
                                 "decoded_candidate_m": isqrt((int(C)-2)//8)})
    return {"target_pairs": len(PAIRS), "candidate_anchor_rows": list(candidates),
            "selected_anchor_rows_checked": selected, "wrong_anchor_rows_checked": wrong,
            "total_combinations_checked": selected+wrong,
            "identity": "K3-2*K5+K7 == 2+8*m^2, including wrong candidate rows",
            "examples": examples, "all_checks_passed": True}


def literal_domain(N):
    """Restricted to the two declared literal-middle counterexamples."""
    check(N in (51, 143), "only the two fixed trace fixtures are accepted")
    domain = [m for m in PRIMES if m*m > N and 3*m <= N]
    # In these two fixtures the extra ascending-row crossing filter removes none.
    check(all(2*m <= N <= row(m)["T"][1] for m in domain),
          "every literal-domain row must cross in these two fixtures")
    return domain


def literal_middle_51():
    p, q, N = 17, 3, 51
    domain = literal_domain(N)
    check(domain == [11, 13, 17], "N51 domain")
    i = (len(domain)-1)//2
    m = domain[i]
    check(m == 13, "N51 middle candidate")
    data, V = row(m), vertex(p, q)
    W = crossing(N, m)
    H2 = dist2((W, N), data["L"])
    true_K = contrast(data["T"], data["R"], V[0], N)
    substituted_K = contrast(data["T"], data["R"], W, N)
    check(W == F(162, 13) and V[0] == 17, "N51 crossing and target")
    check(H2 == F(105986, 169), "N51 squared hypotenuse")
    check(true_K == 3 and substituted_K == F(-79, 13), "N51 K_TR values")
    check(direction(true_K) == "later" and direction(substituted_K) == "earlier",
          "N51 opposite directions")
    retained = domain[:i]
    check(p not in retained, "N51 supplied row must be discarded")
    return {"N": N, "supplied_p": p, "supplied_q": q, "domain": domain,
            "middle_candidate": m, "interpolated_x": exact(W), "true_x": V[0],
            "left_hypotenuse_squared": exact(H2), "floor_left_hypotenuse": floor_root(H2),
            "K_TR_true": exact(true_K), "K_TR_at_interpolated_crossing": exact(substituted_K),
            "correct_direction": direction(true_K),
            "substituted_direction": direction(substituted_K),
            "wrongly_retained_domain": retained, "supplied_row_discarded": True,
            "all_checks_passed": True}


def balanced_trace_143():
    p, q, N = 13, 11, 143
    domain = literal_domain(N)
    expected = [13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    check(domain == expected, "N143 domain")
    true_x = vertex(p, q)[0]
    check(true_x == 15, "N143 true coordinate")
    trace = []

    # Prescribed step 1: lower median 29 gives the correct earlier direction.
    i = (len(domain)-1)//2
    m = domain[i]
    check(m == 29, "N143 first lower median")
    data = row(m)
    W = crossing(N, m)
    true_K = contrast(data["L"], data["T"], true_x, N)
    substituted_K = contrast(data["L"], data["T"], W, N)
    check(W == F(1130, 29), "N143 first interpolated coordinate")
    check(true_K == -416 and substituted_K == F(-944, 29), "N143 first K_LT")
    check(direction(true_K) == direction(substituted_K) == "earlier",
          "N143 first branch agrees")
    retained = domain[:i]
    check(retained == [13, 17, 19, 23], "N143 first retained domain")
    trace.append({"step": 1, "domain": domain, "lower_median": m,
                  "interpolated_x": exact(W), "true_x": true_x,
                  "K_LT_true": exact(true_K),
                  "K_LT_at_interpolated_crossing": exact(substituted_K),
                  "correct_direction": "earlier", "substituted_direction": "earlier",
                  "retained_domain": retained, "supplied_row_retained": True})

    # Prescribed step 2: lower median 17 incorrectly directs the search later.
    domain = retained
    i = (len(domain)-1)//2
    m = domain[i]
    check(m == 17, "N143 second lower median")
    data = row(m)
    W = crossing(N, m)
    true_K = contrast(data["L"], data["T"], true_x, N)
    substituted_K = contrast(data["L"], data["T"], W, N)
    check(W == F(329, 17), "N143 second interpolated coordinate")
    check(true_K == -35 and substituted_K == F(145, 17), "N143 second K_LT")
    check(direction(true_K) == "earlier" and direction(substituted_K) == "later",
          "N143 second branch must be wrong")
    retained = domain[i+1:]
    check(retained == [19, 23] and p not in retained, "N143 supplied row discarded")
    trace.append({"step": 2, "domain": domain, "lower_median": m,
                  "interpolated_x": exact(W), "true_x": true_x,
                  "K_LT_true": exact(true_K),
                  "K_LT_at_interpolated_crossing": exact(substituted_K),
                  "correct_direction": "earlier", "substituted_direction": "later",
                  "retained_domain": retained, "supplied_row_retained": False})
    return {"N": N, "supplied_p": p, "supplied_q": q,
            "initial_domain": expected, "median_rule": "lower median",
            "trace": trace, "supplied_row_discarded_at_step": 2,
            "all_checks_passed": True}


def main():
    check(len(sys.argv) == 1, "This fixed-fixture verifier accepts no arguments.")
    report = {
        "title": "Exact toy verification of sawtooth triangle results",
        "byline": BYLINE,
        "purpose": "Finite proof-transcription checks and exact counterexamples; no benchmark claims.",
        "arithmetic": "Standard-library integers, Fraction, isqrt and gcd; no floating-point calculations.",
        "prime_fixtures": list(PRIMES),
        "next_prime_sentinel": SENTINEL,
        "largest_supplied_target": max(p*q for p, q in PAIRS),
        "same_row_chords": same_row_checks(),
        "interpolated_candidate_rows": crossing_checks(),
        "right_cavity_counterexample": right_counterexample(),
        "three_anchor_invariant": anchor_checks(),
        "literal_middle_N51": literal_middle_51(),
        "balanced_trace_N143": balanced_trace_143(),
        "all_checks_passed": True,
    }
    output = Path(__file__).resolve().with_name("verification.json")
    output.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("All bounded exact checks passed; wrote verification.json beside the script.")
    print(json.dumps({
        "same_row_chords": report["same_row_chords"]["nonzero_chords_checked"],
        "correct_crossing_rows": report["interpolated_candidate_rows"]["correct_rows_checked"],
        "false_crossing_rows": report["interpolated_candidate_rows"]["false_rows_checked"],
        "all_crossing_anchor_diagonals": report["interpolated_candidate_rows"]["all_sample_anchor_diagonals_checked"],
        "three_anchor_combinations": report["three_anchor_invariant"]["total_combinations_checked"],
    }, indent=2))


if __name__ == "__main__":
    main()
