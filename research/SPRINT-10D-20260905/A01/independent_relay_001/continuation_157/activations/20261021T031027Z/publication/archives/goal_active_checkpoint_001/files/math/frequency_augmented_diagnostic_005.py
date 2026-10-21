"""Authorized single J=5 diagnostic in the SAME augmented dictionary; no degree scan.

Fixed Chebyshev frequencies on the ORIGINAL [12.16,12.5125] interval;
same exact sources. A truncated finite fit is only an approximation.
No spectral truncation of the physical field is asserted.
"""
from pathlib import Path
import numpy as np
import json, hashlib, time, os, sys, math
from fractions import Fraction as F
import explore_mfs as geometry

OUT=Path(__file__).resolve().parent
def main():
    t0=time.time();raw=(OUT/'FINITE_FIELD_EXACT_INPUT_001.json').read_bytes();data=json.loads(raw)
    src=np.array([[float.fromhex(v) for v in row] for row in data['sources_hex']])
    assert len(src)==2500
    base=src.copy()
    prior=json.loads((OUT/'FREQUENCY_FIELD_EXACT_INPUT_004.json').read_text(encoding='utf8'))
    prior_src=np.array([[float.fromhex(v) for v in row] for row in prior['sources_hex']])
    extra=prior_src[2500:]
    src=np.vstack([src,extra]);assert len(src)==2564;assert np.array_equal(src,prior_src)
    alpha=F(750001,1000000)
    exactsrc=[[F(float(v)) for v in row] for row in src]
    source_max=max(sum((v/alpha)**4+(v/alpha)**2 for v in row) for row in exactsrc)
    assert source_max<1
    assert np.array_equal(src[:2500],base)
    center=19737/1600;h=177/1000
    nodes=np.cos((2*np.arange(6)+1)*np.pi/12)
    fitfreq=9869/800+(141/800)*nodes
    zeta=(fitfreq-center)/h
    checks=[F(304,25),F(19597,1600),F(19737,1600),F(19738,1600),F(19879,1600),F(1001,80)]
    log=OUT/'FREQUENCY_AUGMENTED_RUN_005.jsonl'
    assert not log.exists()
    def emit(r):
        with log.open('a',encoding='utf8') as f:f.write(json.dumps(r)+'\n')
        print(json.dumps(r),flush=True)
    emit(dict(event='START',status='FLOATING_DIAGNOSTIC_ONLY',pid=os.getpid(),python=sys.executable,
              numpy=np.__version__,J=5,fit_frequencies=fitfreq.tolist(),
              exact_node_definition='9869/800+(141/800)*cos((2j+1)*pi/12), j=0..5; floating construction for fitting only',
              polynomial_coordinate='zeta=(kappa-19737/1600)/(177/1000)',
              checking_frequencies=[str(v) for v in checks],source_input_sha256=hashlib.sha256(raw).hexdigest(),rcond=1e-9,
              source_count=2564,extra_sources='64 fixed Fibonacci quartic boundary points multiplied by1/2',
              all_sources_Fraction_certified_in_alphaK=True))
    y=geometry.boundary(geometry.fibonacci(5017,0.37))
    dif=y[:,None,:]-src[None,:,:];rr=np.sqrt(np.sum(dif*dif,axis=2));del dif
    fields=[];fits=[]
    for j,kap in enumerate(fitfreq):
        mat=np.exp(1j*kap*rr)/(4*np.pi*rr);rhs=-np.exp(1j*kap*y[:,0])
        c,res,rank,s=np.linalg.lstsq(mat,rhs,rcond=1e-9)
        fields.append(c)
        fit=dict(j=j,kappa=float(kap),rank=int(rank),coefficient_l1=float(sum(abs(c))),
                 collocation_max=float(max(abs(mat@c-rhs))),singular_min=float(s[-1]),singular_max=float(s[0]),seconds=time.time()-t0)
        fits.append(fit);emit(dict(event='FIT',**fit))
    V=np.column_stack([zeta**j for j in range(6)])
    coeff=np.linalg.solve(V,np.array(fields))
    del mat,rr
    budget=[float(sum(abs(c))) for c in coeff]
    emit(dict(event='POLYNOMIAL',component_l1=budget,total_component_l1=sum(budget),seconds=time.time()-t0))
    test=geometry.boundary(geometry.fibonacci(8000,0.19))
    normal=4*test**3+2*test;normal/=np.linalg.norm(normal,axis=1)[:,None]
    rs=np.sqrt((np.sqrt(5)-1)/2);obs=np.array([[0,rs/(153/200),0]])
    samples=[]
    for fq in checks:
        kap=float(fq);zz=(kap-center)/h;cc=sum(coeff[j]*zz**j for j in range(6))
        g,gg=geometry.evaluate(test,src,cc,kap)
        tang=gg-normal*np.sum(normal*gg,axis=1)[:,None]
        point,_=geometry.evaluate(obs,src,cc,kap)
        row=dict(kappa_exact=str(fq),coefficient_l1=float(sum(abs(cc))),sampled_value_max=float(max(abs(g))),
                 sampled_tangential_max=float(max(np.linalg.norm(tang,axis=1))),
                 sampled_tangential_component_max=[float(v) for v in np.max(abs(tang),axis=0)],
                 approximate_point_at_rho0=[point[0].real,point[0].imag],seconds=time.time()-t0)
        samples.append(row);emit(dict(event='CHECK_FREQUENCY',**row))
    np.savez(OUT/'frequency_augmented_J5_005.npz',sources=src,coefficients=coeff,kappa0=center,h=h)
    # Exact l1 ceilings for later analytic and arithmetic budgets. This
    # certifies input magnitude only, not the residual or physical field.
    exact_budgets=[];component_budgets=[]
    for row in coeff:
        total=F(0);components=F(0);den=2**48
        for cc in row:
            re=F(float(cc.real));im=F(float(cc.imag));sq=re*re+im*im
            m=math.isqrt(sq.numerator*den*den//sq.denominator)+1
            bnd=F(m,den);assert bnd*bnd>sq
            total+=bnd;components+=abs(re)+abs(im)
        exact_budgets.append([total.numerator,total.denominator])
        component_budgets.append([components.numerator,components.denominator])
    exact=dict(status='EXACT_BIT_PATTERNS_OF_DIAGNOSTIC_FAMILY_ONLY',J=5,
               original_source_input_sha256=hashlib.sha256(raw).hexdigest(),kappa0=[19737,1600],h=[177,1000],
               coefficient_components_hex=[[[float(a.real).hex(),float(a.imag).hex()] for a in row] for row in coeff],
               sources_hex=[[float(v).hex() for v in row] for row in src],source_count=2564,
               first2500_identical=True,source_positions='Original2500 plus64 fixed half-scale monopoles',
               source_polynomial_max=[source_max.numerator,source_max.denominator],
               alpha=[750001,1000000],exact_component_l1_upper=exact_budgets,
               exact_component_real_imag_l1=component_budgets,constant_component_frozen_to_anchor=False)
    (OUT/'FREQUENCY_FIELD_EXACT_INPUT_005.json').write_text(json.dumps(exact,indent=2),encoding='utf8')
    rec=dict(status='FLOATING_DIAGNOSTIC_ONLY_NOT_CONTINUOUS_CERTIFICATE',J=5,fits=fits,checks=samples,
             component_coefficient_l1=budget,total_component_l1=sum(budget),source_input_sha256=hashlib.sha256(raw).hexdigest(),
             seconds=time.time()-t0,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             physical_full_box_claim='NONE',same_geometry=True,source_count=2564,rcond=1e-9,
             source_change='Added64 fixed half-scale approximation sources only; old anchor unchanged',
             exact_component_l1_upper=exact_budgets)
    (OUT/'FREQUENCY_AUGMENTED_DIAGNOSTIC_005.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
    gates=dict(coefficient_budget_lt2500=sum(budget)<2500,sampled_value_lt1e4=max(r['sampled_value_max'] for r in samples)<1e-4,sampled_tangent_lt2e3=max(r['sampled_tangential_max'] for r in samples)<2e-3)
    emit(dict(event='FEASIBILITY_GATES',diagnostic_only=True,**gates))
    emit(dict(event='FINISH',**rec))

if __name__=='__main__':main()
