"""Continuous real-part observation certificate on full family rectangle."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,math,hashlib,time
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013';sys.path.insert(0,str(O))
import numpy as np
from certify_surface_002 import sincos,PI
from point_ev_16 import values
def rat(x):return [x.numerator,x.denominator]
def hxrat(x):return F(int(x[0],16),int(x[1],16))
def exphi(x):
    assert 0<=x<2
    return sum((x**j/F(math.factorial(j)) for j in range(40)),F(0))+x**40/F(math.factorial(40))/(1-x/41)
def main():
    start=time.perf_counter();raw=(O/'INPUT_16.json').read_bytes();d=json.loads(raw)
    rows=[[tuple(F(float.fromhex(t)) for t in a) for a in row] for row in d['coefficient_components_hex']]
    Sj=[sum((abs(a)+abs(b) for a,b in row),F(0)) for row in rows];C=sum(Sj)
    alpha=F(750001,1000000);D=F(353,1000);L=F(1717,1000);tau=F(3,100)
    assert F(785,1000)*(F(6,5)-alpha)>D
    assert F(787,1000)/F(3,4)+alpha*F(89,100)<L
    eps=F(44,1000);dc=F(245,1000)
    assert F(787,1000)*tau/(F(3,4)*(F(3,4)-tau))<eps
    assert D*D/2-eps*eps>dc*dc
    assert exphi(F(33,2)*eps)<3
    Cc=sum((s*(1+tau/F(1,2))**j for j,s in enumerate(Sj)),F(0))
    M=F(math.ceil(max(1+3*C/(12*dc),1+exphi(tau*L)*Cc/(12*D))))
    lam=F(3);n=16;hp_rho=F(1,192);hp_kap=F(1,64)
    assert max(hp_rho,hp_kap)*(lam+1/lam)/2<tau and 2*n-1<6**2
    Mr=F(math.ceil(1+3*C/(12*dc)));Mk=F(math.ceil(1+exphi(tau*L)*Cc/(12*D)))
    EP=4*Mk*F(3)**(1-n)/2+6*4*Mr*F(6)**(1-n)/5
    assert hp_rho*(F(6)+F(1,6))/2<tau
    audit=json.loads((O/'POINT_IEEE_16.json').read_text());en=hxrat(audit['node_error_hex']);ed=hxrat(audit['dct_total_error_hex'])
    src=np.array([[float.fromhex(t) for t in row] for row in d['sources_hex']])
    coef=np.array([[complex(*(float.fromhex(t) for t in a)) for a in row] for row in d['coefficient_components_hex']])
    theta=(2*np.arange(n)+1)*PI/(2*n);nodes=sincos(theta)[1]
    Cmat=np.stack([sincos(j*theta)[1]*(1/n if j==0 else 2/n) for j in range(n)])
    log=O/'POINT_RUN_16.jsonl';assert not log.exists();records=[]
    for ir in range(8):
        ra=F(3,4)+F(ir,96);rb=ra+F(1,96)
        rho=float((ra+rb)/2)+float((rb-ra)/2)*nodes
        for ik in range(32):
            ka=F(31,2)+F(ik,32);kb=ka+F(1,32)
            kap=float((ka+kb)/2)+float((kb-ka)/2)*nodes
            rh=np.repeat(rho,n);kk=np.tile(kap,n)
            val=values(rh,kk,src,coef).reshape(n,n)
            assert np.max(abs(val))<2
            cc=(Cmat@val)@Cmat.T
            exact=[[F(float(a)) for a in row] for row in cc]
            lower=exact[0][0]-sum((abs(exact[a][b]) for a in range(n) for b in range(n) if (a,b)!=(0,0)),F(0))-961*en-ed-EP
            row=dict(ir=ir,ik=ik,rho=[rat(ra),rat(rb)],kappa=[rat(ka),rat(kb)],
                computed_node_modulus_hex=float(np.max(abs(val))).hex(),
                coefficients_hex=[[float(a).hex() for a in r] for r in cc],lower=rat(lower),lower_diagnostic=float(lower))
            records.append(row)
            with log.open('a') as f:f.write(json.dumps(row)+'\n')
        print(json.dumps(dict(event='RHO_STRIP',ir=ir,lower=min(r['lower_diagnostic'] for r in records),seconds=time.perf_counter()-start)),flush=True)
    lo=min(F(*r['lower']) for r in records)
    rec=dict(status='CONTINUOUS_APPROXIMANT_REAL_LOWER_NOT_YET_PHYSICAL',input_sha256=hashlib.sha256(raw).hexdigest(),
        rho=[[3,4],[5,6]],kappa=[[31,2],[33,2]],observation='r_star e2 / rho on fixed-K scale',
        patch_count=len(records),node_count=len(records)*n*n,real_lower=rat(lo),M=rat(M),interpolation_error=rat(EP),
        node_error=rat(en),dct_error=rat(ed),node_to_coefficient_l1_factor=961,
        log_sha256=hashlib.sha256(log.read_bytes()).hexdigest(),seconds=time.perf_counter()-start,
        diagnostic=dict(lower=float(lo),M=float(M),EP=float(EP),en=float(en),ed=float(ed)))
    assert len(records)==256
    (O/'POINT_CERTIFICATE_16.json').write_text(json.dumps(rec,indent=2)+'\n');print(json.dumps(rec['diagnostic']),flush=True)
if __name__=='__main__':main()
