#!/usr/bin/env python3
"""Exact, bounded implementation of the attached factor-recovery framework.

Author: Dom the Developer
Requires Python 3.10+; standard library only.

Accepts any integer N >= 2, including every 2048-bit integer. A returned split
is verified by multiplication. An unresolved result is neither a primality
certificate nor a security assessment. This is not a general polynomial-time
factoring algorithm.

For a semiprime N = p*q, q <= p, B = isqrt(N):
    q = gcd(N, product(A(B >> j) for B >> j > 1)),
where A(n) = n! / floor(n/2)!**2. Large A(n) remain symbolic.

The bounded method evaluates a terminal product near B. Its exact semiprime
success criterion is B % q <= width, when the full window is covered.
"""

from __future__ import annotations

import argparse
import json
import sys
from math import comb, gcd, isqrt
from pathlib import Path
from time import perf_counter
from typing import Callable

DEFAULT_MAX_TERMS = 2048**2 + 1
DEFAULT_EXACT_LIMIT = 20_000
Progress = Callable[[int, int], None]


def _integer(value: int, name: str, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    if value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    return value


def _modulus(N: int) -> int:
    return _integer(N, "N", 2)


def _radix(N: int, k: int, base: int) -> int:
    _modulus(N)
    _integer(k, "k", 1)
    _integer(base, "base", 2)
    if base not in (2, 5):
        raise ValueError("base must be 2 or 5")
    if gcd(N, base) != 1:
        raise ValueError("this construction requires gcd(N, base) = 1")
    return base**k


def residue_pair(N: int, u: int, k: int, base: int = 2) -> tuple[int, int]:
    """One ordered modular solution, not a claim about integer factors."""
    modulus = _radix(N, k, base)
    _integer(u, "u")
    if u >= modulus or gcd(u, base) != 1:
        raise ValueError("u must be a canonical invertible residue")
    return u, N * pow(u, -1, modulus) % modulus


def lift_pair(N: int, u: int, v: int, k: int, base: int = 2) -> list[tuple[int, int]]:
    """All base extensions of one pair from base**k to base**(k+1).

    c = (N-u*v)//base**k; beta = (c-alpha*v)/u modulo base.
    Exactly two children in base 2, or five in base 5. This extends ONE pair;
    it does not enumerate the exponentially growing tree.
    """
    modulus = _radix(N, k, base)
    _integer(u, "u")
    _integer(v, "v")
    if u >= modulus or v >= modulus or (u * v - N) % modulus:
        raise ValueError("pair must be canonical and satisfy u*v == N modulo base**k")
    c = (N - u * v) // modulus
    inverse = pow(u, -1, base)
    return [
        (u + alpha * modulus, v + ((c - alpha * v) * inverse % base) * modulus)
        for alpha in range(base)
    ]


def residue_summary(N: int, k: int = 8, base: int = 2) -> dict:
    """Describe the entire relation compactly and show at most four examples."""
    modulus = _radix(N, k, base)
    samples = []
    for u in range(1, min(modulus, 2 * base + 4)):
        if gcd(u, base) == 1:
            samples.append(residue_pair(N, u, k, base))
            if len(samples) == 4:
                break
    return {
        "base": base, "k": k, "modulus": modulus, "N_modulus": N % modulus,
        "ordered_pair_count": (base - 1) * base ** (k - 1),
        "relation": "v = N * inverse(u) mod base**k, gcd(u, base) = 1",
        "samples": samples,
    }


def selector_value(n: int, max_index: int = DEFAULT_EXACT_LIMIT) -> int:
    """Evaluate A(n) exactly only within an explicit index bound.

    Integer binomial evaluation avoids invalid division modulo composite N.
    The odd multiplier n is essential. A(0) = A(1) = 1.
    """
    _integer(n, "n")
    _integer(max_index, "max_index")
    if n > max_index:
        raise ValueError("selector index exceeds max_index; expression remains symbolic")
    return comb(n, n // 2) if n % 2 == 0 else n * comb(n - 1, n // 2)


def terminal_window(
    N: int,
    width: int,
    *,
    max_terms: int = DEFAULT_MAX_TERMS,
    batch_size: int = 1024,
    progress: Progress | None = None,
) -> dict:
    """Evaluate product(j, max(2,B-width) <= j <= B) modulo N, descending.

    At most max_terms modular multiplications. Gcd checkpoints allow early
    success. If a general composite saturates a batch (gcd == N), individual
    terms in that batch isolate a proper divisor. A returned integer split
    needs no semiprime assumption.

    On early success, residue/product_gcd refer ONLY to the scanned interval.
    'complete' records whether every term of the requested window was used.
    """
    _modulus(N)
    _integer(width, "width")
    _integer(max_terms, "max_terms")
    _integer(batch_size, "batch_size", 1)
    started = perf_counter()
    B = isqrt(N)
    requested_low = max(2, B - width)
    required = max(0, B - requested_low + 1)
    target = min(required, max_terms)
    residue, product_gcd, terms, gcd_calls = 1, 1, 0, 0
    factor = None
    last_checkpoint = 0

    for offset in range(target):
        residue = residue * (B - offset) % N
        terms = offset + 1
        if terms % batch_size == 0 or terms == target:
            product_gcd = gcd(N, residue)
            gcd_calls += 1
            if 1 < product_gcd < N:
                factor = product_gcd
            elif product_gcd == N:
                # The previous checkpoint was coprime to N. Each new term
                # is < N, so its gcd cannot be N.
                for j in range(B - last_checkpoint, B - terms, -1):
                    candidate = gcd(N, j)
                    gcd_calls += 1
                    if 1 < candidate < N:
                        factor = candidate
                        break
                if factor is None:
                    raise ArithmeticError("saturated batch did not yield a proper divisor")
            last_checkpoint = terms
            if progress is not None:
                progress(terms, required)
            if factor is not None:
                break

    complete = terms == required
    status = "FACTOR_FOUND" if factor is not None else (
        "WINDOW_EXHAUSTED" if complete else "BUDGET_EXHAUSTED"
    )
    return {
        "status": status, "factor": factor, "B": B, "width": width,
        "requested_low": requested_low, "requested_high": B,
        "low": B - terms + 1 if terms else None,
        "high": B if terms else None,
        "terms": terms, "required_terms": required, "complete": complete,
        "residue": residue, "product_gcd": product_gcd, "gcd_calls": gcd_calls,
        "elapsed_seconds": perf_counter() - started,
    }


def dyadic_selectors(N: int, *, max_index: int = DEFAULT_EXACT_LIMIT) -> dict:
    """Evaluate affordable A(B >> j); leave larger binomials symbolic.

    Cheap gcd(N,n) checks at odd indices use the exact odd multiplier even when
    the binomial is skipped. product_gcd covers only evaluated full A terms.
    complete=True is required for the full unweighted-product recovery theorem.
    For arbitrary composites the gcd may be N; that is not a proper split.
    """
    _modulus(N)
    _integer(max_index, "max_index")
    started = perf_counter()
    B = isqrt(N)
    n, j, residue, factor = B, 0, 1, None
    rows = []
    evaluated = skipped = odd_checks = 0
    odd_factor = None
    while n > 1:
        if n % 2:
            correction_gcd = gcd(N, n)
            odd_checks += 1
            if 1 < correction_gcd < N and odd_factor is None:
                odd_factor = correction_gcd
                factor = factor or correction_gcd
        if n > max_index:
            skipped += 1
        else:
            A = selector_value(n, max_index)
            term_residue = A % N
            term_gcd = gcd(N, term_residue)
            residue = residue * term_residue % N
            evaluated += 1
            rows.append({"j": j, "n": n, "A_bits": A.bit_length(), "gcd": term_gcd})
            if 1 < term_gcd < N:
                factor = factor or term_gcd
        n //= 2
        j += 1
    product_gcd = gcd(N, residue)
    if 1 < product_gcd < N:
        factor = factor or product_gcd
    return {
        "factor": factor, "complete": skipped == 0,
        "first_selector_evaluated": B <= max_index,
        "first_index": B, "total_indices": evaluated + skipped,
        "evaluated": evaluated, "skipped": skipped,
        "odd_correction_checks": odd_checks, "odd_correction_factor": odd_factor,
        "product_residue": residue, "product_gcd": product_gcd, "rows": rows,
        "elapsed_seconds": perf_counter() - started,
    }


def solve(
    N: int,
    *,
    exponent: int = 2,
    width: int | None = None,
    max_terms: int = DEFAULT_MAX_TERMS,
    batch_size: int = 1024,
    exact_limit: int = DEFAULT_EXACT_LIMIT,
    progress: Progress | None = None,
) -> dict:
    """Return a verified split or an honest UNRESOLVED result, using N alone.

    width defaults to bit_length(N)**exponent. The default term budget covers
    the entire quadratic window for every 2048-bit input. exact_limit=0 skips
    binomial expansion but retains cheap odd-correction gcd checks.
    Returned p and q are ordered integer factors; primality is not tested.
    """
    started = perf_counter()
    _modulus(N)
    _integer(exponent, "exponent", 1)
    _integer(max_terms, "max_terms")
    _integer(batch_size, "batch_size", 1)
    _integer(exact_limit, "exact_limit")
    bits = N.bit_length()
    width = bits**exponent if width is None else _integer(width, "width")
    B = isqrt(N)
    result = {
        "status": "UNRESOLVED", "N": N, "bits": bits, "B": B,
        "p": None, "q": None, "verified": False, "method": None,
        "factor_primality": "not tested", "window": None, "dyadic": None,
        "plan": {
            "width": width, "max_terms": max_terms, "exact_index_limit": exact_limit,
            "nontrivial_dyadic_terms": max(0, B.bit_length() - 1),
            "first_selector": "binom(B,B/2)" if B % 2 == 0 else "B*binom(B-1,(B-1)/2)",
            "first_selector_within_limit": B <= exact_limit,
            "balanced_theorem": "If N=p*q with prime q<=p<4*q, gcd(N,A(B))=q.",
        },
    }
    setup_seconds = perf_counter() - started
    online_start = perf_counter()
    factor = None
    if N in (2, 3):
        result["status"] = "PRIME"
        result["method"] = "small_integer"
    elif N % 2 == 0:
        factor, result["method"] = 2, "even_input"
    elif B * B == N:
        factor, result["method"] = B, "perfect_square"
    else:
        result["window"] = terminal_window(
            N, width, max_terms=max_terms, batch_size=batch_size, progress=progress
        )
        factor = result["window"]["factor"]
        if factor is not None:
            result["method"] = "terminal_window"
        else:
            result["dyadic"] = dyadic_selectors(N, max_index=exact_limit)
            factor = result["dyadic"]["factor"]
            if factor is not None:
                result["method"] = "dyadic_selector_or_odd_correction"
    online_seconds = perf_counter() - online_start
    verify_start = perf_counter()
    if factor is not None:
        q, p = sorted((factor, N // factor))
        if not (1 < q <= p < N and p * q == N):
            raise ArithmeticError("factor verification failed")
        result.update(status="FACTORED", q=q, p=p, verified=True)
    verify_seconds = perf_counter() - verify_start
    result["costs"] = {
        "T_build_seconds": 0.0, "T_setup_seconds": setup_seconds,
        "T_online_seconds": online_seconds, "T_verify_seconds": verify_seconds,
        "T_total_seconds": perf_counter() - started,
        "S_index_bytes": 0, "S_peak_bytes": None,
        "S_peak_note": "not measured; no precomputed index is used",
        "window_modular_multiplications": result["window"]["terms"] if result["window"] else 0,
    }
    if result["status"] == "UNRESOLVED":
        result["reason"] = (
            "No proper divisor found by these bounded evaluations. "
            "Any skipped binomial expressions remain unevaluated. "
            "This result does not certify primality or security."
        )
    return result


def parse_integer(text: str) -> int:
    """Read decimal, 0x hex, 0b binary, or 0o octal; allow spaces/underscores."""
    cleaned = "".join(text.split()).replace("_", "")
    if not cleaned:
        raise ValueError("N is empty")
    base = 0 if cleaned.lower().startswith(("0x", "0b", "0o")) else 10
    return _modulus(int(cleaned, base))


def json_safe(value):
    """Use decimal strings for large integers to preserve JSON consumer precision."""
    if isinstance(value, bool) or value is None:
        return value
    if isinstance(value, int) and abs(value) > (1 << 53) - 1:
        return str(value)
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(item) for item in value]
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("N", nargs="?", help="integer in decimal or 0x hex; '-' reads stdin")
    parser.add_argument("--file", type=Path, help="read one integer from a text file")
    parser.add_argument("--require-bits", type=int, help="reject an input with a different bit length")
    parser.add_argument("--exponent", type=int, default=2, help="window width b**exponent (default: 2)")
    parser.add_argument("--width", type=int, help="explicit window width, overriding b**exponent")
    parser.add_argument("--max-terms", type=int, default=DEFAULT_MAX_TERMS, help="modular multiplication budget")
    parser.add_argument("--batch-size", type=int, default=1024, help="terms between gcd checkpoints")
    parser.add_argument("--exact-limit", type=int, default=DEFAULT_EXACT_LIMIT, help="largest expanded selector index; 0 skips binomials")
    parser.add_argument("--residue-digits", type=int, default=8, help="base-2/base-5 relation precision")
    parser.add_argument("--json", action="store_true", help="emit machine-readable result")
    parser.add_argument("--quiet", action="store_true", help="suppress progress on stderr")
    args = parser.parse_args(argv)
    if (args.N is None) == (args.file is None):
        parser.error("supply exactly one of N or --file")
    try:
        text = args.file.read_text(encoding="utf-8") if args.file else (sys.stdin.read() if args.N == "-" else args.N)
        N = parse_integer(text)
        if args.require_bits is not None and N.bit_length() != args.require_bits:
            raise ValueError(f"expected {args.require_bits} bits; received {N.bit_length()}")
        _integer(args.residue_digits, "residue_digits", 1)
        last_update = [perf_counter()]

        def progress(done: int, total: int) -> None:
            now = perf_counter()
            if not args.quiet and now - last_update[0] >= 5:
                print(f"Window terms evaluated: {done:,} / {total:,}", file=sys.stderr, flush=True)
                last_update[0] = now

        result = solve(
            N, exponent=args.exponent, width=args.width, max_terms=args.max_terms,
            batch_size=args.batch_size, exact_limit=args.exact_limit, progress=progress,
        )
        result["residue_relations"] = [
            residue_summary(N, args.residue_digits, base)
            if gcd(N, base) == 1 else {"base": base, "applicable": False, "reason": "N is divisible by this base"}
            for base in (2, 5)
        ]
    except (ValueError, TypeError, OSError) as error:
        parser.error(str(error))
    except KeyboardInterrupt:
        print("Interrupted; no completed result is claimed.", file=sys.stderr)
        return 130
    if args.json:
        print(json.dumps(json_safe(result), indent=2))
    else:
        print(f"Status: {result['status']}\nInput bits: {result['bits']}")
        if result["verified"]:
            print(f"q = {result['q']}\np = {result['p']}\nVerified: p*q == N\nMethod: {result['method']}")
            print("These are integer factors; their primality was not tested.")
        elif result["status"] == "PRIME":
            print("The input is 2 or 3.")
        else:
            print(result["reason"])
        if result["window"]:
            window = result["window"]
            print(f"Window: {window['status']}; {window['terms']:,}/{window['required_terms']:,} terms; complete={window['complete']}")
        if result["dyadic"]:
            dyadic = result["dyadic"]
            print(f"Dyadic selectors: {dyadic['evaluated']} evaluated, {dyadic['skipped']} left symbolic")
        print(f"Elapsed: {result['costs']['T_total_seconds']:.6f} seconds")
        print("Use --json for residue relations, exact endpoints, and detailed costs.")
    return 0 if result["status"] in ("FACTORED", "PRIME") else 1


if __name__ == "__main__":
    raise SystemExit(main())
