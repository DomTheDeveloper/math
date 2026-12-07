"""An actual-middle-tooth counterexample with supplied toy factors.
Author: Dom the Developer. Draws N=51 only; no general selector is implemented.
"""
from pathlib import Path
from fractions import Fraction
from decimal import Decimal,getcontext
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures';OUT.mkdir(exist_ok=True)
P=[2,3,5,7,11,13,17,19,23,29]
C={'candidate':'#2576c7','true':'#16894f','boundary':'#8656c2',
   'wrong':'#d4770b','level':'#bf4545','row':'#718395','ink':'#17314e','muted':'#63788c'}
BOX={'facecolor':'white','edgecolor':'none','alpha':.95,'pad':1.1}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10.5,'text.color':C['ink'],
 'axes.labelcolor':C['ink'],'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#b5c4d2','xtick.color':C['muted'],'ytick.color':C['muted'],
 'grid.color':'#e5ecf2','grid.linewidth':.65,'pdf.fonttype':42,'ps.fonttype':42})

def row(p):
 r=P.index(p)+1;B=(r-1)*(r-2)//2
 return [(B+j,p*q) for j,q in enumerate(P[:r-1],1)]

N=51;eligible=[p for p in P if p*p>N and 3*p<=N]
crossing=[p for p in eligible if row(p)[0][1]<=N<=row(p)[-1][1]]
assert eligible==crossing==[11,13,17]
m=crossing[len(crossing)//2];assert m==13
L=row(m)[0];T=row(m)[-1];R=row(17)[0];V=row(17)[P.index(3)]
w=Fraction(12)+Fraction(N-39,65-39);W=(float(w),N)
assert L==(11,26) and T==(15,143) and R==(16,34) and V==(17,51)
assert w==Fraction(162,13)
h2=(w-L[0])**2+(N-L[1])**2
assert h2==Fraction(105986,169)
getcontext().prec=40
h=(Decimal(h2.numerator)/Decimal(h2.denominator)).sqrt()

fig,ax=plt.subplots(figsize=(8.4,6.4))
fig.subplots_adjust(left=.10,right=.975,bottom=.34,top=.79)
ax.grid(True);ax.set_axisbelow(True)
for p,color in [(11,C['row']),(13,C['candidate']),(17,C['true'])]:
 pts=row(p)
 if p==17:pts=pts[:4]  # Show the selected vertex and its immediate neighborhood.
 ax.plot(*zip(*pts),color=color,marker='o',ms=3.3,lw=1.5,zorder=2)
ax.add_patch(Polygon([L,(L[0],N),W],closed=True,facecolor=C['wrong'],alpha=.12,zorder=1))
ax.plot([L[0],W[0]],[L[1],W[1]],color=C['wrong'],lw=2,zorder=3)
ax.axhline(N,color=C['level'],ls=(0,(5,3)),lw=1.1)
ax.axvline(13,color=C['candidate'],ls=(0,(2,3)),lw=1,alpha=.7)
ax.axvline(15.5,color=C['boundary'],ls=(0,(4,3)),lw=1.3)
for point,color,size in [(L,C['candidate'],34),(T,C['boundary'],38),(R,C['wrong'],34),(V,C['true'],58)]:
 ax.scatter(*point,s=size,color=color,edgecolor='white',lw=.8,zorder=6)
ax.scatter(*W,s=64,facecolor='white',edgecolor=C['wrong'],lw=1.8,zorder=7)
ax.text(7.0,160,'m = 11',color=C['row'],fontsize=10.5,bbox=BOX)
ax.text(10.6,160,'middle m = 13',color=C['candidate'],fontsize=10.5,bbox=BOX)
ax.text(16.6,160,'true row m = 17',color=C['true'],fontsize=10.5,bbox=BOX)
ax.annotate(r'$W=(162/13,51)$',W,xytext=(8.6,107),color=C['wrong'],fontsize=10.5,
 bbox=BOX,arrowprops={'arrowstyle':'->','color':C['wrong'],'lw':1})
ax.annotate('V = (17, 51)',V,xytext=(0,-24),textcoords='offset points',ha='center',
 color=C['true'],fontsize=10.5,bbox=BOX,arrowprops={'arrowstyle':'->','color':C['true'],'lw':.9})
ax.annotate(r'$L_m$',L,xytext=(-12,-16),textcoords='offset points',color=C['candidate'],fontsize=10.5,bbox=BOX)
ax.annotate(r'$T_m$',T,xytext=(-3,7),textcoords='offset points',color=C['boundary'],fontsize=10.5,bbox=BOX)
ax.annotate(r'$R_m$',R,xytext=(-10,-18),textcoords='offset points',ha='center',color=C['wrong'],fontsize=10.5,bbox=BOX)
ax.text(13.1,112,r'center $x=13$',color=C['candidate'],fontsize=9.5,rotation=90,va='center',bbox=BOX)
ax.text(15.6,112,r'boundary $x=15.5$',color=C['boundary'],fontsize=9.5,rotation=90,va='center',bbox=BOX)
ax.set(xlim=(6.6,19.65),ylim=(7,178),xlabel='Address x',ylabel='Product height y')
ax.set_xticks([7,9,11,13,15,17,19]);ax.set_yticks([26,51,77,115,143])

fig.text(.10,.97,'SELECTING THE SAWTOOTH  |  AN ACTUAL MIDDLE TOOTH',fontsize=11,fontweight='semibold',va='top')
fig.text(.10,.915,'N = 51: the middle tooth is m = 13, but the true row is 17',fontsize=14,fontweight='semibold',va='top')
fig.text(.10,.845,r'Eligible primes: $\sqrt{51}<m\leq51/3\ \Longrightarrow\ \{11,\,13,\,17\}$. All three rows cross $y=51$.',fontsize=10.7,va='top')
fig.text(.10,.245,r'$K_{TR}(V)=3>0,\qquad K_{TR}(W)=-79/13<0$',fontsize=12)
fig.text(.10,.188,r'$K_{LT}(V)=32>0,\qquad K_{LT}(W)=-56/13<0$',fontsize=12)
fig.text(.10,.130,r'$H(L_m,W)\approx25.04268545\quad\Longrightarrow\quad(51-\operatorname{round}H)/2=13\nmid51$',fontsize=11.4,color=C['wrong'])
fig.text(.10,.053,'By Dom the Developer. Supplied toy factors; true row shown partially. Display scales differ between axes.',fontsize=8.8,color=C['muted'])
fig.text(.10,.025,r'$K_{TR}(x)=2x-31$ and $K_{LT}(x)=8(x-13)$ require distances to the true target when used as selectors.',fontsize=8.8,color=C['muted'])
meta={'Author':'Dom the Developer','Title':'Selecting the Sawtooth: an actual middle-tooth counterexample',
      'Subject':'Exact supplied toy example N=51, candidate midpoint m=13'}
fig.savefig(OUT/'actual_middle.pdf',metadata=meta)
fig.savefig(OUT/'actual_middle.png',dpi=210,facecolor='white',metadata={'Author':'Dom the Developer','Title':meta['Title']})
plt.close(fig)

records=[]
for name,x in [('true_vertex',Fraction(V[0])),('candidate_crossing',w)]:
 DL=(x-L[0])**2+(N-L[1])**2
 DT=(x-T[0])**2+(N-T[1])**2
 DR=(x-R[0])**2+(N-R[1])**2
 KTR=DT-DR-((N-T[1])**2-(N-R[1])**2)
 KLT=DL-DT-((N-L[1])**2-(N-T[1])**2)
 assert KTR==2*x-31 and KLT==8*(x-13)
 records.append({'point':name,'x':str(x),'y':N,'D_L_squared':str(DL),'D_T_squared':str(DT),
  'D_R_squared':str(DR),'K_TR':str(KTR),'K_LT':str(KLT)})
data={'author':'Dom the Developer','scope':'Fixed supplied toy factorization; no N-only selector implemented.',
 'N':N,'supplied_factors':[17,3],'domain':'sqrt(N)<m<=N/3 for odd distinct-prime semiprimes',
 'eligible_primes':eligible,'crossing_candidate_primes':crossing,'middle_candidate':m,
 'rows':{str(p):row(p) for p in eligible},'L_m':L,'T_m':T,'R_m':R,'V':V,
 'candidate_crossing_x':str(w),'candidate_hypotenuse_squared':str(h2),'candidate_hypotenuse_decimal':str(h),
 'rounded_candidate_hypotenuse':25,'decoded_candidate':13,'decoded_candidate_divides_N':False,
 'tooth_center_x':13,'row_boundary_x':'31/2','distance_records':records}
(ROOT/'actual_middle.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'eligible':eligible,'middle':m,'V':V,'W_x':str(w),'H_squared':str(h2),'H_decimal':str(h),'statistics':records},indent=2))
