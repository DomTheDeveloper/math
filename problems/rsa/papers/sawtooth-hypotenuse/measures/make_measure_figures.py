"""Supplied-fixture figures for Selecting the Sawtooth.
By Dom the Developer. Only N=91 with supplied p=13,q=7 is used.
No N-only selector or factorization algorithm is implemented.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, getcontext
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc, Rectangle
import numpy as np

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
BYLINE='Dom the Developer'
P,Q,N=13,7,91
SMALLER=(2,3,5,7,11)
B,HGT,H2=3,65,4234
ROW=[(10+j,P*t) for j,t in enumerate(SMALLER,1)]
L,V,T,R=ROW[0],ROW[3],ROW[-1],(16,34)
W,G=4,117
getcontext().prec=40
HDEC=Decimal(H2).sqrt()
THETA=math.atan2(HGT,B); PHI=math.atan2(B,HGT); GAMMA=2*PHI
C={'ink':'#17314e','muted':'#63788c','blue':'#2576c7','purple':'#8656c2',
   'orange':'#d4770b','green':'#16894f','red':'#bf4545','grid':'#e3ebf2','slate':'#526779'}
BOX={'facecolor':'white','edgecolor':'none','alpha':.96,'pad':2.1}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.titlesize':14,
 'axes.titleweight':'semibold','text.color':C['ink'],'axes.labelcolor':C['ink'],
 'axes.edgecolor':'#b5c4d2','axes.spines.top':False,'axes.spines.right':False,
 'xtick.color':C['muted'],'ytick.color':C['muted'],'grid.color':C['grid'],
 'grid.linewidth':.65,'pdf.fonttype':42,'ps.fonttype':42})

def save(fig,name,title):
 meta={'Title':title,'Author':BYLINE,'Subject':'Selecting the Sawtooth: supplied toy measurements',
       'Creator':'Selecting the Sawtooth figure source','CreationDate':None,'ModDate':None}
 fig.savefig(OUT/f'{name}.pdf',metadata=meta,facecolor='white')
 fig.savefig(OUT/f'{name}.png',dpi=210,facecolor='white',metadata={'Author':BYLINE,'Title':title})
 plt.close(fig)

def dim(ax,a,b,label,at,color=None,rotation=0,fs=12):
 color=color or C['slate']
 ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'<->','color':color,'lw':1.2})
 ax.text(*at,label,color=color,fontsize=fs,ha='center',va='center',rotation=rotation,bbox=BOX)

def base_style(ax,title,xlim=(-.9,4.1),ylim=(-1.65,3.25)):
 ax.set(xlim=xlim,ylim=ylim);ax.set_aspect('equal');ax.axis('off');ax.set_title(title,loc='left',pad=12)

def right_mark(ax,x,y,size=.19):
 ax.plot([x,x+size,x+size],[y+size,y+size,y],color=C['slate'],lw=1)

def triangle(ax,prefix='A. '):
 base_style(ax,prefix+'Selected right triangle')
 ax.add_patch(Polygon([(0,0),(3,0),(0,2.2)],closed=True,fc=C['blue'],alpha=.10))
 ax.plot([0,3],[0,0],color=C['orange'],lw=2.8)
 ax.plot([0,0],[0,2.2],color=C['purple'],lw=2.8)
 ax.plot([0,3],[2.2,0],color=C['blue'],lw=2.8)
 right_mark(ax,0,0)
 ax.scatter([0,3,0],[0,0,2.2],s=24,c=C['blue'],zorder=4)
 dim(ax,(0,-.33),(3,-.33),r'$b=3$',(1.5,-.59),C['orange'])
 dim(ax,(-.32,0),(-.32,2.2),r'$h=65$',(-.61,1.1),C['purple'],90)
 ax.text(1.8,1.35,r'$H=\sqrt{4234}$',color=C['blue'],fontsize=13,ha='center',bbox=BOX)
 ax.text(1.5,2.66,r'$\theta=\arctan(h/b)$  (see equal-scale angle panel)',ha='center',fontsize=9.8,color=C['muted'])
 ax.text(1.5,-1.03,r'$A_\triangle=bh/2=195/2$',ha='center',fontsize=12)
 ax.text(1.5,-1.42,r'$P_\triangle=b+h+H=68+\sqrt{4234}$',ha='center',fontsize=11.4)

def rectangle(ax,prefix='B. '):
 base_style(ax,prefix+'Rectangle: midpoint reflection')
 ax.add_patch(Rectangle((0,0),3,2.2,fc=C['green'],ec=C['green'],lw=2.4,alpha=.14))
 ax.plot([0,3,3,0,0],[0,0,2.2,2.2,0],color=C['green'],lw=2.6)
 ax.add_patch(Polygon([(0,0),(3,0),(0,2.2)],closed=True,fc=C['blue'],alpha=.10))
 ax.plot([0,3],[2.2,0],color=C['blue'],lw=1.8,ls=(0,(4,3)))
 dim(ax,(0,-.33),(3,-.33),r'$b=3$',(1.5,-.59),C['orange'])
 dim(ax,(-.32,0),(-.32,2.2),r'$h=65$',(-.61,1.1),C['purple'],90)
 ax.scatter([1.5],[1.1],s=26,color=C['purple'],zorder=7)
 ax.text(1.5,2.66,r'$M=(b/2,h/2)=(1.5,32.5)$',ha='center',fontsize=10.5,color=C['purple'])
 ax.annotate('',xy=(1.15,1.05),xytext=(1.85,1.05),arrowprops={'arrowstyle':'->','color':C['purple'],'lw':1.4,'connectionstyle':'arc3,rad=.65'})
 ax.text(1.5,1.78,r'$180^\circ$ about $M$',ha='center',fontsize=10.5,color=C['purple'],bbox=BOX)
 ax.text(1.5,.66,r'$M$',ha='center',fontsize=11,color=C['purple'],bbox=BOX)
 ax.text(1.5,-1.03,r'$A_{\rm rect}=bh=195$',ha='center',fontsize=12)
 ax.text(1.5,-1.42,r'$P_{\rm rect}=2(b+h)=136$',ha='center',fontsize=11.4)

def super_triangle(ax,prefix='C. '):
 base_style(ax,prefix+'Super triangle: reflected halves',xlim=(-2.55,2.55),ylim=(-1.8,3.2))
 ax.add_patch(Polygon([(-1.5,0),(0,0),(0,2.2)],closed=True,fc=C['purple'],alpha=.13))
 ax.add_patch(Polygon([(0,0),(1.5,0),(0,2.2)],closed=True,fc=C['blue'],alpha=.13))
 ax.plot([-1.5,0,1.5],[0,2.2,0],color=C['blue'],lw=2.6)
 ax.plot([-1.5,1.5],[0,0],color=C['orange'],lw=2.6)
 ax.plot([0,0],[-.1,2.5],color=C['purple'],lw=1.25,ls=(0,(4,3)))
 right_mark(ax,0,0,.16)
 ax.text(-.9,1.3,r'$H$',color=C['blue'],fontsize=14,bbox=BOX)
 ax.text(.9,1.3,r'$H$',color=C['blue'],fontsize=14,bbox=BOX)
 ax.text(.20,1.10,r'$h=65$',rotation=90,va='center',color=C['purple'],fontsize=11,bbox=BOX)
 ax.text(0,2.78,'Line reflection through the apex and base midpoint',ha='center',fontsize=9.7,color=C['muted'])
 dim(ax,(-1.5,-.28),(0,-.28),r'$b$',(-.75,-.46),C['orange'],fs=10.5)
 dim(ax,(0,-.28),(1.5,-.28),r'$b$',(.75,-.46),C['orange'],fs=10.5)
 dim(ax,(-1.5,-.78),(1.5,-.78),r'$2b=6$',(0,-.99),C['orange'])
 ax.text(0,-1.38,r'$A_{\rm super}=bh=195$',ha='center',fontsize=11.7)
 ax.text(0,-1.72,r'$P_{\rm super}=2b+2H=6+2\sqrt{4234}$',ha='center',fontsize=10.7)

def super_square(ax,prefix='D. '):
 base_style(ax,prefix+'Super square: side b')
 ax.add_patch(Rectangle((.4,0),2.2,2.2,fc=C['green'],ec=C['green'],alpha=.13,lw=2.6))
 ax.plot([.4,2.6,2.6,.4,.4],[0,0,2.2,2.2,0],color=C['green'],lw=2.6)
 dim(ax,(.4,-.33),(2.6,-.33),r'$b=3$',(1.5,-.59),C['orange'])
 dim(ax,(.08,0),(.08,2.2),r'$b=3$',(-.2,1.1),C['orange'],90)
 ax.text(1.5,1.1,r'$A=b^2=9$',ha='center',fontsize=14,color=C['green'],bbox=BOX)
 ax.text(1.5,-1.03,r'$P=4b=12$',ha='center',fontsize=13)
 ax.text(1.5,-1.42,r'If the side is $2b$: $P=8b$, $A=4b^2$',ha='center',fontsize=10.7)

def atlas():
 fig,axes=plt.subplots(2,2,figsize=(13.8,11.6))
 fig.subplots_adjust(left=.055,right=.965,top=.865,bottom=.10,wspace=.16,hspace=.24)
 for fn,ax in zip((triangle,rectangle,super_triangle,super_square),axes.flat):fn(ax)
 fig.text(.055,.961,'SELECTING THE SAWTOOTH  |  BASE, HEIGHT, AND REFLECTED SHAPES',fontsize=19,weight='bold')
 fig.text(.055,.917,r'Supplied fixture $N=91=13\cdot7$:  $b=\pi(7)-1=3$,  $h=N-2p=65$,  $H^2=4234$',fontsize=14)
 fig.text(.055,.054,'By Dom the Developer. Shape schematics: base and height are scaled independently; each panel has its own display scale.',fontsize=10.5,color=C['muted'])
 fig.text(.055,.024,'Here b means the horizontal base. The earlier note used a different letter convention. Angle values are shown separately at equal scale.',fontsize=10.5,color=C['muted'])
 save(fig,'shape_atlas','Base, height, rectangle, reflected super triangle, and super square')

def standalone_shapes():
 for fn,name,title in ((triangle,'right_triangle','Selected right triangle'),(rectangle,'rectangle','Enclosing rectangle'),(super_triangle,'super_triangle','Reflected super triangle'),(super_square,'super_square','Super square with side b')):
  fig,ax=plt.subplots(figsize=(7,6.4));fig.subplots_adjust(left=.08,right=.96,top=.86,bottom=.14)
  fn(ax,prefix='');fig.text(.08,.94,'SELECTING THE SAWTOOTH',fontsize=13,weight='bold')
  fig.text(.08,.075,'By Dom the Developer. Supplied toy factors: N=91, p=13, q=7.',fontsize=9.5,color=C['muted'])
  fig.text(.08,.037,'Schematic proportions; numeric lengths use b=3 and h=65.',fontsize=9.5,color=C['muted'])
  save(fig,name,title)

def angles():
 fig=plt.figure(figsize=(13,6.1))
 gs=fig.add_gridspec(1,2,width_ratios=(1.05,1.1),left=.055,right=.97,bottom=.15,top=.79,wspace=.13)
 ax=fig.add_subplot(gs[0,0]);txt=fig.add_subplot(gs[0,1]);txt.axis('off')
 c,s=B/math.sqrt(H2),HGT/math.sqrt(H2)
 tt=np.linspace(0,math.pi/2,250)
 ax.plot(np.cos(tt),np.sin(tt),color='#c3cfdb',lw=1.4)
 ax.plot([0,1.04],[0,0],color=C['slate'],lw=1);ax.plot([0,0],[0,1.04],color=C['slate'],lw=1)
 ax.add_patch(Polygon([(0,0),(c,0),(c,s)],closed=True,fc=C['blue'],alpha=.14))
 ax.plot([0,c],[0,s],color=C['blue'],lw=2.8,zorder=4)
 ax.plot([c,c],[0,s],color=C['purple'],lw=1.8,ls=(0,(3,2)),zorder=5)
 ax.plot([0,c],[0,0],color=C['orange'],lw=3.5,zorder=5)
 ax.plot([0,c],[s,s],color=C['purple'],lw=1,ls=(0,(2,2)))
 ax.scatter([c],[s],s=44,color=C['green'],edgecolors='white',zorder=6)
 ax.add_patch(Arc((0,0),.70,.70,theta1=0,theta2=math.degrees(THETA),color=C['blue'],lw=1.5))
 ax.text(.27,.24,r'$\theta$',color=C['blue'],fontsize=16)
 ax.add_patch(Arc((0,0),1.65,1.65,theta1=math.degrees(THETA),theta2=90,color=C['orange'],lw=2))
 ax.annotate(r'$\varphi=90^\circ-\theta$',xy=(.5*c,.825),xytext=(.34,.75),fontsize=12,color=C['orange'],arrowprops={'arrowstyle':'->','color':C['orange'],'lw':1})
 ax.annotate(r'$P=(b/H,\ h/H)$',xy=(c,s),xytext=(.32,1.04),fontsize=12,color=C['green'],arrowprops={'arrowstyle':'->','color':C['green'],'lw':1})
 ax.annotate(r'$b/H$',xy=(c/2,0),xytext=(.27,-.13),fontsize=12,color=C['orange'],arrowprops={'arrowstyle':'->','color':C['orange'],'lw':1})
 ax.text(-.07,.5,r'$h/H$',rotation=90,va='center',ha='center',fontsize=12,color=C['purple'])
 ax.text(-.045,-.055,'0',fontsize=10,color=C['muted']);ax.text(1.02,-.07,'1',fontsize=10,color=C['muted']);ax.text(-.07,1.02,'1',fontsize=10,color=C['muted'])
 ax.set(xlim=(-.16,1.14),ylim=(-.18,1.18));ax.set_aspect('equal');ax.axis('off')
 txt.text(0,.97,'Exact trigonometric coordinates',fontsize=15,weight='semibold')
 for label,y,col in [(r'$\sin\theta=\dfrac{h}{H}=\dfrac{65}{\sqrt{4234}}$',.80,'purple'),(r'$\cos\theta=\dfrac{b}{H}=\dfrac{3}{\sqrt{4234}}$',.61,'orange'),(r'$\tan\theta=\dfrac{h}{b}=\dfrac{65}{3}$',.42,'blue')]:
  txt.text(.02,y,label,fontsize=15,color=C[col],va='center')
 txt.text(.02,.22,rf'$\theta\approx{math.degrees(THETA):.6f}^\circ,\qquad\varphi\approx{math.degrees(PHI):.6f}^\circ$',fontsize=12.5)
 txt.text(.02,.08,rf'Super-triangle apex: $\gamma=2\varphi\approx{math.degrees(GAMMA):.6f}^\circ$',fontsize=12)
 txt.text(.02,-.06,r'$\tan\gamma=\dfrac{2bh}{h^2-b^2}=\dfrac{195}{2108}$',fontsize=13)
 fig.text(.055,.946,'SELECTING THE SAWTOOTH  |  ANGLES AT EQUAL SCALE',fontsize=19,weight='bold')
 fig.text(.055,.87,r'Unit-circle normalization preserves the true angle: $b^2+h^2=H^2$, so $(b/H)^2+(h/H)^2=1$.',fontsize=13)
 fig.text(.055,.057,'By Dom the Developer. Supplied fixture N=91, p=13, q=7. Equal scale on both axes; decimal angles are illustrations.',fontsize=10.5,color=C['muted'])
 save(fig,'angle_geometry','Equal-scale trigonometric geometry and reflected apex angle')

def whole_tooth():
 fig,axes=plt.subplots(1,2,figsize=(14,6.9));fig.subplots_adjust(left=.068,right=.965,bottom=.18,top=.73,wspace=.20)
 x=np.array([a for a,y in ROW],dtype=float);y=np.array([z for a,z in ROW],dtype=float);chord=L[1]+(x-L[0])*G/W
 ax=axes[0];ax.fill_between(x,L[1],y,color=C['blue'],alpha=.13);ax.fill_between(x,y,chord,color=C['orange'],alpha=.17)
 ax.plot(x,y,color=C['blue'],marker='o',ms=4,lw=2.3,zorder=4)
 ax.plot([L[0],T[0]],[L[1],T[1]],color=C['purple'],lw=1.8,ls=(0,(4,3)))
 ax.plot([L[0],T[0]],[L[1],L[1]],color=C['slate'],lw=1.1)
 ax.plot([T[0],T[0]],[L[1],T[1]],color=C['purple'],lw=1.1,ls=(0,(2,2)))
 ax.axhline(N,color=C['red'],lw=.9,ls=(0,(5,4)),alpha=.7);ax.scatter(*V,s=46,color=C['green'],edgecolors='white',zorder=6)
 for label,pt,offset,col in [('V = (14, 91)',V,(-78,8),'green'),('L = (11, 26)',L,(4,-20),'blue'),('T = (15, 143)',T,(-90,10),'purple')]:
  ax.annotate(label,pt,xytext=offset,textcoords='offset points',fontsize=10,color=C[col],bbox=BOX)
 for label,yy,col in [(r'Actual area: $351/2$',.91,'blue'),(r'Straight triangle: $wg/2=234$',.82,'purple'),(r'Difference: $117/2$',.73,'orange')]:
  ax.text(.04,yy,label,transform=ax.transAxes,color=C[col],fontsize=11.5,bbox=BOX)
 ax.set_title('A. Ascending tooth above its left height',loc='left',pad=14)
 ax.set(xlim=(10.65,15.45),ylim=(8,166),xlabel='Address x',ylabel='Product height y');ax.set_xticks([11,12,13,14,15]);ax.set_yticks([26,65,91,143]);ax.grid(True);ax.set_axisbelow(True)
 ax=axes[1];ax.add_patch(Polygon([L,T,R],closed=True,fc=C['purple'],alpha=.11));ax.add_patch(Polygon(ROW+[R],closed=True,fc=C['blue'],alpha=.12))
 ax.plot([L[0],T[0]],[L[1],T[1]],color=C['purple'],lw=1.8,ls=(0,(4,3)));ax.plot([T[0],R[0]],[T[1],R[1]],color=C['purple'],lw=2)
 ax.plot([L[0],R[0]],[L[1],R[1]],color=C['slate'],lw=1.1,ls=(0,(4,3)));ax.plot(*zip(*(ROW+[R])),color=C['blue'],marker='o',ms=4,lw=2,zorder=4)
 for pt,col in ((L,'blue'),(T,'purple'),(R,'orange')):ax.scatter(*pt,s=40,color=C[col],edgecolors='white',zorder=6)
 for label,pt,offset,col in [('L',L,(0,-18),'blue'),('T',T,(5,6),'purple'),('R = (16, 34)',R,(-82,-23),'orange')]:
  ax.annotate(label,pt,xytext=offset,textcoords='offset points',color=C[col],fontsize=10.5,bbox=BOX)
 for label,yy,col in [(r'Triangle $LTR$: $553/2$',.91,'purple'),(r'Closed actual polygon: $218$',.82,'blue'),(r'Difference: $117/2$',.73,'orange')]:
  ax.text(.04,yy,label,transform=ax.transAxes,color=C[col],fontsize=11.5,bbox=BOX)
 ax.set_title('B. Include the peak and the next reset',loc='left',pad=14)
 ax.set(xlim=(10.65,16.45),ylim=(8,166),xlabel='Address x',ylabel='Product height y');ax.set_xticks([11,12,13,14,15,16]);ax.set_yticks([26,65,91,143]);ax.grid(True);ax.set_axisbelow(True)
 fig.text(.068,.95,'SELECTING THE SAWTOOTH  |  THE WHOLE TOOTH IS PIECEWISE LINEAR',fontsize=19,weight='bold')
 fig.text(.068,.879,r'Supplied row $p=13$:  width $w=\pi(13)-2=4$,  rise $g=13(11-2)=117$.',fontsize=13.5)
 fig.text(.068,.822,r'The enclosing rectangle has area $wg=468$. The actual tooth and a straight triangle have different areas.',fontsize=12.5)
 fig.text(.068,.09,'By Dom the Developer. Exact rational areas for the supplied fixture; display axes have different scales.',fontsize=10.5,color=C['muted'])
 fig.text(.068,.047,'The gap shading applies to this row. No general claim that every prime-row graph lies below its endpoint chord is made.',fontsize=10.3,color=C['muted'])
 save(fig,'whole_tooth','Actual sawtooth area, ascending chord triangle, and peak-reset triangle')

def shoelace(points):
 return abs(sum(F(x)*v-F(y)*u for (x,y),(u,v) in zip(points,points[1:]+points[:1])))/2

def write_data():
 actual=sum(F((a-L[1])+(b-L[1]),2)*(x1-x0) for (x0,a),(x1,b) in zip(ROW,ROW[1:]))
 assert actual==F(351,2) and shoelace([L,T,R])==F(553,2) and shoelace(ROW+[R])==218
 record={'title':'Supplied-fixture triangle and shape measurements','byline':BYLINE,
 'scope':'One fixed supplied toy pair; no selector or factorization benchmark.',
 'supplied':{'N':N,'p':P,'q':Q},
 'notation':{'b':'horizontal selected base pi(q)-1','h':'selected height N-2p','H':'selected hypotenuse','w':'whole-row width pi(p)-2','g':'whole-row rise p*(previous_prime(p)-2)'},
 'selected_triangle':{'b':B,'h':HGT,'H_squared':H2,'H_decimal':str(HDEC),'area':'195/2','perimeter_exact':'68+sqrt(4234)'},
 'rectangle':{'width':B,'height':HGT,'area':195,'perimeter':136,'midpoint':['3/2','65/2'],'construction':'Half-turn about the hypotenuse midpoint produces the opposite congruent triangle.'},
 'super_triangle':{'base':6,'height':65,'equal_side_squared':H2,'area':195,'perimeter_exact':'6+2*sqrt(4234)','reflection_axis':'The altitude line through the apex and midpoint of the full2b base.'},
 'super_square':{'side':3,'perimeter':12,'area':9},
 'alternative_square':{'side':6,'perimeter':24,'area':36,'note':'Different convention: side2b rather than sideb.'},
 'angles':{'theta_radians':THETA,'theta_degrees':math.degrees(THETA),'phi_degrees':math.degrees(PHI),'gamma_degrees':math.degrees(GAMMA),'sin_theta_exact':'65/sqrt(4234)','cos_theta_exact':'3/sqrt(4234)','tan_theta_exact':'65/3','sin_gamma_exact':'195/2117','cos_gamma_exact':'2108/2117','tan_gamma_exact':'195/2108','note':'Exact ratios are symbolic or rational; decimal angles are display approximations.'},
 'whole_tooth':{'samples':ROW,'L':L,'V':V,'T':T,'R':R,'width':W,'rise':G,'straight_right_triangle_area':234,'rectangle_area':468,'actual_ascending_area_above_left_height':str(actual),'triangle_LTR_area':'553/2','actual_closed_polygon_area':218,'gap_for_this_fixture':'117/2'},
 'display_note':'Shape atlas panels have schematic proportions and independent scales. The unit-circle figure has equal axis scales. Whole-tooth axes have unequal display scales; areas refer to numerical coordinates.'}
 (ROOT/'illustrative_measures.json').write_text(json.dumps(record,indent=2)+'\n')

if __name__=='__main__':
 write_data();atlas();standalone_shapes();angles();whole_tooth()
 print('Generated seven vector PDFs, seven PNG previews, and exact supplied-fixture data.')
