from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import datetime
import hashlib
import json
import subprocess
import sys

base = Path(__file__).resolve().parent
root = base / 'root'
code = root / 'results/relay001/continuation_016_quadratic_continue/certify_blocks.py'
logdir = root / 'logs/relay001/continuation_016_quadratic_continue'
sha = hashlib.sha256(code.read_bytes()).hexdigest()
assert sha == 'a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae'
assert len(code.read_bytes()) == 8671

def run(mode):
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    proc = subprocess.run([sys.executable, str(code), mode], cwd=root, capture_output=True)
    (logdir / ('block_' + mode + '_stdout.txt')).write_bytes(proc.stdout)
    (logdir / ('block_' + mode + '_stderr.txt')).write_bytes(proc.stderr)
    receipt = {'block': mode, 'argv': [sys.executable, str(code), mode], 'cwd': str(root),
               'started_utc': start, 'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'returncode': proc.returncode, 'stdout_bytes': len(proc.stdout), 'stderr_bytes': len(proc.stderr),
               'source_sha256_before': sha,
               'source_sha256_after': hashlib.sha256(code.read_bytes()).hexdigest()}
    (base / ('execution_receipt_' + mode + '.json')).write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    return receipt

with ThreadPoolExecutor(max_workers=4) as pool:
    runs = list(pool.map(run, ['02', '13', '24', '35']))
assert all(r['returncode'] == 0 for r in runs), runs

def diff(a, b, path='$'):
    if type(a) is not type(b):
        return [{'path': path, 'submitted': a, 'reproduced': b, 'difference': 'type'}]
    if isinstance(a, dict):
        out = []
        for k in sorted(set(a)|set(b)):
            if k not in a or k not in b:
                out.append({'path': path+'.'+k, 'difference': 'missing key'})
            else:
                out.extend(diff(a[k], b[k], path+'.'+k))
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [{'path': path, 'difference': 'list length', 'submitted': len(a), 'reproduced': len(b)}]
        return [d for i, (x, y) in enumerate(zip(a,b)) for d in diff(x,y,path+'['+str(i)+']')]
    return [] if a == b else [{'path': path, 'submitted': a, 'reproduced': b, 'difference': 'value'}]

def leaves(v):
    if isinstance(v, dict): return sum(leaves(x) for x in v.values())
    if isinstance(v, list): return sum(leaves(x) for x in v)
    return 1

comparisons = []
for index, mode in enumerate(['02','13','24','35'], 1):
    source = base / 'submitted' / ('%02d_block_%s_certificate.json' % (index, mode))
    dest = logdir / ('block_' + mode + '_certificate.json')
    original, fresh = json.loads(source.read_bytes()), json.loads(dest.read_bytes())
    differences = diff(original, fresh)
    metadata = [d for d in differences if d['path'] == '$.python']
    exact = [d for d in differences if d['path'] != '$.python']
    scale = int(fresh['arithmetic_scale'])
    bound = Fraction(int(fresh['computed_inverse_bound_numerator']), scale)
    sharp = Fraction(fresh['sharper_inverse_bound_rational'])
    tail = Fraction(*map(int, fresh['tail_exact_rational']))
    assert bound < sharp and tail < Fraction(1, 10**100)
    assert original['source_sha256'] == sha == fresh['source_sha256']
    comparisons.append({'block': mode, 'leaf_values_compared': leaves(original),
                        'all_parsed_values_identical': not differences,
                        'all_nonmetadata_values_identical': not exact,
                        'exact_differences': exact, 'metadata_differences': metadata,
                        'submitted_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                        'reproduced_sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
                        'submitted_bytes': len(source.read_bytes()), 'reproduced_bytes': len(dest.read_bytes()),
                        'submitted_python': original['python'], 'reproduced_python': fresh['python'],
                        'bound_exact_fraction': str(bound), 'sharp_bound_exact_fraction': str(sharp),
                        'sharp_strict_comparison': bound < sharp,
                        'tail_exact_rational_strict_comparison': tail < Fraction(1, 10**100),
                        'newline_metadata': {'source_lf': code.read_bytes().count(b'\n'),
                                             'source_crlf': code.read_bytes().count(b'\r\n'),
                                             'submitted_crlf': source.read_bytes().count(b'\r\n'),
                                             'reproduced_crlf': dest.read_bytes().count(b'\r\n')}})
result = {'scope': 'Four exact finite block certificate reproduction and exhaustive parsed-value comparison',
          'global_mathematical_verdict': None, 'runs': runs, 'comparisons': comparisons}
(base / 'comparison_receipt.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
print(json.dumps(comparisons, indent=2))
assert all(c['all_nonmetadata_values_identical'] for c in comparisons)
