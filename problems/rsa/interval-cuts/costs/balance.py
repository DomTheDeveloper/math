"""Model, not an N-only solver. Comparison and interval prices must be supplied or estimated."""
from pathlib import Path
from statistics import median
from math import log2, isqrt, ceil
from collections import defaultdict
import csv,json,sys
P=Path(__file__).parent
def read(name):
    with (P/name).open(newline='') as f:return list(csv.DictReader(f))
def write(name,rows):
    with (P/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def remaining(C,k):
    return ((C-1)>>k)+1
def best(C,b,a):
    return min((k*b+a*remaining(C,k),k,remaining(C,k)) for k in range((C-1).bit_length()+1))
def thresholds():
    C=int(read('../results/Cover.csv')[0]['cells'])
    a=[]
    for k in range(490,511):
        r=remaining(C,k)
        a.append(dict(k=k,cells=r,ratio_min=r//2,ratio_max=remaining(C,k-1)//2,
                      budget_per_answer_max_s=3600/k))
    assert (a[10]['ratio_min'],a[10]['ratio_max'])==(452,905)
    write('Thresholds.csv',a)
    for u in (.1,1,10,100,500,1000):
        cost,k,r=best(C,u,1)
        print('ratio',u,'k',k,'cells',r)
def tails():
    z=defaultdict(list)
    for r in read('../results/Cuts.csv'):
        if r['mode']=='factor_index':z[int(r['id'])].append(int(r['ns']))
    a=[]
    for i,r in enumerate(read('../results/Hybrid.csv'),1):
        k=int(r['cuts']);v=z[i];suffix=sum(v[k:]);local=int(r['local_ns'])
        assert suffix<local
        a.append(dict(id=i,bits=int(r['bits']),cuts=k,saved_cut_ns=suffix,local_ns=local,first_ns=v[0],all_later_ns=sum(v[1:]),first_share=v[0]/sum(v)))
    write('Tail_costs.csv',a)
    for w in [28,36,44,52,60,64]:
        print(w,*(median(x[k] for x in a if x['bits']==w) for k in ('saved_cut_ns','local_ns','first_ns','all_later_ns','first_share')))
def panel_report():
    from panel import SmallTable
    tables=[]
    for t in [2,4,6,8,10,12]:
        M=SmallTable(t);q=(M.total-1).bit_length()
        x=read(f'Local_{t:02d}.csv')
        assert len(x)==(82 if t<=8 else 16)
        assert all(int(r['max_questions'])==q for r in x)
        for group in ['last16','all82'] if len(x)>16 else ['last16']:
            trials=x[-16:] if group=='last16' else x
            a=median(int(r['local_ns']) for r in trials)/1e9
            print('panel',t,group,q,a,'s; budget',round((3600-a)/q,6),'s/question')
            tables.append(dict(group=group,dimension=t+1,cells=M.total,questions=q,median_s=a,
                 min_s=min(int(r['local_ns']) for r in trials)/1e9,max_s=max(int(r['local_ns']) for r in trials)/1e9,
                 seconds_per_answer_if_one_cell=(3600-a)/q))
    write('Conditional_times.csv',tables)
    rows=[]
    for price in [1e-5,1e-4,.001,.01,.1,1,5,6,6.4,6.5,7.2]:
        cost,k,rem,dim=min((*best(x['cells'],price,x['median_s']),x['dimension']) for x in tables if x['group']=='last16')
        print('b=',price,'s, model k=',k,'dim=',dim,'rem=',rem,'cost=',cost)
        rows.append(dict(price_s=price,questions=k,dimension=dim,cells=rem,illustrative_total_s=cost))
    write('Model_examples.csv',rows)
if __name__=='__main__':thresholds();tails();panel_report()
