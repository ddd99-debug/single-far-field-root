"""Export exact rational bit patterns; certify source containment by Fraction arithmetic.
No PDE response/residual certificate is implied by this input-only check.
"""
import json,hashlib,math,datetime
from pathlib import Path
from fractions import Fraction as F
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
O=ROOT/'native/generation/results/c157'
p=O/'exploration_n2500_a0.75.npz'
z=np.load(p); src=z['sources']; cs=z['coefficients']
alpha=F(750001,1000000)
def q(x): return F.from_float(float(x))
def sqrt_up(x):
    scale=1<<48
    n=math.isqrt((x.numerator*scale*scale)//x.denominator)
    return F(n+1,scale)
max_poly=F(0); l1=F(0)
for v,c in zip(src,cs):
    a=[q(t)/alpha for t in v]
    val=sum(t*t+t**4 for t in a)
    assert val<1
    max_poly=max(max_poly,val)
    l1+=sqrt_up(q(c.real)**2+q(c.imag)**2)
rec={'status':'EXACT_FINITE_INPUT_AND_SOURCE_CONTAINMENT_ONLY','npz_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
     'original_npz':p.name,'field_definition':'p_kappa(x)+sum_j c_j exp(i*kappa*|x-z_j|)/(4*pi*|x-z_j|)',
     'interpretation':'Every float.hex below denotes its exact binary rational value, not an unknown numerical approximation.',
     'source_containment_alpha':[alpha.numerator,alpha.denominator],
     'max_source_polynomial_at_div_alpha':[max_poly.numerator,max_poly.denominator],
     'coefficient_abs_sum_upper':[l1.numerator,l1.denominator],
     'coefficient_abs_sum_upper_decimal_diagnostic':float(l1),
     'rho_center_exact':[153,200],'k_center_exact':[129,8],'kappa_center_exact':[98685,8000],
     'sources_hex':[[float(t).hex() for t in v] for v in src],
     'coefficients_hex':[[float(c.real).hex(),float(c.imag).hex()] for c in cs],
     'count':len(cs),'at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
out=O/'FINITE_FIELD_EXACT_INPUT_001.json'
out.write_text(json.dumps(rec,ensure_ascii=False,indent=2),encoding='utf8')
r=json.loads(out.read_text()); src2=np.array([[float.fromhex(t) for t in v] for v in r['sources_hex']]); cs2=np.array([complex(*[float.fromhex(t) for t in v]) for v in r['coefficients_hex']]); assert src.tobytes()==src2.tobytes(); assert cs.tobytes()==cs2.tobytes()
print(json.dumps({'path':str(out),'bytes':out.stat().st_size,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'sources':len(cs),'source_alpha':str(alpha),'max_poly_upper_rough':float(max_poly),'l1_upper_rough':float(l1),'npz_bitwise_roundtrip':True}))
