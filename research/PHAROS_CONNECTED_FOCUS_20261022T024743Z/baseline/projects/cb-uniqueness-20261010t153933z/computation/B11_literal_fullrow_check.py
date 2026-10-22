"""B11 supporting exact algebra checks; no field or geometry realization.

Framed question: do the written W5 PDE/both walls, F4 projection, and
all new degree6/7/8 wall templates and inverse matrices agree with
the general finite recurrence? Run only via pharos compute default.
The manuscript contains the proof and does not rely on rerunning this.
"""
import json
from pathlib import Path
import sympy as s

t,X,Y,r=s.symbols('t X Y r', real=True)
k=s.symbols('k', real=True)
def fn(name): return s.Function(name)(t)
x,y,tau,a,b,c,d1,e,f,g,d2,u,v=[fn(n) for n in
    ['x','y','tau','a','b','c','d1','e','f','g','d2','u','v']]
R=X*X+Y*Y
K=x*x+y*y
V0=k*k+K/4
def H(n): return s.expand(((X+s.I*Y)**n-(X-s.I*Y)**n)/(2*s.I))
def C(n): return s.expand(((X+s.I*Y)**n+(X-s.I*Y)**n)/2)
def D(z): return s.diff(z,t)-tau*(-Y*s.diff(z,X)+X*s.diff(z,Y))
def lap(z): return s.diff(z,X,2)+s.diff(z,Y,2)
rho=x*X+y*Y
xi1=s.diff(x,t)-tau*y
xi2=s.diff(y,t)+tau*x
eta1=s.diff(xi1,t)-tau*xi2
eta2=s.diff(xi2,t)+tau*xi1
bg=xi1*X+xi2*Y
eg=eta1*X+eta2*Y
def Q0(z): return D(D(z))+V0*z
def Q1(z): return 2*rho*(D(D(z))+K*z/4)+2*bg*D(z)+eg*z/2
def Q2(z): return 3*rho*rho*(D(D(z))+K*z/4)+6*rho*bg*D(z)+3*rho*eg*z/2+5*bg*bg*z/4
checks=[]
def ck(name,z):
    z=s.expand(z)
    ok=z==0
    checks.append({'name':name,'pass':ok})
    if not ok: raise AssertionError(name+': '+str(z)[:1500])
    print('PASS '+name,flush=True)
def ray(z,i): return z.subs({X:1-i,Y:i})
def coeff(z,n,p): return s.Poly(s.expand(z),X,Y).coeff_monomial(X**(n-p)*Y**p)
def proj6(z): return (coeff(z,4,0)+coeff(z,4,4))/5-coeff(z,4,2)/30

FH=s.diff(u,t,2)-4*tau*tau*u
FC=-2*(2*tau*s.diff(u,t)+s.diff(tau,t)*u)
P=-(s.diff(u,t,2)+(V0-4*tau*tau)*u)/12
Q=(2*tau*s.diff(u,t)+s.diff(tau,t)*u)/6
J2=(f-b+6*a*e)*u
W2=u*H(2)
W3=-2*u*(a*C(3)+e*H(3))
W4=R*(P*H(2)+Q*C(2))+J2*C(4)+v*H(4)
Da=s.diff(a*u,t)-3*tau*e*u
De=s.diff(e*u,t)+3*tau*a*u
Ua=s.diff(a*u,t,2)-9*tau*tau*a*u-3*(2*tau*s.diff(e*u,t)+s.diff(tau,t)*e*u)
Ue=s.diff(e*u,t,2)-9*tau*tau*e*u+3*(2*tau*s.diff(a*u,t)+s.diff(tau,t)*a*u)
spc=2*(Ua+V0*a*u)+y*FH-x*FC+xi2*s.diff(u,t)+2*tau*xi1*u+(K*y+eta2)*u/4
sph=2*(Ue+V0*e*u)-x*FH-y*FC-xi1*s.diff(u,t)+2*tau*xi2*u-(K*x+eta1)*u/4
smc=-y*FH-x*FC-xi2*s.diff(u,t)+2*tau*xi1*u-(K*y+eta2)*u/4
smh=-x*FH+y*FC-xi1*s.diff(u,t)-2*tau*xi2*u-(K*x+eta1)*u/4
P5=R*(spc*C(3)+sph*H(3))/16+R*R*(smc*C(1)+smh*H(1))/24
T1=2*((-c+3*e*b-3*a**3)*u-a*P)
T2w=2*((-g-3*a*f-3*e**3)*u-e*P)
W50=P5+(T1-ray(P5,0))*C(5)+(-ray(P5,1)-T2w)*H(5)
W5=W50-4*v*(a*C(5)+e*H(5))
ck('W5 all four source coefficients',lap(P5)+Q0(W3)+Q1(W2))
ck('W5 actual first ray',ray(W5,0)-T1+4*a*v)
ck('W5 actual second ray',ray(W5,1)+T2w+4*e*v)
Z1=sph/2-smh/6-5*T2w
Z2=5*T1-spc/2-smc/6
ck('W5 first normal derivative',ray(s.diff(W50,Y),0)-Z1)
ck('W5 second normal derivative',ray(s.diff(W50,X),1)-Z2)

W40=W4-v*H(4)
VJ=s.diff(J2,t,2)+(V0-16*tau*tau)*J2
Zop=x*Ua-y*Ue+xi1*Da-xi2*De+((K*x+eta1)*a-(K*y+eta2)*e)*u/4
G=x*y*FH+(x*xi2+y*xi1)*s.diff(u,t)+7*tau*(x*xi1-y*xi2)*u+K*x*y*u/4+(x*eta2+y*eta1)*u/4+5*xi1*xi2*u/12+s.Rational(7,2)*(2*tau*s.diff(u,t)+s.diff(tau,t)*u)*(x*x-y*y)
ck('F4 entire Q0 projection',proj6(-Q0(W40))+3*VJ/5)
ck('F4 entire Q1 projection',proj6(-Q1(W3))-6*Zop/5)
ck('F4 entire Q2 projection',proj6(-Q2(W2))-2*G/5)

# Universal wall templates: all polynomial coefficients remain independent.
A6,A7,B6,B7=s.symbols('A6 A7 B6 B7')
fc1=a*r**2+b*r**3+c*r**4+d1*r**5+A6*r**6+A7*r**7
fc2=e*r**2+f*r**3+g*r**4+d2*r**5+B6*r**6+B7*r**7
w={j:list(s.symbols('w'+str(j)+'_0:'+str(j+1))) for j in range(3,8)}
w[2]=[0,2*u,0]
def wc(j,p): return w[j][p]
def direct_wall(l,wall):
    out=0
    ff=fc1 if wall==1 else fc2
    for j in range(2,l):
        for q in range(1,min(j,l-j)+1):
            ww=wc(j,q) if wall==1 else (-1)**q*wc(j,j-q)
            out+=ww*s.expand(ff**q).coeff(r,l-j+q)
    return out
w30,w31,w32,w33=w[3]
w40,w41,w42,w43,w44=w[4]
w50,w51,w52,w53,w54,w55=w[5]
w60,w61,w62,w63,w64,w65,w66=w[6]
w70,w71,w72,w73,w74,w75,w76,w77=w[7]
wall={
(1,6):2*d1*u+c*w31+2*a*b*w32+a**3*w33+b*w41+a*a*w42+a*w51,
(2,6):-2*d2*u-g*w32+2*e*f*w31-e**3*w30-f*w43+e*e*w42-e*w54,
(1,7):2*A6*u+d1*w31+(2*a*c+b*b)*w32+3*a*a*b*w33+c*w41+2*a*b*w42+a**3*w43+b*w51+a*a*w52+a*w61,
(2,7):-2*B6*u-d2*w32+(2*e*g+f*f)*w31-3*e*e*f*w30-g*w43+2*e*f*w42-e**3*w41-f*w54+e*e*w53-e*w65,
(1,8):2*A7*u+A6*w31+(2*a*d1+2*b*c)*w32+(3*a*a*c+3*a*b*b)*w33+d1*w41+(2*a*c+b*b)*w42+3*a*a*b*w43+a**4*w44+c*w51+2*a*b*w52+a**3*w53+b*w61+a*a*w62+a*w71,
(2,8):-2*B7*u-B6*w32+(2*e*d2+2*f*g)*w31-(3*e*e*g+3*e*f*f)*w30-d2*w43+(2*e*g+f*f)*w42-3*e*e*f*w41+e**4*w40-g*w54+2*e*f*w53-e**3*w52-f*w65+e*e*w64-e*w76}
for (wall_id,l),value in wall.items():
    ck('full wall '+str(wall_id)+' target degree '+str(l),value-direct_wall(l,wall_id))

subs={wc(j,p):coeff(pol,j,p) for j,pol in [(3,W3),(4,W40),(5,W50)] for p in range(j+1)}
Sigma=2*(d1-d2)*u+12*(a*a*b-e*e*f)*u-6*(e*c+a*g)*u+2*a*e*(a*a+e*e)*u+2*P*(b-f)-6*J2*(a*a+e*e)+a*Z1-e*Z2
ck('F4 complete wall difference',(wall[(1,6)]+wall[(2,6)]).subs(subs)-Sigma)

for l,den in [(6,(20,640,23040)),(7,(24,960,46080))]:
    z=s.symbols('z0:'+str(l-1))
    F=sum(z[p]*X**(l-2-p)*Y**p for p in range(l-1))
    inv=R*F/den[0]-R**2*lap(F)/den[1]+R**3*lap(lap(F))/den[2]
    ck('complete harmonic-free inverse degree '+str(l),lap(inv)-F)
z=s.symbols('v0:9')
V=sum(z[p]*X**(8-p)*Y**p for p in range(9))
F=lap(V)
pi8=(coeff(F,6,0)-coeff(F,6,6))/7+(coeff(F,6,4)-coeff(F,6,2))/105
ck('entire Pi8 projection',pi8-8*(z[0]-z[8]))

alpha,beta,bb=[fn(n) for n in ['alpha','beta4','b42']]
B=s.Matrix([[alpha,0],[bb,beta]])
erow=s.Matrix([[0,1]])
for i in range(3): erow=erow.diff(t)+erow*B
cr=s.diff(bb,t,2)+(2*alpha+beta)*s.diff(bb,t)+(s.diff(alpha,t)+2*s.diff(beta,t)+alpha*alpha+alpha*beta+beta*beta)*bb
tr=s.diff(beta,t,2)+3*beta*s.diff(beta,t)+beta**3
ck('full derivative-matrix third row lower entry',erow[0]-cr)
ck('full derivative-matrix third row diagonal entry',erow[1]-tr)
out={'status':'computational evidence only; AUTHOR_UNVERIFIED',
     'all_pass':all(c['pass'] for c in checks),'checks':checks,
     'scope':'Exact universal polynomial checks, not physical realization or theorem verification.'}
dest=Path(__file__).with_suffix('.json')
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2),flush=True)
