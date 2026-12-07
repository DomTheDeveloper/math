"""Publication figures and exact toy data for Locating the Sawtooth.

Dom the Developer, December 6, 2026.
The factors are supplied for illustration; this is not a blind factor selector.
"""
from pathlib import Path
from fractions import Fraction
import csv
import json
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
if (ROOT / "paper.tex").exists() or (ROOT / "figures").exists():
    FIG, DATA = ROOT / "figures", ROOT / "artifacts"
else:
    RSA = ROOT.parent
    FIG = RSA / "papers" / "locating-sawtooth" / "figures"
    DATA = RSA / "artifacts" / "locating-sawtooth"
FIG.mkdir(parents=True, exist_ok=True)
DATA.mkdir(parents=True, exist_ok=True)
PRIMES = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59]
N, P, Q, R, S = 91, 13, 7, 6, 4
FEATURES = {"V": (14,91), "T": (15,143), "L": (11,26), "R": (16,34)}
C = {"V":"#148761","T":"#8858BA","L":"#2779BF","R":"#CD811D"}
MARKERS = {"V":"D","T":"^","L":"o","R":"s"}
TEAL, RED, GREY, INK = "#267E85", "#D34B50", "#A7BABD", "#163746"
plt.rcParams.update({
    "font.family":"DejaVu Sans","font.size":8.2,"axes.labelsize":8.2,
    "axes.titlesize":10,"xtick.labelsize":7.4,"ytick.labelsize":7.4,
    "legend.fontsize":7.4,"pdf.fonttype":42,"ps.fonttype":42,
    "svg.fonttype":"none","axes.edgecolor":"#9CAEAE","text.color":INK,
    "axes.labelcolor":INK,"xtick.color":INK,"ytick.color":INK,
})


def row(r):
    b=(r-1)*(r-2)//2
    return (np.arange(b+1,b+r),
            np.array([PRIMES[r-1]*PRIMES[s-1] for s in range(1,r)]))


def crossing(n,r):
    x,y=row(r)
    if not y[0]<=n<=y[-1]: return None
    for xx, yy in zip(x,y):
        if n==yy: return Fraction(int(xx))
    for k in range(len(y)-1):
        if y[k]<n<y[k+1]:
            return Fraction(int(x[k]))+Fraction(int(n-y[k]),int(y[k+1]-y[k]))
    raise AssertionError("No segment located")


def tr(x,y,rot):
    return (-np.asarray(y),np.asarray(x)) if rot else (np.asarray(x),np.asarray(y))


def setup(ax):
    ax.set_facecolor("#FCFDFC")
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(color="#D8E2E2",linewidth=.45)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=4)
    ax.set_box_aspect(1)


def draw(ax,rot=False,detail=False):
    setup(ax)
    for r in range(2,10):
        x,y=row(r)
        xx,yy=tr(x,y,rot)
        color=INK if r==R else TEAL
        alpha=1 if (not detail or r==R) else .42
        if rot: ax.fill_betweenx(x,-y,0,color=color,alpha=.045)
        else: ax.fill_between(x,y,0,color=color,alpha=.045)
        ax.plot(xx,yy,color=color,lw=1.45 if r==R else 1.05,alpha=alpha,zorder=3)
        ax.scatter(xx,yy,s=8,color=color,alpha=alpha,zorder=4)
        if r<9:
            nx,ny=row(r+1)
            rx,ry=tr([x[-1],nx[0]],[y[-1],ny[0]],rot)
            ax.plot(rx,ry,color=GREY,lw=.7,ls=(0,(3,3)),zorder=2)
    if rot: ax.axvline(-N,color=RED,lw=1.2,zorder=5)
    else: ax.axhline(N,color=RED,lw=1.2,zorder=5)
    if not detail:
        for r in range(2,10):
            i=crossing(N,r)
            if i is None: continue
            xx,yy=tr(float(i),N,rot)
            exact=i.denominator==1
            ax.scatter(xx,yy,s=30,marker="D" if exact else "o",
                       facecolor=C["V"] if exact else "white",
                       edgecolor=C["V"] if exact else RED,lw=1.1,zorder=8)
    if detail:
        for key,(x,y) in FEATURES.items():
            xx,yy=tr(x,y,rot)
            ax.axvline(float(xx),color=C[key],ls=(0,(4,3)),lw=1,zorder=6)
            ax.scatter(xx,yy,s=42 if key=="V" else 34,marker=MARKERS[key],
                       color=C[key],edgecolor="white",lw=.8,zorder=9)
            offsets0={"L":(-10,-14),"V":(-11,8),"T":(5,7),"R":(6,-7)}
            offsets90={"L":(5,-8),"V":(-4,-15),"T":(-9,7),"R":(-12,7)}
            ax.annotate(key,(xx,yy),xytext=(offsets90 if rot else offsets0)[key],
                        textcoords="offset points",color=C[key],weight="bold",fontsize=10)


def save(fig,name):
    fig.savefig(FIG/(name+".pdf"),bbox_inches="tight",pad_inches=.04)
    fig.savefig(FIG/(name+".png"),dpi=240,bbox_inches="tight",pad_inches=.04)
    fig.savefig(FIG/(name+".svg"),bbox_inches="tight",pad_inches=.04)
    plt.close(fig)


def overview():
    fig,axs=plt.subplots(1,2,figsize=(7.15,3.78))
    fig.subplots_adjust(left=.065,right=.99,bottom=.18,top=.89,wspace=.27)
    for rot,ax in enumerate(axs):
        draw(ax,bool(rot))
        if rot:
            ax.set(xlim=(-465,0),ylim=(0,38),xlabel=r"Rotated product $u=-y$",
                   ylabel=r"Rotated address $v=x$",title=r"(b) $90^\circ$: $u=-N$")
            ax.set_xticks([-400,-300,-200,-100,0])
            ax.annotate(r"$V'=(-91,14)$",(-91,14),xytext=(-350,10.1),
                        fontsize=8,color=C["V"],arrowprops={"arrowstyle":"-","color":C["V"],"lw":.6})
        else:
            ax.set(xlim=(0,38),ylim=(0,465),xlabel=r"Prime-pair address $x=i$",
                   ylabel=r"Product height $y=f(i)$",title=r"(a) $0^\circ$: $y=N$")
            for r in [6,7,8,9]:
                x,y=row(r)
                ax.text(x[-1]-.1,y[-1]+13,f"p={PRIMES[r-1]}",ha="right",fontsize=7,color=TEAL)
            ax.annotate(r"$V=(14,91)$",(14,91),xytext=(4.7,188),
                        fontsize=8,color=C["V"],arrowprops={"arrowstyle":"-","color":C["V"],"lw":.6})
    legend=[
        Line2D([],[],color=TEAL,lw=1.3,marker="o",ms=3,label="Exact samples + rising guides"),
        Line2D([],[],color=GREY,lw=1,ls=(0,(3,3)),label="Row resets"),
        Line2D([],[],color=RED,lw=1.3,label="Known product level"),
    ]
    fig.legend(handles=legend,loc="lower center",ncol=3,bbox_to_anchor=(.51,.015),frameon=False)
    save(fig,"map")


def four_lines():
    fig,axs=plt.subplots(1,2,figsize=(7.15,3.9))
    fig.subplots_adjust(left=.065,right=.99,bottom=.19,top=.88,wspace=.27)
    for rot,ax in enumerate(axs):
        draw(ax,bool(rot),True)
        if rot:
            ax.set(xlim=(-166,-10),ylim=(9.4,17.7),xlabel=r"Rotated product $u=-y$",
                   ylabel=r"Rotated address $v=x$",title=r"(b) Fresh vertical guides at $90^\circ$")
            ax.set_xticks([-150,-125,-100,-75,-50,-25])
            ax.text(-158,17.23,r"$V$ guide: $u=-N$",fontsize=7.7,color=C["V"])
        else:
            ax.set(xlim=(9.4,17.7),ylim=(10,166),xlabel=r"Prime-pair address $x=i$",
                   ylabel=r"Product height $y=f(i)$",title=r"(a) Four vertical guides at $0^\circ$")
            ax.set_xticks(range(10,18))
            ax.set_yticks([25,50,75,100,125,150])
            ax.text(9.62,94.6,"N=91",fontsize=8,color=RED)
    legend=[Line2D([],[],color=C[k],lw=1,ls="--",marker=MARKERS[k],ms=4,
                   label=label) for k,label in [
                       ("V","V: product vertex"),("T","T: tooth peak"),
                       ("L","L: row start"),("R","R: next row start")]]
    fig.legend(handles=legend,loc="lower center",ncol=4,bbox_to_anchor=(.51,.015),frameon=False,
               columnspacing=1.1,handlelength=2)
    save(fig,"four-lines")


def exact_data():
    samples=[]
    for r in range(2,10):
        x,y=row(r)
        for s,(xx,yy) in enumerate(zip(x,y),1):
            samples.append([int(xx),int(yy),r,s,PRIMES[r-1],PRIMES[s-1]])
    with (DATA/"samples.csv").open("w",newline="") as f:
        w=csv.writer(f); w.writerow(["address","product","row","column","p","q"]);w.writerows(samples)
    xs=[]
    for r in range(2,len(PRIMES)+1):
        i=crossing(N,r)
        if i is not None:
            xs.append({"row":r,"prime":PRIMES[r-1],"crossing":str(i),"integer":i.denominator==1})
    assert len(xs)==9
    assert [x["prime"] for x in xs if x["integer"]]==[13]
    assert math.gcd(91,143)==13
    assert crossing(115,6)==Fraction(188,13)
    assert crossing(115,9)==31
    data={"N":N,"p":P,"q":Q,"r":R,"s":S,"features":FEATURES,"crossings":xs,
          "rotation":{"u":"-y","v":"x"},"source":"https://oeis.org/A339116",
          "counterexample":{"N":115,"first_eligible_row_prime":13,"first_crossing":"188/13",
                            "correct_row_prime":23,"correct_address":31},
          "verification":{"gcd_peak":13,"all_eligible_rows":9,"exact_vertices":1}}
    (DATA/"exact-data.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))


if __name__=="__main__":
    overview()
    four_lines()
    exact_data()
