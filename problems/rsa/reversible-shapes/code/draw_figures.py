"""Figure source by Dom the Developer. Fixed mathematical illustration, N = 77."""
from pathlib import Path
from math import isqrt
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from mpl_toolkits.mplot3d.art3d import Line3DCollection
OUT=Path(__file__).resolve().parents[1]/'figures'
N=77
P,Q=11,7
BG='#f6f7fb'; FG='#18243a'; MUTED='#56647a'
BLUE='#2468d7'; PURPLE='#7752ca'; ORANGE='#d87419'; GRID='#dce2ed'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.labelcolor':FG,'text.color':FG,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':GRID,'figure.facecolor':BG,'axes.facecolor':BG,'savefig.facecolor':BG,'axes.titleweight':'medium','axes.titlesize':17})
def clean(ax):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(color=GRID,linewidth=.8,zorder=0)
def clean3(ax):
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
        axis.pane.fill=False
        axis.pane.set_edgecolor(GRID)
        axis._axinfo['grid']['color']=GRID
    ax.set_box_aspect((1,1,1))

# Same hyperbola in ordinary and compact coordinates.
fig,axes=plt.subplots(1,2,figsize=(13.6,6.8))
fig.subplots_adjust(left=.07,right=.97,bottom=.19,top=.80,wspace=.34)
fig.suptitle('One product, two geometric views',x=.07,y=.97,ha='left',fontsize=25,weight='medium')
fig.text(.07,.902,'N = 77  |  The colored arithmetic point represents the illustrative pair 11 and 7.',fontsize=14,color=MUTED)
ax=axes[0]
x=np.linspace(3.2,24,700)
ax.plot(x,N/x,color=BLUE,lw=2.8,zorder=2)
gx,gy=np.meshgrid(np.arange(3,25),np.arange(3,25))
ax.scatter(gx,gy,s=5,color=GRID,zorder=1)
ax.scatter([P,Q],[Q,P],s=100,color=ORANGE,zorder=5,edgecolors=BG,linewidths=1.5)
ax.scatter([np.sqrt(N)],[np.sqrt(N)],s=65,color=MUTED,marker='x',zorder=4)
ax.annotate('(11, 7)',(P,Q),xytext=(14,9),arrowprops={'arrowstyle':'-','color':ORANGE},color=FG,fontsize=15)
ax.annotate('(7, 11)',(Q,P),xytext=(3.7,15),arrowprops={'arrowstyle':'-','color':ORANGE},color=FG,fontsize=15)
ax.set(xlim=(3,24),ylim=(3,24),xlabel='p coordinate',ylabel='q coordinate',xticks=[5,10,15,20],yticks=[5,10,15,20])
ax.set_aspect('equal'); ax.set_title(r'Original axes:  $pq=77$',loc='left',pad=15); clean(ax)
ax=axes[1]
theta=np.linspace(0,np.pi/2,600)
ax.plot(np.sin(theta),np.cos(theta),color=PURPLE,lw=3)
u=(P-Q)/(P+Q); v=2*np.sqrt(N)/(P+Q)
ax.plot([0,u],[0,v],color=ORANGE,lw=1.5,alpha=.8)
ax.scatter([u],[v],s=120,color=ORANGE,zorder=5,edgecolors=BG,linewidths=1.5)
ax.scatter([0],[1],s=65,color=MUTED,marker='x',zorder=5)
ut=(N-1)/(N+1); vt=2*np.sqrt(N)/(N+1)
ax.scatter([ut],[vt],s=65,facecolors=BG,edgecolors=MUTED,linewidths=1.5,zorder=4)
ax.annotate('11 and 7',(u,v),xytext=(.45,.88),arrowprops={'arrowstyle':'-','color':ORANGE},fontsize=15)
ax.annotate('77 and 1',(ut,vt),xytext=(.55,.15),arrowprops={'arrowstyle':'-','color':MUTED},fontsize=13)
ax.text(.34,.45,'Unit radius\nExact inverse\nPoint to locate',fontsize=13,color=MUTED,linespacing=1.6)
ax.set(xlim=(-.07,1.07),ylim=(-.07,1.09),xlabel=r'$u=(p-q)/(p+q)$',ylabel=r'$v=2\sqrt{N}/(p+q)$',xticks=[0,.5,1],yticks=[0,.5,1])
ax.set_aspect('equal'); ax.set_title(r'Transformed axes:  $u^2+v^2=1$',loc='left',pad=15); clean(ax)
fig.text(.07,.055,'The circle is an exact change of coordinates. Its radius does not select the point for 11 and 7.',fontsize=14,color=MUTED)
fig.savefig(OUT/'hyperbola-and-circle.png',dpi=180)
plt.close(fig)

# Honest 3D slices of a sphere in R^4, with the full integer count.
def lattice_slice(w):
    k=N-w*w; r=isqrt(k)
    return np.array([(a,b,c) for a in range(-r,r+1) for b in range(-r,r+1) for c in range(-r,r+1) if a*a+b*b+c*c==k],dtype=float).reshape((-1,3))
slices={w:lattice_slice(w) for w in range(-isqrt(N),isqrt(N)+1)}
assert sum(len(a) for a in slices.values())==768
fig=plt.figure(figsize=(13.6,9.5))
fig.suptitle('A sphere in four-dimensional space',x=.06,y=.97,ha='left',fontsize=25,weight='medium')
fig.text(.06,.91,r'$x_1^2+x_2^2+x_3^2+x_4^2=77$   |   Each panel fixes the fourth coordinate.',fontsize=16,color=MUTED)
gs=fig.add_gridspec(2,3,left=.055,right=.96,bottom=.14,top=.83,height_ratios=[1.2,1],hspace=.36,wspace=.07)
phi=np.linspace(0,np.pi,18); ang=np.linspace(0,2*np.pi,32)
for j,w in enumerate((0,4,7)):
    ax=fig.add_subplot(gs[0,j],projection='3d')
    r=np.sqrt(N-w*w)
    sx=r*np.outer(np.cos(ang),np.sin(phi)); sy=r*np.outer(np.sin(ang),np.sin(phi)); sz=r*np.outer(np.ones_like(ang),np.cos(phi))
    ax.plot_wireframe(sx,sy,sz,rstride=3,cstride=3,color=BLUE,alpha=.20,linewidth=.65)
    pts=slices[w]
    if len(pts): ax.scatter(pts[:,0],pts[:,1],pts[:,2],color=ORANGE,s=22,depthshade=False,edgecolors=BG,linewidths=.2)
    ax.set(xlim=(-9,9),ylim=(-9,9),zlim=(-9,9),xticks=[-8,0,8],yticks=[-8,0,8],zticks=[-8,0,8])
    ax.set_xlabel(r'$x_1$',labelpad=-1); ax.set_ylabel(r'$x_2$',labelpad=-1); ax.set_zlabel(r'$x_3$',labelpad=-1)
    ax.tick_params(labelsize=10,pad=-1)
    ax.set_title(f'$x_4={w}$  |  {len(pts)} integer points',pad=12,fontsize=15)
    ax.view_init(elev=20,azim=35); clean3(ax)
ax=fig.add_subplot(gs[1,:])
ws=np.array(list(slices)); nums=np.array([len(slices[w]) for w in ws])
colors=[ORANGE if int(w) in (0,4,7) else BLUE for w in ws]
ax.bar(ws,nums,color=colors,width=.72,zorder=3)
for w,c in zip(ws,nums): ax.text(w,c+2,str(c),ha='center',va='bottom',fontsize=12)
ax.set(xlim=(-8.7,8.7),ylim=(0,113),xticks=ws,yticks=[0,24,48,72,96],xlabel=r'Fourth coordinate $x_4$',ylabel='Integer points in slice')
ax.set_title('All integer slices: 768 signed, ordered points in total',loc='left',pad=15,fontsize=17); clean(ax)
fig.text(.06,.055,'The continuous spheres are smooth; their exact integer-point counts vary sharply between slices.',fontsize=14,color=MUTED)
fig.savefig(OUT/'four-dimensional-sphere.png',dpi=180)
plt.close(fig)

# A 3D depiction of the two circular phases of the 5D curve.
fig=plt.figure(figsize=(12.5,10.6))
fig.suptitle('Two circular phases meet at an integer factor pair',x=.07,y=.97,ha='left',fontsize=23,weight='medium')
fig.text(.07,.918,'N = 77  |  A 3D depiction of the phase torus; the fifth coordinate is omitted.',fontsize=14,color=MUTED)
ax=fig.add_axes([.12,.46,.76,.42],projection='3d')
R,r=2.3,.85
aa,bb=np.meshgrid(np.linspace(0,2*np.pi,70),np.linspace(0,2*np.pi,24))
ax.plot_wireframe((R+r*np.cos(bb))*np.cos(aa),(R+r*np.cos(bb))*np.sin(aa),r*np.sin(bb),rstride=3,cstride=5,color=MUTED,alpha=.12,lw=.55)
ts=np.unique(np.r_[np.linspace(2,np.sqrt(N),7000),Q])
alpha=2*np.pi*ts; beta=2*np.pi*N/ts
xyz=np.c_[(R+r*np.cos(beta))*np.cos(alpha),(R+r*np.cos(beta))*np.sin(alpha),r*np.sin(beta)]
segs=np.stack([xyz[:-1],xyz[1:]],axis=1)
lc=Line3DCollection(segs,cmap='viridis',norm=Normalize(2,np.sqrt(N)),linewidth=1.2,alpha=.85)
lc.set_array(ts[:-1]); ax.add_collection3d(lc)
ax.scatter([R+r],[0],[0],color=ORANGE,marker='*',s=260,edgecolors=FG,linewidths=.6,zorder=20)
ax.text(R+r+.2,.05,.25,'t = 7',color=FG,fontsize=16)
ax.set(xlim=(-3.6,3.6),ylim=(-3.6,3.6),zlim=(-1.2,1.2))
ax.view_init(elev=32,azim=-43); ax.set_box_aspect((1,1,.45),zoom=1.5); ax.set_axis_off()
cax=fig.add_axes([.18,.445,.64,.015])
cb=fig.colorbar(lc,cax=cax,orientation='horizontal'); cb.set_label('t coordinate along the curve',fontsize=13,labelpad=8)
cb.set_ticks([2,4,6,7,np.sqrt(N)]); cb.set_ticklabels(['2','4','6','7',r'$\sqrt{77}$'])
ax=fig.add_axes([.10,.115,.84,.225])
E=np.sin(np.pi*ts)**2+np.sin(np.pi*N/ts)**2
ax.plot(ts,E,color=PURPLE,lw=1.45)
ax.axhline(0,color=MUTED,lw=.8)
ax.scatter([Q],[0],color=ORANGE,s=85,zorder=5)
ax.annotate('Unique exact zero: t = 7',(7,0),xytext=(6,.67),arrowprops={'arrowstyle':'-','color':ORANGE},fontsize=13)
ax.set(xlim=(2,np.sqrt(N)),ylim=(-.12,2.1),xlabel=r'$t$',ylabel=r'$\sin^2(\pi t)+\sin^2(\pi N/t)$',xticks=[2,3,4,5,6,7,8],yticks=[0,1,2]); clean(ax)
fig.text(.07,.035,'A unique zero is an exact geometric characterization. It does not by itself give a fast global search.',fontsize=14,color=MUTED)
fig.savefig(OUT/'torus-and-integer-crossing.png',dpi=180)
plt.close(fig)
print('Saved three exact toy figures for N=77.')
