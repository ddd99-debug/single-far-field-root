"""Independent exact checks of A1 coefficients, not a PDE certificate."""
from fractions import Fraction as F
from math import factorial
import json

def z(a=0,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,b): return (a[0]*b,a[1]*b)
def power(a,n):
    out=z(1)
    for _ in range(n): out=mul(out,a)
    return out
def pmul(a,b,N=2):
    out={}
    for i,ci in a.items():
        for j,cj in b.items():
            if i+j<=N: out[i+j]=add(out.get(i+j,z()),mul(ci,cj))
    return out
def pinv(a,N=2):
    assert a[0]==z(1)
    out={0:z(1)}
    for n in range(1,N+1):
        out[n]=neg(sumz(mul(a.get(j,z()),out[n-j]) for j in range(1,n+1)))
    return out
def sumz(items):
    out=z()
    for item in items: out=add(out,item)
    return out

expneg={n:scale(power(z(0,-1),n),F(1,factorial(n))) for n in range(3)}
sigma0=expneg
sigma1=pmul({1:z(0,3)},pmul(expneg,pinv({0:z(1),1:z(0,-1)})))
sigma2=pmul({2:z(F(-5,3))},pmul(expneg,pinv({0:z(1),1:z(0,-1),2:z(F(-1,3))})))
assert sigma0=={0:z(1),1:z(0,-1),2:z(F(-1,2))}
assert sigma1.get(1)==z(0,3) and sigma1.get(2)==z()
assert sigma2.get(2)==z(F(-5,3))

# Variables are x=ka and mu=d dot omega. Combine exact l=0,1,2 coefficients.
sigma={}
for radial,angular in [(sigma0,{0:F(1)}),(sigma1,{1:F(1)}),(sigma2,{0:F(-1,2),2:F(3,2)})]:
    for n,c in radial.items():
        for m,b in angular.items():
            sigma[n,m]=add(sigma.get((n,m),z()),scale(c,b))
modsq={}
for (n,m),c in sigma.items():
    for (r,s),v in sigma.items():
        if n+r<=2:
            key=(n+r,m+s)
            modsq[key]=add(modsq.get(key,z()),mul(c,conj(v)))
expected={0:F(5,3),1:F(-6),2:F(4)}
for m in range(5): assert modsq.get((2,m),z())==z(expected.get(m,F(0)))
force_coefficient_over_pi=sum(expected[m]*F(4,m+2) for m in expected if (m+1)%2==0)
assert force_coefficient_over_pi == -8
gradient_pressure_coefficient_over_pi=F(6)*F(4,3)
assert gradient_pressure_coefficient_over_pi == 8

# Exact boundary algebra for p=1; gauge rotation covers every unit-modulus p.
directions=[(F(0),F(0),F(1)),(F(3,5),F(4,5),F(0)),(F(3,5),F(0),F(4,5))]
qs=[z(1,2),z(-2,3),z(0,1)]
k=F(2); nu=(F(0),F(0),F(1))
boundary_cases=0
for d in directions:
    assert sum(t*t for t in d)==1
    for q in qs:
        grad=[add(scale(q,nu[i]),z(0,-k*d[i])) for i in range(3)]
        gradnorm=sum(mul(v,conj(v))[0] for v in grad)
        qnorm=mul(q,conj(q))[0]
        tensor_normal=[2*mul(grad[i],conj(grad[2]))[0]-(gradnorm-k*k)*nu[i] for i in range(3)]
        expected_normal=[qnorm*nu[i]+2*k*k*d[2]*d[i]-2*k*q[1]*d[i] for i in range(3)]
        assert tensor_normal==expected_normal
        boundary_cases+=1

print(json.dumps({
 "status":"EXACT_CHECKS_PASS",
 "scope":"Independent coefficient/sign algebra; full operator proof reviewed separately",
 "free_sphere_sigma":"1+i*x*(3*mu-1)+x^2*(1/3-5*mu^2/2)+higher orders",
 "free_sphere_abs_sigma_squared_x2":{"constant":"5/3","mu":"-6","mu_squared":"4"},
 "free_sphere_directional_pressure_x2_over_pi":str(force_coefficient_over_pi),
 "local_gradient_pressure_coefficient_over_pi":str(gradient_pressure_coefficient_over_pi),
 "boundary_tensor_exact_cases":boundary_cases,
 "physical_same_data_pair":False,
 "not_a_numerical_PDE_certificate":True
},indent=2))
