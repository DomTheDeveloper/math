#!/usr/bin/env python3
"""Check and illustrate the weighted geometric identity on a fixed toy range.

Dom the Developer. Uses bounded_sawtooth_index.py from this bundle.
The exact identity is general; this demonstrator supports only 0 <= X <= 4095.
No claim of a fast evaluator for unrestricted large integers is made.
"""

from bisect import bisect_right
import json
from math import isqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from bounded_sawtooth_index import build_index


MAX_X = 4095
HERE = Path(__file__).resolve().parent


def column_counts(x, primes):
    if not isinstance(x, int) or not 0 <= x <= MAX_X:
        raise ValueError("This fixed toy demonstration supports 0 <= X <= 4095")
    rows = []
    for s, p in enumerate(primes, 1):
        if p > isqrt(x):
            break
        r = bisect_right(primes, x // p)
        c3_r = r * (r - 1) * (r - 2) // 6
        c3_s = s * (s - 1) * (s - 2) // 6
        contribution = c3_r - c3_s + s * (r - s)
        rows.append({"smaller_prime": p, "smaller_rank": s,
                     "maximum_larger_rank": r, "weight": contribution})
    return rows


def weighted_count(x, primes):
    return sum(c["weight"] for c in column_counts(x, primes))


def verify():
    table = build_index(bits=12)
    running = 0
    previous = 0
    values = []
    for x in range(MAX_X + 1):
        current = weighted_count(x, table.primes)
        running += table.values[x]
        assert current == running, (x, current, running)
        assert current - previous == table.values[x], (x, current, previous)
        previous = current
        values.append(current)
    d = list(range(2, isqrt(119) + 1))
    delta = [119 // k - 118 // k for k in d]
    assert sum(delta) == 1 and d[delta.index(1)] == 7
    result = {
        "byline": "Dom the Developer",
        "identity": "I(N)=W(N)-W(N-1); W is the sum of global sawtooth labels under the prime-product boundary",
        "range": [0, MAX_X],
        "weighted_counts_checked": MAX_X + 1,
        "positive_integer_differences_checked": MAX_X,
        "valid_squarefree_semiprimes": table.valid_count,
        "mismatches": 0,
        "reference": "Independent prime-pair enumeration and cumulative sum from the bounded inverse table",
        "claim_scope": "Exact identity and finite verification; no large-input speed claim",
        "example": {
            "N": 119,
            "W_previous": weighted_count(118, table.primes),
            "W_current": weighted_count(119, table.primes),
            "index": table.index(119),
            "columns_previous": column_counts(118, table.primes),
            "columns_current": column_counts(119, table.primes),
            "divisor_indicator_columns": d,
            "divisor_indicator_values": delta,
        },
    }
    (HERE / "geometric_identity_checks.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return table, values, result


def draw(table, values, result):
    navy = "#17344d"
    teal = "#117d91"
    red = "#d34b43"
    gray = "#647b8c"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.labelcolor": navy, "text.color": navy,
                         "xtick.color": gray, "ytick.color": gray,
                         "svg.fonttype": "none"})
    fig = plt.figure(figsize=(16, 9), facecolor="#f5f8fb")
    fig.text(.065, .945, "AN EXACT GEOMETRIC IDENTITY", fontsize=26, weight="bold")
    fig.text(.065, .903, r"Move the prime-product boundary by one:  $I(N)=W(N)-W(N-1)$",
             fontsize=16, color=teal)

    ax = fig.add_axes([.07, .39, .415, .445], facecolor="white")
    primes = [p for p in table.primes if p <= 61]
    inside_x, inside_y, outside_x, outside_y = [], [], [], []
    for p in primes:
        if p > 11:
            break
        for q in primes:
            if q <= p or q > 61:
                continue
            if p * q <= 118:
                inside_x.append(p)
                inside_y.append(q)
            else:
                outside_x.append(p)
                outside_y.append(q)
    ax.scatter(outside_x, outside_y, s=20, color="#c9d5df", zorder=2)
    ax.scatter(inside_x, inside_y, s=28, color=teal, alpha=.8, zorder=3)
    xx = np.linspace(1.9, 11.5, 600)
    ax.plot(xx, 118 / xx, color="#8aa4b5", lw=2.4, ls="--")
    ax.plot(xx, 119 / xx, color=teal, lw=2.0)
    ax.fill_between(xx, 118 / xx, 119 / xx, color=red, alpha=.3)
    ax.scatter([7], [17], s=130, color=red, edgecolor="white", linewidth=1.8, zorder=5)
    ax.annotate("New point: (7, 17)\nIts sawtooth label is 19", (7, 17),
                xytext=(7.7, 31), fontsize=11, color=red,
                arrowprops={"arrowstyle":"->", "color":red, "lw":1.6})
    ax.text(8.3, 52, r"$xy=119$" + "\n" + r"$xy=118$",
            fontsize=14, color=teal, linespacing=1.7)
    ax.text(.03, .96, "Prime-coordinate grid", transform=ax.transAxes,
            va="top", fontsize=13, weight="bold")
    ax.set(xlim=(1.5, 11.5), ylim=(0, 64), xlabel="Smaller prime coordinate x",
           ylabel="Larger prime coordinate y")
    ax.set_xticks([2, 3, 5, 7, 11])
    ax.set_yticks([0, 10, 20, 30, 40, 50, 60])
    ax.grid(alpha=.12)
    for spine in ax.spines.values():
        spine.set_color("#d4dfe7")

    bx = fig.add_axes([.57, .39, .365, .445], facecolor="white")
    xs = list(range(112, 124))
    bx.step(xs, [values[x] for x in xs], where="post", color=teal, lw=2.6)
    bx.scatter([118, 119], [1061, 1080], color=red, s=65, zorder=5)
    bx.annotate("W(118) = 1061", (118, 1061), xytext=(113.3, 1022),
                fontsize=11, arrowprops={"arrowstyle":"->", "color":gray})
    bx.annotate("W(119) = 1080", (119, 1080), xytext=(119.25, 1140),
                fontsize=11, arrowprops={"arrowstyle":"->", "color":gray})
    bx.text(.04, .95, "Cumulative sum of index labels", transform=bx.transAxes,
            va="top", fontsize=13, weight="bold")
    bx.text(.05, .13, r"$1080-1061=\mathbf{19}$", transform=bx.transAxes,
            fontsize=23, color=red,
            bbox={"facecolor":"#fff5f0", "edgecolor":"none", "pad":9})
    bx.set(xlim=(112, 123), ylim=(900, 1320), xlabel="Product cutoff X",
           ylabel="Weighted lattice count W(X)")
    bx.set_xticks([112, 114, 116, 118, 119, 121, 123])
    bx.grid(alpha=.12)
    for spine in bx.spines.values():
        spine.set_color("#d4dfe7")

    fig.text(.07, .295, "WHOLE COLUMNS CAN BE SUMMED EXACTLY", fontsize=13, weight="bold")
    headers = ["Smaller prime", "2", "3", "5", "7", "Total"]
    rows = [headers, ["At X = 118", "696", "240", "101", "24", "1061"],
            ["At X = 119", "696", "240", "101", "43", "1080"],
            ["Change", "0", "0", "0", "+19", "+19"]]
    tx = fig.add_axes([.07, .10, .865, .17])
    tx.axis("off")
    tab = tx.table(cellText=rows, loc="center", cellLoc="center",
                   colWidths=[.25, .14, .14, .14, .14, .19], bbox=[0, 0, 1, 1])
    tab.auto_set_font_size(False)
    tab.set_fontsize(12)
    for (r, c), cell in tab.get_celld().items():
        cell.set_edgecolor("#e0e8ef")
        cell.set_facecolor("white" if r else "#e7f0f5")
        cell.set_text_props(color=navy, weight="bold" if r == 0 or c == 5 else "normal")
        if r == 3 and c in (4, 5):
            cell.set_facecolor("#fff0e9")
            cell.set_text_props(color=red, weight="bold")
    fig.text(.07, .051, "Exact identity; evaluating the full sum efficiently for arbitrary large N remains open here.",
             fontsize=10.5, color=gray)
    fig.text(.935, .022, "Dom the Developer", fontsize=10.5, color=gray, ha="right")
    for suffix in ("png", "svg"):
        fig.savefig(HERE / f"geometric_identity_119.{suffix}", dpi=180,
                    facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == "__main__":
    table, values, result = verify()
    draw(table, values, result)
    print(json.dumps({"mismatches":result["mismatches"],
                      "inputs_checked":result["weighted_counts_checked"],
                      "W118":result["example"]["W_previous"],
                      "W119":result["example"]["W_current"],
                      "index119":result["example"]["index"]}))
