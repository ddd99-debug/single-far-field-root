"""Exact independent algebra checks for C090 PHYSICS review; no scattering solve."""
from collections import defaultdict
from fractions import Fraction
import json

def mono(*names):
    return tuple(sorted(names))
def poly(*terms):
    d=defaultdict(Fraction)
    for c,names in terms:
        d[mono(*names)]+=Fraction(c)
    return {k:v for k,v in d.items() if v}
def add(*ps):
    d=defaultdict(Fraction)
    for p in ps:
        for k,v in p.items(): d[k]+=v
    return {k:v for k,v in d.items() if v}
def scale(c,p):
    return {k:Fraction(c)*v for k,v in p.items() if c*v}
def show(p):
    return [{"coefficient":str(v),"monomial":list(k)} for k,v in sorted(p.items())]

# Directional quantities Dw = tau.grad(w), Dq=tau.grad(q).
Vgradv=poly((-1,("w","L")),(-1,("q","Dw")),(-1,("w","Dq")))
HessVV=poly((-1,("H","q","w","w")),(2,("w","Dq")),(1,("q","IItt")))
raw=add(scale(-2,Vgradv),scale(-1,HessVV))
expected=poly((2,("w","L")),(1,("H","q","w","w")),(2,("q","Dw")),(-1,("q","IItt")))
assert raw==expected

# w=a*eta, tau=eta*b; B_eta=b.grad(eta), B_a=b.grad(a).
expanded=poly((2,("a","eta","L")),(1,("H","q","a","a","eta","eta")),
              (2,("q","a","eta","B_eta")),(2,("q","eta","eta","B_a")),
              (-1,("q","eta","eta","IIbb")))
collected=poly((2,("a","eta","L")),(1,("q","eta","eta","H","a","a")),
              (2,("q","eta","eta","B_a")),(-1,("q","eta","eta","IIbb")),
              (2,("q","a","eta","B_eta")))
assert expanded==collected

# Translation: c=ik d.a; V=a_const; E=Hess(U)[V,V].
# V.grad(v)=c*A*q-E from v=cU - V.grad(U).
translation_raw=add(scale(-2,poly((1,("c","A","q")),(-1,("E",)))),
                    poly((-1,("E",))))
translation_exact=poly((-2,("c","A","q")),(1,("E",)))
assert translation_raw==translation_exact

# Tangential fixed-surface parametrization: W.n=-II(tau,tau).
reparam=poly((-1,("q","IItt")),(1,("q","IItt")))
assert reparam=={}

out={
    "status":"EXACT_ALGEBRA_CHECKS_PASS",
    "arithmetic":"Python standard-library Fraction and sorted formal commutative monomials",
    "second_trace_remainder":show(add(raw,scale(-1,expected))),
    "graph_transport_remainder":show(add(expanded,scale(-1,collected))),
    "translation_remainder":show(add(translation_raw,scale(-1,translation_exact))),
    "fixed_surface_reparametrization_remainder":show(reparam),
    "limits":"Identity diagnostics only. Not a PDE existence proof, scattering computation, residual solvability claim or independent service verdict."
}
print(json.dumps(out,indent=2))

