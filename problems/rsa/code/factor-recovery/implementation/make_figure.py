#!/usr/bin/env python3
"""Reproduce the exact 2048-bit dyadic selector coverage figure.

Author: Dom the Developer

Only the recorded modulus N and the declared selector index cap determine the
plotted data. No factor values, primality witnesses, or factoring methods are
used. This figure describes evaluation coverage, not a factoring success rate.

Run this file with Python 3.10+ and Matplotlib installed. Paths are relative to
the script, so it can be called from any working directory.
"""

from __future__ import annotations

import hashlib
import json
from math import isqrt, nextafter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, NullLocator


HERE = Path(__file__).resolve().parent
RSA = HERE.parents[2]
SOURCE = RSA / "artifacts/factor-recovery/implementation/recorded-run.json"
DATA_PATH = RSA / "artifacts/factor-recovery/implementation/figure-data.json"
FIGURE_DIR = RSA / "papers/factor-recovery/figures"
CASE_LABEL = "2048_certified_semiprime_full_window"
STEM = "2048-selector-budget"

INK = "#183047"
CORAL = "#8B3F42"
TEAL = "#0F766E"
MUTED = "#546678"
GRID = "#DFE6EA"


def exact_data() -> dict:
    source_bytes = SOURCE.read_bytes()
    source = json.loads(source_bytes)
    matches = [case for case in source["cases"] if case["label"] == CASE_LABEL]
    assert len(matches) == 1, "expected exactly one named recorded case"
    result = matches[0]["result"]
    N = int(result["N"])
    B = isqrt(N)
    cap = int(result["plan"]["exact_index_limit"])
    assert N.bit_length() == 2048
    assert B == int(result["B"])
    assert B * B <= N < (B + 1) * (B + 1)
    assert cap == 20_000

    rows = []
    j = 0
    while (n := B >> j) > 1:
        rows.append({
            "j": j,
            "n": n,
            "bit_length": n.bit_length(),
            "evaluated": n <= cap,
        })
        j += 1
    evaluated = [row for row in rows if row["evaluated"]]
    symbolic = [row for row in rows if not row["evaluated"]]
    assert (len(rows), len(symbolic), len(evaluated)) == (1023, 1010, 13)
    assert result["dyadic"]["total_indices"] == len(rows)
    assert result["dyadic"]["skipped"] == len(symbolic)
    assert result["dyadic"]["evaluated"] == len(evaluated)
    assert [(r["j"], r["n"]) for r in evaluated] == [
        (int(r["j"]), int(r["n"])) for r in result["dyadic"]["rows"]
    ]

    return {
        "description": "Exact dyadic selector evaluation coverage; not a factoring success rate.",
        "author": "Dom the Developer",
        "provenance": {
            "source_relative_to_rsa": str(SOURCE.relative_to(RSA)),
            "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
            "source_created_utc": source["created_utc"],
            "case_label": CASE_LABEL,
            "derivation_inputs": ["case.result.N", "case.result.plan.exact_index_limit"],
            "known_factors_used": False,
        },
        "N": str(N),
        "input_bit_length": N.bit_length(),
        "B": str(B),
        "B_bit_length": B.bit_length(),
        "index_formula": "n_j = B >> j = floor(B / 2**j), while n_j > 1",
        "cap": cap,
        "coverage": {"total": len(rows), "symbolic": len(symbolic), "evaluated": len(evaluated)},
        "dyadic_j": [r["j"] for r in rows],
        "dyadic_bit_lengths": [r["bit_length"] for r in rows],
        "first_evaluated_index": evaluated[0]["j"],
        "tail_indices": rows[-23:],
    }


def render(data: dict) -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#B4C1CA",
        "axes.linewidth": 0.8,
        "svg.fonttype": "none",
        "svg.hashsalt": "factor-recovery-selector-coverage-v1",
        "pdf.fonttype": 42,
    })
    # Round upward by one float step so 4.1 inches renders as 820, not 819, pixels.
    fig = plt.figure(figsize=(10.6, nextafter(4.1, float("inf"))), facecolor="white")
    gridspec = fig.add_gridspec(1, 2, left=0.073, right=0.98, bottom=0.20, top=0.77, wspace=0.28)
    left = fig.add_subplot(gridspec[0, 0])
    right = fig.add_subplot(gridspec[0, 1])
    fig.text(0.073, 0.94, "2048-bit input: selector evaluation coverage", fontsize=15, weight="bold")
    fig.text(
        0.073, 0.875,
        r"$n_j=\lfloor B/2^j\rfloor$,  $B=\lfloor\sqrt{N}\rfloor$    |    Exact evaluation cap: $n_j\leq20{,}000$",
        fontsize=10, color=MUTED,
    )

    boundary = data["first_evaluated_index"]
    js = data["dyadic_j"]
    bit_lengths = data["dyadic_bit_lengths"]
    left.plot(js[:boundary], bit_lengths[:boundary], color=CORAL, linewidth=2.7, solid_capstyle="round")
    left.plot(js[boundary - 1:boundary + 1], bit_lengths[boundary - 1:boundary + 1], color=GRID, linewidth=1.2)
    left.plot(js[boundary:], bit_lengths[boundary:], color=TEAL, linewidth=4, solid_capstyle="round")
    left.set_title("A   Full dyadic chain", loc="left", fontsize=11.5, weight="bold", pad=10)
    left.set_xlabel("Dyadic index  j", labelpad=6)
    left.set_ylabel(r"Index bit length  $\mathrm{bitlength}(n_j)$", labelpad=8)
    left.set_xlim(-15, 1042)
    left.set_ylim(-16, 1050)
    left.set_xticks([0, 256, 512, 768, 1022])
    left.set_yticks([0, 256, 512, 768, 1024])
    left.grid(axis="y", color=GRID, linewidth=0.7)
    left.set_axisbelow(True)
    handles = [
        Line2D([], [], color=CORAL, linewidth=3, label="1,010 left symbolic"),
        Line2D([], [], color=TEAL, linewidth=3, label="13 evaluated exactly"),
    ]
    left.legend(handles=handles, loc="upper right", frameon=False, fontsize=9, handlelength=1.6, labelspacing=0.7)
    left.annotate(
        "13-term tail\nshown at right", xy=(1017, 7), xytext=(675, 130),
        color=TEAL, fontsize=9, ha="center", va="center",
        arrowprops={"arrowstyle": "-", "color": TEAL, "linewidth": 0.9,
                    "connectionstyle": "arc3,rad=0.12"},
    )

    tail = data["tail_indices"]
    right.plot([r["j"] for r in tail], [r["n"] for r in tail], color="#C8D3DA", linewidth=1.3, zorder=1)
    for evaluated, color in ((False, CORAL), (True, TEAL)):
        selected = [r for r in tail if r["evaluated"] == evaluated]
        right.scatter([r["j"] for r in selected], [r["n"] for r in selected],
                      s=25, color=color, edgecolors="white", linewidths=0.5, zorder=3)
    cap = data["cap"]
    right.axhline(cap, color=INK, linestyle=(0, (4, 3)), linewidth=1.1, zorder=2)
    right.text(1000.15, cap * 1.35, "cap = 20,000", fontsize=8.6, color=INK, va="bottom")
    right.set_yscale("log", base=2)
    right.set_title("B   Last 23 indices", loc="left", fontsize=11.5, weight="bold", pad=10)
    right.set_xlabel("Dyadic index  j", labelpad=6)
    right.set_ylabel(r"Actual index  $n_j$  (base-2 log scale)", labelpad=8)
    right.set_xlim(999.4, 1022.6)
    right.set_ylim(1.8, 2**25)
    right.set_xticks([1000, 1005, 1010, 1015, 1020, 1022])
    right.set_yticks([2**k for k in (2, 6, 10, 14, 18, 22)])
    right.yaxis.set_major_formatter(FuncFormatter(lambda value, pos: rf"$2^{{{int(value).bit_length()-1}}}$"))
    right.yaxis.set_minor_locator(NullLocator())
    right.grid(axis="y", color=GRID, linewidth=0.7)
    right.set_axisbelow(True)
    first = next(r for r in tail if r["evaluated"])
    right.annotate(
        f"first evaluated\nj = {first['j']:,};  n = {first['n']:,}",
        xy=(first["j"], first["n"]), xytext=(1014, 2**19),
        fontsize=8.5, color=TEAL, ha="left", va="center",
        arrowprops={"arrowstyle": "-", "color": TEAL, "linewidth": 0.9,
                    "connectionstyle": "arc3,rad=-0.10"},
    )
    fig.text(0.073, 0.055, "Coverage of selector evaluation, not a factoring success rate. All plotted values are derived from N and the index cap.",
             fontsize=9, color=MUTED)

    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    metadata = {"Title": "2048-bit selector evaluation coverage", "Author": "Dom the Developer",
                "Subject": "Exact dyadic-index data; not a factoring success rate"}
    fig.savefig(FIGURE_DIR / f"{STEM}.pdf", metadata={**metadata, "CreationDate": None, "ModDate": None})
    fig.savefig(FIGURE_DIR / f"{STEM}.svg", metadata={"Title": metadata["Title"], "Creator": "Dom the Developer", "Date": None})
    svg_path = FIGURE_DIR / f"{STEM}.svg"
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text().splitlines()) + "\n")
    fig.savefig(FIGURE_DIR / f"{STEM}.png", dpi=200, metadata={"Title": metadata["Title"], "Author": "Dom the Developer"})
    plt.close(fig)


def main() -> None:
    data = exact_data()
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    render(data)
    print(json.dumps({"coverage": data["coverage"], "figure_stem": str((FIGURE_DIR / STEM).relative_to(RSA)),
                      "data": str(DATA_PATH.relative_to(RSA))}, indent=2))


if __name__ == "__main__":
    main()
