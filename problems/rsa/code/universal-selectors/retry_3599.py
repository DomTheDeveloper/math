"""Reproduce the single bounded retry reported in the companion note."""
from pathlib import Path
import json
from certified_toy_integrals import locate, ROOT

if __name__=='__main__':
    result=locate(3599,eval_limit=250000)
    payload={
        'scope':'One bounded retry of the first unresolved growth case; initial failed receipt preserved.',
        'per_query_eval_limit':250000,
        'result':result,
    }
    (ROOT/'certified-toy-retry.json').write_text(json.dumps(payload,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='queries'},indent=2))
