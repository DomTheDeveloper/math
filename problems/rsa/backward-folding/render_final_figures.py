"""Render exact small-grid diagrams and the frozen evaluation benchmark.

Public byline: Dom the Developer. This reads recorded results; it performs no
unknown-factor search and does not regenerate the RSA benchmark.
"""
from pathlib import Path
import json
from math import gcd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
DATA = ROOT / "experiments"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                    "axes.spines.top": False, "axes.spines.right": False,
                    "axes.labelcolor": "#25364a", "text.color": "#25364a",
                    "xtick.color": "#25364a", "ytick.color": "#25364a",
                    "svg.fonttype": "none", "pdf.fonttype": 42})
BLUE, TEAL, GOLD = "#42678f", "#16806f", "#a66924"

def save(fig, name, title):
    for suffix in ("pdf", "svg", "png"):
        kwargs = {"bbox_inches": "tight", "facecolor": "white"}
        if suffix == "pdf": kwargs["metadata"] = {"Title": title, "Author": "Dom the Developer"}
        if suffix == "svg": kwargs["metadata"] = {"Title": title, "Creator": "Dom the Developer"}
        if suffix == "png": kwargs["dpi"] = 180
        fig.savefig(FIG / (name + "." + suffix), **kwargs)
        if suffix == "svg":
            path = FIG / (name + ".svg")
            path.write_text("\n".join(line.rstrip() for line in path.read_text().splitlines()) + "\n")
    plt.close(fig)

def grid():
    n = 35
    xs = np.arange(n+1)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.8), sharex=True, sharey=True)
    for ax, k, color in zip(axes, (1, 6), (BLUE, TEAL)):
        ys = np.array([min(r, 2*n-r) for a in xs for r in [(pow(2, k, 2*n)*int(a)) % (2*n)]])
        dm, dp = gcd(pow(2,k,n)-1,n), gcd(pow(2,k,n)+1,n)
        displacement = sum(abs(int(y)-int(x)) for x,y in zip(xs,ys))
        ax.vlines(xs, np.minimum(xs,ys), np.maximum(xs,ys), color=color, alpha=.28, linewidth=.8)
        ax.plot(xs, ys, color=color, linewidth=1.2, marker="o", markersize=2.6)
        ax.plot([0,n], [0,n], color="#5f6772", linestyle="--", linewidth=1)
        ax.set_title(f"Depth {k}: signed gcds {dm}, {dp}\nTotal displacement = {displacement}", fontsize=10)
        ax.set_xlabel("Input index a")
        ax.set_xticks([0,7,14,21,28,35]); ax.set_yticks([0,7,14,21,28,35])
        ax.set_xlim(-1,n+1); ax.set_ylim(-1,n+1); ax.set_aspect("equal")
        ax.grid(alpha=.15)
    axes[0].set_ylabel("Folded output")
    fig.suptitle("Exact integer-grid displacement, N = 35", fontsize=12, y=1.02)
    fig.text(.5, -.09, "Vertical segments represent the discrete absolute differences; dashed line: output = input.", ha="center", fontsize=8.5)
    fig.tight_layout()
    save(fig, "final-displacement-grid", "Exact integer-grid displacement for the known product 35")

def timings():
    records = json.loads((DATA / "rsa2048_fold_results.json").read_text())["evaluation"]["records"]
    before = np.array([1000*r["median_baseline_seconds"] for r in records])
    after = np.array([1000*r["median_shared_seconds"] for r in records])
    fig, ax = plt.subplots(figsize=(7.1, 4.7))
    ys = np.arange(len(records)); h=.34
    ax.barh(ys-h/2, before, height=h, color=BLUE, label="Separate modular powers")
    ax.barh(ys+h/2, after, height=h, color=TEAL, label="Shared squaring chain")
    for y, a, b in zip(ys,before,after):
        ax.text(a+1,y-h/2,f"{a:.1f}",va="center",fontsize=8)
        ax.text(b+1,y+h/2,f"{b:.1f}",va="center",fontsize=8)
    ax.set_yticks(ys,[r["id"] for r in records]);ax.invert_yaxis()
    ax.set_xlabel("Milliseconds for all 18 depths (median of three runs)")
    ax.set_xlim(0,max(before)*1.14);ax.grid(axis="x",alpha=.18);ax.set_axisbelow(True)
    ax.set_title("RSA-2048 diagnostic evaluation: zero factors recovered",fontsize=12,pad=40)
    ax.legend(loc="lower left",bbox_to_anchor=(0,1.005),ncol=2,frameon=False,fontsize=9)
    fig.text(.5,-.025,"Same ten recorded moduli and same depths. The 3.41x improvement concerns evaluation only.",ha="center",fontsize=8.5)
    fig.tight_layout()
    save(fig,"final-evaluation-timings","Fixed RSA-2048 diagnostic evaluation times, zero factors recovered")

def densities():
    records=json.loads((DATA / "fold_selection_checks.json").read_text())["checks"]
    xs=np.arange(len(records)); w=.36
    u=np.array([r["unit_success_count"]/r["units"]*100 for r in records])
    d=np.array([r["depth_success_count"]/r["depth_period"]*100 for r in records])
    fig,ax=plt.subplots(figsize=(7.1,4.1))
    ax.bar(xs-w/2,u,width=w,color=BLUE,label="Uniform unit multiplier")
    ax.bar(xs+w/2,d,width=w,color=GOLD,label="Uniform depth in a complete period")
    for x,a,b in zip(xs,u,d):
        ax.text(x-w/2,a+1,f"{a:.1f}",ha="center",fontsize=8)
        ax.text(x+w/2,b+1,f"{b:.1f}",ha="center",fontsize=8)
    ax.set_xticks(xs,[str(r["N"]) for r in records]);ax.set_xlabel("Known small product N")
    ax.set_ylabel("Exact fraction producing a proper signed gcd (%)")
    ax.set_ylim(0,80);ax.grid(axis="y",alpha=.18);ax.set_axisbelow(True)
    ax.legend(loc="upper right",frameon=False,fontsize=8.5)
    ax.set_title("Two sampling laws give different success densities",fontsize=12,pad=14)
    fig.text(.5,-.025,"Complete finite counts on known small products; these are not RSA-2048 success rates.",ha="center",fontsize=8.5)
    fig.tight_layout()
    save(fig,"final-depth-density","Exact small-product depth and unit-multiplier success densities")

if __name__ == "__main__":
    grid();timings();densities()
    print("Rendered three figures as PDF, SVG, and PNG from fixed known inputs and frozen records.")
