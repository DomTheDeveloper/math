"""Replay progress estimates on archived synthetic traces using only Python 3.10+.

Usage: python3 forecast.py path/to/results
Supply a directory containing Cycles.csv, Progress.csv, and traces/*.out.
Each forecast is computed with data available by the cited checkpoint. The
model design is retrospective. No forecast changes the workload or runtime.
"""
import bisect
import csv
import math
from pathlib import Path
import re
import statistics
import sys


def read(path):
    with path.open(newline="") as f:
        return [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]


def write(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def project(history, target):
    """Use only the prefix. Edge count r, clock t, and incremental counts A,B,D."""
    r, t, a, b, d = history[-1]
    # Use the latest previously observed checkpoint at or before half the edge count.
    h, _, _, _, d0 = history[bisect.bisect_right(history, (r/2, float("inf"))) - 1]
    k = math.log((d + 0.5) / (d0 + 0.5)) / math.log(r / h)
    assert k > 0 and a + b + d < target
    lo, hi = 1., target / a
    for _ in range(55):
        x = (lo + hi) / 2
        if a*x + b*x*x + d*x**k < target:
            lo = x
        else:
            hi = x
    return k, r * hi


def load_batches(path):
    history = []
    target = None
    for u, v in zip(read(path/'Progress.csv'), read(path/'Cycles.csv'), strict=True):
        assert u['cycles'] == v['all_cycles'] and u['polynomials'] == v['polynomials']
        if target is None:
            target = u['matrix_target']
        assert target == u['matrix_target']
        a, s, c = v['smooth'], v['one_or_zero_cycles'], v['all_cycles']
        assert 0 <= a <= s <= c
        history.append((v['raw'], u['us']/1e6, a, s-a, c-s))
    return history, target


def workload(history, target):
    reports = []
    for i, (r, t, a, b, d) in enumerate(history):
        c = a + b + d
        if c >= target:
            break
        if 100*c < (len(reports) + 1) * target:
            continue
        k, estimate = project(history[:i+1], target)
        reports.append(dict(pct=len(reports)+1, clock_s=t, raw=r, cycles=c,
                            smooth=a, extra_one=b, extra_two=d, exponent=round(k, 6),
                            naive_raw=round(r*target/c, 3), projected_raw=round(estimate, 3)))
    assert c >= target and len(reports) == 99
    for row in reports:
        row["first_crossing_raw"] = r
        for name in ["naive", "projected"]:
            row[name + "_abs_pct_error"] = round(100 * abs(row[name + "_raw"]/r - 1), 5)
    return reports, r


def trace(path):
    # The solver prints rounded elapsed and forecast times in minutes and seconds.
    points = []
    for line in path.read_text().splitlines():
        m = re.match(r'# siqs (\d+)m(?: (\d+)s)? of est (\d+)m(?: (\d+)s)?\. (\d+)/(\d+) LP-free', line)
        if m:
            t, s, e, f, count, target = map(int, (v or 0 for v in m.groups()))
            points.append((60*t+s, 60*e+f, count/target))
        m = re.match(r'# siqs collection (\d+)m ([\d.]+)s \(target reached\)', line)
        if m:
            return points, 60*int(m[1])+float(m[2])
    raise ValueError('No recorded collection finish')


def interpolate(curve, x):
    i = bisect.bisect_left(curve, (x, 0.))
    a, b = curve[i-1]
    c, d = curve[i]
    return b + (d-b)*(x-a)/(c-a)


def forecast(path, history, target, crossing):
    prior, finish = trace(path/'traces/330.out')
    # Cross-input comparison uses a time fraction from the prior 330-bit run.
    time_curve = [(0., 0.)] + [(x, t/finish) for t, _, x in prior] + [(1., 1.)]
    # Only the later retry may use this same-input raw-work fraction.
    raw_curve = [(0., 0.)] + [(sum(row[2:])/target, row[0]/crossing) for row in history
                              if sum(row[2:]) < target] + [(1., 1.)]
    out = []
    for test in ['trial332m2', 'retry332']:
        points, actual = trace(path/f'traces/{test}.out')
        for t, e, x in points:
            candidates = {'proportional':t/x, 'logged':e, 'time_shape_330':t/interpolate(time_curve, x)}
            if test == 'retry332':
                candidates['prior_same_input_work'] = t/interpolate(raw_curve, x)
            for method, est in candidates.items():
                out.append(dict(run=test, clock_s=t, pct=round(100*x, 4), method=method,
                                predicted_total_s=round(est, 4), actual_total_s=actual,
                                abs_error_s=round(abs(est-actual), 4)))
    return out


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('data')
    h, target = load_batches(root)
    rows, crossing = workload(h, target)
    write(Path('workload.csv'), rows)
    for row in rows:
        if row['pct'] in (1, 5, 10, 25, 50, 75, 90):
            print(row)
    for first in (1, 10, 25):
        for method in ('naive', 'projected'):
            errors = [r[method+'_abs_pct_error'] for r in rows if r['pct']>=first]
            print(first, 'to 99% |', method, 'mean absolute raw-edge % error', round(statistics.mean(errors), 3))
    timings = forecast(root, h, target, crossing)
    write(Path('forecasts.csv'), timings)
    for run, method in sorted({(r['run'], r['method']) for r in timings}):
        errors = [r['abs_error_s'] for r in timings if (r['run'], r['method']) == (run, method)]
        print(run, method, len(errors), 'points | mean absolute error (s)', round(statistics.mean(errors), 3))
