"""Independent Arb derivative evaluation using the phase parameter, at 384 bits.

The author's jet uses c(t)=(1+t/sqrt(1+t*t))/2. This replay instead
differentiates R(s)=1-exp(i*s)/(1+s*s), s=sqrt(1+t*t)-t, by chain rule,
and obtains the exact coefficients by a different 2x2 determinant formula.
It checks this one exact point, not any parameter region or physical pair.
"""
import hashlib
from pathlib import Path
from flint import arb, acb, ctx

ctx.prec=384
ctx.threads=1
imaginary_unit=acb(0,1)
def jet(t):
    t=arb(t)
    radius=(t*t+1).sqrt()
    s=radius-t
    denominator=1+s*s
    exponential=acb(s.cos(),s.sin())
    value=1-exponential/denominator
    ds=exponential*(2*s/denominator**2-imaginary_unit/denominator)
    dss=exponential*(1/denominator+2/denominator**2-8*s*s/denominator**3+4*imaginary_unit*s/denominator**2)
    sp=-s/radius
    spp=1/radius**3
    return value, ds*sp, dss*sp*sp+ds*spp

r1,rp1,rpp1=jet(2)
r2,rp2,rpp2=jet(3)
y1=-r1.imag
y2=-r2.imag
determinant=r1.real*y2-r2.real*y1
assert determinant>0
coefficient1=-y2/determinant
coefficient2=y1/determinant
hp=coefficient1*rp1+coefficient2*rp2
hpp=coefficient1*rpp1+coefficient2*rpp2
phase=acb(arb(2).cos(),arb(2).sin())
gp=phase*hp
gpp=phase*(hpp+2*imaginary_unit*hp)
norm=(gp*gp.conjugate()).real
cross=(gpp*gp.conjugate()).imag
curvature=(gpp/gp).imag/4
assert arb(25137)/10000 < norm < arb(25138)/10000
assert arb(44993)/10000 < cross < arb(44994)/10000
assert arb(44747)/100000 < curvature < arb(44748)/100000
assert not gp.contains(0)
print('arithmetic = existing python-flint Arb/acb; precision_bits = 384')
print('inputs = exact integers and rational operations; no quadrature or truncation')
print('method = independent phase-parametric chain rule and 2x2 coefficient solve')
for name,value in [('N',norm),('C',cross),('B',curvature)]:
    print(name+' = '+value.str(60,radius=True,more=True))
print('PASS: 2.5137 < N < 2.5138; 4.4993 < C < 4.4994; 0.44747 < B < 0.44748')
print('physical quantities = k^2*N, k^3*C, k*B, respectively; k>0 unchanged')
print('scope = local isolation of the exact axial zero 2*d/k only')
author=Path(__file__).resolve().parents[1]/'green_realization_attack/curvature_arb.py'
print('author_script_sha256 = '+hashlib.sha256(author.read_bytes()).hexdigest())
