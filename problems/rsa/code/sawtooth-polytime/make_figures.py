"""Precise mathematical illustrations for the research update. Dom the Developer."""
from pathlib import Path
import json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'axes.titlesize':13,'axes.labelsize':11,
 'figure.facecolor':'white','axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#a4afbd','text.color':'#172c49','axes.labelcolor':'#172c49',
 'xtick.color':'#364c63','ytick.color':'#364c63','savefig.facecolor':'white'})
BLUE,TEAL,ORANGE='#196ca5','#009184','#dc8d17'

def save(fig,name):
    for suffix in ('pdf','svg','png'):
        fig.savefig(OUT/f'{name}.{suffix}',dpi=190,bbox_inches='tight')
    plt.close(fig)

def phi(m,x):
    return (np.sinc(m*x)/np.sinc(x))**2

b=32
r=math.ceil(math.log(8*(b-1),4))
x=np.linspace(-0.12,0.12,7001)
fig,ax=plt.subplots(1,2,figsize=(12,4.7),layout='constrained')
fig.suptitle('A smaller Fourier filter with the same constant decision gap',fontsize=17,fontweight='bold')
ax[0].semilogy(x,np.maximum(phi(b*b,x),1e-15),color=BLUE,label=r'Previous $\Phi_{B^2}$: degree 1023')
ax[0].semilogy(x,np.maximum(phi(b,x)**r,1e-15),color=TEAL,label=r'Powered $(\Phi_B)^r$: degree 124')
for lo,hi in [(-.12,-1/b),(1/b,.12)]: ax[0].axvspan(lo,hi,color='#dde4ec',alpha=.45)
ax[0].axhline(1/(8*(b-1)),color=ORANGE,ls='--',label=r'$1/[8(B-1)]$')
ax[0].set(xlim=(-.12,.12),ylim=(1e-12,1.3),xlabel='Signed phase offset from an integer',ylabel='Filter value',title='(a) B = 32, r = 4; shaded = required suppression')
ax[0].grid(alpha=.18); ax[0].legend(loc='lower center',fontsize=9)
bs=np.unique(np.geomspace(4,4096,220).astype(int))
rs=np.ceil(np.log(8*(bs-1))/np.log(4)).astype(int)
ax[1].loglog(bs,bs.astype(float)**2-1,color=BLUE,label=r'Previous degree $B^2-1$')
ax[1].loglog(bs,rs*(bs-1),color=TEAL,label=r'Proved degree $r(B-1)$')
ax[1].loglog(bs,bs/8*np.arccosh(8*(bs-1)),color=ORANGE,ls='--',label='Scoped uniform-filter lower bound')
ax[1].set(xlabel='Prefix endpoint B',ylabel='Trigonometric polynomial degree',title='(b) Degree improves; the outer sum still remains')
ax[1].grid(alpha=.18); ax[1].legend(fontsize=9)
fig.text(.5,-.045,'Analytic bounds, not measured runtime. The lower bound concerns uniform phase suppression, not every factoring algorithm.',ha='center',fontsize=10)
save(fig,'powered-filter')

data=json.loads((ROOT/'bounded-checks.json').read_text())
fig,ax=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
fig.suptitle('Parabola localization and the close-factor promise',fontsize=17,fontweight='bold')
n,p,q=3973,137,29
t=np.linspace(0,185,2201)
for s,c,style in [(150,BLUE,'--'),(166,TEAL,'-'),(180,ORANGE,'--')]:
    ax[0].plot(t,t*t-s*t+n,color=c,ls=style,lw=2,label=fr'$S={s}$')
inside=(t>=q)&(t<=p)
ax[0].fill_between(t,0,t*t-166*t+n,where=inside,color=TEAL,alpha=.13)
ax[0].axhline(0,color='#6d7c8e',lw=.9)
ax[0].scatter([q,p],[0,0],color=TEAL,zorder=5)
ax[0].annotate('q = 29',(q,0),xytext=(20,1500),arrowprops={'arrowstyle':'-','color':TEAL})
ax[0].annotate('p = 137',(p,0),xytext=(125,1700),arrowprops={'arrowstyle':'-','color':TEAL})
ax[0].set(xlim=(0,185),ylim=(-5000,11000),xlabel='t',ylabel=r'$Q_S(t)=t^2-St+N$',title='(a) N = 3973; choosing S chooses the roots')
ax[0].grid(alpha=.18); ax[0].legend(fontsize=9)
u=np.geomspace(.2,45,401)
ax[1].plot(u,u*u/4,color=TEAL,lw=2.5,label=r'$G^2/(4\sqrt{N})=u^2/4$')
for row in data['supplied_pair_audit']:
    nn,pp,qq=row['N'],row['p'],row['q']
    xx=(pp-qq)/(nn**.25)
    yy=pp+qq-2*math.sqrt(nn)
    c=ORANGE if nn in (3973,3991) else BLUE
    ax[1].scatter([xx],[yy],color=c,s=35,zorder=4)
    ax[1].annotate(str(nn),(xx,yy),xytext=(3,6),textcoords='offset points',fontsize=8)
ax[1].set_xscale('log'); ax[1].set_yscale('log')
ax[1].set(xlim=(.2,45),ylim=(.005,600),xlabel=r'Normalized supplied gap $u=(p-q)/N^{1/4}$',ylabel=r'Factor-sum displacement $S-2\sqrt{N}$',title='(b) A certified gap bounds the sum interval')
ax[1].grid(alpha=.18); ax[1].legend(fontsize=9)
fig.text(.5,-.045,'Supplied factors illustrate conditioning; they are not inferred by these plots. The five original examples all pass the first Fermat square.',ha='center',fontsize=10)
save(fig,'parabola-localization')
print('Generated powered-filter and parabola-localization in PDF, SVG and PNG.')
