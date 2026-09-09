"""Exploratory axisymmetric multipole collocation, no certificate.

Two disjoint sound-soft spheres, radius a, centers (0,0,+/-c), k=1,
coefficient-one plane exp(i*z). Finite-order results only guide exact tests.
"""
import cmath
import json
import math
from sphere_probe_v1 import hankel


def legendre(mu, n):
    p=[1.0,mu]
    for l in range(1,n):
        p.append(((2*l+1)*mu*p[-1]-l*p[-2])/(l+1))
    return p[:n+1]


def solve(mat, rhs):
    aa=[list(row)+[b] for row,b in zip(mat,rhs)]
    n=len(aa)
    for i in range(n):
        q=max(range(i,n),key=lambda j:abs(aa[j][i]))
        aa[i],aa[q]=aa[q],aa[i]
        v=aa[i][i]
        for s in range(i,n+1):
            aa[i][s]/=v
        for j in range(i+1,n):
            v=aa[j][i]
            for s in range(i+1,n+1):
                aa[j][s]-=v*aa[i][s]
    out=[0j]*n
    for i in reversed(range(n)):
        out[i]=aa[i][-1]-sum(aa[i][s]*out[s] for s in range(i+1,n))
    return out


class Pair:
    def basis(self,rho,z):
        out=[]
        for cen in (-self.c,self.c):
            r=math.hypot(rho,z-cen)
            ps=legendre((z-cen)/r,self.n)
            hs=hankel(r,self.n)
            out.extend(h*p/ha for h,p,ha in zip(hs,ps,self.ha))
        return out

    def __init__(self,a,c,n=22):
        self.a,self.c,self.n=a,c,n
        self.ha=hankel(a,n)
        mat=[]; rhs=[]
        for cen in (-c,c):
            for j in range(n+1):
                t=math.pi*(j+0.5)/(n+1)
                rho,z=a*math.sin(t),cen+a*math.cos(t)
                mat.append(self.basis(rho,z)); rhs.append(-cmath.exp(1j*z))
        self.cs=solve(mat,rhs)

    def field(self,rho,z):
        return cmath.exp(1j*z)+sum(c*b for c,b in zip(self.cs,self.basis(rho,z)))

    def exterior(self,rho,z,margin=0):
        return rho>0 and all(math.hypot(rho,z-c)>self.a+margin for c in (-self.c,self.c))

    def root(self,rho,z):
        for _ in range(40):
            if not self.exterior(rho,z,1e-4):
                return None
            u=self.field(rho,z); eps=1e-5
            ur=(self.field(rho+eps,z)-self.field(rho-eps,z))/(2*eps)
            uz=(self.field(rho,z+eps)-self.field(rho,z-eps))/(2*eps)
            det=ur.real*uz.imag-ur.imag*uz.real
            if abs(det)<1e-11:
                return None
            dr=(-u.real*uz.imag+u.imag*uz.real)/det
            dz=(-ur.real*u.imag+ur.imag*u.real)/det
            step=max(1,math.hypot(dr,dz))
            rho,z=rho+dr/step,z+dz/step
            if abs(u)<1e-10 and math.hypot(dr,dz)<1e-8:
                return (rho,z,det) if self.exterior(rho,z,0.03) else None
        return None

    def residual(self):
        return max(abs(self.field(self.a*math.sin(t),cen+self.a*math.cos(t)))
                   for cen in (-self.c,self.c)
                   for t in (math.pi*(j+0.173)/71 for j in range(71)))


def main():
    out=[]
    for a,c in ((1,1.3),(1,2),(2,2.3),(2,3),(3,3.5),(3,5),(5,6)):
        pair=Pair(a,c)
        found=[]
        for i in range(1,11):
            rho=i*(a+3)/10
            for j in range(21):
                z=-c-a-2+j*(2*c+2*a+4)/20
                if pair.exterior(rho,z,0.05):
                    root=pair.root(rho,z)
                    if root and all(math.hypot(root[0]-v[0],root[1]-v[1])>1e-4 for v in found):
                        found.append(root)
        case={"a":a,"c":c,"n":pair.n,"boundary_residual_max":pair.residual(),"roots_rho_z_jacdet":found}
        print(json.dumps(case),flush=True); out.append(case)
    with open('results/relay001/continuation_013/two_sphere_probe_v1.json','w',encoding='utf-8') as f:
        json.dump({"status":"EXPLORATORY_ONLY_NO_TAIL_OR_INTERVAL_BOUNDS","cases":out},f,indent=2)


if __name__=='__main__':
    main()
