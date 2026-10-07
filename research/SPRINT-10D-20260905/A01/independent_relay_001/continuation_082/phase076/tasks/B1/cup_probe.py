"""Diagnostic only: MFS scattering for an exact smooth, non-spherical cup.
No external numerical package. This is not a validated boundary certificate.
All lengths are k-normalized; coefficient-one incidence exp(i z).
"""
import cmath, math, json, time, sys
from pathlib import Path

def bisect(f,a,b):
    fa=f(a)
    for _ in range(64):
        c=(a+b)/2; fc=f(c)
        if fa*fc<=0: b=c
        else: a=c; fa=fc
    return (a+b)/2

def geom(R,delta,eps,h,N,shift=0.0):
    # F=(r-R)^2/delta^2+exp((z-h)/eps), D={F<1}.
    def ru(u): return R+delta*math.copysign(math.sqrt(-math.expm1(-u*u/eps)),u)
    um=-bisect(lambda a:ru(-a)+h-a*a,0,math.sqrt(R+delta+h)+1)
    up=bisect(lambda a:ru(a)+h-a*a,0,math.sqrt(R+delta+h)+1)
    dense=[]; arc=[0.0]
    for j in range(5001):
        t=math.pi*j/5000
        u=(up+um)/2+(up-um)/2*math.cos(t)
        r=ru(u); z=h-u*u; rho=math.sqrt(max(0,r*r-z*z))
        dense.append((u,rho,z))
        if j: arc.append(arc[-1]+math.hypot(rho-dense[-2][1],z-dense[-2][2]))
    ans=[]; index=0
    for j in range(N):
        target=arc[-1]*(j+0.5)/N
        while arc[index+1]<target:index+=1
        t=(target-arc[index])/(arc[index+1]-arc[index])
        u=dense[index][0]*(1-t)+dense[index+1][0]*t
        r=ru(u); z=h-u*u; rho=math.sqrt(max(0,r*r-z*z))
        fr=2*(r-R)/(delta*delta)
        ar=fr*rho/r; az=fr*z/r+math.exp((z-h)/eps)/eps
        al=math.hypot(ar,az)
        ans.append((rho-shift*ar/al,z-shift*az/al))
    return ans

def F(point,R,delta,eps,h):
    rho,z=point; r=math.hypot(rho,z)
    return ((r-R)/delta)**2+math.exp((z-h)/eps)

def kernel(x,y,cosines):
    rho,z=x; sr,sz=y
    a=rho*rho+sr*sr+(z-sz)**2; b=2*rho*sr
    out=0j
    for c in cosines:
        rr=math.sqrt(a-b*c)
        out+=complex(math.cos(rr),math.sin(rr))/rr
    return out/len(cosines)

def solve(A,b):
    n=len(b); a=[row[:]+[bb] for row,bb in zip(A,b)]
    minp=float('inf'); maxp=0.0
    for i in range(n):
        p=max(range(i,n),key=lambda j:abs(a[j][i]))
        a[i],a[p]=a[p],a[i]
        piv=a[i][i]; minp=min(minp,abs(piv)); maxp=max(maxp,abs(piv))
        if abs(piv)<1e-28: raise ArithmeticError('small pivot')
        for j in range(i+1,n):
            m=a[j][i]/piv
            for k in range(i+1,n+1): a[j][k]-=m*a[i][k]
    x=[0j]*n
    for i in range(n-1,-1,-1):
        x[i]=(a[i][n]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x, minp/maxp

def run(R,delta,eps,h,N=40,M=128,eta=None):
    start=time.monotonic()
    if eta is None: eta=0.25*delta
    boundary=geom(R,delta,eps,h,N)
    sources=geom(R,delta,eps,h,N,eta)
    smax=max(F(q,R,delta,eps,h) for q in sources)
    if smax>=1 or min(q[0] for q in sources)<0:
        raise ValueError('source rings not all strictly in D')
    cs=[math.cos(2*math.pi*j/M) for j in range(M)]
    A=[[kernel(x,y,cs) for y in sources] for x in boundary]
    rhs=[-cmath.exp(1j*x[1]) for x in boundary]
    co,pivot=solve(A,rhs)
    def U(x): return cmath.exp(1j*x[1])+sum(c*kernel(x,y,cs) for c,y in zip(co,sources))
    check=geom(R,delta,eps,h,2*N+1)
    residual=max(abs(U(x)) for x in check)
    disk_radius=R-delta*math.sqrt(1-math.exp(-h/eps))
    disk=[(disk_radius*j/20,0.0) for j in range(20)]
    vals=[U(x) for x in disk]
    return {'R':R,'delta':delta,'eps':eps,'h':h,'N':N,'M':M,'eta':eta,
            'source_F_max':smax,'pivot_ratio_diagnostic':pivot,
            'boundary_sample_residual':residual,'center':[vals[0].real,vals[0].imag],
            'disk_radius':disk_radius,'disk_max_sample':max(map(abs,vals)),
            'disk_rms_sample':math.sqrt(sum(abs(x)**2 for x in vals)/len(vals)),
            'disk_samples':[[x[0],v.real,v.imag] for x,v in zip(disk,vals)],
            'seconds':time.monotonic()-start}

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'scan'
    if mode=='scan':
        cases=[(R,0.6,0.6/(2*math.sqrt(2)),0.6*math.log(2)/(2*math.sqrt(2)))
               for R in (2.5,3.5,4.5,5.5,6.5,7.5)]
        for p in cases:
            try: out=run(*p,N=36,M=128)
            except Exception as e: out={'parameters':p,'error':repr(e)}
            print(json.dumps(out),flush=True)
    elif mode=='refine':
        R=float(sys.argv[2]) if len(sys.argv)>2 else 4.5
        for N,M,eta in ((36,128,0.15),(48,192,0.12),(64,256,0.10),(80,384,0.08)):
            try: out=run(R,0.6,0.6/(2*math.sqrt(2)),0.6*math.log(2)/(2*math.sqrt(2)),N,M,eta)
            except Exception as e: out={'N':N,'M':M,'error':repr(e)}
            print(json.dumps(out),flush=True)
