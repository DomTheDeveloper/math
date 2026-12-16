"""A component-weight ranking. Fit the scale to the first time block only.
Optional gradient boosting comparator. The raw stage is never resampled."""
import csv,sys
from pathlib import Path
import numpy as np
from cache import load,CUT,END,H
def score(mass,k):
    return np.prod(-np.expm1(-k*mass),axis=1)
def top(p,y,frac=.1):
    b=int(len(p)*frac)
    return int(y[np.argpartition(p,-b)[-b:]].sum())
def main(work,out):
    x,y=load(work)
    w=np.memmap(work/'mass.bin',mode='r',dtype='<f8').reshape(-1,2)
    idx=np.arange(len(x))
    train=np.flatnonzero((y[:,0]==0)&(idx<CUT-H))
    test=np.flatnonzero((y[:,0]==0)&(idx>=CUT)&(idx<END))
    pos=y[:,1].astype(np.int64)-idx<=H
    target=pos[train];actual=pos[test]
    m=w[train];v=w[test]
    fits=[(float(2.**j),top(score(m,2.**j),target)) for j in range(-10,7)]
    k=max(fits,key=lambda e:e[1])[0]
    print('training hits in top tenth for each scale',fits,'selected',k)
    a=score(m,k);b=score(v,k)
    methods={'mass':(a,b)}
    if '--trees' in sys.argv:
        from sklearn.ensemble import HistGradientBoostingClassifier
        def features(ids):
            d=x[ids]
            return np.column_stack([np.log1p(np.sort(mat,axis=1)) for mat in (d[:,:2],d[:,2:4],d[:,4:6],w[ids])])
        model=HistGradientBoostingClassifier(max_iter=40,max_leaf_nodes=12,learning_rate=.12,min_samples_leaf=500,early_stopping=False,random_state=332)
        X=features(train);model.fit(X,target)
        methods['trees']=(model.predict_proba(X)[:,1],model.predict_proba(features(test))[:,1])
    rows=[]
    for method,(u,p) in methods.items():
        for frac in [.01,.05,.10,.20,.30,.50,.80,.90,.95,.99,1.0]:
            for mode in ['fixed','ranking']:
                if mode=='fixed':
                    tau=float(np.quantile(u,1-frac,method='higher'))
                    mask=p>=tau
                else:
                    tau=None
                    mask=np.zeros(len(test),dtype=bool)
                    mask[np.lexsort((np.random.default_rng(610).random(len(p)),-p))[:int(frac*len(p))]]=True
                n=int(mask.sum());captured=int(actual[mask].sum())
                rows.append(dict(method=method,mode=mode,parameter_k=k if method=='mass' else None,
                    nominal_pct=round(100*frac),threshold=tau,
                    admitted=n,total=len(test),observed_fraction=n/len(test),captured=captured,
                    actual=int(actual.sum()),misses=int(actual.sum()-captured),
                    precision=captured/n,recall=captured/actual.sum(),lift=(captured/n)/actual.mean()))
                if frac in (.05,.1,.2,.5):print(method,mode,frac,n,round(n/len(test),3),captured,round(captured/actual.sum(),4))
    with (out/'weighted.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
