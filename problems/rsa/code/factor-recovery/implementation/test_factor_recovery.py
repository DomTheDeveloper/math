"""Independent exact-arithmetic regression tests; Python standard library only.

Author: Dom the Developer
Run: python3 -m unittest -v test_factor_recovery.py

The 2048-bit semiprime below is synthetic. Its two prime factors have short
Proth certificates; neither a real key nor a public challenge is involved.
Tests use a small operation budget for this input. They establish correctness
of the implementation and its bounds, not general factoring performance.
"""

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

import factor_recovery as framework


PROTH_Q = (787423 << 1004) + 1
PROTH_P = (789223 << 1004) + 1
PROTH_N = PROTH_P * PROTH_Q


def small_semiprimes(limit):
    """Independent trial-division oracle, including prime squares."""
    primes = [
        n for n in range(2, limit // 2 + 1)
        if all(n % d for d in range(2, math.isqrt(n) + 1))
    ]
    for index, q in enumerate(primes):
        if q * q > limit:
            break
        for p in primes[index:]:
            if p * q > limit:
                break
            yield p * q, p, q


class ResidueTests(unittest.TestCase):
    def test_modular_relation_count_and_lifts(self):
        for base, max_k in ((2, 6), (5, 3)):
            for k in range(1, max_k + 1):
                modulus = base**k
                parents = {
                    framework.residue_pair(77, u, k, base)
                    for u in range(modulus) if math.gcd(u, base) == 1
                }
                self.assertEqual(len(parents), (base - 1) * base ** (k - 1))
                children = set()
                for u, v in parents:
                    self.assertEqual(u * v % modulus, 77 % modulus)
                    lifted = framework.lift_pair(77, u, v, k, base)
                    self.assertEqual(len(set(lifted)), base)
                    for child_u, child_v in lifted:
                        self.assertEqual(child_u % modulus, u)
                        self.assertEqual(child_v % modulus, v)
                        self.assertEqual(child_u * child_v % (base * modulus), 77 % (base * modulus))
                    children.update(lifted)
                self.assertEqual(len(children), base * len(parents))

    def test_documented_base_five_example(self):
        self.assertEqual(
            set(framework.lift_pair(77, 1, 2, 1, 5)),
            {(1, 2), (6, 17), (11, 7), (16, 22), (21, 12)},
        )

    def test_compressed_2048_bit_relation(self):
        summary = framework.residue_summary(PROTH_N, k=2048, base=2)
        self.assertEqual(summary["ordered_pair_count"], 1 << 2047)
        self.assertLessEqual(len(summary["samples"]), 4)
        for u, v in summary["samples"]:
            self.assertEqual((u * v - PROTH_N) % (1 << 2048), 0)

    def test_invalid_residue_inputs(self):
        for args in ((10, 1, 2, 2), (25, 1, 2, 5), (77, 2, 3, 2), (77, 8, 3, 2)):
            with self.assertRaises(ValueError):
                framework.residue_pair(*args)
        with self.assertRaises(ValueError):
            framework.lift_pair(77, 1, 3, 2, 2)


class SelectorTests(unittest.TestCase):
    def test_selector_against_exact_factorials(self):
        for n in range(128):
            self.assertEqual(
                framework.selector_value(n),
                math.factorial(n) // math.factorial(n // 2) ** 2,
            )

    def test_weighted_dyadic_identity(self):
        for B in range(2, 128):
            n, j, reconstructed = B, 0, 1
            while n > 1:
                reconstructed *= framework.selector_value(n) ** (1 << j)
                n //= 2
                j += 1
            self.assertEqual(reconstructed, math.factorial(B))

    def test_unweighted_recovery_for_small_semiprimes(self):
        for N, p, q in small_semiprimes(4096):
            report = framework.dyadic_selectors(N)
            self.assertTrue(report["complete"])
            self.assertEqual(report["product_gcd"], q, (N, p, q))
            if p < 4 * q:
                self.assertEqual(math.gcd(N, framework.selector_value(math.isqrt(N))), q)

    def test_odd_correction_and_unbalanced_input(self):
        self.assertEqual(framework.selector_value(3), 6)
        self.assertEqual(math.gcd(15, math.comb(2, 1)), 1)
        self.assertEqual(framework.dyadic_selectors(15)["product_gcd"], 3)
        self.assertEqual(math.gcd(39, framework.selector_value(6)), 1)
        self.assertEqual(framework.dyadic_selectors(39)["product_gcd"], 3)
        self.assertEqual([math.gcd(39, math.comb(2 * m, m)) for m in (1, 2, 3)], [1, 3, 1])

    def test_balanced_example(self):
        self.assertEqual(framework.selector_value(20), 184756)
        report = framework.dyadic_selectors(437)
        self.assertEqual(report["rows"][0]["gcd"], 19)
        self.assertTrue(all(row["gcd"] == 1 for row in report["rows"][1:]))

    def test_symbolic_limit_is_not_reported_as_evaluation(self):
        with self.assertRaises(ValueError):
            framework.selector_value(20001)
        report = framework.dyadic_selectors(PROTH_N, max_index=32)
        self.assertFalse(report["complete"])
        self.assertFalse(report["first_selector_evaluated"])
        self.assertGreater(report["skipped"], 0)
        self.assertTrue(all(row["n"] <= 32 for row in report["rows"]))
        self.assertEqual(report["factor"], None)


class WindowTests(unittest.TestCase):
    def test_exact_criterion_on_small_semiprimes(self):
        for N, p, q in small_semiprimes(4096):
            width = N.bit_length()
            report = framework.terminal_window(N, width, batch_size=width + 1)
            expected = math.isqrt(N) % q <= width
            self.assertEqual(report["factor"] is not None, expected, (N, p, q, width))
            self.assertEqual(report["product_gcd"], q if expected else 1)

    def test_documented_failure_and_endpoint(self):
        missed = framework.terminal_window(657263, 400)
        self.assertTrue(missed["complete"])
        self.assertEqual(missed["terms"], 401)
        self.assertEqual(missed["low"], 410)
        self.assertEqual(missed["residue"], 269751)
        self.assertEqual(missed["product_gcd"], 1)
        self.assertEqual(missed["status"], "WINDOW_EXHAUSTED")
        hit = framework.terminal_window(657263, 401)
        self.assertEqual(hit["factor"], 409)
        self.assertTrue(hit["complete"])

    def test_budget_and_partial_residue(self):
        report = framework.terminal_window(657263, 401, max_terms=1)
        self.assertFalse(report["complete"])
        self.assertEqual(report["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(report["terms"], 1)
        self.assertEqual(report["residue"], 810)
        self.assertEqual((report["low"], report["high"]), (810, 810))
        zero = framework.terminal_window(657263, 401, max_terms=0)
        self.assertEqual(zero["terms"], 0)
        self.assertIsNone(zero["low"])
        self.assertFalse(zero["complete"])

    def test_early_success_marks_partial_window(self):
        report = framework.terminal_window(77, 20, batch_size=1)
        self.assertEqual(report["factor"], 7)
        self.assertEqual(report["terms"], 2)
        self.assertFalse(report["complete"])
        self.assertEqual(report["residue"], 8 * 7)

    def test_saturated_general_composite_yields_proper_divisor(self):
        report = framework.terminal_window(81, 7, batch_size=1024)
        self.assertEqual(report["product_gcd"], 81)
        self.assertTrue(1 < report["factor"] < 81)
        self.assertEqual(81 % report["factor"], 0)


class LargeInputAndInterfaceTests(unittest.TestCase):
    def test_synthetic_2048_prime_certificates_and_unresolved_result(self):
        # Proth's criterion: for odd k < 2**m, a**((r-1)/2) == -1
        # modulo r = k*2**m+1 certifies that r is prime.
        for k, prime in ((787423, PROTH_Q), (789223, PROTH_P)):
            self.assertEqual(k % 2, 1)
            self.assertLess(k, 1 << 1004)
            self.assertEqual(prime.bit_length(), 1024)
            self.assertEqual(pow(3, (prime - 1) // 2, prime), prime - 1)
        self.assertEqual(PROTH_N.bit_length(), 2048)
        B = math.isqrt(PROTH_N)
        self.assertTrue(PROTH_Q <= B < 2 * PROTH_Q)
        self.assertGreater(B - PROTH_Q, 2048**2)
        result = framework.solve(PROTH_N, max_terms=128, exact_limit=32)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertFalse(result["verified"])
        self.assertIsNone(result["p"])
        self.assertIsNone(result["q"])
        self.assertEqual(result["window"]["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(result["window"]["terms"], 128)

    def test_2048_bit_near_square_integer_factor_pair(self):
        # Factors deliberately constructed to be close; no primality claim.
        q = 3 * (1 << 1022) + 1
        p = q + 2
        N = p * q
        self.assertEqual(N.bit_length(), 2048)
        self.assertEqual(math.isqrt(N), q)
        result = framework.solve(N, width=0, max_terms=1, exact_limit=0)
        self.assertEqual(result["status"], "FACTORED")
        self.assertEqual((result["p"], result["q"]), (p, q))
        self.assertTrue(result["verified"])
        self.assertEqual(result["method"], "terminal_window")

    def test_square_even_prime_and_general_composite(self):
        for N in (4, 9, 25, 49, 81, 121, 12, 15, 45, 72, PROTH_Q**2):
            result = framework.solve(N, max_terms=128)
            self.assertEqual(result["status"], "FACTORED")
            self.assertTrue(1 < result["q"] <= result["p"] < N)
            self.assertEqual(result["p"] * result["q"], N)
        for N in (2, 3):
            self.assertEqual(framework.solve(N)["status"], "PRIME")
        result = framework.solve(97)
        self.assertEqual(result["status"], "UNRESOLVED")
        self.assertFalse(result["verified"])

    def test_parsing_validation_and_json_integer_precision(self):
        for text in ("437", " 4_3 7\n", "0x1b5", "0b110110101", "0o665"):
            self.assertEqual(framework.parse_integer(text), 437)
        for N in (0, 1, -17):
            with self.assertRaises(ValueError):
                framework.solve(N)
        for N in (True, 77.0, "77"):
            with self.assertRaises(TypeError):
                framework.solve(N)
        with self.assertRaises(ValueError):
            framework.solve(77, max_terms=-1)
        encoded = framework.json_safe({"N": PROTH_N, "verified": False})
        self.assertEqual(encoded["N"], str(PROTH_N))
        self.assertIs(encoded["verified"], False)

    def test_cli_json_and_bit_length_validation(self):
        script = str(Path(framework.__file__).resolve())
        completed = subprocess.run(
            [sys.executable, script, "437", "--json", "--quiet"],
            capture_output=True, text=True, check=True,
        )
        data = json.loads(completed.stdout)
        self.assertEqual(data["status"], "FACTORED")
        self.assertEqual(data["p"] * data["q"], 437)
        rejected = subprocess.run(
            [sys.executable, script, "437", "--require-bits", "2048", "--quiet"],
            capture_output=True, text=True,
        )
        self.assertEqual(rejected.returncode, 2)
        self.assertIn("expected 2048 bits", rejected.stderr)


if __name__ == "__main__":
    unittest.main()
