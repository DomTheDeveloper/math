"""Exact diagrams and theoretical cost plots, by Dom the Developer."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np

OUT = Path(__file__).resolve().parent
INK, BLUE, GREEN, GOLD = '#19324b', '#286ca6', '#16816b', '#b87920'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,
    'text.color':INK,'axes.labelcolor':INK,'svg.fonttype':'none'})


def save(fig,name):
    for extension in ('pdf','png','svg'):
        fig.savefig(OUT/f'{name}.{extension}',dpi=180,bbox_inches='tight',facecolor='white')
    plt.close(fig)


fig,ax=plt.subplots(figsize=(9,4.2))
ax.set(xlim=(0,9),ylim=(0,4.2)); ax.axis('off')
ax.text(.1,4.05,'One factorial, three polynomial evaluations',fontsize=17,weight='bold')
ax.text(.1,3.67,r'$N=91,\ B=9,\ m=3,\quad f(X)=(X+1)(X+2)(X+3)$',fontsize=12)
for j,(terms,value,residue) in enumerate([('1 · 2 · 3',6,6),('4 · 5 · 6',120,29),('7 · 8 · 9',504,49)]):
    x=.15+j*3
    ax.add_patch(FancyBboxPatch((x,1.9),2.6,1.3,boxstyle='round,pad=.12',facecolor='#f1f6fa',edgecolor=BLUE,lw=1.1))
    ax.text(x+1.3,2.94,f'f({3*j})',ha='center',fontsize=13,weight='bold',color=BLUE)
    ax.text(x+1.3,2.57,terms,ha='center',fontsize=14)
    ax.text(x+1.3,2.16,f'{value} ≡ {residue} (mod 91)',ha='center',fontsize=10.5)
    ax.annotate('',xy=(4.45,1.38),xytext=(x+1.3,1.73),arrowprops={'arrowstyle':'->','color':'#8b9bab','lw':1.1})
ax.text(4.45,1.15,r'$9!\ \mathrm{mod}\ 91=(6\cdot29\cdot49)\ \mathrm{mod}\ 91=63$',ha='center',fontsize=13)
ax.text(4.45,.62,r'$\gcd(91,63)=7$',ha='center',fontsize=18,color=GREEN,weight='bold')
ax.text(4.45,.13,'The computed gcd reveals the factor; a Boolean endpoint answer alone does not.',ha='center',fontsize=10)
assert math.factorial(9)%91==63 and math.gcd(91,63)==7
save(fig,'block-products')

S=101
B=np.arange(1,S+1)
prefix=B-1
short=np.minimum(prefix,S-B)
fig,ax=plt.subplots(figsize=(8.7,3.9),layout='constrained')
ax.plot(B,np.sqrt(prefix),color=BLUE,lw=2.4,label=r'Prefix product: $\sqrt{B-1}$')
ax.plot(B,np.sqrt(short),color=GREEN,lw=2.5,label=r'Shorter side: $\sqrt{\min(B-1,S-B)}$')
ax.axvline(51,color='#9babbc',ls=':',lw=1.1)
ax.scatter([1,101],[0,0],color=GREEN,s=35,zorder=6)
ax.annotate('Central threshold: the exponent is unchanged',xy=(51,np.sqrt(50)),xytext=(7,9.45),fontsize=10,arrowprops={'arrowstyle':'->','color':INK})
ax.set(xlim=(1,101),ylim=(-.4,11),xlabel=r'Threshold $B$ ($S=101$)',ylabel='Square root of interval length',title='A smaller interval improves the cost within the same method')
ax.grid(alpha=.16)
ax.legend(loc='lower center',frameon=False,fontsize=9)
fig.supxlabel('Leading length factors only; this figure is not a timing benchmark.',fontsize=9)
save(fig,'threshold-cost')

n=np.linspace(64,4096,200)
fig,ax=plt.subplots(figsize=(8.7,4.2),layout='constrained')
ax.plot(n,n/2,color='#9a759f',lw=2,label=r'$N^{1/2}$: direct scan')
ax.plot(n,n/4,color=BLUE,lw=2.3,label=r'$N^{1/4}$: classical block products')
ax.plot(n,n/5,color=GREEN,lw=2.3,label=r'$N^{1/5}$: known deterministic algorithms')
ax.axvline(2048,color='#9babbc',ls=':',lw=1.2)
for y,color,label,delta in [(1024,'#9a759f','1024',25),(512,BLUE,'512',45),(409.6,GREEN,'409.6',-75)]:
    ax.scatter([2048],[y],s=30,color=color,zorder=5)
    ax.annotate(label,xy=(2048,y),xytext=(2130,y+delta),fontsize=10,color=color)
ax.text(2300,1150,'At 2048 input bits',fontsize=10)
ax.set(xlim=(0,4096),ylim=(0,2100),xlabel=r'Input bit length $n$ (using $N\approx2^n$)',ylabel=r'$\log_2$ of the dominant power of $N$',title='The fourth-root bound is established and already surpassed in the literature')
ax.grid(alpha=.16)
ax.legend(loc='upper left',frameon=False,fontsize=9)
fig.supxlabel('Logarithmic factors, constants and practical crossover costs are omitted; no RSA-scale run is claimed.',fontsize=8.8)
save(fig,'complexity')
print('Generated exact block diagram and two theoretical cost figures.')
