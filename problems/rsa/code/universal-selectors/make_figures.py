"""Exact divisor-map figures and measured cost plots for fixed toy inputs.

The drawing enumerates the displayed small candidate cells; it is an
illustration of the formula, not a fast method for finding its first tooth.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RSA_ROOT = Path(__file__).resolve().parents[2]
ROOT = RSA_ROOT/'artifacts'/'universal-selectors'
OUT=RSA_ROOT/'papers'/'universal-selectors'/'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
    'axes.spines.top':False,'axes.spines.right':False,
    'axes.titleweight':'bold','axes.labelcolor':'#27364b',
    'text.color':'#182c47','axes.edgecolor':'#90a1b5',
    'grid.color':'#dce5ee','savefig.facecolor':'white'})
blue='#176aa0'; teal='#008b83'; gold='#dc921b'

N=45
ks=np.arange(2,N+1)
ds=N//ks-(N-1)//ks
x=np.concatenate([np.array([k,k+.5,k+1.]) for k in ks])
y=np.concatenate([np.array([0.,float(d),0.]) for d in ds])
first=int(ks[np.flatnonzero(ds)[0]])
fig=plt.figure(figsize=(11.8,7.2),layout='constrained')
gs=fig.add_gridspec(2,2,width_ratios=[4.2,1.15],height_ratios=[1,1])
a=fig.add_subplot(gs[0,0]); b=fig.add_subplot(gs[1,0]); c=fig.add_subplot(gs[:,1])
a.plot(x,y,color=blue,lw=1.8); a.fill_between(x,y,color=blue,alpha=.16)
a.axvspan(first,first+1,color=gold,alpha=.25)
a.scatter([first+.5],[1],color=gold,zorder=5,s=40)
a.annotate('First tooth: k = 3',xy=(first+.5,1),xytext=(8,1.22),
    arrowprops={'arrowstyle':'->','color':gold},color='#9b6200')
for d in ks[ds==1]:
    a.text(d+.5,1.05,str(d),ha='center',fontsize=9)
a.set(xlim=(1.5,N+1.5),ylim=(-.07,1.48),xlabel='x',ylabel=r'$W_{45}(x)$',
      title='0 degrees: a tooth exists exactly when k divides N')
a.set_yticks([0,.5,1]);a.grid(axis='y',alpha=.6)
Bs=np.arange(1,N+1);areas=np.r_[0,np.cumsum(ds)/2]
b.step(Bs,areas,where='post',color=teal,lw=2)
b.scatter(Bs,areas,color=teal,s=13,zorder=3)
b.axhline(.25,color=gold,lw=1.4,linestyle='--',label='Decision threshold: 1/4')
b.axvline(first,color=gold,lw=1.2,linestyle=':')
b.set(xlim=(1,N+.5),ylim=(-.12,max(areas)+.3),xlabel='Integer prefix endpoint B',
      ylabel=r'$A_{45}(B)$',title='Prefix area: a monotone test for the first tooth')
b.set_yticks(np.arange(0,max(areas)+.1,.5));b.grid(axis='y',alpha=.6)
b.legend(loc='upper left',frameon=False,fontsize=9)
c.plot(-y,x,color=blue,lw=1.8);c.fill_betweenx(x,-y,0,color=blue,alpha=.16)
c.scatter([-1],[first+.5],color=gold,zorder=5,s=40)
c.set(xlim=(-1.25,.22),ylim=(1.5,N+1.5),xlabel=r'$u=-W_N(x)$',ylabel=r'$v=x$',
      title='90 degrees\nCounterclockwise')
c.set_xticks([-1,0]);c.grid(axis='y',alpha=.5)
fig.suptitle('A universal N-only divisor map | N = 45',fontsize=16,fontweight='bold')
fig.supxlabel('New divisor map; the original prime-row sawtooth has a different domain. Axes rescaled for legibility.',fontsize=9)
for ext in ['png','pdf','svg']:
    fig.savefig(OUT/f'universal-divisor-map.{ext}',dpi=200,bbox_inches='tight')
plt.close(fig)

data=json.loads((ROOT/'certified-toy-results.json').read_text())
rows=[r for r in data['growth_examples'] if r['complete']]
rows.append(json.loads((ROOT/'certified-toy-retry.json').read_text())['result'])
rows.append(json.loads((ROOT/'certified-4087-result.json').read_text())['result'])
assert [r['N'] for r in rows] == [91,323,1147,3599,4087]
assert all(r['complete'] for r in rows)
fig,ax=plt.subplots(figsize=(7.1,3.6),layout='constrained')
xi=np.arange(len(rows)); yy=[r['callbacks'] for r in rows]
ax.bar(xi,yy,color=[blue,blue,blue,teal,gold],width=.58,zorder=3)
ax.set_yscale('log');ax.set_ylim(5e3,3e6)
for i,r in enumerate(rows):
    ax.text(i,r['callbacks']*1.12,f"{r['callbacks']:,}\n{r['query_count']} queries",ha='center',fontsize=8)
ax.set_xticks(xi,[f"N = {r['N']:,}\n{r['bits']} bits" for r in rows],fontsize=8.5)
ax.set_ylabel('Integrand callback evaluations (log scale)',fontsize=9)
ax.set_title('Measured callback work on five certified toy searches',fontsize=10)
ax.tick_params(axis='y',labelsize=8.5)
ax.grid(axis='y',which='major',alpha=.65,zorder=0)
fig.supxlabel('N = 3599 shows its successful retry; the initial inconclusive attempt is retained separately.\nN = 4087 is a fresh bounded run. These five observations do not establish a scaling law.',fontsize=7.3)
for ext in ['png','pdf','svg']:
    fig.savefig(OUT/f'certified-evaluation-cost.{ext}',dpi=200,bbox_inches='tight')
plt.close(fig)
print(json.dumps({'N':N,'divisor_teeth':ks[ds==1].tolist(),'first_tooth':first,
    'growth_costs':[{k:r[k] for k in ['N','bits','callbacks','query_count','seconds']} for r in rows]},indent=2))
