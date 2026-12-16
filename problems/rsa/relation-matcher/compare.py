import csv,sys,math
from pathlib import Path
src=Path(__file__).parent/'results'
dst=Path(sys.argv[1])
def read(p):
    with p.open() as f:return list(csv.DictReader(f))
for file in ['workload','forecasts','cache','fixed','weighted','policy','patterns']:
    a,b=(read(p/(file+'.csv')) for p in [src,dst])
    if file=='weighted' and not any(r['method']=='trees' for r in b):
        a=[r for r in a if r['method']!='trees']
    if file=='policy':
        fields=['method','hits','requests','misses','admissions','peak']
        assert {tuple(r[k] for k in fields) for r in a}=={tuple(r[k] for k in fields) for r in b}
        continue
    for x,y in zip(a,b,strict=True):
        for k in x:
            if x[k]!=y[k]:
                assert math.isclose(float(x[k]),float(y[k]),rel_tol=1e-6,abs_tol=1e-7),(file,k,x[k],y[k])
print('Prediction, clock, and cache counts match archived data.')
