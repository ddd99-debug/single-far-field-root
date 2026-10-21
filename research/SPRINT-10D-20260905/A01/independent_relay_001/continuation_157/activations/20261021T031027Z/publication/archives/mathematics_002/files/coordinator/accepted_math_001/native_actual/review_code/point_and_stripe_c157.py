"""Independent replay: all 8192 point nodes and one complete surface stripe."""
from pathlib import Path
import os, sys, json, time, hashlib
from fractions import Fraction as F
import numpy as np

ROOT=Path(__file__).resolve().parent
RUN='20261021T061334Z_982b7f567516'
OUT=ROOT/'results'/RUN
S=OUT/'scratch'
sys.path.insert(0,str(S))
import frequency_surface_evaluator_001 as ev
import frequency_point_evaluator_001 as pe

def main():
    t0=time.time()
    stream=(OUT/'point_stripe_replay.jsonl').open('w',encoding='utf8')
    def emit(**kwargs):
        row=dict(**kwargs,pid=os.getpid(),elapsed=time.time()-t0)
        stream.write(json.dumps(row)+'\n');stream.flush();print(json.dumps(row),flush=True)
    emit(event='START',python=sys.executable,numpy=np.__version__,scope='8192 point nodes and first 18432-node frequency surface stripe')
    d=json.loads((S/'FREQUENCY_FIELD_EXACT_INPUT_005.json').read_text())
    src=np.array([[float.fromhex(x) for x in a] for a in d['sources_hex']])
    coef=np.array([[complex(*(float.fromhex(v) for v in a)) for a in row] for row in d['coefficient_components_hex']])
    old=[json.loads(x) for x in (S/'FREQUENCY_POINT_RUN_001.jsonl').read_text().splitlines()]
    theta=(2*np.arange(16)+1)*ev.PI/32
    nodes=ev.sincos(theta)[1]
    cosine=ev.sincos(np.arange(16)[:,None]*theta[None,:])[1]
    D=(np.where(np.arange(16)==0,1.,2.)/16)[:,None]*cosine
    rho=153/200+nodes/200
    diffs=[];lowers=[];all_vals=[]
    for p in range(32):
        c=F(304,25)+F(2*p+1,2)*F(141,400)/32
        kap=float(c)+(141/25600)*nodes
        vals=pe.values(np.repeat(rho,16),np.tile(kap,16),src,coef).reshape((16,16))
        assert np.max(abs(vals))<2
        cc=D@vals@D.T
        orig=np.array([[float.fromhex(v) for v in row] for row in old[p]['computed_coefficients_hex']])
        diff=float(np.max(abs(cc-orig)))
        assert diff<1e-12
        raw=float(cc[0,0]-np.sum(abs(cc))+abs(cc[0,0]))
        assert abs(raw-float.fromhex(old[p]['raw_lower_hex']))<1e-12
        diffs.append(diff);lowers.append(raw);all_vals.append(vals)
    np.save(OUT/'reproduced_point_nodes.npy',np.array(all_vals))
    emit(event='POINT_COMPLETE',nodes=8192,patches=32,max_DCT_difference=max(diffs),minimum_raw_lower=min(lowers))
    src,weights=ev.load_input()
    nodes=ev.sincos((2*np.arange(24)+1)*ev.PI/48)[1]
    grid=((np.arange(32)+.5)*2/32-1)[:,None]+nodes[None,:]/32
    vals=grid.ravel();us=np.repeat(grid[0],len(vals));vs=np.tile(vals,24)
    bench=[json.loads(x) for x in (S/'FREQUENCY_STRIPE_BENCHMARK_001.jsonl').read_text().splitlines()]
    maxima=np.zeros(3);batchdiff=[]
    for batch,st in enumerate(range(0,len(us),256)):
        x,xu,xv=ev.face_chart(us[st:st+256],vs[st:st+256],0,-1)
        v=ev.evaluate_batch(x,xu,xv,src,weights)
        delta=np.abs(np.array(v)-np.array(bench[batch+1]['maxima']))
        assert np.max(delta)<1e-11
        batchdiff.append(delta);maxima=np.maximum(maxima,v)
        if batch%18==17:emit(event='STRIPE_PROGRESS',batches=batch+1,nodes=(batch+1)*256)
    emit(event='COMPLETE',surface_stripe=[0,-1,0],surface_nodes=len(us),surface_maxima_hex=[v.hex() for v in maxima],max_batch_differences=np.max(batchdiff,axis=0).tolist(),full_surface_reevaluation=False)
    stream.close()

if __name__=='__main__': main()
