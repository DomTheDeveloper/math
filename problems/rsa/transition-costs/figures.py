"""Regenerate the figures for the article with matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import math,csv
from pathlib import Path
root=Path(__file__).parent
ink='#112F46'; teal='#00776D'; copper='#AD491E'; grid='#D1E1E6'; slate='#45637B'; pale='#E9F6F1'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'axes.labelcolor':ink,'xtick.color':slate,'ytick.color':slate,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'pdf.fonttype':42,'axes.axisbelow':True,'mathtext.fontset':'dejavusans'})
def save(fig,f):
    fig.savefig(root/(f+'.pdf'),metadata={'Creator':'Dom the Developer','CreationDate':None},bbox_inches='tight',pad_inches=.06)
    plt.close(fig)
def frame(ax):
    ax.tick_params(length=0,pad=5);ax.grid(axis='y',color=grid,lw=.7)
fig,ax=plt.subplots(figsize=(7.45,3.13))
ax.set_xlim(0,10);ax.set_ylim(0,4.6);ax.axis('off')
def block(x,y,w,h,t,fc='white',ec=slate,tc=ink):
    ax.add_patch(patches.FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.105",linewidth=1,facecolor=fc,edgecolor=ec))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=9.6,color=tc,weight='medium',linespacing=1.3)
def arrow(x,y,a,b,style='-',color=slate):
    ax.annotate('',xy=(a,b),xytext=(x,y),arrowprops=dict(arrowstyle='-|>',color=color,lw=1.4,linestyle=style,shrinkA=2,shrinkB=2,mutation_scale=10))
block(.07,1.85,1.22,.83,'Input $N$',ink,ink,'white')
block(2.05,3.36,2.3,.85,'Exact half-sum\n$A$ supplied','#FFF1E7',copper)
block(2.05,1.85,2.3,.83,'Relations\ncollected',pale,teal)
block(2.05,.35,2.3,.83,'Restricted family\ntest succeeds',pale,teal)
block(5.11,1.85,2.2,.83,'Dependency\nplus extraction',pale,teal)
block(5.11,3.36,2.2,.85,'Pair by square\nroot',pale,teal)
block(5.11,.35,2.2,.83,'One divisor\nplus division',pale,teal)
block(8.12,1.79,1.77,.95,'Verified\npair',ink,ink,'white')
for y in [3.785,2.265,.765]:
 arrow(1.31,2.265,2.02,y,'--' if y>3 else '-',copper if y>3 else slate);arrow(4.36,y,5.09,y);arrow(7.34,y,8.09,2.265)
ax.annotate('',xy=(4.23,1.82),xytext=(5.23,1.82),arrowprops=dict(arrowstyle='-|>',color=teal,lw=1.15,connectionstyle='arc3,rad=-.65',mutation_scale=10))
ax.text(4.75,1.38,'retry',color=teal,ha='center',va='center',fontsize=8.3)
ax.text(.0,4.17,'Acquisition\nunresolved',color=copper,va='top',fontsize=8.7,linespacing=1.35)
save(fig,'routes')
fig,ax=plt.subplots(figsize=(7.3,2.6));frame(ax)
d=list(csv.DictReader((root/'data/matched.csv').open()))
for k,c,l,m in [('archive_s',slate,'Archive / MPQS','o'),('cado_s',copper,'CADO-NFS','s'),('msiqs_s',teal,'msiqs','D')]:
 ax.plot([r['case'] for r in d],[float(r[k]) for r in d],lw=1.35,marker=m,color=c,ms=5.5,label=l,mec='white',mew=.65)
ax.set_yscale('log');ax.set_yticks([.25,1,4,16,64],['0.25','1','4','16','64']);ax.minorticks_off();ax.set_ylim(.17,100)
ax.legend(ncol=3,loc='lower left',bbox_to_anchor=(0,1.02),borderaxespad=0,frameon=False);ax.set_ylabel('Wall seconds   /   log scale')
save(fig,'matched')
fig,ax=plt.subplots(figsize=(7.25,2.42));frame(ax)
for e,c,label,m in [(1,copper,'Up to one flipped bit','o'),(0,teal,'No flips','s')]:
 x=range(7);y=[math.ceil(8*(1+e*b)/(2**b)) for b in x]
 ax.plot(x,y,marker=m,lw=1.7,ms=6.5,mec='white',mew=.7,label=label,color=c)
ax.set_xticks(range(7));ax.set_yticks([1,2,3,4,6,8]);ax.set_ylim(.5,8.55);ax.set_ylabel('Worst-case factor');ax.set_xlabel('Hint length in bits');ax.legend(ncol=2,loc='upper right',frameon=False)
save(fig,'advice')
fig,ax=plt.subplots(figsize=(7.35,2.35));frame(ax)
xs=[10**(2*i/200) for i in range(201)]
for part,c,label in [(276,teal,'Faster collection'),(2.723,copper,'Faster matrix and solve')]:
 ax.plot(xs,[278.878561-part+part/x for x in xs],lw=2.1,color=c,label=label)
ax.set_xscale('log');ax.set_xticks([1,2,5,10,20,50,100],['1×','2×','5×','10×','20×','50×','100×']);ax.minorticks_off();ax.set_yticks([0,70,140,210,280]);ax.set_ylim(0,300);ax.set_ylabel('Modelled wall seconds')
ax.set_xlabel('Speedup of one stage only');ax.legend(ncol=2,loc='lower left',bbox_to_anchor=(0,1.02),borderaxespad=0,frameon=False)
ax.scatter([2],[140.878561],color=teal,s=42,zorder=4,edgecolor='white');ax.text(2.29,143,'140.88 s',color=teal,va='center',weight='bold')
save(fig,'bottleneck')
