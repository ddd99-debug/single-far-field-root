"""Independent exact checks, on a verifier-owned generation copy only."""
from audit_local import ROOT, OUT, GEN, record
from fractions import Fraction as F
import json, math, hashlib

G=ROOT/'v158a/generation'
P=G/'data/c158.refs/dependencies/C157/fetched/math'
def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ff(s): return F(float.fromhex(s))
def su(x):
    d=2**100
    r=F(math.isqrt(x.numerator*d*d//x.denominator)+1,d)
    assert r*r>x
    return r
def hf(x): return F(int(x[0],16),int(x[1],16))

s=load(P/'FREQUENCY_SURFACE_ENCLOSURE_001.json')
rows=[json.loads(t) for t in (P/'FREQUENCY_SURFACE_RUN_001.jsonl').read_text().splitlines()]
assert rows[0]['event']=='START'
assert [(r['axis'],r['sign'],r['stripe']) for r in rows[1:]]==[(a,t,j) for a in range(3) for t in (-1,1) for j in range(32)]
mx=[max(ff(r['maxima_hex'][j]) for r in rows[1:]) for j in range(3)]
assert mx==[ff(t) for t in s['node_maxima_hex']]
assert s['complete_stripes']==192 and s['total_nodes']==3538944
assert sha(P/'FREQUENCY_SURFACE_RUN_001.jsonl')==s['log_sha256']
a=load(P/'FREQUENCY_ANALYTIC_001.json'); audit=load(P/'FREQUENCY_IEEE_AUDIT_001.json')
assert s['input_sha256']==a['input_sha256']==audit['input_sha256']==sha(P/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
assert hf(audit['value_error_hex'])<F(1,10**6)
assert hf(audit['derivative_error_hex'])<F(1,10**4)
e0,e1,v,w=[F(*a[k]) for k in ('spatial_E0','spatial_E1','frequency_value_tail','frequency_derivative_tail')]
gv=F(61,10)*(mx[0]+F(1,10**6))+F(17,5)*(e0+v)
tv=F(17,5)*(F(61,10)*su((mx[1]+F(1,10**4))**2+(mx[2]+F(1,10**4))**2)+F(17,5)*su(F(2))*(e1+w))
point=load(P/'FREQUENCY_POINT_CERTIFICATE_002.json')
pa=load(P/'FREQUENCY_POINT_AUDIT_003.json')
assert hf(pa['node_error_hex'])<F(*point['node_error'])
assert hf(pa['dct_total_error_hex'])<F(*point['dct_error'])
pr=[json.loads(t) for t in (P/'FREQUENCY_POINT_RUN_001.jsonl').read_text().splitlines()]
assert [r['patch'] for r in pr]==list(range(32))
lo,hi=F(304,25),F(1001,80)
bounds=[]
for j,r in enumerate(pr):
    assert list(map(lambda x:F(*x),r['kappa_interval']))==[lo+(hi-lo)*j/32,lo+(hi-lo)*(j+1)/32]
    assert ff(r['computed_node_max_hex'])<2
    c=[[ff(x) for x in row] for row in r['computed_coefficients_hex']]
    assert len(c)==16 and all(len(row)==16 for row in c)
    b=c[0][0]-sum(abs(c[m][n]) for m in range(16) for n in range(16) if (m,n)!=(0,0))
    raw=ff(r['raw_lower_hex'])
    # C157 saved a rounded final l1 reduction. Its adopted DCT budget
    # includes this reduction; verify the rounding slack independently.
    assert abs(raw-b)+hf(pa['dct_total_error_hex'])<F(*point['dct_error'])
    saved=raw-961*F(*point['node_error'])-F(*point['dct_error'])-F(*point['interpolation_error'])
    assert saved==F(*r['certified_lower'])
    assert b-961*F(*point['node_error'])-hf(pa['dct_total_error_hex'])-F(*point['interpolation_error'])>saved
    bounds.append(saved)
assert min(bounds)==F(*point['real_lower'])>F(4,5)
full=load(P/'FULL_BOX_CERTIFICATE_001.json')
err=F(35,2)*gv+F(5,4)*tv
margin=F(4,5)-err
assert gv==F(*full['G_upper']) and tv==F(*full['T_upper'])
assert err==F(*full['full_physical_error']) and margin==F(*full['strict_margin'])>F(701,1000)
present=[]; absent=[]
for obj in (full,point):
    for name,digest in obj['artifact_sha256'].items():
        p=P/name
        if p.exists():
            assert sha(p)==digest
            present.append(name)
        else: absent.append(name)
bind=load(G/'results/c158/SOURCE_HASHES_070.json')
for r in bind['sources']:
    p=G/r['path']
    assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path']
inventory=[]
initial=OUT/'scratch/generation'
for p in sorted(GEN.rglob('*')):
    if p.is_file():
        rel=p.relative_to(GEN)
        h=sha(p)
        assert h==sha(initial/rel),str(rel)
        inventory.append({'path':rel.as_posix(),'bytes':p.stat().st_size,'sha256':h})
result={'C157':{'surface_stripes':192,'surface_logged_nodes':3538944,'point_rectangles':32,'point_logged_nodes':8192,'all_point_coefficients_reconstructed':True,'exact_G_T_error_margin_equal':True,'diagnostics':{'G':float(gv),'T':float(tv),'margin':float(margin),'point_lower':float(min(bounds))},'available_binding_checks':len(set(present)),'archived_files_not_in_supplied_subset':sorted(set(absent)),'scope':'Exact reconstruction of supplied numerical core, not the old full archival combiner and not floating-node reevaluation.'},'source_hashes_070_checked':len(bind['sources']),'frozen_generation_files_unchanged':len(inventory),'outside_generation_packet_manifest':'Not present in supplied c158_submission_001 directory; audit binds the actual provided bytes and their available internal bindings. No external archive-provenance attestation.'}
(OUT/'independent_evidence_core.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
(OUT/'FROZEN_INPUT_INVENTORY.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
record('events',{'event':'independent_evidence_core_complete','result':result})
print(json.dumps(result,indent=2))
