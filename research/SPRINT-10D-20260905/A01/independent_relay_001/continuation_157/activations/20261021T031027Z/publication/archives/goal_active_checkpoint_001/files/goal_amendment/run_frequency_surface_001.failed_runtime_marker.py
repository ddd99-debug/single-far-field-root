"""One owned SERIAL complete surface job, only AFTER positive anchor assembly."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np,json,hashlib,time,os,sys,datetime
import frequency_surface_evaluator_001 as ev
O=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((O/n).read_text())
def main():
    # A save boundary before any full-box wall evaluation. The already running
    # anchor is never interrupted. A new controller may continue this same job
    # only after the old owner has settled and the amended Goal is read back.
    activation=O.parents[3]
    gate=activation/'runtime/goal_amendment'
    release=gate/'CONTINUE_EXISTING_WORK.json'
    if not release.exists():
        boundary=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      activation_id='C157_20261021T031027Z',pid=os.getpid(),
                      state='ANCHOR_SAVED_FULL_SURFACE_NOT_STARTED',
                      driver_sha256=sha(Path(__file__)),
                      source=__file__,model_request=False)
        (gate/'SAVE_BOUNDARY_READY.json').write_text(json.dumps(boundary,indent=2)+'\n',encoding='utf8')
        while not release.exists():time.sleep(1)
    released=json.loads(release.read_bytes())
    assert released['activation_id']=='C157_20261021T031027Z'
    assert released['fixed_research_deadline'] is None and released['goal_readback_active']
    anchor=read('ANCHOR_SUBBOX_CERTIFICATE_003.json')
    assert F(*anchor['advertised_strict_margin'])>0
    assert anchor['combiner_sha256']==sha(O/'combine_anchor_certificate_003.py')
    for n,digest in anchor['artifact_sha256'].items():assert sha(O/n)==digest
    audit=read('FREQUENCY_IEEE_AUDIT_001.json');analytic=read('FREQUENCY_ANALYTIC_001.json')
    assert audit['evaluator_sha256']==sha(O/'frequency_surface_evaluator_001.py')
    assert audit['script_sha256']==sha(O/'audit_frequency_surface_001.py')
    assert audit['input_sha256']==analytic['input_sha256']==sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
    assert analytic['script_sha256']==sha(O/'check_frequency_analytic_001.py')
    leb=read('LEBESGUE24_001.json');assert F(*leb['uniform_upper'])<F(16,5)
    assert leb['script_sha256']==sha(O/'check_lebesgue24_001.py')
    bench=[json.loads(s) for s in (O/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl').read_text().splitlines()]
    assert bench[0]['evaluator_sha256']==audit['evaluator_sha256'] and bench[0]['input_sha256']==audit['input_sha256']
    batches=bench[1:-1];last=bench[-1]
    assert len(batches)==72 and [b['start'] for b in batches]==list(range(0,18432,256))
    assert all(b['count']==256 and b['event']=='BATCH' for b in batches)
    assert last['event']=='STRIPE_COMPLETE' and (last['axis'],last['sign'],last['stripe'])==(0,-1,0)
    firstmax=[max(b['maxima'][j] for b in batches) for j in range(3)]
    assert [v.hex() for v in firstmax]==last['maxima_hex']
    log=O/'FREQUENCY_SURFACE_RUN_001.jsonl';assert not log.exists()
    def emit(r,display=True):
        with log.open('a',encoding='utf8') as f:f.write(json.dumps(r)+'\n')
        if display:print(json.dumps(r),flush=True)
    t0=time.time();src,coef=ev.load_input()
    nodes=ev.sincos((2*np.arange(24)+1)*ev.PI/48)[1]
    grid=((np.arange(32)+.5)*2/32-1)[:,None]+nodes[None,:]/32;vals=grid.ravel()
    expected=[(a,s,j) for a in range(3) for s in (-1,1) for j in range(32)]
    emit(dict(event='START',pid=os.getpid(),python=sys.executable,numpy=np.__version__,
              status='SERIAL_COMPLETE_SURFACE_EVALUATION',input_sha256=audit['input_sha256'],
              evaluator_sha256=audit['evaluator_sha256'],driver_sha256=sha(Path(__file__)),
              benchmark_sha256=sha(O/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl'),
              anchor_sha256=sha(O/'ANCHOR_SUBBOX_CERTIFICATE_003.json'),
              patches=32,nodes=24,total_nodes=6*(32*24)**2,J=5,Q=8,started_unix=t0))
    rows=[];globalmax=[0.,0.,0.]
    for axis,sign,stripe in expected:
        assert not (activation/'runtime/STOP_NOW.json').exists(), 'explicit resource/user/ownership stop; preserve completed stripes'
        t=time.time()
        if (axis,sign,stripe)==(0,-1,0):
            maxima=firstmax;origin='COMPLETE_BOUND_BENCHMARK_001'
        else:
            us=np.repeat(grid[stripe],len(vals));vs=np.tile(vals,24);maxima=[0.,0.,0.]
            for st in range(0,len(us),256):
                x,xu,xv=ev.face_chart(us[st:st+256],vs[st:st+256],axis,sign)
                z=ev.evaluate_batch(x,xu,xv,src,coef)
                maxima=[max(a,b) for a,b in zip(maxima,z)]
            origin='SERIAL_FULL_FREQUENCY_001'
        row=dict(event='STRIPE',axis=axis,sign=sign,stripe=stripe,maxima_hex=[v.hex() for v in maxima],
                 maxima_l1=maxima,seconds=time.time()-t,origin=origin)
        rows.append(row);emit(row,display=(len(rows)%4==0 or len(rows)==1))
        globalmax=[max(a,b) for a,b in zip(globalmax,maxima)]
    assert [(r['axis'],r['sign'],r['stripe']) for r in rows]==expected and len(rows)==192
    assert audit['evaluator_sha256']==sha(O/'frequency_surface_evaluator_001.py')
    assert audit['input_sha256']==sha(O/'FREQUENCY_FIELD_EXACT_INPUT_005.json')
    rec=dict(status='COMPLETE_SURFACE_DATA_PENDING_EXACT_COMBINER_AND_REVIEW',complete_stripes=192,
             total_nodes=6*(32*24)**2,node_maxima_hex=[v.hex() for v in globalmax],
             input_sha256=audit['input_sha256'],evaluator_sha256=audit['evaluator_sha256'],
             log_sha256=sha(log),driver_sha256=sha(Path(__file__)),
             benchmark_sha256=sha(O/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl'),seconds=time.time()-t0)
    (O/'FREQUENCY_SURFACE_ENCLOSURE_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps(rec),flush=True)
if __name__=='__main__':main()
