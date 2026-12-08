"""Static research figure for the fixed N=2491 numerical audit."""
import json
from fractions import Fraction
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "toy_interval_results.json").read_text())
row = next(r for r in data["results"] if r["N"] == 2491)
lo = float(Fraction(*map(int, row["mu"]["lower_ratio"])))
hi = float(Fraction(*map(int, row["mu"]["upper_ratio"])))
N = 2491
r = np.sqrt(N)
x_star = np.sqrt(N / 2) + (r - np.sqrt(N / 2)) / 4
h_star = x_star + N / x_star
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold"})
fig, (ax, note) = plt.subplots(1, 2, figsize=(11.8, 4.8),
                               gridspec_kw={"width_ratios": [1.6, 1]})
fig.patch.set_facecolor("#ffffff")
ax.axhspan(99.875, 100.125, color="#247ba0", alpha=.13,
           label=r"Proved continuous moment: $100\pm1/8$")
ax.plot(range(5), [h_star] * 5, "o-", color="#bd3347", lw=2,
        label="Five falsely agreeing grid ratios")
ax.errorbar(5, (lo+hi)/2, yerr=(hi-lo)/2, fmt="o", color="#087f5b",
            capsize=6, lw=2.5, label="Complete interval partition")
ax.axhline(100, color="#247ba0", ls=":", lw=1)
ax.set_xticks(range(6), ["4", "8", "16", "32", "64", "Interval\naudit"])
ax.set_xlabel("Uniform trapezoid panels (first five positions)")
ax.set_ylabel(r"Normalized moment $\mu$")
ax.set_ylim(99.6, 103.35)
ax.set_xlim(-.35, 5.45)
ax.set_title("Agreement can conceal a missed peak", loc="left", pad=18)
ax.grid(axis="y", color="#dce2e8", linewidth=.6)
ax.legend(loc="center left", fontsize=9.5, frameon=False,
          bbox_to_anchor=(0, .48))
ax.annotate(r"Each differs from $102.90621967\ldots$"+"\n"+
            r"by less than $10^{-10000}$ (proved bound)",
            xy=(2, h_star), xytext=(.15, 102.15), fontsize=10,
            arrowprops={"arrowstyle":"-", "color":"#bd3347"})
note.set_axis_off()
note.text(0, 1, "A denominator certificate catches it", fontweight="bold",
          fontsize=12, va="top", color="#18324b")
items = [
    ("Fixed fixture", r"$N=2491=47\cdot53$"+"\n"+r"$B=20N(b+2)=697480$"),
    ("All five grid estimates", r"$Z_m<10^{-13000}$"),
    ("Proved continuous lower bound", r"$Z\geq 2/(\pi e\sqrt{B})>0.00028$"),
    ("Interval audit result", r"$99.949834<\mu<100.069530$"+"\n"+
     "137 interval evaluations; 69 final panels"),
]
for y, (title, body) in zip([.84, .62, .44, .22], items):
    note.text(0, y, title, va="top", fontsize=10, color="#516576")
    note.text(0, y-.065, body, va="top", fontsize=11, color="#18324b", linespacing=1.5)
fig.text(.06, .025, "Dom the Developer  |  Fixed known-factor numerical-analysis fixture; no large-modulus experiment.",
         fontsize=9, color="#66727e")
fig.subplots_adjust(left=.065, right=.98, bottom=.19, top=.9, wspace=.32)
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures" / "false-convergence.png", dpi=180)
fig.savefig(ROOT / "figures" / "false-convergence.pdf")
