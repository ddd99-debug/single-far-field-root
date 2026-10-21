"""ONE bounded J=3 same-source frequency diagnostic; not a certificate.

Source positions and a0 are the exact frozen dyadics. Solve three Taylor
coefficient cancellation equations with one central SVD. Check a fixed
six-frequency list on a predetermined 8000-point original-quartic surface.
No process pool, workers, model calls, installations or configuration edits.
"""
from pathlib import Path
import numpy as np
import json, hashlib, time, os, sys, math
from fractions import Fraction as F
import explore_mfs as geometry

OUT=Path(__file__).resolve().parent
def main():
    start=time.time();raw=(OUT/'FINITE_FIELD_EXACT_INPUT_001.json').read_bytes()
    data=json.loads(raw);n=data['count'];assert n==2500
    z=np.array([[float.fromhex(v) for v in row] for row in data['sources_hex']])
    c=np.array([complex(*(float.fromhex(v) for v in row)) for row in data['coefficients_hex']])
    k0=19737/1600;h=177/1000;J=3
    frequencies=[F(304,25),F(19597,1600),F(19737,1600),F(19738,1600),F(19879,1600),F(1001,80)]
    # These are endpoints, quarter/half/three-quarter points and old centre.
    assert min(frequencies)==F(304,25) and max(frequencies)==F(1001,80)
    assert all(abs((f-F(19737,1600))/F(177,1000))<=1 for f in frequencies)
    log=OUT/'FREQUENCY_DIAGNOSTIC_RUN_001.jsonl'
    assert not log.exists(), 'Preserve first bounded run; no silent repetition.'
    def emit(r):
        with log.open('a',encoding='utf8') as file:file.write(json.dumps(r)+'\n')
        print(json.dumps(r),flush=True)
    emit(dict(event='START',status='FLOATING_DIAGNOSTIC_ONLY',pid=os.getpid(),python=sys.executable,
              numpy=np.__version__,J=J,kappa0=str(F(19737,1600)),h=str(F(177,1000)),
              source_input_sha256=hashlib.sha256(raw).hexdigest(),sample_points=8000,
              checking_frequencies=[str(f) for f in frequencies],single_factorization=True))
    y=geometry.boundary(geometry.fibonacci(2*n+17,0.37))
    dif=y[:,None,:]-z[None,:,:]
    dist=np.sqrt(np.sum(dif*dif,axis=2));del dif
    A0=np.exp(1j*k0*dist)/(4*np.pi*dist)
    p0=np.exp(1j*k0*y[:,0])
    U,s,Vh=np.linalg.svd(A0,full_matrices=False)
    keep=s>1e-13*s[0]
    emit(dict(event='SVD',seconds=time.time()-start,rank=int(sum(keep)),singular_min=float(s[-1]),singular_max=float(s[0])))
    coeff=[c];component_l1=[float(np.sum(abs(c)))];component_res=[]
    powers=[np.ones_like(dist,dtype=np.complex128)]
    for q in range(1,J+1):powers.append(powers[-1]*(1j*h*dist)/q)
    for j in range(1,J+1):
        rhs=-p0*(1j*h*y[:,0])**j/math.factorial(j)
        for q in range(1,j+1):rhs-=(A0*powers[q])@coeff[j-q]
        projected=U.conj().T@rhs
        projected[keep]/=s[keep];projected[~keep]=0
        aj=Vh.conj().T@projected;coeff.append(aj)
        component_l1.append(float(np.sum(abs(aj))))
        residual=A0@aj-rhs;component_res.append(float(max(abs(residual))))
        emit(dict(event='COEFFICIENT',j=j,l1=component_l1[-1],collocation_coefficient_max=component_res[-1],seconds=time.time()-start))
    del U,Vh,A0,dist,powers
    coeff=np.array(coeff)
    test=geometry.boundary(geometry.fibonacci(8000,0.19))
    normal=4*test**3+2*test;normal/=np.linalg.norm(normal,axis=1)[:,None]
    rs=np.sqrt((np.sqrt(5)-1)/2);rho0=153/200
    obs=np.array([[0,rs/rho0,0]])
    samples=[]
    for fq in frequencies:
        kap=float(fq);zz=(kap-k0)/h
        cc=sum(coeff[j]*zz**j for j in range(J+1))
        g,gg=geometry.evaluate(test,z,cc,kap)
        tang=gg-normal*np.sum(normal*gg,axis=1)[:,None]
        point,_=geometry.evaluate(obs,z,cc,kap)
        row=dict(kappa_exact=str(fq),zeta=zz,coefficient_l1=float(np.sum(abs(cc))),
                 sampled_value_max=float(max(abs(g))),sampled_tangential_max=float(max(np.linalg.norm(tang,axis=1))),
                 sampled_tangential_component_max=[float(v) for v in np.max(abs(tang),axis=0)],
                 approximate_point_at_rho0=[point[0].real,point[0].imag],seconds=time.time()-start)
        samples.append(row);emit(dict(event='CHECK_FREQUENCY',**row))
    np.savez(OUT/'frequency_polynomial_J3_001.npz',sources=z,coefficients=coeff,kappa0=k0,h=h)
    exact_input=dict(status='EXACT_BIT_PATTERNS_OF_DIAGNOSTIC_FAMILY_ONLY',J=J,
                    original_source_input_sha256=hashlib.sha256(raw).hexdigest(),
                    kappa0=[19737,1600],h=[177,1000],
                    coefficient_components_hex=[[[float(a.real).hex(),float(a.imag).hex()] for a in row] for row in coeff],
                    source_positions='Identical to FINITE_FIELD_EXACT_INPUT_001.json sources_hex',
                    constant_component_bitwise_equal=all(a==b for a,b in zip(coeff[0],c)))
    assert exact_input['constant_component_bitwise_equal']
    (OUT/'FREQUENCY_FIELD_EXACT_INPUT_001.json').write_text(json.dumps(exact_input,indent=2),encoding='utf8')
    rec=dict(status='FLOATING_DIAGNOSTIC_ONLY_NOT_CONTINUOUS_CERTIFICATE',J=J,
             source_input_sha256=hashlib.sha256(raw).hexdigest(),component_coefficient_l1=component_l1,
             coefficient_collocation_maxima=component_res,checks=samples,seconds=time.time()-start,
             script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             physical_full_box_claim='NONE',same_geometry=True,same_sources=True,no_model_or_worker=True)
    (OUT/'FREQUENCY_POLYNOMIAL_DIAGNOSTIC_001.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    emit(dict(event='FINISH',**rec))

if __name__=='__main__':main()
