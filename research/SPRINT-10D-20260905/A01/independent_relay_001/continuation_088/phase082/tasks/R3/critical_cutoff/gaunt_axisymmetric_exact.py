"""Exact Laurent-at-infinity arithmetic for the actual P_N P_3 products.

This computes rational Taylor coefficients in t=1/N. No floating arithmetic,
eigenvalue solver, or symbolic algebra package is used.
"""
from fractions import Fraction as F
from pathlib import Path
import json

ORDER = 7

def const(a):
    return [F(a)] + [F(0)] * ORDER

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def neg(a):
    return [-x for x in a]

def mul(a,b):
    return [sum((a[j]*b[i-j] for j in range(i+1)), F(0)) for i in range(ORDER+1)]

def inv(a):
    if not a[0]:
        raise ValueError("Series denominator has zero constant")
    b=const(1/a[0])
    for i in range(1,ORDER+1):
        b[i]=-sum((a[j]*b[i-j] for j in range(1,i+1)),F(0))/a[0]
    return b

def ratlinear(a,b,c,d):
    return mul([F(a),F(b)]+[F(0)]*(ORDER-1),inv([F(c),F(d)]+[F(0)]*(ORDER-1)))

def a(shift):
    return ratlinear(1,shift+1,2,2*shift+1)

def b(shift):
    return ratlinear(1,shift,2,2*shift+1)

def times(q,s):
    return [F(q)*v for v in s]

# x^3 P_N expanded by three exact Legendre recurrences.
expansion={0:const(1)}
for _ in range(3):
    nxt={}
    for shift,series in expansion.items():
        for step,weight in ((1,a(shift)),(-1,b(shift))):
            target=shift+step
            nxt[target]=add(nxt.get(target,const(0)),mul(series,weight))
    expansion=nxt
c={s:times(F(5,2),v) for s,v in expansion.items()}
c[1]=add(c[1],times(F(-3,2),a(0)))
c[-1]=add(c[-1],times(F(-3,2),b(0)))

# P_N Y_30 = sum g_s Y_(N+s),0; g_s^2=7 c_s^2/(2N+2s+1).
t=[F(0),F(1)]+[F(0)]*(ORDER-1)
g2={s:times(7,mul(mul(v,v),mul(t,inv([F(2),F(2*s+1)]+[F(0)]*(ORDER-1))))) for s,v in c.items()}
S={p:const(0) for p in range(5)}
for p in S:
    for s,v in g2.items():
        S[p]=add(S[p],times(s**p,v))

assert S[1][:4]==[F(0)]*4
assert S[1][4] < 0
assert S[2][1] > 0

# Correction from the exact decaying Bessel logarithmic derivative:
# sum [1/(2N-1)-1/(2N+2s-1)] g_s^2.
J=const(0)
for s,v in g2.items():
    factor=mul(t,add(inv([F(2),F(-1)]+[F(0)]*(ORDER-1)),neg(inv([F(2),F(2*s-1)]+[F(0)]*(ORDER-1)))))
    J=add(J,mul(factor,v))
assert J[:4]==[F(0)]*4
assert J[4]==-S[2][1]/2

def shifted_c(base):
    expansion={base:const(1)}
    for _ in range(3):
        nxt={}
        for shift,series in expansion.items():
            for step,weight in ((1,a(shift)),(-1,b(shift))):
                target=shift+step
                nxt[target]=add(nxt.get(target,const(0)),mul(series,weight))
        expansion=nxt
    result={s:times(F(5,2),v) for s,v in expansion.items()}
    result[base+1]=add(result[base+1],times(F(-3,2),a(base)))
    result[base-1]=add(result[base-1],times(F(-3,2),b(base)))
    return result

cross={}
for gap in (2,4,6):
    cm=shifted_c(-gap)
    moment=const(0)
    bj=const(0)
    for s in sorted(set(c)&set(cm)):
        gp=times(7,mul(mul(c[s],cm[s]),mul(t,inv([F(2),F(2*s+1)]+[F(0)]*(ORDER-1)))))
        moment=add(moment,times(F(s)+F(gap,2),gp))
        middle=times(F(1,2),add(inv([F(2),F(-1)]+[F(0)]*(ORDER-1)),inv([F(2),F(-2*gap-1)]+[F(0)]*(ORDER-1))))
        correction=mul(t,add(middle,neg(inv([F(2),F(2*s-1)]+[F(0)]*(ORDER-1)))))
        bj=add(bj,mul(correction,gp))
    cross[str(gap)]={"principal_series":[str(v) for v in moment],"bessel_series":[str(v) for v in bj]}
    assert moment[:4]==[F(0)]*4
    assert bj[:4]==[F(0)]*4
    expected={2:(F(-945,256),F(-567,1024)),4:(F(-1575,1024),F(315,512)),6:(F(0),F(1575,1024))}
    assert (moment[4],bj[4])==expected[gap]

record={
    "method":"exact truncated power series in t=1/N using Fraction",
    "order":ORDER,
    "g_squared_series":{str(s):[str(x) for x in v] for s,v in sorted(g2.items())},
    "weighted_moment_series":{str(p):[str(x) for x in v] for p,v in S.items()},
    "bessel_correction_series":[str(x) for x in J],
    "N4_S1_limit":str(S[1][4]),
    "N_S2_limit":str(S[2][1]),
    "N4_bessel_correction_limit":str(J[4]),
    "neighboring_degree_cross_terms":cross,
    "second_shape_axisymmetric_bracket":"a*S1 + k^2*a^3*J + O(N^-5)",
    "leading_sign":"strictly negative for every fixed a>0 and k>0",
    "scope":"Isolated actual degree-N by degree-N quadratic coefficient; not the full moving-cutoff spectral shift."
}
out=Path(__file__).with_name("gaunt_axisymmetric_exact.json")
out.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,indent=2))
