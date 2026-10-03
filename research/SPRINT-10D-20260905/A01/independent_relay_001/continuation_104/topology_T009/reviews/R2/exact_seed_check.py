"""R2 independent rational recurrence checks; no numerical scattering or scans."""
from fractions import Fraction as F
import json

def add(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items() if v}
def sc(a,x): return {k:v*x for k,v in a.items() if v*x}
def mul(a,b):
    c={}
    for (p,s),v in a.items():
        for (q,t),w in b.items():
            k=(p+q,s+t); c[k]=c.get(k,F(0))+v*w
    return {k:v for k,v in c.items() if v}
one={(0,0):F(1)}; P={(1,0):F(1)}; S={(0,1):F(1)}
def power(a,n):
    c=one
    for _ in range(n): c=mul(c,a)
    return c
def rreduce(coeffs):
    out0={}; out1={}; c0=one; c1={}
    for v in coeffs:
        out0=add(out0,sc(c0,v)); out1=add(out1,sc(c1,v))
        c0,c1=sc(mul(P,c1),F(-1)),add(c0,mul(S,c1))
    return out0,out1
def rec(c,d,l):
    n=max(len(c),len(d)+2); out=[F(0)]*n
    for j,v in enumerate(c): out[j]+=(2*l+1)*v
    for j,v in enumerate(d): out[j+2]-=v
    return out
S2={(2,0):F(2,5),(1,0):F(7),(0,0):F(15)}
def reduce_s2(q):
    out={}
    for (p,s),v in q.items():
        out=add(out,mul({(p,s%2):v},power(S2,s//2)))
    return out
aa=[[F(1)],[F(1)]]; bb=[[F(0)],[F(0),F(-1)]]
for l in range(1,6):
    aa.append(rec(aa[l],aa[l-1],l)); bb.append(rec(bb[l],bb[l-1],l))
expected=[[],[1],[9,3],[],[-4725,-3150,-600,-32],
          [-382725,-255150,-48195,-2457,F(-9,5)],
          [-39293100,-23856525,-3206385,163863,F(189126,5),F(5901,5)]]
outputs=[]
for l in range(7):
    a0,a1=rreduce(aa[l]); b0,b1=rreduce(bb[l])
    q=reduce_s2(add(mul(a1,b0),sc(mul(b1,a0),F(-1))))
    target={(j,0):F(v) for j,v in enumerate(expected[l]) if v}
    assert q==target, (l,q,target)
    outputs.append({'l':l,'coefficients_ascending_p':[str(q.get((j,0),0)) for j in range(max([k[0] for k in q] or [0])+1)],'matches':True})
positive_bound=163863*5+F(189126,5)*25+F(5901,5)*125
assert positive_bound==1912470 and positive_bound<3206385
ratio=F(5,36)**3*F(279*6,65)
assert ratio==F(775,11232) and ratio<1
pi_lower=4*sum((F((-1)**j,2*j+1) for j in range(8)),F(0))
assert pi_lower>3
print(json.dumps({'arithmetic':'exact Fraction; no floating point', 'Q_checks':outputs,
 'Q6_positive_part_coefficient_bound':str(positive_bound),
 'E3_ratio_upper':str(ratio),'pi_integral_lower_partial_sum':str(pi_lower),
 'all_assertions_passed':True},indent=2))
