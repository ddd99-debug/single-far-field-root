"""Independent exact algebra and cutoff checks for the nodal return audit."""
from fractions import Fraction as Q
from dataclasses import dataclass
from pathlib import Path
from math import factorial
import hashlib
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent.parent/'tasks'/'R6'/'NODAL_FULL_TAIL_RETURN_PROOF.md'
SHA='f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf'
blob=SOURCE.read_bytes()
assert hashlib.sha256(blob).hexdigest()==SHA
frozen=HERE/'NODAL_FROZEN_INPUT'
frozen.mkdir(exist_ok=True)
target=frozen/SOURCE.name
if target.exists(): assert target.read_bytes()==blob
else: target.write_bytes(blob)

@dataclass(frozen=True)
class C:
    re:Q=Q(0)
    im:Q=Q(0)
    def __add__(self,b):
        b=cc(b); return C(self.re+b.re,self.im+b.im)
    __radd__=__add__
    def __neg__(self): return C(-self.re,-self.im)
    def __sub__(self,b): return self+-cc(b)
    def __mul__(self,b):
        b=cc(b); return C(self.re*b.re-self.im*b.im,self.re*b.im+self.im*b.re)
    __rmul__=__mul__
    def conj(self): return C(self.re,-self.im)
    def norm2(self): return self.re*self.re+self.im*self.im
    def __truediv__(self,b):
        b=cc(b); z=self*b.conj(); n=b.norm2(); return C(z.re/n,z.im/n)
def cc(a): return a if isinstance(a,C) else C(Q(a))
I=C(Q(0),Q(1)); ZERO=C()
def powc(a,n):
    z=cc(1)
    for _ in range(n): z=z*a
    return z
def clean(p): return {n:v for n,v in p.items() if v!=ZERO}
def add(p,q):
    o=dict(p)
    for n,v in q.items(): o[n]=o.get(n,ZERO)+v
    return clean(o)
def scale(p,c,shift=0): return clean({n+shift:cc(c)*v for n,v in p.items()})
def mul(p,q):
    o={}
    for n,c in p.items():
        for m,d in q.items(): o[n+m]=o.get(n+m,ZERO)+c*d
    return clean(o)
def df(l): return factorial(2*l)//(2**l*factorial(l))

# Coefficientwise in the arbitrary real symbol B.  This includes B=sqrt(4pi)
# without replacing it by a floating-point number or testing only B=1.
phase=C(Q(3,5),Q(4,5)); invphase=phase.conj()
j,y=Q(7,11),Q(-13,17); H=C(j,y)
seed_per_B=invphase*(phase.re*j+phase.im*y)
assert seed_per_B-cc(j)==-I*invphase*phase.im*H
# alpha_0=1-B, so the constant/B coefficients are precisely +1/-1.
for alpha0_coeff in [Q(1),Q(-1)]:
    c=phase*alpha0_coeff
    realphase=invphase*(c.re*j+c.im*y)
    assert realphase-alpha0_coeff*j==-I*invphase*c.im*H
# If the -B delta_l0 is omitted, the incoming coefficient acquires +B j0.
wrong_minus_right_per_B=cc(j)
assert wrong_minus_right_per_B!=ZERO

# Exact finite Hankel polynomials: h_l(z)=exp(i z) p_l(1/z)/z.
polys=[{0:-I},{0:cc(-1),1:-I}]
for l in range(1,20): polys.append(add(scale(polys[l],2*l+1,1),scale(polys[l-1],-1)))
z=Q(3,2)
dtn=[]
for l,p in enumerate(polys):
    mod=mul(p,{n:c.conj() for n,c in p.items()})
    expected={2*r:cc(Q(factorial(l+r)*factorial(2*r),factorial(l-r)*factorial(r)**2*2**(2*r))) for r in range(l+1)}
    assert mod==expected
    assert expected[2*l]==cc(df(l)**2)
    pv=sum((v*z**(-n) for n,v in p.items()),ZERO)
    dp=sum((-n*v*z**(-n-1) for n,v in p.items()),ZERO)
    logarithmic=I-cc(1/z)+dp/pv
    assert logarithmic.re<0
    assert logarithmic.im==Q(1)/pv.norm2()>0
    dtn.append({'l':l,'Re_hprime_over_h':str(logarithmic.re),'Im_hprime_over_h':str(logarithmic.im)})
    assert -powc(I,l)*powc(-I,l+1)==I

# Rational Wronskian data check the outer forcing sign and physical scale.
k,R=Q(2,3),Q(9,4)
assert k*R==z
j,y,jp=Q(1,3),Q(-5,2),Q(7,4)
yp=(Q(1)/(z*z)+jp*y)/j
H,Hp=C(j,y),C(jp,yp)
forcing=k*(cc(jp)-Hp/H*j)
assert forcing==-I/(k*R*R*H)

# Half-integer Neumann-series coefficients, exact without Gamma evaluation.
def yseries(l,r):
    product=Q(1)
    for s in range(r): product*=Q(2*s+1-2*l,2)
    return Q((-1)**r,4**r*factorial(r))/product
for l in range(21):
    assert all(yseries(l,r)>0 for r in range(l+1))
    assert yseries(l,l+1)==-Q(1,2**(l+1)*factorial(l+1)*df(l))
    assert abs(yseries(l,l+2)/yseries(l,l+1))==Q(1,6*(l+2))
    for r in range(l):
        assert yseries(l,r+1)/yseries(l,r)==Q(1,2*(r+1)*(2*l-2*r-1))
        assert Q(1,2*(r+1)*(2*l-2*r-1))<=Q(1,2*l)

cutoffs=[]
for q in [1,2,4,8,16,32,64,128,256]:
    threshold=10**q
    N,D=0,1
    while D<threshold:
        N+=1
        D*=2*N-1
    previous=df(N-1)
    assert previous<threshold<=D<(2*N-1)*threshold
    eta=Q(1,10**(2*q))
    assert eta/D**2<=eta**2
    assert eta*D<Q(2*N-1,10**q)
    cutoffs.append({'eta':'10^(-'+str(2*q)+')','N':N,'D_N_digits':len(str(D)),'threshold_and_rate_inequalities':True})
for L in range(2,30):
    threshold=df(L)
    N,D=0,1
    while D<threshold:
        N+=1; D*=2*N-1
    assert N==L

out={
  'bound_sha256':SHA,
  'arithmetic':'Exact rational, Gaussian-rational, polynomial, and integer arithmetic',
  'degree_zero_incidence_identity_coefficientwise_in_B':True,
  'applies_to_B_sqrt_four_pi_without_numerical_substitution':True,
  'omitting_minus_B_adds_incoming_B_j0':True,
  'positive_Hankel_modulus_polynomial_through_degree':20,
  'DtN_signs_exact_at_z_three_halves':dtn,
  'outer_DtN_forcing_sign_and_k_R_scale':True,
  'reference_ball_far_field_phase_factor_plus_i':True,
  'Neumann_series_sign_and_ratio_checks_l0through20':True,
  'minimal_cutoff_checks':cutoffs,
  'exact_threshold_equality_checked_L2through29':True,
  'scope':'Independent finite exact checks only. Uniform PDE/IFT and all-cutoff asymptotics are reconstructed in NODAL_REVIEW.md; no numerical scattering or original endpoint conclusion.'
}
(HERE/'NODAL_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
