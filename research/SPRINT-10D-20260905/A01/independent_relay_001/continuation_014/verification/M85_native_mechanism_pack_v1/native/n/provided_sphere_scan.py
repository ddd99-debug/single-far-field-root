"""Fresh exploratory double-precision sphere scan; NOT a certificate."""
import cmath
import math
import json

def hankel(x, nmax):
    out = [-1j * cmath.exp(1j*x)/x]
    if nmax:
        out.append(-cmath.exp(1j*x)*(1+1j/x)/x)
    for n in range(1, nmax):
        out.append((2*n+1)/x*out[-1]-out[-2])
    return out

def legendre(mu, nmax):
    p, dp = [1.0], [0.0]
    if nmax:
        p.append(mu)
        dp.append(1.0)
    for n in range(1, nmax):
        p.append(((2*n+1)*mu*p[-1]-n*p[-2])/(n+1))
        dp.append(((2*n+1)*(p[-2]+mu*dp[-1])-n*dp[-2])/(n+1))
    return p, dp

def q_coeff(a):
    nmax = int(a + 12*a**(1/3) + 35)
    h = hankel(a, nmax)
    return [-1j*(2*n+1)*1j**n/(a*a*h[n]) for n in range(nmax+1)]

def q_eval(co, mu):
    p, dp = legendre(mu, len(co)-1)
    q = sum(c*t for c,t in zip(co,p))
    qp = sum(c*t for c,t in zip(co,dp))
    return q, qp

def bessel_j(a, nmax):
    nm = nmax + int(a) + 100
    vals = [0.0]*(nm+2)
    vals[nm]=1.0
    for n in range(nm,0,-1):
        vals[n-1] = (2*n+1)/a*vals[n]-vals[n+1]
        if abs(vals[n-1])>1e150:
            vals = [t*1e-150 for t in vals]
    j0 = math.sin(a)/a
    j1 = math.sin(a)/a**2-math.cos(a)/a
    scale = j0/vals[0] if abs(j0)>abs(j1) else j1/vals[1]
    return [v*scale for v in vals[:nmax+1]]

def scatter_coeff(a):
    nmax = int(a+12*a**(1/3)+35)
    h = hankel(a,nmax)
    j = bessel_j(a,nmax)
    return [-(2*n+1)*1j**n*j[n]/h[n] for n in range(nmax+1)]

def field_eval(co,r,mu):
    p,dp=legendre(mu,len(co)-1)
    h=hankel(r,len(co))
    u=cmath.exp(1j*r*mu)
    dz=1j*u
    for n,c in enumerate(co):
        hp=n/r*h[n]-h[n+1]
        u += c*h[n]*p[n]
        dz += c*(mu*hp*p[n]+(1-mu*mu)/r*h[n]*dp[n])
    return u,dz

def field_scan():
    best=(float('inf'),)
    for ia in range(1,101):
        a=ia/2
        co=scatter_coeff(a)
        local=(float('inf'),)
        for ir in range(1,101):
            r=a+ir/10
            for im in range(101):
                mu=-1+im/50
                u,dz=field_eval(co,r,mu)
                v=((u.conjugate()*dz).imag,a,r,mu,u.real,u.imag,dz.real,dz.imag)
                if v[0]<local[0]: local=v
                if v[0]<best[0]: best=v
        print(json.dumps({'local':local,'best':best}),flush=True)
        if best[0]<-1e-5: break

def run():
    best = (float('inf'),)
    near_zero = (float('inf'),)
    for ia in range(1,501):
        a = ia/5
        co = q_coeff(a)
        local = (float('inf'),)
        for im in range(401):
            mu = -1+im/200
            q, qp = q_eval(co,mu)
            phase_current = (q.conjugate()*qp).imag
            ratio = phase_current/(abs(q)**2) if q else float('nan')
            v = (phase_current,a,mu,q.real,q.imag,ratio)
            if v[0] < local[0]: local=v
            if v[0] < best[0]: best=v
            z=(abs(q),a,mu,q.real,q.imag)
            if z[0] < near_zero[0]: near_zero=z
        if ia % 25 == 0 or local[0] < -1e-8:
            print(json.dumps({'local_min_phase_current':local,'best':best,'near_zero':near_zero}),flush=True)
            if local[0] < -1e-8: break

if __name__=='__main__':
    import sys
    field_scan() if len(sys.argv)>1 and sys.argv[1]=='field' else run()

