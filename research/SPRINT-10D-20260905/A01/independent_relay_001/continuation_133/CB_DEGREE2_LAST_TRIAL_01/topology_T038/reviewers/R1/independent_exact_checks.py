"""R1 independent finite algebra. Standard library only; no floating arithmetic.
No packet exact_checks code or returns are read or executed.
"""
from fractions import Fraction as Q
import json, pathlib, datetime

class Ring:
    def __init__(self, names):
        self.names=names.split(); self.n=len(self.names)
        self.ipos=self.names.index('I') if 'I' in self.names else None
    def c(self,x): return Poly(self,{(0,)*self.n:Q(x)})
    def vars(self):
        return [Poly(self,{tuple(int(k==i) for k in range(self.n)):Q(1)}) for i in range(self.n)]

class Poly:
    def __init__(self,r,d): self.r=r; self.d={e:Q(c) for e,c in d.items() if c}
    def co(self,x): return x if isinstance(x,Poly) else self.r.c(x)
    def __add__(self,x):
        x=self.co(x); d=dict(self.d)
        for e,c in x.d.items(): d[e]=d.get(e,0)+c
        return Poly(self.r,d)
    __radd__=__add__
    def __neg__(self): return Poly(self.r,{e:-c for e,c in self.d.items()})
    def __sub__(self,x): return self+-self.co(x)
    def __rsub__(self,x): return self.co(x)+-self
    def __mul__(self,x):
        x=self.co(x); d={}
        for e,c in self.d.items():
            for f,b in x.d.items():
                g=[a+b for a,b in zip(e,f)]; v=c*b
                if self.r.ipos is not None:
                    k=self.r.ipos; v*=(-1)**(g[k]//2); g[k]%=2
                g=tuple(g); d[g]=d.get(g,0)+v
        return Poly(self.r,d)
    __rmul__=__mul__
    def __pow__(self,n):
        ans=self.r.c(1)
        for _ in range(n): ans=ans*self
        return ans
    def low(self,name,n):
        k=self.r.names.index(name)
        return Poly(self.r,{e:c for e,c in self.d.items() if e[k]<=n})
    def deriv(self,name):
        k=self.r.names.index(name); d={}
        for e,c in self.d.items():
            if e[k]:
                g=list(e); g[k]-=1; d[tuple(g)]=c*e[k]
        return Poly(self.r,d)
    def display(self):
        return [{'powers':dict(zip(self.r.names,e)),'coefficient':str(c)} for e,c in sorted(self.d.items())]

records=[]
def identity(label,p):
    ok=not p.d
    records.append({'check':label,'pass':ok,'residual_terms':p.display()})
    print(json.dumps(records[-1]))
    assert ok,label
def bound(label,left,right):
    ok=left<right
    records.append({'check':label,'pass':ok,'left':str(left),'right':str(right)})
    print(json.dumps(records[-1]))
    assert ok,label

r=Ring('j v u I'); j,v,u,I=r.vars(); q=j*(j+1)
D1=v*v+I*v*u+q*u*u
identity('E1 neighboring numerator',j*(v+I*(j+1)*u)+(j+1)*(v-I*j*u)-(2*j+1)*v)
Qp=1-(2*j+3)*(j+1)*u*u+I*(2*j+3)*v*u
Qm=1-j*(2*j-1)*u*u-I*(2*j-1)*v*u
D2=1+4*I*v*u+((4*q-3)*v*v-(4*q+3))*u*u+I*(4*q-3)*v*u**3+q*(4*q-3)*u**4
N=1+I*v*u+q*(v*v-Q(5,2))*u*u+I*q*v*u**3+q*q*u**4
identity('A003 exact D2=Qplus Qminus',D2-Qp*Qm)
den=2*(2*j+1)*(2*j-1)*(2*j+3)
cm=3*j*(j-1)*(2*j+3); cz=2*q*(2*j+1); cp=3*(j+1)*(j+2)*(2*j-1)
identity('A003 exact Gaunt N/D2',cm*Qp+cz*D2+cp*Qm-den*N)
identity('Gaunt weights sum to one',cm+cz+cp-den)
targets1=[1,q+1,2*q+1,q*q+3*q+1]
for k,t in enumerate(targets1,1):
    identity('E1 signed c-shift moment '+str(k),j*(-j)**k+(j+1)*(j+1)**k-(2*j+1)*t)
targets2=[r.c(3),3*q+9,24*q+27,12*q*q+123*q+81]
for k,t in enumerate(targets2,1):
    identity('E2 signed c-shift moment '+str(k),cm*(1-2*j)**k+cp*(2*j+3)**k-den*t)

r=Ring('lam eta u I'); la,eta,u,I=r.vars(); v=1-la*u+eta*u*u
D1=v*v+I*v*u+2*la*u
D2=1+4*I*v*u+8*la*(v*v-1)*u-3*(v*v+1)*u*u+8*I*la*v*u*u-3*I*v*u**3+16*la*la*u*u-6*la*u**3
N=1+I*v*u+2*la*(v*v-Q(5,2))*u+2*I*la*v*u*u+4*la*la*u*u
h1=1+I*u; h2=1+3*I*u-3*u*u
num=N*h1*D1-3*v*h2*D2+2*h2*D2*h1*D1
den=h2*D2*h1*D1
coef=-12+9*I*la+3*la*la+3*eta
identity('F numerator after removing u0,u1,u2', (num-coef*u*u*den).low('u',2))
identity('eta=B gives claimed Phi/5',(-12+9*I*la+3*la*la+3*(I*la-la*la*Q(1,2)))-(-12+12*I*la+Q(3,2)*la*la))

r=Ring('a b p I'); a,b,p,I=r.vars()
Qa=a*a+3*I*a-3; Qb=b*b+3*I*b-3
N0=2*I*(a+b)*(a*b-6)-3*(a*a+b*b)-11*a*b+12
identity('K0 exact source numerator',Qa*Qb-(a*b+3)*(a+I)*(b+I)-N0)

# Exact angular product identity, treating f,f',f'' as independent jets.
r=Ring('x f g h'); x,f,g,h=r.vars()
T0=Q(15,2)*(1+x)**2
Lf=-(1-x*x)*h*Q(1,2)+x*g
L_fT=-(1-x*x)*Q(1,2)*(h*T0+2*g*T0.deriv('x')+f*T0.deriv('x').deriv('x'))+x*(g*T0+f*T0.deriv('x'))
rhs=Q(15,2)*((1+x)**2*(f*Lf-2*(1-x)*f*g)+f*f*(1+x)*(3*x-1))
identity('B002 angular product with L=-Delta/2',f*L_fT-rhs)

# Exact noncommuting words acting on Q: f,S,L are not commuted.
def wadd(*ws):
    d={}
    for w in ws:
        for k,c in w.items():d[k]=d.get(k,0)+c
    return {k:c for k,c in d.items() if c.d}
def scale(w,c):return {k:v*c for k,v in w.items() if (v*c).d}
def pref(w,k):return {k+t:c for t,c in w.items()}
r=Ring('u I'); u,I=r.vars(); one=r.c(1); base={'':one}
def T(w):return wadd(scale(w,I-u),pref(w,'S'))
def Dtwo(w):return wadd(scale(T(w),-2*u),scale(w,-1),scale(pref(w,'L'),u*u))
b1=scale(pref(base,'f'),-1)
b2=wadd(pref(T(pref(base,'f')),'f'),scale(pref(base,'ff'),u))
b3=wadd(scale(pref(T(b2),'f'),-1),scale(pref(Dtwo(b1),'ff'),Q(-1,2)),scale(pref(base,'fff'),Q(1,6)-u*u),scale(pref(base,'fffL'),-u*u*Q(1,6)))
expected={'fff':one*Q(2,3),'ffSf':-I,'fSff':-I,'fSfSf':-one,'ffLf':u*u*Q(1,2),'fffL':-u*u*Q(1,6)}
diff=wadd(b3,scale(expected,-1))
records.append({'check':'C002 noncommuting full cubic identity','pass':not diff,'residual':{k:v.display() for k,v in diff.items()}})
print(json.dumps(records[-1])); assert not diff

# Pole-free Cauchy disk: explicit rational majorants, lambda<=36.
rho=Q(1,10000); w=36*rho+684*rho*rho; vm=1+w
bound('complex disk |w0|',w,Q(3607,1000000))
d1=2*w+w*w+vm*rho+72*rho
d2=4*vm*rho+288*(2*w+w*w)*rho+3*(vm*vm+1)*rho*rho+288*vm*rho*rho+3*vm*rho**3+20736*rho*rho+216*rho**3
nm=1+vm*rho+72*(2*w+w*w+Q(3,2))*rho+72*vm*rho*rho+5184*rho*rho
bound('complex disk |D1-1|',d1,Q(15,1000))
bound('complex disk |D2-1|',d2,Q(1,1000))
bound('complex disk |N|',nm,Q(103,100))
bound('complex disk |F|',nm/((1-3*rho-3*rho*rho)*(1-d2))+3*vm/((1-rho)*(1-d1))+2,Q(7))
nw=1+144*vm+72*rho
dw=4+(576+6*rho)*vm+288*rho+3*rho*rho
bound('rational derivative |N_w|/u',nw,Q(146))
bound('rational derivative |D2_w|/u',dw,Q(583))
df=(146*rho/Q(99,100)+Q(103,100)*583*rho/Q(99,100)**2)+3*(vm*vm+72*rho)/Q(98,100)**2
bound('rational derivative |F_w|',df,Q(10))

# Exact exponential-polynomial constants and integer threshold comparisons.
r=Ring('x'); x,=r.vars(); C=Q(157985,4)*x
K36=C+2*(234+C)**2
CQ=30*(K36+50000)+800*(468*x+38)+450+30*17532*x
identity('C_Q expanded polynomial',CQ-(4816210+Q(2222279895,2)*x+Q(374388903375,4)*x*x))
bound('C_Q coefficient sum bound at x>=1',Q(4816210)+Q(2222279895,2)+Q(374388903375,4),2*10**11)
bound('C_Q<C_B/100 exponential comparison',2*10**13,3888*2**36)
bound('C_Q<10^43 from e<11/4',2*10**11*Q(11,4)**72,10**43)
bound('a>10^50 from e>8/3',10**50,497664*Q(8,3)**108)
bound('R<10^27 from e<3',110000*Q(157985,4)*3**36,10**27)
bound('old C6<125000',Q(12330,72)*3**6,125000)
bound('cubic cost<10^-8',Q(2560000,497664*3*2**28),Q(1,10**8))
bound('cubic quartic correction<1/3 using pi>3',Q(1,10**8)+Q(51,56*3),Q(1,3))
bound('quadratic plus rest<1',Q(1,800*3)+Q(1,3),1)
bound('ell norm<77 using pi<22/7',3600+225*Q(22,7)**2,77**2)
bound('all-root linear sign with pi>3',-Q(15,2)*9+1+4+4,-58)

out={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'kind':'independent exact identities and rational majorants, not a PDE numerical certificate','arithmetic':'integer and fractions.Fraction only','checks':records,'all_passed':all(r['pass'] for r in records)}
pathlib.Path(__file__).with_name('INDEPENDENT_EXACT_RETURN.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'checks':len(records),'all_passed':out['all_passed']}))
