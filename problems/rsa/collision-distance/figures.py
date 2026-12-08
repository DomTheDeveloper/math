#!/usr/bin/env python3
"""Reproduce the collision-geometry figures. By Dom the Developer."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 10,
    'axes.titlesize': 11, 'axes.labelsize': 10,
    'xtick.labelsize': 9, 'ytick.labelsize': 9,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#7d8790', 'axes.labelcolor': '#1a2834',
    'text.color': '#1a2834', 'xtick.color': '#33414d', 'ytick.color': '#33414d',
    'grid.color': '#dce2e7', 'grid.linewidth': .55,
    'savefig.facecolor': 'white', 'pdf.fonttype': 42,
})
RED, BLUE, ORANGE, NAVY, GRAY = '#c43c46', '#68afd4', '#d67a2e', '#244a69', '#7d8790'

def save(fig, name):
    fig.savefig(OUT / f'{name}.pdf', bbox_inches='tight', metadata={'Author': 'Dom the Developer'})
    fig.savefig(OUT / f'{name}.png', dpi=220, bbox_inches='tight')
    plt.close(fig)


primes = [2, 3, 5, 7, 11, 13, 17]
ys = [p*q for r, p in enumerate(primes) for q in primes[:r]]
xs = np.arange(1, len(ys)+1)
fig, axes = plt.subplots(3, 1, figsize=(7.0, 6.1), sharex=True, sharey=True,
                         constrained_layout=True)
titles = [('Connected teeth', 104/11), ('Vertical posts', 10), ('Exact vertex windows', 13)]
for k, (ax, (title, hit)) in enumerate(zip(axes, titles)):
    if k == 0:
        ax.plot(xs, ys, color=GRAY, lw=1.25, zorder=2)
    elif k == 1:
        ax.vlines(xs, 0, ys, color=GRAY, lw=.9, alpha=.75)
    else:
        ax.vlines(xs, np.array(ys)-.35, np.array(ys)+.35, color=GRAY, lw=2)
    ax.scatter(xs, ys, s=12, color=GRAY, zorder=3)
    ax.axhline(65, color=RED, lw=1.6, zorder=3)
    ax.axvline(13, color=BLUE, lw=1.6, ls='--', zorder=2)
    ax.scatter([13], [65], color=BLUE, s=42, zorder=5)
    ax.scatter([hit], [65], marker='D', color=ORANGE, s=42, zorder=6)
    ax.annotate(f'first x = {hit:.3f}' if k == 0 else f'first x = {hit:g}',
                (hit,65), xytext=(hit-3.2,108), arrowprops={'arrowstyle':'-', 'color':ORANGE},
                fontsize=9, color=NAVY)
    ax.text(.015, .87, title, transform=ax.transAxes, color=NAVY, weight='bold')
    ax.text(13.35, 173, 'target i = 13', fontsize=8.8, color=NAVY)
    ax.set_ylim(0, 235); ax.set_xlim(0,22)
    ax.set_yticks([0,65,150,225]); ax.set_ylabel('Product pq')
    ax.grid(axis='y', zorder=0)
axes[-1].set_xticks([1,5,9,13,17,21]); axes[-1].set_xlabel('Prime-pair index i')
save(fig, 'collision-surfaces')

N = 65
s = np.sqrt(N)
D = np.hypot(13-s, 5-s)
fig, ax = plt.subplots(figsize=(6.4,4.4), constrained_layout=True)
x = np.linspace(3.4,18.5,800)
ax.plot(x,N/x,color=NAVY,lw=1.7,label=r'$pq=65$')
ax.plot([0,19],[0,19],color=GRAY,ls=':',lw=1)
ax.plot([s,13],[s,5],color=ORANGE,lw=2.2,label=r'$D=\|F-A_N\|_2$')
ax.scatter([13,5],[5,13],color=BLUE,s=55,zorder=4)
ax.scatter([s],[s],color=RED,s=45,zorder=5)
ax.annotate(r'$F=(13,5)$',(13,5),xytext=(13.4,4.0),fontsize=10)
ax.annotate(r'$(5,13)$',(5,13),xytext=(3.5,14.2),fontsize=10)
ax.annotate(r'$A_N=(\sqrt{65},\sqrt{65})$',(s,s),xytext=(9.2,11.8),
            arrowprops={'arrowstyle':'-', 'color':GRAY},fontsize=10)
ax.text(10.2,6.7,r'$D$',color=ORANGE,fontsize=13)
ax.set_xlim(2,19);ax.set_ylim(2,18)
ax.set_aspect('equal',adjustable='box')
ax.set_xlabel('First factor coordinate');ax.set_ylabel('Second factor coordinate')
ax.grid(alpha=.8);ax.legend(loc='upper right',frameon=False,fontsize=9)
save(fig,'factor-distance')

def energy(x, n=65):
    return np.sin(np.pi*x)**2 + np.sin(np.pi*n/x)**2

fig, axes=plt.subplots(1,2,figsize=(7.0,3.0),gridspec_kw={'width_ratios':[1.6,1]},constrained_layout=True)
x=np.linspace(2,np.sqrt(65),12000)
axes[0].plot(x,energy(x),color=NAVY,lw=1)
axes[0].scatter([5],[0],color=BLUE,s=45,zorder=5)
axes[0].annotate('unique zero q = 5',(5,0),xytext=(5.25,.36),
                 arrowprops={'arrowstyle':'-', 'color':BLUE},fontsize=9)
axes[0].axvspan(2.5,3.5,color=ORANGE,alpha=.10)
axes[0].set_title('Full factor interval',loc='left');axes[0].set_xlabel('Candidate x')
axes[0].set_ylabel(r'$E_{65}(x)$');axes[0].set_xlim(2,np.sqrt(65));axes[0].set_ylim(-.07,2.12)
x=np.linspace(2.5,3.5,3500)
y=energy(x)
imin=y.argmin()
axes[1].plot(x,y,color=NAVY,lw=1.25)
axes[1].axhline(1,color=GRAY,ls=':',lw=.9)
axes[1].scatter([3],[.75],color=ORANGE,s=30,zorder=4)
axes[1].scatter([x[imin]],[y[imin]],color=RED,s=30,zorder=4)
axes[1].text(.97,.05,'positive local minimum',transform=axes[1].transAxes,
             ha='right',fontsize=8.2,color=NAVY)
axes[1].set_title('A false minimum',loc='left');axes[1].set_xlabel('Candidate x')
axes[1].set_xlim(2.5,3.5);axes[1].set_ylim(-.07,2.12);axes[1].set_xticks([2.5,3,3.5])
for ax in axes: ax.grid(alpha=.65)
save(fig,'wave-landscape')

ratio=np.linspace(1.0001,4,800)
S=np.sqrt(ratio)+1/np.sqrt(ratio)
dg=np.sqrt(S/(S+2))
fermat=S/2-1
fig,axes=plt.subplots(1,2,figsize=(7.0,2.8),constrained_layout=True)
axes[0].plot(ratio,dg,color=NAVY,lw=1.8)
axes[0].axhline(1/np.sqrt(2),color=GRAY,ls=':',lw=1)
axes[0].set_ylabel(r'$D/(p-q)$');axes[0].set_ylim(.69,.77)
axes[0].set_title('Distance tracks the factor gap',loc='left')
axes[1].plot(ratio,fermat,color=ORANGE,lw=1.8)
axes[1].set_ylabel(r'$((p+q)/2-\sqrt{N})/\sqrt{N}$')
axes[1].set_title('Normalized midpoint displacement',loc='left')
for ax in axes:
    ax.set_xlabel(r'Factor ratio $p/q$');ax.grid(alpha=.7);ax.set_xlim(1,4)
save(fig,'distance-patterns')

print('Created four vector PDF figures and four PNG previews.')
