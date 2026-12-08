"""Exact rational audit of two fixed projection certificates for N=5353.

This checks whole-block energy bounds. It accepts no targets, searches for no
factors, and evaluates no sine, exponential, or floating interval function.
The known factors appear only in a final consistency check.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import platform
import resource
import sys
import time

N = 5353
B = 20 * N * (N.bit_length() + 2)
FIXED_BLOCKS = ((60, 3, 2, 3), (53, 1, 1, 2))


def encode(x):
    x = F(x)
    return {"numerator": str(x.numerator), "denominator": str(x.denominator)}


def projection_certificate(u, h, a, c):
    if (u, h, a, c) not in FIXED_BLOCKS:
        raise ValueError("Only the two fixed mathematical fixtures are available.")
    if not (u > h > 0 and a > 0):
        raise ArithmeticError("Invalid fixed block")
    center = F(a * N, u) + c * u
    slope = F(c) - F(a * N, u * u)
    remainder = F(a * N * h * h, u * u * (u - h))
    lower = center - abs(slope) * h
    upper = center + abs(slope) * h + remainder
    floor_lower = lower.numerator // lower.denominator
    if upper < floor_lower + 1 and lower > floor_lower:
        gap = min(lower - floor_lower, floor_lower + 1 - upper)
    else:
        gap = F(0)
    energy = 4 * gap * gap / (a * a + c * c)
    return {
        "u": u, "h": h, "weight_a": a, "weight_c": c,
        "x_block": [u - h, u + h],
        "integer_centers_in_block": 2 * h + 1,
        "center": encode(center), "slope": encode(slope),
        "curvature_remainder": encode(remainder),
        "projection_lower": encode(lower), "projection_upper": encode(upper),
        "integer_gap": encode(gap), "energy_lower_bound": encode(energy),
    }, lower, upper, gap, energy


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This exact toy audit accepts no target arguments.")
    started = time.perf_counter()
    rows = []
    online_start = time.perf_counter()
    for item in FIXED_BLOCKS:
        rows.append(projection_certificate(*item))
    online_seconds = time.perf_counter() - online_start
    verify_start = time.perf_counter()
    excluded, lo, hi, gap, energy = rows[0]
    if not (lo == F(71671, 200) and hi == F(2046193, 5700)):
        raise ArithmeticError("Projection enclosure mismatch")
    if not (gap == F(107, 5700) and energy == F(11449, 105592500)):
        raise ArithmeticError("Energy certificate mismatch")
    if not (2 * 57**2 >= N and 63**2 <= N):
        raise ArithmeticError("Block is not within the spatial balanced domain")
    if not (energy > F(1, 10000) and B * energy > 174):
        raise ArithmeticError("Insufficient certified energy gap")
    # On the block, w <= sqrt(5). Its arclength is < 6*sqrt(5) < 16.
    # Since B*E > 174 and e > 2, Z_block < 16*2^-174 = 2^-170.
    if not (6 * 6 * 5 < 16 * 16):
        raise ArithmeticError("Arclength majorant failed")
    excluded["Z_block_bound"] = "strictly less than 2^-170"
    excluded["normalized_numerator_bound"] = "A_block/sqrt(N) strictly less than 3*2^-170"
    retained, rlo, rhi, rgap, _ = rows[1]
    if not (rlo < 207 < rhi and rgap == 0):
        raise ArithmeticError("The factor-containing block was incorrectly excluded")
    # Known-factor verification, separate from construction of both certificates.
    known_q, known_p = 53, 101
    if not (known_q * known_p == N and known_q < known_p < 2 * known_q):
        raise ArithmeticError("Fixed verification witness failed")
    if not (52 <= known_q <= 54 and 2 * known_q + known_p == 207):
        raise ArithmeticError("Fixed point not in the retained block")
    verify_seconds = time.perf_counter() - verify_start
    result = {
        "status": "PASS", "author": "Dom the Developer",
        "scope": "Two fixed whole-block certificates for known 13-bit N; no factor search.",
        "N": N, "B": B, "input_bit_length": N.bit_length(),
        "arithmetic": "Exact Python integer/Fraction arithmetic; no numerical transcendental backend.",
        "python_version": platform.python_version(),
        "mathematical_inputs": [
            "sin^2(pi*t) >= 4*dist(t,Z)^2",
            "Cauchy-Schwarz for the integer-linear projection",
            "Exact reciprocal Taylor identity with positive remainder",
            "e > 2 and w <= sqrt(5) on the balanced spatial interval",
        ],
        "blocks": [row[0] for row in rows],
        "post_verification_witness": [known_q, known_p],
        "costs": {
            "T_build": "No compilation; interpreted Python",
            "T_setup": "Fixed integer fixture constants; no index or target discovery",
            "T_online_seconds": online_seconds,
            "T_verify_seconds": verify_seconds,
            "S_index_bytes": 0,
            "S_peak_process_RSS_KiB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "whole_block_certificates": 2,
            "sine_or_exponential_evaluations": 0,
            "elapsed_seconds": time.perf_counter() - started,
        },
        "limitations": [
            "This is an exact check of fixed certificates, not a formally verified proof assistant run.",
            "No uniform success rate for the projection gap test is established.",
            "No large-modulus or challenge computation is performed.",
        ],
    }
    path = Path(__file__).with_name("block_fixture_results.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print("PASS: exact whole-block exclusion for x in [57,63]; Z_block < 2^-170.")
    print("PASS: block [52,54] containing the known integer point remains unexcluded.")
    print("No numerical sine/exponential evaluations; no factor search.")


if __name__ == "__main__":
    main()
