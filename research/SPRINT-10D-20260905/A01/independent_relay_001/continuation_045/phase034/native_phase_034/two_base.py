import math, cmath, json
from pathlib import Path
from probe import hseq, leg
p=Path(__file__).resolve().parent

def gauss(n):
    xs=[]
    for i in range(1,n+1):
        x=math.cos(math.pi*(i-.25)/(n+.5))
        for _ in range(20):
            P,D=leg(x,n);dx=P[n]/D[n];x-=dx
            if abs(dx)<2e-15:break
        xs.append(x)
    return sorted(xs)

def solve(A,b):
    n=len(b);A=[list(row)+[v] for row,v in zip(A,b)]
    for j in range(n):
        v=max(range(j,n),key=lambda i:abs(A[i][j]));A[j],A[v]=A[v],A[j]
        d=A[j][j]
        if abs(d)<1e-15:raise ValueError('singular numerical pivot')
        for k in range(j,n+1):A[j][k]/=d
        for i in range(j+1,n):
            v=A[i][j]
            for k in range(j,n+1):A[i][k]-=v*A[j][k]
    x=[0j]*n
    for j in range(n-1,-1,-1):x[j]=A[j][-1]-sum(A[j][k]*x[k] for k in range(j+1,n))
    return x

class Pair:
    def __init__(self,a,c,N):
        self.a=a;self.c=c;self.N=N;self.ha=hseq(a,N+1)
        nodes=gauss(N+1);A=[];b=[]
        for zc in [-c,c]:
            for mu in nodes:
                rho=a*math.sqrt(1-mu*mu);z=zc+a*mu
                row=[]
                for cc in [-c,c]:
                    r=math.hypot(rho,z-cc);m=(z-cc)/r
                    h=hseq(r,N);P,_=leg(m,N)
                    row.extend(h[l]/self.ha[l]*P[l] for l in range(N+1))
                A.append(row);b.append(-cmath.exp(1j*z))
        self.co=solve(A,b)
    def eval(self,rho,z):
        u=cmath.exp(1j*z);urho=0j;uz=1j*u
        for i,cc in enumerate([-self.c,self.c]):
            r=math.hypot(rho,z-cc);m=(z-cc)/r
            h=hseq(r,self.N+1);P,D=leg(m,self.N)
            for l in range(self.N+1):
                co=self.co[i*(self.N+1)+l]/self.ha[l]
                u+=co*h[l]*P[l]
                radial=co*(l/r*h[l]-h[l+1])*P[l]
                angular=co*h[l]*D[l]
                urho+=rho/r*radial-m*rho/(r*r)*angular
                uz+=m*radial+(1-m*m)/r*angular
        return u,urho,uz
    def residual(self):
        worst=0.
        for cc in [-self.c,self.c]:
            for q in range(161):
                mu=-1+2*q/160
                u,_,_=self.eval(self.a*math.sqrt(1-mu*mu),cc+self.a*mu)
                worst=max(worst,abs(u))
        return worst

def rootfield(pair,rho,z):
    for i in range(20):
        u,ux,uy=pair.eval(rho,z);det=ux.real*uy.imag-ux.imag*uy.real
        if abs(det)<1e-12:return None
        dx=(u.real*uy.imag-u.imag*uy.real)/det
        dy=(ux.real*u.imag-ux.imag*u.real)/det
        if abs(dx)+abs(dy)>5:return None
        rho-=dx;z-=dy
        if rho<.02 or min(math.hypot(rho,z-c) for c in [-pair.c,pair.c])<=pair.a+1e-4:return None
        if abs(dx)+abs(dy)<1e-10:
            u,ux,uy=pair.eval(rho,z)
            return {'rho':rho,'z':z,'absU':abs(u),'Jac':ux.real*uy.imag-ux.imag*uy.real}
    return None

if __name__=='__main__':
    out=[]
    for a,c in [(1,1.2),(1,1.6),(2,2.5),(2,3),(3,3.5),(3,4.5),(4,5),(5,6),(5,8)]:
        pair=Pair(a,c,20);best=(1e9,0,0);neg=(1e9,0,0)
        for ix in range(1,41):
            rho=ix*.2
            for iy in range(-45,46):
                z=iy*.2
                if min(math.hypot(rho,z-cc) for cc in [-c,c])<=a+.08:continue
                u,ux,uy=pair.eval(rho,z)
                if abs(u)<best[0]:best=(abs(u),rho,z)
                J=(u.conjugate()*uy).imag
                if J<neg[0]:neg=(J,rho,z)
        root=rootfield(pair,*best[1:]);entry={'a':a,'c':c,'N':20,'boundary_residual':pair.residual(),'minimum':best,'minimum_Jz':neg,'root':root}
        out.append(entry);print(entry,flush=True)
    (p/'two.json').write_bytes(json.dumps({'status':'unverified collocation for genuine two-ball boundary problem, NOT an exact field certificate','tests':out},indent=2).encode())
