#!/usr/bin/env python3
"""Exact symbolic polynomial checks for new flux and border signs.
No point sampling, PDE solver, or independent-review claim is involved.
"""
from fractions import Fraction as F
from pathlib import Path
import json, sys

NAMES='u v A B m J s t alpha beta p uc wr wi ax r aq d dz du ay g'.split()
N=len(NAMES); ZERO=(0,)*N

def poly(x):
    return x if isinstance(x,dict) else ({ZERO:F(x)} if x else {})
def add(a,b):
    c=dict(poly(a))
    for k,v in poly(b).items():
        c[k]=c.get(k,F(0))+v
        if c[k]==0: del c[k]
    return c
def mul(a,b):
    c={}
    for ka,va in poly(a).items():
        for kb,vb in poly(b).items():
            k=tuple(x+y for x,y in zip(ka,kb));c[k]=c.get(k,F(0))+va*vb
    return {k:v for k,v in c.items() if v}
def neg(a):return mul(-1,a)
def sub(a,b):return add(a,neg(b))
def prod(*xs):
    y=poly(1)
    for x in xs:y=mul(y,x)
    return y
def v(name):
    k=list(ZERO);k[NAMES.index(name)]=1;return {tuple(k):F(1)}
def cmul(a,b):return (sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0])))
def conj(a):return (a[0],neg(a[1]))
V={name:v(name) for name in NAMES};globals().update(V)
checks={}
def check(name,a,b):
    residual=sub(a,b)
    assert not residual, (name,residual)
    checks[name]={'exact_polynomial_identity':True,'residual_monomials':0}

# Multiplying by the true area factor has left J*U_r - s*c*t.
normal=(sub(mul(J,A),prod(s,u,t)),sub(mul(J,B),prod(s,v,t)))
flux=cmul((mul(u,m),mul(v,m)),conj(normal))[1]
check('full_tangential_flux_cancels_before_any_zero_residual_assumption',flux,prod(J,m,sub(mul(v,A),mul(u,B))))
Hc=cmul((add(alpha,prod(beta,uc,p)),neg(prod(beta,v,p))),(u,v))[1]
check('current_frozen_phase_multiplier',Hc,add(mul(alpha,v),prod(beta,v,sub(uc,u),p)))
leading=add(sub(prod(beta,p,v,wr),prod(beta,p,u,wi)),neg(mul(alpha,wi)))
phaseW=cmul((add(alpha,prod(beta,u,p)),neg(prod(beta,v,p))),(wr,wi))[1]
check('complete_linear_outgoing_root_correction_sign',leading,neg(phaseW))
low=sub(add(add(prod(sub(ax,r),dz),prod(sub(d,aq),du)),ay),g)
border=sub(add(prod(sub(r,ax),dz),prod(sub(aq,d),du)),sub(ay,g))
check('full_low_row_schur_sign',low,neg(border))
# The nonzero u_c-u term is genuinely necessary; its symbolic residual is not zero.
wrong=sub(Hc,mul(alpha,v));assert wrong
out={'status':'AUTHOR_EXACT_ALGEBRA_CHECK_ONLY','basis':'multivariate rational polynomials; all coefficients exact',
     'checks':checks,'omitting_u_difference_is_not_an_identity':True,
     'independent_audit':'NOT_RUN','PDE_verified_by_this_script':False}
if len(sys.argv)!=2:raise SystemExit('Usage: python verify_flux_algebra.py NEW_OUTPUT_DIRECTORY')
pth=Path(sys.argv[1]);pth.mkdir(parents=True,exist_ok=False)
(pth/'flux_algebra_checks.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,indent=2,sort_keys=True))
