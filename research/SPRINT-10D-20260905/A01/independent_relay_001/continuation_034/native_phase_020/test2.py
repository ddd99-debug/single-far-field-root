from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
Q=F(1,10); b=F(7); c=F(2,3)
tests=[]
for n in range(1,21):
    aa=F(3,7);bb=F(-2,9)
    fp=2*(bb-Q**n*aa)/(1-Q**(2*n))
    fm=2*(Q**n*aa-Q**(2*n)*bb)/(1-Q**(2*n))
    assert (fp+fm)/2==bb and (Q**n*fp+Q**(-n)*fm)/2==aa
tests.append({'test':'J3 Fourier boundary identities','exact_fraction_instances':20,'all_n_proof':'J.md section2 algebra, not this finite replay'})
aa=c/(2*b*Q);bb=c/(2*b)
fp=2*(bb-Q*aa)/(1-Q**2);fm=2*(Q*aa-Q**2*bb)/(1-Q**2)
assert fp==0 and b*fm==c
tests.append({'test':'common axial translation','Xi':str(b*fm),'expected':str(c),'dQ':'0'})
eps=F(1,100)
aa0=eps;bb0=eps
assert Q*(aa0-bb0)==0
tests.append({'test':'common dilation','f0':str(bb0),'dQ':'0'})
dq=F(1,1000);aa0=dq/Q;bb0=F(0)
assert Q*(aa0-bb0)==dq
tests.append({'test':'modulus-only deformation','Xi':'0','dQ':str(dq)})
u=F(17,200);v=F(1,10);alpha=F(-1,5);beta=F(17,2)
# Imaginary part of conjugate(zeta)*(alpha+beta*zeta*X), as a polynomial in X.
imag_constant=-v*alpha
imag_linear=u*beta*v-v*beta*u
assert imag_linear==0 and imag_constant!=0
tests.append({'test':'full signed base flux polynomial','constant':str(imag_constant),'linear':str(imag_linear)})
# Exact logarithmic recurrence illustration: C=1, delta0=2^-5, A=2^280.
# It verifies the algebraic normalization, NOT a numerical bound on physical C.
for n in range(10):
    en=-280-40*n-2**n
    rhs=200+40*(n+1)+2*en
    nxt=-280-40*(n+1)-2**(n+1)
    assert rhs==nxt
tests.append({'test':'J8-J9 exact exponent normalization','instances':10,'physical_constants_certified':False})
o={'scope':'New exact algebra checks only; not a physical existence certificate or infinite-tail proof','tests':tests,'all_assertions':True}
assert not (p/'TEST2.json').exists()
(p/'TEST2.json').write_bytes(json.dumps(o,indent=2).encode('utf-8'))
print(json.dumps(o,indent=2))
