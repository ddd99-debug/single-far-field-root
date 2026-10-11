"""Finite symbolic audit, not proof: exact residual p+9, p in 3N.

Uses radial harmonic polynomials R^(2r) H/C_(p+e), canonical mixed
inverse, and NONCOMMUTING words L,G (G is left multiplication by g).
Runs only under pharos compute, default tier.
"""
import json
import time
from pathlib import Path
import sympy as s

p=s.symbols('p', positive=True, integer=True)
kap,t,a1,a2=s.symbols('kap t a1 a2') # t=k^2
zeta=s.sqrt(3)/2
out=Path(__file__).resolve().parent

def simplify(x):
    return s.cancel(s.expand(x))

def add(*polys):
    z={}
    for poly in polys:
        for key,val in poly.items(): z[key]=z.get(key,0)+val
    return {key:simplify(val) for key,val in z.items() if val!=0}

def scale(poly,c):
    return {key:simplify(c*val) for key,val in poly.items() if c*val!=0}

def left(poly,letter):
    return {(r,e,h,(letter,)+w):v for (r,e,h,w),v in poly.items()}

def xmul(poly):
    z={}
    for (r,e,h,w),v in poly.items():
        for key in [(r,e+1,h,w),(r+1,e-1,h,w)]:
            z[key]=z.get(key,0)+v/2
    return z

def xpow(poly,n):
    for _ in range(n): poly=xmul(poly)
    return poly

def inverse(poly):
    z={}
    for (r,e,h,w),v in poly.items():
        key=(r+1,e,h,w)
        z[key]=z.get(key,0)+v/(4*(r+1)*(p+e+r+1))
    return {key:simplify(v) for key,v in z.items()}

def opadd(*ops):
    z={}
    for op in ops:
        for w,v in op.items(): z[w]=z.get(w,0)+v
    return {w:simplify(v) for w,v in z.items() if v!=0}

def opscale(op,c): return {w:simplify(v*c) for w,v in op.items() if v*c!=0}
def opg(op,u): return {('G',)*u+w:v for w,v in op.items()}
def harmonic(op,e,h): return {(0,e,h,w):v for w,v in op.items()}

def derive(eta):
    cs=[1,-s.Rational(eta,2),-s.Rational(1,2),eta,-s.Rational(1,2),-s.Rational(eta,2)]
    sn=[0,zeta,-eta*zeta,0,eta*zeta,-zeta]
    def trig(e,h,wall,rotation=0):
        if wall==1:
            return [1,0,-1,0][rotation%4] if h=='C' else [0,1,0,-1][rotation%4]
        co,si=cs[e%6],sn[e%6]
        return ([co,-si,-co,si] if h=='C' else [si,co,-si,-co])[rotation%4]
    def trace(poly,wall,der=0):
        op={}
        for (r,e,h,w),v in poly.items():
            fac=0
            for j in range(der//2+1):
                m=der-2*j
                fall=s.prod(p+e-i for i in range(m))/s.factorial(m)
                fac+=s.binomial(r,j)*fall*trig(e,h,wall,m)
            fac*=s.factorial(der)
            op[w]=op.get(w,0)+v*fac
        return {w:simplify(v) for w,v in op.items() if v!=0}
    v={0:{(0,0,'H',()):s.Integer(1)},1:{}}
    residual={}
    for d in range(2,10):
        src=add(scale(v.get(d-2,{}),-t),scale(left(v.get(d-2,{}),'L'),-1))
        for h in range(1,d-1):
            src=add(src,scale(xpow(left(v.get(d-2-h,{}),'L'),h),-(h+1)*kap**h))
        particular=inverse(src)
        wallops=[]
        for wall in [1,2]:
            op={}
            for power in range(1,d//3+1):
                for u in range(power+1):
                    j=d-3*power-u
                    if j<0 or (wall==1 and u): continue
                    a=a1 if wall==1 else a2
                    term=trace(v.get(j,{}),wall,power)
                    term=opg(term,u)
                    op=opadd(op,opscale(term,-s.binomial(power,u)*a**(power-u)/s.factorial(power)))
            wallops.append(op)
        c=opadd(wallops[0],opscale(trace(particular,1),-1))
        res=opadd(wallops[1],opscale(wallops[0],-cs[d%6]),opscale(trace(particular,2),-1),opscale(trace(particular,1),cs[d%6]))
        if d%3==0:
            residual[d]=res
            v[d]=add(particular,harmonic(c,d,'C'))
        else:
            v[d]=add(particular,harmonic(c,d,'C'),harmonic(opscale(res,1/sn[d%6]),d,'H'))
        print('eta',eta,'offset',d,'state_terms',len(v[d]),'residual_words',len(res),flush=True)
    result={str(d):{''.join(w) or 'I':s.factor(c).__str__() for w,c in op.items() if c!=0} for d,op in residual.items()}
    e9=residual[9]
    target4=-kap*zeta*p*(p*p+6*p+11)/(3072*(p+1)*(p+2)*(p+3)*(p+4)*(p+5)*(p+7)*(p+8))
    targetllg=-3*p*kap/(32*eta*(p+5)*(p+7)*(p+8))
    checks={'L4':s.factor(e9[('L',)*4]-target4).__str__(),
            'LLG':s.factor(e9[('L','L','G')]-targetllg).__str__()}
    result['checks']=checks
    return result

results={}
for eta in [-1,1]:
    start=time.time()
    results[str(eta)]=derive(eta)
    (out/'max2_round13_ninth_residual.json').write_text(json.dumps(results,indent=2))
    print('DONE eta',eta,'elapsed',time.time()-start,'checks',results[str(eta)]['checks'],flush=True)
