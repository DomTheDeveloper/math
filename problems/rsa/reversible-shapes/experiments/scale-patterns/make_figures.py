"""Fixed certified-shape figures. By Dom the Developer.

Every marked point uses supplied prime factors; no point discovery is tested.
"""
from pathlib import Path
from math import ceil, log2, sqrt
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import LogFormatterMathtext
import numpy as np

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "figures"
BG, FG, MUTED, GRID = "#f6f7fb", "#18243a", "#56647a", "#dce2ed"
BLUE, ORANGE, PURPLE, TEAL, ROSE = "#2468d7", "#d87419", "#7752ca", "#167c83", "#b94973"
KEYS = ("3/2", "2", "4", "8")
RATIOS = {"3/2": 1.5, "2": 2.0, "4": 4.0, "8": 8.0}
COLORS = dict(zip(KEYS, (BLUE, ORANGE, PURPLE, TEAL)))
MARKERS = dict(zip(KEYS, ("o", "s", "^", "D")))
LABELS = {"3/2": "1.5", "2": "2", "4": "4", "8": "8"}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 12,
    "axes.labelcolor": FG, "text.color": FG, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.edgecolor": GRID, "figure.facecolor": BG,
    "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.titleweight": "medium", "axes.titlesize": 16,
    "axes.labelsize": 12, "legend.fontsize": 11,
})

def value(pair):
    return pair[0] / pair[1]

def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color=GRID, linewidth=.7, alpha=.85, zorder=0)
    ax.set_axisbelow(True)

def save(fig, name):
    path = OUTPUT / name
    fig.savefig(path, dpi=180)
    plt.close(fig)
    print(path)

def shape_gallery(certificates):
    by_pair = {(r["p"], r["q"]): r for r in certificates}
    pairs = ((5,3), (11,7), (127,61), (503,251), (4093,509))
    rows = [by_pair[pair] for pair in pairs]
    colors, markers = (BLUE,ORANGE,PURPLE,TEAL,ROSE), ("o","s","^","D","P")
    fig, axes = plt.subplots(1, 2, figsize=(13.8, 7.6))
    fig.subplots_adjust(left=.078, right=.965, bottom=.25, top=.79, wspace=.28)
    fig.suptitle("Certified shapes across five small sizes", x=.065, y=.97,
                 ha="left", fontsize=24, weight="medium")
    fig.text(.065, .91, "Outlines use N. Markers use supplied prime factors; no point-discovery test.",
             color=MUTED, fontsize=12.5)
    ug = np.linspace(0, .998, 700)
    ax = axes[0]
    for r,c,m in zip(rows,colors,markers):
        ax.plot(ug, np.sqrt(1-ug*ug)/sqrt(r["N"]), color=c, linewidth=2.1)
        ax.scatter(value(r["u"]), value(r["w"]), color=c, marker=m, s=84,
                   edgecolors=BG, linewidths=1.2, zorder=5)
    ax.set_yscale("log")
    ax.set(xlim=(-.02,1.02), ylim=(3e-5,.4), xlabel=r"$u$ (dimensionless)",
           ylabel=r"$w$ (logarithmic axis)", xticks=[0,.25,.5,.75,1])
    ax.yaxis.set_major_formatter(LogFormatterMathtext())
    ax.set_title(r"Raw family: $u^2+Nw^2=1$", loc="left", pad=15)
    clean(ax)
    ax = axes[1]
    a = np.linspace(0,np.pi/2,700)
    ax.plot(np.sin(a),np.cos(a),color=MUTED,linewidth=2.4,alpha=.8)
    for r,c,m in zip(rows,colors,markers):
        ax.scatter(value(r["u"]),sqrt(value(r["v_squared"])),color=c,
                   marker=m,s=90,edgecolors=BG,linewidths=1.1,zorder=5)
    ax.set(xlim=(-.025,1.05),ylim=(-.025,1.05),xlabel=r"$u$ (dimensionless)",
           ylabel=r"$v=\sqrt{N}\,w$ (dimensionless)",
           xticks=[0,.25,.5,.75,1],yticks=[0,.25,.5,.75,1])
    ax.set_aspect("equal",adjustable="box")
    ax.set_title(r"Normalized family: $u^2+v^2=1$",loc="left",pad=15)
    ax.text(.055,.16,"One shared outline;\ndifferent supplied points.",
            color=MUTED,fontsize=12,linespacing=1.5)
    clean(ax)
    fig.text(.065,.145,r"The raw vertical extent is $N^{-1/2}$. Normalization removes that scale exactly.",
             color=MUTED,fontsize=12)
    handles = [Line2D([0],[0],color=c,marker=m,linewidth=1.8,markersize=7,
                     label=f'{r["p"]:,} × {r["q"]:,} = {r["N"]:,} ({r["bits"]} bits)')
               for r,c,m in zip(rows,colors,markers)]
    fig.legend(handles=handles,loc="lower left",bbox_to_anchor=(.058,.025),
               ncol=3,frameon=False,handlelength=2,columnspacing=2.2,labelspacing=1)
    save(fig,"certified-shapes.png")

def ratio_comparison(certificates,controls):
    bank = [r for r in certificates if r["p"]<=257 and r["q"]<=257]
    assert len(bank)==1431
    fig,axes = plt.subplots(1,2,figsize=(13.8,7.5))
    fig.subplots_adjust(left=.072,right=.965,bottom=.23,top=.79,wspace=.23)
    fig.suptitle("Size patterns depend on how the pairs were chosen",x=.065,
                 y=.97,ha="left",fontsize=23,weight="medium")
    fig.text(.065,.91,r"All marks are supplied prime pairs. Normalized position: $u=(p-q)/(p+q)$.",
             color=MUTED,fontsize=12.5)
    ax=axes[0]
    bx=np.array([log2(r["N"]) for r in bank])
    bu=np.array([value(r["u"]) for r in bank])
    ax.scatter(bx,bu,color=BLUE,s=14,alpha=.42,linewidths=0,rasterized=True,zorder=3)
    xx=np.linspace(min(bx),log2(257*257),600)
    nn=np.exp2(xx)
    cap=(257*257-nn)/(257*257+nn)
    ax.fill_between(xx,cap,1.04,color=GRID,alpha=.38,zorder=1)
    ax.plot(xx,cap,color=MUTED,linewidth=1.5,linestyle="--",zorder=4)
    ax.text(12.2,.99,"Excluded by the\np ≤ 257 cap",color=MUTED,
            fontsize=11.5,linespacing=1.4,va="top")
    ax.set(xlim=(3.5,16.3),ylim=(-.025,1.04),
           xlabel=r"Product size $\log_2 N$",ylabel=r"Normalized position $u$",
           xticks=[4,7,10,13,16],yticks=[0,.2,.4,.6,.8,1])
    ax.set_title("Prime-capped bank · 1,431 pairs",loc="left",pad=15)
    clean(ax)
    ax=axes[1]
    for key in KEYS:
        rows=sorted((r for r in controls if r["target_ratio"]==key),
                    key=lambda r:r["size_step"])
        assert len(rows)==8
        x=[log2(r["N"]) for r in rows]
        y=[r["u_float"] for r in rows]
        target=(RATIOS[key]-1)/(RATIOS[key]+1)
        ax.axhline(target,color=COLORS[key],linewidth=1.2,
                   linestyle=(0,(4,4)),alpha=.6,zorder=1)
        ax.plot(x,y,color=COLORS[key],linewidth=1.6,alpha=.9,
                marker=MARKERS[key],markersize=6.5,markeredgecolor=BG,
                markeredgewidth=.8,zorder=4)
    ax.set(xlim=(3.5,21.4),ylim=(-.025,1.04),
           xlabel=r"Product size $\log_2 N$",ylabel=r"Normalized position $u$",
           xticks=[4,8,12,16,20],yticks=[0,.2,.4,.6,.8,1])
    ax.set_title("Ratio-controlled sample · 32 pairs",loc="left",pad=15)
    ax.text(12.3,.91,"Dashed lines:\nexact target-ratio positions",color=MUTED,
            fontsize=11.5,linespacing=1.4)
    clean(ax)
    handles=[Line2D([0],[0],color=COLORS[k],marker=MARKERS[k],
                    linewidth=1.7,markersize=7,label=f'Target p/q ≈ {LABELS[k]}')
             for k in KEYS]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.53,.104),
               ncol=4,frameon=False,columnspacing=2.2,handlelength=2.4)
    fig.text(.065,.065,
             "The cap itself forces larger products toward balanced pairs. Ratio controls separate that sampling effect.",
             color=MUTED,fontsize=12)
    fig.text(.065,.03,
             "Control deviations reflect their actual p/q; choosing similar ratios produces similar normalized positions.",
             color=MUTED,fontsize=11.5)
    save(fig,"ratio-controls.png")

def configure_cone(ax,extent,ticks):
    ax.set(xlim=(0,extent),ylim=(0,extent),zlim=(0,extent),
           xticks=ticks,yticks=ticks,zticks=ticks)
    ax.set_xlabel(r"$D=p-q$",labelpad=9)
    ax.set_ylabel(r"$Z=2\sqrt{N}$",labelpad=9)
    ax.set_zlabel(r"$S=p+q$",labelpad=8)
    ax.set_box_aspect((1,1,1))
    ax.view_init(elev=24,azim=-55)
    ax.tick_params(labelsize=10.5,pad=1)
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
        axis.pane.fill=False
        axis.pane.set_edgecolor(GRID)
        axis._axinfo["grid"]["color"]=GRID
        axis._axinfo["grid"]["linewidth"]=.55

def cone_panel(ax,controls,extent,ticks):
    angle=np.linspace(0,np.pi/2,35)
    radius=np.linspace(0,extent*.94,14)
    tt,rr=np.meshgrid(angle,radius)
    ax.plot_surface(rr*np.sin(tt),rr*np.cos(tt),rr,color="#a7bbdc",
                    alpha=.075,edgecolor=GRID,linewidth=.3,shade=False,
                    antialiased=True,zorder=1)
    for key in KEYS:
        ratio=RATIOS[key]
        u=(ratio-1)/(ratio+1)
        v=2*sqrt(ratio)/(ratio+1)
        ray_s=np.linspace(0,extent*.94,120)
        ax.plot(u*ray_s,v*ray_s,ray_s,color=COLORS[key],
                linewidth=1.8,alpha=.7,zorder=4)
        selected=[r for r in controls if r["target_ratio"]==key
                  and r["p"]+r["q"]<=extent]
        ax.scatter([r["p"]-r["q"] for r in selected],
                   [2*sqrt(r["N"]) for r in selected],
                   [r["p"]+r["q"] for r in selected],
                   color=COLORS[key],marker=MARKERS[key],s=42,
                   edgecolors=BG,linewidths=.7,depthshade=False,zorder=7)
    configure_cone(ax,extent,ticks)

def cone_scaling(controls):
    fig=plt.figure(figsize=(13.8,8.6))
    fig.suptitle("The same quarter-cone at different scales",x=.065,y=.97,
                 ha="left",fontsize=24,weight="medium")
    fig.text(.065,.91,r"Exact certificate: $S^2-D^2=4N$. Every dot uses a supplied prime pair.",
             color=MUTED,fontsize=12.5)
    full=fig.add_axes([.025,.23,.46,.59],projection="3d",computed_zorder=False)
    zoom=fig.add_axes([.515,.23,.46,.59],projection="3d",computed_zorder=False)
    extent=ceil(max(r["p"]+r["q"] for r in controls)/500)*500
    cone_panel(full,controls,extent,[0,2000,4000])
    cone_panel(zoom,controls,700,[0,300,600])
    count=sum(r["p"]+r["q"]<=700 for r in controls)
    full.set_title("All 32 supplied pairs",pad=13,fontsize=16,loc="left")
    zoom.set_title(f"Near-apex zoom · {count} pairs, S ≤ 700",pad=13,fontsize=16,loc="left")
    handles=[Line2D([0],[0],color=COLORS[k],marker=MARKERS[k],
                    linewidth=1.8,markersize=7,label=f'Ratio ray p/q = {LABELS[k]}')
             for k in KEYS]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.51,.125),
               ncol=4,frameon=False,columnspacing=2,handlelength=2.2)
    fig.text(.065,.072,
             "Rays use target ratios; dots use the actual supplied prime pairs and need not lie exactly on a target ray.",
             color=MUTED,fontsize=11.8)
    fig.text(.065,.037,
             "The right panel changes viewing scale only. Rendering uses floating point; recorded certificates use exact arithmetic.",
             color=MUTED,fontsize=11.8)
    save(fig,"cone-scaling.png")

def main():
    data=json.loads((ROOT/"results.json").read_text())
    certificates,controls=data["certificates"],data["ratio_controls"]
    assert len(data["declared_primes"])==54
    assert len(certificates)==1442
    assert len(controls)==32
    assert all(r["p"]*r["q"]==r["N"] for r in certificates)
    OUTPUT.mkdir(exist_ok=True)
    shape_gallery(certificates)
    ratio_comparison(certificates,controls)
    cone_scaling(controls)

if __name__=="__main__":
    main()
