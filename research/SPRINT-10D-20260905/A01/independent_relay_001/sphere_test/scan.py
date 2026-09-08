"""Diagnostic sphere critical-circle search; stdlib only. No exact claims."""
import cmath, math, json, time
from pathlib import Path

OUT = Path(__file__).resolve().parent

def coefficients(a, extra=45):
    N = math.ceil(a + 8 * a**(1/3) + extra)
    s0, s1 = 1+0j, 1/a-1j
    c = [1+0j, 3j/s1]
    for n in range(1, N):
        s0, s1 = s1, ((2*n+1)/a)*s1-s0
        c.append((2*n+3)*(1j**(n+1))/s1)
        if n>a+20 and abs(c[-1])<1e-30:
            break
    return c

def value(c, mu):
    p0, p1 = 1.0, mu
    z = c[0]+c[1]*mu
    for n in range(1,len(c)-1):
        p0,p1=p1,((2*n+1)*mu*p1-n*p0)/(n+1)
        z += c[n+1]*p1
    return z

def evaluate(a,mu):
    return value(coefficients(a),mu)

def newton(a,mu):
    trace=[]
    for it in range(25):
        z=evaluate(a,mu)
        trace.append([a,mu,z.real,z.imag])
        da=1e-5*max(1,a); dm=1e-6
        za=(evaluate(a+da,mu)-evaluate(a-da,mu))/(2*da)
        zm=(evaluate(a,mu+dm)-evaluate(a,mu-dm))/(2*dm)
        det=za.real*zm.imag-za.imag*zm.real
        if abs(det)<1e-25: break
        sa=(z.real*zm.imag-z.imag*zm.real)/det
        sm=(za.real*z.imag-za.imag*z.real)/det
        scale=max(1,abs(sa)/max(.1,a*.1),abs(sm)/.05)
        a-=sa/scale; mu-=sm/scale
        if a<=0 or abs(mu)>1: break
        if max(abs(sa),abs(sm))<1e-10: break
    return trace

def scan(amin=.1,amax=100,da=.1,ntheta=400):
    t=time.time(); prev=None; candidates=[]; minima=[]; count=0
    mus=[math.cos(math.pi*j/ntheta) for j in range(ntheta+1)]
    for ia in range(round((amax-amin)/da)+1):
        a=amin+ia*da; c=coefficients(a)
        vals=[value(c,m) for m in mus]
        mag,j=min((abs(z),j) for j,z in enumerate(vals))
        minima.append([a,mus[j],mag,vals[j].real,vals[j].imag])
        if prev is not None:
            for j in range(ntheta):
                zz=[prev[j],vals[j],vals[j+1],prev[j+1]]
                winding=sum(cmath.phase(zz[(i+1)%4]/zz[i]) for i in range(4))
                if abs(winding)>math.pi:
                    tr=newton(a-da/2,(mus[j]+mus[j+1])/2)
                    cand={'cell':[a-da,a,mus[j+1],mus[j]],'winding':winding,'newton':tr}
                    candidates.append(cand); print('CANDIDATE',json.dumps(cand),flush=True)
        prev=vals; count+=len(vals)
        if ia%100==0: print('progress',a,'min',minima[-1],'elapsed',time.time()-t,flush=True)
    ans={'parameters':dict(amin=amin,amax=amax,da=da,ntheta=ntheta),
         'evaluations':count,'seconds':time.time()-t,'candidates':candidates,'minima':minima}
    (OUT/'scan_diagnostic.json').write_text(json.dumps(ans,indent=2))
    print('DONE',count,'candidates',len(candidates),'minimum',min(minima,key=lambda z:z[2]),'seconds',time.time()-t,flush=True)

if __name__=='__main__': scan()
