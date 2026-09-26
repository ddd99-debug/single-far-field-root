from fractions import Fraction as F
import json

# Tiny exact polynomial algebra in independent a,b,s,c. No external package.
def add(p,q):
    r=dict(p)
    for k,v in q.items():
        r[k]=r.get(k,F(0))+v
        if r[k]==0: del r[k]
    return r
def scale(p,c): return {k:v*c for k,v in p.items() if v*c}
def mul(p,q):
    r={}
    for a,c in p.items():
        for b,d in q.items():
            k=tuple(x+y for x,y in zip(a,b))
            r[k]=r.get(k,F(0))+c*d
    return {k:v for k,v in r.items() if v}
def var(j):
    e=[0]*4;e[j]=1
    return {tuple(e):F(1)}
a,b,s,c=(var(j) for j in range(4))
# At b=a+n*pi remove the common factor (-1)^n*exp(i*a).
# Numerator = (s-a*c)*(b+i) - (s-b*c)*(a+i).
left=add(s,scale(mul(a,c),-1))
right=add(s,scale(mul(b,c),-1))
real=add(mul(left,b),scale(mul(right,a),-1))
imag=add(left,scale(right,-1))
gap=add(b,scale(a,-1))
assert real==mul(gap,s)
assert imag==mul(gap,c)
# Multiply by exp(i*a)=c+i*s.
out_real=add(mul(c,real),scale(mul(s,imag),-1))
out_imag=add(mul(c,imag),mul(s,real))
assert out_real=={}
assert out_imag==mul(gap,add(mul(s,s),mul(c,c)))
# After sin(a)^2+cos(a)^2=1: i*(b-a), as in PROOF (4.1).
A_norm_upper=F(1,5)
B_minus_identity_upper=A_norm_upper/F(2)
assert B_minus_identity_upper<1
print(json.dumps({
 'scope':'exact polynomial checks, not numerical scattering certification',
 'variables':['a','b','sin(a)','cos(a)'],
 'sphere_l1_resonant_numerator':'i*(-1)^n*(b-a)',
 'real_polynomial_terms':len(out_real),
 'imaginary_polynomial_identity':'(b-a)*(sin(a)^2+cos(a)^2)',
 'abstract_A_norm_upper':str(A_norm_upper),
 'abstract_factor_Neumann_bound':str(B_minus_identity_upper),
 'all_assertions_passed':True},indent=2))
