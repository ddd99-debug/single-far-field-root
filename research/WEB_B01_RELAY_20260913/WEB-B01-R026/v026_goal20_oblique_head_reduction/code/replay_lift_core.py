#!/usr/bin/env python3
"""Self-contained exact-rational replay of the actual-endpoint input lift bounds.
Parent PDE/geometry bounds are inputs, not re-audited by this arithmetic program.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,hashlib
BASE=Path(__file__).resolve().parents[1]

def bracket(x:F,digits:int=24):
    s=10**digits;lo=x.numerator*s//x.denominator
    hi=-((-x.numerator*s)//x.denominator)
    return {'lower_integer':str(lo),'upper_integer':str(hi),'decimal_scale':digits}

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    raw=(BASE/'inputs/LIFT_INPUT.json').read_bytes();v=json.loads(raw)
    assert v['N']==128 and v['scale_bits']==512
    alo=int(v['a']['lo_integer']);dhi=int(v['d0']['hi_integer']);assert alo>0 and dhi>0
    eps=F(dhi,alo);n=v['N']-1
    beta=(1+eps)**n+(1-eps)**(-n)-2
    inv=1/(1-beta);tail=beta/(1-beta)
    assert F(v['A'])+F(v['inner_w_disk'])<F(v['parent_ellipse'])
    checks={'positive_phase_error':0<eps<F('0.000023'),
            'full_head_lift_defect':0<beta<F('0.005796715'),
            'continuous_head_inverse':inv<F('1.005830513'),
            'full_graph_tail':tail<F('0.005830513'),
            'shear_and_inverse':1+tail<F('1.005830513')}
    assert all(checks.values())
    r={'campaign_round':13,'input_sha256':hashlib.sha256(raw).hexdigest(),
       'arithmetic':'exact Fraction integers; output brackets rounded outwards in decimal',
       'computed_conservative_bounds_not_actual_norms':{
          'epsilon_upper_bound':bracket(eps),'full_head_lift_defect_upper_bound':bracket(beta),
          'continuous_head_inverse_upper_bound':bracket(inv),'entire_graph_tail_upper_bound':bracket(tail),
          'shear_condition_upper_bound':bracket((1+tail)**2),
          'Neumann_inverse_tail_after_orders_0_to_8':bracket(beta**9/(1-beta),40),
          'Neumann_inverse_tail_after_orders_0_to_12':bracket(beta**13/(1-beta),50)},
       'checks':checks,'PDE_parent_independently_audited':False,'physical_derivative_inverse_certified':False,
       'new_F_zero':False,'independent_audit':'NOT_RUN'}
    (a.out/'lift_core_certificate.json').write_text(json.dumps(r,indent=2)+'\n')
    print('EXACT_RATIONAL_LIFT_CHECKS',len(checks),'PASS; PHYSICAL_DF_INVERSE=NOT_CERTIFIED')
if __name__=='__main__':main()
