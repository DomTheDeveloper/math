"""Build the first-page vector figure at N=91 from rational points."""
from verify import point, stage, F
from math import log2,atan,pi
def comp(x):return .5+atan(log2(float(x))/2.6)/pi
center=stage(91,7)[0] # plotting reference, separate from the sampler
frames=[point(91,F(2)**(-k)*(1-F(i,36))) for k in range(-10,11) for i in range(18)]
with open('panels.tex','w') as f:
 for j,name in enumerate('LVTR'):
  f.write(r'\begin{scope}[shift={('+str(4.1*j)+r',0)}]'+'\n')
  f.write(r'\draw[sky] (0,-1.83)--(0,1.83);\draw[wine](-1.95,0)--(1.95,0);'+'\n')
  f.write(r'\node[above,text=sky] at (0,1.9){$'+name+'='+str(center[j])+r'$};'+'\n')
  for side,color in ((-1,'teal'),(1,'amber')):
   pts=[(1.94*side*comp((v.right[j]-center[j]) if side>0 else (center[j]-v.left[j])),1.89*comp(91-v.below)) for v in frames]
   for sign in (-1,1):
    f.write(r'\draw['+color+r',thick,line join=round] '+'--'.join('(%.4f,%.4f)'%(x,y*sign) for x,y in pts)+';\n')
    x,y=pts[13*18]
    f.write(r'\fill['+color+'] (%.4f,%.4f) circle (1.7pt);\n'%(x,sign*y))
  f.write(r'\draw[ink,fill=white](0,0)circle(2pt);\end{scope}'+'\n')
