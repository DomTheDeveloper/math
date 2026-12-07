"""Exact, reversible prime-pair coordinates inside a unit circle.

By Dom the Developer. Plots every ordered pair of primes up to 199.
Containment holds for every pair of positive finite real numbers.
Dependencies: numpy, matplotlib.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle
from matplotlib import patheffects

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
SCALE, LIMIT = 17.0, 199
INK, MUTED, BG = "#14233d", "#52627a", "#ffffff"
BOUNDARY, GRID, ACCENT = "#183a63", "#cbd8e7", "#c34b45"

def primes_up_to(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for k in range(2, int(limit**0.5) + 1):
        if sieve[k]:
            sieve[k*k::k] = False
    return np.flatnonzero(sieve)

def square_to_disk(u, v):
    u, v = np.asarray(u), np.asarray(v)
    return u*np.sqrt(1-v*v/2), v*np.sqrt(1-u*u/2)

def prime_to_disk(p, q, scale=SCALE):
    p, q = np.asarray(p), np.asarray(q)
    return square_to_disk((p-scale)/(p+scale), (q-scale)/(q+scale))

def disk_to_prime(x, y, scale=SCALE):
    x, y = np.asarray(x), np.asarray(y)
    d = x*x-y*y
    t = np.sqrt(1-x*x-y*y+d*d/4)
    u = np.sqrt(2)*x/np.sqrt(1+d/2+t)
    v = np.sqrt(2)*y/np.sqrt(1-d/2+t)
    return scale*(1+u)/(1-u), scale*(1+v)/(1-v)

primes = primes_up_to(LIMIT)
P, Q = np.meshgrid(primes, primes)
N = P*Q
X, Y = prime_to_disk(P, Q)
norm, cmap = LogNorm(vmin=4, vmax=LIMIT**2), plt.get_cmap("viridis")
tick_primes = [2, 5, 11, 17, 37, 97, 199]
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 13,
    "mathtext.fontset": "dejavusans", "svg.fonttype": "none",
    "axes.titleweight": "bold", "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED,
})

def add_disk(ax, detailed=True):
    ax.set_aspect("equal")
    ax.set_xlim(-1.20, 1.20)
    ax.set_ylim(-1.16, 1.20)
    ax.axis("off")
    ax.add_patch(Circle((0,0), 1, facecolor="#f4f7fc", edgecolor=BOUNDARY,
                        linewidth=2.8, zorder=1))
    z = np.linspace(-1,1,801)
    for prime in [2,3,5,7,11,17,23,37,53,97,199]:
        c = (prime-SCALE)/(prime+SCALE)
        a,b = square_to_disk(c*np.ones_like(z),z)
        ax.plot(a,b,color=GRID,lw=.8,zorder=2)
        a,b = square_to_disk(z,c*np.ones_like(z))
        ax.plot(a,b,color=GRID,lw=.8,zorder=2)
    pts = ax.scatter(X.ravel(),Y.ravel(),c=N.ravel(),cmap=cmap,norm=norm,
                     s=13 if detailed else 7,alpha=.85,linewidths=0,zorder=3)
    # Center axes are q=17 horizontally and p=17 vertically.
    for start,end in [((-1.04,0),(1.11,0)),((0,-1.04),(0,1.11))]:
        ax.annotate("",xy=end,xytext=start,
                    arrowprops=dict(arrowstyle="->",color=INK,lw=1.35),zorder=5)
    ax.text(1.145,0,"$p$",ha="center",va="center",fontsize=23,weight="bold")
    ax.text(0,1.15,"$q$",ha="center",va="center",fontsize=23,weight="bold")
    pe = [patheffects.withStroke(linewidth=3.8,foreground="#f4f7fc")]
    for prime in tick_primes:
        t = (prime-SCALE)/(prime+SCALE)
        ax.plot([t,t],[-.013,.013],color=INK,lw=1.15,zorder=6)
        ax.plot([-.013,.013],[t,t],color=INK,lw=1.15,zorder=6)
        if prime != SCALE:
            ax.text(t,-.035,str(prime),ha="center",va="top",fontsize=11.5,
                    zorder=7,path_effects=pe)
            ax.text(-.034,t,str(prime),ha="right",va="center",fontsize=11.5,
                    zorder=7,path_effects=pe)
        else:
            ax.text(.020,-.036,"17",ha="left",va="top",fontsize=11.5,
                    zorder=7,path_effects=pe)
    if detailed:
        configs = [((3,5),(-.80,-.80)),((13,37),(-.79,.68)),
                   ((97,199),(.42,1.015))]
        for (p,q),label_xy in configs:
            x,y = prime_to_disk(p,q)
            ax.scatter([x],[y],s=90,facecolor="white",edgecolor=ACCENT,lw=2,zorder=8)
            ax.annotate(f"({p}, {q})\n$pq = {p*q:,}$",xy=(x,y),xytext=label_xy,
                        ha="left",va="center",fontsize=13,color=INK,
                        bbox=dict(boxstyle="round,pad=.35",fc="white",ec="#d9e2ec",lw=.8),
                        arrowprops=dict(arrowstyle="-",color=ACCENT,lw=1.3,
                                        shrinkA=5,shrinkB=7,connectionstyle="arc3,rad=.07"),
                        zorder=9)
    return pts

def add_colorbar(fig,cax,pts):
    cb = fig.colorbar(pts,cax=cax,orientation="horizontal")
    cb.set_ticks([4,100,1000,10000,39601])
    cb.set_ticklabels(["4","100","1,000","10,000","39,601"])
    cb.minorticks_off()
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=11,length=0,pad=5)
    cb.set_label("Color shows the product  N = pq",fontsize=12,labelpad=9)

fig = plt.figure(figsize=(10.5,12.4),facecolor=BG)
fig.text(.5,.962,"Every prime pair, inside one circle",ha="center",va="top",
         fontsize=24,weight="bold")
fig.text(.5,.922,"Prime-labelled curved coordinates · 2,116 ordered pairs shown",
         ha="center",va="top",fontsize=13,color=MUTED)
ax = fig.add_axes([.055,.17,.89,.74])
pts = add_disk(ax)
add_colorbar(fig,fig.add_axes([.245,.129,.51,.014]),pts)
fig.text(.5,.050,"Displayed sample: all primes 2 ≤ p, q ≤ 199, including p = q.",
         ha="center",fontsize=11.5,color=MUTED)
fig.text(.5,.026,"Every finite prime pair stays inside. Center: (p, q) = (17, 17).",
         ha="center",fontsize=11.5,color=INK)
fig.savefig(OUT/"prime_pair_circle.png",dpi=190,facecolor=BG)
fig.savefig(OUT/"prime_pair_circle.svg",facecolor=BG)
plt.close(fig)

fig = plt.figure(figsize=(15.6,8.2),facecolor=BG)
fig.suptitle("The same prime pairs: straight grid → circular grid",fontsize=23,
             weight="bold",y=.965)
left = fig.add_axes([.065,.205,.355,.655])
left.set_aspect("equal")
left.scatter(P.ravel(),Q.ravel(),c=N.ravel(),cmap=cmap,norm=norm,
             s=10,alpha=.85,linewidths=0)
left.set(xlim=(0,207),ylim=(0,207),xlabel="$p$  (ordinary prime coordinate)",
         ylabel="$q$  (ordinary prime coordinate)")
left.set_xticks([2,37,73,113,157,199])
left.set_yticks([2,37,73,113,157,199])
left.grid(alpha=.18)
left.set_axisbelow(True)
left.spines[["top","right"]].set_visible(False)
left.set_title("Before: Cartesian prime grid",fontsize=16,pad=13)
right = fig.add_axes([.525,.19,.415,.67])
pts = add_disk(right,detailed=False)
right.set_title("After: every pair stays inside",fontsize=16,pad=0)
fig.text(.485,.53,"→",fontsize=40,color=BOUNDARY,ha="center")
add_colorbar(fig,fig.add_axes([.30,.105,.40,.016]),pts)
fig.text(.5,.023,"Both panels show all 2,116 ordered prime pairs with p, q ≤ 199. "
         "The circular construction works for arbitrarily large primes.",
         ha="center",fontsize=11,color=MUTED)
fig.savefig(OUT/"prime_pair_comparison.png",dpi=160,facecolor=BG)
plt.close(fig)

p_back,q_back = disk_to_prime(X,Y)
u,v = (P-SCALE)/(P+SCALE),(Q-SCALE)/(Q+SCALE)
report = {
    "sample_prime_count": int(len(primes)),
    "ordered_pair_count": int(P.size),
    "maximum_plotted_radius": float(np.sqrt(X*X+Y*Y).max()),
    "maximum_inverse_error": float(max(abs(p_back-P).max(),abs(q_back-Q).max())),
    "maximum_containment_identity_error": float(abs(
        (1-X*X-Y*Y)-(1-u*u)*(1-v*v)).max()),
    "all_sample_points_strictly_inside": bool(np.all(X*X+Y*Y<1)),
    "scale": SCALE,
    "identity": "1 - X^2 - Y^2 = (1-u^2)(1-v^2) > 0",
}
print(json.dumps(report,indent=2))
