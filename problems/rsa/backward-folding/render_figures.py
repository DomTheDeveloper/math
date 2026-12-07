"""Rebuild exact small-grid figures and recorded inverse timing charts.

Public byline: Dom the Developer.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
})
BLUE = "#245a80"
TEAL = "#287c70"
RED = "#a14655"
GOLD = "#b67d1f"


def save(fig, name):
    for extension in ("pdf", "svg", "png"):
        metadata = (
            {"Author": "Dom the Developer", "Creator": "Dom the Developer"}
            if extension == "pdf"
            else {"Creator": "Dom the Developer"}
        )
        fig.savefig(
            OUT / f"{name}.{extension}", dpi=200, bbox_inches="tight",
            metadata=metadata,
        )
    plt.close(fig)


def inverse_grid():
    n, depth, target = 35, 3, 2
    vertices = np.arange((1 << depth) + 1)
    x = vertices * n / (1 << depth)
    y = (vertices % 2) * n
    numerators = list(range(n + 1))
    outputs = [
        n - abs(n - (pow(2, depth, 2 * n) * a % (2 * n)))
        for a in numerators
    ]
    preimages = [a for a, output in zip(numerators, outputs) if output == target]
    assert preimages == [9, 26]
    fig, ax = plt.subplots(figsize=(8.4, 4.5))
    ax.plot(x, y, color=BLUE, lw=1.5, alpha=0.65, label="Continuous fold")
    ax.scatter(numerators, outputs, s=20, color=TEAL, zorder=3,
               label="Allowed integer-grid inputs")
    ax.axhline(target, color=GOLD, lw=1.4, ls="--", label="Target A = 2")
    ax.scatter(preimages, [target, target], s=85, facecolor="white",
               edgecolor=RED, linewidth=2, zorder=5)
    for a, horizontal in zip(preimages, (-2.8, 2.8)):
        ax.annotate(
            f"a = {a}", xy=(a, target), xytext=(a + horizontal, 10),
            color=RED, ha="center", fontweight="bold",
            arrowprops={"arrowstyle": "->", "color": RED, "lw": 1.1},
        )
    ax.set(xlim=(-0.7, 35.7), ylim=(-0.8, 37.5),
           xlabel="Starting numerator a", ylabel="Folded numerator F(a)")
    ax.set_title("Eight continuous branches; exactly two allowed preimages",
                 loc="left", pad=15)
    ax.grid(axis="y", alpha=0.16)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17),
              frameon=False, ncol=3, fontsize=9)
    fig.tight_layout()
    save(fig, "inverse-grid")


def obstruction():
    gaps = np.arange(1, 25)
    fig, axes = plt.subplots(2, 1, figsize=(8.4, 6.0), sharex=True)
    for ax, n, label in zip(
        axes, (35, 2047),
        ("N = 35 = 5 x 7: some gaps separate a prime",
         "N = 2047 = 23 x 89: equal orders prevent every separation"),
    ):
        minus = [gcd(pow(2, int(d), n) - 1, n) for d in gaps]
        plus = [gcd(pow(2, int(d), n) + 1, n) for d in gaps]
        ax.plot(gaps - 0.055, minus, "o-", ms=3.8, lw=1.0,
                color=BLUE, label=r"$\gcd(2^d-1,N)$")
        ax.plot(gaps + 0.055, plus, "s--", ms=3.4, lw=1.0,
                color=GOLD, label=r"$\gcd(2^d+1,N)$")
        ax.set_yscale("log")
        ticks = [1, 5, 7, 35] if n == 35 else [1, 23, 89, 2047]
        ax.set_yticks(ticks, labels=[str(tick) for tick in ticks])
        ax.set_ylim(0.7, n * 1.8)
        ax.set_ylabel("Exact gcd (log scale)")
        ax.set_title(label, loc="left", fontsize=11, pad=10)
        ax.grid(axis="y", which="major", alpha=0.18)
    axes[0].legend(loc="upper center", bbox_to_anchor=(0.5, 1.38),
                   ncol=2, frameon=False)
    axes[1].set_xlabel("Depth difference d")
    axes[1].set_xticks([1, 4, 8, 11, 12, 16, 20, 22, 24])
    fig.tight_layout(h_pad=2)
    save(fig, "order-obstruction")


def inverse_scaling():
    receipt = json.loads((ROOT / "experiments/inverse_summary.json").read_text())
    fig, ax = plt.subplots(figsize=(8.4, 4.8))
    for label, color, caption in (
        ("10^12", TEAL, r"$k=10^{12}$"),
        ("2^b+1", RED, r"$k=2^b+1$"),
    ):
        rows = [row for row in receipt["summary"] if row["depth_label"] == label]
        bits = np.array([row["bits"] for row in rows])
        medians = np.array([row["median_of_case_medians_ms"] for row in rows])
        low = np.array([row["minimum_case_median_ms"] for row in rows])
        high = np.array([row["maximum_case_median_ms"] for row in rows])
        ax.errorbar(bits, medians, yerr=[medians-low, high-medians],
                    fmt="o-", color=color, capsize=4, lw=1.8, label=caption)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks([2048, 4096, 8192], labels=["2048", "4096", "8192"])
    ax.set(xlabel="Denominator bit length", ylabel="Inverse evaluation (ms; log scale)")
    ax.set_title("Measured exact inversion; target A = 2", loc="left", pad=15)
    ax.grid(axis="y", which="major", alpha=0.18)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    save(fig, "inverse-scaling")


if __name__ == "__main__":
    inverse_grid()
    obstruction()
    inverse_scaling()
