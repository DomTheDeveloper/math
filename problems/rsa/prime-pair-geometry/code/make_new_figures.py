"""Additional exact scientific illustrations for Prime-Pair Geometry.

By Dom the Developer. These are visualizations of known pairs and analytic
identities, not experiments in recovering unknown factors.
"""
from pathlib import Path
from math import isqrt
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
K = 289
INK = "#162b49"
MUTED = "#53677f"
BLUE = "#2568b1"
RED = "#c9553f"
TEAL = "#008478"
LIGHT = "#f1f6fb"
GRID = "#c7d6e4"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
    "font.size": 12, "text.color": INK, "axes.labelcolor": INK,
    "axes.edgecolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.titleweight": "bold", "pdf.fonttype": 42,
})


def primes(limit):
    flags = np.ones(limit + 1, dtype=bool)
    flags[:2] = False
    for k in range(2, isqrt(limit) + 1):
        if flags[k]:
            flags[k*k::k] = False
    return np.flatnonzero(flags)


def finish(fig, name):
    for extension in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{extension}", dpi=190, facecolor="white")
    plt.close(fig)


def heading(fig, title, subtitle):
    fig.text(.5, .956, title, ha="center", va="top", fontsize=22, weight="bold")
    fig.text(.5, .899, subtitle, ha="center", va="top", fontsize=12.2, color=MUTED)


def clean_axes(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color=GRID, alpha=.55, linewidth=.8)
    ax.set_axisbelow(True)


def equilateral(p, q, c=17):
    total = p + q + c
    a, b, w = p/total, q/total, c/total
    return b + .5*w, np.sqrt(3)*w/2


ps = primes(97)
P, Q = np.meshgrid(ps, ps)
N = P*Q
norm = LogNorm(vmin=4, vmax=97**2)

# 1. Equilateral geometry and its prime-valued grid.
fig = plt.figure(figsize=(10.6, 8.8), facecolor="white")
heading(fig, "Prime pairs in an equilateral triangle",
        "The same barycentric information, with equal angles")
ax = fig.add_axes([.12, .235, .76, .62])
ax.set_aspect("equal")
h = np.sqrt(3)/2
ax.add_patch(Polygon([[0, 0], [1, 0], [.5, h]], fc=LIGHT, ec=INK, lw=2))
t = np.geomspace(.001, 100000, 600)
for p in [2, 5, 11, 17, 37, 97]:
    x, y = equilateral(p, t)
    ax.plot(x, y, color=GRID, lw=.8, zorder=1)
    x, y = equilateral(t, p)
    ax.plot(x, y, color=GRID, lw=.8, zorder=1)
x, y = equilateral(P, Q)
sc = ax.scatter(x, y, c=N, norm=norm, cmap="viridis", s=17, alpha=.86,
                linewidths=0, zorder=3)
tc = np.geomspace(.0001, 2210000, 1200)
x, y = equilateral(tc, 221/tc)
ax.plot(x, y, color=BLUE, lw=2.3, zorder=2)
for (p, q), xytext in [((13, 17), (.70, .40)), ((17, 13), (.11, .40))]:
    x, y = equilateral(p, q)
    ax.scatter([x], [y], s=95, fc="white", ec=RED, lw=2, zorder=5)
    ax.annotate(f"({p}, {q})", xy=(x, y), xytext=xytext, fontsize=12, color=RED,
                arrowprops=dict(arrowstyle="-", color=RED, lw=1), zorder=6)
ax.text(.5, h+.025, "$w=1$", ha="center", va="bottom", fontsize=14)
ax.text(-.025, -.025, "$a=1$", ha="right", va="top", fontsize=14)
ax.text(1.025, -.025, "$b=1$", ha="left", va="top", fontsize=14)
ax.text(.5, -.075, r"$a=p/(p+q+17),\quad b=q/(p+q+17)$",
        ha="center", fontsize=13)
ax.text(.5, .65, "$N=221$\nknown product curve", ha="center", fontsize=12, color=BLUE)
ax.set_xlim(-.09, 1.09)
ax.set_ylim(-.10, .94)
ax.axis("off")
cax = fig.add_axes([.28, .152, .44, .017])
cb = fig.colorbar(sc, cax=cax, orientation="horizontal")
cb.set_ticks([4, 100, 1000, 9409])
cb.set_ticklabels(["4", "100", "1,000", "9,409"])
cb.minorticks_off()
cb.outline.set_visible(False)
cb.ax.tick_params(length=0)
cb.set_label("Product N = pq", fontsize=12, labelpad=8)
fig.text(.5, .047, "All 625 ordered prime pairs with p, q ≤ 97. Blue: the continuous product contour.",
         ha="center", fontsize=11, color=MUTED)
fig.text(.5, .020, "The affine change of shape preserves the same unresolved prime-point selection task.",
         ha="center", fontsize=10.8, color=MUTED)
finish(fig, "equilateral_prime_grid")

# 2. The product-normalized parabola. N must be retained for inversion.
fig = plt.figure(figsize=(10.6, 8.1), facecolor="white")
heading(fig, "Every normalized product curve is one parabola",
        "For each chosen N, set c = 2√N; retain N when decoding the point")
ax = fig.add_axes([.12, .23, .76, .60])
ax.add_patch(Polygon([[-1, 1], [0, 0], [1, 1]], fc=LIGHT, ec=GRID, lw=1.5))
d = np.linspace(-1, 1, 800)
ax.plot(d, (1+d*d)/2, color=BLUE, lw=3, zorder=3)
examples = [((3, 97), (-.95, .86)), ((5, 23), (-.63, .40)),
            ((11, 11), (-.03, .26)), ((37, 13), (.32, .41)),
            ((97, 3), (.71, .88))]
for (p, q), label in examples:
    D = (np.sqrt(p)-np.sqrt(q))/(np.sqrt(p)+np.sqrt(q))
    T = (1+D*D)/2
    ax.scatter([D], [T], s=80, fc="white", ec=RED, lw=2, zorder=5)
    ax.annotate(f"({p}, {q})\nN = {p*q}", xy=(D, T), xytext=label,
                fontsize=10.8, color=RED, ha="center",
                arrowprops=dict(arrowstyle="-", color=RED, lw=.9), zorder=6)
ax.text(0, 1.05, "$T=(1+D^2)/2$", fontsize=18, ha="center", color=BLUE)
ax.set(xlim=(-1.08, 1.08), ylim=(-.015, 1.13), xlabel="$D=a-b$", ylabel="$T=a+b$")
ax.set_xticks([-1, -.5, 0, .5, 1])
ax.set_yticks([0, .25, .5, .75, 1])
clean_axes(ax)
fig.text(.5, .126, r"$p=\sqrt{N}\,(1+D)/(1-D),\qquad q=\sqrt{N}\,(1-D)/(1+D)$",
         ha="center", fontsize=17, color=INK)
fig.text(.5, .064, "The curve is known. Its prime-producing parameter D still has to be selected from N.",
         ha="center", fontsize=11.5, color=MUTED)
fig.text(.5, .030, "Marked points use known small pairs; different products use different normalizing scales.",
         ha="center", fontsize=10.8, color=MUTED)
finish(fig, "normalized_product_parabola")

# 3. A three-dimensional lift with no extra independent factor information.
fig = plt.figure(figsize=(11.4, 8.6), facecolor="white")
heading(fig, "The product rings, lifted into three dimensions",
        "Height z = log₂(N + 1) is determined by the same radial coordinate")
ax = fig.add_axes([.045, .15, .82, .70], projection="3d")
rr, tt = np.meshgrid(np.linspace(.012, .90, 32), np.linspace(0, np.pi, 65))
zz = np.log2(1 + K*rr/(1-rr))
ax.plot_surface(rr*np.cos(tt), rr*np.sin(tt), zz, cmap="Blues", alpha=.16,
                linewidth=0, antialiased=True, shade=False, zorder=0)
p3 = primes(47)
pp, qq = np.meshgrid(p3, p3)
nn = pp*qq
rad = nn/(nn+K)
xx = rad*(pp*pp-qq*qq)/(pp*pp+qq*qq)
yy = rad*(2*nn)/(pp*pp+qq*qq)
sc = ax.scatter(xx, yy, np.log2(nn+1), c=nn, cmap="viridis",
                norm=LogNorm(vmin=4, vmax=2209), s=17, depthshade=False, alpha=.9)
angles = np.linspace(0, np.pi, 300)
for n in [15, 77, 221, 481, 1763]:
    r = n/(n+K)
    ax.plot(r*np.cos(angles), r*np.sin(angles), np.full_like(angles, np.log2(n+1)),
            color=RED if n==221 else BLUE, lw=2.3 if n==221 else 1.1, alpha=.9)
    if n in [77, 221, 1763]:
        ax.text(-r-.04, 0, np.log2(n+1)+.15, f"N = {n}", color=RED if n==221 else BLUE,
                fontsize=10, ha="right")
ax.view_init(elev=25, azim=-58)
ax.set(xlim=(-1, 1), ylim=(0, 1), zlim=(1.5, 11.8), xlabel="Mapped X", ylabel="Mapped Y",
        zlabel="log₂(N + 1)")
ax.set_box_aspect((2, 1, 1.4))
ax.set_xticks([-1, 0, 1])
ax.set_yticks([.5, 1])  # Avoid overlapping labels where the projected axes meet.
ax.set_zticks([2, 5, 8, 11])
for axis in [ax.xaxis, ax.yaxis, ax.zaxis]:
    axis.pane.set_facecolor((1, 1, 1, 0))
    axis.pane.set_edgecolor((.84, .88, .92, .6))
    axis._axinfo["grid"]["color"] = (.80, .85, .90, .45)
cax = fig.add_axes([.885, .29, .017, .34])
cb = fig.colorbar(sc, cax=cax)
cb.set_ticks([4, 100, 1000, 2209])
cb.set_ticklabels(["4", "100", "1,000", "2,209"])
cb.minorticks_off()
cb.outline.set_visible(False)
cb.set_label("Product N", fontsize=11)
fig.text(.5, .082, r"$z=\log_2\!\left(1+Kr/(1-r)\right),\qquad K=289$",
         ha="center", fontsize=16)
fig.text(.5, .035, "Shown: 225 known ordered prime pairs through 47. Added height visualizes N; it does not select an angle.",
         ha="center", fontsize=10.8, color=MUTED)
finish(fig, "product_rings_3d")

# 4. Analytic radius sensitivity and sufficient precision, not benchmark data.
fig = plt.figure(figsize=(13, 7.4), facecolor="white")
heading(fig, "Radius sensitivity and a sufficient precision bound",
        "Original disk map with s = √N; both panels are analytic calculations")
ax = fig.add_axes([.08, .255, .38, .55])
sigma = np.linspace(1, 3, 800)
Z = 1-4/(sigma+1)**2
ax.axhspan(0, .5, color="#e8f2f4", zorder=0)
ax.plot(sigma, Z, color=BLUE, lw=2.8)
ax.axhline(.5, color=TEAL, lw=1.2, ls="--")
ax.text(2.02, .47, r"$1-Z\geq 1/2$", color=TEAL, fontsize=11, va="top")
for rho in [2, 4, 9, 25]:
    sgm = (np.sqrt(rho)+1/np.sqrt(rho))/2
    z = 1-4/(sgm+1)**2
    ax.scatter([sgm], [z], s=45, fc="white", ec=RED, lw=1.5, zorder=5)
    ax.annotate(f"p/q = {rho}", xy=(sgm, z), xytext=(8, -20 if rho==4 else 11),
                textcoords="offset points", fontsize=10, color=RED)
ax.set(xlim=(1, 3), ylim=(-.02, .82), xlabel=r"$\sigma=(p+q)/(2\sqrt{N})$", ylabel="$Z=R^2$")
ax.set_title("The radius retains the factor sum", fontsize=14, pad=12)
clean_axes(ax)
ax = fig.add_axes([.58, .255, .36, .55])
nbits = np.array([32, 64, 128, 256, 512, 1024, 2048])
b = np.ceil(nbits/2)+4
ax.plot(nbits, b, color=TEAL, lw=2.6, marker="o", markersize=5)
ax.scatter([2048], [1028], s=80, fc="white", ec=RED, lw=2, zorder=6)
ax.annotate("2048 input bits\n1028 precision bits", xy=(2048, 1028), xytext=(1050, 755),
            color=RED, fontsize=11, arrowprops=dict(arrowstyle="-", color=RED, lw=1))
ax.set(xlim=(0, 2150), ylim=(0, 1150), xlabel="Input bit length n", ylabel="Sufficient bits for squared radius Z")
ax.set_xticks([0, 512, 1024, 1536, 2048])
ax.set_title("A linear precision budget", fontsize=14, pad=12)
clean_axes(ax)
fig.text(.27, .16, r"$Z=1-4/(\sigma+1)^2$", ha="center", fontsize=17, color=BLUE)
fig.text(.76, .16, r"$b=\lceil n/2\rceil+4$", ha="center", fontsize=17, color=TEAL)
fig.text(.5, .076, "Sufficient for rounding S under a certified interval with 1 − Z ≥ 1/2 and controlled arithmetic error.",
         ha="center", fontsize=11, color=MUTED)
fig.text(.5, .035, "This is a precision bound, not a method for computing the correct Z and not a runtime measurement.",
         ha="center", fontsize=11, color=MUTED)
finish(fig, "radius_sensitivity_precision")

# 5. Unwrap the circle into radial and angular coordinates.
fig = plt.figure(figsize=(11.2, 7.8), facecolor="white")
heading(fig, "Unwrap the circle: known radius, remaining angle",
        "The radial coordinate orders products; the angular coordinate encodes the factor ratio")
ax = fig.add_axes([.10, .25, .83, .57])
angles = np.degrees(2*np.arctan(Q/P))
rad = N/(N+K)
sc = ax.scatter(angles.ravel(), rad.ravel(), c=N.ravel(), cmap="viridis", norm=norm,
                s=18, alpha=.84, linewidths=0, zorder=3)
r221 = 221/(221+K)
ax.axhline(r221, color=RED, lw=2, zorder=2)
ax.axvline(90, color=BLUE, lw=1.1, ls="--")
ax.text(92, .055, "$p=q$", color=BLUE, fontsize=12)
for p, q in [(17, 13), (13, 17)]:
    angle = np.degrees(2*np.arctan(q/p))
    ax.scatter([angle], [r221], s=95, fc="white", ec=RED, lw=2, zorder=5)
    offset = (-35, -42) if p>q else (14, -42)
    ax.annotate(f"({p}, {q})", xy=(angle, r221), xytext=offset,
                textcoords="offset points", fontsize=11.5, color=RED,
                arrowprops=dict(arrowstyle="-", color=RED, lw=1), zorder=6)
ax.text(7, r221+.025, "N = 221 fixes this entire line", color=RED, fontsize=12,
        bbox=dict(fc="white", ec="none", pad=2), zorder=6)
ax.set(xlim=(0, 180), ylim=(0, 1.01), xlabel="Angle θ in degrees", ylabel="$r=N/(N+289)$")
ax.set_xticks([0, 30, 60, 90, 120, 150, 180])
clean_axes(ax)
fig.text(.5, .15, r"$\theta=2\arctan(q/p),\qquad \tan(\theta/2)=q/p$",
         ha="center", fontsize=17, color=INK)
fig.text(.5, .075, "Shown: 625 known ordered prime pairs through 97. Reflected angles exchange the two factors.",
         ha="center", fontsize=11, color=MUTED)
fig.text(.5, .035, "The selected product identifies a line; its prime-pair angle remains the arithmetic selection problem.",
         ha="center", fontsize=11, color=MUTED)
finish(fig, "radius_angle_coordinates")

print("Created five additional figures in PNG and PDF formats.")
