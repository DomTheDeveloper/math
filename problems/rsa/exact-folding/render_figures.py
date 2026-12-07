"""Publication figures for exact folding. Public byline: Dom the Developer."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    root = Path(__file__).resolve().parent
    output = root / "figures"
    output.mkdir(exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "pdf.fonttype": 42, "svg.fonttype": "none",
    })
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.05), constrained_layout=True)
    for ax, depth, color in zip(axes, (1, 2, 4), ("#245A80", "#9B4653", "#43816E")):
        count = 2 ** depth
        xs = [j / count for j in range(count + 1)]
        ys = [j % 2 for j in range(count + 1)]
        ax.plot(xs, ys, color=color, lw=1.8)
        ax.set(xlim=(0, 1), ylim=(-0.05, 1.05), xlabel="Rational input x",
               title=f"Depth {depth}: {count} linear pieces")
        ax.set_xticks([0, .5, 1])
        ax.set_yticks([0, .5, 1])
        ax.grid(alpha=.18)
    axes[0].set_ylabel("Exact piecewise-linear height")
    fig.savefig(output / "folding.pdf", metadata={"Author": "Dom the Developer"})
    fig.savefig(output / "folding.svg", metadata={"Creator": "Dom the Developer"})
    fig.savefig(output / "folding.png", dpi=180, metadata={"Author": "Dom the Developer"})
    plt.close(fig)


if __name__ == "__main__":
    main()
