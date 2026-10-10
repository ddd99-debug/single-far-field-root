"""Tiny exact noncommutative algebra for the actual third Taylor trace.

No scattering solve or numerical geometry. g,S,L are ordered operators;
x=1/a, I^2=-1. The input Q is implicit at the right of each word.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import json

def term(word=(), xp=0, ip=0, coef=1):
    ip %= 4
    if ip >= 2:
        coef, ip = -coef, ip-2
    return {(tuple(word), xp, ip): F(coef)}

def add(*polys):
    out=defaultdict(F)
    for p in polys:
        for key,val in p.items(): out[key]+=val
    return {key:val for key,val in out.items() if val}

def mul(*polys):
    out=term()
    for p in polys:
        nxt=defaultdict(F)
        for (w,x,i),v in out.items():
            for (z,y,j),u in p.items():
                ij=i+j
                sg=-1 if ij>=2 else 1
                nxt[(w+z,x+y,ij%2)]+=sg*v*u
        out={key:val for key,val in nxt.items() if val}
    return out

def scale(p,c): return {k:v*F(c) for k,v in p.items() if v*c}

g=term(('g',)); S=term(('S',)); L=term(('L',))
x=term(xp=1); I=term(ip=1); one=term()
T=add(I,scale(x,-1),S)
D2=add(scale(mul(x,T),-2),scale(one,-1),mul(x,x,L))
U3=add(scale(one,-1),scale(mul(x,x),6),mul(x,x,L))
f1=scale(g,-1)
f2=add(mul(g,T,g),mul(x,g,g))
f3=add(scale(mul(g,T,f2),-1),scale(mul(g,g,D2,f1),F(-1,2)),scale(mul(g,g,g,U3),F(-1,6)))
expected=add(scale(mul(g,g,g),F(2,3)),scale(mul(I,g,g,S,g),-1),scale(mul(I,g,S,g,g),-1),scale(mul(g,S,g,S,g),-1),scale(mul(x,x,g,g,L,g),F(1,2)),scale(mul(x,x,g,g,g,L),F(-1,6)))
diff=add(f3,scale(expected,-1))

def serial(p):
    return [{'operators_left_to_right': list(w),'inverse_a_power': x,'i_power':i,'coefficient':str(v)} for (w,x,i),v in sorted(p.items())]

report={
    'question':'Exact whole-source cubic trace identity; noncommuting g,S,L retained',
    'difference':serial(diff),
    'identity_holds':not diff,
    'cubic_trace':serial(f3),
    'R4':8*48**4,
    'tail_scaled_bound_factor_over_pi':str(F(3000*4**5,8192000)),
    'quartic_scaled_bound_factor_over_pi':str(F(30*4**4,8*1792)),
    'sum_tail_quartic_factor_over_pi':str(F(3000*4**5,8192000)+F(30*4**4,8*1792)),
    'cubic_scaled_bound_using_pi_gt_3_e_gt_2':str(F(64*40000,497664*3*2**28)),
    'cubic_rational_bound_lt_1e_minus_8':F(64*40000,497664*3*2**28)<F(1,10**8),
    'scope':'algebra only; analytical operator and source bounds are proved separately in C002'
}
out=Path(__file__).resolve().parent/'CUBIC_IDENTITY_ACTUAL_RETURN.json'
out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
assert not diff
assert report['cubic_rational_bound_lt_1e_minus_8']
