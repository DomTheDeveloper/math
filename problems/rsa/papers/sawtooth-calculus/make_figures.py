#!/usr/bin/env python3
"""Selecting the Sawtooth publication figures, by Dom the Developer.
Fixed toy N=91 and analytic node-count bounds only; not a factorization solver.
Weighted means use ordinary composite trapezoids and are not certified.
Run: python make_figures.py. Requires numpy and matplotlib.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent/'figures'; OUT.mkdir(exist_ok=True)
N=91
C={'L':'#2576c7','V':'#16894f','T':'#8656c2','R':'#dc790c'}
NAVY='#17314e'; SLATE='#465d73'; GRAY='#677788'; BLUE='#426f93'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':10.5,'axes.titleweight':'semibold','axes.labelsize':9,'xtick.labelsize':8.5,'ytick.labelsize':8.5,'legend.fontsize':8.4,'text.color':NAVY,'axes.labelcolor':NAVY,'axes.edgecolor':'#b9c6d2','xtick.color':GRAY,'ytick.color':GRAY,'axes.spines.top':False,'axes.spines.right':False,'grid.color':'#e5eaf0','grid.linewidth':.55,'lines.linewidth':1.35,'pdf.fonttype':42,'ps.fonttype':42,'mathtext.fontset':'dejavusans','savefig.facecolor':'white'})
BBOX={'fc':'white','ec':'none','alpha':.96,'pad':1.2}
def pair():
 fig,ax=plt.subplots(1,2,figsize=(7,2.65)); fig.subplots_adjust(left=.075,right=.985,bottom=.245,top=.84,wspace=.31)
 for a in ax: a.set_facecolor('white'); a.grid(True,zorder=0); a.set_axisbelow(True)
 return fig,ax
def finish(fig,name,note):
 fig.text(.075,.045,note,fontsize=8.35,color=GRAY,ha='left',va='bottom')
 fig.savefig(OUT/f'{name}.pdf',metadata={'Title':f'Selecting the Sawtooth — {name}','Author':'Dom the Developer','Subject':'Exact toy geometry and disclosed illustrative numerics'})
 fig.savefig(OUT/f'{name}.png',dpi=250); plt.close(fig)
def energy(t): return np.sin(np.pi*t)**2+np.sin(np.pi*N/t)**2
# Dots are exact prime-product samples; connecting edges are interpolation.
primes=[2,3,5,7,11,13,17]; pts=[]
for r,p in enumerate(primes,1):
 offset=(r-1)*(r-2)//2
 for j,q in enumerate(primes[:r-1],1):
  x=offset+j
  if 7<=x<=19: pts.append((x,p*q))
x=np.array([a for a,b in pts],float); y=np.array([b for a,b in pts],float)
features={'L':(11,26),'V':(14,91),'T':(15,143),'R':(16,34)}; cross=[]
for x0,y0,x1,y1 in zip(x[:-1],y[:-1],x[1:],y[1:]):
 if (y0-N)*(y1-N)<0: cross.append(x0+(N-y0)/(y1-y0)*(x1-x0))
fig,ax=pair(); a=ax[0]
a.set_title('Original sawtooth and four guides',loc='left',pad=9)
a.plot(x,y,color=SLATE,marker='o',ms=2.6,zorder=3)
a.axhline(N,color='#c75b5b',ls=(0,(5,3)),lw=.9,zorder=1)
a.text(7.15,97,'y = N = 91',fontsize=8.5,color='#b44545',bbox=BBOX)
for label,(xx,yy) in features.items():
 a.axvline(xx,color=C[label],lw=.85,alpha=.72,zorder=1)
 a.scatter([xx],[yy],s=29,color=C[label],edgecolor='white',lw=.6,zorder=5)
 a.text(xx,157,label,ha='center',color=C[label],fontweight='bold',fontsize=9,bbox=BBOX)
a.scatter(cross,[N]*len(cross),s=22,facecolor='white',edgecolor=SLATE,lw=.95,zorder=6)
a.set(xlim=(6.65,19.45),ylim=(0,170),xlabel='Address x',ylabel='Product height y')
a.set_xticks([7,9,11,14,15,16,19]); a.set_yticks([0,50,100,150]); a=ax[1]
a.set_title('90° rotation: (u, v) = (−y, x)',loc='left',pad=9)
a.plot(-y,x,color=SLATE,marker='o',ms=2.6,zorder=3)
for label,(xx,yy) in features.items():
 a.axvline(-yy,color=C[label],lw=.85,alpha=.72,zorder=1)
 a.scatter([-yy],[xx],s=29,color=C[label],edgecolor='white',lw=.6,zorder=5)
 offsets={'L':(-7,-13),'V':(-6,-15),'T':(5,7),'R':(4,7)}
 a.annotate(f'{label}: −{yy}',(-yy,xx),xytext=offsets[label],textcoords='offset points',fontsize=8.5,color=C[label],fontweight='semibold',ha='right' if label=='L' else 'left',bbox=BBOX)
a.scatter([-N]*len(cross),cross,s=22,facecolor='white',edgecolor=SLATE,lw=.95,zorder=6)
a.set(xlim=(-165,1),ylim=(6.65,19.45),xlabel='Rotated coordinate u',ylabel='Address v')
a.set_xticks([-150,-100,-50,0]); a.set_yticks([7,11,14,16,19])
finish(fig,'geometry','N = 91 = 13 × 7 is supplied. Solid dots are samples; open circles are interpolated crossings.')
# The parabola coefficient S=20 is supplied, not inferred from N.
fig,ax=pair(); t=np.linspace(4,16,1200); h=t*t-20*t+91; sh=np.linspace(7,13,600); a=ax[0]
a.set_title(r'$H(t)=t^2-20t+91$',loc='left',pad=9)
a.plot(t,h,color=C['T'],lw=1.7); a.axhline(0,color='#8899aa',lw=.8)
a.fill_between(sh,sh*sh-20*sh+91,0,color='#9fb7e0',alpha=.55)
a.scatter([7,13],[0,0],s=26,color=C['V'],edgecolor='white',lw=.5,zorder=5)
a.scatter([10],[-9],s=19,color=C['T'],edgecolor='white',lw=.4,zorder=5)
a.text(7,1.5,'q = 7',ha='center',fontsize=9,color=C['V']); a.text(13,1.5,'p = 13',ha='center',fontsize=9,color=C['V'])
a.text(10,-4.8,'Area = 36',ha='center',fontsize=9,color='#264b78')
a.annotate('(10, −9)',(10,-9),xytext=(12.15,-13.7),fontsize=8.4,color=C['T'],arrowprops={'arrowstyle':'->','color':C['T'],'lw':.7})
a.set(xlim=(4,16),ylim=(-17,31),xlabel='t',ylabel='Parabola value H(t)'); a.set_xticks([4,7,10,13,16]); a.set_yticks([-10,0,10,20,30])
a=ax[1]; a.set_title('First and second derivatives',loc='left',pad=9)
a.plot(t,2*t-20,color=C['T'],lw=1.6,label=r"$H'(t)=2t-20$")
a.plot(t,np.full_like(t,2),color=C['L'],ls=(0,(4,2)),lw=1.4,label=r"$H''(t)=2$")
a.axhline(0,color='#8899aa',lw=.7); a.axvline(10,color=C['V'],ls=(0,(2,2)),lw=.8,alpha=.8)
a.scatter([10],[0],s=24,color=C['V'],edgecolor='white',lw=.5,zorder=5)
a.text(10.35,-3.8,'stationary at t = 10',fontsize=8.3,color=C['V'])
a.legend(loc='upper left',frameon=True,facecolor='white',edgecolor='none',framealpha=.95,handlelength=2,borderpad=.3)
a.set(xlim=(4,16),ylim=(-13,14),xlabel='t',ylabel='Derivative value'); a.set_xticks([4,7,10,13,16]); a.set_yticks([-10,0,2,10])
finish(fig,'parabola','Both panels use the supplied coefficient S = p + q = 20; differentiation does not determine S from N.')
# A local energy gradient can point away from the true divisor.
fig,ax=pair(); a=ax[0]; t=np.linspace(2,np.sqrt(N),14000)
a.set_title(r'$E_{91}(t)=\sin^2(\pi t)+\sin^2(91\pi/t)$',loc='left',pad=9,fontsize=10)
a.plot(t,energy(t),color=BLUE,lw=.8); a.axvline(7,color=C['V'],lw=.8,ls=(0,(2,2)),alpha=.7)
a.scatter([7],[0],s=27,color=C['V'],edgecolor='white',lw=.5,zorder=5)
a.annotate('q = 7\nexact zero',(7,0),xytext=(5.7,.48),ha='center',fontsize=8.4,color=C['V'],arrowprops={'arrowstyle':'->','color':C['V'],'lw':.8},bbox=BBOX)
a.set(xlim=(2,np.sqrt(N)),ylim=(-.08,2.15),xlabel=r'$t\in[2,\sqrt{91}]$',ylabel=r'$E_{91}(t)$')
a.set_xticks([2,4,6,7,8,9]); a.set_yticks([0,1,2]); a=ax[1]
a.set_title('Local view near t = 8',loc='left',pad=9); t=np.linspace(7.88,8.30,1500)
a.plot(t,energy(t),color=BLUE,lw=1.6,label='energy')
e8=.5+np.sqrt(2)/4; d8=-91*np.sqrt(2)*np.pi/128; line=np.linspace(7.96,8.075,150)
a.plot(line,e8+d8*(line-8),color=C['R'],lw=1.4,label='tangent at 8')
a.scatter([8],[e8],s=27,color=C['R'],edgecolor='white',lw=.5,zorder=6)
a.annotate('',xy=(8.055,e8+d8*.055),xytext=(8,e8),zorder=7,arrowprops={'arrowstyle':'-|>','color':C['R'],'lw':1.6,'mutation_scale':11})
a.text(8.045,1.10,"E′(8) ≈ −3.159",color='#9b5c10',fontsize=8.7)
a.annotate('local descent\npoints right',(8.05,e8+d8*.05),xytext=(8.16,.93),fontsize=8.5,color='#9b5c10',ha='center',arrowprops={'arrowstyle':'->','color':C['R'],'lw':.7},bbox=BBOX)
a.text(.03,.05,'q = 7 lies outside this zoom, to the left.',transform=a.transAxes,fontsize=8.25,color=C['V'],bbox=BBOX)
a.set(xlim=(7.88,8.30),ylim=(.33,1.17),xlabel='t',ylabel=r'$E_{91}(t)$')
a.set_xticks([7.9,8,8.1,8.2,8.3]); a.set_yticks([.4,.6,.8,1])
finish(fig,'energy','The energy uses N alone. Local descent can point away from q; a local derivative is not a global selector.')
# Ordinary composite trapezoids on a fixed toy domain: no certified error claim.
trapezoid=getattr(np,'trapezoid',None) or np.trapz
grid=np.linspace(2,np.sqrt(N),400001); eg=energy(grid); betas=np.logspace(0,3,91); means=[]
for beta in betas:
 w=np.exp(-beta*eg); z=trapezoid(w,grid); means.append(float(trapezoid(grid*w,grid)/z))
example={}
for beta in [1,10,100,1000]:
 w=np.exp(-beta*eg); z=trapezoid(w,grid)
 example[str(beta)]={'Z':float(z),'Q':float(trapezoid(grid*w,grid)/z)}
coarse_grid=np.linspace(2,np.sqrt(N),200001)
coarse_energy=energy(coarse_grid)
for beta in [1,10,100,1000]:
 w=np.exp(-beta*coarse_energy); z=trapezoid(w,coarse_grid)
 example[str(beta)]['Q_change_from_200001_points']=example[str(beta)]['Q']-float(trapezoid(coarse_grid*w,coarse_grid)/z)
(OUT/'illustrative_means.json').write_text(json.dumps({'N':N,'interval':[2,float(np.sqrt(N))],'grid_points':len(grid),'rule':'ordinary composite trapezoids; not certified','values':example,'curve_beta':betas.tolist(),'curve_Q':means},indent=2)+'\n')
fig,ax=pair(); a=ax[0]
a.set_title(r'Weights $w_\beta(t)=e^{-\beta E_{91}(t)}$',loc='left',pad=9)
t=np.linspace(5.8,7.6,25000); palette={10:C['L'],100:C['T'],1000:C['V']}
for beta in [10,100,1000]:
 w=np.exp(-beta*energy(t)); a.plot(t,w,color=palette[beta],lw=1.15,label=rf'$\beta={beta}$')
 if beta==1000: a.fill_between(t,0,w,color=C['V'],alpha=.28)
a.legend(loc='upper center',bbox_to_anchor=(.48,.99),frameon=True,facecolor='white',edgecolor='none',framealpha=.95,handlelength=1.8,borderpad=.3)
a.set(xlim=(5.8,7.6),ylim=(-.025,1.06),xlabel='t (displayed subinterval)',ylabel='Unnormalized weight')
a.set_xticks([6,6.5,7,7.5]); a.set_yticks([0,.5,1]); a=ax[1]
a.set_title(r'Full-interval weighted mean $Q_\beta$',loc='left',pad=9)
a.semilogx(betas,means,color=SLATE,lw=1.5); a.axhline(7,color=C['V'],ls=(0,(4,2)),lw=.9)
a.text(1.15,7.025,'q = 7',color=C['V'],fontsize=8.5)
for beta in [1,10,100,1000]: a.scatter([beta],[example[str(beta)]['Q']],color=SLATE,s=15,zorder=4)
a.annotate(r'$Q_{1000}\approx6.996322$',(1000,example['1000']['Q']),xytext=(33,6.77),fontsize=8.5,color=C['V'],arrowprops={'arrowstyle':'->','lw':.75,'color':C['V']},bbox=BBOX)
a.set(xlim=(.85,1250),ylim=(5.7,7.13),xlabel=r'Concentration $\beta$ (log scale)',ylabel=r'$Q_\beta=M_\beta/Z_\beta$')
a.set_xticks([1,10,100,1000]); a.set_yticks([5.8,6.2,6.6,7])
finish(fig,'integrals','Means use [2, √91] and 400,001 trapezoid points. Illustrative values; no certified error or runtime claim.')
# Theoretical fixed all-node counts, not measured times or universal lower bounds.
fig,ax=pair(); n=np.arange(4,129,dtype=float); s=np.ceil(np.sqrt(n)); m=4*n+4
lo=4+(n-1)+np.log2(s)+np.log2(m); hi=np.log2(108)+n+np.log2(s)+np.log2(m); a=ax[0]
a.set_title('Prescribed quadrature: node counts',loc='left',pad=9)
a.fill_between(n,lo,hi,color='#9eb8dd',alpha=.65); a.plot(n,lo,color=BLUE,lw=.9); a.plot(n,hi,color=BLUE,lw=.9)
a.text(.04,.91,r'$16Nsm<Q<108Nsm$',transform=a.transAxes,fontsize=9,color=SLATE)
a.text(.04,.79,r'$s=\lceil\sqrt{n}\rceil,\ m=4n+4$',transform=a.transAxes,fontsize=8.6,color=GRAY)
a.set(xlim=(4,128),ylim=(10,152),xlabel='Input bit length n',ylabel=r'$\log_2$(node count)')
a.set_xticks([4,32,64,96,128]); a.set_yticks([16,48,80,112,144]); a=ax[1]
a.set_title('Binary search: calls, not runtime',loc='left',pad=9)
a.plot(n,n,color=C['T'],lw=1.65); a.text(.04,.91,'at most n integral calls',transform=a.transAxes,fontsize=9,color=C['T'])
a.text(60,22,'Cost of each call\nis still required.',fontsize=9,color=GRAY,bbox={'fc':'#f6f8fb','ec':'none','alpha':.95,'pad':4})
a.set(xlim=(4,128),ylim=(0,135),xlabel='Input bit length n',ylabel='Number of integral queries')
a.set_xticks([4,32,64,96,128]); a.set_yticks([0,32,64,96,128])
finish(fig,'complexity','The band uses 2ⁿ⁻¹ ≤ N < 2ⁿ and the fixed all-node rule. It is not a lower bound for general factoring.')
print('Saved five vector PDFs and five PNG previews to',OUT)
print(json.dumps(example,indent=2))
