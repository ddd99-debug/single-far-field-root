"""Four ordinary numerical workers for remaining stripes of the SAME checker.

Imports the frozen certify_surface_002 evaluation code unchanged. Completed
002 stripes are immutable input evidence. New completed stripes are append
only, and a sorted full-coverage log is written only after all 384 exist.
No agents, models, services, installations or outside project operations.
"""
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib, json, time, os, sys
import numpy as np
import certify_surface_002 as calc

OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def key(r):return (r['axis'],r['sign'],r['stripe'])
def initialize():
    global src,coef,grid,vals,code_hash
    data=json.loads((OUT/'FINITE_FIELD_EXACT_INPUT_001.json').read_text())
    src=np.array([[float.fromhex(v) for v in row] for row in data['sources_hex']])
    coef=np.array([complex(*(float.fromhex(v) for v in row)) for row in data['coefficients_hex']])
    nodes=calc.sincos((2*np.arange(16)+1)*calc.PI/32)[1]
    grid=((np.arange(64)+.5)*2/64-1)[:,None]+nodes[None,:]/64
    vals=grid.ravel()
    code_hash=sha(OUT/'certify_surface_002.py')

def stripe(job):
    axis,sign,j=job;t0=time.time()
    us=np.repeat(grid[j],len(vals));vs=np.tile(vals,16)
    maximum=[0.,0.,0.]
    for start in range(0,len(us),256):
        x,xu,xv=calc.face_chart(us[start:start+256],vs[start:start+256],axis,sign)
        bb=calc.evaluate_batch(x,xu,xv,src,coef,19737/1600)
        maximum=[max(a,b) for a,b in zip(maximum,bb)]
    return dict(event='STRIPE',axis=axis,sign=sign,stripe=j,maxima_l1=maximum,
                seconds=time.time()-t0,worker_pid=os.getpid(),evaluation_code_sha256=code_hash,
                origin='INDEPENDENT_STRIPE_003')

def main():
    start=time.time();prior=OUT/'SURFACE_RUN_002.jsonl';new=OUT/'SURFACE_SPLIT_RUN_003.jsonl'
    prior_hash=sha(prior);code_hash=sha(OUT/'certify_surface_002.py')
    input_hash=sha(OUT/'FINITE_FIELD_EXACT_INPUT_001.json')
    old=[json.loads(line) for line in prior.read_text().splitlines()]
    assert old[0]['event']=='START' and old[0]['source_input_sha256']==input_hash
    jobs=[(a,s,j) for a in range(3) for s in (-1,1) for j in range(64)]
    assert [key(r) for r in old[1:]]==jobs[:len(old)-1]
    records={key(r):dict(r,origin='PRESERVED_002_CUMULATIVE_FACE_MAX') for r in old[1:]}
    head=dict(event='RESUME_START',pid=os.getpid(),python=sys.executable,numpy=np.__version__,
              workers=4,prior_sha256=prior_hash,evaluation_code_sha256=code_hash,
              source_input_sha256=input_hash,driver_sha256=sha(Path(__file__)),
              preserved_stripes=len(records),started_unix=start)
    if new.exists():
        prev=[json.loads(line) for line in new.read_text().splitlines()]
        assert all(prev[0][v]==head[v] for v in ('prior_sha256','evaluation_code_sha256','source_input_sha256','driver_sha256'))
        for r in prev[1:]:
            assert key(r) not in records and key(r) in jobs
            assert r['evaluation_code_sha256']==code_hash
            records[key(r)]=r
    else:
        new.write_text(json.dumps(head)+'\n',encoding='utf8')
    todo=[j for j in jobs if j not in records]
    print(json.dumps(dict(head,remaining_stripes=len(todo))),flush=True)
    with ProcessPoolExecutor(max_workers=4,initializer=initialize) as pool:
        futures={pool.submit(stripe,j):j for j in todo}
        for future in as_completed(futures):
            r=future.result();j=key(r)
            assert j==futures[future] and j not in records
            assert r['evaluation_code_sha256']==code_hash
            records[j]=r
            with new.open('a',encoding='utf8') as f:f.write(json.dumps(r)+'\n')
            if len(records)%8==0:
                print(json.dumps(dict(completed=len(records),of=384,seconds=time.time()-start,
                                      recent_worker=r['worker_pid'],stripe_seconds=r['seconds'])),flush=True)
    assert len(records)==384 and set(records)==set(jobs)
    assert sha(prior)==prior_hash and sha(OUT/'certify_surface_002.py')==code_hash
    assert sha(OUT/'FINITE_FIELD_EXACT_INPUT_001.json')==input_hash
    merged_head=dict(old[0],resume_driver_sha256=head['driver_sha256'],
                     preserved_raw_sha256=prior_hash,split_raw_sha256=sha(new),
                     evaluation_code_sha256=code_hash,all_stripes_complete=True)
    merged=OUT/'SURFACE_RUN_003.jsonl'
    merged.write_text('\n'.join(json.dumps(r) for r in [merged_head]+[records[j] for j in jobs])+'\n',encoding='utf8')
    maximum=[max(records[j]['maxima_l1'][c] for j in jobs) for c in range(3)]
    rec=dict(status='COMPUTED_ENCLOSURE_PENDING_PROOF_REVIEW',node_maxima_l1=maximum,
             node_maxima_hex=[v.hex() for v in maximum],roundoff_allowance=[1,10000],
             exact=old[0]['exact'],lebesgue=old[0]['lebesgue'],total_nodes=6*1024**2,
             seconds=time.time()-start,pid=os.getpid(),worker_pids=sorted({r['worker_pid'] for r in records.values() if 'worker_pid' in r}),
             source_input_sha256=input_hash,script_sha256=code_hash,
             resume_driver_sha256=head['driver_sha256'],merged_log_sha256=sha(merged),
             preserved_log_sha256=prior_hash,split_log_sha256=sha(new),
             complete_stripes=384,preserved_stripes=len(old)-1)
    (OUT/'SURFACE_ENCLOSURE_003.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    print(json.dumps(rec),flush=True)

if __name__=='__main__':main()
