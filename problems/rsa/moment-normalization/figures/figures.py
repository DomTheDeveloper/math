"""Publication figure from frozen, predeclared tiny-input records only.

Dom the Developer. This script accepts no arguments and performs no integration
or factor search. In a publication checkout it reads ../data/. In the research
layout it reads the sibling ../diagnostics/ folder. It writes profiles.pdf and
profiles.png beside this script.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


FIXED_INPUTS = (15, 35, 77, 143)
FIXED_COUNTS = (327, 325, 1296, 334)


def ratio(pair):
    return Fraction(*map(int, pair))


def outward_percent(value, direction):
    """Return integer hundredths of percent, rounded in the stated direction."""
    scaled = value * 10000
    if direction == "lower":
        return scaled.numerator // scaled.denominator
    if direction == "upper":
        return -((-scaled.numerator) // scaled.denominator)
    raise ValueError(direction)


def percent_label(hundredths, relation):
    return f"{relation}{hundredths // 100}.{hundredths % 100:02d}%"


def main():
    if len(sys.argv) != 1:
        raise SystemExit("Usage: python figures.py (no arguments)")
    output = Path(__file__).resolve().parent
    data = output.parent / "data"
    if not data.is_dir():
        data = output.parent / "diagnostics"
    checks = json.loads((data / "profile_exact_checks_results.json").read_text())
    original = json.loads((data / "bounded_centered_profiles_results.json").read_text())
    changed = json.loads((data / "cancellation_free_profiles_results.json").read_text())
    assert tuple(checks["fixed_inputs"]) == FIXED_INPUTS
    assert tuple(r["N"] for r in checks["summaries"]) == FIXED_INPUTS
    assert tuple(r["N"] for r in original["results"]) == FIXED_INPUTS
    assert tuple(r["N"] for r in changed["results"]) == FIXED_INPUTS
    counts = tuple(r["final_panels"] for r in original["results"])
    changed_counts = tuple(r["final_panels"] for r in changed["results"])
    assert counts == changed_counts == FIXED_COUNTS
    positive = [outward_percent(ratio(r["positive_energy_region_mass_fraction_lower"]), "lower")
                for r in checks["summaries"]]
    zero = [outward_percent(ratio(r["zero_retaining_region_mass_fraction_upper"]), "upper")
            for r in checks["summaries"]]

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8,
        "axes.titlesize": 9.2, "axes.labelsize": 8,
        "xtick.labelsize": 8, "ytick.labelsize": 7.5,
        "legend.fontsize": 7, "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.6, "savefig.facecolor": "white",
    })
    fig, axes = plt.subplots(1, 2, figsize=(6.7, 3.35),
                             gridspec_kw={"width_ratios": [1.12, 1]})
    fig.subplots_adjust(left=0.085, right=0.995, bottom=0.30, top=0.88,
                        wspace=0.35)
    x = list(range(len(FIXED_INPUTS)))
    width = 0.34
    left, right = axes
    blue, orange = "#176B9A", "#D99022"
    left.bar([v - width / 2 for v in x], [v / 100 for v in positive], width,
             color=blue, label="Positive-energy region: lower bound", zorder=3)
    left.bar([v + width / 2 for v in x], [v / 100 for v in zero], width,
             color=orange, label="Zero-retaining region: upper bound", zorder=3)
    for index, (lo, hi) in enumerate(zip(positive, zero)):
        left.text(index - width / 2, lo / 100 + 2.2, percent_label(lo, ">"),
                  ha="center", va="bottom", fontsize=6.7, color=blue)
        left.text(index + width / 2, hi / 100 + 2.2, percent_label(hi, "<"),
                  ha="center", va="bottom", fontsize=6.7, color="#895200")
    left.set_title("A  Mass-fraction bounds", loc="left", fontweight="bold", pad=8)
    left.set_ylabel("Fraction of total mass (%)")
    left.set_ylim(0, 111)
    left.set_yticks([0, 25, 50, 75, 100])
    left.legend(loc="upper left", bbox_to_anchor=(0, -0.29), frameon=False,
                borderaxespad=0, handlelength=1.1, labelspacing=0.7)

    right.bar([v - width / 2 for v in x], counts, width,
              color="#91A0AC", label="Original expression", zorder=3)
    right.bar([v + width / 2 for v in x], changed_counts, width,
              color=blue, label="Cancellation-free expression", zorder=3)
    for index, count in enumerate(counts):
        right.text(index, count + 27, f"{count:,}", ha="center", va="bottom", fontsize=7.4)
    right.set_title("B  Identical panel counts", loc="left", fontweight="bold", pad=8)
    right.set_ylabel("Final integration panels")
    right.set_ylim(0, 1530)
    right.set_yticks([0, 500, 1000, 1500])
    right.legend(loc="upper left", bbox_to_anchor=(0, -0.29),
                 frameon=False, borderaxespad=0,
                 handlelength=1.1, labelspacing=0.7)

    for ax in axes:
        ax.set_xticks(x, [str(n) for n in FIXED_INPUTS])
        ax.set_xlabel("Fixed input N")
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DBE1E5", linewidth=0.5)
        ax.tick_params(length=3, width=0.6)
    metadata = {
        "Title": "Positive energy and unchanged fixed integration work",
        "Author": "Dom the Developer",
        "Subject": "Four fixed tiny-input interval diagnostics; no runtime or scaling inference",
        "Creator": "Matplotlib", "CreationDate": None, "ModDate": None,
    }
    fig.savefig(output / "profiles.pdf", metadata=metadata)
    fig.savefig(output / "profiles.png", dpi=240)
    plt.close(fig)
    print(json.dumps({
        "fixed_inputs": list(FIXED_INPUTS), "panel_counts": list(counts),
        "positive_region_lower_percent_labels": [percent_label(v, ">") for v in positive],
        "zero_region_upper_percent_labels": [percent_label(v, "<") for v in zero],
        "figure_width_inches": 6.7,
        "outward_rounding": "Exact rational bounds rounded down for lower and up for upper, to 0.01 percentage point.",
        "runtime_or_scaling_claim": False,
    }, indent=2))


if __name__ == "__main__":
    main()
