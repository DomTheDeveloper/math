"""Replay the fixed 12-bit certified experiment without replacing its receipt.

Dom the Developer. This program has no configurable target: it runs N=4087
under the original helper's bounded input and evaluation limits.
"""
from pathlib import Path
from time import perf_counter
import hashlib
import json
import platform

import flint
from certified_toy_integrals import ROOT, locate


if __name__ == '__main__':
    start = perf_counter()
    result = locate(4087, eval_limit=250000)
    elapsed = perf_counter() - start
    source = Path(__file__).with_name('certified_toy_integrals.py')
    record = {
        'byline': 'Dom the Developer',
        'scope': 'Fixed 12-bit replay only; no cryptographic-size recovery.',
        'input_N': 4087,
        'python': platform.python_version(),
        'python_flint': flint.__version__,
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'elapsed_seconds_including_validation': elapsed,
        'result': result,
    }
    if result['complete']:
        q = result['least_factor']
        p = 4087 // q
        record['verified_factors'] = {
            'p': p, 'q': q, 'product': p*q, 'matches_input': p*q == 4087
        }
    destination = ROOT / 'certified-4087-replay.json'
    destination.write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps({
        'complete': result['complete'],
        'N': 4087,
        'elapsed_seconds': elapsed,
        'receipt': destination.name,
        'factors': record.get('verified_factors'),
    }, indent=2))
