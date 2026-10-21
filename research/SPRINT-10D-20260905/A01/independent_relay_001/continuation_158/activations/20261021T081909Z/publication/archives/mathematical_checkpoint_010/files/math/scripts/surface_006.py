"""C158 continuous certificate node production, 3 symmetry domains, patch bounds."""
from pathlib import Path
import sys,json,hashlib,time,os
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_006';sys.path.insert(0,str(O))
import numpy as np
import frequency_surface_evaluator_001 as ev
from certify_surface_002 import sincos,PI,face_chart
def main():
    P=16;n=40;src,coef=ev.load_input();start=time.perf_counter()
    theta=(2*np.arange(n)+1)*PI/(2*n);nodes=sincos(theta)[1]
    # All centers and affine scalings are dyadic; node error <2^-42.
    grid=((np.arange(P)+.5)*2/P-1)[:,None]+nodes[None,:]/P
    progress=O/'SURFACE_RUN.jsonl';assert not progress.exists()
    def log(row):
        with progress.open('a',encoding='utf8') as f:f.write(json.dumps(row)+'\n')
    header=dict(event='START',P=P,n=n,Q=ev.Q,J=ev.J,pid=os.getpid(),numpy=np.__version__,
        input_sha256=hashlib.sha256((O/'INPUT.json').read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        domains=[dict(axis=0,sign=-1,u=[0,1],v=[0,1],multiplicity=4),
                 dict(axis=0,sign=1,u=[0,1],v=[0,1],multiplicity=4),
                 dict(axis=1,sign=1,u=[0,1],v=[-1,1],multiplicity=8)])
    log(header);print(json.dumps(header),flush=True)
    records=[]
    for axis,sign,mult in [(0,-1,4),(0,1,4),(1,1,8)]:
        for pu in range(P//2,P):
            for pv in range(P//2 if axis==0 else 0,P):
                uu=np.repeat(grid[pu],n);vv=np.tile(grid[pv],n);maximum=[0.,0.,0.]
                for b in range(0,n*n,128):
                    x,xu,xv=face_chart(uu[b:b+128],vv[b:b+128],axis,sign)
                    bounds=ev.evaluate_batch(x,xu,xv,src,coef)
                    maximum=[max(a,b) for a,b in zip(maximum,bounds)]
                row=dict(event='PATCH',axis=axis,sign=sign,pu=pu,pv=pv,multiplicity=mult,
                    maxima_hex=[a.hex() for a in maximum],seconds=time.perf_counter()-start)
                records.append(row);log(row)
                if len(records)%8==0:print(json.dumps(row),flush=True)
    assert len(records)==P*P
    result=dict(status='NODE_PRODUCTION_COMPLETE_NOT_PHYSICAL_CERTIFICATE',header=header,patches=records,
                seconds=time.perf_counter()-start,complete_patch_count=P*P)
    (O/'SURFACE_NODES.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],seconds=result['seconds'],patches=len(records))),flush=True)
if __name__=='__main__':main()
