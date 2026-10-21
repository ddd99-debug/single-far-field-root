"""Review-owned reproduction on byte-identical scratch copies."""
from pathlib import Path
import sys, json, os, shutil, subprocess, hashlib, time
from fractions import Fraction as F
from review_c157 import ROOT, OUT, PACKET, record

SCRATCH=OUT/'scratch'
RUNTIME='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'

def main():
    SCRATCH.mkdir(exist_ok=True)
    for p in PACKET.iterdir():
        if p.is_file():
            q=SCRATCH/p.name
            if not q.exists(): shutil.copyfile(p,q)
    log=OUT/'replay_events.jsonl'
    def emit(**kw):
        kw.update(pid=os.getpid(),time=time.time())
        with log.open('a',encoding='utf8') as f:f.write(json.dumps(kw)+'\n')
        print(json.dumps(kw),flush=True)
    emit(event='START',python=sys.executable,scope='Exact audits/constants, Lebesgue mesh, complete saved-log assembly; not a full surface reevaluation')
    jobs=[('audit_ieee_002.py','IEEE_ERROR_AUDIT_002.json'),
          ('audit_frequency_surface_001.py','FREQUENCY_IEEE_AUDIT_001.json'),
          ('audit_frequency_point_003.py','FREQUENCY_POINT_AUDIT_003.json'),
          ('check_frequency_analytic_001.py','FREQUENCY_ANALYTIC_001.json'),
          ('check_lebesgue_elementary_003.py','LEBESGUE_ELEMENTARY_003.json'),
          ('check_lebesgue24_001.py','LEBESGUE24_001.json')]
    env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1';env['OPENBLAS_NUM_THREADS']='1'
    for script, output in jobs:
        assert hashlib.sha256((SCRATCH/script).read_bytes()).digest()==hashlib.sha256((PACKET/script).read_bytes()).digest()
        with (OUT/(script+'.log')).open('w',encoding='utf8') as f:
            proc=subprocess.Popen([RUNTIME,str(SCRATCH/script)],cwd=SCRATCH,env=env,stdout=f,stderr=subprocess.STDOUT)
            emit(event='JOB_START',script=script,owned_child_pid=proc.pid)
            code=proc.wait()
        if code: raise RuntimeError((script,code))
        old=json.loads((PACKET/output).read_text());new=json.loads((SCRATCH/output).read_text())
        changed=[k for k in sorted(set(old)|set(new)) if old.get(k)!=new.get(k)]
        emit(event='JOB_COMPLETE',script=script,exit_code=code,changed_json_fields=changed)
    # Independently reconstruct all saved-node maxima and the final exact arithmetic.
    data=lambda n:json.loads((PACKET/n).read_text())
    lines=lambda n:[json.loads(s) for s in (PACKET/n).read_text().splitlines()]
    rows=lines('FREQUENCY_SURFACE_RUN_001.jsonl')
    expected=[(a,s,j) for a in range(3) for s in [-1,1] for j in range(32)]
    assert [(r['axis'],r['sign'],r['stripe']) for r in rows[1:]]==expected
    assert all(r['event']=='STRIPE' for r in rows[1:]) and len(rows)==193
    maxima=[max(F(float.fromhex(r['maxima_hex'][j])) for r in rows[1:]) for j in range(3)]
    s=data('FREQUENCY_SURFACE_ENCLOSURE_001.json');c=data('FULL_BOX_CERTIFICATE_001.json')
    assert maxima==[F(float.fromhex(x)) for x in s['node_maxima_hex']]
    assert maxima==[F(*x) for x in c['node_maxima']]
    import math
    def upper(x):
        den=2**100;return F(math.isqrt(x.numerator*den*den//x.denominator)+1,den)
    a=data('FREQUENCY_ANALYTIC_001.json')
    m0= maxima[0]+F(1,10**6);mu=maxima[1]+F(1,10**4);mv=maxima[2]+F(1,10**4)
    G=F(61,10)*m0+F(17,5)*(F(*a['spatial_E0'])+F(*a['frequency_value_tail']))
    T=F(17,5)*(F(61,10)*upper(mu*mu+mv*mv)+F(17,5)*upper(F(2))*(F(*a['spatial_E1'])+F(*a['frequency_derivative_tail'])))
    margin=F(4,5)-F(35,2)*G-F(5,4)*T
    assert G==F(*c['G_upper']) and T==F(*c['T_upper']) and margin==F(*c['strict_margin'])
    assert G<F(2967,10**6) and T<F(582,15625) and margin>F(701,1000)
    assert F(19,25)*16==F(304,25) and F(77,100)*F(65,4)==F(1001,80)
    # Check benchmark's 72 batches and its reuse as the first stripe.
    bench=lines('FREQUENCY_STRIPE_BENCHMARK_001.jsonl')
    assert [r['start'] for r in bench[1:-1]]==list(range(0,18432,256))
    assert all(r['count']==256 for r in bench[1:-1])
    bm=[max(r['maxima'][j] for r in bench[1:-1]) for j in range(3)]
    assert [v.hex() for v in bm]==bench[-1]['maxima_hex']==rows[1]['maxima_hex']
    # Check complete anchor coverage and exact merger provenance.
    anchor=lines('SURFACE_RUN_004.jsonl');old=lines('SURFACE_RUN_002.jsonl');new=lines('SURFACE_SERIAL_RUN_004.jsonl')
    key=lambda r:(r['axis'],r['sign'],r['stripe'])
    all_keys=[(a,s,j) for a in range(3) for s in [-1,1] for j in range(64)]
    assert [key(r) for r in anchor[1:]]==all_keys
    assert len(old)==84 and len(new)==302
    originals={key(r):r for r in old[1:]+new[1:]}
    assert len(originals)==384
    assert all(r['maxima_l1']==originals[key(r)]['maxima_l1'] for r in anchor[1:])
    # Corrected point assembly: use saved coefficient bytes as exact dyadics,
    # independently check the rounded raw-lower scalar rather than merely its hash.
    pointrows=lines('FREQUENCY_POINT_RUN_001.jsonl')
    assert [r['patch'] for r in pointrows]==list(range(32))
    lower=[];rawdiff=[]
    for p,r in enumerate(pointrows):
        left=F(304,25)+p*F(141,12800)
        assert [F(*x) for x in r['kappa_interval']]==[left,left+F(141,12800)]
        coeffs=[[F(float.fromhex(x)) for x in rr] for rr in r['computed_coefficients_hex']]
        assert len(coeffs)==16 and all(len(rr)==16 for rr in coeffs)
        exact_raw=coeffs[0][0]-sum(abs(x) for rr in coeffs for x in rr)+abs(coeffs[0][0])
        raw=F(float.fromhex(r['raw_lower_hex']))
        rawdiff.append(abs(exact_raw-raw))
        assert abs(exact_raw-raw)<F(1,10**12)
        lower.append(raw-F(961,10**7)-F(1,10**7)-F(*a['point_interpolation_error']))
    assert min(lower)==F(*data('FREQUENCY_POINT_CERTIFICATE_002.json')['real_lower'])>F(4,5)
    # All listed in-packet dependency hashes, including corrected audit links.
    hashes=0
    for n in ['FULL_BOX_CERTIFICATE_001.json','ANCHOR_SUBBOX_CERTIFICATE_003.json','FREQUENCY_POINT_CERTIFICATE_001.json','FREQUENCY_POINT_CERTIFICATE_002.json']:
        for dep,digest in data(n).get('artifact_sha256',{}).items():
            assert hashlib.sha256((PACKET/dep).read_bytes()).hexdigest()==digest,(n,dep)
            hashes+=1
    result=dict(G=str(G),T=str(T),margin=str(margin),G_diagnostic=float(G),T_diagnostic=float(T),margin_diagnostic=float(margin),
                point_lower_diagnostic=float(min(lower)),max_saved_DCT_raw_rounding=float(max(rawdiff)),
                frequency_stripes=192,anchor_stripes=384,point_patches=32,dependency_hashes_checked=hashes,
                full_surface_reevaluation=False)
    (OUT/'independent_assembly.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    record('events','exact audit reproduction',status='completed',**result)
    emit(event='COMPLETE',**result)

if __name__=='__main__': main()
