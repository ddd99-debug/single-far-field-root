"""Exploratory sphere zeros; stdlib only; no rigorous numerical certificate."""
import cmath
import json
import math
import sys
from pathlib import Path

def bessel(z,N):
    M=N+45
    f=[0.0]*(M+2)
    f[M]=1.0
    for n in range(M,0,-1):
        f[n-1]=(2*n+1)/z*f[n]-f[n+1]
        if abs(f[n-1])>1e100:
            for q in range(n-1,M+2): f[q]*=1e-100
    j0=math.sin(z)/z
    j1=math.sin(z)/z**2-math.cos(z)/z
    norm=j0/f[0] if abs(j0)>abs(j1) else j1/f[1]
    js=[v*norm for v in f[:N+1]]
    ys=[-math.cos(z)/z,-math.cos(z)/z**2-math.sin(z)/z]
    for n in range(1,N): ys.append((2*n+1)/z*ys[n]-ys[n-1])
    return js,[complex(j,y) for j,y in zip(js,ys)]

def legendre(mu,N):
    p=[1.,mu]
    for n in range(1,N): p.append(((2*n+1)*mu*p[n]-n*p[n-1])/(n+1))
    return p[:N+1]

def coeff(a,N):
    j,h=bessel(a,N)
    return [(2*l+1)*1j**l*j[l]/h[l] for l in range(N+1)]

def field(c,r,mu):
    _,h=bessel(r,len(c)-1)
    p=legendre(mu,len(c)-1)
    return cmath.exp(1j*r*mu)-sum(x*y*z for x,y,z in zip(c,h,p))

def root(c,r,mu,a):
    for _ in range(25):
        u=field(c,r,mu)
        if abs(u)<1e-12: return r,mu
        eps=1e-5
        dr=(field(c,r+eps,mu)-field(c,r-eps,mu))/(2*eps)
        dm=(field(c,r,mu+eps)-field(c,r,mu-eps))/(2*eps)
        det=dr.real*dm.imag-dr.imag*dm.real
        if abs(det)<1e-16: return None
        sr=(u.real*dm.imag-u.imag*dm.real)/det
        sm=(dr.real*u.imag-dr.imag*u.real)/det
        fac=1.0
        for _ in range(15):
            rr,mm=r-fac*sr,mu-fac*sm
            if rr>a+.0001 and abs(mm)<.999999 and abs(field(c,rr,mm))<abs(u): break
            fac*=.5
        else: return None
        r,mu=rr,mm
    return None

def probe(a):
    N=math.ceil(a+4*a**(1/3)+24)
    c=coeff(a,N)
    nr,nm=170,230
    rs=[a+.02+22*i/(nr-1) for i in range(nr)]
    ms=[-.999+1.998*j/(nm-1) for j in range(nm)]
    ps=[legendre(mu,N) for mu in ms]
    grid=[]
    for r in rs:
        _,h=bessel(r,N)
        ch=[x*y for x,y in zip(c,h)]
        grid.append([cmath.exp(1j*r*mu)-sum(x*y for x,y in zip(ch,p)) for mu,p in zip(ms,ps)])
    starts=[]
    for i in range(nr-1):
        for j in range(nm-1):
            q=[grid[i][j],grid[i+1][j],grid[i+1][j+1],grid[i][j+1],grid[i][j]]
            w=sum(cmath.phase(q[t+1]/q[t]) for t in range(4))/(2*math.pi)
            if abs(w)>.5: starts.append(((rs[i]+rs[i+1])/2,(ms[j]+ms[j+1])/2))
    zeros=[]
    for r,mu in starts:
        sol=root(c,r,mu,a)
        if sol is None: continue
        r,mu=sol
        if r<a+.005 or any(math.hypot(r-z['r_mu'][0],mu-z['r_mu'][1])<1e-5 for z in zeros): continue
        cs=[coeff(a,N+extra) for extra in (0,15,30)]
        vals=[abs(field(cc,r,mu)) for cc in cs]
        delta=min(.001,(r-a)/10,(1-abs(mu))/10)
        loop=[field(cs[-1],r+delta*math.cos(2*math.pi*t/256),mu+delta*math.sin(2*math.pi*t/256)) for t in range(257)]
        winding=sum(cmath.phase(loop[t+1]/loop[t]) for t in range(256))/(2*math.pi)
        zeros.append({'r_mu':[r,mu],'rho_z':[r*math.sqrt(1-mu**2),r*mu],
                      'residuals_N_N15_N30':vals,'loop_delta':delta,'sampled_winding':winding,
                      'sampled_loop_min_modulus':min(map(abs,loop))})
    return {'ka':a,'N':N,'grid_shape':[nr,nm],'charged_grid_cells':len(starts),'zeros':zeros}

out=Path('logs/relay001/continuation_009/sphere_vortex_probe_stdlib.json')
report={'status':'exploratory_float_not_certified','python':sys.version,
        'limitations':['No rigorous Bessel or series-tail error bound.','No interval root or winding certificate.','No conclusion from absence on finite grid.'],
        'method':'Miller recurrence for j_l; upward y_l; Legendre recurrence; grid phase winding and damped finite-difference Newton.',
        'results':[]}
for a in (.5,1.,2.,5.,10.,20.):
    result=probe(a)
    report['results'].append(result)
    print(json.dumps(result),flush=True)
    out.write_text(json.dumps(report,indent=2),encoding='utf-8')
