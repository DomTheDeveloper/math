"""Dom the Developer: sampled calculus illustrations and recorded certificate trace.
The supplied divisor is only for local illustration, not a factor search.
Local trapezoidal curves are not interval certificates.
"""
from pathlib import Path
import hashlib,json,math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator,FixedFormatter
RSA_ROOT=Path(__file__).resolve().parents[2]
ARTIFACTS=RSA_ROOT/'artifacts'/'universal-selectors'
OUT=RSA_ROOT/'papers'/'universal-selectors'/'figures'
BLUE,TEAL,GOLD='#176aa0','#008b83','#dc921b'
INK,MUTED='#182c47','#53616e'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.2,
 'axes.titlesize':9,'axes.titleweight':'bold','axes.labelsize':8.4,
 'xtick.labelsize':7.7,'ytick.labelsize':7.7,'axes.spines.top':False,
 'axes.spines.right':False,'axes.edgecolor':'#90a1b5','text.color':INK,
 'grid.color':'#dce5ee','grid.linewidth':.6,'savefig.facecolor':'white',
 'pdf.fonttype':42,'svg.fonttype':'none','lines.linewidth':1.15})
def energy(t,N):
 t=np.asarray(t)
 return np.sin(np.pi*t)**2+np.sin(np.pi*N/t)**2
def energy_prime(t,N):
 t=np.asarray(t)
 return np.pi*np.sin(2*np.pi*t)-np.pi*N/t**2*np.sin(2*np.pi*N/t)
def energy_second(t,N):
 t=np.asarray(t)
 return (2*np.pi**2*np.cos(2*np.pi*t)+2*np.pi*N/t**3*np.sin(2*np.pi*N/t)
         +2*np.pi**2*N**2/t**4*np.cos(2*np.pi*N/t))
def local_energy(h,N,d):
 assert N%d==0
 h=np.asarray(h)
 return np.sin(np.pi*h)**2+np.sin(-np.pi*N*h/(d*(d+h)))**2
def save(fig,stem,description,inputs):
 OUT.mkdir(parents=True,exist_ok=True);files=[]
 for ext in ('pdf','png','svg'):
  path=OUT/f'{stem}.{ext}'
  meta={'Title':stem,'Creator':'Dom the Developer'}
  if ext=='pdf':meta.update({'Author':'Dom the Developer','Subject':description})
  else:meta['Description']=description
  temporary=path.with_name(f'.{stem}.building.{ext}')
  fig.savefig(temporary,format=ext,dpi=240,metadata=meta)
  temporary.replace(path)
  files.append({'path':str(path.relative_to(RSA_ROOT)),'bytes':path.stat().st_size,
                'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 size=[float(x) for x in fig.get_size_inches()];plt.close(fig)
 print(stem, size, flush=True)
 return {'stem':stem,'dimensions_inches':size,'description':description,
         'inputs':inputs,'files':files}
def energy_figure():
 N,d=45,3;t=np.linspace(2.,6.,20001);h=np.linspace(-.04,.04,1601)
 fig,axes=plt.subplots(2,2,figsize=(7.1,4.2),layout='constrained')
 a,b,c,z=axes.flat
 for ax in (a,b,c):
  ax.set(xlim=(2,6),xlabel='t');ax.set_xticks([2,3,4,5,6]);ax.grid(alpha=.65)
  for divisor in (3,5):ax.axvline(divisor,color=TEAL,alpha=.22,lw=.75)
  ax.axvline(2.5,color=GOLD,alpha=.55,lw=.8,ls=':')
 a.plot(t,energy(t,N),color=BLUE)
 a.set(title='(a) Energy on the displayed window',ylabel=r'$E_{45}(t)$',ylim=(-.1,2.25))
 a.scatter([3,5],[0,0],color=TEAL,s=20,zorder=5)
 a.scatter([2.5],[1],color=GOLD,marker='D',s=27,zorder=6)
 a.annotate('Nondivisor local minimum\n'+r'$t=5/2,\ E=1$',
   xy=(2.5,1),xytext=(3.45,1.98),fontsize=7.2,ha='left',va='top',
   bbox={'facecolor':'white','edgecolor':'none','alpha':.92,'pad':1.5},
   arrowprops={'arrowstyle':'->','color':GOLD,'lw':.85})
 b.plot(t,energy_prime(t,N),color=TEAL);b.axhline(0,color=MUTED,lw=.65)
 b.set(title='(b) Analytic first derivative',ylabel=r"$E'_{45}(t)$")
 b.scatter([3,5],[0,0],color=TEAL,s=20,zorder=5)
 b.scatter([2.5],[0],color=GOLD,marker='D',s=24,zorder=5)
 c.plot(t,energy_second(t,N),color=BLUE);c.axhline(0,color=MUTED,lw=.65)
 c.set(title='(c) Analytic second derivative',ylabel=r"$E''_{45}(t)$")
 c.scatter([2.5],[2*np.pi**2*(1296/25-1)],color=GOLD,marker='D',s=24,zorder=5)
 c.set_yticks([-2000,0,2000])
 z.plot(h,local_energy(h,N,d),color=BLUE,label=r'$E_{45}(3+h)$')
 z.plot(h,26*np.pi**2*h*h,color=GOLD,ls='--',label=r'$26\pi^2h^2$')
 z.set(title='(d) Local quadratic approximation',xlabel='h = t − 3',
       ylabel='Energy',xlim=(-.04,.04),ylim=(-.012,.44))
 z.set_xticks([-.04,-.02,0,.02,.04]);z.grid(alpha=.65)
 z.legend(loc='upper center',fontsize=7.1,frameon=False,handlelength=1.6)
 fig.suptitle('Energy, derivatives, and a local divisor model | N = 45',fontsize=10,fontweight='bold')
 fig.supxlabel('Sampled displayed windows; d = 3 is supplied for the local illustration. No numerical interval certificate.',
               fontsize=7.1,color=MUTED)
 return save(fig,'energy-derivatives',
  'N45: sampled E, analytic Eprime and Esecond on [2,6]; E(3+h) versus 26*pi^2*h^2. '
  'Gold marks the nondivisor strict local minimum t=5/2. Local divisor 3 is supplied. No interval certificate.',
  {'N':45,'displayed_window':[2,6],'displayed_samples':len(t),'supplied_divisor':3,
   'local_h_window':[-.04,.04],'local_samples':len(h),
   'energy_formula':'sin(pi*t)^2+sin(pi*N/t)^2',
   'first_derivative':'pi*sin(2*pi*t)-pi*N/t^2*sin(2*pi*N/t)',
   'second_derivative':'2*pi^2*cos(2*pi*t)+2*pi*N/t^3*sin(2*pi*N/t)+2*pi^2*N^2/t^4*cos(2*pi*N/t)',
   'quadratic_coefficient_exact':'26*pi^2','known_divisors_in_window':[3,5],
   'nondivisor_stationary_point':{'t':'5/2','E':1,'Eprime':0,'Esecond':'2*pi^2*(1296/25-1)'},
   'derivatives_are_analytic':True,'numerical_interval_certificate':False})
def local_integral_figure():
 N,d=45,3;n=N.bit_length();beta=4*N*N*n
 width=1/math.sqrt(beta*26*np.pi**2);u=np.linspace(-6.,6.,24001)
 kernel=np.exp(-beta*local_energy(width*u,N,d))
 normalized=np.r_[0.,np.cumsum((kernel[1:]+kernel[:-1])*np.diff(u)/2)]
 cumulative=width*normalized;mid=len(u)//2
 assert u[mid]==0 and kernel[mid]==1 and np.all(np.diff(normalized)>=0)
 fig,(a,b)=plt.subplots(1,2,figsize=(7.1,3.4),layout='constrained')
 for ax in (a,b):
  ax.set(xlim=(-6,6),xlabel=r'$(t-3)/w$');ax.set_xticks([-6,-3,0,3,6]);ax.grid(alpha=.6)
 a.fill_between(u,kernel,color=TEAL,alpha=.13)
 a.fill_between(u[:mid+1],kernel[:mid+1],color=GOLD,alpha=.38,label='Shaded prefix to t = 3')
 a.plot(u,kernel,color=TEAL);a.axvline(0,color=GOLD,ls=':',lw=.9)
 a.set(title='(a) Resolved local kernel and shaded area',
       ylabel=r'$K(t)=e^{-\beta E_{45}(t)}$',ylim=(-.025,1.14))
 a.legend(loc='upper left',fontsize=7,frameon=False,handlelength=1.2)
 b.plot(u,normalized,color=BLUE)
 b.scatter([0],[normalized[mid]],color=GOLD,s=28,zorder=5)
 b.vlines(0,0,normalized[mid],color=GOLD,ls=':',lw=.9)
 b.hlines(normalized[mid],-6,0,color=GOLD,ls=':',lw=.9)
 b.set(title='(b) Cumulative local integral',ylabel=r'$L(t)/w$',ylim=(-.04,1.98))
 b.text(.03,.96,r'$L(t)=\int_{3-6w}^{t}K(s)\,ds$'+'\n'+r"$L'(t)=K(t)$",
  transform=b.transAxes,ha='left',va='top',fontsize=8.4,
  bbox={'facecolor':'white','edgecolor':'none','alpha':.92,'pad':1.5})
 b.text(.97,.08,f'L(3 + 6w) ≈ {cumulative[-1]:.6g}',
        transform=b.transAxes,ha='right',va='bottom',fontsize=7.5)
 fig.suptitle('A local integral near supplied divisor 3 | N = 45, β = 48,600',fontsize=10,fontweight='bold')
 fig.supxlabel(r'$w=(48600\cdot26\pi^2)^{-1/2}$'+f' ≈ {width:.7g}; 24,001 samples across ±6w.\n'
  'Sampled local trapezoidal area, not an interval certificate or the full padded prefix integral.',
  fontsize=7.1,color=MUTED)
 return save(fig,'integral-local-peak',
  'Sampled kernel near supplied divisor3. Normalized coordinate (t-3)/w is in [-6,6]. '
  'The shaded area in normalized coordinates is L(3)/w, matching the gold point. '
  'The physical prefix integral L(3) is w times that shaded area. '
  'L(t)=integral from 3-6w to t of K(s)ds, so Lprime=K. This is C45 minus a constant, not padded J45. '
  'The 24001-point trapezoidal curve is not an interval certificate.',
  {'N':N,'bitlength':n,'beta':beta,'supplied_divisor':d,
   'gaussian_width_exact':'(48600*26*pi^2)^(-1/2)','gaussian_width_float':width,
   'normalized_window':[-6,6],'physical_window':[d-6*width,d+6*width],
   'sample_count':len(u),'normalized_sample_step':float(u[1]-u[0]),
   'physical_sample_step':float(width*(u[1]-u[0])),
   'stable_energy_formula':'sin(pi*h)^2+sin(-pi*N*h/(d*(d+h)))^2',
   'cumulative_definition':'L(t)=integral from d-6*w to t of exp(-beta*E_N(s)) ds',
   'relationship_to_unpadded_C':'L(t)=C_N(t)-C_N(d-6*w)',
   'relationship_to_padded_J':'J_N(x)=C_N(x+1/2); not plotted',
   'cumulative_plot_ordinate':'L(t)/w',
   'gold_shaded_area':'L(3)/w in normalized axes; physical area is w times this',
   'exact_derivative_identity':'dL/dt=K(t); d(L/w)/d((t-d)/w)=K(t)',
   'sampled_local_total':float(cumulative[-1]),
   'sampled_local_prefix_to_divisor':float(cumulative[mid]),
   'gaussian_total_approximation':math.sqrt(math.pi)*width,
   'kernel_at_local_endpoints':[float(kernel[0]),float(kernel[-1])],
   'integration_method':'float64 composite trapezoid, illustrative only',
   'numerical_interval_certificate':False})
def search_trace_figure():
 source=ARTIFACTS/'certified-4087-result.json'
 receipt=json.loads(source.read_text());result=receipt['result']
 assert result['N']==4087 and result['complete']
 assert result['query_count']==len(result['queries'])==12 and result['callbacks']==957135
 assert sum(q['callback_evaluations'] for q in result['queries'])==result['callbacks']
 lo,hi=1,result['N'];trace=[]
 for step,q in enumerate(result['queries'],1):
  B,decision=q['B'],q['certified_decision']
  assert B==(lo+hi)//2 and isinstance(decision,bool)
  assert q['finite'] and q['imag_contains_zero'] and q['radius_below_sufficient_tolerance']
  before=[lo+1,hi]
  if decision:hi=B
  else:lo=B
  trace.append({'query':step,'B':B,'certified_decision':decision,
   'candidates_before':before,'candidates_after':[lo+1,hi],'remaining_candidates':hi-lo,
   'callback_evaluations':q['callback_evaluations']})
 assert (lo,hi)==(60,61)
 fig,ax=plt.subplots(figsize=(3.45,3.1))
 fig.subplots_adjust(left=.16,right=.94,bottom=.23,top=.85)
 steps=np.arange(1,len(trace)+1)
 ax.plot([r['B'] for r in trace],steps,color='#a7b8c8',lw=.85,zorder=1)
 for row in trace:
  color,marker=(TEAL,'o') if row['certified_decision'] else (GOLD,'D')
  ax.scatter(row['B'],row['query'],c=color,marker=marker,s=20,zorder=3)
  ax.annotate(str(row['B']),xy=(row['B'],row['query']),xytext=(5,0),
   textcoords='offset points',va='center',ha='left',fontsize=7.1,color=INK)
 ax.set_xscale('log');ax.set(xlim=(24,4200),ylim=(12.7,.35))
 ax.xaxis.set_major_locator(FixedLocator([32,64,128,512,2048]))
 ax.xaxis.set_major_formatter(FixedFormatter(['32','64','128','512','2048']))
 ax.xaxis.set_minor_locator(FixedLocator([]));ax.set_yticks(steps)
 ax.set_xlabel('Tested prefix endpoint B (log scale)',fontsize=7.6,labelpad=4)
 ax.set_ylabel('Query',fontsize=8);ax.tick_params(axis='both',labelsize=7.1)
 ax.grid(axis='x',alpha=.65)
 handles=[Line2D([],[],color=TEAL,marker='o',ls='',markersize=4,label='Certified true'),
          Line2D([],[],color=GOLD,marker='D',ls='',markersize=4,label='Certified false')]
 ax.legend(handles=handles,loc='upper left',frameon=False,fontsize=6.9,
           handletextpad=.25,borderpad=.05,labelspacing=.4)
 fig.suptitle('N = 4087: recorded certificate trace',y=.975,fontsize=9.2,fontweight='bold')
 fig.text(.5,.085,'Final boundary: B = 60 false; B = 61 true',ha='center',va='center',fontsize=7.6)
 fig.text(.5,.025,'12 queries · 957,135 callbacks · 3.823 s',ha='center',va='center',fontsize=7.4,color=MUTED)
 return save(fig,'selector-search-4087',
  'All12 actual prefix queries and certified decisions from the existing N4087 receipt. '
  'Final boundary B60 false/B61 true, least divisor61, 957135 callbacks, 3.823 seconds. '
  'This plot performs no new integral evaluations.',
  {'receipt_path':str(source.relative_to(RSA_ROOT)),
   'receipt_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
   'N':result['N'],'bits':result['bits'],'least_divisor':result['least_factor'],
   'query_count':result['query_count'],'callbacks':result['callbacks'],'seconds':result['seconds'],
   'elapsed_seconds_including_validation':receipt['elapsed_seconds_including_validation'],
   'threshold_exact':f"3/{2*result['N']**7}",'trace':trace,
   'final_false_B':lo,'final_true_B':hi,
   'final_boundary_receipts':[q for q in result['queries'] if q['B'] in (60,61)],
   'new_integral_evaluations_performed_by_plotter':0})
def main():
 figures=[energy_figure(),local_integral_figure(),search_trace_figure()]
 source_names=['certified-toy-results.json','certified-toy-retry.json','certified-4087-result.json']
 source_data=[json.loads((ARTIFACTS/name).read_text()) for name in source_names]
 costs=[r for r in source_data[0]['growth_examples'] if r['complete']]
 costs.extend([source_data[1]['result'],source_data[2]['result']])
 data={'title':'Universal selectors: calculus and certificate figures',
  'author':'Dom the Developer','manuscript_date':'2026-12-06',
  'scope':'Sampled calculus/local areas use a supplied small divisor; trace reuses a bounded certified receipt.',
  'figures':figures,
  'updated_measured_cost_chart':{
   'stem':'certified-evaluation-cost','nominal_dimensions_inches':[7.1,3.6],
   'rows':[{k:r[k] for k in ['N','bits','least_factor','query_count','callbacks','seconds']} for r in costs],
   'sources':[{'path':str((ARTIFACTS/name).relative_to(RSA_ROOT)),
               'sha256':hashlib.sha256((ARTIFACTS/name).read_bytes()).hexdigest()} for name in source_names],
   'interpretation':'Successful searches only; the first inconclusive N3599 attempt remains in its receipt. No scaling law inferred.'}}
 path=ARTIFACTS/'revision-figure-data.json'
 path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
 print(path)
if __name__=='__main__':main()
