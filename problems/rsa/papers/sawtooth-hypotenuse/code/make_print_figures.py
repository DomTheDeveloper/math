"""Print figures for An Almost-Integer Hypotenuse, by Dom the Developer.
All examples use supplied prime pairs; no factorization search is performed.
"""
from pathlib import Path
import json, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'figures'
C={'L':'#2576c7','V':'#16894f','N':'#bf4545','H':'#d4770b','line':'#475f77','navy':'#17314e'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':11,
 'axes.titleweight':'semibold','text.color':C['navy'],'axes.labelcolor':C['navy'],
 'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b6c5d4',
 'xtick.color':'#61768a','ytick.color':'#61768a','grid.color':'#e4ebf2',
 'grid.linewidth':.6,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
def finish(fig,name):
 fig.savefig(OUT/(name+'.pdf'),metadata={'Author':'Dom the Developer','Title':'Selecting the Sawtooth: '+name})
 fig.savefig(OUT/(name+'.png'),dpi=200,facecolor='white')
 plt.close(fig)
box={'facecolor':'white','edgecolor':'none','alpha':.95,'pad':1.3}
fig,ax=plt.subplots(figsize=(7.1,2.65))
fig.subplots_adjust(left=.09,right=.98,bottom=.2,top=.88)
ax.grid(True);ax.set_axisbelow(True)
L,A,V=(11,26),(11,91),(14,91)
ax.add_patch(Polygon([L,A,V],closed=True,facecolor='#dbe9f6',alpha=.85,zorder=1))
ax.plot([11,12,13,14,15],[26,39,65,91,143],'o--',color=C['line'],lw=1.4,ms=3.5,label='Sawtooth row',zorder=3)
ax.axhline(91,color=C['N'],ls=(0,(5,3)),lw=1)
ax.axvline(11,color=C['L'],lw=.9,alpha=.6)
ax.plot([11,11],[26,91],color=C['L'],lw=2.2,zorder=4)
ax.plot([11,14],[91,91],color=C['N'],lw=2.2,zorder=4)
ax.plot([11,14],[26,91],color=C['H'],lw=2.2,label='Chord LV',zorder=5)
ax.plot([11,11.13,11.13],[83,83,91],color=C['line'],lw=.8)
for pt,col in [(L,C['L']),(A,C['N']),(V,C['V'])]: ax.scatter(*pt,color=col,s=30,edgecolor='white',lw=.6,zorder=6)
ax.annotate('L = (11, 26)',L,xytext=(5,-16),textcoords='offset points',color=C['L'],fontsize=9,bbox=box)
ax.annotate('A = (11, 91)',A,xytext=(0,8),textcoords='offset points',color=C['N'],fontsize=9,bbox=box)
ax.annotate('V = (14, 91)',V,xytext=(5,8),textcoords='offset points',color=C['V'],fontsize=9,bbox=box)
ax.text(12.5,97,'a = 3',ha='center',color=C['N'],fontsize=9,bbox=box)
ax.text(10.91,56,'b = 65',ha='right',va='center',rotation=90,color=C['L'],fontsize=9,bbox=box)
ax.annotate(r'$H=\sqrt{4234}\approx65.0692$',(12.8,65),xytext=(12.05,132),fontsize=9,color=C['H'],bbox=box,arrowprops={'arrowstyle':'->','color':C['H'],'lw':.9})
ax.text(15.02,77,'y = N = 91',ha='right',fontsize=8.5,color=C['N'],bbox=box)
ax.set(xlim=(10.55,15.15),ylim=(8,157),xlabel='Address x',ylabel='Product height y')
ax.set_xticks([11,12,13,14,15]);ax.set_yticks([26,65,91,143])
ax.set_title('The triangle for N = 91',loc='left',pad=9)
ax.legend(loc='upper right',bbox_to_anchor=(.99,.47),fontsize=7.8,frameon=True,facecolor='white',edgecolor='none',framealpha=.96)
finish(fig,'triangle')

data=json.loads((ROOT/'data/illustrative_pairs.json').read_text())
fig,ax=plt.subplots(figsize=(7.1,2.45))
fig.subplots_adjust(left=.09,right=.98,bottom=.2,top=.86)
ax.grid(True);ax.set_axisbelow(True)
ax.scatter([d['N'] for d in data],[d['gap'] for d in data],s=11,color=C['line'],alpha=.6,edgecolors='none',zorder=3)
sharp=math.sqrt(26)-5
ax.axhspan(0,.1,color='#eaf5ed',alpha=.7,zorder=0)
ax.axhline(sharp,color='#8656c2',ls=(0,(4,3)),lw=1)
ax.text(350,.104,r'$H-b\leq\sqrt{26}-5\approx0.09902$',ha='center',fontsize=9,color='#8656c2')
for value,target in [(15,(23,.083)),(91,(150,.081))]:
 d=next(d for d in data if d['N']==value)
 ax.scatter(d['N'],d['gap'],s=31,color=C['H'],edgecolor='white',lw=.6,zorder=5)
 ax.annotate(f'N = {value}',(d['N'],d['gap']),xytext=target,color=C['H'],fontsize=8.5,bbox=box,arrowprops={'arrowstyle':'->','color':C['H'],'lw':.75})
ax.set_xscale('log')
ax.set(xlim=(11,11000),ylim=(-.002,.117),xlabel='Product N (log scale)',ylabel=r'Excess length $H-b$')
ax.set_yticks([0,.025,.05,.075,.1])
ax.set_title('A nearly integer hypotenuse',loc='left',pad=9)
finish(fig,'gap')
