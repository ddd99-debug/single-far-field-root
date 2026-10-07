"""Exact identity checks only; the spectral completeness proof is handwritten."""
import json
from pathlib import Path

def clean(a):
    return {k:v for k,v in a.items() if v}
def plus(*terms):
    out={}
    for a in terms:
        for key,value in a.items():
            out[key]=out.get(key,0)+value
    return clean(out)
def scale(a,c=1,shift=0):
    return clean({(p+shift,s):c*v for (p,s),v in a.items()})
def derivative(a):
    out={}
    def add(key,value):
        out[key]=out.get(key,0)+value
    for (p,s),v in a.items():
        add((p-1,s),p*v)
        add((p,"C" if s=="S" else "S"),v if s=="S" else -v)
    return clean(out)
def root_reduce(a):
    out={}
    for (p,s),v in a.items():
        key=(p+1,"C") if s=="S" else (p,s)
        out[key]=out.get(key,0)+v
    return clean(out)

w={(-1,"S"):1,(0,"C"):-1}  # t*j1(t)
j1=scale(w,shift=-1)
radial=plus(derivative(derivative(w)),w,scale(w,-2,-2))
spherical=plus(scale(derivative(derivative(j1)),shift=2),
               scale(derivative(j1),2,1),scale(j1,shift=2),scale(j1,-2))
at_root=plus(root_reduce(derivative(j1)),{(0,"C"):-1})
assert not radial and not spherical and not at_root
result={
  "arithmetic":"integer Laurent coefficients; no floating point",
  "t_j1_radial_ode_remainder":radial,
  "j1_spherical_ode_remainder":spherical,
  "j1_prime_minus_cos_at_sin_equals_t_cos_remainder":at_root,
  "identities_pass":True,
  "scope":"algebraic identities only, not independent proof verification or spectrum truncation"
}
print(json.dumps(result,indent=2))
Path(__file__).with_name("exact_identities_actual.json").write_text(
    json.dumps(result,indent=2)+"\n",encoding="utf-8")

