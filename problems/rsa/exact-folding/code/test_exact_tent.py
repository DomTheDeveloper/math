"""Meaningful correctness checks for the exact fold evaluator.

Public byline: Dom the Developer. Run as a script to save a JSON test receipt.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import unittest
from fractions import Fraction
from math import gcd
from pathlib import Path
from time import perf_counter_ns

from exact_tent import tent_fold, tent_fold_numerator


class ExactTentTests(unittest.TestCase):
    grid_checks = 0
    gcd_checks = 0

    def test_independent_fraction_iteration_grid(self):
        """Compare with the defining recurrence, not the modular shortcut."""
        checks = 0
        for denominator in range(1, 65):
            for numerator in range(denominator + 1):
                expected = Fraction(numerator, denominator)
                for depth in range(33):
                    actual = tent_fold(numerator, denominator, depth)
                    self.assertEqual(actual, expected, (numerator, denominator, depth))
                    expected = 1 - abs(2 * expected - 1)
                    checks += 1
        self.assertEqual(checks, 70752)
        type(self).grid_checks = checks

    def test_rejects_invalid_domains_and_types(self):
        for values in ((0, 0, 0), (0, -1, 0), (-1, 5, 1), (6, 5, 1), (1, 5, -1)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                tent_fold_numerator(*values)
        for values in ((True, 5, 1), (1, True, 1), (1, 5, True),
                       (1.0, 5, 1), (1, 5.0, 1), (1, 5, 1.0), ("1", 5, 1)):
            with self.subTest(values=values), self.assertRaises(TypeError):
                tent_fold_numerator(*values)

    def test_endpoints_identity_and_even_denominators(self):
        for denominator in (1, 2, 3, 4, 7, 16, 35, 1 << 2047):
            self.assertEqual(tent_fold_numerator(0, denominator, 0), 0)
            self.assertEqual(tent_fold_numerator(denominator, denominator, 0), denominator)
            for depth in (1, 2, 17, 10**12, (1 << 2048) + 1):
                self.assertEqual(tent_fold_numerator(0, denominator, depth), 0)
                self.assertEqual(tent_fold_numerator(denominator, denominator, depth), 0)
        self.assertEqual([tent_fold(3, 4, k) for k in (0, 1, 2, 3)],
                         [Fraction(3, 4), Fraction(1, 2), Fraction(1), Fraction(0)])

    def test_odd_denominator_gcd_invariant(self):
        checks = 0
        for denominator in range(1, 128, 2):
            for numerator in range(denominator + 1):
                for depth in (0, 1, 2, 3, 8, 1000):
                    result = tent_fold_numerator(numerator, denominator, depth)
                    self.assertEqual(gcd(result, denominator), gcd(numerator, denominator))
                    checks += 1
        self.assertEqual(checks, 24960)
        type(self).gcd_checks = checks

    def test_giant_depth_exact_values(self):
        self.assertEqual(tent_fold(3, 10, 10**12), Fraction(4, 5))
        self.assertEqual(tent_fold(3, 7, 10**12), Fraction(6, 7))
        denominator = (1 << 2048) - 1
        depth = 2048 * 10**12 + 1024
        self.assertEqual(tent_fold_numerator(1, denominator, depth), 1 << 1024)
        self.assertEqual(tent_fold_numerator(17, 1 << 8191, (1 << 8192) + 1), 0)

    def test_composition_on_even_and_odd_inputs(self):
        for denominator in (10, 35, 64, 77, 101, 1000):
            for numerator in (0, 1, denominator // 2, denominator - 1, denominator):
                first = tent_fold_numerator(numerator, denominator, 123)
                composed = tent_fold_numerator(first, denominator, 456)
                self.assertEqual(composed, tent_fold_numerator(numerator, denominator, 579))

    def test_cli_exact_json_and_error_handling(self):
        script = Path(__file__).with_name("exact_tent.py")
        result = subprocess.run([sys.executable, str(script), "--numerator", "3",
                                 "--denominator", "0xa", "--depth", "1000000000000"],
                                capture_output=True, text=True, check=True)
        output = json.loads(result.stdout)
        self.assertEqual(output["output_numerator_hex"], "0x8")
        self.assertEqual(output["output_denominator_hex"], "0xa")
        invalid = subprocess.run([sys.executable, str(script), "--numerator", "11",
                                  "--denominator", "10", "--depth", "1"],
                                 capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)
        self.assertIn("0 <= a <= denominator", invalid.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    start = perf_counter_ns()
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(ExactTentTests))
    elapsed = perf_counter_ns() - start
    summary = {
        "author_label": "Dom the Developer",
        "tests_run": result.testsRun,
        "failures": len(result.failures),
        "errors": len(result.errors),
        "skips": len(result.skipped),
        "all_passed": result.wasSuccessful(),
        "independent_fraction_grid_checks": ExactTentTests.grid_checks,
        "odd_denominator_gcd_checks": ExactTentTests.gcd_checks,
        "elapsed_ns": elapsed,
        "scope": "Exact tent-fold evaluation; no cryptographic factor recovery.",
    }
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
