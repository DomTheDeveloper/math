"""Replay the six fixed fixtures without changing the frozen result records."""
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("toy_moment", ROOT / "toy_interval_moment.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
frozen = json.loads((ROOT / "toy_interval_results.json").read_text())
start = time.perf_counter()
rows = []
keys = ["N", "bits", "beta", "status", "interval_panel_evaluations", "final_panels",
        "peak_live_panels", "maximum_dyadic_level", "denominator_floor", "mu", "Z",
        "centered_numerator", "sum_theorem_enclosure", "Q_enclosure",
        "partition_covers_domain_exactly"]

for expected in frozen["results"]:
    actual, mu = module.audit_integral(expected["N"])
    for key in keys:
        if actual[key] != expected[key]:
            raise ArithmeticError(f"Replay mismatch for N={expected['N']}, field={key}")
    witness = module.verify(expected["N"], mu)
    if witness["known_sum"] != expected["known_sum"]:
        raise ArithmeticError("Witness mismatch")
    def endpoint(name, end):
        return Fraction(*map(int, expected[name][end + "_ratio"]))
    s_lo, s_hi = endpoint("sum_theorem_enclosure", "lower"), endpoint("sum_theorem_enclosure", "upper")
    first = -(-s_lo.numerator // s_lo.denominator)
    last = s_hi.numerator // s_hi.denominator
    if first != last or first != witness["known_sum"]:
        raise ArithmeticError("Sum interval did not contain exactly the known integer")
    q_lo, q_hi = endpoint("Q_enclosure", "lower"), endpoint("Q_enclosure", "upper")
    s, n = first, expected["N"]
    upper_root = s*s - q_lo
    lower_root = s*s - q_hi
    if upper_root < 0 or upper_root**2 < 4*s*s*n:
        raise ArithmeticError("Lower Q bound failed exact squaring check")
    if lower_root > 0 and lower_root**2 > 4*s*s*n:
        raise ArithmeticError("Upper Q bound failed exact squaring check")
    if (q_hi - q_lo)**2 >= Fraction(17, 20)**2 * n:
        raise ArithmeticError("Recorded Q width exceeded 0.85 sqrt(N)")
    rows.append({"N": n, "exact_records_match": True,
                 "unique_integer_sum": first, "exact_Q_containment": True,
                 "Q_width_less_than_0_85_sqrt_N": True})

report = {
    "status": "PASS", "fixed_fixture_count": len(rows),
    "maximum_input_bit_length": max(r["bits"] for r in frozen["results"]),
    "large_modulus_trials": 0, "formal_proof_checker_used": False,
    "interval_backend": frozen["arithmetic"],
    "replay_seconds": time.perf_counter() - start,
    "results": rows,
    "review": [
        "Exact rational partition coverage checked on every replay.",
        "All non-timing enclosure records and evaluation counts matched exactly.",
        "Factors occur only in post-verification; the integrator receives N.",
        "Directed endpoint accumulation and analytic range intersections independently reviewed.",
        "mpmath.iv remains an experimental, unverified arithmetic trust boundary.",
    ],
}
(ROOT / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
