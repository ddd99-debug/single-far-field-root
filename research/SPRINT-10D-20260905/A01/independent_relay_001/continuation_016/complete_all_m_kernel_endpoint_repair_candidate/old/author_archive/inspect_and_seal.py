"""Read-only checks of completed source reports, then private snapshots and seal.

Does not execute either interval source or recompute the matrix certificate.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import hashlib, json, difflib, ast

D = Path(__file__).resolve().parent
assert D.name == 'c016_all_m_kernel_audit_001' and D.parent.name == '.runtime'
B = D.parent.parent
R = B / '.runtime/c016_all_first_variations_001'
C = R / 'complete_certificate_001'
sha = lambda b: hashlib.sha256(b).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
def enc(o): return (json.dumps(o, ensure_ascii=False, indent=2)+'\n').encode('utf-8')
def put(rel, data):
    p=D/rel
    assert p.resolve().is_relative_to(D)
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(data)
    assert p.read_bytes()==data
    return p
def rec(p):
    b=p.read_bytes();b.decode('utf-8',errors='strict')
    return {'path':p.relative_to(D).as_posix(),'bytes':len(b),'sha256':sha(b)}
bindings=[];reads=[]
def snapshot(src,rel,role):
    b=src.read_bytes();b.decode('utf-8',errors='strict')
    p=put(rel,b)
    bindings.append({'original_absolute':str(src),'snapshot':p.relative_to(D).as_posix(),
                     'bytes':len(b),'sha256':sha(b),'byte_exact':True,'role':role})
    reads.append((src,b))

generic=B/'.runtime/generation/data/relay001/continuation_016_explicit_source.refs/M02_COMPLETE_PROOF.md'
assert sha(generic.read_bytes())=='4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232'
snapshot(generic,'sources/M02_COMPLETE_PROOF.md','full_current_normalization_and_required_generic_proofs')
snapshot(R/'SCALAR_KERNEL_AND_QTAIL_INVARIANCE.md','sources/ROOT_SCALAR_KERNEL_AND_QTAIL_INVARIANCE.md','full_root_argument_independently_reconstructed')
cert_names=['exact_all_m_certificate.py','original_interval_source.py','CERTIFICATE.json']+[
    f'HEAD_M{m}.json' for m in range(5)]+['M5_ALL_FINITE_ROWS.json']
for name in cert_names:
    snapshot(C/name,'sources/complete_certificate/'+name,'complete_final_finite_lemma_code_or_report')
history_names=['M4_UNIFORM_DIAGNOSTIC.json','M5_UNIFORM_DIAGNOSTIC_V2.json',
    'M5_UNIFORM_DIAGNOSTIC_V3.json','prepare_uniform_probe_v2.py',
    'repair_uniform_probe_metadata_v3.py','test_uniform_m_v2.py','test_uniform_m_v3.py',
    'test_uniform_m4.py','UNIFORM_PROBE_METADATA_FAILURE.json',
    'UNIFORM_PROBE_METADATA_V3.diff','UNIFORM_PROBE_V2.diff']
for name in history_names:
    snapshot(R/name,'history/'+name,'preserved_actual_failed_or_repaired_probe_not_final_premise')

cert=json.loads((C/'CERTIFICATE.json').read_bytes())
Q=int(cert['arithmetic_scale']);assert Q==10**110
assert cert['driver_sha256']==sha((C/'exact_all_m_certificate.py').read_bytes())
assert cert['arithmetic_source_sha256']==sha((C/'original_interval_source.py').read_bytes())=='91fa5744c9d1d424e0ee4d472bf404b7c7b9ee7a4184765fec15617d393fcc82'
for name in ('exact_all_m_certificate.py','original_interval_source.py'):
    ast.parse((C/name).read_text(encoding='utf-8'),filename=name)
for row in cert['artifacts']:
    b=(C/row['path']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256']

def pair(v):
    lo,hi=map(int,v);assert lo<=hi;return lo,hi
def square_lower(v):
    lo,hi=pair(v)
    return min(lo*lo,lo*hi,hi*lo,hi*hi)//Q
def nonzero_rectangle(z):
    assert square_lower(z[0])+square_lower(z[1])>0
heads=[];pivot_count=0
reports=[cert]
for m in range(5):
    h=json.loads((C/f'HEAD_M{m}.json').read_bytes());reports.append(h)
    assert h['m']==m and h['finite_head_degrees']==[m+2,129] and int(h['arithmetic_scale'])==Q
    maximum=0
    for parity,block in enumerate(h['blocks']):
        degrees=list(range(m+2+parity,130,2))
        assert block['parity_relative_to_start']==parity and block['degrees']==degrees
        assert len(block['pivots'])==len(block['multipliers'])==len(block['inverse_row_upper_numerators'])==len(degrees)
        for pivot in block['pivots']:nonzero_rectangle(pivot);pivot_count+=1
        for multiplier in block['multipliers']:
            pair(multiplier[0]);pair(multiplier[1])
        row_bounds=list(map(int,block['inverse_row_upper_numerators']))
        assert all(0<=v<13*Q for v in row_bounds)
        maximum=max(maximum,*row_bounds)
    assert maximum==int(h['computed_inverse_upper_numerator'])<13*Q
    assert cert['head_bounds'][m]['m']==m
    assert int(cert['head_bounds'][m]['computed_inverse_upper_numerator'])==maximum
    heads.append({'m':m,'rows':128-m,'max_upper_numerator':str(maximum),'denominator':str(Q),'below_13':True})
assert pivot_count==630
rowreport=json.loads((C/'M5_ALL_FINITE_ROWS.json').read_bytes());reports.append(rowreport)
assert rowreport['m']==5 and rowreport['degrees']==[7,129]
assert int(rowreport['arithmetic_scale'])==Q and rowreport['strict_bound_rational']=='151/250'
assert [r['n'] for r in rowreport['rows']]==list(range(7,130))
for row in rowreport['rows']:
    parts=list(map(int,row['component_upper_numerators']))
    assert len(parts)==4 and all(v>=0 for v in parts)
    s=int(row['sum_upper_numerator'])
    assert s==sum(parts) and 250*s<151*Q
maxrow=max(rowreport['rows'],key=lambda x:int(x['sum_upper_numerator']))
assert maxrow==rowreport['maximum_row']==cert['m5_maximum_row'] and maxrow['n']==7
def leaves(o):
    if isinstance(o,dict):return sum(leaves(v) for v in o.values())
    if isinstance(o,list):return sum(leaves(v) for v in o)
    return 1
full_json_leaf_count=sum(leaves(o) for o in reports)

roots=cert['root_intervals'];signs=cert['root_endpoint_function_intervals']
assert Fraction(pair(roots[0])[0],Q)>4 and Fraction(pair(roots[0])[1],Q)<Fraction(9,2)
assert Fraction(pair(roots[1])[0],Q)>Fraction(77,10) and Fraction(pair(roots[1])[1],Q)<8
assert Fraction(pair(roots[0])[1],pair(roots[1])[0])<Fraction(3,5)
for s in signs:
    first,last=pair(s[0]),pair(s[1])
    assert first[1]<0<last[0] or last[1]<0<first[0]
E=Fraction(*map(int,cert['tail_exact_rational']))
assert E<=Fraction(1,2**512) and 10**5*E<Fraction(1,10**100)
assert cert['all_d_0_through_131_certified_nonzero'] is True

hist=[]
for name in ('M4_UNIFORM_DIAGNOSTIC.json','M5_UNIFORM_DIAGNOSTIC_V2.json','M5_UNIFORM_DIAGNOSTIC_V3.json'):
    o=json.loads((R/name).read_bytes())
    for row in o['complete_rows']:
        parts=[pair(p) for p in row['component_norm_bounds']]
        assert len(parts)==4 and all(lo>=0 for lo,hi in parts)
        assert pair(row['row_bound'])==(sum(lo for lo,hi in parts),sum(hi for lo,hi in parts))
    hist.append({'name':name,'m_field':o['m'],'degrees':o['degrees'],
                 'all_rows_parsed':len(o['complete_rows']),'below_one_field':o['strictly_less_than_one']})
assert hist[0]['m_field']==4 and hist[0]['below_one_field'] is False
assert hist[1]['m_field']==4 and hist[1]['degrees']==[7,129]
assert hist[2]['m_field']==5 and hist[2]['degrees']==[7,129]

for name in ('PROOF','STATEMENT'):
    old=(D/'archive'/f'{name}_root_read_v1.md').read_bytes()
    new=(D/f'{name}.md').read_bytes()
    diff=''.join(difflib.unified_diff(old.decode('utf-8').splitlines(keepends=True),
                 new.decode('utf-8').splitlines(keepends=True),
                 fromfile=f'archive/{name}_root_read_v1.md',tofile=f'{name}.md'))
    put('archive/'+name+'_final_clarifications.diff',diff.encode('utf-8'))
put('archive/MECHANICAL_PATCH_FAILURE.json',enc({
    'kind':'ACTUAL_ATOMIC_PATCH_REJECTION_PRESERVED',
    'original_copy_tool_chunk':'96f339','unchanged_readback_tool_chunk':'3b78e8',
    'error':'apply_patch verification failed: Failed to find expected lines in STATEMENT.md: where H_r is real and C-infinity on S2. No division by chi at a pole is required by this hypothesis.',
    'effect':'No patch applied; both headers were then read back unchanged. The corrected patch was applied subsequently.',
    'scope':'mechanical edit failure, no source or mathematical finding'}))
for src,b in reads:assert src.read_bytes()==b,str(src)
put('SOURCE_BINDINGS.json',enc({'format':'c016-all-m-complete-source-binding-v1','observed_utc':now(),
    'bindings':bindings,'normalization':'NONE','all_original_bytes_unchanged':True}))
inspection={'format':'c016-all-m-stored-integer-inspection-v1','observed_utc':now(),
    'scope':'Complete stored JSON/integers/source binding inspection; not a matrix recomputation or fresh verifier verdict',
    'final_reports':7,'typed_scalar_leaves_parsed':full_json_leaf_count,
    'head_rows_and_pivot_rectangles_checked':pivot_count,'heads':heads,
    'm5_rows_checked':123,'m5_maximum_row':maxrow,'m5_strict_comparison':'250*upper <151*Q',
    'root_signs_and_coarse_intervals_checked':True,'exact_tail_comparisons_checked':True,
    'all_artifact_source_hashes_match':True,'history':hist,'source_snapshots':len(bindings),
    'root_driver_executed_by_this_script':False,'original_files_modified':False}
put('INTEGER_READBACK.json',enc(inspection))
rows=[rec(p) for p in sorted(D.rglob('*')) if p.is_file()]
put('MANIFEST.json',enc({'format':'c016-all-m-sealed-author-package-v1',
    'status':'AUTHOR_CANDIDATE_NOT_FRESH_VERIFIED','files':rows,
    'excluded_controls':['MANIFEST.json','CHECKSUMS.sha256','SEAL.json']}))
allrows=rows+[rec(D/'MANIFEST.json')]
put('CHECKSUMS.sha256',''.join(r['sha256']+'  '+r['path']+'\n' for r in allrows).encode('utf-8'))
for row in allrows:
    data=(D/row['path']).read_bytes();assert len(data)==row['bytes'] and sha(data)==row['sha256']
seal={'format':'c016-all-m-author-terminal-byte-seal-v1','sealed_utc':now(),
      'status':'AUTHOR_CANDIDATE_NOT_FRESH_VERIFIED','manifest_files':len(rows),
      'proof':rec(D/'PROOF.md'),'statement':rec(D/'STATEMENT.md'),
      'bindings':rec(D/'SOURCE_BINDINGS.json'),'integer_readback':rec(D/'INTEGER_READBACK.json'),
      'manifest':rec(D/'MANIFEST.json'),'checksums':rec(D/'CHECKSUMS.sha256'),
      'source_snapshots':len(bindings),'all_bytes_readback_equal':True,
      'kernel_finite_lemmas_in_candidate_proof':True,'actual_QTAIL_failure':'EXPLICIT_EXTERNAL_HYPOTHESIS_ONLY'}
put('SEAL.json',enc(seal));print(json.dumps(seal,indent=2))
