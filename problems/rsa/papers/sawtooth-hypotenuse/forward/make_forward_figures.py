#!/usr/bin/env python3
"""Fixed supplied-fixture figures for Selecting the Sawtooth.

By Dom the Developer, December 7, 2026.
No arguments, arbitrary-input factor solver, or timing benchmark.
Exact illustration data use integers and Fraction; curves use plotting floats.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
BYLINE = 'Dom the Developer'
DATE = 'December 7, 2026'
N, P, Q, B, HGT, E = 91, 13, 7, 3, 65, 195
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
RANK = {q: j for j, q in enumerate(PRIMES, 1)}
RHO_PRIMES = (2, 3, 5, 7, 11)
COL = {
    'ink': '#17314e', 'muted': '#63788c', 'blue': '#2576c7',
    'purple': '#8656c2', 'orange': '#d4770b', 'green': '#16894f',
    'red': '#bf4545', 'grid': '#e3ebf2', 'slate': '#526779',
}
BOX = {'facecolor': 'white', 'edgecolor': 'none', 'alpha': .96, 'pad': 2.2}
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 12.2,
    'axes.titlesize': 14.2, 'axes.titleweight': 'semibold',
    'axes.labelsize': 12.2, 'text.color': COL['ink'],
    'axes.labelcolor': COL['ink'], 'axes.edgecolor': '#b5c4d2',
    'axes.spines.top': False, 'axes.spines.right': False,
    'xtick.color': COL['muted'], 'ytick.color': COL['muted'],
    'xtick.labelsize': 11.2, 'ytick.labelsize': 11.2,
    'grid.color': COL['grid'], 'grid.linewidth': .7,
    'pdf.fonttype': 42, 'ps.fonttype': 42,
})


def exact(value):
    value = F(value)
    return value.numerator if value.denominator == 1 else str(value)


def canvas(title, subtitle):
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 6.8))
    fig.subplots_adjust(left=.075, right=.97, top=.815, bottom=.19, wspace=.28)
    fig.text(.075, .953, title, fontsize=18.5, weight='bold')
    fig.text(.075, .904, subtitle, fontsize=12.8, color=COL['slate'])
    for ax in axes:
        ax.grid(True, zorder=0)
        ax.set_axisbelow(True)
    return fig, axes


def footer(fig, line1, line2):
    fig.text(.075, .065, line1, fontsize=10.6, color=COL['muted'])
    fig.text(.075, .025, line2, fontsize=10.6, color=COL['muted'])


def save(fig, stem, title):
    metadata = {
        'Title': title, 'Author': BYLINE,
        'Subject': 'Selecting the Sawtooth: exact statements and supplied toy illustrations',
        'Creator': 'Selecting the Sawtooth figure source',
        'CreationDate': None, 'ModDate': None,
    }
    fig.savefig(OUT / f'{stem}.pdf', facecolor='white', metadata=metadata)
    fig.savefig(OUT / f'{stem}.png', dpi=210, facecolor='white',
                metadata={'Title': title, 'Author': BYLINE})
    plt.close(fig)


def normalized_rows():
    rows = []
    for q in PRIMES[1:]:
        b = RANK[q] - 1
        mu = F(b*(q-2), q)
        assert b-1 < mu < b and mu.denominator == q
        rows.append({'q': q, 'b': b, 'mu': exact(mu),
                     'reduced_denominator': mu.denominator})
    return rows


def area_precision():
    fig, (ax, bx) = canvas(
        'NORMALIZED AREA AND CERTIFIED ACCURACY',
        'A smaller-prime denominator, and an area interval that retains the supplied odd prime',
    )
    ax.set_title('A. The normalized area lies in one rank band', loc='left', pad=13)
    xx = np.linspace(.65, 8.35, 300)
    ax.fill_between(xx, xx-1, xx, color=COL['orange'], alpha=.11, zorder=1)
    ax.plot(xx, xx, color=COL['orange'], lw=1.25, ls=(0, (4, 3)))
    ax.plot(xx, xx-1, color=COL['orange'], lw=1.25, ls=(0, (4, 3)))
    rows = normalized_rows()
    bases = [r['b'] for r in rows]
    mus = [float(F(r['mu'])) for r in rows]
    ax.plot(bases, mus, color=COL['blue'], lw=1.6, alpha=.65, zorder=3)
    ax.scatter(bases, mus, s=48, c=COL['blue'], edgecolors='white', linewidths=.8, zorder=4)
    for row, mu in zip(rows, mus):
        ax.annotate(f"q={row['q']}", (row['b'], mu), xytext=(0, 10),
                    textcoords='offset points', ha='center', fontsize=10.8,
                    color=COL['ink'])
    ax.text(.08, .88, r'$\mu=E/N=b-2b/q$', transform=ax.transAxes,
            fontsize=15, color=COL['blue'])
    ax.text(.08, .78, r'$\lceil\mu\rceil=b$', transform=ax.transAxes,
            fontsize=14, color=COL['green'])
    ax.text(.08, .68, 'Reduced denominator = q', transform=ax.transAxes,
            fontsize=11.7, color=COL['slate'])
    ax.text(7.55, 8.0, r'$\mu=b$', color=COL['orange'], fontsize=11.3,
            rotation=0, bbox=BOX)
    ax.text(6.65, 5.15, r'$\mu=b-1$', color=COL['orange'], fontsize=11.3,
            bbox=BOX)
    ax.set(xlim=(.55, 8.55), ylim=(-.1, 8.6), xticks=range(1, 9),
           yticks=range(0, 9), xlabel=r'Horizontal base $b=\pi(q)-1$',
           ylabel=r'Normalized selected area $\mu=E/N$')

    bx.set_title('B. A certified open area window at N = 91', loc='left', pad=13)
    bx.axvspan(189, 201, color=COL['green'], alpha=.07, zorder=1)
    bx.axhspan(12, 14, color=COL['green'], alpha=.07, zorder=1)
    bx.axhline(13, color=COL['green'], lw=1.15, ls=(0, (3, 3)))
    for bound in (189, 201):
        bx.axvline(bound, color=COL['orange'], lw=1.2, ls=(0, (4, 3)))
    for bound in (12, 14):
        bx.axhline(bound, color=COL['orange'], lw=1.2, ls=(0, (4, 3)))
    xx = np.linspace(185.5, 204.5, 200)
    bx.plot(xx, (273-xx)/6, color=COL['blue'], lw=1.65, alpha=.55)
    inside = np.linspace(189, 201, 120)
    bx.plot(inside, (273-inside)/6, color=COL['green'], lw=2.6, zorder=3)
    bx.scatter([189, 201], [14, 12], s=65, facecolors='white',
               edgecolors=COL['orange'], linewidths=1.8, zorder=5)
    bx.scatter([190, 200], [83/6, 73/6], c=COL['orange'], s=54, zorder=6)
    bx.scatter([195], [13], c=COL['green'], marker='*', s=175,
               edgecolors='white', linewidths=.7, zorder=7)
    bx.annotate(r'$190\mapsto83/6$', (190, 83/6), xytext=(186.4, 14.43),
                fontsize=11.2, color=COL['orange'],
                arrowprops={'arrowstyle': '-', 'color': COL['orange'], 'lw': .9})
    bx.annotate(r'$195\mapsto13$', (195, 13), xytext=(196.1, 13.53),
                fontsize=11.2, color=COL['green'],
                arrowprops={'arrowstyle': '-', 'color': COL['green'], 'lw': .9})
    bx.annotate(r'$200\mapsto73/6$', (200, 73/6), xytext=(196.0, 11.37),
                fontsize=11.2, color=COL['orange'],
                arrowprops={'arrowstyle': '-', 'color': COL['orange'], 'lw': .9})
    bx.text(.52, .93, r'$\widetilde p=(273-\widehat E)/6$',
            transform=bx.transAxes, fontsize=13.2, ha='center', bbox=BOX)
    bx.text(.04, .38, 'Nearest odd integer\nthroughout the window: 13',
            transform=bx.transAxes, fontsize=11.1, color=COL['green'], bbox=BOX)
    bx.set(xlim=(185.5, 204.5), ylim=(11.0, 15.0),
           xticks=(186, 189, 195, 201, 204), yticks=(11, 12, 13, 14, 15),
           xlabel=r'Supplied area estimate $\widehat E$',
           ylabel=r'Induced estimate $\widetilde p$')
    footer(
        fig,
        r'Supplied toy fixture: $91=13\cdot7$, $b=3$, $h=65$, $E=195$.  The open guarantee is $189<\widehat E<201$.',
        'By Dom the Developer · December 7, 2026. The target measurements are supplied; no fast N-only evaluator is illustrated.',
    )
    save(fig, 'area_precision', 'Normalized area bands and certified area accuracy')


def rho_91(z):
    """Plotting interpolation on the fixed supplied primes 2,3,5,7,11."""
    z = np.asarray(z, dtype=float)
    if np.any(z < 2-1e-10) or np.any(z > 11+1e-10):
        raise ValueError('This illustration only interpolates the fixed toy interval [2,11].')
    out = np.full_like(z, np.nan)
    for j, (lo, hi) in enumerate(zip(RHO_PRIMES, RHO_PRIMES[1:]), 1):
        mask = (z >= lo-1e-10) & (z <= hi+1e-10)
        out[mask] = j + (z[mask]-lo)/(hi-lo)
    assert np.isfinite(out).all()
    return out


def candidate_91(x):
    x = np.asarray(x, dtype=float)
    if np.any(x < math.sqrt(91)-1e-10) or np.any(x > 91/2+1e-10):
        raise ValueError('This is only the fixed N=91 illustration domain.')
    return (91-2*x)*(rho_91(91/x)-1)


def candidate_curve():
    fig, (ax, bx) = canvas(
        'A CANDIDATE CURVE CAN BE MONOTONE WITHOUT BEING A SELECTOR',
        r'Fixed toy interpolation: $C_{91}(x)=(91-2x)\,[\rho(91/x)-1]$ on $\sqrt{91}<x<91/2$',
    )
    ax.set_title('A. Decreasing curve; supplied target marked', loc='left', pad=13)
    knots = (math.sqrt(91), 13.0, 91/5, 91/3, 91/2)
    for lo, hi in zip(knots, knots[1:]):
        xx = np.linspace(lo, hi, 180)
        ax.plot(xx, candidate_91(xx), color=COL['blue'], lw=2.6, zorder=3)
    ax.axvline(13, color=COL['green'], lw=1.2, ls=(0, (4, 3)))
    ax.axhline(195, color=COL['green'], lw=1.1, ls=(0, (4, 3)), alpha=.65)
    ax.scatter([13], [195], s=165, marker='*', color=COL['green'],
               edgecolors='white', linewidths=.8, zorder=6)
    ax.scatter([91/5, 91/3], [546/5, 91/3], s=51, color=COL['orange'],
               edgecolors='white', linewidths=.7, zorder=5)
    lower_value = float(candidate_91(np.array([math.sqrt(91)]))[0])
    ax.scatter([math.sqrt(91), 91/2], [lower_value, 0],
               s=58, facecolors='white', edgecolors=COL['blue'], linewidths=1.6, zorder=5)
    ax.annotate(r'Supplied $(p,E)=(13,195)$', (13, 195), xytext=(18.3, 231),
                fontsize=11.7, color=COL['green'],
                arrowprops={'arrowstyle': '->', 'color': COL['green'], 'lw': 1.0})
    ax.annotate(r'$x=91/5,\ C=546/5$', (91/5, 546/5), xytext=(22.2, 146),
                fontsize=10.9, color=COL['orange'],
                arrowprops={'arrowstyle': '-', 'color': COL['orange'], 'lw': .9})
    ax.annotate(r'$x=91/3,\ C=91/3$', (91/3, 91/3), xytext=(27.8, 69),
                fontsize=10.9, color=COL['orange'],
                arrowprops={'arrowstyle': '-', 'color': COL['orange'], 'lw': .9})
    ax.text(.48, .96, r'$\rho$: interpolate prime ranks', transform=ax.transAxes,
            fontsize=11.2, color=COL['slate'])
    ax.text(.48, .89, 'at 2, 3, 5, 7, 11', transform=ax.transAxes,
            fontsize=11.2, color=COL['slate'])
    ax.set(xlim=(8.4, 46.5), ylim=(-10, 282),
           xticks=(10, 13, 20, 30, 40, 45.5),
           xlabel=r'Continuous candidate parameter $x$',
           ylabel=r'Candidate area $C_{91}(x)$')
    ax.set_xticklabels(['10', '13', '20', '30', '40', r'$91/2$'])

    bx.set_title('B. The derivative jumps downward at x = 13', loc='left', pad=13)
    left_x = np.linspace(11, 13, 180)
    right_x = np.linspace(13, 15.5, 180)
    left_d = -(91**2)/(4*left_x**2)-2.5
    right_d = -(91**2)/(2*right_x**2)+1
    bx.plot(left_x, left_d, color=COL['blue'], lw=2.5, label='Left derivative segment')
    bx.plot(right_x, right_d, color=COL['purple'], lw=2.5, label='Right derivative segment')
    bx.axvline(13, color=COL['orange'], lw=1.15, ls=(0, (4, 3)))
    bx.scatter([13], [-59/4], s=70, facecolors='white',
               edgecolors=COL['blue'], linewidths=1.9, zorder=5)
    bx.scatter([13], [-47/2], s=70, facecolors='white',
               edgecolors=COL['purple'], linewidths=1.9, zorder=5)
    bx.annotate(r"$C'_{91}(13^-)=-59/4$", (13, -59/4), xytext=(11.08, -12.75),
                fontsize=11.3, color=COL['blue'],
                arrowprops={'arrowstyle': '-', 'color': COL['blue'], 'lw': .9})
    bx.annotate(r"$C'_{91}(13^+)=-47/2$", (13, -47/2), xytext=(13.55, -25.0),
                fontsize=11.3, color=COL['purple'],
                arrowprops={'arrowstyle': '-', 'color': COL['purple'], 'lw': .9})
    bx.annotate('', (13.30, -47/2), (13.30, -59/4),
                arrowprops={'arrowstyle': '->', 'color': COL['orange'], 'lw': 1.6})
    bx.text(13.45, -18.7, r'Jump $=-35/4$', fontsize=11.7,
            color=COL['orange'], va='center', bbox=BOX)
    bx.legend(loc='upper right', fontsize=10.1, frameon=True, framealpha=.96,
              facecolor='white', edgecolor='none', bbox_to_anchor=(1.0, .84))
    bx.set(xlim=(10.9, 15.65), ylim=(-26.2, -11.8),
           xticks=(11, 12, 13, 14, 15), yticks=(-25, -22, -19, -16, -13),
           xlabel=r'Continuous candidate parameter $x$',
           ylabel=r'Segment derivative $C^{\prime}_{91}(x)$')
    footer(
        fig,
        'Each smooth piece is convex, but the downward derivative jump prevents global convexity. Open circles mark one-sided limits.',
        'By Dom the Developer · December 7, 2026. Target p=13 and area E=195 are supplied; the curve does not evaluate the target from N.',
    )
    save(fig, 'candidate_curve', 'Candidate area curve and its downward derivative jump')


def normalized_parabola():
    fig, (ax, bx) = canvas(
        'THE SAME NORMALIZED PARABOLA FOR EVERY SUPER TRIANGLE',
        r'$u=y/h,\quad F(u)=A(uh)/E=2u-u^2$ for $0\leq u\leq1$; the physical coordinate is $y=hu$',
    )
    ax.set_title('A. The normalized cumulative areas coincide', loc='left', pad=13)
    uu = np.linspace(0, 1, 300)
    ff = 2*uu-uu**2
    ax.plot(uu, ff, color=COL['blue'], lw=2.8, zorder=2)
    for points, color, marker in (
        ((.15, .45, .75), COL['green'], '^'),
        ((.25, .55, .85), COL['orange'], 'o'),
        ((.35, .65, .95), COL['purple'], 's'),
    ):
        uv = np.array(points)
        ax.scatter(uv, 2*uv-uv**2, c=color, marker=marker, s=54,
                   edgecolors='white', linewidths=.75, zorder=4)
    ax.scatter([1], [1], s=70, color=COL['blue'], edgecolors='white',
               linewidths=.8, zorder=5)
    ax.annotate('Quadratic vertex: (1, 1)', (1, 1), xytext=(.54, 1.16),
                fontsize=11.7, ha='center', color=COL['blue'],
                arrowprops={'arrowstyle': '->', 'color': COL['blue'], 'lw': 1})
    ax.text(.045, .82, r'$F(u)=2u-u^2$', transform=ax.transAxes,
            fontsize=15, color=COL['blue'])
    handles = [
        Line2D([], [], linestyle='none', marker='^', color=COL['green'],
               markersize=7, label=r'$N=15:\ (b,h)=(1,5)$'),
        Line2D([], [], linestyle='none', marker='o', color=COL['orange'],
               markersize=7, label=r'$N=91:\ (b,h)=(3,65)$'),
        Line2D([], [], linestyle='none', marker='s', color=COL['purple'],
               markersize=7, label=r'$N=143:\ (b,h)=(4,117)$'),
    ]
    ax.legend(handles=handles, loc='lower right', fontsize=10.6, frameon=True,
              facecolor='white', edgecolor='none', framealpha=.97)
    ax.set(xlim=(-.035, 1.035), ylim=(-.045, 1.245),
           xticks=(0, .25, .5, .75, 1), yticks=(0, .25, .5, .75, 1),
           xlabel=r'Normalized height $u=y/h$',
           ylabel=r'Normalized cumulative area $F(u)=A/E$')

    bx.set_title('B. Derivatives in the normalized coordinate', loc='left', pad=13)
    bx.axhline(0, color=COL['slate'], lw=.9, ls=(0, (3, 3)))
    bx.plot(uu, 2-2*uu, color=COL['blue'], lw=2.8)
    bx.plot(uu, np.full_like(uu, -2), color=COL['orange'], lw=2.8)
    bx.scatter([1], [0], s=66, color=COL['blue'], edgecolors='white',
               linewidths=.8, zorder=5)
    bx.text(.06, 2.22, r"$F'(u)=2-2u$", fontsize=14, color=COL['blue'])
    bx.text(.11, -1.68, r"$F''(u)=-2$", fontsize=14, color=COL['orange'])
    bx.annotate(r"$F'(1)=0$", (1, 0), xytext=(.55, .16), fontsize=12.3,
                color=COL['blue'],
                arrowprops={'arrowstyle': '->', 'color': COL['blue'], 'lw': 1})
    bx.set(xlim=(-.035, 1.035), ylim=(-2.6, 2.65),
           xticks=(0, .25, .5, .75, 1), yticks=(-2, -1, 0, 1, 2),
           xlabel=r'Normalized height $u$',
           ylabel=r'Derivatives with respect to $u$')
    footer(
        fig,
        r'Physical derivatives retain the scale: $A^{\prime}(y)=(E/h)F^{\prime}(y/h)$ and $A^{\prime\prime}(y)=(E/h^2)F^{\prime\prime}(y/h)$.',
        'By Dom the Developer · December 7, 2026. Only 0≤u≤1 is plotted. Knowing the normalized vertex does not supply the selected h.',
    )
    save(fig, 'normalized_parabola', 'Universal normalized cumulative-area parabola and derivatives')


def illustration_data():
    rows = normalized_rows()
    gaps = []
    for left, right in zip(rows, rows[1:]):
        gap = F(right['mu'])-F(left['mu'])
        assert gap >= F(13, 15)
        gaps.append({'from_q': left['q'], 'to_q': right['q'], 'gap': exact(gap)})
    area_samples = []
    for supplied in (190, 195, 200):
        induced = F(273-supplied, 6)
        assert 12 < induced < 14
        assert math.ceil(F(supplied, 91)) == 3
        area_samples.append({
            'supplied_area_estimate': supplied, 'ceiling_base': 3,
            'induced_prime_estimate': exact(induced),
            'nearest_odd_integer': 13, 'within_open_guarantee': True,
        })
    knot_data = []
    for q in RHO_PRIMES:
        x = F(91, q)
        b = RANK[q]-1
        area = (91-2*x)*b
        knot_data.append({
            'ratio_prime': q, 'x': exact(x), 'interpolated_base': b,
            'candidate_area': exact(area),
            'inside_open_domain': x*x > 91 and 2*x < 91,
            'supplied_target': q == 7,
        })
    left_limit, right_limit = F(-59, 4), F(-47, 2)
    assert right_limit-left_limit == F(-35, 4)
    fixtures = []
    grid = (F(0), F(1, 4), F(1, 2), F(3, 4), F(1))
    for p, q in ((5, 3), (13, 7), (13, 11)):
        n, b, h = p*q, RANK[q]-1, p*(q-2)
        e = b*h
        samples = []
        for u in grid:
            y = h*u
            accumulated = 2*b*y-F(b, h)*y*y
            normalized = 2*u-u*u
            assert accumulated/e == normalized
            samples.append({
                'u': exact(u), 'physical_y': exact(y),
                'physical_cumulative_area': exact(accumulated),
                'F': exact(normalized), 'F_prime': exact(2-2*u),
                'F_second': -2,
            })
        fixtures.append({
            'N': n, 'supplied_p': p, 'supplied_q': q,
            'b': b, 'h': h, 'E': e, 'samples': samples,
        })
    return {
        'title': 'Exact illustration data for normalized area and its candidate curve',
        'byline': BYLINE, 'manuscript_date': DATE,
        'scope': (
            'Fixed supplied toy inputs only. Rational labels and knot identities are exact. '
            'Plotting coordinates use ordinary floats. No N-only target evaluator, arbitrary-input '
            'factor solver, timing benchmark, or large-key experiment is included.'
        ),
        'normalized_area': {
            'rows': rows, 'successive_gaps': gaps,
            'proved_global_lower_gap': '13/15',
            'sharp_pair': [3, 5],
        },
        'area_precision_N91': {
            'N': N, 'supplied_p': P, 'supplied_q': Q, 'b': B, 'h': HGT, 'E': E,
            'open_area_interval': [189, 201], 'strict_error_bound': 6,
            'open_induced_prime_interval': [12, 14],
            'samples': area_samples,
        },
        'candidate_curve_N91': {
            'rank_interpolation_primes': list(RHO_PRIMES),
            'open_domain': ['sqrt(91)', '91/2'],
            'lower_endpoint_area': '(81*sqrt(91)+273)/4',
            'prime_ratio_knots': knot_data,
            'supplied_target_point': [13, 195],
            'derivative_at_13': 'undefined',
            'left_derivative_limit': exact(left_limit),
            'right_derivative_limit': exact(right_limit),
            'derivative_jump_right_minus_left': exact(right_limit-left_limit),
            'segment_curvature': 'positive on each open interpolation segment',
            'global_convexity': False,
        },
        'normalized_parabola': {
            'domain': [0, 1], 'F': '2*u-u^2', 'F_prime': '2-2*u',
            'F_second': -2, 'quadratic_vertex': [1, 1],
            'physical_coordinate': 'y=h*u',
            'all_normalized_fixtures_coincide': True,
            'supplied_fixtures': fixtures,
        },
        'figure_stems': ['area_precision', 'candidate_curve', 'normalized_parabola'],
        'all_exact_illustration_assertions_passed': True,
    }


def main():
    if len(sys.argv) != 1:
        raise ValueError('This fixed-fixture figure script accepts no arguments.')
    OUT.mkdir(exist_ok=True)
    data = illustration_data()
    (ROOT / 'illustration_data.json').write_text(
        json.dumps(data, indent=2)+'\n', encoding='utf-8')
    area_precision()
    candidate_curve()
    normalized_parabola()
    print('Wrote three vector PDFs, three PNG previews, and exact illustration_data.json.')


if __name__ == '__main__':
    main()
