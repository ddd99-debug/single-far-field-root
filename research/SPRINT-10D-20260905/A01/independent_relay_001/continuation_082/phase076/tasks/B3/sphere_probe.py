"""Same coefficient-one plane wave, actual sphere response, all-mode limit.
Finite float evaluations below are diagnostics, never an exact counterpair.
Only stdlib; no selected source/loading is fitted.
"""
import cmath, math, json, sys
from pathlib import Path

def j(l,x):
    lead=1.0
    for n in range(1,l+1): lead*=x/(2*n+1)
    term=1.0; total=term
    for m in range(1,200):
        term *= -x*x/(2*m*(2*l+2*m+1)); total += term
        if abs(term)<1e-18*max(abs(total),1): break
    return lead*total

def hs(x,N):
    ex=cmath.exp(1j*x)
    out=[-1j*ex/x, -ex*(1+1j/x)/x]
    for l in range(1,N+1): out.append((2*l+1)/x*out[-1]-out[-2])
    return out

class Sphere:
    def __init__(self,a,N=60):
        self.a=a; self.N=N
        ha=hs(a,N)
        self.c=[-(2*l+1)*(1j**l)*j(l,a)/ha[l] for l in range(N+1)]
    def field(self,r,t):
        hr=hs(r,self.N)
        P=[1.,t]; Q=[0.,1.]
        for l in range(1,self.N):
            P.append(((2*l+1)*t*P[-1]-l*P[-2])/(l+1))
            Q.append(((2*l+1)*(P[-2]+t*Q[-1])-l*Q[-2])/(l+1))
        p=cmath.exp(1j*r*t); u=p; ur=1j*t*p; ut=1j*r*p
        for l,c in enumerate(self.c):
            u+=c*hr[l]*P[l]
            ur+=c*(l/r*hr[l]-hr[l+1])*P[l]
            ut+=c*hr[l]*Q[l]
        return u,ur,ut
    def root(self,r,t):
        for it in range(40):
            u,ur,ut=self.field(r,t)
            det=ur.real*ut.imag-ur.imag*ut.real
            if abs(det)<1e-13:return None
            dr=(-u.real*ut.imag+u.imag*ut.real)/det
            dt=(-ur.real*u.imag+ur.imag*u.real)/det
            step=1.
            while step>1/4096:
                rr=r+step*dr;tt=t+step*dt
                if rr>self.a+1e-4 and abs(tt)<.999999 and abs(self.field(rr,tt)[0])<abs(u):break
                step/=2
            if step<=1/4096:return None
            r,t=rr,tt
            if abs(u)<1e-11:
                rho=r*math.sqrt(1-t*t);z=r*t
                return {'r':r,'t':t,'rho':rho,'z':z,'abs_U':abs(self.field(r,t)[0]),'det_rt':det}
        return None

def main():
    results=[]
    for a in [1.,3.,5.,10.]:
        sp=Sphere(a,80)
        roots=[]
        for ir in range(1,17):
            r=a+.5*ir
            for it in range(-9,10):
                v=sp.root(r,it/10)
                if v and v['r']<a+20 and all(math.hypot(v['r']-w['r'],v['t']-w['t'])>1e-5 for w in roots):roots.append(v)
        shell=[]
        for t in [-1.,-.75,-.5,0.,.5,.75,1.]:
            u,ur,ut=sp.field(a+math.pi,t)
            shell.append({'t':t,'U':[u.real,u.imag],'abs_U':abs(u),'radial_current':(u.conjugate()*ur).imag,'real_newton_step':-(u.conjugate()*ur).real/abs(ur)**2,'irreducible_linear_residual':abs((ur.conjugate()*u).imag)/abs(ur)})
        back=[]
        for r in [a+.01,a+.1,a+1,a+math.pi,a+10,a+100]:
            u,ur,ut=sp.field(r,-1.)
            back.append({'r':r,'abs_U':abs(u),'abs_scatter':abs(u-cmath.exp(-1j*r))})
        results.append({'a':a,'roots':roots,'pi_shell':shell,'back_axis':back})
        print(json.dumps(results[-1]),flush=True)
    Path(__file__).with_name('sphere_probe.json').write_text(json.dumps({'scope':'diagnostic float only; exact plane, exact physical series truncated at80; no equality certificate','results':results},indent=2))

if __name__=='__main__':main()
