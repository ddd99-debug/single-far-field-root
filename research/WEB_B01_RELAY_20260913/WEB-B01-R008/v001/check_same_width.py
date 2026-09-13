#!/usr/bin/env python3
"""New exact-rational constants only; never runs prior root/PDE certificates."""
from __future__ import annotations
import argparse, hashlib, json
from decimal import Decimal, Context, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction as F
from math import isqrt
from pathlib import Path


def sqrt_up(x: F) -> F:
    if x < 0:
        raise ValueError('negative square root')
    n, d = x.numerator, x.denominator
    q = isqrt(n*d)
    if q*q < n*d:
        q += 1
    y = F(q,d)
    assert y*y >= x
    return y


def dec(x: F, upward: bool = True) -> str:
    ctx = Context(prec=45, rounding=ROUND_CEILING if upward else ROUND_FLOOR)
    return str(ctx.divide(Decimal(x.numerator), Decimal(x.denominator)))


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    ns=ap.parse_args()
    if ns.out.exists() and any(ns.out.iterdir()):
        raise SystemExit('Refusing to overwrite nonempty output directory')
    ns.out.mkdir(parents=True,exist_ok=True)
    root=Path(__file__).resolve().parents[2]
    source=Path(__file__).resolve().parent/'INPUT_BOUNDS.json'
    sb=source.read_bytes(); data=json.loads(sb)
    assert F(data['Q'][0]) >= F(126,1250) and F(data['Q'][1]) <= F(1009,10000)
    delta=F(1,100); bmin=F(7,10); bmax=F(7); Rmax=bmax+delta
    cp=(1+delta/bmin)**2*delta**2/2
    alpha0=(1-cp)/(1+cp)
    assert alpha0>F(99,100)
    extension=F(202); epsilon=F(1,10**6)
    e=extension*epsilon
    assert e<F(1,100)
    # Matrix coefficient estimates for ||D Psi-I|| <= e.
    det_difference=((1+e)**3-1)/e
    A_difference=det_difference/(1-e)**2+(2-e)/(1-e)**2
    assert det_difference<4 and A_difference<7
    form_lipschitz=F(2020)
    perturbed_coercivity=F(99,100)-form_lipschitz*epsilon
    assert perturbed_coercivity>F(49,50)
    lifting_squared=(4*Rmax**2*bmax/delta**2+Rmax**2/bmin
                     +bmax/2+Rmax**2*bmax/2)
    assert lifting_squared<4000**2
    solution_bound=F(20000); lift_bound=F(4000)
    conormal_lipschitz=3*form_lipschitz*solution_bound*lift_bound
    assert conormal_lipschitz<10**12
    # Uniform rotation weights; interior weights are >= 1.008.
    assert (1-F(125,126)**4)/2>F(1,100)
    assert F(12)/F(3,16)==64
    assert F(2)/F(3,16)<16
    eps6_limit=F(1,10**6)
    assert 32*(F(264000)+F(641600)*eps6_limit)<10**7
    assert F(2560)<3000
    # 4 g factors times conormal bound, outer rotation W <= 11.
    assert F(2240000)+256*10**12*11<3*10**15
    G=3**15; Z=3**14; D=3**7

    def gate(e4: F,e6: F) -> dict:
        potential=10**7*e6
        boundary=3000*e6+3*10**15*e4
        defect=G*potential+Z*boundary
        if not defect < 1:
            raise AssertionError('Green equation not contracted')
        kd=D*defect/(1-defect)
        pre=10*kd
        if not pre < 1:
            raise AssertionError('Normalized propagation not inverted')
        inv=10/(1-pre)
        return {'epsilon4_upper':dec(e4),'epsilon6_upper':dec(e6),
                'potential_multiplier_upper':dec(potential),
                'gauged_DtN_difference_upper':dec(boundary),
                'Green_equation_defect_upper':dec(defect),
                'normalized_K_difference_upper':dec(kd),
                'K0_inverse_times_difference_upper':dec(pre),
                'normalized_K_inverse_upper':dec(inv)}

    rows=[]
    for W in ('10','10.5','11'):
        lookup={r['derivative_order']:r for r in data['annulus_bounds']
                if r['annulus_weight']==[W,W]}
        e4=F(lookup[4]['rho_Xi_bound'][1])
        e12=F(lookup[12]['rho_Xi_bound'][1])
        e6=sqrt_up(sqrt_up(e4**3*e12))
        assert e6**4 >= e4**3*e12
        g=gate(e4,e6)
        assert F(g['normalized_K_difference_upper'])<F(1,10**26)
        assert F(g['normalized_K_inverse_upper'])<11
        g.update({'weight':W,'epsilon12_input_upper':dec(e12),
                  'outer_rotated_embedding_C2_upper':dec(16*F(W)*e4),
                  'same_width_conormal_difference_upper':dec(64*10**12*F(W)*e4)})
        rows.append(g)
    uniform=gate(F(1,10**29),F(1,10**20))
    assert F(uniform['normalized_K_inverse_upper'])<11
    constants={'collar_width':'1/100','dimensionless_radius_interval':['7/10','7'],
      'Poincare_constant_upper':dec(cp),'base_coercivity_lower':dec(alpha0,False),
      'complex_embedding_radius':'1/1000000','extension_derivative_factor':202,
      'pullback_form_Lipschitz':2020,'perturbed_coercivity_lower':dec(perturbed_coercivity,False),
      'volume_lifting_squared_upper':dec(lifting_squared),'lifting_norm_upper':4000,
      'Dirichlet_solution_H1_upper':20000,'conormal_Sobolev_Lipschitz_upper':10**12,
      'outer_same_weight_conversion_factor':4,'interior_same_weight_conversion_factor':8,
      'Green_norm_upper':G,'boundary_lift_upper':Z,'Poisson_norm_upper':D,
      'spherical_normalized_K_inverse_upper':10}
    out={'research_id':'WEB-B01-R008/v001','SOURCE_HEAD':'4bb6c4d5158b7ab438e3005011f223e639820ead',
      'input':{'path':str(source.relative_to(root)),'sha256':hashlib.sha256(sb).hexdigest(),
               'original_source_sha256':data['origin_sha256'],
               'assumption_status':data['status']},
      'constants':constants,'uniform_geometry_class':uniform,'predictor_whole_box':rows,
      'actual_two_wall_geometry_bordered_inverse':None,'actual_eta':None,'actual_q':None,
      'accepted_as_nonzero_double_zero_step':False,'independent_audit':'NOT_RUN',
      'old_mathematical_programs_executed':False,'arithmetic':'exact Fraction; square roots rounded upward by integer square roots'}
    (ns.out/'certificate.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'new_constant_checks':'PASS','weights':[r['weight'] for r in rows],
      'K_difference_upper':[r['normalized_K_difference_upper'] for r in rows],
      'uniform_K_inverse_upper':uniform['normalized_K_inverse_upper'],
      'actual_double_zero_step':'NOT_CERTIFIED'},indent=2))

if __name__=='__main__':
    main()
