#!/usr/bin/env python3
"""Publication figures from the retained exact data. Dom the Developer."""
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))
from bounded_sawtooth_index import build_index
from boundary_audit import weighted_count

INK = "#17344d"
TEAL = "#117d91"
RED = "#d34b43"
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10.5,
                     "axes.labelcolor":INK, "text.color":INK,
                     "axes.titlesize":12, "svg.fonttype":"none"})


def save(fig, name):
    for suffix in ("pdf", "svg", "png"):
        fig.savefig(ROOT / "figures" / f"{name}.{suffix}",
                    dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    table = build_index(12)
    ps = [p for p in table.primes if p <= 61]
    fig, ax = plt.subplots(figsize=(6.8, 4.1), layout="constrained")
    for p in ps:
        if p > 11:
            break
        for q in ps:
            if q > p:
                ax.scatter(p, q, s=21, color=TEAL if p*q <= 118 else "#d4dde5", zorder=2)
    xx = np.linspace(1.9, 11.5, 500)
    ax.plot(xx, 118/xx, color="#8499a7", ls="--", lw=1.7, label=r"$uv=118$")
    ax.plot(xx, 119/xx, color=TEAL, lw=1.5, label=r"$uv=119$")
    ax.fill_between(xx,118/xx,119/xx,color=RED,alpha=.25)
    ax.scatter([7],[17],s=85,color=RED,edgecolor="white",zorder=5)
    ax.annotate("New point (7, 17)\nOriginal index: 19",(7,17),xytext=(7.25,33),
                color=RED,arrowprops={"arrowstyle":"->","color":RED})
    ax.set(xlim=(1.5,11.5),ylim=(0,64),xlabel="Smaller prime coordinate u",
           ylabel="Larger prime coordinate v",title="One integer step of the product boundary")
    ax.set_xticks([2,3,5,7,11])
    ax.legend(loc="upper right",frameon=False)
    ax.grid(alpha=.13)
    save(fig,"prime-boundary")

    fig, ax = plt.subplots(figsize=(6.8,3.6),layout="constrained")
    xs = list(range(112,124))
    ax.step(xs,[weighted_count(x,table.primes) for x in xs],where="post",color=TEAL,lw=2)
    ax.scatter([118,119],[1061,1080],s=43,color=RED,zorder=4)
    ax.annotate("W(118) = 1061",(118,1061),xytext=(113.2,1020),
                arrowprops={"arrowstyle":"->","color":INK})
    ax.annotate("W(119) = 1080",(119,1080),xytext=(119.15,1145),
                arrowprops={"arrowstyle":"->","color":INK})
    ax.text(112.45,960,"1080 - 1061 = 19",color=RED,fontsize=15,
            bbox={"facecolor":"#fff3ed","edgecolor":"none","pad":5})
    ax.set(xlim=(112,123),ylim=(900,1320),xlabel="Product cutoff X",
           ylabel="Weighted count W(X)",title="The exact one-step change returns the index")
    ax.set_xticks([112,114,116,118,119,121,123])
    ax.grid(alpha=.13)
    save(fig,"weighted-step")

    record = json.loads((ROOT/"experiments/boundary_audit.json").read_text())
    samples = record["smooth_envelope_failures"]
    fig, ax = plt.subplots(figsize=(6.8,4.1),layout="constrained")
    ax.loglog([v["N"] for v in samples],[v["exact_index"] for v in samples],
              "o-",color=TEAL,label="Exact index I(N)")
    ax.loglog([v["N"] for v in samples],[v["smooth_envelope_difference_approx"] for v in samples],
              "s--",color=RED,label="Leading smooth difference (approx.)")
    ax.annotate("About 1,942 times\nthe correct index",(samples[-1]["N"],samples[-1]["smooth_envelope_difference_approx"]),
                xytext=(900,2e6),color=RED,arrowprops={"arrowstyle":"->","color":RED})
    ax.set(xlabel="N = product of consecutive primes",ylabel="Index or predicted index",
           title="A correct cumulative asymptotic does not recover its jumps")
    ax.grid(which="both",alpha=.15)
    ax.legend(loc="lower right",frameon=True,fontsize=9)
    save(fig,"smooth-envelope-failure")
    print(json.dumps({"figures":3,"formats":["pdf","svg","png"]}))


if __name__ == "__main__":
    main()
