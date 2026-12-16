"""Check aggregate data and the abstract routing theorem. Python 3.10+, standard library.
The program analyzes recorded times and binary messages. It runs no factoring algorithm.
"""
import csv, collections, itertools, math, statistics as st, pathlib, json
root = pathlib.Path(__file__).resolve().parent
def rows(name):
    with (root/'data'/name).open(newline='') as f:
        return list(csv.DictReader(f))
def divup(a,b):
    return (a+b-1)//b
def messages(d,b):
    """Label 2**d choices using b bits and a balanced syndrome construction."""
    if b<=d:
        return [x%(1<<b) for x in range(1<<d)]
    r=b-d
    if b+1 >= 1<<r:
        cols=[i%(1<<r) for i in range(1,b+1)]
    else:
        cols=[1<<i for i in range(r)]
        cols+= [x for x in range(1,1<<r) if x.bit_count()!=1][:b-r]
    assert len(cols)==b
    synd=[0]*(1<<b)
    for x in range(1,1<<b):
        bit=x&-x
        synd[x]=synd[x^bit]^cols[bit.bit_length()-1]
    words=[x for x,s in enumerate(synd) if s==0]
    assert len(words)==1<<d
    return words
def check_advice():
    cases=words=tests=0
    for d in range(11):
        for b in range(15):
            labels=messages(d,b)
            outcomes=collections.Counter(labels)
            for i in range(b):
                outcomes.update(x^(1<<i) for x in labels)
            assert sum(outcomes.values())==(1<<d)*(b+1)
            for e,L in enumerate((max(collections.Counter(labels).values()),max(outcomes.values()))):
                assert L==divup((1<<d)*(1+e*b),1<<b)
                for workers in [1,2,3,4,7,16]:
                    assert divup(L,workers)==divup((1<<d)*(1+e*b),workers<<b)
                    tests+=1
            cases+=1
            words+=sum(outcomes.values())
    return dict(configurations=cases,clean_and_single_flip_deliveries=words,worker_tests=tests)
def timing():
    observations=rows('Transition_Timings.csv')
    R=collections.defaultdict(dict)
    for w in observations:
        assert int(w['repeats'])==24 and int(w['cases'])==82
        R[w['round']][w['decoder']]=int(w['batch_nanoseconds'])/(1000*82*24)
    assert len(R)==42 and all(len(x)==6 for x in R.values())
    widths=rows('Witness_Widths.csv')
    assert len(widths)==82
    for v in rows('Transition_Summary.csv'):
        k=v['decoder']
        assert [round(a,3) for a in st.quantiles([r[k] for r in R.values()],n=4,method='inclusive')]==[float(v[x]) for x in ['quartile1_us','median_us','quartile3_us']]
        bits=[int(r[k+'_bits']) for r in widths]
        assert [min(bits),st.median(bits),max(bits)]==[float(v[x]) for x in ['min_bits','median_bits','max_bits']]
    wins=collections.Counter(min((k for k in r if k!='one_factor'),key=r.get) for r in R.values())
    diff=[r['upper_index']-r['half_sum'] for r in R.values()]
    return dict(nonfactor_wins=dict(wins),mean_difference_us=round(st.mean(diff),6),paired_median_us=round(st.median(diff),6),positive_differences=sum(x>0 for x in diff))
def policies():
    panel=rows('matched.csv')
    assert len(panel)==6
    out={}
    for methods in [('archive_s','cado_s'),('archive_s','cado_s','msiqs_s')]:
        v={}
        for g in ('fixed','digits','bits','case'):
            groups=collections.defaultdict(list)
            for w in panel: groups[w.get(g)].append(w)
            v[g]=sum(min(sum(int(round(float(w[m])*10**9)) for w in group) for m in methods) for group in groups.values())/1e9
        out['+'.join(methods)]=v
    return out
def stages():
    s=rows('siqs.csv')
    assert len(s)==9
    r=s[-1]
    total,coll,tail=map(float,[r['wall_s'],r['collection_s'],r['matrix_solve_s']])
    return dict(collection_pct=100*coll/total,double_collection_s=total-coll/2,zero_tail_s=total-tail,
                tenfold_target_minimum_collection_speedup=coll/(total/10-(total-coll)))
if __name__=='__main__':
    results={'routing':check_advice(),'supplied':timing(),'panel_seconds':policies(),'siqs320':stages()}
    print(json.dumps(results,indent=2,sort_keys=True))
