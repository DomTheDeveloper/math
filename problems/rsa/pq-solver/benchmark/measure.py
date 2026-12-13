"""Measure only the seven fixed products. See PROTOCOL.md and the study README."""
import argparse, csv, hashlib, json, os, re, subprocess, sys, tempfile, time
from pathlib import Path

HERE=Path(__file__).resolve().parent
DIGEST='d6bd39194d69c86777c78e8be8fa9536d24cb1bb75a89ebe4694706a415b7e8e'
PHASES=('Polynomial Selection (size optimized)','Polynomial Selection (root optimized)',
        'Lattice Sieving','Filtering - Merging','Linear Algebra','Square Root')

def read_inputs():
    raw=(HERE/'inputs.csv').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=DIGEST:
        raise ValueError('Fixture digest mismatch')
    return list(csv.DictReader(raw.decode('ascii').splitlines()))

def sequence():
    methods=['archive','msiqs','cado']
    for i,r in enumerate(read_inputs()):
        j=i%3
        order=(methods[j:]+methods[:j]) if i<6 else ['msiqs','cado']
        for engine in order:
            yield r['case'],int(r['N']),engine

def extract_cado(log):
    selected=[]
    for line in log.splitlines():
        if line.startswith('Info:root: Using default parameter file '):
            selected.append(line.split('/')[-1])
        elif (line.startswith(tuple('Info:'+s+':' for s in PHASES))
              and (': Total cpu/real time for ' in line or ': Total time: ' in line)):
            selected.append(line)
        elif 'Total cpu/elapsed time for entire Complete Factorization' in line:
            selected.append(line)
    return list(dict.fromkeys(selected))

def run(args):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cpus=sorted(os.sched_getaffinity(0))[:6]
    if len(cpus)!=6: raise RuntimeError('Six CPUs required')
    os.sched_setaffinity(0,cpus)
    args.out.mkdir(exist_ok=True,parents=True)
    for case,n,engine in sequence():
        dest=args.out/f'{case}-{engine}.json'
        if dest.exists():
            raise FileExistsError(dest)
        print(case,engine,'start',time.strftime('%T'),flush=True)
        with tempfile.TemporaryDirectory() as wd:
            if engine=='archive':
                cmd=[sys.executable,str((args.archive/'pq.py').resolve()),str(n),'--threads','6']
            elif engine=='msiqs':
                cmd=[str(args.msiqs.resolve()),'-t','6','-v',str(n)]
            else:
                cmd=[str(args.cado.resolve()),'--fact','--nfs','--slaves','3','--client-threads','2',
                     '--server-threads','6','--no-colors','--workdir',wd,str(n),'server.address=localhost']
            with (args.out/f'{case}-{engine}.log').open('w+') as log:
                start=time.perf_counter_ns()
                res=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=log,text=True,cwd=wd)
                elapsed=time.perf_counter_ns()-start
                log.seek(0)
                diagnostic=log.read()
            record=dict(case=case,engine=engine,elapsed_ns=elapsed,exit_status=res.returncode)
            if res.returncode:
                record['result']='error'
            elif engine=='archive':
                raw=json.loads(res.stdout)
                record['result']=raw['result']
                if raw['result']!='open':
                    record.update(p=raw['p'],q=raw['q'])
            else:
                if engine=='msiqs':
                    parts=res.stdout.strip().split(':')[-1].split()
                    record['evidence']=[s for s in diagnostic.splitlines() if s.startswith(
                        ('# siqs wall time','# siqs used ','# siqs collection with '))]
                else:
                    parts=res.stdout.strip().splitlines()[-1].split()
                    record['evidence']=extract_cado(diagnostic+'\n'+res.stdout)
                values=sorted(int(x) for x in parts if x.isdecimal())
                record['result']='open'
                if len(values)==2:
                    record.update(p=str(values[0]),q=str(values[1]),result='split')
            if 'p' in record:
                p,q=map(int,(record['p'],record['q']))
                assert 1<p<q and p*q==n and (p+q)**2-4*n==(p-q)**2
            dest.write_text(json.dumps(record,indent=2)+'\n')
            print(case,engine,record['result'],round(elapsed/1e9,5),flush=True)
            if res.returncode: raise RuntimeError('See local diagnostic log')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('archive','msiqs','cado','out'): p.add_argument('--'+k,type=Path,required=True)
    run(p.parse_args())
