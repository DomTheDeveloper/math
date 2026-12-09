"""Regenerate the exact coarse-coordinate illustration.

Run ``python large_figures.py`` from any working directory. Requires
Matplotlib. The first panel uses a supplied known-factor fixture. The
second panel depicts proved encoding bounds, not a factoring benchmark.
Only ``figures/coarse-coordinate.{pdf,png}`` are written.
"""

from math import isqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


OUT = Path(__file__).resolve().parent / "figures"

INK = "#233b55"
RED = "#ba3749"
GREEN = "#13745c"
BLUE = "#367eac"
GRAY = "#7d8998"
GRID = "#e4e8ee"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.8,
    "axes.titlesize": 11.5,
    "axes.labelsize": 11,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#a4aeb8",
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "text.color": INK,
    "mathtext.fontset": "dejavusans",
    "savefig.facecolor": "white",
    "pdf.fonttype": 42,
})


def require(condition, message):
    """Check mathematical fixtures even when Python assertions are disabled."""
    if not condition:
        raise ValueError(message)


def coordinate(p, q):
    require(p > q >= 2, "The coordinate requires p > q >= 2.")
    return (p - 2) * (p - 3) // 2 + q - 1


def row(index):
    require(index >= 1, "A lattice index must be positive.")
    return 2 + (1 + isqrt(8 * index - 7)) // 2


def row_bounds(p):
    return (p - 2) * (p - 3) // 2 + 1, (p - 1) * (p - 2) // 2


def checked_values():
    p, q = 19, 17
    n = p * q
    s = isqrt(n)
    j = coordinate(p, q)
    k = s.bit_length() - 1
    prefix = j >> k
    lo, hi = prefix << k, ((prefix + 1) << k) - 1
    candidates = list(range(max(s + 1, row(max(1, lo))),
                            min(n // 2, row(hi)) + 1))
    odd_candidates = [value for value in candidates if value % 2]
    require((n, s, j, k, prefix) == (323, 17, 152, 4, 9),
            "The known-pair fixture changed.")
    require((lo, hi) == (144, 159) and hi - lo == 15 <= s,
            "The prefix bin or width bound is incorrect.")
    require(row_bounds(19) == (137, 153) and row_bounds(20) == (154, 171),
            "The illustrated row endpoints are incorrect.")
    require(candidates == [19, 20] and odd_candidates == [19],
            "The candidate rows or parity filter are incorrect.")
    require(n % odd_candidates[0] == 0 and n // odd_candidates[0] == q,
            "The illustrated factor check failed.")

    factor_bits = 2048
    low_bits = factor_bits - 1
    coordinate_bits = 2 * factor_bits - 1
    prefix_bits = coordinate_bits - low_bits
    largest_row = (1 << factor_bits) - 1
    largest_index = row_bounds(largest_row)[1]
    require(largest_index < (1 << coordinate_bits),
            "The balanced-coordinate bit bound is incorrect.")
    require((largest_index >> low_bits).bit_length() <= prefix_bits,
            "The prefix exceeds its illustrated bit budget.")
    require((coordinate_bits, prefix_bits, low_bits) == (4095, 2048, 2047),
            "The illustrated 4096-bit budget is incorrect.")
    return n, s, j, k, prefix, lo, hi, coordinate_bits, prefix_bits, low_bits


def coarse_coordinate():
    (n, s, j, k, prefix, lo, hi,
     coordinate_bits, prefix_bits, low_bits) = checked_values()

    fig = plt.figure(figsize=(7.2, 6.4))
    fig.text(.10, .95, "A coarse coordinate identifies the factor row",
             fontsize=13, weight="bold")
    fig.text(.10, .911, "Conditional decoding: the coordinate prefix is supplied",
             fontsize=10.8)
    fig.text(.10, .848,
             rf"A  Exact example: $N={n}$, $s={s}$, $k={k}$, $C={prefix}$",
             fontsize=11.5, weight="bold")

    # Half-integer edges make the inclusive integer bin 144,...,159 explicit.
    ax = fig.add_axes([.17, .605, .79, .185])
    ax.add_patch(Rectangle((lo - .5, -.32), hi - lo + 1, 1.64,
                           facecolor=BLUE, alpha=.105, edgecolor="none", zorder=0))
    ax.vlines([lo - .5, hi + .5], -.32, 1.32,
              color=BLUE, lw=.9, ls=(0, (3, 2)), zorder=1)
    ax.text((lo + hi) / 2, 1.59, rf"Prefix bin: ${lo}\leq J\leq{hi}$",
            ha="center", color=BLUE, fontsize=10.3)

    first_lo, first_hi = row_bounds(19)
    second_lo, second_hi = row_bounds(20)
    first = list(range(first_lo, first_hi + 1))
    second = list(range(second_lo, second_hi + 1))
    ax.plot(first, [1] * len(first), color=GREEN, lw=1.15,
            marker="o", ms=4, zorder=3)
    ax.plot(second, [0] * len(second), color=GRAY, lw=.95,
            marker="x", ms=4.5, markeredgewidth=.9, zorder=3)
    ax.scatter([j], [1], s=65, marker="D", color=RED,
               edgecolor="white", lw=.9, zorder=5)
    ax.text(171.4, 1, r"Odd: $323/19=17$", color=GREEN,
            ha="right", va="center", fontsize=10.3)
    ax.text(137, 0, "Even: excluded", color=GRAY,
            ha="left", va="center", fontsize=10.3)
    ax.set_xlim(136, 172)
    ax.set_ylim(-.42, 1.83)
    ax.set_yticks([1, 0], ["p = 19\n137–153", "p = 20\n154–171"])
    ax.tick_params(axis="y", length=0, pad=9)
    ax.get_yticklabels()[0].set_color(GREEN)
    ax.get_yticklabels()[1].set_color(GRAY)
    ax.set_xticks([137, 144, 152, 159, 171])
    ax.tick_params(axis="x", length=3)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(r"Integer-pair index, $J$", labelpad=5)

    fig.text(.10, .504,
             r"Red diamond: $J=152$, a supplied reference from the known pair.",
             fontsize=10.1)
    fig.text(.10, .472,
             r"It is not computed from $N$ alone. The decoder uses $N$ and $C$.",
             fontsize=10.1)

    fig.text(.10, .414, "B  Bit budget for two 2048-bit factors",
             fontsize=11.5, weight="bold")
    fig.text(.10, .374,
             r"For a 4096-bit product: $J<2^{4095}$ and $k=2047$",
             fontsize=10.8)

    bits = fig.add_axes([.10, .281, .86, .058])
    bits.add_patch(Rectangle((0, 0), prefix_bits, 1,
                            facecolor=BLUE, edgecolor="white", lw=.9))
    bits.add_patch(Rectangle((prefix_bits, 0), low_bits, 1,
                            facecolor=GRID, edgecolor="white", lw=.9))
    bits.text(prefix_bits / 2, .5, "Prefix: up to 2048 bits",
              color="white", ha="center", va="center", fontsize=10.5)
    bits.text(prefix_bits + low_bits / 2, .5, "Discard 2047 low bits",
              color=INK, ha="center", va="center", fontsize=10.5)
    bits.set_xlim(0, coordinate_bits)
    bits.set_ylim(0, 1)
    bits.set_axis_off()

    fig.text(.10, .237, r"$C=\lfloor J/2^{2047}\rfloor$; the bar shows maximum bit counts.",
             fontsize=10.3)
    fig.text(.10, .192,
             r"Supply $N$ and $C$: at most two consecutive $p$ candidates.",
             fontsize=10.3)
    fig.text(.10, .159,
             r"Odd parity leaves one; verify $p\mid N$ and return $q=N/p$.",
             fontsize=10.3)

    fig.add_artist(Rectangle((.10, .055), .86, .060,
                            transform=fig.transFigure,
                            facecolor=RED, alpha=.075, edgecolor="none"))
    fig.text(.12, .085,
             r"Unresolved: compute $C$ from $N$ alone in polynomial time.",
             va="center", fontsize=10.5, color=RED)

    OUT.mkdir(exist_ok=True)
    title = "Coarse-coordinate decoding and a 4096-bit encoding budget"
    fig.savefig(OUT / "coarse-coordinate.png", dpi=300, metadata={
        "Title": title,
        "Author": "Dom the Developer",
        "Software": "Matplotlib",
    })
    fig.savefig(OUT / "coarse-coordinate.pdf", metadata={
        "Title": title,
        "Author": "Dom the Developer",
        "Creator": "Matplotlib",
        "CreationDate": None,
        "ModDate": None,
    })
    plt.close(fig)


if __name__ == "__main__":
    coarse_coordinate()
    print("Verified N=323 fixture and balanced bit bounds; wrote coarse-coordinate.pdf and .png.")
