"""Predict first use of a *pending* graph edge. This is an archive analysis.
A low score is never used to erase the historical forest. Python 3.10+, numpy."""
from pathlib import Path
import csv,sys
import numpy as np
H=100_000
CUT=800_000
END=1_390_000
ROOT=Path(__file__).resolve().parent
def load(work):
    x=np.memmap(work/'events.bin',mode='r',dtype='<u4').reshape(-1,8)
    y=np.memmap(work/'roles.bin',mode='r',dtype='<u4').reshape(-1,3)
    assert x.shape[0]==y.shape[0]==1494108
    return x,y
def features(x):
    # Label 1 is the special vertex. All other endpoint features are based
    # entirely on information available immediately before insertion.
    a,b,da,db,sa,sb,ha,hb=x.T
    def code(l,d,s,h):
        magnitude=np.maximum(np.frexp(l.astype(np.float64))[1]-21,0).clip(0,8)
        degree=np.minimum(d,2).astype(int)
        size=np.where(h,3,np.where(s==1,0,np.where(s<5,1,2)))
        return np.where(l==1,0,1+magnitude.astype(int)+9*(degree+3*size))
    left=code(a,da,sa,ha)
    right=code(b,db,sb,hb)
    return np.minimum(left,right)*110+np.maximum(left,right)
def pctile_scores(p):
    # Ranking is for a fixed test budget, not an online quantile cutoff.
    return np.argsort(-p,kind='stable')
def main(work,out):
    x,y=load(work)
    ids=np.arange(len(y),dtype=np.int64)
    pending=y[:,0]==0
    train=pending&(ids<CUT-H)
    test=pending&(ids>=CUT)&(ids<END)
    assert END+H<len(y)
    pos=(y[:,1].astype(np.int64)-ids<=H)
    idtrain=np.flatnonzero(train);idtest=np.flatnonzero(test)
    keys=features(x)
    count=np.bincount(keys[train],minlength=12100)
    good=np.bincount(keys[train&pos],minlength=12100)
    lam=24.
    score=(good+lam*good.sum()/count.sum())/(count+lam)
    assert not np.any(idtrain+H>=CUT)
    with (out/'patterns.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['endpoint_pair_code','observations','first_use_within_100k','smoothed_frequency'])
        for j in np.flatnonzero(count):w.writerow([j,count[j],good[j],format(score[j],'.10g')])
    pickup=pos[test]
    a,b,da,db,sa,sb,ha,hb=x[test].T
    predictions={'frequency':score[keys[test]],
                 'smaller_product':-np.log(a.astype(float))-np.log(b.astype(float)),
                 'recent_degree':np.minimum(da,db).astype(float)*100+np.minimum(99,np.maximum(da,db)),
                 'shuffle':np.random.default_rng(332).random(len(a))}
    print('pending training rows',len(idtrain),'training positives',int(good.sum()),'patterns',np.count_nonzero(count))
    print('pending test rows',len(a),'true positives',pickup.sum(),'rate',pickup.mean())
    rr=[]
    for method,p in predictions.items():
        # Use a fixed random secondary key with equal values to avoid scoring
        # earlier edges first just because they come first in the file.
        rank=np.lexsort((np.random.default_rng(610).random(len(p)),-p))
        top=pickup[rank].cumsum()
        for part in (1,5,10,20,30,50,80,90,95,99,100):
            budget=len(a)*part//100;captured=int(top[budget-1])
            rr.append(dict(method=method,percent=part,pending=len(a),all_hits=int(pickup.sum()),
                        admitted=budget,hits=captured,misses=int(pickup.sum()-captured),
                        precision=captured/budget,recall=captured/pickup.sum(),lift=(captured/budget)/pickup.mean()))
            if part in (10,20,50):print(method,part,captured,round(captured/pickup.sum(),4),round(captured/budget,4))
    with (out/'cache.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rr[0].keys());w.writeheader();w.writerows(rr)
    # Also test a fixed threshold chosen from training data only. This
    # simulation does not rank the evaluation segment in advance.
    kf=score[keys[train]]
    rt=[]
    for frac in (.05,.10,.20,.50):
        tau=float(np.quantile(kf,1-frac,method='higher'))
        select=score[keys[test]]>=tau
        got=int(np.sum(select&pickup))
        rt.append(dict(train_quantile_budget=frac,threshold=tau,train_admitted=int((kf>=tau).sum()),train=len(kf),
                admitted=int(select.sum()),test=len(select),test_fraction=select.mean(),hits=got,
                total_hits=int(pickup.sum()),recall=got/pickup.sum(),precision=got/select.sum(),lift=(got/select.sum())/pickup.mean()))
        print('fixed',frac,int(select.sum()),round(select.mean(),5),got,round(got/pickup.sum(),4))
    with (out/'fixed.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rt[0].keys());w.writeheader();w.writerows(rt)
if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
