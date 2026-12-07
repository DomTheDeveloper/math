#!/usr/bin/env python3
"""Analytical illustrations; these curves are not runtime benchmarks."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.labelcolor": "#263449",
    "text.color": "#263449", "axes.edgecolor": "#a8b1bd",
    "grid.color": "#dfe4eb", "pdf.fonttype": 42,
})
NAVY, TEAL, ORANGE, PURPLE = "#183b63", "#007d83", "#c76825", "#7952a0"

def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight",
                metadata={"Author": "Dom the Developer"})
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight", dpi=180)
    plt.close(fig)

b = np.linspace(64, 4096, 400)
ln_n = b * math.log(2)
gnfs = (64 / 9) ** (1 / 3) * ln_n ** (1 / 3) * np.log(ln_n) ** (2 / 3) / math.log(2)
fig, ax = plt.subplots(figsize=(8.1, 4.4), layout="constrained")
ax.plot(b, b / 2, color="#8993a4", lw=1.8, label="Sequential product: b/2")
ax.plot(b, b / 4, color=ORANGE, lw=2.6, label="Dense batching: b/4")
ax.plot(b, b / 5, color=PURPLE, lw=2, label="Deterministic one-fifth: b/5")
ax.plot(b, gnfs, color=TEAL, lw=2.6, label="GNFS leading expression (heuristic)")
ax.axvline(2048, color=NAVY, alpha=.5, linestyle="--", lw=1)
ax.annotate("2048-bit input", xy=(2048, 1500), xytext=(2200, 1650),
            arrowprops={"arrowstyle": "-", "color": NAVY}, color=NAVY)
ax.set(xlim=(0, 4150), ylim=(0, 2100), xlabel="Input bit length b",
       ylabel="Base-two logarithm of the leading scale",
       title="Different growth rates, with input size charged")
ax.set_xticks([0, 512, 1024, 2048, 3072, 4096])
ax.grid(alpha=.6)
ax.legend(loc="upper left", frameon=False, fontsize=9)
save(fig, "complexity-scales")

u = np.geomspace(1 / 16, 16, 600)
fig, ax = plt.subplots(figsize=(8.1, 3.7), layout="constrained")
ax.plot(u, u, color=TEAL, lw=1.7, label="Polynomial size: u")
ax.plot(u, 1 / u, color=PURPLE, lw=1.7, label="Number of blocks: 1/u")
ax.plot(u, u + 1 / u, color=NAVY, lw=2.8, label="Combined size: u + 1/u")
ax.scatter([1], [2], color=ORANGE, s=55, zorder=5)
ax.annotate("Minimum 2 at u = 1", xy=(1, 2), xytext=(1.8, 5),
            arrowprops={"arrowstyle": "->", "color": ORANGE}, color=ORANGE)
ax.set_xscale("log", base=2)
ax.set(xlim=(1 / 16, 16), ylim=(0, 18),
       xlabel=r"Normalized block size $u=s/\sqrt{H}$",
       ylabel=r"Explicit size divided by $\sqrt{H}$",
       title="Balancing the dense architecture changes constants")
ax.grid(alpha=.6)
ax.legend(loc="upper center", frameon=False, fontsize=9)
save(fig, "block-balance")

fig, axes = plt.subplots(2, 1, figsize=(8.1, 4.5), layout="constrained")
for ax in axes:
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(-.3, 1.15)
axes[0].axvspan(11, 20, ymin=.2, ymax=.55, color=TEAL, alpha=.17)
axes[0].plot([11, 20], [.25, .25], lw=8, solid_capstyle="butt", color=TEAL, alpha=.75)
axes[0].scatter([19, 23], [.25, .25], color=[ORANGE, PURPLE], s=70, zorder=4)
axes[0].annotate("q = 19", (19, .25), (17.3, .85),
                 arrowprops={"arrowstyle": "-", "color": ORANGE}, color=ORANGE)
axes[0].annotate("p = 23", (23, .25), (22, .85),
                 arrowprops={"arrowstyle": "-", "color": PURPLE}, color=PURPLE)
axes[0].set(xlim=(9, 26), xticks=[10, 11, 15, 19, 20, 23, 25],
            title="N = 437: the upper-half interval retains q")
axes[0].text(11.1, -.13, "Full upper-half interval: 11 through 20", fontsize=9)
axes[1].axvspan(410, 810, ymin=.2, ymax=.55, color=ORANGE, alpha=.13)
axes[1].plot([410, 810], [.25, .25], lw=8, solid_capstyle="butt", color=ORANGE, alpha=.7)
axes[1].scatter([409, 818], [.25, .25], color=PURPLE, s=65, zorder=4)
axes[1].annotate("q = 409", (409, .25), (343, .85),
                 arrowprops={"arrowstyle": "-", "color": PURPLE}, color=PURPLE)
axes[1].annotate("2q = 818", (818, .25), (770, .85),
                 arrowprops={"arrowstyle": "-", "color": PURPLE}, color=PURPLE)
axes[1].text(475, .72, "Window [410, 810]: no multiple of q", fontsize=10, color=ORANGE)
axes[1].text(430, -.13, "B = 810; w = 400; p = 1607 lies beyond this axis", fontsize=9)
axes[1].set(xlim=(330, 880), xticks=[400, 500, 600, 700, 800],
            title="N = 657263: a polynomial-width terminal window misses")
save(fig, "selector-windows")
print("Wrote three analytical figures in PDF and PNG.")
