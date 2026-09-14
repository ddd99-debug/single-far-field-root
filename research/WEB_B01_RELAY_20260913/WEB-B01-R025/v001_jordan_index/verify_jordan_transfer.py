#!/usr/bin/env python3
"""R025 exact checks, not a PDE solver or an independent analytic audit.

Usage: python verify_jordan_transfer.py --out NEW_DIRECTORY
Only standard-library rational arithmetic is used; previous outputs are not overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

# Polynomials in z, stored low degree first.
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return a

def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return trim(c)

def scale(a,t): return trim([x*t for x in a])

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c)

# Pair (a(z),b(z)) means a+b*t, with t^2=1-e^2-2*e*z.
def pair_add(x,y): return add(x[0],y[0]),add(x[1],y[1])
def pair_scale(x,t): return scale(x[0],t),scale(x[1],t)
def pair_mul(x,y,disc):
    return add(mul(x[0],y[0]),mul(mul(x[1],y[1]),disc)), add(mul(x[0],y[1]),mul(x[1],y[0]))

def serialize_pair(x): return {'scalar':[str(a) for a in x[0]],'sqrt_coefficient':[str(a) for a in x[1]]}

def source_checks(base):
    data=json.loads((base/'INPUT.json').read_text())
    out=[]
    for item in data['source_files']:
        b=(base/item['path']).read_bytes()
        h=hashlib.sha256(b).hexdigest()
        g=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if h!=item['sha256'] or g!=item['git_blob'] or len(b)!=item['bytes']:
            raise ValueError('Frozen input differs: '+item['path'])
        out.append({'path':item['path'],'bytes':len(b),'sha256':h,'git_blob':g,'verified':True,'executed':False})
    return out

def gauss_add(a,b): return a[0]+b[0],a[1]+b[1]
def gauss_mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gauss_conj(a): return a[0],-a[1]
def gauss_scale(a,s): return a[0]*s,a[1]*s

def laurent_mul(a,b):
    out={}
    for n,x in a.items():
        for m,y in b.items(): out[n+m]=gauss_add(out.get(n+m,(F(0),F(0))),gauss_mul(x,y))
    return {n:x for n,x in out.items() if x!=(0,0)}

def area_check(a):
    # Integral/(2i*pi) = constant coefficient of conjugate(g)*g' / i.
    conj={-n:gauss_conj(x) for n,x in a.items()}
    derivative={n:gauss_mul((F(0),F(n)),x) for n,x in a.items()}
    prod=laurent_mul(conj,derivative).get(0,(F(0),F(0)))
    rhs=sum((F(n)*(x[0]**2+x[1]**2) for n,x in a.items()),F(0))
    assert prod==(0,rhs)
    return {'coefficients':{str(n):[str(x[0]),str(x[1])] for n,x in sorted(a.items())},
            'area_divided_by_pi':str(rhs),'fourier_identity_exact':True}

def run(base):
    phases=[]
    one=([F(1)],[F(0)])
    z=([F(0),F(1)],[F(0)])
    for e in (F(1,10),F(1,5),F(1,4),F(3,10)):
        disc=[1-e*e,-2*e]
        w=([1/e],[-1/e])
        w2=pair_mul(w,w,disc)
        fe=pair_add(w,pair_scale(pair_add(w2,one),-e/2))
        assert fe==z
        deriv=pair_add(one,pair_scale(w,-e))
        assert deriv==([F(0)],[F(1)])
        # d w/dz=1/t; (1-e*w)*d w/dz=1 exactly.
        metric_mu=(1+e*e)/(2*e)
        assert metric_mu==(1/e+e)/2
        assert 1/e-metric_mu==(1-e*e)/(2*e)>0
        kcrit=(1-e*e)/(2*e)
        assert kcrit-(1+e)>0
        phases.append({'e':str(e),'discriminant':list(map(str,disc)),
                       'F_e_of_exact_inverse':serialize_pair(fe),
                       'F_e_derivative_at_inverse':serialize_pair(deriv),
                       'critical_circle_radius':str(kcrit),
                       'metric_zero_mu':str(metric_mu),'R_pole_mu':str(1/e),
                       'room_above_unit_image_bound':str(kcrit-1-e)})
    c=F(3,4); etau=F(9,8)
    geometry=[]
    for name,A,e in [('inner',F(1),F(1,4)),('outer',F(6,5),F(1,5))]:
        K=A*etau/c; kc=(1-e*e)/(2*e)
        rmin=A/(1+e); rmax=A/(1-e)
        assert 1+e<K<kc and rmin>c
        best=(rmax-rmin)/(rmax+rmin)
        assert best==e
        geometry.append({'wall':name,'A':str(A),'e':str(e),'K':str(K),
                         'lower_margin':str(K-1-e),'upper_margin':str(kc-K),
                         'R_min':str(rmin),'R_max':str(rmax),'auxiliary_ball_margin':str(rmin-c),
                         'best_relative_error_to_origin_centered_sphere':str(best),
                         'center_coordinate':str(A*e/(1-e*e)),
                         'other_focus_coordinate':str(2*A*e/(1-e*e)),
                         'all_angle_certificate':'RESULT (20)-(23): quadratic univalence and disc bounds; not angular sampling'})
    assert geometry[0]['other_focus_coordinate']!=geometry[1]['other_focus_coordinate']
    # Exact numerator of R_plus-R_minus with variable real path parameter t.
    # 6/5*(1-t*mu/4)-(1-t*mu/5) = 1/5-t*mu/10.
    assert F(6,5)-1==F(1,5)
    assert -F(6,5)/4+F(1,5)==-F(1,10)
    lower_gap=(F(1,5)-F(1,10))/((1+F(1,5))*(1+F(1,4)))
    assert lower_gap==F(1,15)
    geometric_path={'t_interval':['0','1'],'gap_numerator':'1/5-t*mu/10',
                    'all_t_all_real_mu_gap_lower_bound':str(lower_gap),
                    'tau_exponential':str(etau),'c':str(c),
                    'new_physical_double_zero_path':False}
    area=[]
    for m in (1,2,3,4):
        ellipse={1:(F(3,2),F(0)),-1:(F(1,2),F(0))}
        f={0:(F(1),F(0))}
        for _ in range(m): f=laurent_mul(f,ellipse)
        rec=area_check(f); rec.update({'actual_holomorphic_test':'F(z)=z^'+str(m),'positive_orientation':True})
        assert F(rec['area_divided_by_pi'])>0
        area.append(rec)
    negatives=[]
    for n in (1,2,5):
        rec=area_check({-n:(F(1),F(1,2))})
        assert F(rec['area_divided_by_pi'])<0
        rec['consequence']='Cannot be the nonzero pure negative-frequency trace of a holomorphic interior function on a positive Jordan curve.'
        negatives.append(rec)
    low=[]
    for t in (F(-1),F(0),F(1),F(5)):
        # Infinite identity plus rank-one (t-1)P_0: exact finite defect only.
        low.append({'t':str(t),'principal_symbol':'1','fredholm_index':0,
                    'kernel_dimension':int(t==0),'cokernel_dimension':int(t==0),
                    'invertible':t!=0,'this_is_a_model_not_a_PDE_operator':True})
    cp=c*F(19,20); ep=etau*F(19,20)
    assert ep>1 and ep/cp==etau/c
    return {'research_id':'WEB-B01-R025/v001_jordan_index','frozen_sources':source_checks(base),
            'quadratic_phase_identities':phases,'finite_amplitude_geometric_pair':geometry,
            'complete_geometric_path_budget':geometric_path,
            'positive_Jordan_area_identities':area,'negative_frequency_area_tests':negatives,
            'finite_rank_kernel_countercheck':low,
            'paired_reference_change':{'c_prime':str(cp),'exp_tau_prime':str(ep),
                                       'same_phase_constant':str(ep/cp),'positive_remaining_tau':True},
            'checks_are':'Exact algebra and strict whole-domain geometry budgets, not numerical PDE inverse estimates.',
            'whole_infinite_operator_proof':'RESULT sections 2-5, not verified by finite matrices',
            'numerical_PDE_inverse_norm':None,'new_original_source_double_zero':None,
            'local_RH_action':'NONE','old_solver_execution':'NOT_RUN','independent_audit':'NOT_RUN'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    target=args.out/'jordan_transfer_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    raw=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R025 exact quadratic phase / full-domain geometry / area identities: PASS')
    print('Non-small nonconfocal geometric pair: rational strict budgets verified')
    print('Outgoing PDE injectivity and Fredholm proof: analytic RESULT, not a finite-code certificate')
    print('No old solver, no new original-source double-zero point, no independent audit, no local RH')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())

if __name__=='__main__': main()
