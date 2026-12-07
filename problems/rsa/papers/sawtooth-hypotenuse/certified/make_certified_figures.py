#!/usr/bin/env python3
"""Fixed supplied-fixture illustrations, by Dom the Developer, December 7, 2026.

No arguments, unknown-input solver, candidate search, or timing benchmark.
Exact labels use Fraction; smooth illustration coordinates use plotting floats.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
COL = {'ink':'#17314e', 'muted':'#63788c', 'blue':'#2576c7',
       'purple':'#8656c2', 'orange':'#d4770b', 'green':'#16894f',
       'red':'#bf4545', 'grid':'#e3ebf2', 'slate':'#526779'}
BOX = {'facecolor':'white', 'edgecolor':'none', 'alpha':.96, 'pad':2.2}
plt.rcParams.update({
    'font.family':'DejaVu Sans', 'font.size':12.2,
    'axes.titlesize':14.2, 'axes.titleweight':'semibold',
    'axes.labelsize':12.2, 'text.color':COL['ink'],
    'axes.labelcolor':COL['ink'], 'axes.edgecolor':'#b5c4d2',
    'axes.spines.top':False, 'axes.spines.right':False,
    'xtick.color':COL['muted'], 'ytick.color':COL['muted'],
    'xtick.labelsize':11.2, 'ytick.labelsize':11.2,
    'grid.color':COL['grid'], 'grid.linewidth':.7,
    'pdf.fonttype':42, 'ps.fonttype':42,
})


def exact(x):
    x = F(x)
    return x.numerator if x.denominator == 1 else str(x)


def canvas(title, subtitle):
    fig, axes = plt.subplots(1, 2, figsize=(12.6, 6.8))
    fig.subplots_adjust(left=.075, right=.97, top=.815, bottom=.19, wspace=.28)
    fig.text(.075, .953, title, fontsize=18.3, weight='bold')
    fig.text(.075, .904, subtitle, fontsize=12.6, color=COL['slate'])
    for ax in axes:
        ax.grid(True, zorder=0)
        ax.set_axisbelow(True)
    return fig, axes


def footer(fig, line1, line2):
    fig.text(.075, .065, line1, fontsize=10.5, color=COL['muted'])
    fig.text(.075, .025, line2, fontsize=10.5, color=COL['muted'])


def save(fig, stem, title):
    metadata = {'Title':title, 'Author':'Dom the Developer',
                'Subject':'Certified recovery: proof bounds and supplied toy illustrations',
                'Creator':'Selecting the Sawtooth figure source',
                'CreationDate':None, 'ModDate':None}
    fig.savefig(OUT / f'{stem}.pdf', facecolor='white', metadata=metadata)
    fig.savefig(OUT / f'{stem}.png', dpi=210, facecolor='white',
                metadata={'Title':title, 'Author':'Dom the Developer'})
    plt.close(fig)


def area_certificate():
    fig, (ax, bx) = canvas(
        'THE FULL SQUARE-ROOT AREA CERTIFICATE',
        'The tolerated area error doubles; evaluating the selected area remains an additional task.',
    )
    ax.set_title('A. A larger certified area-error window', loc='left', pad=13)
    for y, width, color, label in (
        (1.65, .5, COL['blue'], 'Previous sufficient window'),
        (.75, 1.0, COL['green'], 'Audited sufficient window'),
    ):
        ax.fill_between([-width, width], y-.16, y+.16, color=color, alpha=.18)
        ax.plot([-width, width], [y, y], color=color, lw=3)
        ax.scatter([-width, width], [y, y], c=color, s=55, zorder=5)
        ax.text(0, y+.25, label, ha='center', fontsize=11.5, color=color)
    ax.axvline(0, color=COL['slate'], lw=1, ls=(0,(3,3)), alpha=.5)
    ax.text(0, 2.35, r'$|M-E|\leq\sqrt{N}/2\quad\longrightarrow\quad|M-E|\leq\sqrt{N}$',
            ha='center', fontsize=13, color=COL['ink'], bbox=BOX)
    ax.text(0, .18, '2048-bit normalized-area error budget', ha='center',
            fontsize=11.2, color=COL['slate'])
    ax.text(0, -.08, r'$2^{-1025}\quad\longrightarrow\quad2^{-1024}$',
            ha='center', fontsize=15, color=COL['green'])
    ax.set(xlim=(-1.18,1.18), ylim=(-.35,2.7),
           xticks=(-1,-.5,0,.5,1), yticks=[],
           xlabel=r'Area error normalized by $\sqrt{N}$')
    ax.spines['left'].set_visible(False)

    bx.set_title('B. Exact error transfer, illustrated on toys', loc='left', pad=13)
    bx.axhspan(-1,1,color=COL['green'],alpha=.055)
    for bound in (-1,1):
        bx.axhline(bound,color=COL['orange'],lw=1.2,ls=(0,(4,3)))
    bx.axhline(0,color=COL['slate'],lw=.8,alpha=.5)
    tt=np.linspace(-1,1,401)
    rows=[]
    for p,q,b,color in ((5,3,1,COL['orange']),(13,7,3,COL['blue']),
                        (13,11,4,COL['purple'])):
        N=p*q
        h=N-2*p
        E=b*h
        n=N.bit_length()
        radius=max(F(2),F(n,5))
        assert (q+radius)**2*N < (2*b*p*radius)**2
        e=tt*math.sqrt(N)
        error=q*e/(2*b*p-e)
        bx.plot(tt,error/float(radius),color=color,lw=2.2,
                label=rf'$N={N}$, supplied $(p,q)=({p},{q})$')
        bx.scatter([-1,1],[error[0]/float(radius),error[-1]/float(radius)],
                   c=color,s=31,edgecolors='white',linewidths=.6,zorder=5)
        rows.append({'N':N,'supplied_p':p,'supplied_q':q,'b':b,'h':h,'E':E,
                     'n':n,'radius':exact(radius),
                     'full_irrational_endpoint_comparison_passed':True})
    bx.text(.05,.91,r'$\widetilde q-q=\dfrac{qe}{2bp-e},\quad e=M-E$',
            transform=bx.transAxes,fontsize=13.3,bbox=BOX)
    bx.text(.05,.81,r'$r_n=\max\{2,n/5\}$',transform=bx.transAxes,
            fontsize=12,color=COL['slate'],bbox=BOX)
    bx.legend(loc='lower right',fontsize=9.6,frameon=True,facecolor='white',
              edgecolor='none',framealpha=.96)
    bx.set(xlim=(-1.05,1.05),ylim=(-1.08,1.12),
           xticks=(-1,-.5,0,.5,1),yticks=(-1,-.5,0,.5,1),
           xlabel=r'Supplied error $e/\sqrt{N}$',
           ylabel=r'Induced factor error $(\widetilde q-q)/r_n$')
    footer(fig,
           'At 2048 bits, a separate proved refinement gives an open radius-355 interval: at most 710 integers or 355 odds.',
           'By Dom the Developer - December 7, 2026. Fixed supplied factors; no selected-area evaluator or runtime is plotted.')
    save(fig,'area_certificate','Full square-root area tolerance and supplied-fixture error transfer')
    return rows


def perimeter_lattice():
    fig,(ax,bx)=canvas(
        'CERTIFIED PERIMETER ROUNDING, INCLUDING THE TIE',
        r'$0<R-h\leq1/6$, with $h\equiv N-2\ (\mathrm{mod}\ 4)$: center by $1/12$ and round upper ties downward.',
    )
    ax.set_title('A. The complete centered-error envelope',loc='left',pad=13)
    end=F(23,12)
    xx=np.linspace(0,2.15,300)
    ax.fill_between(xx,-xx-1/12,xx+1/12,color=COL['blue'],alpha=.12)
    inside=np.linspace(0,float(end),250)
    ax.fill_between(inside,-inside-1/12,inside+1/12,color=COL['green'],alpha=.12)
    ax.plot(xx,xx+1/12,color=COL['blue'],lw=2)
    ax.plot(xx,-xx-1/12,color=COL['blue'],lw=1.5,ls=(0,(4,3)))
    for bound in (-2,2):
        ax.axhline(bound,color=COL['orange'],lw=1.15,ls=(0,(4,3)))
    ax.axvline(float(end),color=COL['orange'],lw=1.25,ls=(0,(4,3)))
    ax.scatter([float(end)],[2],s=70,color=COL['orange'],zorder=5)
    ax.scatter([float(end)],[-2],s=70,facecolors='white',
               edgecolors=COL['orange'],linewidths=1.7,zorder=5)
    ax.text(.08,.88,r'$z=\widehat R-1/12$',transform=ax.transAxes,
            fontsize=14,color=COL['blue'],bbox=BOX)
    ax.text(.08,.76,r'$-\varepsilon-1/12<z-h\leq\varepsilon+1/12$',
            transform=ax.transAxes,fontsize=11.5,bbox=BOX)
    ax.text(.08,.61,r'At $\varepsilon=23/12$:',transform=ax.transAxes,
            fontsize=11.8,color=COL['green'],bbox=BOX)
    ax.text(.08,.5,r'$-2<z-h\leq2$',transform=ax.transAxes,
            fontsize=14,color=COL['green'],bbox=BOX)
    ax.set(xlim=(-.06,2.18),ylim=(-2.4,2.4),
           xticks=(0,.5,1,1.5,float(end)),xticklabels=('0','0.5','1','1.5','23/12'),
           yticks=(-2,-1,0,1,2),xlabel=r'Allowed perimeter error $\varepsilon$',
           ylabel=r'Centered height error $z-h$')

    bx.set_title('B. The upper endpoint is included',loc='left',pad=13)
    bx.grid(False)
    for x in (51,55,59):
        bx.axvline(x,color=COL['grid'],lw=.8)
    bx.axvspan(53,57,ymin=.19,ymax=.82,color=COL['green'],alpha=.10)
    bx.plot([50,60],[0,0],color=COL['slate'],lw=1.1)
    bx.scatter([51,55,59],[0,0,0],c=[COL['slate'],COL['green'],COL['slate']],
               s=[55,100,55],zorder=5)
    for x in (51,55,59):
        bx.text(x,-.18,str(x),ha='center',fontsize=13,
                color=COL['green'] if x==55 else COL['slate'])
    bx.plot([53,57],[.7,.7],color=COL['green'],lw=3)
    bx.scatter([53],[.7],s=80,facecolors='white',edgecolors=COL['green'],
               linewidths=1.8,zorder=5)
    bx.scatter([57],[.7],s=80,color=COL['green'],zorder=5)
    bx.text(55,.93,r'$53<z\leq57\quad\mapsto\quad h=55$',
            ha='center',fontsize=13.2,color=COL['green'],bbox=BOX)
    bx.annotate('Upper tie:\nchoose 55',xy=(57,.7),xytext=(58.3,1.35),
                ha='center',fontsize=11.5,color=COL['orange'],
                arrowprops={'arrowstyle':'->','color':COL['orange'],'lw':1.2})
    bx.text(55,-.62,r'Supplied $N=77=11\cdot7$, $h=55$, $b=3$',
            ha='center',fontsize=10.8,color=COL['slate'])
    bx.text(55,-.91,r'$R=331/6,\quad\widehat R=685/12,\quad z=57$',
            ha='center',fontsize=11.3,color=COL['blue'])
    bx.text(55,-1.19,r'$\widehat R-R=23/12$ exactly',ha='center',
            fontsize=11.7,color=COL['orange'])
    bx.set(xlim=(50,60),ylim=(-1.45,1.65),xticks=(51,53,55,57,59),yticks=[],
           xlabel=r'Centered estimate $z$')
    bx.spines['left'].set_visible(False)
    h,b,N=55,3,77
    R=F(h)+F(b,2*math.isqrt(N)+2)
    estimate=R+end
    centered=estimate-F(1,12)
    assert R==F(331,6) and estimate==F(685,12) and centered==57
    footer(fig,
           'The endpoint theorem concerns the stated rounding rule. It does not prove optimality among all N-aware algorithms.',
           'By Dom the Developer - December 7, 2026. The selected perimeter is supplied; its N-only evaluation cost remains unresolved.')
    save(fig,'perimeter_lattice','Perimeter error envelope and exact lower-on-tie height rounding')
    return {'N':N,'supplied_p':11,'supplied_q':7,'b':b,'h':h,
            'R':exact(R),'maximum_error':exact(end),'estimate':exact(estimate),
            'centered_estimate':exact(centered),'height_cell':'(53,57]',
            'tie_rule':'At the upper midpoint, choose the lower lattice height 55.'}


def main():
    if len(sys.argv)!=1:
        raise SystemExit('This fixed-fixture figure source accepts no arguments.')
    OUT.mkdir(exist_ok=True)
    area_rows=area_certificate()
    perimeter=perimeter_lattice()
    log2_bound=F(1123,1620)
    radius2048=1024*log2_bound/(2-F(42,2**20))
    assert radius2048<355
    data={'title':'Certified Recovery and the GNFS Comparison',
          'byline':'Dom the Developer','manuscript_date':'December 7, 2026',
          'area_supplied_fixtures':area_rows,'perimeter_supplied_fixture':perimeter,
          'symbolic_2048_bound':{'log2_upper':exact(log2_bound),
             'large_q_radius_upper':exact(radius2048),
             'radius_is_strictly_below':355,'open_interval_max_integers':710,
             'open_interval_max_odd_integers':355,
             'scope':'Exact rational comparison from the written proof; no 2048-bit prime or key is generated or tested.'},
          'figure_scope':'Known factors and exact formulas. Floating-point coordinates are used only for drawing. No unknown-input search, selected-measurement evaluator, or runtime benchmark.'}
    (ROOT/'illustration_data.json').write_text(json.dumps(data,indent=2)+'\n')
    print('Created two figure pairs and exact illustration data.')


if __name__=='__main__':
    main()
