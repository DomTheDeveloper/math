"""Toy sawtooth triangle and hypotenuse-gap illustration.
Author: Dom the Developer. All prime pairs are supplied, not discovered.
Requires NumPy and Matplotlib; run this file to regenerate the figure and data.
"""
from pathlib import Path
import json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT=Path(__file__).resolve().parent.parent/'figures'
PRIMES=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
C={'L':'#2576c7','V':'#16894f','N':'#bf4545','H':'#d4770b','line':'#475f77','navy':'#17314e'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':13,
 'axes.titleweight':'semibold','text.color':C['navy'],'axes.labelcolor':C['navy'],
 'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b6c5d4',
 'xtick.color':'#61768a','ytick.color':'#61768a','grid.color':'#e4ebf2','grid.linewidth':.7})
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.2,5.0))
fig.subplots_adjust(left=.07,right=.98,bottom=.22,top=.84,wspace=.32)
for axes in (ax,bx): axes.grid(True); axes.set_axisbelow(True)
xs=np.array([11,12,13,14,15]); ys=13*np.array([2,3,5,7,11])
L,A,V=(11,26),(11,91),(14,91)
ax.add_patch(Polygon([L,A,V],closed=True,facecolor='#dbe9f6',alpha=.8,zorder=1))
ax.plot(xs,ys,'o--',color=C['line'],lw=1.5,ms=4,label='Sawtooth row',zorder=3)
ax.axhline(91,color=C['N'],ls=(0,(5,3)),lw=1.2)
ax.axvline(11,color=C['L'],lw=1.1,alpha=.6)
ax.plot([11,11],[26,91],color=C['L'],lw=2.4,zorder=4)
ax.plot([11,14],[91,91],color=C['N'],lw=2.4,zorder=4)
ax.plot([11,14],[26,91],color=C['H'],lw=2.5,label='Hypotenuse: chord LV',zorder=5)
ax.plot([11,11.16,11.16],[85.5,85.5,91],color=C['line'],lw=1)
for pt,col in [(L,C['L']),(A,C['N']),(V,C['V'])]:
 ax.scatter(*pt,color=col,s=48,edgecolor='white',lw=.8,zorder=6)
box={'facecolor':'white','edgecolor':'none','alpha':.93,'pad':1.5}
ax.annotate('L = (11, 26)',L,xytext=(8,-18),textcoords='offset points',color=C['L'],bbox=box)
ax.annotate('A = (11, 91)',A,xytext=(-8,11),textcoords='offset points',color=C['N'],bbox=box)
ax.annotate('V = (14, 91)',V,xytext=(9,8),textcoords='offset points',color=C['V'],bbox=box)
ax.text(12.5,96,'a = 3',ha='center',color=C['N'],fontsize=11,bbox=box)
ax.text(10.85,57,'b = 65',ha='right',va='center',rotation=90,color=C['L'],fontsize=11,bbox=box)
ax.annotate(r'$H=\sqrt{4234}\approx65.0692$',(12.55,59.6),xytext=(12.1,120),color=C['H'],
 fontsize=11,bbox=box,arrowprops={'arrowstyle':'->','color':C['H'],'lw':1})
ax.text(14.95,85,'y = N = 91',ha='right',color=C['N'],fontsize=9,bbox=box)
ax.set(xlim=(10.55,15.1),ylim=(12,151),xlabel='Address x',ylabel='Product height y')
ax.set_xticks([11,12,13,14,15]); ax.set_yticks([26,65,91,143])
ax.set_title('The triangle for N = 91',loc='left',pad=13)
ax.legend(loc='upper left',bbox_to_anchor=(-.01,-.16),frameon=False,fontsize=9,ncol=2)

data=[]
for i,p in enumerate(PRIMES):
 for j,q in enumerate(PRIMES[:i]):
  if q==2: continue
  a,b=j,p*(q-2); H=math.hypot(a,b); gap=a*a/(H+b)
  data.append({'N':p*q,'p':p,'q':q,'a':a,'b':b,'H':H,'gap':gap})
bx.scatter([d['N'] for d in data],[d['gap'] for d in data],s=14,color=C['line'],alpha=.58,edgecolors='none',zorder=3)
sharp=math.sqrt(26)-5
bx.axhspan(0,.1,color='#eaf5ed',alpha=.65,zorder=0)
bx.axhline(sharp,color='#8656c2',ls=(0,(4,3)),lw=1.2)
bx.text(330,.104,r'Sharp bound: $\sqrt{26}-5\approx0.09902$',ha='center',fontsize=10,color='#8656c2')
for value,target in [(15,(26,.087)),(91,(160,.078))]:
 d=next(d for d in data if d['N']==value)
 bx.scatter(d['N'],d['gap'],s=46,color=C['H'],edgecolor='white',lw=.7,zorder=5)
 bx.annotate(f'N = {value}',(d['N'],d['gap']),xytext=target,color=C['H'],bbox=box,
  arrowprops={'arrowstyle':'->','color':C['H'],'lw':.8})
bx.set_xscale('log')
bx.set(xlim=(11,11000),ylim=(-.002,.117),xlabel='Product N (log scale)',ylabel=r'Excess length $H-(N-2p)$')
bx.set_yticks([0,.02,.04,.06,.08,.1])
bx.set_title('A nearly integer hypotenuse',loc='left',pad=13)
bx.text(.5,-.25,r'Supplied prime pairs: $3\leq q<p\leq97$',transform=bx.transAxes,ha='center',fontsize=9,color='#61768a')
fig.text(.07,.96,'SELECTING THE SAWTOOTH  |  THE HYPOTENUSE PATTERN',fontsize=11,color=C['navy'],fontweight='semibold',va='top')
fig.text(.07,.015,'Triangle lengths use numerical coordinates; the left plot displays the axes at different scales.',fontsize=9,color='#61768a',va='bottom')
fig.savefig(ROOT/'overview.png',dpi=200,facecolor='white')
plt.close(fig)
(ROOT.parent/'data/illustrative_pairs.json').write_text(json.dumps(data,indent=2)+'\n')
print(f'{len(data)} supplied-pair illustrations generated.')
for N in [15,35,77,91,143,221]:
 d=next(d for d in data if d['N']==N)
 print(f'N={N}, p={d["p"]}, q={d["q"]}, a={d["a"]}, b={d["b"]}, H={d["H"]:.9f}, excess={d["gap"]:.9f}')
