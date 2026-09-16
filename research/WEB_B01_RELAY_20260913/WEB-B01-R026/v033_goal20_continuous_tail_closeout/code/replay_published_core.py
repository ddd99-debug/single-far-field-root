#!/usr/bin/env python3
"""Replay round20 tail arithmetic from inherited/derived enclosing bounds.
This does not independently certify the parent PDE bounds, finite Schur,
retained continuous coefficients, or a physical zero. Python standard library.
"""
import json, math
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING
from pathlib import Path

BITS=512
D=1<<BITS

def up(x):return F(-((-x.numerator*D)//x.denominator),D)
def power(x,n):
    a,b=F(1),up(x)
    while n:
        if n&1:a=up(a*b)
        n//=2
        if n:b=up(b*b)
    return a

def sqrt_up(x):
    a=math.isqrt(x.numerator*D*D//x.denominator)
    if F(a*a,D*D)<x:a+=1
    return F(a,D)

def display_up(x):
    with localcontext() as c:
        c.prec=40;c.rounding=ROUND_CEILING
        s=str(Decimal(x.numerator)/Decimal(x.denominator))
    assert F(s)>=x
    return s

def run():
    p=json.loads(Path(__file__).resolve().parents[1].joinpath('PUBLISHED_CORE_INPUTS.json').read_text())
    c={k:F(v) for k,v in p['upper_bounds'].items()}
    def tail(T,d,t):
        a=t*t
        return power(t,T-d)*sqrt_up((F(T)+F(1,2))/(1-a)+a/(1-a)**2)
    rows=[]
    for T in p['input_tail_cutoffs']:
        phase=(8*c['c_modulus']+1)*c['test_l1']*max(c['inner_phase']*tail(T,258,c['tau_inner']),c['outer_phase']*tail(T,258,c['tau_outer']))
        amplitude=(8*c['c_modulus']+1)*c['amplitude_weight']*c['amplitude']*tail(T,0,c['tau_inner'])
        rows.append({'input_tail_starts_at':T,'phase_upper':display_up(phase),'amplitude_upper':display_up(amplitude),'total_upper':display_up(phase+amplitude)})
    assert F(rows[2]['total_upper'])<F('1.325e-47')
    assert F(rows[3]['total_upper'])<F('1.455e-110')
    result={'campaign_round':'20/20','scope':p['scope'],'tail_rows':rows,
      'all_core_gates_pass':True,'retained_continuous_values_certified':False,
      'full_physical_Schur_inverse_certified':False,'original_terminal':'UNRESOLVED',
      'campaign_status':'BUDGET_EXHAUSTED_UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=='__main__':run()
