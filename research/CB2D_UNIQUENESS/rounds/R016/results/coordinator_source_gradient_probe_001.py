"""Discovery-only evaluations of exact full-source Fourier first variations.
No physical root, certified interval, spectrum-lock iteration or finite-output
replacement is claimed. A chosen single harmonic couples only two exact modes.
"""
from pathlib import Path
import mpmath as mp,json,datetime
mp.mp.dps=60
a=mp.besseljzero(1,1);b=mp.besseljzero(1,2)
J=lambda n,x:mp.besselj(n,x)
Y=lambda n,x:mp.bessely(n,x)
H=lambda n,x:J(n,x)+1j*Y(n,x)
q=lambda n:-2j*(1j)**n/(mp.pi*b*H(n,b))
f=lambda n:J(n,b)*Y(n,a)-Y(n,b)*J(n,a)
def B(n):return mp.mpc(0) if n==1 else -2*q(n)/(mp.pi*a*f(n))
A=2*q(1)*J(0,a)/J(0,b)
rows=[]
for ell in range(1,11):
 g=-2*mp.re(A*mp.conj(B(ell-1)+B(ell+1)))
 rows.append({'ell':ell,'inner_h_cos_ell_tangent_to_double_resonance':ell not in [0,2],'full_norm_derivative_formula_value':mp.nstr(mp.pi*g,35),'coefficient_value':mp.nstr(g,35)})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_NUMERICAL_DISCOVERY_ONLY','mp_dps':mp.mp.dps,'a':mp.nstr(a,50),'b':mp.nstr(b,50),'A':str(A),'rows':rows,'formula':'Eprime(cos(l theta),0)=-2*pi*Re[A*conj(B_(l-1)+B_(l+1))]; E=integral full outer |q-P_Nq|^2 ds','no_interval_or_nonlinear_certificate':True}
p=Path(__file__).with_name('COORDINATOR_SOURCE_GRADIENT_PROBE_001.json')
with p.open('x',encoding='utf-8') as s:json.dump(out,s,indent=2);s.write('\n')
print(json.dumps(out))
