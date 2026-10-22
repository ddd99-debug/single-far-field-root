#!/usr/bin/env python3
"""Exact symbolic verification of the four-step orthogonal jet row.
Run ONLY via pharos compute. No physical realization/root search.
Outputs stay in this computation directory. Default resource tier.
"""
import sympy as S
from pathlib import Path

out=Path(__file__).resolve().parent
n=S.symbols('n', integer=True, positive=True)
a,e,b,f,c,g,d1,d2=S.symbols('a e b f c g d1 d2')
a1,e1,b1,f1,a2,e2,b2,f2=S.symbols('a1 e1 b1 f1 a2 e2 b2 f2')
t,t1,t2,t3=S.symbols('t t1 t2 t3', nonzero=True)
x,y,x1,y1,x2,y2=S.symbols('x y x1 y1 x2 y2')
k=S.symbols('k')
l,l1=S.symbols('l l1')
der={a:a1,e:e1,b:b1,f:f1,a1:a2,e1:e2,b1:b2,f1:f2,t:t1,t1:t2,t2:t3,x:x1,y:y1,x1:x2,y1:y2}
def ds(z):
    return S.expand(sum(S.diff(z,v)*w for v,w in der.items()))

M=n+1; N=(n+1)*(n+3); K=x*x+y*y
xi1=x1-t*y; xi2=y1+t*x
eta1=x2-t1*y-2*t*y1-t*t*x
eta2=y2+t1*x+2*t*x1-t*t*y
V0=k*k+K/4
Ctau=2*t*l+t1
FH=l1+l*l-n*n*t*t
FC=-n*Ctau
p=-(FH+V0)/(4*M)
q=n*Ctau/(4*M)
B=-n*b+n*M*a*e-q
# B is reduced only after the complete first row is imposed.
B0=n*((f-b)/2+M*a*e)
Bdot=ds(B0); Bddot=ds(Bdot)
Ua=a2+2*l*a1+(l1+l*l-M*M*t*t)*a-M*(2*t*(e1+l*e)+t1*e)
Ue=e2+2*l*e1+(l1+l*l-M*M*t*t)*e+M*(2*t*(a1+l*a)+t1*a)
Da=a1+l*a-M*t*e
De=e1+l*e+M*t*a
Z=x*Ua-y*Ue+xi1*Da-xi2*De+((K*x+eta1)*a-(K*y+eta2)*e)/4
VB=Bddot+2*l*Bdot+(l1+l*l+V0-(n+2)**2*t*t)*B0

SpC=n*(Ua+V0*a)+y*FH-x*FC+xi2*l+n*t*xi1+(K*y+eta2)/4
SpH=n*(Ue+V0*e)-x*FH-y*FC-xi1*l+n*t*xi2-(K*x+eta1)/4
SmC=-y*FH-x*FC-xi2*l+n*t*xi1-(K*y+eta2)/4
SmH=-x*FH+y*FC-xi1*l-n*t*xi2-(K*x+eta1)/4
Ac=(n*n+3*n-1)/3
T1=n*(-c+M*e*b-a*p-Ac*a**3)
T2=n*(-g-M*a*f-e*p-Ac*e**3)
Z1=SpH/2-SmH/(2*M)-(n+3)*T2
Z2=(n+3)*T1-SpC/2-SmC/(2*M)
boundary=n*(d1-d2)+n*(n*n+5*n-2)*(a*a*b-e*e*f)/2-n*M*(e*c+a*g)
boundary+=n*n*M*(n-1)*a*e*(a*a+e*e)/6+n*p*(b-f)
boundary-=M*((n-2)*q*(a*a-e*e)+(n+2)*B0*(a*a+e*e))/2
boundary+=a*Z1-e*Z2

Sxy=x*xi2+y*xi1; E=x*xi1-y*xi2; Txy=x*eta2+y*eta1
G=x*y*FH+Sxy*l+(2*n+3)*t*E+K*x*y/4+Txy/4+5*xi1*xi2/12
G+=(2*n+3)*Ctau*(x*x-y*y)/2
raw=boundary/n-VB/(2*n*(n+3))+Z/(2*(n+3))+G/(2*N)

ell=-t1/(2*t)-(n+1)*(b+f)/t
ell1=ds(ell)
evaluated=S.cancel(raw.subs({l:ell,l1:ell1}, simultaneous=True))
num,den=S.fraction(evaluated)
pol=S.Poly(num,n)
(out/'evaluated_raw.txt').write_text(str(S.collect(S.expand(evaluated),n))+'\n')
print('numerator_degree',pol.degree(),'denominator',S.factor(den),flush=True)
den_factor=S.cancel(den/N)
C3=S.expand(pol.nth(3)/den_factor)
C2=S.expand(pol.nth(2)/den_factor)
C1=S.expand(pol.nth(1)/den_factor)
C0=S.expand(pol.nth(0)/den_factor)
lead=C3; const=S.expand(C2-4*lead)
rem1=S.expand(C1-3*lead-4*const)
rem0=S.expand(C0-3*const)
res1=S.expand((rem0-rem1)/2)
res3=S.expand((3*rem1-rem0)/2)
apart=lead*n+const+res1/(n+1)+res3/(n+3)
(out/'degree_partial_fractions.txt').write_text(str(apart)+'\n')
for name,value in [('LEAD',lead),('CONST',const),('RES1',res1),('RES3',res3)]:
    print(name,str(value),flush=True)
# Store a reproducible symbolic object as text; no pickles/external state.
(out/'unreduced_local_integrand.txt').write_text(str(raw)+'\n')
print('jet_zero',S.factor(evaluated.subs({a:0,e:0,b:0,f:0,c:0,g:0,a1:0,e1:0,b1:0,f1:0,a2:0,e2:0,b2:0,f2:0})),flush=True)

d=b+f; v=(f-b)/2
V=(a1*e+a*e1)/t+(a1*x-e1*y)/(2*t)+(b1-f1)/(4*t)
V+=d/t**2*(2*a*e+a*x-e*y+(b-f)/2-x*y/2)
V+=S.Rational(3,2)*(a*y+e*x)+(x*x-y*y)/2
const_comp=d1-d2+2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-d*(a*a-e*e)/2+t*(a*a1-e*e1)
const_comp-=a*e*t*t+a1*e1+t*(a1*y+e1*x)+3*d*(a*y+e*x)+d*(x*x-y*y)+t*t*x*y/2
const_comp+=d*d/t**2*(-2*a*e-a*x+e*y+v+x*y/2)
const_comp+=d/t*(-2*(a1*e+a*e1)-a1*x+e1*y+(f1-b1)/2)
const_comp+=v*t*t
l0=-t1/(2*t)
star=V0-t*t-t2/(2*t)+3*t1*t1/(4*t*t)
Jx=x2-2*t1*x1/t+(K-9*t*t-2*t2/t+3*t1*t1/t**2)*x
Jy=y2-2*t1*y1/t+(K-9*t*t-2*t2/t+3*t1*t1/t**2)*y
Gminus=x*y*(ds(l0)+l0*l0-t*t)+Sxy*l0+t*E+K*x*y/4+Txy/4+5*xi1*xi2/12
res1_comp=((f-b)/4-a*e)*star+(-a*Jx+e*Jy)/8+3*t*(a*y1+e*x1)/4-t1*(a*y+e*x)/8+Gminus/4
checks={
 'constant_compact':S.expand(const-const_comp),
 'residue_compact':S.expand(res1-res1_comp),
 'residue_sum_weighted_derivative':S.expand(res1+res3-t*ds(V)-2*d*V),
 'leading_weighted_derivative':S.expand(lead-t*ds((a*a-e*e)/2)-d*(a*a-e*e)),
 'complete_partial_fraction':S.cancel(evaluated-apart),
}
for label,val in checks.items():
    print('CHECK',label,val,flush=True)
assert all(z==0 for z in checks.values())
(out/'compact_identity_checks.txt').write_text('\n'.join(label+': '+str(val) for label,val in checks.items())+'\n')
(out/'formula_components.txt').write_text('LEAD='+str(lead)+'\nCONST='+str(const_comp)+'\nRES1='+str(res1_comp)+'\nRES_SUM_PRIMITIVE='+str(V)+'\n')
parts={'p':p,'q':q,'Bn':B0,'T1':T1,'T2':T2,'Z1':Z1,'Z2':Z2,'Sigma':boundary,
       'Fproj_normalized':-VB/(2*n*(n+3))+Z/(2*(n+3))+G/(2*N),
       'SpC':SpC,'SpH':SpH,'SmC':SmC,'SmH':SmH}
(out/'row_components.txt').write_text('\n'.join(name+'='+str(S.cancel(value.subs({l:ell,l1:ell1},simultaneous=True))) for name,value in parts.items())+'\n')
