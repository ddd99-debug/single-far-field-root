"""Finite exact symbolic coefficient checks using the installed stdlib only.

This is an algebra diagnostic. It contains no floating-point arithmetic,
scattering solve, discretization, or physical realization assertion.
The failed SymPy attempt is preserved separately and is not overwritten.
"""
from fractions import Fraction as F
import json

def normmon(items):
    powers = {}
    for key, value in items:
        powers[key] = powers.get(key, 0) + value
    ii = powers.pop('I', 0) % 4
    sign = -1 if ii >= 2 else 1
    if ii % 2:
        powers['I'] = 1
    return sign, tuple(sorted((k,v) for k,v in powers.items() if v))

def clean(p):
    return {m:F(c) for m,c in p.items() if c}

def atom(name):
    return {((name,1),):F(1)}

def const(value):
    return {():F(value)} if value else {}

def add(*polys):
    out={}
    for p in polys:
        for m,c in p.items(): out[m]=out.get(m,F(0))+c
    return clean(out)

def scale(p,c):
    return clean({m:v*F(c) for m,v in p.items()})

def mul(*polys):
    out=const(1)
    for p in polys:
        nxt={}
        for m,c in out.items():
            for n,d in p.items():
                sign,key=normmon(m+n)
                nxt[key]=nxt.get(key,F(0))+sign*c*d
        out=clean(nxt)
    return out

def power(p,n):
    return mul(*([p]*n))

def trunc(p,name,degree):
    return {m:c for m,c in p.items() if dict(m).get(name,0)<=degree}

def derivative(p,jets):
    out={}
    for m,c in p.items():
        for key,n in m:
            if key not in jets: continue
            remainder=list(m)+[(key,-1),(jets[key],1)]
            sign,newmon=normmon(remainder)
            out=add(out,{newmon:sign*c*n})
    return out

names='I t q H Lq b blap bgrad ampgrad phgrad u up upp z zp zpp P C Cbar B Bbar'.split()
v={name:atom(name) for name in names}
I,t,q,H,Lq,b,blap,bg,ag,pg=(v[n] for n in 'I t q H Lq b blap bgrad ampgrad phgrad'.split())
U=add(mul(q,t),scale(mul(H,q,power(t,2)),-F(1,2)),scale(mul(Lq,power(t,3)),F(1,6)))
L_bq=add(mul(b,Lq),scale(mul(q,blap),-1),scale(mul(q,bg,ag),-2),scale(mul(I,q,bg,pg),2))
Z=add(mul(I,b,q,t),scale(mul(I,H,b,q,power(t,2)),-F(1,2)),scale(mul(I,L_bq,power(t,3)),F(1,6)))
V=add(b,scale(mul(power(t,2),blap),-F(1,6)),scale(mul(power(t,2),bg,ag),-F(1,3)),scale(mul(I,power(t,2),bg,pg),F(1,3)))
normal_difference=trunc(add(Z,scale(mul(I,U,V),-1)),'t',3)
assert normal_difference == {}

u,up,upp,z,zp,zpp=(v[n] for n in 'u up upp z zp zpp'.split())
wronskian=add(mul(zp,u),scale(mul(z,up),-1))
derived=derivative(wronskian,{'u':'up','up':'upp','z':'zp','zp':'zpp'})
expected=add(mul(zpp,u),scale(mul(z,upp),-1))
assert add(derived,scale(expected,-1)) == {}

# Divide alpha=8*pi^2*i/k by 4*pi symbolically after cancelling pi.
# P denotes pi/k here, so alpha/(4*pi)=2*i*P.
assert add(scale(mul(I,v['P']),F(8,4)),scale(mul(I,v['P']),-2)) == {}

# Laurent carrier bookkeeping; two independent carrier symbols a and b.
carrier_a={ (('carrier_a',1),):F(1) }
carrier_ainv={ (('carrier_a',-1),):F(1) }
carrier_b={ (('carrier_b',1),):F(1) }
carrier_binv={ (('carrier_b',-1),):F(1) }
T=scale(add(mul(v['C'],carrier_a),mul(v['Cbar'],carrier_ainv),mul(v['B'],carrier_b),mul(v['Bbar'],carrier_binv)),F(1,2))
zero=lambda p:{m:c for m,c in p.items() if not dict(m).get('carrier_a',0) and not dict(m).get('carrier_b',0)}
assert zero(T)=={}
mean2=zero(mul(T,T))
expected2=scale(add(mul(v['C'],v['Cbar']),mul(v['B'],v['Bbar'])),F(1,2))
assert add(mean2,scale(expected2,-1))=={}

print(json.dumps({
    'scope':'exact finite symbolic coefficients only',
    'scattering_solve':False,
    'floating_point_arithmetic':False,
    'normal_quotient_series_through_degree_2':'PASS',
    'weighted_quotient_divergence_product_rule':'PASS',
    'incoming_normalization_constant':'PASS',
    'two_distinct_absolute_frequencies_square_average':'PASS',
    'all_assertions_passed':True
},indent=2))
