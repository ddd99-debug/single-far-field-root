"""Read-only inspection of existing integration outputs, not a re-execution.
No integration module is imported. Writes stay in this author directory.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
from datetime import datetime,timezone
OUT=Path(__file__).resolve().parent
STAGE=OUT.parents[1]
CERT=STAGE/'lead/certificate002'
bindings=[]
def read(path):
    raw=path.read_bytes()
    bindings.append({'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'read_range':'FULL'})
    return raw
def jsonread(path): return json.loads(read(path))
def interval(x):
    a,b=map(Q,x)
    assert a<=b
    return a,b
def dec(x,places=20):
    scale=10**places
    a=(x*scale).__floor__(); b=(x*scale).__ceil__()
    def fmt(v):
        sign='-' if v<0 else '';v=abs(v)
        return sign+str(v//scale)+'.'+str(v%scale).zfill(places)
    return [fmt(a),fmt(b)]
for rel in ('scripts/integrate_certificate_001.py','scripts/integrate_certificate_002.py','lead/M002_RADIAL_SERIES_PROOF.md','lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md','lead/certificate001/ERROR.txt','lead/certificate001.stdout.txt','lead/certificate001.stderr.txt','lead/certificate002.stdout.txt','lead/certificate002.stderr.txt','authors/B/001_EARLY_BOUND.md','authors/B/004_INTERFACE_AND_ERROR_LEDGER.md'):
    read(STAGE/rel)
summary=jsonread(CERT/'RESULT.json')
theta=interval(summary['Theta_total'])
theta_dec=interval(summary['Theta_decimal'])
assert theta_dec[0]<=theta[0]<=theta[1]<=theta_dec[1]
assert theta[0]>0
assert summary['bits']==768 and summary['spheroidal_modes']==18
assert summary['ordinary_output_N']==20 and summary['both_interfaces']==[19,20]
assert all(len(summary['coefficients'][j])==23 for j in ('1','2'))
for j in ('1','2'):
    for c in summary['coefficients'][j]:
        interval(c['real']);interval(c['imag'])
modes=[]
for n in range(18):
    r=jsonread(CERT/('RADIAL_MODE_%02d.json'%n))
    source=OUT/('MODE_%02d.json'%n)
    b=read(source)
    match=hashlib.sha256(b).hexdigest()==r['source_sha256']
    assert r['n']==n and match
    a=json.loads(b)
    source_eig=interval(a['full_eigenvalue_interval'])
    used_eig=interval(r['lambda'])
    assert used_eig[0]<=source_eig[0]<=source_eig[1]<=used_eig[1]
    for j in ('1','2'):
        assert interval(r['fields'][j]['radial_denominator_squared'])[0]>0
        assert Q(r['fields'][j]['radial_tail'])>=0
        interval(r['fields'][j]['g']['real']);interval(r['fields'][j]['g']['imag'])
    modes.append({'n':n,'source_sha256_matches':match,'used_eigenvalue_interval_contains_A_interval':True,'both_recorded_radial_denominator_square_lower_bounds_positive':True})
packet={'role':'AUTHOR_A_FOLLOWTHROUGH_NOT_NONAUTHOR_REVIEW','utc':datetime.now(timezone.utc).isoformat(),
 'operation':'Parse and inspect existing exact outputs only; integration not rerun; no integration module imported',
 'Theta_decimal':summary['Theta_decimal'],'K4_decimal':summary['K4_decimal'],
 'tail_tail_error_decimal':dec(Q(summary['tail_tail_error'])),
 'ordinary_tail_decimal':{j:dec(Q(x)) for j,x in summary['ordinary_output_tail_norms'].items()},
 'high_spheroidal_tail_decimal':{j:dec(Q(x)) for j,x in summary['high_spheroidal_tail_norms'].items()},
 'modes':modes,'bindings':bindings,'owned_pending_requests':[]}
(OUT/'INTEGRATION_INSPECTION_003.json').write_text(json.dumps(packet,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:packet[k] for k in ('Theta_decimal','K4_decimal','tail_tail_error_decimal','ordinary_tail_decimal','high_spheroidal_tail_decimal')}))
print('All18 recorded source hashes match; all36 recorded denominator-square lower bounds are positive; both output interfaces and all23 coefficients per field are present.')
