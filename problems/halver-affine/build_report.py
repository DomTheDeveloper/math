#!/usr/bin/env python3
"""Build the expository report and chart from recorded validation and timing data.

Core solver and experiments require only the Python standard library.
This optional document builder additionally needs matplotlib, Pandoc, and
Tectonic. It does not rerun or alter the recorded experiments.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.ticker as ticker

    validation = json.loads((ROOT / 'results/validation.json').read_text())
    benchmark = json.loads((ROOT / 'results/benchmark.json').read_text())
    assert validation['passed']
    assert validation['core_sha256'] == sha(ROOT / 'halver.py')
    assert validation['validator_sha256'] == sha(ROOT / 'validate.py')
    for name, digest in benchmark['source_sha256'].items():
        assert digest == sha(ROOT / name), name
    assert all(row['satisfies_every_equation'] for row in benchmark['trials'])

    fig_dir = ROOT / 'figures'
    fig_dir.mkdir(exist_ok=True)
    rows = benchmark['summary']
    xs = [r['variables'] for r in rows]
    ys = [1000 * r['median_solve_seconds'] for r in rows]
    lower = [1000 * r['min_solve_seconds'] for r in rows]
    upper = [1000 * r['max_solve_seconds'] for r in rows]
    plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans'})
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout='constrained')
    ax.fill_between(xs, lower, upper, color='#36738c', alpha=.17, label='Observed min-max')
    ax.plot(xs, ys, 'o-', color='#185773', lw=1.8, ms=4, label='Median of three trials')
    ax.set_xscale('log', base=2)
    ax.set_yscale('log')
    ax.set_xticks([8, 32, 128, 512, 2048, 8192])
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, p: f'{int(x):,}'))
    ax.set_xlabel('Unknown binary variables d')
    ax.set_ylabel('Solve time (milliseconds, log scale)')
    ax.set_title('Dense affine systems: measured solve time', loc='left', fontsize=12, weight='bold')
    ax.grid(axis='both', which='major', color='#dce3e6', lw=.7)
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(frameon=False, loc='upper left', fontsize=9)
    fig.savefig(fig_dir / 'scaling.pdf')
    fig.savefig(fig_dir / 'scaling.png', dpi=180)
    plt.close(fig)

    vtable = ['| Variables | Nonempty affine states | State/equation transitions |', '|---:|---:|---:|']
    for r in validation['per_width']:
        vtable.append(f"| {r['width']} | {r['nonempty_affine_states']:,} | {r['state_equation_transitions']:,} |")
    totals = validation['totals']
    vtable.append(f"| **Total** | **{totals['nonempty_affine_states']:,}** | **{totals['state_equation_transitions']:,}** |")
    small_text = (
        'All checks passed. The independent closure census is:\n\n' + '\n'.join(vtable)
        + '\n\nThe suite checked 120,482 independent-step pairing witnesses, 634,876 directed '
          'candidate-to-partner checks, 144,044 extracted assignments, 23,562 contradictions '
          'and absorbing-state updates, and 23,562 redundant insertions. A separate test checked '
          'all 5,040 permutations of the seven-equation fixture and 24 malformed-input cases. '
          f"The recorded validation run took {validation['elapsed_seconds']:.3f} seconds. "
          'This is executable validation, not Lean or Coq kernel verification.'
    )

    btable = ['| Variables | Equations | Median solve (s) | Solve range (s) | Median total (s) |', '|---:|---:|---:|---:|---:|']
    for r in rows:
        btable.append(
            f"| {r['variables']:,} | {r['equations']:,} | {r['median_solve_seconds']:.6f} | "
            f"{r['min_solve_seconds']:.6f}-{r['max_solve_seconds']:.6f} | {r['median_measured_total_seconds']:.6f} |"
        )
    env = benchmark['environment']
    scaling_text = (
        'All 33 recorded systems had full column rank. Every recovered vector satisfied every '
        'original equation and matched the witness withheld by the harness. There were three '
        'trials at each of eleven widths; no sample was rejected or rerolled.\n\n'
        + '\n'.join(btable)
        + '\n\n![Median solve time with observed minimum and maximum over three trials. Dimensions '
          'count unknown binary variables.](figures/scaling.png)\n\n'
        + f"Environment: CPython {env['python'].split()[0]}, {env['cpu_model']}, Linux x86-64. "
          'The reference solver runs sequentially. Shared-host variability and the small number '
          'of repetitions limit timing conclusions. Solve time includes state creation, insertion '
          'of all equations, and extraction. Measured total additionally includes fixture generation, '
          'right-hand-side creation, input hashing, and verification. Interpreter startup, imports, '
          'and result serialization are excluded. Optional pairing certificates are disabled in these '
          'scaling runs and checked separately in the exhaustive small suite. Each column is summarized '
          'independently, so medians of phases need not sum to the median total.\n\n'
          'At 8,192 variables, the three solve times were 3.400201, 2.845952, and 2.960884 seconds. '
          'These are measurements of affine linear systems, not 8,192-bit integer factorizations. '
          'Raw seeds, ranks, input hashes, phase timings, and source hashes are retained in the accompanying data.'
    )

    template_path = ROOT / 'paper_template.md'
    if not template_path.exists():
        template_path.write_text((ROOT / 'THEORY.md').read_text())
    text = template_path.read_text()
    text = text.replace('<!-- ROOT: replace this paragraph with validated counts and runtime. -->\n', '')
    text = text.replace('<!-- ROOT: replace this paragraph with the benchmark table and measured scope. -->\n', '')
    text = text.replace('**Small-domain results:** [VALIDATION_COUNTS].', small_text)
    text = text.replace('**Scaling results:** [BENCHMARK_TABLE].', scaling_text)
    text = text.replace('generate \\(m=d+32\\) independent uniformly sampled coefficient rows',
                        'generate \\(m=d+32\\) coefficient rows by mutually independent uniform random draws')
    text = text.replace('The bound describes the random model;',
                        'The implementation uses deterministic seeded pseudorandom fixtures. The bound describes the ideal random model;')
    text = text.replace('accepting–rejecting', 'accepting-rejecting')
    text += (
        '\n## Reproducibility and publication status\n\n'
        'The accompanying repository contains the reference solver, independent validator, benchmark '
        'harness, raw JSON and CSV results, figure builder, and editable report sources. '
        'Core code and experiments use only the Python standard library. The benchmark runner '
        'requires Linux or Unix for process resource measurements. The optional report builder '
        'uses Matplotlib, Pandoc, and Tectonic.\n\n'
        'This is an expository technical note and reproducibility release. It reports standard '
        'linear-algebra results with an independently checked implementation. It is not represented '
        'as a peer-reviewed publication or a new general factoring method. Preparation included '
        'AI-assisted drafting and coding; mathematical proofs, finite executable checks, and timing '
        'measurements are distinguished throughout.\n'
    )
    assert '[VALIDATION_COUNTS]' not in text and '[BENCHMARK_TABLE]' not in text
    (ROOT / 'paper.md').write_text(text)

    body = text[text.index('## Abstract'):]
    latex_body = subprocess.run(
        ['pandoc', '--from=markdown+tex_math_single_backslash', '--to=latex',
         '--shift-heading-level-by=-1', '--wrap=none'],
        input=body, text=True, capture_output=True, check=True,
    ).stdout
    equal_column = r'>{\raggedleft\arraybackslash}p{(\columnwidth - 8\tabcolsep) * \real{0.2000}}'
    for weight in ('0.1300', '0.1300', '0.2100', '0.3200', '0.2100'):
        latex_body = latex_body.replace(equal_column, equal_column.replace('0.2000', weight), 1)
    latex_body = latex_body.replace(
        r'\includegraphics{figures/scaling.png}',
        r'\includegraphics[width=\linewidth]{figures/scaling.pdf}',
    )
    latex_body = latex_body.replace(
        r'\section{4. Conditional independence matters}',
        r'\Needspace{19\baselineskip}' + '\n' + r'\section{4. Conditional independence matters}',
    )
    latex_body = latex_body.replace(
        'All checks passed. The independent closure census is:',
        r'\Needspace{12\baselineskip}' + '\n' + 'All checks passed. The independent closure census is:',
    )
    latex_body = latex_body.replace(
        '\\begin{longtable}[]{@{}\n',
        r'\Needspace{16\baselineskip}' + '\n' + '\\begin{longtable}[]{@{}\n',
    )
    latex_body = latex_body.replace(
        r'\section{Reference}',
        r'\Needspace{8\baselineskip}' + '\n' + r'\section{Reference}',
    )
    header = r'''\documentclass[11pt,letterpaper]{article}
\usepackage[margin=0.9in,headheight=15pt]{geometry}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{booktabs,longtable,array,calc}
\usepackage{needspace}
\usepackage{graphicx}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage{hyperref}
\definecolor{inkblue}{HTML}{185773}
\hypersetup{colorlinks=true,urlcolor=inkblue,linkcolor=inkblue,pdftitle={Halver: Exact Candidate Reduction in Affine Binary Systems},pdfauthor={Dominic Aziz Dabish}}
\setcounter{secnumdepth}{0}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0.4em}
\setlength{\emergencystretch}{2em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\textsf{HALVER}}
\fancyhead[R]{\small\textsf{Affine binary systems}}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.3pt}
\title{\LARGE\bfseries Halver\\[0.25em]\Large Exact Candidate Reduction\\in Affine Binary Systems}
\author{Dominic Aziz Dabish\\\small Dom the Developer}
\date{December 19, 2026}
\begin{document}
\maketitle
\thispagestyle{fancy}
'''
    (ROOT / 'paper.tex').write_text(header + latex_body + '\n\\end{document}\n')
    subprocess.run(['tectonic', '-X', 'compile', 'paper.tex', '--keep-logs'], cwd=ROOT, check=True)
    (ROOT / 'Halver_Affine.pdf').write_bytes((ROOT / 'paper.pdf').read_bytes())
    print('Built paper.md, paper.tex, Halver_Affine.pdf, and figures/scaling.{pdf,png}')


if __name__ == '__main__':
    main()
