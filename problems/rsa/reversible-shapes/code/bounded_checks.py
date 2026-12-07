"""Fixed small-input audit of geometric identities.

Author: Dom the Developer.
This script accepts no target number or input-limit argument. It reproduces
the already disclosed N <= 2000 experiment and four fixed toy landscapes.
It is not a factor-location algorithm or a cryptographic benchmark.
"""
from array import array
from fractions import Fraction
from pathlib import Path
from math import isqrt, sqrt, sin, cos, pi
import hashlib
import json
import platform
import sys
import time
import tracemalloc

import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'artifacts' / 'geometric-checks.json'
OUTPUT = ROOT.parent / 'artifacts' / 'followup'
FIGURES = ROOT.parent / 'figures'
LIMIT = 2000
EXPECTED_CASES = 396
LANDSCAPES = (77, 143, 221, 437)
GRIDS = (4097, 16385, 65537)


def run():
    tracemalloc.start()
    stamp = time.perf_counter()
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    rows = source['rows']
    assert source['N_limit'] == LIMIT
    assert len(rows) == EXPECTED_CASES
    assert all(15 <= row['N'] <= LIMIT for row in rows)
    assert all(row['N'] == row['p'] * row['q'] and row['p'] > row['q'] >= 3
               and row['p'] % 2 == row['q'] % 2 == 1 for row in rows)
    setup = time.perf_counter() - stamp

    # Same exact coefficient calculation as in the original small experiment.
    stamp = time.perf_counter()
    support = [(0, 1)] + [(a * a, 2) for a in range(1, isqrt(LIMIT) + 1)]
    counts = [0] * (LIMIT + 1)
    counts[0] = 1
    updates = 0
    for _ in range(4):
        next_counts = [0] * (LIMIT + 1)
        for degree, coefficient in enumerate(counts):
            if not coefficient:
                continue
            for square, weight in support:
                if degree + square > LIMIT:
                    break
                next_counts[degree + square] += coefficient * weight
                updates += 1
        counts = next_counts
    index = array('Q', counts)
    build = time.perf_counter() - stamp

    # Online work is only a lookup and the already stated count-to-sum identity.
    online_times = []
    observations = []
    for row in rows:
        stamp = time.perf_counter()
        observed_count = int(index[row['N']])
        sum_from_count = observed_count // 8 - row['N'] - 1
        online_times.append(time.perf_counter() - stamp)
        observations.append((observed_count, sum_from_count))

    verification_times = []
    checks = []
    for row, (observed_count, observed_sum) in zip(rows, observations):
        stamp = time.perf_counter()
        p, q, n = row['p'], row['q'], row['N']
        s, d = p + q, p - q
        u, w = Fraction(d, s), Fraction(2, s)
        checks.append({
            'count_matches_original': observed_count == row['r4_by_independent_coefficient_count'],
            'count_matches_identity': observed_count == 8 * (p + 1) * (q + 1),
            'sum_matches_witness': observed_sum == s,
            'cone_identity': s * s - d * d == 4 * n,
            'rational_ellipse_identity': u * u + n * w * w == 1,
            'rational_ellipse_decodes_supplied_point': (1 + u) / w == p and (1 - u) / w == q,
            'count_multiple_of_32': observed_count % 32 == 0,
        })
        verification_times.append(time.perf_counter() - stamp)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    baseline = []
    for row, (observed_count, _) in zip(rows, observations):
        p, q, n = row['p'], row['q'], row['N']
        s, d = p + q, p - q
        # Stable expression avoids cancellation in S - 2 sqrt(N).
        deficit = 8 * d * d / (s + 2 * sqrt(n))
        baseline.append({
            'N': n, 'p': p, 'q': q, 'bits': n.bit_length(),
            'factor_gap': d, 'factor_ratio': p / q,
            'exact_count': observed_count,
            'baseline_count_float': 8 * (n + 1 + 2 * sqrt(n)),
            'absolute_deficit_float': deficit,
            'relative_deficit_float': deficit / observed_count,
            'certified_deficit_below_16': d * d < 4 * s - 4,
        })

    landscape_results = []
    for n in LANDSCAPES:
        witness = next(row for row in rows if row['N'] == n)
        root = sqrt(n)
        grid_results = []
        for points in GRIDS:
            ts = np.linspace(2.0, root, points, dtype=np.float64)
            values = np.sin(np.pi * ts) ** 2 + np.sin(np.pi * n / ts) ** 2
            mask = (values[1:-1] < values[:-2]) & (values[1:-1] < values[2:])
            grid_results.append({
                'grid_points': points,
                'grid_spacing': float(ts[1] - ts[0]),
                'strict_interior_grid_minima': int(np.count_nonzero(mask)),
            })
        landscape_results.append({
            'N': n, 'known_p': witness['p'], 'known_q': witness['q'],
            'grid_results': grid_results,
            'balanced_point': root,
            'energy_at_balanced_point_float': 2 * sin(pi * root) ** 2,
            'second_derivative_at_balanced_point_float':
                4 * pi * pi * cos(2 * pi * root) + 2 * pi / root * sin(2 * pi * root),
            'energy_at_known_q_float': sin(pi * witness['q']) ** 2 + sin(pi * witness['p']) ** 2,
        })

    passed = sum(item['certified_deficit_below_16'] for item in baseline)
    by_bits = []
    for bits in sorted(set(item['bits'] for item in baseline)):
        group = [item for item in baseline if item['bits'] == bits]
        by_bits.append({'bits': bits, 'cases': len(group),
                        'baseline_deficit_below_16': sum(item['certified_deficit_below_16'] for item in group)})
    by_ratio = []
    for low, high, label in ((1, 2, '1 <= p/q < 2'), (2, 4, '2 <= p/q < 4'),
                             (4, 16, '4 <= p/q < 16'), (16, float('inf'), 'p/q >= 16')):
        group = [item for item in baseline if low <= item['factor_ratio'] < high]
        by_ratio.append({'ratio_range': label, 'cases': len(group),
                         'baseline_deficit_below_16': sum(item['certified_deficit_below_16'] for item in group)})

    result = {
        'title': 'Fixed small-input geometry audit', 'author': 'Dom the Developer',
        'scope': 'Known distinct odd prime pairs with N <= 2000 and four named toy energy landscapes. No factor-location algorithm; no cryptographic targets; no scaling claim.',
        'source_file': 'artifacts/geometric-checks.json',
        'source_sha256': hashlib.sha256(source_bytes).hexdigest(),
        'environment': {'python': sys.version, 'platform': platform.platform(), 'numpy': np.__version__},
        'limits': {'N_max': LIMIT, 'cases': EXPECTED_CASES, 'landscape_N': LANDSCAPES, 'grid_points': GRIDS},
        'identity_checks': {name: {'passed': sum(item[name] for item in checks), 'total': len(checks)} for name in checks[0]},
        'baseline_summary': {'formula': 'Rhat = 8(N + 1 + 2 sqrt(N))',
             'exact_deficit_formula': '8(p + q - 2 sqrt(N)) = 8(p - q)^2 / (p + q + 2 sqrt(N))',
             'exact_threshold_test': '(p - q)^2 < 4(p + q) - 4',
             'threshold_below_16_cases': passed, 'total_cases': len(baseline),
             'smallest_deficit_case': min(baseline, key=lambda a: a['absolute_deficit_float']),
             'largest_deficit_case': max(baseline, key=lambda a: a['absolute_deficit_float']),
             'by_bits': by_bits, 'by_ratio': by_ratio},
        'cost_record': {
             'answer_definition': 'A count-and-sum query: retrieve R4(N) from the precomputed finite index and evaluate R4(N)/8-N-1. No unknown factor is located by this experiment.',
             'timing_scope': 'Single CPython run with tracemalloc enabled during setup/build/online/verification. Excludes imports, landscape analysis, serialization and plotting. Small timings include clock and interpreter overhead; not a hardware-comparable benchmark.',
             'T_setup_seconds': setup, 'T_build_seconds': build,
             'T_online_seconds_total': sum(online_times), 'T_verify_seconds_total': sum(verification_times),
             'queries': len(rows),
             'first_answer_accounted_seconds': setup + build + online_times[0] + verification_times[0],
             'amortized_accounted_seconds_per_query': (setup + build + sum(online_times) + sum(verification_times)) / len(rows),
             'S_index_payload_bytes': len(index) * index.itemsize,
             'S_index_definition': 'Payload of the final unsigned 64-bit coefficient array for all integers 0 through 2000; Python container overhead is excluded.',
             'S_peak_traced_python_bytes': peak,
             'S_peak_definition': 'Peak Python allocation bytes reported by tracemalloc after imports through verification. Includes parsed witness data and working arrays; not process RSS.',
             'coefficient_addition_updates': updates,
             'parametric_build_upper_bound': 'If this exact dense procedure were run through a variable limit B, it uses O(B^(3/2)) coefficient updates and O(B) integer slots. B = 2000 is fixed in this executable.',
             'precomputation_warning': 'The index covers every integer up to B. Fast queries do not imply fast first answers or polynomial space in log(B).'},
        'landscapes': landscape_results,
        'landscape_caveat': 'Counts are strict local minima of sampled double-precision values at the stated grid resolution, excluding endpoints. Agreement across grids is not a certified count of all continuous stationary points.',
        'baseline_cases': baseline,
    }
    assert all(all(item.values()) for item in checks)
    (OUTPUT / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
    return result


def render_baseline(result):
    """Render observations already in the fixed audit; no extra inputs."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    rows = result['baseline_cases']
    bg, fg, muted = '#f6f7fb', '#18243a', '#56647a'
    fig, ax = plt.subplots(figsize=(9.5, 6.5))
    fig.set_facecolor(bg)
    ax.set_facecolor(bg)
    fig.subplots_adjust(left=.12, right=.96, top=.78, bottom=.17)
    fig.suptitle('Error of a smooth sphere-count baseline', x=.08, y=.95,
                 ha='left', fontsize=21, color=fg, weight='medium')
    fig.text(.08, .875, '396 known semiprimes, N <= 2,000  |  36 meet the strict error threshold',
             fontsize=12, color=muted)
    ax.scatter([r['factor_gap'] for r in rows],
               [r['absolute_deficit_float'] for r in rows],
               color='#2468d7', s=24, alpha=.72, linewidths=0, zorder=3)
    ax.axhline(16, color='#d87419', lw=1.7, zorder=2)
    ax.text(40, 22, 'Required: absolute error below 16', fontsize=12, color=fg)
    ax.set_xscale('log'); ax.set_yscale('log')
    ax.set_xlim(1.7, 800); ax.set_ylim(.13, 7500)
    ax.set_xlabel('Known factor gap p - q (log scale)', fontsize=13, color=fg)
    ax.set_ylabel('Absolute deficit in the sphere count (log scale)', fontsize=13, color=fg)
    ax.grid(which='major', color='#dce2ed', linewidth=.8)
    ax.spines[['top', 'right']].set_visible(False)
    ax.spines[['left', 'bottom']].set_color('#dce2ed')
    ax.tick_params(colors=muted, labelsize=12)
    fig.text(.08, .06, r'Baseline: $8(N+1+2\sqrt{N})$     Exact deficit: $8(p-q)^2/(p+q+2\sqrt{N})$',
             fontsize=13, color=muted)
    fig.savefig(FIGURES / 'baseline-error.png', dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    result = run()
    render_baseline(result)
    print(json.dumps({
        'identities': result['identity_checks'],
        'baseline': {k: v for k, v in result['baseline_summary'].items() if k != 'largest_deficit_case'},
        'largest_deficit_case': result['baseline_summary']['largest_deficit_case'],
        'landscapes': result['landscapes'], 'cost_record': result['cost_record'],
    }, indent=2))
