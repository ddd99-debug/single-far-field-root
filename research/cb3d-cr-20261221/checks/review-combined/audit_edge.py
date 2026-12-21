"""Independent symbolic checks. No external code or files used."""
import sympy as s
from math import comb
from functools import lru_cache
from collections import defaultdict
B,X,y=s.symbols("B X y")
R=s.Rational
cs=s.symbols('A:10')
ds=s.symbols('L:10')
hs={i:s.symbols('H%d_0:10'%i) for i in (6,7,8,9)}
families=(cs,ds,*hs.values())
shift={a:b for f in families for a,b in zip(f,f[1:])}
def diff(p):return s.expand(sum(s.diff(p,v)*shift[v] for v in p.free_symbols if v in shift))
def angular(p):return diff(diff(p))+p/4
def solve(start,end,beta,V,H,inputs):
    coeff=defaultdict(lambda:s.S.Zero)
    partial={}
    @lru_cache(None)
    def trace_factor(n,j,m):
        if n==0:return int(m==0)
        u=j>0
        return sum((-1 if u and k>1 else 1)*a*trace_factor(n-1,j-int(u),m-k) for k,a in H.items() if m>=k)
    for m in range(start,end+1):
        for j in range(2,m+1,2):
            t=(m-j+2)*(m-j+1)*coeff[m,j-2]+beta*coeff[m-2,j-2]
            t+=V(sum((-1)**k*(k+1)*coeff[m-2-k,j-2] for k in range(m-j+1)))
            coeff[m,j]=-s.expand(t)/(j*(j-1))
        tr=s.expand(sum(v*trace_factor(n,j,m) for (n,j),v in coeff.items() if v!=0))
        haf={j:comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2)}
        val=sum(haf.values())
        if val:c=-tr/val
        else:
            partial[m]=tr
            c=inputs.get(m,0)
        for j,x in haf.items():coeff[m,j]+=x*c
    return partial, coeff
H={1:1,3:R(1,2),4:-R(1,48),5:B/30,**{k:v[0] for k,v in hs.items()}}
A,A1,A2,A3,A4=cs[:5]
H6,H7,H8,H9=[hs[i][0] for i in hs]
K=H7-2*H6
t,cn=solve(2,10,B,angular,H,{2:A,6:ds[0]})
assert t[2]==t[6]==0
assert s.expand(cn[4,0].subs({A:R(1,2),A2:0})-R(1,4)+(B+R(1,4))/24)==0
expected=A*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)
expected+=A2*(R(1,48)-R(158,945)*B+R(4,567)*B**2)+A4*(R(1,405)+R(2,567)*B)
expected+=A*(4*H9+H6/18-(1+4*B)*H7/9)+(2*A*diff(diff(K))+4*A1*diff(K)-4*A2*K)/9-R(128,105)*B*ds[0]
print("T2, T6 and T4 discrepancy",t[2],t[6],s.expand(t[10]-expected))
assert s.expand(t[10]-expected)==0
p=1+2*y+2*(y**3/2-y**4/48+B*y**5/30)+2*y**2
v=(y-y**3/2+y**4/48-B*y**5/30)*s.series(p**(-R(1,2)),y,0,6).removeO()
vp=[s.S.One]
for i in range(5):vp.append(s.series(vp[-1]*v,y,0,6).removeO())
p5=vp[1]+vp[2]+R(11,6)*vp[3]+R(95,24)*vp[4]+(B/15+R(1189,120))*vp[5]
print("T9 discrepancy",s.expand(s.series(s.log(p)/2,y,0,6).removeO()-p5))
assert s.expand(s.series(s.log(p)/2,y,0,6).removeO()-p5)==0
m=s.symbols("m",positive=True)
print("T3 multiplier (w/o sign, in scaled variables)", s.factor(m*(B/120-(B+X)/(8*(m+1)*(m+3))+3*X/(24*(m+1)*(m+3)))))

H0={1:1,3:R(1,2),4:-R(1,48),7:R(119,2880),9:R(127,69120)}
U,V=solve(2,10,0,lambda p:p*(X+R(1,4)),H0,{2:1})
J,L=solve(6,14,0,lambda p:p*(X+R(1,4)),H0,{6:1})
assert U[10]==(X**2+X).expand()/405 and J[10]==0
print("32T10, 128T14",U[10],J[14])
assert J[14]==R(64,9009)+R(244,45045)*X-R(4,1287)*X**2
h=R(8,3)
const=(4*h+2)*R(17,9)-2*(h+3)+R(2,3)
print("M.6 constant",const)
assert const==R(358,27)
