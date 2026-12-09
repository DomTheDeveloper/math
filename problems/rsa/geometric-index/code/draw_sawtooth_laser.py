"""Exact small sawtooth and a supplied-mirror illustration; Dom the Developer.

The blue curve is a data reference, not a reflective boundary. The target
pair supplies the mirror position. This does not select a mirror from N.
OEIS A339116 is reindexed here so that the product 6 has index 1.
"""
from pathlib import Path
from fractions import Fraction
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc, FancyBboxPatch
from matplotlib.offsetbox import AnnotationBbox, DrawingArea

ROOT = Path(__file__).resolve().parent
PRIMES = [2, 3, 5, 7, 11, 13, 17]
ROWS = []
for j, p in enumerate(PRIMES):
    for q in PRIMES[:j]:
        ROWS.append((len(ROWS) + 1, p, q, p * q))
TARGET_N = 119
TARGET = next(row for row in ROWS if row[3] == TARGET_N)
TARGET_I, P, Q, _ = TARGET
assert TARGET == (19, 17, 7, 119)
assert TARGET_N.bit_length() == 7 and max(r[3] for r in ROWS) < 256
crossings = []
for left, right in zip(ROWS, ROWS[1:]):
    i0, _, _, n0 = left
    _, _, _, n1 = right
    if min(n0, n1) < TARGET_N < max(n0, n1):
        x = Fraction(i0) + Fraction(TARGET_N - n0, n1 - n0)
        if x < TARGET_I:
            crossings.append(x)
assert crossings == [Fraction(189, 13), Fraction(1659, 109)]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12,
    "axes.spines.top": False, "axes.spines.right": False,
    "svg.fonttype": "none", "svg.hashsalt": "sawtooth-laser-119", "pdf.fonttype": 42})
INK, BLUE, RED = "#14283e", "#326aab", "#e13842"
AMBER, MUTED, SILVER = "#bc7d19", "#617387", "#b8c5d1"
fig = plt.figure(figsize=(16, 9), facecolor="#fcfdff")
fig.text(.066, .949, "SAWTOOTH + LASER", color=INK, fontsize=25, weight="bold")
fig.text(.066, .902, r"A 7-bit example:  $N=119=7\times17$  maps to pair index  $i=19$", color=MUTED, fontsize=16)
ax = fig.add_axes([.075, .282, .615, .538], facecolor="white")
ax.set_xlim(0, 22.2); ax.set_ylim(0, 245); ax.set_axisbelow(True)
ax.grid(axis="y", color="#e2e9f1", linewidth=.8)
ax.grid(axis="x", color="#f0f4f8", linewidth=.65)
for p in [5, 11, 17]:
    group = [r for r in ROWS if r[1] == p]
    ax.axvspan(group[0][0] - .5, group[-1][0] + .5, color=BLUE, alpha=.035, zorder=0)
ax.plot([r[0] for r in ROWS], [r[3] for r in ROWS], color=BLUE, linewidth=2.4,
        marker="o", markersize=5, markerfacecolor="white", markeredgewidth=1.6, zorder=3)
ax.set_xticks(range(1, 22)); ax.set_yticks([0, 50, 100, 119, 150, 200, 240])
ax.tick_params(axis="both", labelsize=11, colors=MUTED, pad=7)
ax.set_xlabel(r"Pair index $i$", fontsize=16, color=INK, labelpad=15)
ax.set_ylabel(r"Product $N=pq$", fontsize=16, color=INK, labelpad=15)
for tick in ax.get_xticklabels():
    if tick.get_text() == "19": tick.set_color(RED); tick.set_weight("bold"); tick.set_fontsize(13)
for tick in ax.get_yticklabels():
    if tick.get_text() == "119": tick.set_color(RED); tick.set_weight("bold"); tick.set_fontsize(13)
for spine in ("left", "bottom"):
    ax.spines[spine].set_color("#9baabd"); ax.spines[spine].set_linewidth(1.1)

for width, alpha in [(9, .07), (5, .13), (2.5, 1.)]:
    ax.plot([0, TARGET_I, TARGET_I], [TARGET_N, TARGET_N, 0], color=RED,
            linewidth=width, alpha=alpha, zorder=5, solid_capstyle="round")
for a, b in [((3.5,119),(6.5,119)), ((9.5,119),(12.5,119)),
             ((16.6,119),(18.4,119)), ((19,90),(19,53))]:
    ax.annotate("", xy=b, xytext=a, arrowprops={"arrowstyle":"-|>",
                "color":RED, "lw":2.1, "mutation_scale":18}, zorder=6)
ax.scatter([0,TARGET_I], [TARGET_N,0], s=[95,100], c=[RED,"white"],
           edgecolors=RED, linewidths=2, zorder=9, clip_on=False)
ax.text(6.5,126,"laser from N = 119",color=RED,fontsize=13,weight="bold",ha="center",va="bottom")

# A display-space glyph is necessary: the two data axes have different scales.
mirror = DrawingArea(34,34,0,0)
mirror.add_artist(Line2D([4,30],[30,4],color=INK,linewidth=8,solid_capstyle="butt"))
mirror.add_artist(Line2D([4,30],[30,4],color=SILVER,linewidth=5.4,solid_capstyle="butt"))
mirror.add_artist(Line2D([3,29],[31,5],color="white",linewidth=1.5))
ax.add_artist(AnnotationBbox(mirror,(TARGET_I,TARGET_N),frameon=False,box_alignment=(.5,.5),pad=0,zorder=8))
ax.scatter([TARGET_I],[TARGET_N],s=38,c=RED,edgecolors="white",linewidths=1.1,zorder=10)
ax.annotate("target sample\n(19, 119)",xy=(19,119),xytext=(20.15,130),color=INK,fontsize=11.5,
            ha="left",va="bottom",bbox={"boxstyle":"round,pad=.35","fc":"#f5f8fc","ec":"#cdd8e5"},
            arrowprops={"arrowstyle":"-","color":MUTED,"lw":1.1},zorder=11)
ax.scatter([float(c) for c in crossings],[119,119],s=72,facecolors="#fffaf0",edgecolors=AMBER,linewidths=1.6,zorder=7)
ax.text(9.6,178,"Other crossings\nare between integer indices",color=AMBER,fontsize=11.5,ha="center",va="center",
        bbox={"boxstyle":"round,pad=.35","fc":"#fffbf4","ec":"#ead5aa"},zorder=10)
for c in crossings:
    ax.annotate("",xy=(float(c),121.5),xytext=(11.55,165),
                arrowprops={"arrowstyle":"-","color":AMBER,"lw":.9},zorder=2)
for i,n,label,offset in [(6,35,"p = 7",(0,10)),(10,77,"p = 11",(0,10)),
                          (15,143,"p = 13",(0,10)),(21,221,"p = 17",(-3,10))]:
    ax.annotate(label,xy=(i,n),xytext=offset,textcoords="offset points",ha="center",va="bottom",color=BLUE,fontsize=11)
ax.legend(handles=[Line2D([0],[0],color=BLUE,lw=2.3,marker="o",mfc="white",label="Prime-product vertices"),
                   Line2D([0],[0],color=RED,lw=2.3,label="Laser path")],loc="lower left",bbox_to_anchor=(0,1.015),
          ncol=2,frameon=False,fontsize=11,borderaxespad=0)

detail = fig.add_axes([.738,.455,.23,.345],facecolor="#f3f6fb")
detail.set_aspect("equal"); detail.set_xlim(-2.25,1.35); detail.set_ylim(-2.05,1.40)
detail.set_xticks([]); detail.set_yticks([])
for spine in detail.spines.values(): spine.set_visible(False)
detail.set_title("THE REFLECTION",fontsize=14,color=INK,weight="bold",pad=15)
detail.plot([-.85,.85],[.85,-.85],color=INK,linewidth=8,solid_capstyle="butt")
detail.plot([-.85,.85],[.85,-.85],color=SILVER,linewidth=5.5,solid_capstyle="butt")
detail.plot([-.04,-1.25],[-.04,-1.25],"--",color=MUTED,linewidth=1.1)
detail.annotate("",xy=(-.03,0),xytext=(-2.05,0),arrowprops={"arrowstyle":"-|>","color":RED,"lw":2.6,"mutation_scale":19})
detail.annotate("",xy=(0,-1.86),xytext=(0,-.04),arrowprops={"arrowstyle":"-|>","color":RED,"lw":2.6,"mutation_scale":19})
detail.add_patch(Arc((0,0),1.15,1.15,theta1=180,theta2=225,color=BLUE,lw=1.4))
detail.add_patch(Arc((0,0),1.15,1.15,theta1=225,theta2=270,color=BLUE,lw=1.4))
detail.text(-.90,-.30,"45°",color=BLUE,fontsize=11,ha="center")
detail.text(-.30,-.91,"45°",color=BLUE,fontsize=11,ha="center")
detail.text(-1.8,.15,"incoming",color=RED,fontsize=11)
detail.text(.15,-1.70,"to i-axis",color=RED,fontsize=11)
detail.text(-1.50,-1.37,"normal",color=MUTED,fontsize=10)
detail.text(.27,.75,"mirror",color=INK,fontsize=11)
fig.text(.738,.405,"A placed 45° mirror turns the\nhorizontal beam straight down.",color=INK,fontsize=12,linespacing=1.5)
fig.text(.738,.302,"Mirror position in this example:\n(19, 119), supplied from the\nknown pair (17, 7).",color=MUTED,fontsize=11.5,linespacing=1.45)

fig.patches.append(FancyBboxPatch((.075,.115),.893,.071,boxstyle="round,pad=.012,rounding_size=.013",
                                 transform=fig.transFigure,fc="#eaf1f9",ec="none",zorder=-1))
fig.text(.095,.143,r"READOUT     $N=119$   $\longrightarrow$   $i=19$   $\longrightarrow$   $(p,q)=(17,7)$",
         color=INK,fontsize=20,va="center",weight="bold")
fig.text(.075,.078,"Pair order: increase p, then q < p; start with i = 1 at N = 6. All shown products fit in 8 bits.",color=MUTED,fontsize=10.5)
fig.text(.075,.043,"Blue curve = reference graph; only the silver patch reflects. Efficient mirror placement from N alone remains open.",color=MUTED,fontsize=10.5)
fig.text(.968,.017,"Dom the Developer",color=MUTED,fontsize=9.5,ha="right")
fig.savefig(ROOT/"sawtooth_laser_119.png",dpi=180,facecolor=fig.get_facecolor())
fig.savefig(ROOT/"sawtooth_laser_119.svg",facecolor=fig.get_facecolor(),metadata={
    "Title":"Small prime-pair sawtooth with a placed laser mirror","Creator":"Dom the Developer",
    "Description":"N=119 at one-based index 19; supplied mirror placement, not an N-only factor-selection algorithm."})
plt.close(fig)
with (ROOT/"sawtooth_points.csv").open("w",newline="") as f:
    writer=csv.writer(f);writer.writerow(["i","p","q","N"]);writer.writerows(ROWS)
print({"point_count":len(ROWS),"target":TARGET,"earlier_crossings":[str(c) for c in crossings],
       "reflection_display_units":"(1,0) -> (0,-1), mirror tangent (1,-1)","figure":str(ROOT/"sawtooth_laser_119.png")})
