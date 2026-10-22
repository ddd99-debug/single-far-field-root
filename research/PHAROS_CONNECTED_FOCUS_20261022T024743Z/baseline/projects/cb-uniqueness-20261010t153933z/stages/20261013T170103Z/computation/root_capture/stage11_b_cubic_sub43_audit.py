"""Sub43: independent finite all-parameter arithmetic audit, DEFAULT only.

Input mathematics: frozen B04 PROOF.md equations (2.1)--(2.4).
No author script is read. No origin sampling or parameter truncation is used.
All Laurent t, eta and K powers are retained in each generated polynomial.
The Q action is implemented as two first-order D actions, and wall shifts
are coefficients of (1+i*z)^A(1-i*z)^B, not the claimed source table.
"""
from datetime import datetime, timezone
from math import factorial
from sympy.polys.fields import field
from sympy import QQ

F, n = field('n', QQ)
coerce = F.to_domain().convert
alpha = (n-2)/6

class P:
    def __init__(self, d=None):
        self.d = {a:coerce(b) for a,b in (d or {}).items() if b}
    @staticmethod
    def c(a):
        return P({(0,0,0):a})
    def __add__(self, b):
        if not isinstance(b,P): b=P.c(b)
        out=dict(self.d)
        for a,c in b.d.items():
            out[a]=out.get(a,F.zero)+c
            if not out[a]: del out[a]
        return P(out)
    __radd__=__add__
    def __neg__(self): return P({a:-c for a,c in self.d.items()})
    def __sub__(self,b): return self+(-b if isinstance(b,P) else -P.c(b))
    def __mul__(self,b):
        if not isinstance(b,P): return P({a:c*b for a,c in self.d.items()})
        out={}
        for a,c in self.d.items():
            for e,f in b.d.items():
                g=tuple(a[i]+e[i] for i in range(3))
                out[g]=out.get(g,F.zero)+c*f
                if not out[g]: del out[g]
        return P(out)
    __rmul__=__mul__
    def __truediv__(self,b): return self*(F.one/b)
    def __pow__(self,b):
        out=P.c(1)
        for _ in range(b): out=out*self
        return out
    def shift(self,dt=0,de=0,dk=0):
        return P({(a[0]+dt,a[1]+de,a[2]+dk):c for a,c in self.d.items()})
    def nabla(self):
        return P({(a[0]-1,a[1],a[2]):c*(alpha+a[0]) for a,c in self.d.items()})
    def inverse(self,b):
        assert all(coerce(a[0])-b for a in self.d)
        return P({a:c/(coerce(a[0])-b) for a,c in self.d.items()})
    def at_t(self,power):
        return P({(0,a[1],a[2]):c for a,c in self.d.items() if a[0]==power})
    def at_eta(self,power):
        return P({(a[0],0,a[2]):c for a,c in self.d.items() if a[1]==power})
    def show(self):
        return '\n'.join('  t^%s eta^%s K^%s : %s'%(*a,c) for a,c in sorted(self.d.items())) or '  0'

zero=P()
one=P.c(1)
b1=P.c(-F.one/12)+P({(1,1,0):-1})
b2=P.c(-F.one/12)+P({(1,1,0):1})

def check(label,a,b):
    err=a-b
    if err.d:
        print('FAIL',label,err.show(),flush=True)
        raise AssertionError(label)
    print('PASS',label,flush=True)

def cs(m):
    return ((1,0),(0,1),(-1,0),(0,-1))[m%4]

def choose(a,j):
    v=F.one
    for r in range(j): v=v*(a-r)/(r+1)
    return v

def wallco(j,q,h):
    A=n+(j+q)//2
    B=(j-q)//2
    return sum(((-1)**(h-v))*choose(A,v)*choose(B,h-v) for v in range(h+1))

def Dop(pair,q):
    c,s=pair
    return c.nabla()-s.shift(dt=1)*(n+q), s.nabla()+c.shift(dt=1)*(n+q)

def Qop(pair,q):
    cc,ss=Dop(Dop(pair,q),q)
    return cc+pair[0].shift(dk=1), ss+pair[1].shift(dk=1)

def walls(r,states):
    out={}
    for j,st in states.items():
        if j>=r: continue
        assert (r-j)%2==0
        h=(r-j)//2
        u1=u2=zero
        for q,(c,s) in st.items():
            d=wallco(j,q,h)
            ch,sh=cs(h)
            cq,sq=cs(q+h)
            u1=u1+(c*ch+s*sh)*d*(b1**h)
            u2=u2+(c*cq+s*sq)*d*(b2**h)
        out[j]=(u1,u2)
    return out

def step(r,states,free):
    parts={}
    for q,pair in states[r-2].items():
        cc,ss=Qop(pair,q)
        denom=(r-q)*(2*n+r+q)
        parts[q]=(-cc/denom,-ss/denom)
    wt=walls(r,states)
    u1=sum((v[0] for v in wt.values()),zero)
    u2=sum((v[1] for v in wt.values()),zero)
    er=cs(r)[0]
    row=u1-u2*er
    for q,(c,s) in parts.items(): row=row+c*(1-er*cs(q)[0])
    cnew=-u1-sum((p[0] for p in parts.values()),zero)
    state=dict(parts)
    state[r]=(cnew,free)
    return state,row,wt,parts

def build(end,z1=zero,z2=zero):
    states={0:{0:(zero,one)}}
    rows={}
    for r in range(2,end+1,2):
        free=z1 if r==2 else z2 if r==4 else zero
        st,row,wt,pt=step(r,states,free)
        states[r]=st
        rows[r]=row
    return states,rows,wt,pt

print('START_UTC',datetime.now(timezone.utc).isoformat(),flush=True)
print('FIELD Q(n); sparse keys (t,eta,K); all generated powers retained.',flush=True)
states,rows,_,_=build(4)
check('leading row R2',rows[2],zero)
z1=rows[4].inverse(F.one/3)*(-(n+3)/(n+2))
A=P({(-1,1,0):-n*(n-2)*(5*n+14)/(48*(n+1)*(n+2)),
     (1,1,1):-3*n/(2*(n+1)*(n+2)),
     (3,1,0):-3*n*(n*n+4*n+2)/(8*(n+1)*(n+2))})
check('ENTIRE first inverse state (3.1)',z1,A)
print('RECONSTRUCTED Z1\n'+z1.show(),flush=True)
states,rows,_,_=build(6,z1)
check('R4 after first inverse',rows[4],zero)
z2=rows[6].inverse(2*F.one/3)*(-(n+5)/(n+4))
T=(n+1)*(n+2)*(n+3)*(n+4)
T2=(n+1)*(n+3)*(n+4)
B=P({(-4,0,0):-n*(n-20)*(n-14)*(n-8)*(n-2)/(41472*T),
     (-2,0,1):-n*(n-8)*(n-2)/(576*T),
     (0,0,2):-54*n/(1728*T),
     (0,0,0):n*(35*n**4+464*n**3+1558*n**2-596*n-3912)/(1728*T),
     (2,0,1):n*(2*n*n+5*n+6)/(16*T),
     (4,0,0):n**3*(3*n*n+20*n+24)/(32*T),
     (-2,2,0):n*(n-8)*(n-2)*(5*n+14)*(5*n+32)/(4608*T2),
     (0,2,1):n*(5*n*n+76*n+188)/(32*T2),
     (2,2,2):144*n/(128*T2),
     (2,2,0):-n*(59*n**4+724*n**3+3030*n*n+5312*n+3280)/(128*T2),
     (4,2,1):9*n*(5*n*n+36*n+58)/(80*T2),
     (6,2,0):9*n*(n*n+4*n+2)*(n*n+8*n+14)/(128*T2)})
check('ENTIRE second inverse state (3.2)--(3.4)',z2,B)
print('RECONSTRUCTED Z2\n'+z2.show(),flush=True)
states,rows,wt,pt=build(8,z1,z2)
check('R2 rebuilt',rows[2],zero)
check('R4 rebuilt',rows[4],zero)
check('R6 rebuilt',rows[6],zero)

W={j:(a-b).at_t(1)/n for j,(a,b) in wt.items()}
BB={q:(c*(1-cs(q)[0])).at_t(1)/n for q,(c,s) in pt.items()}
for q in BB:
    if q not in (2,6): check('zero final bulk projection tag '+str(q),BB[q],zero)

den1=27648*(n+1)*(n+3)*(n+4)*(n+5)
expected1={
 'W0':zero,
 'W2':P({(0,0,1):-(7*n-24)/coerce(3456)}),
 'W4':P({(0,0,1):(7*n*n+5*n+16)/(1152*(n+1))}),
 'W6':P({(0,0,3):(360*n+1656)/den1,
         (0,0,1):-(231*n**5+3041*n**4+15240*n**3+40902*n*n+79124*n+95040)/den1}),
 'B2':P({(0,0,3):-(360*n+1656)/den1,
         (0,0,1):(119*n**5+1913*n**4+13616*n**3+46454*n*n+76244*n+56192)/den1}),
 'B6':P({(0,0,1):-(59*n**4+1029*n**3+6378*n*n+15296*n+6648)/(3456*(n+1)*(n+3)*(n+4)*(n+7))})}
den3w=4608*(n+1)*(n+3)*(n+5)
den3b=13824*(n+1)*(n+3)*(n+7)
expected3={
 'W0':zero,
 'W2':P({(0,0,0):-(n-2)*(19*n*n-6*n+128)/coerce(1728)}),
 'W4':P({(0,0,0):(n-2)*(n+3)*(19*n*n+50*n+112)/(576*(n+1))}),
 'W6':P({(0,0,2):(432*n*n+6480*n+16416)/den3w,
         (0,0,0):-(122*n**6+1889*n**5+11557*n**4+36906*n**3+74816*n*n+115120*n+101440)/den3w}),
 'B2':zero,
 'B6':P({(0,0,2):-(1296*n*n+22032*n+75168)/den3b,
         (0,0,0):(62*n**6+1503*n**5+17017*n**4+119162*n**3+516624*n*n+1212400*n+1112832)/den3b})}
for name,value in [('W'+str(j),W[j]) for j in (0,2,4,6)]+[('B'+str(q),BB[q]) for q in (2,6)]:
    check(name+' eta^1 entire source entry',value.at_eta(1),expected1[name])
    check(name+' eta^3 entire source entry',value.at_eta(3),expected3[name])
    check(name+' contains no other residue power',value,value.at_eta(1).shift(de=1)+value.at_eta(3).shift(de=3))
    print('RECONSTRUCTED '+name+'\n'+value.show(),flush=True)
D=(n+1)*(n+3)*(n+5)*(n+7)
target=P({(0,1,1):-(311*n*n+2488*n+2312)/(864*D),
          (0,3,0):(116*n**4+1856*n**3+10095*n*n+21368*n+13580)/(96*D),
          (0,3,2):-216/(96*D)})
whole=rows[8].at_t(1)/n
check('WHOLE C_n (S1), ALL eta/t/K powers',whole,target)
check('sum of all six entries',sum(W.values(),zero)+sum(BB.values(),zero),whole)
for j,st in states.items():
    for q,pair in st.items():
        for p in pair:
            assert all((a[0]-a[1])%2==0 for a in p.d)
    support=sorted({a[1] for pair in st.values() for p in pair for a in p.d})
    print('STATE',j,'tags',sorted(st),'eta_degrees',support,flush=True)
print('PASS parity invariant of every complete state',flush=True)

# Independent exact cross-product check; no sampled real n/m values.
from sympy import symbols, expand
l,m,u,v,K=symbols('lambda mu u v K')
N=lambda x:311*x-2664
Wfun=lambda x:116*x*x-1041*x+540-216*K*K
cross=expand(Wfun(l)*N(m)-Wfun(m)*N(l))
quot=36076*l*m-309024*(l+m)+2605284+67176*K*K
assert expand(cross-(l-m)*quot)==0
positive=36076*u*v+989712*(u+v)+27110052+67176*K*K
assert expand(quot.subs({l:36+u,m:36+v})-positive)==0
print('PASS full normalized cross-product and positive shifted numerator (S3)',flush=True)
print('COMPLETE_UTC',datetime.now(timezone.utc).isoformat(),flush=True)
