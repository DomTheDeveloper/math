"""Differential test on fresh small multigraphs. The oracle uses graph traversal."""
from pathlib import Path
import gzip,random,struct,subprocess,sys,tempfile
rng=random.Random(3321216)
exe=str(Path(sys.argv[1]).resolve())
with tempfile.TemporaryDirectory() as t:
    path=Path(t)/'test.gz'
    for j in range(24):
        labels=rng.sample(range(1,2**31),rng.randint(2,60))
        a,b=labels[:2]
        es=[(a,a),(a,b),(a,b),(b,a),(b,b)]
        es+=[(rng.choice(labels),rng.choice(labels)) for i in range(rng.randint(20,400))]
        graph={x:set() for x in labels}
        hits=[];i=0
        with gzip.open(path,'wb') as f:
            while i<len(es):
                count=min(len(es)-i,rng.randint(1,32))
                for k in range(i,i+count):
                    x,y=es[k];seen={x};stack=[x]
                    while stack:
                        u=stack.pop()
                        for v in graph[u]-seen:seen.add(v);stack.append(v)
                    if y in seen:hits.append(k)
                    graph[x].add(y);graph[y].add(x)
                f.write(struct.pack('<III',i+count,len(hits),count))
                for edge in es[i:i+count]:f.write(struct.pack('<II',*edge))
                i+=count
        subprocess.run([exe,str(path),'bench','1'],check=True,stdout=subprocess.DEVNULL)
        subprocess.run([exe,str(path),'extract',t],check=True,stderr=subprocess.DEVNULL)
        result=[]
        with open(Path(t)/'cycles.bin','rb') as f:
            while h:=f.read(4):
                n=struct.unpack('<I',h)[0]
                e=struct.unpack('<'+'I'*n,f.read(4*n))
                assert len(set(e))==n
                assert max(e)==e[0]
                odd=set()
                for i in e:
                    for x in es[i]:odd.symmetric_difference_update([x])
                assert not odd
                result.append(e[0])
        assert result==hits
print('24 fresh multigraphs passed independent graph traversal and endpoint checks')
