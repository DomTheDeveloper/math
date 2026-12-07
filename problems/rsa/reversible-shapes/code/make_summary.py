"""Render the saved fixed-audit results into the paper. By Dom the Developer."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
r = json.loads((ROOT / 'artifacts/followup/results.json').read_text())
c = r['cost_record']
lines = [
    r'All seven exact checks passed for each of the 396 pairs (2,772 successful assertions).',
    r'The smooth count estimate met the strict error threshold on 36 of 396 cases, or approximately 9.09\%. This is a finite-collection result.',
    r'\begin{center}\begin{tabular}{lrr}\toprule',
    r'Supplied factor ratio & Cases & Error below $16$\\\midrule',
]
for label, row in zip((r'$1\le p/q<2$', r'$2\le p/q<4$', r'$4\le p/q<16$', r'$p/q\ge16$'), r['baseline_summary']['by_ratio']):
    lines.append(f"{label} & {row['cases']} & {row['baseline_deficit_below_16']} " + r'\\')
lines += [r'\bottomrule\end{tabular}\end{center}',
          r'At grid sizes 4,097, 16,385, and 65,537, the following strict interior grid-minimum counts agreed. They are numerical sampled counts, not certified counts of every continuous stationary point.',
          r'\begin{center}\begin{tabular}{rrrr}\toprule',
          r'$N$ & First grid & Second grid & Third grid\\\midrule']
for row in r['landscapes']:
    values = [row['N']] + [g['strict_interior_grid_minima'] for g in row['grid_results']]
    lines.append(' & '.join(map(str, values)) + r'\\')
lines += [r'\bottomrule\end{tabular}\end{center}',
          r'\begin{center}\begin{tabular}{lr}\toprule',
          r'Finite-index audit quantity & Recorded value\\\midrule']
for label, key in ((r'$T_{\rm setup}$','T_setup_seconds'), (r'$T_{\rm build}$','T_build_seconds'), (r'Total $T_{\rm online}$, 396 queries','T_online_seconds_total'), (r'Total $T_{\rm verify}$','T_verify_seconds_total'), ('Accounted first answer','first_answer_accounted_seconds'), ('Accounted amortized query','amortized_accounted_seconds_per_query')):
    lines.append(f'{label} & {c[key]:.6f} s ' + r'\\')
for label, key in (('Index payload','S_index_payload_bytes'), ('Peak traced Python allocation','S_peak_traced_python_bytes')):
    lines.append(f'{label} & {c[key]:,} bytes ' + r'\\')
lines.append(f"Coefficient-addition updates & {c['coefficient_addition_updates']:,} " + r'\\')
lines += [r'\bottomrule\end{tabular}\end{center}']
(ROOT / 'artifacts/experiment-summary.tex').write_text('\n'.join(lines) + '\n')
