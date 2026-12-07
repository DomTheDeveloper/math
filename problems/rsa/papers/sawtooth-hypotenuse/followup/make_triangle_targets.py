"""Selecting the Sawtooth: supplied toy coordinates and distance identities.
Author: Dom the Developer. No N-only factorization or selector is implemented.
Requires Matplotlib. Run to regenerate vector figures, previews and exact data.
"""
from pathlib import Path
from fractions import Fraction
from decimal import Decimal, getcontext
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
PRIMES=[2,3,5,7,11,13,17,19,23,29]
C={'L':'#2576c7','V':'#16894f','T':'#8656c2','R':'#d4770b',
   'N':'#bf4545','row':'#4c6175','ink':'#17314e','muted':'#63788c'}
BOX={'facecolor':'white','edgecolor':'none','alpha':.95,'pad':1.3}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
 'axes.titlesize':12,'axes.titleweight':'semibold','text.color':C['ink'],
 'axes.labelcolor':C['ink'],'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#b5c4d2','xtick.color':C['muted'],'ytick.color':C['muted'],
 'grid.color':'#e5ecf2','grid.linewidth':.65,'pdf.fonttype':42,'ps.fonttype':42})

def row(p):
 r=PRIMES.index(p)+1; B=(r-1)*(r-2)//2
 return [(B+j,p*q) for j,q in enumerate(PRIMES[:r-1],1)]

def features(p,q):
 pts=row(p)
 return {'L':pts[0],'V':pts[PRIMES.index(q)],'T':pts[-1],
         'R':row(PRIMES[PRIMES.index(p)+1])[0]}

def style(ax): ax.grid(True); ax.set_axisbelow(True)

def dot(ax,P,color,filled=True,size=42):
 ax.scatter(*P,s=size,facecolor=color if filled else 'white',
  edgecolor='white' if filled else color,lw=.9 if filled else 1.5,zorder=7)

def guides(ax,prefix='A. '):
 style(ax); f=features(13,7); V=f['V']; pts=row(13)+[f['R']]
 ax.plot(*zip(*pts),color=C['row'],ls=(0,(4,2)),marker='o',ms=3,lw=1.25,zorder=2)
 ax.axhline(91,color=C['N'],ls=(0,(5,3)),lw=1)
 for name in ['L','T','R']:
  P=f[name]; A=(P[0],91); color=C[name]
  ax.add_patch(Polygon([V,A,P],closed=True,facecolor=color,alpha=.07,zorder=1))
  ax.plot([P[0],P[0]],[P[1],91],color=color,lw=1.3,ls=(0,(2,2)),zorder=3)
  ax.plot([V[0],P[0]],[91,91],color=color,lw=1.2,alpha=.65)
  ax.plot([V[0],P[0]],[91,P[1]],color=color,lw=2,zorder=4)
  side=-1 if P[0]>V[0] else 1; up=1 if P[1]>91 else -1
  ax.plot([P[0]+side*.13,P[0]+side*.13,P[0]],[91,91+up*3,91+up*3],color=color,lw=.8)
  dot(ax,P,color)
 dot(ax,V,C['V'],size=50)
 offsets={'L':(3,-17),'V':(-65,8),'T':(7,2),'R':(-60,-17)}
 for name,P in f.items():
  ax.annotate(f'{name} = {P}',P,xytext=offsets[name],textcoords='offset points',color=C[name],fontsize=9.5,bbox=BOX)
 for yy,name,formula in [(.98,'L',r'$(a_L,b_L,H_L)=(3,65,\sqrt{4234})$'),
                        (.91,'T',r'$(a_T,b_T,H_T)=(1,52,\sqrt{2705})$'),
                        (.84,'R',r'$(a_R,b_R,H_R)=(2,57,\sqrt{3253})$')]:
  ax.text(.02,yy,formula,transform=ax.transAxes,va='top',fontsize=10,color=C[name],bbox=BOX)
 ax.text(12.05,62,r'$H_L$',color=C['L'],fontsize=11,bbox=BOX)
 ax.text(14.15,121,r'$H_T$',color=C['T'],fontsize=11,bbox=BOX)
 ax.text(15.1,63,r'$H_R$',color=C['R'],fontsize=11,bbox=BOX)
 ax.set(xlim=(10.5,16.9),ylim=(8,185),xlabel='Address x',ylabel='Product height y')
 ax.set_xticks([11,12,13,14,15,16]);ax.set_yticks([26,65,91,143])
 ax.set_title(prefix+'Three guide triangles: N = 91',loc='left',pad=12)

def right_counterexample(ax,prefix='B. '):
 style(ax);f=features(7,3);V=f['V'];R=f['R'];A=(7,21)
 ax.add_patch(Polygon([V,A,R],closed=True,facecolor=C['R'],alpha=.1))
 ax.axhline(21,color=C['N'],ls=(0,(5,3)),lw=1)
 ax.axvline(7,color=C['R'],ls=(0,(2,2)),lw=1,alpha=.6)
 ax.plot([5,7],[21,21],color=C['N'],lw=2)
 ax.plot([7,7],[21,22],color=C['R'],lw=2)
 ax.plot([5,7],[21,22],color=C['R'],lw=2.5)
 ax.plot([6.86,6.86,7],[21,21.14,21.14],color=C['row'],lw=.9)
 dot(ax,V,C['V']);dot(ax,R,C['R']);dot(ax,A,C['N'],filled=False,size=25)
 ax.text(5.0,20.73,'V = (5, 21)',color=C['V'],fontsize=10,bbox=BOX)
 ax.text(6.5,22.1,'R = (7, 22)',color=C['R'],fontsize=10,bbox=BOX)
 ax.text(6,20.91,r'$a_R=2$',ha='center',color=C['N'],fontsize=11,bbox=BOX)
 ax.text(7.12,21.5,r'$b_R=1$',rotation=90,va='center',color=C['R'],fontsize=11,bbox=BOX)
 ax.text(6.0,21.68,r'$H_R=\sqrt{5}\approx2.236$',ha='center',color=C['R'],fontsize=11,bbox=BOX)
 ax.text(6.1,22.85,r'$\lfloor H_R\rfloor=2\ne1=b_R$',ha='center',fontsize=12,bbox=BOX)
 ax.set(xlim=(4.7,7.6),ylim=(20.45,23.2),xlabel='Address x',ylabel='Product height y')
 ax.set_xticks([5,6,7]);ax.set_yticks([21,22,23])
 ax.set_title(prefix+'Right-guide counterexample: N = 21',loc='left',pad=12)

def false_crossing(ax,prefix='C. '):
 style(ax); candidate=row(13);actual=[P for P in row(23) if P[0]<=32]
 T=candidate[-1];R=row(17)[0];V=(31,115);L=candidate[0]
 w=Fraction(14)+Fraction(115-91,143-91);W=(float(w),115)
 assert w==Fraction(188,13)
 ax.add_patch(Polygon([L,(L[0],115),W],closed=True,facecolor=C['R'],alpha=.08))
 ax.plot(*zip(*candidate),color=C['row'],marker='o',ms=3.5,lw=1.5,zorder=2)
 ax.plot(*zip(*actual),color=C['V'],marker='o',ms=3.5,lw=1.5,zorder=2)
 ax.plot([L[0],W[0]],[L[1],W[1]],color=C['R'],lw=1.7,zorder=3)
 ax.axhline(115,color=C['N'],ls=(0,(5,3)),lw=1)
 ax.axvline(15.5,color=C['T'],ls=(0,(3,3)),lw=1.3,zorder=1)
 dot(ax,T,C['T']);dot(ax,R,C['R']);dot(ax,V,C['V'],size=50)
 dot(ax,W,C['R'],filled=False,size=62)
 ax.text(10.8,178,'Candidate tooth m = 13',fontsize=9.7,color=C['row'],bbox=BOX)
 ax.text(26.6,178,'True row p = 23',fontsize=9.7,color=C['V'],bbox=BOX)
 ax.annotate(r'$W=(188/13,115)$',W,xytext=(10.8,155),fontsize=9.7,color=C['R'],
  bbox=BOX,arrowprops={'arrowstyle':'->','color':C['R'],'lw':.9})
 ax.annotate('V = (31, 115)',V,xytext=(26.5,149),fontsize=9.7,color=C['V'],
  bbox=BOX,arrowprops={'arrowstyle':'->','color':C['V'],'lw':.9})
 ax.text(10.8,96,r'$K(W)=-27/13<0$',color=C['R'],fontsize=9.7,bbox=BOX)
 ax.text(26.8,96,r'$K(V)=31>0$',color=C['V'],fontsize=9.7,bbox=BOX)
 ax.text(17.4,76,r'$H(L_m,W)\approx89.06729$',fontsize=10,color=C['R'],bbox=BOX)
 ax.text(17.4,54,r'$(115-\operatorname{round}H)/2=13$',fontsize=10,color=C['ink'],bbox=BOX)
 ax.text(21.3,33,r'$13\nmid115$',fontsize=12,color=C['R'],bbox=BOX)
 ax.annotate(r'Boundary $x=15.5$',(15.5,18),xytext=(18.0,13),fontsize=9,color=C['T'],
  bbox=BOX,arrowprops={'arrowstyle':'->','color':C['T'],'lw':.9})
 ax.text(20.0,128,r'$K(x)=2x-31$',fontsize=10,color=C['ink'],bbox=BOX)
 ax.set(xlim=(10.3,33),ylim=(8,191),xlabel='Address x',ylabel='Product height y')
 ax.set_xticks([11,15,19,23,27,31]);ax.set_yticks([34,69,115,143])
 ax.set_title(prefix+'A false crossing also has the pattern: N = 115',loc='left',pad=12)

def anchor_identity(ax,prefix='D. '):
 T=(0,1.3);R=(1,.25);V=(2.1,3.2);N=3.2;ax.set_axis_off()
 ax.axhline(N,color=C['N'],ls=(0,(5,3)),lw=1)
 for P,color in [(T,C['T']),(R,C['R'])]:
  A=(P[0],N)
  ax.add_patch(Polygon([V,A,P],closed=True,facecolor=color,alpha=.055))
  ax.plot([P[0],P[0]],[P[1],N],color=color,ls=(0,(2,2)),lw=1)
  ax.plot([P[0],V[0]],[P[1],V[1]],color=color,lw=2);dot(ax,P,color)
 ax.axvline(.5,ymin=.37,ymax=.91,color=C['muted'],ls=(0,(3,3)),lw=1)
 dot(ax,V,C['V'],filled=False,size=60)
 ax.text(-.25,1.08,r'$T_m=(C,\alpha)$',color=C['T'],fontsize=10,bbox=BOX)
 ax.text(.75,.03,r'$R_m=(C+1,\beta)$',color=C['R'],fontsize=10,bbox=BOX)
 ax.text(1.62,3.42,r'$V=(X,N)$',color=C['V'],fontsize=11,bbox=BOX)
 ax.text(1.80,3.76,'X is unknown',color=C['V'],fontsize=9.3,bbox=BOX)
 ax.text(.75,2.28,r'$D_T$',color=C['T'],fontsize=12,bbox=BOX)
 ax.text(1.57,1.65,r'$D_R$',color=C['R'],fontsize=12,bbox=BOX)
 ax.text(-.23,3.34,r'$y=N$',color=C['N'],fontsize=10,bbox=BOX)
 ax.text(.48,3.68,r'$C+\frac{1}{2}$',ha='center',color=C['muted'],fontsize=10,bbox=BOX)
 ax.text(1.15,-.51,r'$K=(D_T^2-D_R^2)-[(N-\alpha)^2-(N-\beta)^2]$',ha='center',fontsize=10.1)
 ax.text(1.15,-.90,r'$K=2X-2C-1$',ha='center',fontsize=13,color=C['ink'])
 ax.text(1.15,-1.28,'This identity requires distances to the unknown V.',ha='center',fontsize=9.1,color=C['muted'])
 ax.set(xlim=(-.45,2.75),ylim=(-1.5,4.2))
 ax.set_title(prefix+'A conditional midpoint distance test',loc='left',pad=12)

PANELS=[('guide_triangles',guides),('right_counterexample',right_counterexample),
        ('false_crossing',false_crossing),('anchor_identity',anchor_identity)]
META={'Author':'Dom the Developer','Subject':'Supplied toy coordinates and conditional geometric identities'}

def save(fig,name,title):
 fig.savefig(OUT/f'{name}.pdf',metadata={**META,'Title':title})
 fig.savefig(OUT/f'{name}.png',dpi=210,facecolor='white',metadata={'Author':'Dom the Developer','Title':title})
 plt.close(fig)

for name,draw in PANELS:
 fig,ax=plt.subplots(figsize=(6.6,4.65));fig.subplots_adjust(left=.115,right=.96,bottom=.18,top=.86)
 draw(ax,prefix='')
 fig.text(.115,.035,'Supplied toy factors; distances use numerical coordinates, not screen pixels.',fontsize=8.4,color=C['muted'])
 save(fig,name,'Selecting the Sawtooth: '+name.replace('_',' '))

fig,axs=plt.subplots(2,2,figsize=(13.2,9.5))
fig.subplots_adjust(left=.068,right=.975,bottom=.10,top=.90,wspace=.25,hspace=.46)
for (_,draw),ax in zip(PANELS,axs.flat):draw(ax)
fig.text(.068,.97,'SELECTING THE SAWTOOTH  |  TRIANGLES AND THE MIDPOINT TARGET',fontsize=13,fontweight='semibold',color=C['ink'],va='top')
fig.text(.068,.035,'By Dom the Developer. Toy factors are supplied. Coordinate distances are exact; display axes may have different scales.',fontsize=9,color=C['muted'])
save(fig,'triangle_targets','Selecting the Sawtooth: triangles and the midpoint target')

getcontext().prec=40
data={'author':'Dom the Developer','scope':'Supplied toy factors; no N-only selector is implemented.','examples':[]}
for p,q in [(13,7),(7,3)]:
 f=features(p,q);V=f['V'];measurements={}
 for name in ['L','T','R']:
  P=f[name];a=abs(P[0]-V[0]);b=abs(P[1]-V[1]);h2=a*a+b*b
  measurements[name]={'horizontal_leg':a,'vertical_leg':b,'squared_length':h2,'length_decimal':str(Decimal(h2).sqrt())}
 data['examples'].append({'N':p*q,'p':p,'q':q,'coordinates':f,'triangles':measurements})
N=115;T=row(13)[-1];R=row(17)[0];V=row(23)[PRIMES.index(5)]
w=Fraction(14)+Fraction(N-91,143-91);vertical=(N-T[1])**2-(N-R[1])**2;records=[]
for label,x in [('true_vertex',Fraction(V[0])),('interpolated_substitute',w)]:
 DT=(x-T[0])**2+(N-T[1])**2;DR=(x-R[0])**2+(N-R[1])**2;K=DT-DR-vertical
 assert K==2*x-2*T[0]-1
 records.append({'point':label,'x':str(x),'y':N,'D_T_squared':str(DT),'D_R_squared':str(DR),'K':str(K)})
assert V==(31,115) and w==Fraction(188,13)
wrong_h2=(w-11)**2+(N-26)**2
wrong_h=(Decimal(wrong_h2.numerator)/Decimal(wrong_h2.denominator)).sqrt()
data['false_crossing']={'N':115,'supplied_factors':[23,5],'candidate_prime':13,'candidate_row':row(13),
 'true_row':row(23),'T_m':T,'R_m':R,'boundary_x':'31/2','distance_records':records,
 'wrong_left_hypotenuse_squared':str(wrong_h2),'wrong_left_hypotenuse_decimal':str(wrong_h),
 'rounded_wrong_hypotenuse':89,'decoder_output':13,'decoder_output_divides_N':False}
(ROOT/'exact_examples.json').write_text(json.dumps(data,indent=2)+'\n')
print('Wrote five vector PDF/PNG figure pairs and exact toy-example data.')
