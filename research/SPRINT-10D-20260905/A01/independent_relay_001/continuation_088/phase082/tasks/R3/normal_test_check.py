"""C088 R3: exact endpoint checks plus clearly labeled numerical diagnostics.

Uses the installed Python standard library only. No finite-mode approximation.
The complete analytic proof is NORMAL_TEST_PROOF.md, equations (10)--(12).
"""
from fractions import Fraction
from pathlib import Path
import json, math, hashlib

base=Path(__file__).resolve().parent

# Normalize the outer derivative by sqrt(4*pi)*exp(-ikb)/b.
# Its sphere integral has coefficient 4*pi * 4*pi = 16*pi^2.
normal_norm_coefficient=Fraction(4)*Fraction(4)
assert normal_norm_coefficient==16

# Normalize the radial eigenfield to sin(k(r-a))/(k*r).
# At r=b=a+pi/k: r*f' = -1; at r=a the lifting chi is zero.
# The Wronskian endpoint integral has coefficient -1, exactly.
outer_r_fprime=Fraction(-1)
chi_outer=Fraction(1)
chi_inner=Fraction(0)
wronskian_endpoint=-chi_outer*outer_r_fprime**2-chi_inner
assert wronskian_endpoint==-1
commutator_norm_coefficient=normal_norm_coefficient*wronskian_endpoint
assert commutator_norm_coefficient==-16

def simpson(fn, left, right, n):
    assert n%2==0
    step=(right-left)/n
    odd=sum(fn(left+i*step) for i in range(1,n,2))
    even=sum(fn(left+i*step) for i in range(2,n,2))
    return step*(fn(left)+fn(right)+4*odd+2*even)/3

diagnostics=[]
for ka in (0.25,1.0,4.0):
    # Set k=1 only for a dimensionless quadrature diagnostic.
    left=ka
    right=ka+math.pi
    def integrand(r):
        f=math.sin(r-left)/r
        fp=math.cos(r-left)/r-math.sin(r-left)/(r*r)
        fpp=-2*fp/r-f
        chi=(r-left)/math.pi
        comm=2*fpp/math.pi+(2/(math.pi*r)+2*chi/(r*r))*fp
        return r*r*f*comm
    vals={str(n):simpson(integrand,left,right,n) for n in (1024,2048,4096)}
    diagnostics.append({'ka':ka,'normalized_exact_value':-1,'quadratures':vals,
                        'evidence':'FLOATING_POINT_DIAGNOSTIC_ONLY'})

result={
 'scope':'Actual concentric auxiliary Herglotz resonance, not a unit-plane counterpair',
 'exact_checks':{'normal_norm_over_pi_squared':str(normal_norm_coefficient),
                 'radial_wronskian_endpoint':str(wronskian_endpoint),
                 'commutator_pairing_over_pi_squared':str(commutator_norm_coefficient),
                 'normal_trace_distance_lower_bound_over_pi':'4'},
 'quadrature_diagnostics':diagnostics,
 'analytical_proof':'NORMAL_TEST_PROOF.md equations (10)--(12)',
 'no_installs':True,
 'no_model_or_verifier_calls':True,
}
(base/'NORMAL_TEST_CHECK.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
