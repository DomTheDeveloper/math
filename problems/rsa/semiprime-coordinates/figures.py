"""Regenerate the four fixed illustrations in this research note.

Run ``python figures.py`` from any working directory. Requires NumPy and
Matplotlib. All inputs are small, known mathematical fixtures; these are
illustrations, not hardware measurements or a factor-recovery benchmark.
"""

from pathlib import Path
from fractions import Fraction
import math
import cmath

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)

INK = "#233b55"
RED = "#ba3749"
GREEN = "#13745c"
ORANGE = "#b56d1b"
BLUE = "#367eac"
PURPLE = "#72579b"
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


def save(fig, stem):
    fig.savefig(OUT / f"{stem}.png", dpi=300)
    fig.savefig(OUT / f"{stem}.pdf", metadata={
        "Author": "Dom the Developer",
        "Creator": "Matplotlib",
        "CreationDate": None,
        "ModDate": None,
    })
    plt.close(fig)


def sawtooth():
    heights = [6, 10, 15, 14, 21, 35, 22, 33, 55, 77, 26, 39]
    indices = np.arange(1, len(heights) + 1)
    target = 33
    crossings = [
        Fraction(j) + Fraction(target - left, right - left)
        for j, (left, right) in enumerate(zip(heights, heights[1:]), 1)
        if min(left, right) < target < max(left, right)
    ]
    assert crossings == [Fraction(41, 7), Fraction(80, 13),
                         Fraction(554, 51), Fraction(150, 13)]
    assert crossings[0] / 8 == Fraction(41, 56)

    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    fig.subplots_adjust(left=.10, right=.97, top=.80, bottom=.22)
    fig.text(.10, .925, "One correct vertex, several edge crossings",
             fontsize=13, weight="bold")
    fig.text(.10, .875, r"Known toy input $N=33$; first pair index is 1",
             fontsize=10.8)
    ax.grid(axis="y", color=GRID, zorder=0)
    ax.plot(indices, heights, color=INK, lw=1.8, marker="o", ms=3.5,
            zorder=3)
    ax.axhline(target, color=RED, lw=1.5, zorder=2)
    ax.vlines(8, 0, 33, color=BLUE, lw=1.3, ls="--", zorder=1)
    ax.scatter([float(x) for x in crossings], [target] * len(crossings),
               marker="x", s=55, lw=1.8, color=ORANGE, zorder=5)
    ax.scatter([8], [33], s=100, color=GREEN, edgecolor="white",
               lw=1.4, zorder=6)
    ax.annotate(r"Earlier crossing: $x=41/7$", xy=(41/7, 33),
                xytext=(1.6, 62), color=ORANGE, fontsize=10.5,
                arrowprops={"arrowstyle": "-|>", "color": ORANGE,
                            "lw": 1, "shrinkB": 6})
    ax.annotate(r"Target vertex $(8,33)$", xy=(8, 33),
                xytext=(8.2, 9), color=GREEN, fontsize=10.5,
                arrowprops={"arrowstyle": "-|>", "color": GREEN,
                            "lw": 1, "shrinkB": 7})
    ax.text(.3, 36.3, r"Ray height $N=33$", color=RED, fontsize=10.5)
    ax.set(xlim=(0, 12.8), ylim=(0, 85),
           xlabel=r"Pair index, $i$", ylabel=r"Product height, $N$")
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
    ax.set_yticks([0, 20, 40, 60, 80])
    fig.legend(handles=[
        Line2D([0], [0], color=INK, marker="o", ms=4, lw=1.4,
               label="Vertices and connecting segments"),
        Line2D([0], [0], color=ORANGE, marker="x", ls="None", ms=7,
               label="Nonvertex crossings"),
    ], loc="lower left", bbox_to_anchor=(.085, .075), frameon=False,
        ncol=2, fontsize=9.1, handlelength=1.6, columnspacing=1.4)
    fig.text(.10, .035, "Finite mathematical geometry; an edge crossing need not identify a pair.",
             fontsize=9.2)
    save(fig, "sawtooth-collisions")


def velocities():
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    fig.subplots_adjust(left=.10, right=.97, top=.80, bottom=.18)
    fig.text(.10, .925, "A common arrival time fixes the slope",
             fontsize=13, weight="bold")
    fig.text(.10, .875, r"Assigned trajectories $X(t)/h=i\,t/T$, with $T=1$ second",
             fontsize=10.8)
    ax.grid(color=GRID, zorder=0)
    ax.axvline(1, color=RED, lw=1.4)
    ax.text(.975, 8.75, r"$t=T$", color=RED, ha="right", va="top")
    t = np.linspace(0, 1, 101)
    for n, i, color, marker in [(14, 4, BLUE, "o"),
                                 (35, 6, PURPLE, "s"),
                                 (33, 8, GREEN, "D")]:
        ax.plot(t, i*t, color=color, lw=2)
        ax.scatter([1], [i], s=44, color=color, marker=marker,
                   edgecolor="white", lw=.8, zorder=4)
        ax.text(1.055, i, f"$N={n}$, $i={i}$\n$v/h={i}$ s$^{{-1}}$",
                color=color, va="center", fontsize=10)
    ax.set(xlim=(0, 1.43), ylim=(0, 9), xlabel="Elapsed time, t (seconds)",
           ylabel=r"Position in vertex spacings, $X/h$")
    ax.set_xticks([0, .25, .5, .75, 1])
    ax.set_xticklabels(["0", "0.25", "0.50", "0.75", "1.00"])
    ax.set_yticks([0, 2, 4, 6, 8])
    fig.text(.10, .055, "Known target indices set these speeds; the plot does not compute the indices.",
             fontsize=9.2)
    save(fig, "one-second-velocities")


def potential(x):
    return np.sin(np.pi*x)**2 + np.sin(np.pi*221/x)**2


def false_well():
    root = math.sqrt(221)
    energy = float(potential(root))
    curvature = 4*math.pi**2*math.cos(2*math.pi*root) + \
        2*math.pi/root*math.sin(2*math.pi*root)
    assert 0.3336 < energy < 0.3338
    assert 25.98 < curvature < 26.01

    fig, axes = plt.subplots(1, 2, figsize=(7.2, 4.65),
                             gridspec_kw={"width_ratios": [1.6, 1]})
    fig.subplots_adjust(left=.09, right=.97, top=.77, bottom=.22, wspace=.29)
    fig.text(.09, .925, "An N-only force can stop at a nonfactor",
             fontsize=13, weight="bold")
    fig.text(.09, .875,
             r"$V_{221}(x)=\sin^2(\pi x)+\sin^2(221\pi/x)$; dimensionless $x$",
             fontsize=10.8)
    ax, zoom = axes
    x = np.linspace(11.8, 18.2, 2501)
    ax.plot(x, potential(x), color=INK, lw=1.5)
    ax.scatter([13, 17], [0, 0], s=45, color=GREEN, edgecolor="white",
               lw=.7, zorder=4)
    ax.scatter([root], [energy], s=45, color=RED, edgecolor="white",
               lw=.7, zorder=4)
    ax.vlines(root, 0, energy, color=RED, lw=.9, ls="--", alpha=.65)
    ax.text(13, -.15, "13", color=GREEN, ha="center", fontsize=9.5)
    ax.text(17, -.15, "17", color=GREEN, ha="center", fontsize=9.5)
    ax.set(xlim=(11.8, 18.2), ylim=(-.24, 2.05), xlabel=r"Candidate coordinate, $x$",
           ylabel=r"Potential, $V_{221}(x)$")
    ax.set_xticks([12, 14, 16, 18])
    ax.set_yticks([0, .5, 1, 1.5, 2])
    ax.grid(axis="y", color=GRID)
    z = np.linspace(root-.16, root+.16, 601)
    zoom.plot(z, potential(z), color=INK, lw=1.8)
    zoom.scatter([root], [energy], s=45, color=RED, edgecolor="white",
                 lw=.8, zorder=4)
    zoom.axvline(root, color=RED, lw=.8, ls="--", alpha=.6)
    zoom.text(.5, .92, r"$V''(\sqrt{221})>0$", transform=zoom.transAxes,
              color=RED, ha="center", va="top", fontsize=10)
    zoom.text(.5, .82, r"$V\approx0.333666$", transform=zoom.transAxes,
              ha="center", va="top", fontsize=9.7)
    zoom.set(xlim=(root-.16, root+.16), ylim=(.31, .70),
             xlabel=r"Zoom near $\sqrt{221}$")
    zoom.set_xticks([14.75, 14.85, 14.95])
    zoom.set_yticks([.35, .45, .55, .65])
    zoom.grid(axis="y", color=GRID)
    fig.text(.09, .09, "Green: exact zeros at the known factors. Red: positive, stable local minimum.",
             fontsize=9.2)
    fig.text(.09, .045, "Sampled mathematical curves; the positive-curvature claim has a written proof.",
             fontsize=9.2)
    save(fig, "n-only-force")


def prime_list(limit):
    return [d for d in range(2, limit+1)
            if all(d % k for k in range(2, math.isqrt(d)+1))]


def intensity(n, d, m_count, power):
    # Reduce phases exactly as integer residues before using floating point.
    phases = [(n*pow(m, power, d)) % d for m in range(m_count)]
    amplitude = sum(cmath.exp(2j*math.pi*r/d) for r in phases) / m_count
    return abs(amplitude)**2


def optical():
    n = 11111
    candidates = prime_list(math.isqrt(n))
    assert n == 41*271 and candidates[-1] == 103
    fig, axes = plt.subplots(3, 1, figsize=(7.2, 7.0), sharex=True)
    fig.subplots_adjust(left=.10, right=.97, top=.82, bottom=.20, hspace=.52)
    fig.text(.10, .945, "More paths can suppress one near-factor signal",
             fontsize=13, weight="bold")
    fig.text(.10, .905,
             r"$N=11111=41\cdot271$; prime candidates $d\leq\lfloor\sqrt{N}\rfloor=105$",
             fontsize=10.5)
    settings = [(2, 4, "Quadratic, 4 paths"),
                (3, 4, "Cubic, 4 paths"),
                (3, 8, "Cubic, 8 paths")]
    for ax, (power, count, title) in zip(axes, settings):
        values = [intensity(n, d, count, power) for d in candidates]
        ax.vlines(candidates, 0, values, color="#b6bec8", lw=1.2)
        ax.scatter(candidates, values, s=19, color=GRAY, zorder=3)
        for d, color in [(41, GREEN), (101, RED)]:
            v = intensity(n, d, count, power)
            ax.vlines(d, 0, v, color=color, lw=2)
            ax.scatter([d], [v], s=41, color=color,
                       edgecolor="white", lw=.7, zorder=4)
        ghost = intensity(n, 101, count, power)
        assert abs(intensity(n, 41, count, power)-1) < 1e-12
        ax.set_title(f"{title}; max. offset {(count-1)**power}x",
                     loc="left", fontsize=10, pad=9)
        ax.text(1, 1.09, f"I(101) = {ghost:.6f}",
                transform=ax.transAxes, ha="right", color=RED, fontsize=9.5)
        ax.set(ylim=(-.025, 1.09), xlim=(0, 107), ylabel=r"$I(d)$")
        ax.set_yticks([0, .5, 1])
        ax.grid(axis="y", color=GRID, lw=.7)
    axes[-1].set_xlabel(r"Integer prime candidate, $d$")
    axes[-1].set_xticks([2, 20, 41, 60, 80, 101])
    fig.text(.10, .075, "Green: true factor 41, intensity 1 in every panel. Red: nonfactor 101.",
             fontsize=9.3)
    fig.text(.10, .038, "Finite mathematical simulation; no hardware or 2048-bit recovery experiment.",
             fontsize=9.3)
    save(fig, "optical-phase")


if __name__ == "__main__":
    sawtooth()
    velocities()
    false_well()
    optical()
    for path in sorted(OUT.glob("*")):
        if path.suffix in {".png", ".pdf"}:
            print(f"{path.name}: {path.stat().st_size} bytes")
