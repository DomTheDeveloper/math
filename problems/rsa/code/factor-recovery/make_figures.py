"""Exact explanatory figures for Factor Recovery.

Author: Dom the Developer
Run from any directory: python3 make_figures.py

All numbers are exact integers. These illustrations are not factoring
benchmarks, cryptographic-scale tests, or a general complexity lower bound.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import LogLocator, NullFormatter

RSA = Path(__file__).resolve().parents[2]
OUT = RSA / "papers" / "factor-recovery" / "figures"
DATA = RSA / "artifacts" / "factor-recovery" / "figure-data.json"
OUT.mkdir(parents=True, exist_ok=True)
DATA.parent.mkdir(parents=True, exist_ok=True)

INK = "#203049"
MUTED = "#5c6977"
BLUE = "#2265a5"
GOLD = "#b86e13"
GREEN = "#14785b"
RED = "#a4445b"
GRID = "#e0e5e9"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 10.5,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.edgecolor": "#b9c2cb",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.facecolor": "white",
    "figure.facecolor": "white",
})


def save(fig: plt.Figure, name: str, description: str) -> None:
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", pad_inches=0.12,
                metadata={"Title": description, "Author": "Dom the Developer",
                          "CreationDate": None, "ModDate": None})
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", pad_inches=0.12,
                metadata={"Title": description, "Creator": "Dom the Developer",
                          "Description": description, "Date": None})
    svg_path = OUT / f"{name}.svg"
    svg_path.write_text("\n".join(line.rstrip() for line in svg_path.read_text().splitlines()) + "\n")
    fig.savefig(OUT / f"{name}.png", dpi=190, bbox_inches="tight", pad_inches=0.12,
                metadata={"Title": description, "Author": "Dom the Developer"})
    plt.close(fig)


def residue_growth() -> list[dict]:
    rows = [{"k": k, "base_2_modulus": 2**k, "base_2_pairs": 2**(k-1),
             "base_5_modulus": 5**k, "base_5_pairs": 4 * 5**(k-1)}
            for k in range(1, 13)]
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.24, top=0.80)
    fig.text(0.12, 0.94, "The local relation grows with precision", fontsize=15,
             fontweight="bold", va="top")
    fig.text(0.12, 0.865,
             r"Ordered pairs with $uv\equiv N\;(\mathrm{mod}\;\ell^k)$, where $\gcd(N,\ell)=1$",
             fontsize=10.5)
    ks = [r["k"] for r in rows]
    ax.semilogy(ks, [r["base_5_pairs"] for r in rows], color=GOLD, lw=2.2,
                marker="s", ms=4.8, label=r"Base five: $4\cdot5^{k-1}$")
    ax.semilogy(ks, [r["base_2_pairs"] for r in rows], color=BLUE, lw=2.2,
                marker="o", ms=4.8, label=r"Base two: $2^{k-1}$")
    ax.set_xlim(0.8, 13.0)
    ax.set_ylim(0.65, 9e9)
    ax.set_xticks([1, 2, 4, 6, 8, 10, 12])
    ax.set_xlabel(r"Precision $k$ (digits in the indicated base)", labelpad=8)
    ax.set_ylabel("Compatible ordered pairs · logarithmic scale", labelpad=8)
    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=6))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.grid(axis="y", which="major", color=GRID, lw=0.8, zorder=0)
    ax.legend(loc="upper left", frameon=False, fontsize=10)
    ax.annotate("195,312,500", xy=(12, rows[-1]["base_5_pairs"]),
                 xytext=(-5, 12), textcoords="offset points", ha="right", va="bottom",
                 fontsize=10, color=GOLD, fontweight="bold")
    ax.annotate("2,048", xy=(12, rows[-1]["base_2_pairs"]),
                 xytext=(-5, -20), textcoords="offset points", ha="right", va="top",
                 fontsize=10, color=BLUE, fontweight="bold")
    fig.text(0.12, 0.09, "Each compatible pair has exactly two or five children at the next digit.",
             fontsize=9.7, color=MUTED)
    fig.text(0.12, 0.045, "Congruence alone; no factor-range or primality constraints are imposed.",
             fontsize=9.7, color=MUTED)
    save(fig, "residue-counts", "Exact local residue-pair counts in base two and base five")
    return rows


def product_mod(lower: int, upper: int, modulus: int) -> int:
    r = 1
    for j in range(lower, upper + 1):
        r = r * j % modulus
    return r


def terminal_windows() -> list[dict]:
    rows = []
    for q, p in [(409, 1607), (409, 1657)]:
        N = q * p
        b = N.bit_length()
        B = math.isqrt(N)
        w = b*b
        L = max(2, B-w)
        r = product_mod(L, B, N)
        g = math.gcd(N, r)
        rows.append({"N": N, "q": q, "p": p, "bits": b, "B": B,
                     "width": w, "lower": L, "upper": B,
                     "integer_terms": B-L+1, "residue": r, "gcd": g,
                     "B_mod_q": B % q,
                     "neighboring_multiples": [q, 2*q]})
    assert [(r["lower"], r["upper"], r["gcd"]) for r in rows] == [
        (410, 810, 1), (423, 823, 409)]
    assert rows[0]["residue"] == 269751
    fig, axs = plt.subplots(2, 3, figsize=(8.4, 5.45),
                             gridspec_kw={"width_ratios": [2.25, 1, 1]})
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.21, top=0.75,
                         wspace=0.28, hspace=0.90)
    fig.text(0.07, 0.965, "The same terminal width can miss or hit a factor", fontsize=15,
             fontweight="bold", va="top")
    fig.text(0.07, 0.895, r"Both inputs have $b=20$, $q=409$, and $w=b^2=400$.", fontsize=10.5)
    fig.text(0.07, 0.85, "Each selected interval includes 401 integers. The edge panels are expanded.",
             fontsize=10, color=MUTED)
    for col, title in enumerate(["Whole interval", "Left edge · expanded", "Right edge · expanded"]):
        axs[0, col].set_title(title, fontsize=10.2, pad=12, color=MUTED)
    for ri, row in enumerate(rows):
        color = RED if row["gcd"] == 1 else GREEN
        L, B, q = row["lower"], row["upper"], row["q"]
        for ci, ax in enumerate(axs[ri]):
            ax.set_ylim(-0.70, 0.7)
            ax.set_yticks([])
            ax.spines["left"].set_visible(False)
            ax.spines["bottom"].set_visible(False)
            ax.tick_params(axis="x", length=0, labelsize=9)
            ax.axhline(0, color="#c9d0d7", lw=1.3, zorder=0)
            ax.plot([L, B], [0, 0], color=color, alpha=0.22, lw=17,
                    solid_capstyle="butt", zorder=1)
            for edge in [L, B]:
                ax.plot([edge, edge], [-0.20, 0.20], color=color, lw=1.8, zorder=3)
            for multiple in [q, 2*q]:
                ax.plot([multiple, multiple], [-0.26, 0.26], color=INK, lw=1.1, ls=(0,(2,2)), zorder=2)
                inside = L <= multiple <= B
                ax.scatter([multiple], [0], marker="D", s=42,
                           facecolor=GREEN if inside else "white",
                           edgecolor=GREEN if inside else INK, lw=1.1, zorder=4)
            if ci == 0:
                ax.set_xlim(385, 845)
                ax.set_xticks([409, 600, 818])
                ax.text((L+B)/2, 0.31, f"[{L}, {B}]", ha="center", fontsize=11,
                        color=color, fontweight="bold")
                ax.text(0, 1.03, f"N = {row['N']:,} = 409 × {row['p']:,}",
                        transform=ax.transAxes, fontsize=10.5, color=INK)
                result = "gcd = 1  ·  no factor" if row["gcd"] == 1 else "gcd = 409  ·  factor recovered"
                ax.text(0, -0.33, result, transform=ax.transAxes, fontsize=10,
                        color=color, fontweight="bold")
            elif ci == 1:
                ax.set_xlim(405, 430)
                ax.set_xticks([409, 423])
                ax.annotate(f"L = {L}", xy=(L, 0.2), xytext=(0, 18),
                            textcoords="offset points", ha="center", color=color,
                            fontsize=9)
                ax.text(409, -0.43, "q", ha="center", fontsize=10)
            else:
                ax.set_xlim(804, 831)
                ax.set_xticks([810, 818, 827])
                ax.annotate(f"B = {B}", xy=(B, 0.2), xytext=(0, 18),
                            textcoords="offset points", ha="center", color=color,
                            fontsize=9)
                ax.text(818, -0.43, "2q", ha="center", fontsize=10)
    fig.text(0.07, 0.09,
             r"Exact criterion: $\gcd(N,R)=q$ if and only if $B\,\mathrm{mod}\,q\leq w$.",
             fontsize=10.6)
    fig.text(0.07, 0.035, "Failure: 401 > 400.    Success: 5 ≤ 400.    Diamonds mark multiples of q.",
             fontsize=10, color=MUTED)
    save(fig, "terminal-windows", "Exact terminal-product failure and success with q equal to 409")
    return rows


def base_five_lifts() -> list[dict]:
    N, base, u, v = 77, 5, 1, 2
    children = []
    for alpha in range(base):
        for beta in range(base):
            a, z = u+alpha*base, v+beta*base
            if (a*z-N) % 25 == 0:
                children.append({"alpha": alpha, "beta": beta, "u": a, "v": z,
                                 "integer_product": a*z, "residue_mod_25": a*z % 25,
                                 "is_integer_factor_pair": a*z == N})
    assert [(r["u"], r["v"]) for r in children] == [(1,2),(6,17),(11,7),(16,22),(21,12)]
    fig, (ax, side) = plt.subplots(1, 2, figsize=(7.5, 4.9),
                                  gridspec_kw={"width_ratios": [2.3, 1]})
    fig.subplots_adjust(left=0.10, right=0.97, bottom=0.20, top=0.76, wspace=0.25)
    fig.text(0.10, 0.96, "Five lifts preserve the same product residue", fontsize=15,
             fontweight="bold", va="top")
    fig.text(0.10, 0.87, r"$N=77$: the pair $(1,2)$ modulo $5$ has five children modulo $25$.",
             fontsize=10.5)
    for row in children:
        color = GREEN if row["is_integer_factor_pair"] else BLUE
        ax.scatter([row["u"]], [row["v"]], s=80 if row["is_integer_factor_pair"] else 46,
                   color=color, edgecolor="white", linewidth=0.7, zorder=3)
        offset = {1:(8,8),6:(8,7),11:(8,8),16:(-7,-20),21:(-7,8)}[row["u"]]
        ha = "right" if row["u"] in [16,21] else "left"
        ax.annotate(f"({row['u']}, {row['v']})", xy=(row["u"],row["v"]),
                    xytext=offset, textcoords="offset points", ha=ha, va="bottom",
                    fontsize=10.3, color=color,
                    fontweight="bold" if row["is_integer_factor_pair"] else "normal")
    ax.set_xlim(-0.5, 25)
    ax.set_ylim(-0.5, 25)
    ax.set_xticks([0,5,10,15,20,25])
    ax.set_yticks([0,5,10,15,20,25])
    ax.set_xlabel(r"First lifted residue $u'$", labelpad=7)
    ax.set_ylabel(r"Second lifted residue $v'$", labelpad=7)
    ax.grid(color=GRID, lw=0.8)
    side.set_axis_off()
    side.text(0, 0.96, "Integer products", fontsize=11.5, fontweight="bold")
    for i, row in enumerate(children):
        y = 0.79-0.135*i
        color = GREEN if row["is_integer_factor_pair"] else INK
        side.text(0, y, f"{row['u']} × {row['v']} = {row['integer_product']}", fontsize=11,
                  color=color, fontweight="bold" if row["is_integer_factor_pair"] else "normal")
    side.text(0, 0.03, r"All are $2\;(\mathrm{mod}\;25)$.", fontsize=10.5, color=MUTED)
    fig.text(0.10, 0.075, "Green identifies the exact integer product 77; the other four satisfy only the congruence.",
             fontsize=9.5, color=MUTED)
    save(fig, "base-five-lifts", "The five lifts of the pair (1,2) for N=77 from modulus 5 to modulus 25")
    return children


def main() -> None:
    data = {
        "author": "Dom the Developer",
        "scope": "Exact illustrations of stated arithmetic identities; not a performance benchmark",
        "residue_count_hypotheses": "k>=1; prime base ell; gcd(N,ell)=1; ordered pairs modulo ell^k",
        "residue_growth": residue_growth(),
        "terminal_windows": terminal_windows(),
        "base_five_lifts": base_five_lifts(),
        "figure_files": [f"{name}.{ext}" for name in
                         ["residue-counts", "terminal-windows", "base-five-lifts"]
                         for ext in ["pdf", "svg", "png"]],
    }
    DATA.write_text(json.dumps(data, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"figures": str(OUT), "data": str(DATA), "files": data["figure_files"]}, indent=2))


if __name__ == "__main__":
    main()
