"""Audit one saved damped W5 step by moving the physical sample surface.
No search or optimization. All quantities are floating, with no certified tail.
Run via python -B checks/wave-derivative-check.py. Read only.
"""
from pathlib import Path
import os, sys, json, hashlib
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name]="1"
sys.dont_write_bytecode=True
if not __debug__:
    sys.exit("Run without -O")
folder=Path(__file__).resolve().parent/"hm"
sys.path.insert(0,str(folder))
from wave_check import check, batch
from whole_wave import norm, mirror, collar
from wave_control import matrices
import numpy as np
import scipy
src=folder/"wave_result.jsonl"
raw=src.read_bytes().replace(b"\r\n",b"\n")
hash0=hashlib.sha256(raw).hexdigest()
assert hash0=="e9c3eb6960781fe6c8a838a2869f45f0c28063d27c46fc9ca9cf6935ba7b274b"
saved=[]
for row in map(json.loads,raw.splitlines()):
    if row[0]=="center":
        mesh=(row[1]["n"],row[1]["m"])
    if mesh==(46,33) and row[:2]==["recenter","L"]:
        saved.append(row)
assert len(saved)==1
step=saved[0][2]*np.array(saved[0][3],float)
assert step.shape==(66,)
def dist(a,b,w):
    return float(norm(a-b,w))
def column(a):
    return a@step
def audit(n,m):
    # Use the same saved vector even on coarser grids.
    log,ops,H,score=matrices(8.,n,m)
    aff=[column(ops[i][1]) for i in [0,1,2,4]]
    labels=["plane_real","plane_complex","fixed_condition_10","far_field_difference"]
    weights=[ops[i][2] for i in [0,1,2,4]]
    base,sol,obs=check(n,m,8.,.21,None,fit=2.,reg=1.e-6,full=True)
    T,X,N,w,q,face,U,P,G,D,F,Fm,v=obs
    S,coeff=sol[0],sol[5]
    assert np.allclose(ops[2][0],U)
    assert np.allclose(ops[1][0],G)
    height=H@step
    dx=np.zeros_like(X[face])
    dx[:,0]=1
    Ux=batch(mirror(X[face]),S,8.,coeff,dx)
    trace=height[face]*N[face,0]*q[face]
    point=height[face]*Ux
    predicted=aff[2]-trace-point
    weights.append(weights[2])
    labels.append("moving_reflected_value")
    aff.append(predicted)
    def observed(t):
        ell,_,op=check(n,m,8.,.21,t*step,fit=2.,reg=1.e-6,full=True)
        _,Xt,_,_,_,sel,Rt,_,Gt,_,Ft,Ftm,_=op
        assert np.array_equal(face,sel) and np.max(abs(Xt-X-t*height[:,None]*[1.,0,0]))<1.e-13
        assert ell["sMargin"]>0.
        # Reflected point stays on the free side of the shifted lower graph.
        u=Xt[sel]
        low=collar(-np.abs(T[0][sel]),u[:,2],t*step)
        assert np.all(-u[:,0]<low)
        return [Gt.real,Gt,Rt,Ft-Ftm,Rt],float(ell["fresh"]),float(ell["sMargin"])
    runs=[]
    prior=None
    for s in (.5,.25,.125,.0625):
        pp,ep,mp=observed(s)
        mm,em,mmargin=observed(-s)
        deriv=[(z-t)/(2*s) for z,t in zip(pp,mm)]
        raw_misfit=dist(aff[2],deriv[2],weights[2])
        deriv[2]=deriv[2]+trace+point
        data=dict(s=s,max_fresh_rms=max(ep,em),min_source_fiber_margin=min(mp,mmargin),
                  absolute_error=[dist(z,t,w0) for z,t,w0 in zip(deriv,aff,weights)],
                  uncorrected_moving_vs_fixed=raw_misfit)
        if prior is not None:
            data.update(change_from_previous=[dist(z,t,w0) for z,t,w0 in zip(deriv,prior,weights)])
        prior=deriv
        runs.append(data)
    return dict(grid=[n,m],height_max=float(abs(height).max()),center_wall_rms=log["fresh"],
                columns=labels,analytic_law_sample_rms=[float(norm(z,w0)) for z,w0 in zip(aff,weights)],
                rms_trace=float(norm(trace,weights[2])),rms_point=float(norm(point,weights[2])),checks=runs)
out=dict(numpy=np.__version__,scipy=scipy.__version__,input_lf_sha256=hash0,center="W5 K=8",
         direction="fixed saved damped L at 46 x 33, regularization 4",floating_only=True,
         rows=[audit(n,m) for n,m in [(24,18),(36,26),(46,33)]])
print(json.dumps(out,indent=2,allow_nan=False))
