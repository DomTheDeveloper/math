"""Exact evaluation of an iterated tent map at a rational input.

Public byline: Dom the Developer.

For T(x) = 1 - abs(2*x - 1), this module evaluates T**depth(a/denominator)
without constructing the exponentially many linear branches or performing
``depth`` successive folds. It is an arithmetic folding evaluator, not an
integer factorization or prime-product index inversion program.

Python standard library only. No floating-point arithmetic is used.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from typing import Sequence

__version__ = "1.0.0"
__author__ = "Dom the Developer"


def _require_integer(name: str, value: int) -> None:
    # bool is an int subclass, but accepting it conceals input mistakes.
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{name} must be an integer, not {type(value).__name__}")


def tent_fold_numerator(a: int, denominator: int, depth: int) -> int:
    """Return A such that T**depth(a/denominator) == A/denominator exactly.

    Require integers denominator > 0, 0 <= a <= denominator, and depth >= 0.
    The output denominator is deliberately not reduced. For denominator with
    b bits and a binary-encoded depth with L bits, binary modular exponentiation
    gives a conservative O(b**2 * (1 + L)) schoolbook bit-operation bound.
    The number of iterations represented by depth is never materialized.
    """
    _require_integer("a", a)
    _require_integer("denominator", denominator)
    _require_integer("depth", depth)
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    if not 0 <= a <= denominator:
        raise ValueError("a must satisfy 0 <= a <= denominator")
    if depth < 0:
        raise ValueError("depth must be nonnegative")

    if depth == 0:
        return a
    if a == 0 or a == denominator:
        return 0

    modulus = 2 * denominator
    residue = (pow(2, depth, modulus) * a) % modulus
    return denominator - abs(denominator - residue)


def tent_fold(a: int, denominator: int, depth: int) -> Fraction:
    """Return the same exact result as a reduced fractions.Fraction."""
    return Fraction(tent_fold_numerator(a, denominator, depth), denominator)


def _parse_integer(text: str) -> int:
    """Read decimal, or an explicitly prefixed 0x/0o/0b integer; never eval."""
    try:
        unsigned = text.lstrip("+-")
        base = 0 if unsigned.lower().startswith(("0x", "0o", "0b")) else 10
        return int(text, base)
    except ValueError as error:
        raise argparse.ArgumentTypeError("expected a decimal or prefixed integer") from error


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--numerator", type=_parse_integer, required=True, metavar="A")
    parser.add_argument("--denominator", type=_parse_integer, required=True, metavar="D")
    parser.add_argument("--depth", type=_parse_integer, required=True, metavar="K")
    arguments = parser.parse_args(argv)
    try:
        value = tent_fold_numerator(arguments.numerator, arguments.denominator, arguments.depth)
    except (TypeError, ValueError) as error:
        parser.error(str(error))

    # Hexadecimal avoids decimal-string size limits for arbitrarily large inputs.
    print(json.dumps({
        "operation": "exact iterated tent fold",
        "input_numerator_hex": hex(arguments.numerator),
        "input_denominator_hex": hex(arguments.denominator),
        "depth_hex": hex(arguments.depth),
        "depth_bit_length": arguments.depth.bit_length(),
        "output_numerator_hex": hex(value),
        "output_denominator_hex": hex(arguments.denominator),
        "reduction_performed": False,
        "claim_scope": "fold evaluation; no factor or sawtooth index recovery",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
