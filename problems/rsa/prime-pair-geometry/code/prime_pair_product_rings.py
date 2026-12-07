"""A reversible product-radius encoding and illustrative geometry plots.

By Dom the Developer.
This is a coordinate construction, not an N-only factorization algorithm.
Checks use generated, already-known prime pairs through 199.
Dependencies: numpy, matplotlib. All algebra checks use exact fractions.
"""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle, Polygon

PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
K, LIMIT = 289, 199
INK, MUTED = "#162b49", "#53677f"
BLUE, RED, TEAL = "#2568b1", "#c9553f", "#008478"

def primes_up_to(n):
    flags = np.ones(n+1, dtype=bool)
    flags[:2] = False
    for k in range(2, isqrt(n)+1):
        if flags[k]:
            flags[k*k::k] = False
    return np.flatnonzero(flags)

def ring_point(p, q, k=K):
    p, q = np.asarray(p), np.asarray(q)
    n = p*q
    r = n/(n+k)
    return r*(p*p-q*q)/(p*p+q*q), r*(2*n)/(p*p+q*q)

def exact_ring_point(p, q, k=K):
    n = p*q
    r = Fraction(n, n+k)
    return r, r*Fraction(p*p-q*q,p*p+q*q), r*Fraction(2*n,p*p+q*q)

def triangle_point(p, q, c=17):
    p, q = np.asarray(p), np.asarray(q)
    return p/(p+q+c), q/(p+q+c)

primes = primes_up_to(LIMIT)
P, Q = np.meshgrid(primes, primes)
N = P*Q
X, Y = ring_point(P, Q)

# These are exact identity/round-trip checks on known inputs, not factoring runs.
coordinates, products = set(), set()
for p in map(int, primes):
    for q in map(int, primes):
        n = p*q
        r,x,y = exact_ring_point(p,q)
        assert x*x+y*y == r*r
        assert 0 < r < 1 and y > 0
        assert Fraction(K)*r/(1-r) == n
        p2, q2 = n*(r+x)/y, n*(r-x)/y
        assert p2.denominator == q2.denominator == 1
        assert p2.numerator == p*p and q2.numerator == q*q
        assert isqrt(p2.numerator) == p and isqrt(q2.numerator) == q
        a,b,w = Fraction(p,p+q+17),Fraction(q,p+q+17),Fraction(17,p+q+17)
        assert a+b+w == 1 and Fraction(17*17)*a*b/(w*w) == n
        assert 17*a/w == p and 17*b/w == q
        coordinates.add((x,y))
        products.add(n)

report = {
    "purpose": "Exact checks of coordinate identities on known small prime pairs; not an N-only factorizer",
    "scale_K": K,
    "maximum_prime": LIMIT,
    "prime_count": len(primes),
    "ordered_pairs_checked": int(P.size),
    "distinct_exact_points": len(coordinates),
    "distinct_products_and_radii": len(products),
    "circle_identity_checks_passed": int(P.size),
    "exact_circle_round_trips_passed": int(P.size),
    "exact_triangle_round_trips_passed": int(P.size),
    "general_containment": "X^2+Y^2 = (N/(N+K))^2 < 1 for p,q,K>0",
    "general_factorization_algorithm_established": False,
}
(PROJECT/"artifacts"/"initial_checks.json").write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))

plt.rcParams.update({
    "font.family":"DejaVu Sans", "mathtext.fontset":"dejavusans",
    "font.size":12, "text.color":INK, "axes.labelcolor":INK,
    "xtick.color":MUTED, "ytick.color":MUTED, "axes.titleweight":"bold",
})
norm = LogNorm(vmin=4,vmax=LIMIT**2)
theta = np.linspace(0,np.pi,1001)

fig = plt.figure(figsize=(11.2,8.5),facecolor="white")
fig.text(.5,.954,"Make the radius a known function of N",ha="center",va="top",
         fontsize=25,weight="bold")
fig.text(.5,.895,r"$r(N)=N/(N+289)$   ·   Product chooses the ring; ratio chooses the position",
         ha="center",fontsize=13.5,color=MUTED)
ax = fig.add_axes([.07,.245,.86,.60])
ax.set_aspect("equal")
ax.set_xlim(-1.07,1.07)
ax.set_ylim(-.055,1.075)
ax.fill_between(np.cos(theta),np.sin(theta),0,color="#f3f7fb",zorder=0)
ax.plot(np.cos(theta),np.sin(theta),color=INK,lw=2,zorder=2)
for n in [15,77,221,481,1763]:
    r=n/(n+K)
    ax.plot(r*np.cos(theta),r*np.sin(theta),color=RED if n==221 else "#bacbdc",
            lw=1.9 if n==221 else 1,alpha=.95,zorder=2)
pts=ax.scatter(X.ravel(),Y.ravel(),c=N.ravel(),cmap="viridis",norm=norm,
               s=11,alpha=.80,linewidths=0,zorder=3)
for p,q in [(17,13),(13,17)]:
    x,y=ring_point(p,q)
    ax.scatter([x],[y],s=90,facecolor="white",edgecolor=RED,lw=2,zorder=6)
ax.annotate("Known from N alone:\nN = 221  →  r = 13/30",xy=(-.36,.24),xytext=(-.91,.53),
            ha="left",fontsize=13,color=RED,
            bbox=dict(boxstyle="round,pad=.35",fc="white",ec="#ecd0c8"),
            arrowprops=dict(arrowstyle="-",color=RED,lw=1.3),zorder=7)
x,y=ring_point(17,13)
ax.annotate("Prime point (17, 13)\nAngle still needs to be located",xy=(x,y),xytext=(.31,.30),
            ha="left",fontsize=12,color=INK,
            bbox=dict(boxstyle="round,pad=.35",fc="white",ec="#d4dfeb"),
            arrowprops=dict(arrowstyle="-",color=RED,lw=1.3),zorder=7)
ax.axhline(0,color=INK,lw=1)
ax.spines[["top","right","left","bottom"]].set_visible(False)
ax.set_xticks([-1,-.5,0,.5,1])
ax.set_yticks([0,.5,1])
ax.tick_params(length=0,pad=6)
ax.set_xlabel("Mapped X  ·  q > p on the left; p > q on the right",labelpad=10)
ax.set_ylabel("Mapped Y",labelpad=9)
cax=fig.add_axes([.27,.155,.46,.018])
cb=fig.colorbar(pts,cax=cax,orientation="horizontal")
cb.set_ticks([4,100,1000,10000,39601])
cb.set_ticklabels(["4","100","1,000","10,000","39,601"])
cb.minorticks_off()
cb.outline.set_visible(False)
cb.ax.tick_params(length=0,labelsize=11)
cb.set_label("Color = product N = pq",fontsize=12,labelpad=7)
fig.text(.5,.057,"Shown: all 2,116 ordered prime pairs with p, q ≤ 199; only the upper half of the disk is used.",
         ha="center",fontsize=10.8,color=MUTED)
fig.text(.5,.027,"All finite pairs stay inside the unit circle. The marked factors are known inputs used to illustrate the map.",
         ha="center",fontsize=10.5,color=MUTED)
fig.savefig(OUT/"prime_pair_product_rings.png",dpi=175,facecolor="white")
plt.close(fig)

# A small example makes the remaining selection problem visible in both shapes.
n=221
r=n/(n+K)
fig=plt.figure(figsize=(13.4,7.4),facecolor="white")
fig.text(.5,.956,"One product, two shapes, a remaining point to select",ha="center",va="top",
         fontsize=23,weight="bold")
fig.text(.5,.90,"Illustration: N = 221. Blue curves are computable from N; red points use the known pair 13 × 17.",
         ha="center",fontsize=12,color=MUTED)
ax=fig.add_axes([.06,.225,.41,.61])
ax.set_aspect("equal")
ax.set_xlim(-.55,.55)
ax.set_ylim(-.075,.58)
ax.plot(r*np.cos(theta),r*np.sin(theta),color=BLUE,lw=2.3)
ax.plot([-r,r],[0,0],color="#c9d4df",lw=1)
ax.plot([0,0],[0,r],color="#b6c7d9",ls="--",lw=1.4)
ax.text(-.025,.19,"r = 13/30",ha="right",color=BLUE,fontsize=12)
for p,label,xytext in [(13,"(13, 17)",(-.49,.50)),(17,"(17, 13)",(.18,.50))]:
    x,y=ring_point(p,n/p)
    ax.scatter([x],[y],s=90,fc="white",ec=RED,lw=2,zorder=5)
    ax.annotate(label,xy=(x,y),xytext=xytext,color=RED,fontsize=12,
                arrowprops=dict(arrowstyle="-",color=RED,lw=1),zorder=6)
ax.scatter([0],[r],s=70,fc="white",ec=MUTED,lw=1.5,zorder=4)
for p in [5,8,30,60]:
    x,y=ring_point(p,n/p)
    ax.scatter([x],[y],s=29,c="#9cabbd",zorder=3)
ax.annotate(r"Top: $(\sqrt{221},\sqrt{221})$"+"\nA real pair, not a prime pair",xy=(0,r),xytext=(.11,.08),
            fontsize=11,color=MUTED,ha="left",
            arrowprops=dict(arrowstyle="-",color=MUTED,lw=.9),zorder=6)
ax.axis("off")
ax.set_title("Circle: known radius, unknown angle",fontsize=15,pad=9)
ax=fig.add_axes([.56,.215,.38,.62])
ax.set_aspect("equal")
ax.set_xlim(-.07,1.07)
ax.set_ylim(-.07,1.07)
ax.add_patch(Polygon([[0,0],[1,0],[0,1]],fc="#f4f7fb",ec=INK,lw=1.6))
p_values=np.geomspace(.0001,2210000,2001)
a,b=triangle_point(p_values,n/p_values)
ax.plot(a,b,color=BLUE,lw=2.3)
for p,label,delta in [(13,"(13, 17)",(-.29,.12)),(17,"(17, 13)",(.12,-.14))]:
    a,b=triangle_point(p,n/p)
    ax.scatter([a],[b],s=80,fc="white",ec=RED,lw=2,zorder=4)
    ax.annotate(label,xy=(a,b),xytext=(a+delta[0],b+delta[1]),fontsize=11,color=RED,
                arrowprops=dict(arrowstyle="-",color=RED,lw=1),zorder=5)
ax.text(.56,.58,"a + b = 1",rotation=-45,ha="center",fontsize=11,color=MUTED)
ax.text(.5,-.065,"a = p / (p + q + 17)",ha="center",fontsize=11)
ax.text(-.065,.5,"b = q / (p + q + 17)",rotation=90,va="center",fontsize=11)
ax.set_xticks([])
ax.set_yticks([])
ax.spines[["top","right","bottom","left"]].set_visible(False)
ax.set_title("Triangle: known curve, unknown point",fontsize=15,pad=9)
fig.text(.265,.17,r"$r=\frac{N}{N+289}$",ha="center",fontsize=19,color=BLUE)
fig.text(.755,.17,r"$ab=\frac{N}{17^2}(1-a-b)^2$",ha="center",fontsize=19,color=BLUE)
fig.text(.5,.060,"Geometry determines a continuous set of real pairs. The remaining task is to select its prime pair efficiently.",
         ha="center",fontsize=12,color=INK)
fig.savefig(OUT/"prime_pair_shape_comparison.png",dpi=175,facecolor="white")
plt.close(fig)
