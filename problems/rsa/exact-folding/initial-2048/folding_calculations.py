"""Exact folding experiments and bounded toy sawtooth checks.

The 2048-bit example is constructed from two public, already-known primes.
Only fixed small examples run the divisor selector (sqrt(N) <= 20000).
This is an arithmetic demonstration, not an RSA factorization program.
Python standard library only. Run: python folding_calculations.py
"""

from bisect import bisect_right
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from statistics import median
from time import perf_counter_ns
import csv
import json
import platform

OUT = Path(__file__).resolve().parent

# Published prime from RFC 2409, section 6.2.
RFC2409_PRIME_HEX = """
FFFFFFFF FFFFFFFF C90FDAA2 2168C234 C4C6628B 80DC1CD1
29024E08 8A67CC74 020BBEA6 3B139B22 514A0879 8E3404DD
EF9519B3 CD3A431B 302B0A6D F25F1437 4FE1356D 6D51C245
E485B576 625E7EC6 F44C42E9 A637ED6B 0BFF5CB6 F406B7ED
EE386BFB 5A899FA5 AE9F2411 7C4B1FE6 49286651 ECE65381
FFFFFFFF FFFFFFFF
"""

# Published prime modulus from RFC 5114, section 2.1.
RFC5114_PRIME_HEX = """
B10B8F96 A080E01D DE92DE5E AE5D54EC 52C99FBC FB06A3C6
9A6A9DCA 52D23B61 6073E286 75A23D18 9838EF1E 2EE652C0
13ECB4AE A9061123 24975C3C D49B83BF ACCBDD7D 90C4BD70
98488E9C 219A7372 4EFFD6FA E5644738 FAA31A4F F55BCCC0
A151AF5F 0DC8B4BD 45BF37DF 365C1A65 E68CFDA7 6D4DA708
DF1FB2BC 2E4A4371
"""


def fold_numerator(a, d, k):
    """Return A with T**k(a/d) = A/d, without reducing the fraction."""
    if not (isinstance(k, int) and k >= 0 and d > 0 and 0 <= a <= d):
        raise ValueError("Require integer k>=0 and 0<=a<=d, d>0")
    r = (pow(2, k, 2 * d) * a) % (2 * d)
    return d - abs(d - r)


def binary_modexp(base, exponent, modulus):
    """Independent modular exponentiation with its operation count."""
    result = 1 % modulus
    base %= modulus
    e = exponent
    multiplications = squarings = 0
    while e:
        if e & 1:
            result = result * base % modulus
            multiplications += 1
        e >>= 1
        if e:
            base = base * base % modulus
            squarings += 1
    return result, squarings, multiplications


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p, flag in enumerate(flags) if flag]


def bounded_selector(N):
    """Exact selector for the fixed toy checks; no large-N search."""
    D = isqrt(N)
    if N < 6 or D > 20000:
        raise ValueError("This demonstration limits the selector to sqrt(N)<=20000")
    total = zeros = 0
    for d in range(2, D + 1):
        indicator = N // d - (N - 1) // d
        r = N % d
        folded_num = 2 * min(r, d - r)
        folded_indicator = 1 - (folded_num + d - 1) // d
        assert folded_indicator == indicator
        total += d * indicator
        zeros += indicator
    return total, zeros, max(0, D - 1)


def decimal_ratio(a, d, precision=30):
    with localcontext() as ctx:
        ctx.prec = precision
        return str(Decimal(a) / Decimal(d))


def main():
    primes = sieve(10009)
    small_primes = primes[:64]
    assert small_primes[-1] == 311
    checked_pairs = checked_candidates = 0
    for q_zero_rank in range(1, len(small_primes)):
        q = small_primes[q_zero_rank]
        for p_zero_rank in range(q_zero_rank):
            p = small_primes[p_zero_rank]
            N = p * q
            found, zeros, candidates = bounded_selector(N)
            assert found == p and zeros == 1
            index = q_zero_rank * (q_zero_rank - 1) // 2 + p_zero_rank + 1
            qr = bisect_right(primes, N // found)
            decoded_index = (qr - 1) * (qr - 2) // 2 + bisect_right(primes, found)
            assert decoded_index == index
            checked_pairs += 1
            checked_candidates += candidates

    toy_rows = []
    for N in (6, 35, 77, 143, 221, 899, 10403, 100160063):
        p, zeros, candidates = bounded_selector(N)
        q = N // p
        s = bisect_right(primes, p)
        n = bisect_right(primes, q) - 1
        assert primes[s - 1] == p and primes[n] == q
        assert p < q and p * q == N and zeros == 1
        folded_num = fold_numerator(1, N, 10**12)
        toy_rows.append({
            "N": N, "p": p, "q": q, "tooth_n": n, "column_s": s,
            "index_I": n * (n - 1) // 2 + s,
            "selector_candidate_terms": candidates,
            "fold_depth": 10**12, "folded_numerator": folded_num,
            "folded_denominator": N, "numerator_gcd": gcd(folded_num, N),
        })

    zero_rows = []
    for N, d in ((35, 3), (35, 5), (35, 4), (77, 3), (77, 5), (77, 7)):
        row = {"N": N, "candidate_d": d, "d_divides_N": N % d == 0}
        for k in (1, 2, 3, 10**12):
            value = Fraction(fold_numerator(N % d, d, k), d)
            row[f"depth_{k}"] = str(value)
            assert (value == 0) == ((pow(2, k - 1, d) * (N % d)) % d == 0)
            if d % 2:
                assert (value == 0) == (N % d == 0)
        zero_rows.append(row)

    invariant_checks = 0
    for d in range(1, 100, 2):
        for a in range(d + 1):
            for k in range(21):
                A = fold_numerator(a, d, k)
                assert gcd(A, d) == gcd(a, d)
                invariant_checks += 1

    prime_q = int("".join(RFC2409_PRIME_HEX.split()), 16)
    prime_p = int("".join(RFC5114_PRIME_HEX.split()), 16)
    N = prime_p * prime_q
    assert prime_p.bit_length() == prime_q.bit_length() == 1024
    assert N.bit_length() == 2048 and prime_p < prime_q and N % 2
    large_rows = []
    depths = (("2048", 2048), ("10^12", 10**12), ("2^2048 + 1", (1 << 2048) + 1))
    for label, k in depths:
        A = fold_numerator(1, N, k)
        residue, squares, products = binary_modexp(2, k, 2 * N)
        assert residue == pow(2, k, 2 * N)
        assert A == N - abs(N - residue)
        u = k // 2
        assert fold_numerator(fold_numerator(1, N, u), N, k - u) == A
        assert gcd(A, N) == 1
        # Timings cover the direct fold only, not construction or verification.
        timings_ns = []
        for _ in range(15):
            start = perf_counter_ns()
            value = fold_numerator(1, N, k)
            elapsed = perf_counter_ns() - start
            assert value == A
            timings_ns.append(elapsed)
        large_rows.append({
            "depth_label": label, "depth_decimal": str(k),
            "depth_bits": k.bit_length(), "N_bits": N.bit_length(),
            "output_numerator_decimal": str(A), "output_denominator_decimal": str(N),
            "output_numerator_bits": A.bit_length(),
            "output_approximation_30_digits": decimal_ratio(A, N),
            "numerator_gcd": gcd(A, N),
            "binary_method_squarings": squares,
            "binary_method_multiplications": products,
            "binary_method_total_modular_products": squares + products,
            "timing_repetitions": len(timings_ns),
            "median_milliseconds": median(timings_ns) / 1e6,
            "minimum_milliseconds": min(timings_ns) / 1e6,
            "maximum_milliseconds": max(timings_ns) / 1e6,
            "individual_nanoseconds": timings_ns,
        })

    D = isqrt(N)
    odd_candidates = (D - 1) // 2
    with localcontext() as ctx:
        ctx.prec = 24
        years_at_trillion_per_second = Decimal(odd_candidates) / Decimal(10**12) / Decimal(31557600)
        candidate_scientific = f"{Decimal(odd_candidates):.12E}"

    payload = {
        "purpose": "Exact recursive folding and toy sawtooth inversion; no unknown RSA recovery",
        "author_label": "Dom the Developer", "date": "2026-12-07",
        "runtime": platform.python_version(),
        "sources": {
            "larger_prime": "https://www.rfc-editor.org/rfc/rfc2409.html#section-6.2",
            "smaller_prime": "https://www.rfc-editor.org/rfc/rfc5114.html#section-2.1",
            "ordering": "https://oeis.org/A339116",
            "triangle_map": "https://proceedings.mlr.press/v49/telgarsky16.pdf",
        },
        "index_convention": "One-based I(6)=1; OEIS sequence offset differs by one",
        "known_factor_example": {
            "p_hex": format(prime_p, "X"), "q_hex": format(prime_q, "X"),
            "p_decimal": str(prime_p), "q_decimal": str(prime_q),
            "N_hex": format(N, "X"), "N_decimal": str(N),
            "p_bits": prime_p.bit_length(), "q_bits": prime_q.bit_length(),
            "N_bits": N.bit_length(), "N_decimal_digits": len(str(N)),
            "primality_provenance": "Published as prime moduli in cited RFCs; no new certificate generated",
            "constructed_from_known_factors": True, "sawtooth_index_computed": False,
            "odd_selector_candidates_exact": str(odd_candidates),
            "odd_selector_candidates_scientific": candidate_scientific,
            "years_at_hypothetical_1e12_terms_per_second": str(years_at_trillion_per_second),
        },
        "validation": {
            "small_prime_count": len(small_primes), "largest_small_prime": small_primes[-1],
            "all_distinct_prime_pairs_passed": checked_pairs,
            "divisor_indicator_comparisons": checked_candidates,
            "gcd_invariant_checks": invariant_checks,
            "large_checks": "Independent modular exponentiation, composition identity, gcd invariant",
        },
        "toy_examples": toy_rows, "fold_zero_examples": zero_rows,
        "large_fold_measurements": large_rows,
        "limitations": [
            "Large example was constructed with both factors already known.",
            "No exact prime counts at the two 1024-bit factors were calculated.",
            "No exact sawtooth index or previously unknown factor of a 2048-bit input was recovered.",
            "Timings measure arithmetic fold evaluation, not factorization or index inversion.",
            "The selector bound is for this literal evaluator, not a lower bound for all algorithms.",
        ],
    }
    (OUT / "folding_results.json").write_text(json.dumps(payload, indent=2) + "\n")
    with (OUT / "toy_sawtooth_results.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=toy_rows[0].keys())
        writer.writeheader()
        writer.writerows(toy_rows)
    summary = {
        "validation": payload["validation"], "toy_examples": toy_rows,
        "fold_zero_examples": zero_rows,
        "large_number": {k: v for k, v in payload["known_factor_example"].items()
                         if k not in {"p_hex", "q_hex", "N_hex", "p_decimal", "q_decimal", "N_decimal"}},
        "large_folds": [{k: row[k] for k in (
            "depth_label", "depth_bits", "output_numerator_bits", "output_approximation_30_digits",
            "numerator_gcd", "binary_method_total_modular_products", "median_milliseconds",
            "minimum_milliseconds", "maximum_milliseconds")}
                        for row in large_rows],
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
