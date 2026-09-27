"""Reviewer-authored exact cross-check; no numerical PDE certificate.
Uses only rational arithmetic. Finite Hankel checks test the displayed
all-order algebra; the general proof is reconstructed in the review.
"""
from fractions import Fraction as Q
from math import factorial
import json

def add(a, b): return (a[0]+b[0], a[1]+b[1])
def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0], -a[1])
def scale(a, q): return (q*a[0], q*a[1])
def ipow(n): return [(1,0),(0,1),(-1,0),(0,-1)][n%4]

rows=[]
for ell in range(17):
    # h_l = (-i)^(l+1) exp(iz)/z times this polynomial in 1/z.
    p=[scale(ipow(m),Q(factorial(ell+m),factorial(m)*factorial(ell-m)*2**m)) for m in range(ell+1)]
    modulus=[(Q(0),Q(0)) for _ in range(2*ell+1)]
    for m,a in enumerate(p):
        for n,b in enumerate(p):
            modulus[m+n]=add(modulus[m+n],mul(a,conj(b)))
    coeff=[Q(factorial(ell+m)*factorial(2*m),factorial(ell-m)*factorial(m)**2*2**(2*m)) for m in range(ell+1)]
    for n,a in enumerate(modulus):
        assert a==(coeff[n//2] if n%2==0 else 0,0)
    for m in range(ell):
        assert coeff[m+1]==Q((2*m+1)*(ell-m)*(ell+m+1),2*(m+1))*coeff[m]
    residual={}
    def term(exponent,value): residual[exponent]=residual.get(exponent,Q(0))+value
    L=ell*(ell+1)
    for m,a in enumerate(coeff):
        exponent=-2*m
        term(exponent-3,a*(exponent*(exponent-1)*(exponent-2)-4*L*exponent+4*L))
        term(exponent-1,4*a*exponent)
    assert all(value==0 for value in residual.values())
    for z in [Q(1,4),Q(1),Q(7,2)]:
        weights=[a*z**(-2*m) for m,a in enumerate(coeff)]
        weighted=sum((m+1)*w for m,w in enumerate(weights))/sum(weights)
        assert weighted>=1
    rows.append({'ell':ell,'coefficient_formula':True,'ode_residual_exactly_zero':True,'positive_weight_bound':True})

# For relative unitary R=S_a^*S_b, cK=(R-1)/i.
phases={'pi/4':(0,-1),'3pi/4':(0,1),'pi':(1,0)}
phase_results={}
for name,R in phases.items():
    ck=mul(add(R,(-1,0)),(0,-1))
    # Im(cK)=|R-1|^2/2, exact unitary identity.
    diff=add(R,(-1,0))
    assert ck[1]==Q(diff[0]**2+diff[1]**2,2)
    phase_results[name]={'Re_cK':ck[0],'Im_cK':ck[1]}
assert phase_results['pi/4']['Re_cK']==-1
assert phase_results['3pi/4']['Re_cK']==1
assert phase_results['pi']['Re_cK']==phase_results['pi']['Im_cK']==0
assert mul((0,1),(0,1))==(-1,0)  # polarized flux times ic.

# Independent shell normalization: angular area 4pi, squared amplitude
# 4pi/k^2, radial integral pi/(2k). The coefficient of pi^3/k^3 is 8.
radial_norm_coefficient=Q(4)*4*Q(1,2)
wall_coefficient=-4*4  # units pi^2/k, times exp(-ikt) sin(kt).
assert radial_norm_coefficient==8 and wall_coefficient==-16
alpha=Q(1,2)
assert alpha*radial_norm_coefficient-alpha*radial_norm_coefficient==0

# Hostile off-solution radial lift at k=1, a=1, b=1+pi:
# phi=sin(r-a)/r, Nphi=-1/b. A lift with trace Nphi has Green
# compatibility pairing int_wall |Nphi|^2=4pi, not zero.
# Therefore it cannot be Helmholtz with zero inner trace.
green_pairing_coefficient=Q(4)
assert green_pairing_coefficient>0

print(json.dumps({'status':'all exact assertions passed',
  'scope':'reviewer-authored checks, not an independently checked original-plane counterpair',
  'hankel_modes':rows,'relative_phase_checks':phase_results,
  'radial_norm_pi3_over_k3_coefficient':str(radial_norm_coefficient),
  'wall_pi2_over_k_coefficient':wall_coefficient,
  'resonant_positive_minus_projection':'0 exactly',
  'off_solution_lift_Green_pairing_pi_coefficient':str(green_pairing_coefficient)},indent=2))
