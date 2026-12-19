#!/usr/bin/env python3
"""Reproducible scaling study for generic affine binary systems.

This benchmark generates dense random equations, not integer products or
cryptographic instances.  A generated witness determines a consistent RHS;
the solver receives only the coefficient rows and right-hand sides.  Samples
are never rerolled because of their rank or timing.  Pairing certificates are
not requested in this benchmark; validate.py checks them exhaustively on its
declared small domain.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import platform
import random
import resource
import statistics
import sys
import time
from pathlib import Path

from halver import AffineHalver


def cpu_model() -> str:
    path = Path('/proc/cpuinfo')
    if path.exists():
        for line in path.read_text().splitlines():
            if line.startswith('model name'):
                return line.split(':', 1)[1].strip()
    return platform.processor() or 'not reported'


def trial(width: int, extra_rows: int, seed: int, repeat: int) -> dict:
    overall_start = time.perf_counter_ns()
    rng = random.Random(seed)
    witness = rng.getrandbits(width)
    equation_count = width + extra_rows
    equations = []
    digest = hashlib.sha256()
    digest.update(width.to_bytes(8, 'little'))
    digest.update(equation_count.to_bytes(8, 'little'))
    row_bytes = (width + 7) // 8
    ones = 0
    for _ in range(equation_count):
        mask = rng.getrandbits(width)
        rhs = (mask & witness).bit_count() & 1
        equations.append((mask, rhs))
        digest.update(mask.to_bytes(row_bytes, 'little'))
        digest.update(bytes((rhs,)))
        ones += mask.bit_count()
    generated = time.perf_counter_ns()

    state = AffineHalver(width)
    statuses = {'independent': 0, 'redundant': 0, 'inconsistent': 0}
    for mask, rhs in equations:
        outcome = state.add(mask, rhs)
        statuses[outcome.status] += 1
    ingested = time.perf_counter_ns()
    answer = state.solution()
    extracted = time.perf_counter_ns()

    satisfies_every_equation = all(
        ((mask & answer).bit_count() & 1) == rhs for mask, rhs in equations
    )
    full_rank = state.rank == width
    matches_generated_witness = answer == witness
    assert state.is_consistent
    assert satisfies_every_equation
    assert statuses['independent'] == state.rank
    assert statuses['inconsistent'] == 0
    assert not full_rank or matches_generated_witness
    verified = time.perf_counter_ns()

    scale = 1e9
    return {
        'variables': width,
        'equations': equation_count,
        'repeat': repeat,
        'seed': seed,
        'input_sha256': digest.hexdigest(),
        'coefficient_density': ones / (width * equation_count),
        'rank': state.rank,
        'free_bits': width - state.rank,
        'independent_steps': statuses['independent'],
        'redundant_steps': statuses['redundant'],
        'inconsistent_steps': statuses['inconsistent'],
        'full_rank': full_rank,
        'satisfies_every_equation': satisfies_every_equation,
        'matches_generated_witness': matches_generated_witness,
        'generation_seconds': (generated - overall_start) / scale,
        'ingest_seconds': (ingested - generated) / scale,
        'extraction_seconds': (extracted - ingested) / scale,
        'solve_seconds': (extracted - generated) / scale,
        'verification_seconds': (verified - extracted) / scale,
        'measured_total_seconds': (verified - overall_start) / scale,
        'packed_input_payload_bytes': equation_count * (row_bytes + 1),
    }


def run(sizes: list[int], repeats: int, extra_rows: int, seed_base: int, out: Path) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    observations = []
    for width in sizes:
        for repeat in range(repeats):
            seed = seed_base + 1000003 * width + repeat
            row = trial(width, extra_rows, seed, repeat)
            observations.append(row)
            print(
                f"variables={width} repeat={repeat + 1}/{repeats} "
                f"rank={row['rank']} solve={row['solve_seconds']:.6f}s "
                f"total={row['measured_total_seconds']:.6f}s verified=true",
                flush=True,
            )

    summaries = []
    for width in sizes:
        group = [row for row in observations if row['variables'] == width]
        item = {'variables': width, 'equations': width + extra_rows, 'trials': len(group)}
        for field in ('generation_seconds', 'solve_seconds', 'verification_seconds', 'measured_total_seconds'):
            values = [row[field] for row in group]
            item['median_' + field] = statistics.median(values)
            item['min_' + field] = min(values)
            item['max_' + field] = max(values)
        item['full_rank_trials'] = sum(row['full_rank'] for row in group)
        item['verified_trials'] = sum(row['satisfies_every_equation'] for row in group)
        summaries.append(item)

    source_hashes = {
        name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
        for name in ('halver.py', 'benchmark.py')
    }
    result = {
        'schema_version': 1,
        'scope': 'Generic dense affine binary equations; not integer factorization.',
        'generation': 'm=d+extra_rows independent uniform random coefficient rows; a generated witness determines a consistent RHS. No rank or timing rejection.',
        'solver_input': 'Only width, coefficient masks, and RHS bits; the generated witness is not passed to AffineHalver.',
        'timing_scope': 'perf_counter_ns; generation includes fixture creation, RHS, input digest and density. Solve includes state creation, all insertions, and extraction. Verification is separate. Measured total includes these phases, excluding interpreter startup, imports and result serialization.',
        'certificate_scope': 'Optional pairing witnesses disabled in scaling timings; exhaustive small validation checks that feature separately.',
        'memory_scope': 'packed_input_payload_bytes is a serialized payload count, not Python process memory. peak_process_rss_kib is one cumulative process high-water measurement on Linux.',
        'environment': {
            'python': sys.version,
            'implementation': platform.python_implementation(),
            'platform': platform.platform(),
            'cpu_model': cpu_model(),
            'peak_process_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        },
        'parameters': {'sizes': sizes, 'repeats': repeats, 'extra_rows': extra_rows, 'seed_base': seed_base},
        'source_sha256': source_hashes,
        'trials': observations,
        'summary': summaries,
    }
    (out / 'benchmark.json').write_text(json.dumps(result, indent=2) + '\n')
    with (out / 'benchmark.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(observations[0]))
        writer.writeheader()
        writer.writerows(observations)
    with (out / 'benchmark_summary.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', nargs='+', type=int, default=[8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192])
    parser.add_argument('--repeats', type=int, default=3)
    parser.add_argument('--extra-rows', type=int, default=32)
    parser.add_argument('--seed-base', type=int, default=20261219)
    parser.add_argument('--output', type=Path, default=Path(__file__).parent / 'results')
    args = parser.parse_args()
    if any(width < 1 for width in args.sizes) or len(set(args.sizes)) != len(args.sizes):
        parser.error('sizes must be distinct positive integers')
    if args.repeats < 1 or args.extra_rows < 0:
        parser.error('repeats must be positive and extra-rows nonnegative')
    run(args.sizes, args.repeats, args.extra_rows, args.seed_base, args.output)


if __name__ == '__main__':
    main()
