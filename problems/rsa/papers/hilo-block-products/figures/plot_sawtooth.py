"""Reproduce two finite, illustrative sawtooth/HILO figures.

All products and binary-search targets are built from the fixed small primes
below.  The path examples use known factor labels; this is not an N-only
factor-selection algorithm.  Run this file to regenerate PNG/SVG figures and
the associated exact toy data in the same directory.
"""
from fractions import Fraction
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

OUT = Path(__file__).resolve().parent
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]
INK = "#14283F"
MUTED = "#52677A"
GRID = "#DFE6EE"
BG = "#F7F9FC"
RED = "#C53F47"
GREEN = "#16805D"
BLUE = "#256FA1"
AMBER = "#B97012"
ROW_COLORS = ["#9E93C7", "#7C72AA", "#53779B", "#4B9B9C", "#1D7B70", "#9266A6", "#C58D35"]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.edgecolor": "#BDCAD8",
    "axes.titleweight": "bold",
    "axes.titlesize": 15,
    "axes.labelsize": 13,
    "svg.fonttype": "none",
    "savefig.facecolor": "white",
})


def finish_axes(ax):
    ax.set_facecolor(BG)
    ax.grid(True, color=GRID, linewidth=.75, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=180, bbox_inches="tight")
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)


rows = []
samples = []
for r in range(2, 9):
    points = [((r-1)*(r-2)//2 + s, PRIMES[r-1]*PRIMES[s-1]) for s in range(1, r)]
    rows.append((r, points))
    samples.extend(points)
assert len(samples) == 28
assert len({n for _, n in samples}) == len(samples)
assert [i for i, n in samples if n == 91] == [14]

crossings = set()
for (i0, n0), (i1, n1) in zip(samples, samples[1:]):
    if min(n0, n1) <= 91 <= max(n0, n1):
        crossings.add(Fraction(i0) + Fraction(91-n0, n1-n0))
assert len(crossings) == 5
nonvertex = sorted(x for x in crossings if x.denominator != 1)

fig, axs = plt.subplots(1, 2, figsize=(15.6, 8.0), gridspec_kw={"wspace": .20})
fig.subplots_adjust(top=.81, bottom=.20, left=.065, right=.98)
fig.text(.065, .965, "The sawtooth and its inverse relation", fontsize=23, weight="bold", va="top")
fig.text(.065, .911, "Exact prime-product samples retain a unique inverse; the connecting lines add fractional crossings.", fontsize=12.8, color=MUTED)

for panel, ax in enumerate(axs):
    finish_axes(ax)
    if panel == 0:
        ax.axhline(91, color=RED, linewidth=1.8, zorder=2)
    else:
        ax.axvline(91, color=RED, linewidth=1.8, zorder=2)
    for idx, (r, points) in enumerate(rows):
        xx, yy = zip(*points)
        x, y = (xx, yy) if panel == 0 else (yy, xx)
        ax.plot(x, y, color=ROW_COLORS[idx], linewidth=2.0, zorder=3)
        ax.scatter(x, y, s=25, color=ROW_COLORS[idx], edgecolor="white", linewidth=.55, zorder=4)
        if idx < len(rows)-1:
            p0, p1 = points[-1], rows[idx+1][1][0]
            cx, cy = zip(p0, p1)
            if panel:
                cx, cy = cy, cx
            ax.plot(cx, cy, color="#9DAAB9", linewidth=1.1, dashes=(3.5, 3), zorder=1)
        if r >= 4:
            peak_i, peak_n = points[-1]
            if panel == 0:
                ax.annotate(f"p = {PRIMES[r-1]}", (peak_i, peak_n), xytext=(0, 20 if r == 5 else 9), textcoords="offset points", ha="center", fontsize=10.5, color=ROW_COLORS[idx], weight="bold")
            elif r >= 6:
                ax.annotate(f"p = {PRIMES[r-1]}", (peak_n, peak_i), xytext=(5, -13), textcoords="offset points", ha="right", fontsize=10.5, color=ROW_COLORS[idx], weight="bold")
    cross_x = [float(x) for x in nonvertex]
    if panel == 0:
        ax.scatter(cross_x, [91]*len(cross_x), s=74, facecolor="white", edgecolor=RED, linewidth=1.7, zorder=6)
        ax.scatter([14], [91], s=120, marker="D", color=GREEN, edgecolor="white", linewidth=1.4, zorder=8)
        ax.annotate("Exact vertex\n(i, N) = (14, 91)", (14, 91), xytext=(5.8, 162), textcoords="data", ha="left", fontsize=11.5, color=GREEN, weight="bold", arrowprops={"arrowstyle": "-", "color": GREEN, "lw": 1.2}, bbox={"facecolor":"white", "edgecolor":"none", "pad":3.5})
        ax.text(.025, (91+10)/350, "N = 91", transform=ax.transAxes, color=RED, fontsize=11, weight="bold")
        ax.set(xlim=(0, 29.5), ylim=(0, 350), xlabel="Address i", ylabel="Product value N")
        ax.set_title("Forward plot: i → N", loc="left", pad=19)
    else:
        ax.scatter([91]*len(cross_x), cross_x, s=74, facecolor="white", edgecolor=RED, linewidth=1.7, zorder=6)
        ax.scatter([91], [14], s=120, marker="D", color=GREEN, edgecolor="white", linewidth=1.4, zorder=8)
        ax.annotate("Exact inverse\nI(91) = 14", (91, 14), xytext=(170, 9.5), textcoords="data", ha="left", fontsize=11.5, color=GREEN, weight="bold", arrowprops={"arrowstyle": "-", "color": GREEN, "lw": 1.2}, bbox={"facecolor":"white", "edgecolor":"none", "pad":3.5})
        ax.text(96, 1.5, "N = 91", color=RED, fontsize=11, weight="bold", rotation=90, va="bottom")
        ax.set(xlim=(0, 350), ylim=(0, 29.5), xlabel="Product value N", ylabel="Address i")
        ax.set_title("Inverse plot: N → possible drawn addresses", loc="left", pad=19)

legend = [
    Line2D([0], [0], marker="o", color="none", markerfacecolor="#53779B", markeredgecolor="white", markersize=7, label="Exact product sample"),
    Line2D([0], [0], marker="D", color="none", markerfacecolor=GREEN, markeredgecolor="white", markersize=8, label="91 = 13 × 7"),
    Line2D([0], [0], marker="o", color="none", markerfacecolor="white", markeredgecolor=RED, markeredgewidth=1.6, markersize=8, label="Interpolated crossing"),
    Line2D([0], [0], color="#9DAAB9", dashes=(3.5, 3), linewidth=1.2, label="Between-row connector"),
]
fig.legend(handles=legend, loc="lower center", bbox_to_anchor=(.52, .086), frameon=False, ncol=4, columnspacing=1.6, fontsize=11)
fig.text(.065, .065, "Finite window: larger prime p ≤ 19. At N = 91: 1 exact vertex + 4 fractional crossings in the drawn polyline.", fontsize=11.2, color=MUTED)
fig.text(.065, .026, "The inverse panel swaps the axes. Address convention: I(6) = 1.", fontsize=10.5, color=MUTED)
save(fig, "sawtooth-maps")


def toy_path(r):
    lo, hi = 2, 17
    states = [(lo, hi)]
    mids, bits = [], []
    while lo < hi:
        m = (lo+hi)//2
        bit = int(r > m)
        mids.append(m)
        bits.append(bit)
        if bit:
            lo = m+1
        else:
            hi = m
        states.append((lo, hi))
    code = "".join(map(str, bits))
    assert len(bits) == 4 and int(code, 2) == r-2 and lo == r
    return {"row": r, "larger_prime": PRIMES[r-1], "midpoints": mids, "bits": bits, "code": code, "integer": int(code, 2), "states": states}


paths = [toy_path(r) for r in range(2, 18)]
case_rows = [6, 7, 10]
case_titles = ["N = 91 or 143", "N = 187 or 221", "N = 667"]
case_colors = [BLUE, "#7661A8", AMBER]

fig = plt.figure(figsize=(15.6, 10.2))
gs = fig.add_gridspec(2, 3, height_ratios=[1.0, 1.25], left=.065, right=.975, top=.805, bottom=.21, hspace=.56, wspace=.29)
fig.text(.065, .965, "What the high/low search path encodes", fontsize=23, weight="bold", va="top")
fig.text(.065, .913, "Fixed rows 2…17 · four decisions · b = 1 when the target row r is greater than the midpoint m", fontsize=12.6, color=MUTED)

ax = fig.add_subplot(gs[0, :])
finish_axes(ax)
steps = np.arange(1, 5)
for r, color, label in [(6, BLUE, "Targets r = 6 and r = 7"), (10, AMBER, "Target r = 10")]:
    p = toy_path(r)
    ax.plot(steps, p["midpoints"], color=color, linewidth=2.2, marker="o", markersize=7, label=label, zorder=4)
    for j, m in enumerate(p["midpoints"]):
        if j == 0:
            continue
        ax.annotate(str(m), (j+1, m), xytext=(0, 10 if r == 10 else -18), textcoords="offset points", ha="center", color=color, weight="bold", fontsize=12)
ax.annotate("9", (1, 9), xytext=(-14, 2), textcoords="offset points", color=INK, weight="bold", fontsize=12)
ax.set(xticks=steps, xlim=(.8, 4.4), ylim=(3.4, 14.8), yticks=[5, 7, 9, 11, 13], xlabel="Query step", ylabel="Visited midpoint row m")
ax.set_title("The same midpoints can lead to adjacent final rows", loc="left", pad=15)
ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", fontsize=11)

for col, (r, title, color) in enumerate(zip(case_rows, case_titles, case_colors)):
    ax = fig.add_subplot(gs[1, col])
    finish_axes(ax)
    p = toy_path(r)
    for k, (lo, hi) in enumerate(p["states"]):
        ax.plot([2, 17], [k, k], color="#E1E7EF", linewidth=6, solid_capstyle="round", zorder=1)
        ax.plot([lo, hi], [k, k], color=color, linewidth=6, solid_capstyle="round", alpha=.80, zorder=3)
        ax.scatter(range(lo, hi+1), [k]*(hi-lo+1), color=color, s=15, zorder=4)
        if k:
            ax.text(18.25, k, str(p["bits"][k-1]), ha="center", va="center", color=color, weight="bold", fontsize=14)
    ax.scatter([r], [4], color=color, edgecolor="white", marker="D", linewidth=1.2, s=95, zorder=5)
    ax.text(18.25, -.60, "bit", ha="center", va="center", fontsize=10.5, color=MUTED)
    ax.set(xlim=(1, 19.5), ylim=(4.5, -.8), xticks=[2, 6, 10, 14, 17], yticks=range(5), yticklabels=["start", "after 1", "after 2", "after 3", "after 4"], xlabel="Rows still possible")
    ax.set_title(title + f"\nTarget r = {r}, p = {PRIMES[r-1]}", loc="left", fontsize=13.5, pad=15, color=color)
    bbox = ax.get_position()
    fig.text((bbox.x0+bbox.x1)/2, .119, f"{p['code']}₂ = {p['integer']}   ⇒   r = 2 + {p['integer']} = {r}", ha="center", va="center", color=color, weight="bold", fontsize=12.5)
    ax.grid(False, axis="y")

fig.text(.065, .069, "Each complete bit string is the binary representation of the zero-based target offset r − 2.", fontsize=12.2, weight="bold", color=INK)
fig.text(.065, .030, "Constructed from known small factors to study the encoding. These diagrams do not compute the decisions from N alone.", fontsize=10.8, color=MUTED)
save(fig, "binary-paths")

data = {
    "description": "Fixed toy products; labels supplied by known factors, not an N-only selector.",
    "address_convention": "I(6)=1; I(P_r P_s)=(r-1)(r-2)/2+s",
    "plotted_primes": PRIMES[:8],
    "samples": [{"i": i, "N": n} for i, n in samples],
    "N91_crossings_exact": [str(x) for x in sorted(crossings)],
    "N91_crossings_decimal": [float(x) for x in sorted(crossings)],
    "paths_rows_2_to_17": paths,
}
(OUT / "figure_data.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"outputs": [str(OUT / x) for x in ["sawtooth-maps.png", "sawtooth-maps.svg", "binary-paths.png", "binary-paths.svg", "figure_data.json"]], "crossings": data["N91_crossings_exact"], "paths_verified": len(paths)}, indent=2))
