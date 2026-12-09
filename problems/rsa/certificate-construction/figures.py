#!/usr/bin/env python3
"""Mathematical illustrations; no apparatus or large-input dynamics experiment."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
INK, BLUE, TEAL, WINE, AMBER = "#243247", "#245780", "#247568", "#783c4c", "#a56815"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK,
    "pdf.fonttype": 42, "ps.fonttype": 42,
})


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", metadata={
        "Author": "Dom the Developer", "Title": name.replace("-", " "),
        "CreationDate": None, "ModDate": None,
    })
    fig.savefig(OUT / f"{name}.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def box(ax, xy, width, height, title, detail, color=BLUE, fill="#f0f5f9"):
    x, y = xy
    ax.add_patch(FancyBboxPatch(
        (x, y), width, height, boxstyle="round,pad=0.012,rounding_size=0.018",
        linewidth=1.3, edgecolor=color, facecolor=fill,
    ))
    ax.text(x + width / 2, y + height * 0.68, title,
            ha="center", va="center", weight="bold", fontsize=10.4, color=color)
    ax.text(x + width / 2, y + height * 0.29, detail,
            ha="center", va="center", fontsize=9.2, linespacing=1.4)


def arrow(ax, start, end):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>",
                                mutation_scale=12, linewidth=1.25, color=INK))


def construction_overview():
    fig, ax = plt.subplots(figsize=(9.0, 6.0))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    ax.text(0.015, 0.98, "A  Shared-base family: complete reconstruction",
            va="top", fontsize=13.1, weight="bold", color=BLUE)
    ax.text(0.015, 0.905,
            r"Public promise: $N=(aB+1)(bB+1)$, $0<a,b<B$; $B$ is known from the format.",
            fontsize=10.1)
    xs = (0.02, 0.275, 0.53, 0.785)
    width, height, y = 0.19, 0.21, 0.63
    box(ax, (xs[0], y), width, height, r"Input $N$", "Read public\nbase rule")
    box(ax, (xs[1], y), width, height, "Exact digits", r"Carry $c$; $S,P$" + "\n" + r"$D=S^2-4P$")
    box(ax, (xs[2], y), width, height, "Root stage", "Integer square root\nor controlled flow")
    box(ax, (xs[3], y), width, height, "Certificate", r"Recover $p,q$" + "\n" + r"Return $[J,J]$", TEAL, "#eff7f3")
    for i in range(3):
        arrow(ax, (xs[i] + width + 0.008, y + height / 2),
              (xs[i + 1] - 0.018, y + height / 2))
    ax.text(0.5, 0.565, "Exact evidence: 12 existing public products, up to 4096 bits.",
            ha="center", fontsize=10.2, color=TEAL)
    ax.axhline(0.505, xmin=0.015, xmax=0.985, color="#ccd5df", linewidth=1)
    ax.text(0.015, 0.47, "B  General balanced inputs: formation and acceptance",
            va="top", fontsize=13.1, weight="bold", color=WINE)
    ax.text(0.015, 0.395,
            r"Promise: two odd $m$-bit factors. Only the output pins depend on $N$.",
            fontsize=10.1)
    y = 0.12
    box(ax, (xs[0], y), width, height, r"Input $N,m$", "Specify bits\nand wiring", WINE, "#f9f2f4")
    box(ax, (xs[1], y), width, height, "Arithmetic cells", "AND + full adders\nwith output pins", WINE, "#f9f2f4")
    box(ax, (xs[2], y), width, height, "Prepare a state", r"Reach $h_N<1$" + "\nFast method open", AMBER, "#fff7e9")
    box(ax, (xs[3], y), width, height, "Certificate", r"Read $p,q$" + "\n" + r"Verify; return $[J,J]$", TEAL, "#eff7f3")
    for i in range(3):
        arrow(ax, (xs[i] + width + 0.008, y + height / 2),
              (xs[i + 1] - 0.018, y + height / 2))
    ax.text(0.5, 0.055,
            r"Logical size: $5m^2+2m$ bits. Static correctness gives no preparation-time bound.",
            ha="center", fontsize=10.2, color=WINE)
    save(fig, "construction-overview")


def controlled_flow():
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.7), layout="constrained")
    tau = np.linspace(0.0, 1.0, 501)
    ax = axes[0]
    for d, color in zip((1, 2, 4), (BLUE, TEAL, WINE)):
        z = d * np.tanh(d * tau)
        ax.plot(tau, z, color=color, linewidth=2.0,
                label=fr"$D={d*d}$, target $d={d}$")
        ax.axhline(d, color=color, linewidth=0.7, linestyle=":", alpha=0.7)
        ax.plot(1, z[-1], "o", color=color, markersize=4)
    ax.set(xlabel=r"Normalized time $\tau$", ylabel=r"State $z(\tau)$",
           xlim=(0, 1.03), ylim=(0, 4.35))
    ax.set_title(r"A  Ideal flow: $z'=D-z^2$", loc="left", fontsize=11.5)
    ax.legend(frameon=False, fontsize=8.5, loc="center right", bbox_to_anchor=(0.98, 0.64))
    ax.grid(alpha=0.15)

    ax = axes[1]
    # Constant extremal forcing bounds every allowed disturbance by scalar
    # comparison. These fixed toy curves do not numerically integrate an ODE.
    eps0, eta, rho = 1 / 16, 1 / 16, 1 / 8
    low_root, high_root = np.sqrt(1 - eta), np.sqrt(1 + eta)
    low = low_root * np.tanh(low_root * tau)
    tangent = np.tanh(high_root * tau)
    high = high_root * (eps0 + high_root * tangent) / (high_root + eps0 * tangent)
    ax.axhspan(0.5, 1.5, color="#edf5ee", zorder=0)
    ax.fill_between(tau, low, high, color=BLUE, alpha=0.22,
                    label="Allowed trajectory enclosure")
    ax.plot(tau, np.tanh(tau), color=BLUE, linewidth=1.8, label="Ideal trajectory")
    endpoint_lo, endpoint_hi = low[-1] - rho, high[-1] + rho
    ax.vlines(1, endpoint_lo, endpoint_hi, color=WINE, linewidth=3)
    ax.hlines((endpoint_lo, endpoint_hi), 0.98, 1.02, color=WINE, linewidth=1.3)
    ax.axhline(1, color=TEAL, linestyle=":", linewidth=1)
    ax.text(0.04, 1.31, "Every allowed readout rounds to 1", fontsize=8.8, color=TEAL)
    ax.text(0.04, 1.15, r"$\varepsilon_0=\eta=1/16$, $\rho=1/8$", fontsize=9.4)
    ax.set(xlabel=r"Normalized time $\tau$", ylabel="State / endpoint readout",
           xlim=(0, 1.04), ylim=(0, 1.5))
    ax.set_title(r"B  Robust readout, $D=1$", loc="left", fontsize=11.5)
    ax.legend(frameon=False, fontsize=8.1, loc="lower right")
    ax.grid(alpha=0.15)
    save(fig, "controlled-flow")


if __name__ == "__main__":
    construction_overview()
    controlled_flow()
    print("Wrote two mathematical illustrations as PDF and PNG.")
