from fractions import Fraction as F
from pathlib import Path
import json

# Exact polynomial ring Q[s,p]; reduce r^2=s*r-p for radial recurrences.
def add(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items() if v}
def scale(a,c): return {k:v*c for k,v in a.items() if v*c}
def mul(a,b):
    c={}
    for (i,j),v in a.items():
        for (k,l),w in b.items(): c[i+k,j+l]=c.get((i+k,j+l),F(0))+v*w
    return {k:v for k,v in c.items() if v}
ONE={(0,0):F(1)}; S={(1,0):F(1)}; P={(0,1):F(1)}
def r_times(pair):
    c,d=pair
    return scale(mul(P,d),-1),add(c,mul(S,d))
def nxt(prev,cur,l):
    rr=r_times(r_times(prev))
    return tuple(add(scale(cur[i],F(2*l+1)),scale(rr[i],-1)) for i in range(2))
def powpoly(a,n):
    ans=ONE
    for _ in range(n): ans=mul(ans,a)
    return ans
S2={(0,2):F(2,5),(0,1):F(7),(0,0):F(15)}
def substitute_s2(q):
    out={}
    for (i,j),v in q.items():
        assert i%2==0, ('unexpected odd s power', i,j)
        out=add(out,scale(mul({(0,j):F(1)},powpoly(S2,i//2)),v))
    return {j:v for (i,j),v in out.items() if v}
AA=[(ONE,{}),(ONE,{})]; BB=[({},{}),({},scale(ONE,-1))]
for l in range(1,6):
    AA.append(nxt(AA[-2],AA[-1],l)); BB.append(nxt(BB[-2],BB[-1],l))
expected=[{}, {0:F(1)}, {0:F(9),1:F(3)}, {},
 {0:F(-4725),1:F(-3150),2:F(-600),3:F(-32)},
 {0:F(-382725),1:F(-255150),2:F(-48195),3:F(-2457),4:F(-9,5)},
 {0:F(-39293100),1:F(-23856525),2:F(-3206385),3:F(163863),4:F(189126,5),5:F(5901,5)}]
for l in range(7):
    q=substitute_s2(add(mul(AA[l][1],BB[l][0]),scale(mul(BB[l][1],AA[l][0]),-1)))
    assert q==expected[l], (l,q,expected[l])
    print('Q%d = %s; MATCH' % (l, {k:str(v) for k,v in sorted(q.items())}))
positive_bound=F(163863)*5+F(189126,5)*25+F(5901,5)*125
print('Q6 positive-part coefficient upper bound:',positive_bound)
assert positive_bound==1912470 and positive_bound<3206385

# Univariate rational polynomials represented by coefficient lists.
def trim(a):
    while len(a)>1 and not a[-1]: a.pop()
    return a
def uadd(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a): c[i]+=v
    for i,v in enumerate(b): c[i]+=v
    return trim(c)
def uscale(a,c): return trim([v*c for v in a])
def umul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): c[i+j]+=v*w
    return trim(c)
def deriv(a): return [i*a[i] for i in range(1,len(a))] or [F(0)]
def integ(a): return sum((v*F(2,i+1) for i,v in enumerate(a) if i%2==0),F(0))
mu=[F(0),F(1)]
leg=[[F(1)],mu]
for l in range(1,4): leg.append(uscale(uadd(uscale(umul(mu,leg[l]),2*l+1),uscale(leg[l-1],-l)),F(1,l+1)))
p0,p1,p2,p3,p4=leg
assert umul(mu,p3)==uadd(uscale(p2,F(3,7)),uscale(p4,F(4,7)))
print('mu*P3 = 3/7 P2 + 4/7 P4: MATCH')
w=umul(mu,[F(1),F(0),F(-1)])
checks={
 'c_A1_beta':(integ(umul(w,uadd(umul(mu,deriv(p3)),uscale(p3,-1)))),F(4,7)),
 'c_alpha_B2':(integ(umul(w,deriv(p2))),F(4,5)),
 'c_alpha_B4':(integ(umul(w,deriv(p4))),F(0)),
 'pressure_P3_P2':(integ(umul(mu,umul(p3,p2))),F(6,35)),
 'pressure_P3_P4':(integ(umul(mu,umul(p3,p4))),F(8,63)),
 'eps_H00':(integ(mu),F(0)),
 'eps_H33':(integ(umul(mu,umul(p3,p3))),F(0)),
 'eps_H03':(integ(umul(mu,p3)),F(0)),
 'eta_H00':(integ(p3),F(0)),
 'eta_H33':(integ(umul(p3,umul(p3,p3))),F(0)),
 'eta_H03':(integ(umul(p3,p3)),F(2,7)),
 'pressure_mu_P1':(integ(umul(mu,p1)),F(2,3)),
}
for name,(actual,want) in checks.items():
    assert actual==want,(name,actual,want)
    print(name+': '+str(actual)+'; MATCH')
print('All exact rational identities passed. No floating point, scattering solve, scan, or parameter sweep used.')
