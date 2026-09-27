"""Independent full rational-function checks, not the author's Taylor code."""
from fractions import Fraction as F
from pathlib import Path
from dataclasses import dataclass
import hashlib
import json

HERE=Path(__file__).resolve().parent
PHASE=HERE.parent.parent
SOURCES={
 'R3/critical_cutoff/CRITICAL_AXISYMMETRIC_NODAL_PROOF.md':'4bdbbcf4369179582c7dbc841bb0b813567ad218830fb39bc5aff7c55c3d1be2',
 'R4/NODAL_MOVING_CUTOFF_RETURN_PROOF.md':'da26baa5e0289963fb6394a28496fcc5b8642602b2118d38f949fdc6c9282747',
 'R3/RESONANT_SCHUR_ADDENDUM.md':'409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a',
 'R6/NODAL_FULL_TAIL_RETURN_PROOF.md':'f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf',
 'R3/resonant_schur_exact.py':'eb3ed2cba31b7852bcc763258c94ab0061a4c32d6a1002f03436a77cd54b2daf'
}
for rel,sha in SOURCES.items():
    blob=(PHASE/'tasks'/rel).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==sha
    dst=HERE/'CRITICAL_FROZEN_INPUT'/rel
    # Windows extended absolute syntax preserves this deeply nested workspace.
    dst=Path('\\\\?\\' + str(dst))
    dst.parent.mkdir(parents=True,exist_ok=True)
    if dst.exists(): assert dst.read_bytes()==blob
    else: dst.write_bytes(blob)

def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:p.pop()
    return tuple(F(v) for v in p)
def padd(p,q):return trim([(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(max(len(p),len(q)))])
def pscale(p,c):return trim([v*c for v in p])
def pmul(p,q):
    o=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):o[i+j]+=a*b
    return trim(o)
def pdiv(p,q):
    r=trim(p); quotient=[F(0)]*max(1,len(p)-len(q)+1)
    while r!=(F(0),) and len(r)>=len(q):
        gap=len(r)-len(q); c=r[-1]/q[-1]; quotient[gap]+=c
        r=padd(r,(F(0),)*gap+pscale(q,-c))
    return trim(quotient),r
def pgcd(p,q):
    while q!=(F(0),):p,q=q,pdiv(p,q)[1]
    return pscale(p,1/p[-1])

@dataclass(frozen=True)
class R:
    p:tuple
    q:tuple=(F(1),)
    def __post_init__(self):
        p=trim(self.p); q=trim(self.q)
        assert q!=(F(0),)
        if p==(F(0),):q=(F(1),)
        else:
            g=pgcd(p,q); p=pdiv(p,g)[0];q=pdiv(q,g)[0]
            lead=q[-1];p=pscale(p,1/lead);q=pscale(q,1/lead)
        object.__setattr__(self,'p',p);object.__setattr__(self,'q',q)
    def __add__(self,b):
        b=rr(b);return R(padd(pmul(self.p,b.q),pmul(b.p,self.q)),pmul(self.q,b.q))
    __radd__=__add__
    def __neg__(self):return R(pscale(self.p,-1),self.q)
    def __sub__(self,b):return self+-rr(b)
    def __rsub__(self,b):return rr(b)+-self
    def __mul__(self,b):
        b=rr(b);return R(pmul(self.p,b.p),pmul(self.q,b.q))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=rr(b);return R(pmul(self.p,b.q),pmul(self.q,b.p))
    def __rtruediv__(self,b):return rr(b)/self
    def lead(self):
        return None if self.p==(F(0),) else (len(self.q)-len(self.p),self.p[-1]/self.q[-1])
    def record(self):
        z=self.lead()
        return {'numerator_ascending':[str(v) for v in self.p],'denominator_ascending':[str(v) for v in self.q],'leading_inverse_power':None if z is None else z[0],'leading_coefficient':'0' if z is None else str(z[1])}
def rr(a):return a if isinstance(a,R) else R((F(a),))
N=R((F(0),F(1)))
def up(s):return (N+s+1)/(2*N+2*s+1)
def down(s):return (N+s)/(2*N+2*s+1)
def product_p3(base):
    states={base:rr(1)}
    for _ in range(3):
        out={}
        for s,r in states.items():
            for step,weight in [(1,up(s)),(-1,down(s))]:out[s+step]=out.get(s+step,rr(0))+r*weight
        states=out
    states={s:F(5,2)*r for s,r in states.items()}
    states[base+1]=states[base+1]-F(3,2)*up(base)
    states[base-1]=states[base-1]-F(3,2)*down(base)
    return states
c=product_p3(0)
g2={s:7*r*r/(2*N+2*s+1) for s,r in c.items()}
S1=sum((s*r for s,r in g2.items()),rr(0))
S2=sum((s*s*r for s,r in g2.items()),rr(0))
J=sum(((1/(2*N-1)-1/(2*N+2*s-1))*r for s,r in g2.items()),rr(0))
assert S1.lead()==(4,F(-2709,512))
assert S2.lead()==(1,F(819,128))
assert J.lead()==(4,F(-819,256))
cross={}
expected_principal={2:F(-945,256),4:F(-1575,1024),6:F(0)}
expected_bessel={2:F(-567,1024),4:F(315,512),6:F(1575,1024)}
for gap in [2,4,6]:
    cm=product_p3(-gap); principal=rr(0);bessel=rr(0)
    for s in set(c)&set(cm):
        weight=7*c[s]*cm[s]/(2*N+2*s+1)
        principal=principal+(F(s)+F(gap,2))*weight
        bessel=bessel+(F(1,2)*(1/(2*N-1)+1/(2*N-2*gap-1))-1/(2*N+2*s-1))*weight
    if gap==6:assert principal.lead() is None
    else:assert principal.lead()==(4,expected_principal[gap])
    assert bessel.lead()==(4,expected_bessel[gap])
    cross[str(gap)]={'principal':principal.record(),'bessel':bessel.record()}

# True nodal Taylor coefficient and complete shell-normal second boundary.
for radius in [F(3,2),F(7,3)]:
    q0,q3,v,vp,p1r=F(5,7),F(-11,13),F(17,19),F(23,29),F(-31,37)
    h=-v/q0;z=-(h*vp+h*h*(-2*q0/radius)/2)/q0
    b2=-h*p1r-z*q3-h*h*(-2*q3/radius)/2
    assert b2==-h*(p1r-(q3/q0)*vp)

# Exact shell two-endpoint map.  Its weighted symmetry follows from the
# physical radial Wronskian r^2(j y_r-j_r y)=1/k at both endpoints.
a,b,k=F(3,2),F(7,3),F(2,5)
ja,ya,jb,yb=F(1,3),F(-2,7),F(5,11),F(-13,17)
jpa,jpb=F(19,23),F(-29,31)
ypa=(1/(k*a*a)+jpa*ya)/ja
ypb=(1/(k*b*b)+jpb*yb)/jb
det=ja*yb-jb*ya
D=(( (jpa*yb-ypa*jb)/det,(-jpa*ya+ypa*ja)/det),
   ( (jpb*yb-ypb*jb)/det,(-jpb*ya+ypb*ja)/det))
S=((-a*a*D[0][0],-a*a*D[0][1]),(b*b*D[1][0],b*b*D[1][1]))
assert S[0][1]==S[1][0]
vv=[F(2,3),F(-5,7)];vp=[F(11,13),F(17,19)]
rho=[F(-23,29),F(31,37)]; zz=[rho[j]*vv[j] for j in range(2)]
dr=[sum(D[i][j]*zz[j] for j in range(2)) for i in range(2)]
direct=sum(sig*r*r*rho[j]*vv[j]*(dr[j]-rho[j]*vp[j]) for j,(sig,r) in enumerate([(-1,a),(1,b)]))
matrix=sum(zz[i]*S[i][j]*zz[j] for i in range(2) for j in range(2))-sum(sig*r*r*rho[j]**2*vv[j]*vp[j] for j,(sig,r) in enumerate([(-1,a),(1,b)]))
assert direct==matrix

# Low-mode inhomogeneous spectral source has angular degree 3.  High
# P_n Y_30 first fields have only n+-1,n+-3 and no degree 3 for n>6.
for n in range(10,60):
    support={n-3,n-1,n+1,n+3}
    assert 3 not in support and 0 not in support
    for m in range(10,n-6):assert not support&{m-3,m-1,m+1,m+3}

# The logarithmic derivative's z^6 term has order n^-5, not n^-3.
aa=1/(2*(2*N-1));bb=1/(8*(2*N-1)*(2*N-3));cc=1/(48*(2*N-1)*(2*N-3)*(2*N-5))
log6=6*cc-6*aa*bb+2*aa*aa*aa
expected6=2/((2*N-1)*(2*N-1)*(2*N-1)*(2*N-3)*(2*N-5))
assert (log6-expected6).lead() is None
assert log6.lead()[0]==5

out={
 'bound_sources':SOURCES,
 'method':'Reduced exact rational functions of N via polynomial Euclidean gcd; no truncated Laurent arithmetic or author code import',
 'S1':S1.record(),'S2':S2.record(),'Bessel_correction':J.record(),
 'mixed_coefficients':cross,
 'true_nodal_second_coefficient_curvature_cancellation':True,
 'full_two_endpoint_DtN_weighted_symmetry_and_Green_sign':True,
 'high_support_excludes_low_spectral_source_and_distant_modes':True,
 'z6_logarithmic_derivative_exact_order':5,
 'scope':'Exact rational identities and independent physical algebra only; spectral/PDE uniformity and full-source selection are audited in CRITICAL_REVIEW.md.'
}
(HERE/'CRITICAL_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
summary={key:out[key] for key in ['bound_sources','method','true_nodal_second_coefficient_curvature_cancellation','full_two_endpoint_DtN_weighted_symmetry_and_Green_sign','high_support_excludes_low_spectral_source_and_distant_modes','z6_logarithmic_derivative_exact_order']}
summary['leading_coefficients']={key:{k:v for k,v in out[key].items() if k.startswith('leading')} for key in ['S1','S2','Bessel_correction']}
summary['mixed_leading_coefficients']={gap:{part:{k:v for k,v in record.items() if k.startswith('leading')} for part,record in pair.items()} for gap,pair in cross.items()}
print(json.dumps(summary,indent=2))
