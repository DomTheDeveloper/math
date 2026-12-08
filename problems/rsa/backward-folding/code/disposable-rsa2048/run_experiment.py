"""Bounded mathematical audit on self-generated fixtures, no external inputs.
The subprocess gets only N and the predeclared schedule, never the factors.
This internal driver is not a general factoring service or solver.
"""
import hashlib, json, math, platform, statistics, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROOT.mkdir(parents=True, exist_ok=True)
RUN_START = time.perf_counter()
SAMPLE_COUNT, REPEATS = 10, 3
SMALL_DEPTHS = [1024, 2048, 4096, 8192, 65536, 1000000]
J_VALUES = [32, 64, 128, 512, 1024, 2048]
schedule = [{"label": str(k), "kind": "ordinary", "k": str(k)} for k in SMALL_DEPTHS]
for j in J_VALUES:
    for sign in [-1, 1]:
        schedule.append({"label": f"2^{j}{'+' if sign == 1 else '-'}1", "kind": "power_pair",
                         "j": j, "sign": sign, "k": str((1 << j) + sign)})
protocol = {
    "title": "Fixed-depth tent-fold diagnostic on disposable RSA-2048 fixtures",
    "author": "Dom the Developer", "sample_count": SAMPLE_COUNT,
    "repeats_per_implementation": REPEATS, "key_size": 2048, "public_exponent": 65537,
    "schedule": schedule, "predeclared_before_generation": True,
    "generation": "cryptography RSA generator with OpenSSL; ordinary probable-prime generation",
    "success": "A proper gcd computed by the N-only evaluator and checked against N.",
    "limits": "Fixed diagnostic schedule only; no external targets, adaptive search, or factoring fallback.",
    "benchmark": "Per-modulus medians of three runs; implementation order alternates.",
}
protocol_bytes = (json.dumps(protocol, indent=2) + "\n").encode()
(ROOT / "protocol.json").write_bytes(protocol_bytes)
protocol_hash = hashlib.sha256(protocol_bytes).hexdigest()
print(json.dumps({"phase": "protocol", "sha256": protocol_hash,
                  "samples": SAMPLE_COUNT, "depths": len(schedule)}), flush=True)

import cryptography
from cryptography.hazmat.backends.openssl.backend import backend
from cryptography.hazmat.primitives.asymmetric import rsa
from sympy import isprime

witnesses, moduli = [], []
generation_total = prime_validation_total = 0.0
for index in range(SAMPLE_COUNT):
    begin = time.perf_counter()
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    numbers = key.private_numbers()
    p, q = sorted((numbers.p, numbers.q))
    n = numbers.public_numbers.n
    generation_seconds = time.perf_counter() - begin
    generation_total += generation_seconds
    del key, numbers
    begin = time.perf_counter()
    checks = {
        "n_2048_bits": n.bit_length() == 2048,
        "p_1024_bits": p.bit_length() == 1024, "q_1024_bits": q.bit_length() == 1024,
        "distinct": p != q, "product": p*q == n,
        "p_independent_probable_prime_check": bool(isprime(p)),
        "q_independent_probable_prime_check": bool(isprime(q)),
        "p_squared_at_least_2pow2047": p*p >= (1 << 2047),
        "q_squared_at_least_2pow2047": q*q >= (1 << 2047),
        "separation_above_2pow924": q-p > (1 << 924),
        "e_coprime_p_minus_1": math.gcd(65537, p-1) == 1,
        "e_coprime_q_minus_1": math.gcd(65537, q-1) == 1,
    }
    validation_seconds = time.perf_counter() - begin
    prime_validation_total += validation_seconds
    assert all(checks.values()), {"fixture": index+1, "checks": checks}
    fixture_id = f"R{index+1:02d}"
    fingerprint = hashlib.sha256(n.to_bytes(256, "big")).hexdigest()
    witnesses.append({"id": fixture_id, "n": str(n), "p": str(p), "q": str(q),
                      "sha256_n_unsigned_big_endian": fingerprint, "checks": checks,
                      "prime_gap_bits": (q-p).bit_length(),
                      "generation_seconds": generation_seconds, "validation_seconds": validation_seconds})
    moduli.append({"id": fixture_id, "n": str(n), "sha256": fingerprint})
    print(json.dumps({"phase": "fixture", "id": fixture_id, "bits": n.bit_length(),
                      "prime_bits": [p.bit_length(), q.bit_length()],
                      "generation_seconds": generation_seconds, "checks_passed": True}), flush=True)
assert len({w["p"] for w in witnesses} | {w["q"] for w in witnesses}) == 2*SAMPLE_COUNT
del p, q, n
(ROOT / "fixture_witnesses.json").write_text(json.dumps(witnesses, indent=2) + "\n")
blind_input = {"protocol_sha256": protocol_hash, "moduli": moduli,
               "schedule": schedule, "repeats": REPEATS}
(ROOT / "moduli_only.json").write_text(json.dumps(blind_input, indent=2) + "\n")

WORKER = r'''
import gc, json, math, resource, statistics, sys, time
t_start = time.perf_counter()
payload = json.load(sys.stdin)
schedule = payload["schedule"]
for item in schedule:
    item["k_int"] = int(item["k"])
setup_seconds = time.perf_counter()-t_start
gc.disable()
def classify(n, residue):
    dm, dp = math.gcd(residue-1, n), math.gcd(residue+1, n)
    numerator = 4*n*n + 6*n + 4 - dm*dm - dp*dp
    assert numerator % 12 == 0
    displacement = numerator//12
    signal = dm*dm + dp*dp - 2
    if signal == 0:
        status = "zero_signal"
    elif signal == n*n-1:
        status = "trivial_collapse"
    else:
        assert 0 < signal < n*n-1
        status = "proper_divisor"
    assert (status == "proper_divisor") == any(1 < d < n for d in (dm, dp))
    return (residue, dm, dp, displacement, signal, status)
control = classify(35, pow(2, 6, 35))
assert control[1:3] == (7, 5) and control[-1] == "proper_divisor"
def baseline(n):
    return [classify(n, pow(2, item["k_int"], n)) for item in schedule]
def shared(n):
    wanted = {item["j"] for item in schedule if item["kind"] == "power_pair"}
    state, saved = 2 % n, {}
    for j in range(1, max(wanted)+1):
        state = state*state % n
        if j in wanted:
            saved[j] = state
    answer = []
    for item in schedule:
        if item["kind"] == "ordinary":
            residue = pow(2, item["k_int"], n)
        else:
            z = saved[item["j"]]
            if item["sign"] == 1:
                residue = 2*z
                if residue >= n:
                    residue -= n
            else:
                residue = z//2 if z % 2 == 0 else (z+n)//2
        answer.append(classify(n, residue))
    return answer
records, total_online_seconds = [], 0.0
for fixture_index, fixture in enumerate(payload["moduli"]):
    n, reference = int(fixture["n"]), None
    times = {"baseline": [], "shared": []}
    for repeat in range(payload["repeats"]):
        order = [("baseline", baseline), ("shared", shared)]
        if (fixture_index+repeat) % 2:
            order.reverse()
        for name, routine in order:
            t = time.perf_counter()
            result = routine(n)
            elapsed = time.perf_counter()-t
            times[name].append(elapsed)
            total_online_seconds += elapsed
            if reference is None:
                reference = result
            else:
                assert result == reference
    records.append({"id": fixture["id"], "n": fixture["n"], "sha256": fixture["sha256"],
                    "timings_seconds": times,
                    "median_baseline_seconds": statistics.median(times["baseline"]),
                    "median_shared_seconds": statistics.median(times["shared"]),
                    "all_implementations_identical": True,
                    "results": [{"depth": item["label"], "residue": str(row[0]),
                                 "d_minus": str(row[1]), "d_plus": str(row[2]),
                                 "displacement": str(row[3]), "integer_signal": str(row[4]),
                                 "status": row[5]}
                                for item, row in zip(schedule, reference)]})
json.dump({"setup_seconds": setup_seconds,
           "positive_control": {"N": 35, "k": 6, "d_minus": 7, "d_plus": 5, "passed": True},
           "total_online_seconds_all_repeats": total_online_seconds,
           "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,
           "records": records}, sys.stdout)
'''
worker_begin = time.perf_counter()
completed = subprocess.run([sys.executable, "-I", "-c", WORKER],
                           input=json.dumps(blind_input), text=True, capture_output=True,
                           check=True, timeout=90)
worker_wall_seconds = time.perf_counter()-worker_begin
worker = json.loads(completed.stdout)
(ROOT / "blind_results.json").write_text(json.dumps(worker, indent=2) + "\n")

verification_begin = time.perf_counter()
residue_checks = forward_inverse_checks = 0
for record, witness in zip(worker["records"], witnesses):
    n, p, q = map(int, (witness["n"], witness["p"], witness["q"]))
    assert record["n"] == witness["n"]
    for item, result in zip(schedule, record["results"]):
        k, residue = int(item["k"]), int(result["residue"])
        assert residue % p == pow(2, k, p)
        assert residue % q == pow(2, k, q)
        dm, dp = int(result["d_minus"]), int(result["d_plus"])
        assert dm == math.gcd(residue-1, n) and dp == math.gcd(residue+1, n)
        for d in (dm, dp):
            if 1 < d < n:
                assert n % d == 0 and d in (p, q)
        residue_checks += 1
    k = (1 << 2048)+1
    pow2 = pow(2, k, 2*n)
    inverse_multiplier = pow((n+1)//2, k, n)
    for a in (2, n//3, n//2, n-2):
        raw = (pow2*a) % (2*n)
        output = min(raw, 2*n-raw)
        u = (inverse_multiplier*output) % n
        assert a in (u, n-u)
        assert math.gcd(output, n) == math.gcd(a, n)
        forward_inverse_checks += 1
verification_seconds = time.perf_counter()-verification_begin
baseline_total = sum(r["median_baseline_seconds"] for r in worker["records"])
shared_total = sum(r["median_shared_seconds"] for r in worker["records"])
status_counts = {s: sum(x["status"] == s for r in worker["records"] for x in r["results"])
                 for s in ["zero_signal", "trivial_collapse", "proper_divisor"]}
success_count = sum(any(x["status"] == "proper_divisor" for x in r["results"])
                    for r in worker["records"])
summary = {
    "author": "Dom the Developer", "protocol_sha256": protocol_hash,
    "environment": {"python": sys.version.split()[0], "cryptography": cryptography.__version__,
                    "openssl": backend.openssl_version_text(), "platform": platform.platform()},
    "sample_count": SAMPLE_COUNT, "depths_per_sample": len(schedule),
    "unique_n_depth_pairs": SAMPLE_COUNT*len(schedule),
    "repeated_evaluations_including_both_implementations": SAMPLE_COUNT*len(schedule)*REPEATS*2,
    "factor_recovery_count": success_count, "status_counts": status_counts,
    "all_fixtures_passed_shape_and_probable_prime_checks": True,
    "independent_residue_checks": residue_checks, "forward_inverse_checks": forward_inverse_checks,
    "all_baseline_and_shared_outputs_identical": True,
    "fixture_generation_seconds": generation_total,
    "fixture_prime_validation_seconds": prime_validation_total,
    "T_build_seconds": 0.0, "T_setup_seconds": worker["setup_seconds"],
    "T_online_baseline_sum_of_per_case_medians_seconds": baseline_total,
    "T_online_shared_sum_of_per_case_medians_seconds": shared_total,
    "T_online_all_repeats_seconds": worker["total_online_seconds_all_repeats"],
    "T_verify_seconds": verification_seconds, "S_index_bytes": 0,
    "S_peak_evaluator_process_rss_bytes": worker["peak_rss_bytes"],
    "worker_wall_seconds": worker_wall_seconds, "measured_speedup_ratio": baseline_total/shared_total,
    "experiment_wall_seconds_excluding_initial_imports": time.perf_counter()-RUN_START,
    "first_success_time": None if success_count == 0 else "see proper-divisor result",
    "primality_status": "Standard RSA generator plus independent SymPy probable-prime checks; no primality certificates.",
    "interpretation": "An evaluation speedup on this fixed schedule is not a factor-recovery speedup.",
}
dataset = {"protocol": protocol, "summary": summary, "fixtures": witnesses, "evaluation": worker}
(ROOT / "rsa2048_fold_results.json").write_text(json.dumps(dataset, indent=2) + "\n")
(ROOT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({"phase": "complete", "summary": summary}, indent=2), flush=True)
