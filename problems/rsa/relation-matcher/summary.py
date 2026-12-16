import csv,statistics as st,sys
from pathlib import Path
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'results'
for task in ('timing','replay','policy'):
    with (root/(task+'.csv')).open() as f:rows=list(csv.DictReader(f))
    for name in sorted(set(r['method'] for r in rows)):
        v=[float(r['wall_ms']) for r in rows if r['method']==name]
        q=st.quantiles(v,n=4,method='inclusive')
        print(task,name,'wall ms, n =',len(v),'quartiles',*[round(x,4) for x in q])
