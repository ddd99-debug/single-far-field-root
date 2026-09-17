#!/usr/bin/env python3
"""Outward-rounded dyadic certificate for the complete R026 auxiliary compatibility.
Only the standard library is used by this verifier. Approximation files are untrusted
rational data; their inverse and equation residuals are verified, including the tail.
"""
from __future__ import annotations
import argparse, hashlib, json, math, time
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

BITS=512
SCALE=1<<BITS

def ceildiv(a:int,b:int)->int:
    return -((-a)//b)

class I:
    __slots__=('lo','hi')
    def __init__(self,x=0,hi=None,*,raw=False):
        if raw:
            self.lo=int(x); self.hi=int(hi if hi is not None else x); return
        if isinstance(x,I): self.lo=x.lo;self.hi=x.hi;return
        if isinstance(x,int):self.lo=self.hi=x*SCALE;return
        x=Fraction(x)
        self.lo=(x.numerator*SCALE)//x.denominator
        self.hi=ceildiv(x.numerator*SCALE,x.denominator)
    def __add__(a,b):
        b=I(b);return I(a.lo+b.lo,a.hi+b.hi,raw=True)
    __radd__=__add__
    def __neg__(a):return I(-a.hi,-a.lo,raw=True)
    def __sub__(a,b):return a+-I(b)
    def __rsub__(a,b):return I(b)+-a
    def __mul__(a,b):
        b=I(b);v=(a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi)
        return I(min(v)//SCALE,ceildiv(max(v),SCALE),raw=True)
    __rmul__=__mul__
    def __truediv__(a,b):
        b=I(b)
        if b.lo<=0<=b.hi:raise ZeroDivisionError('Interval includes zero')
        vals=[Fraction(x*SCALE,y) for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        mn,mx=min(vals),max(vals)
        return I(mn.numerator//mn.denominator,ceildiv(mx.numerator,mx.denominator),raw=True)
    def __rtruediv__(a,b):return I(b)/a
    def __pow__(a,n:int):
        if n<0:return 1/(a**(-n))
        b=I(1)
        while n:
            if n&1:b=b*a
            a=a*a;n//=2
        return b
    def ab(a):return I(max(abs(a.lo),abs(a.hi)),raw=True)
    def upper(a):return I(a.hi,raw=True)
    def sqrt(a):
        if a.lo<0:raise ValueError('negative square root')
        l=math.isqrt(a.lo*SCALE);h=math.isqrt(a.hi*SCALE)
        if h*h<a.hi*SCALE:h+=1
        return I(l,h,raw=True)
    def approx(a):return [float(Fraction(a.lo,SCALE)),float(Fraction(a.hi,SCALE))]
    def dump(a):return {'lo_integer':str(a.lo),'hi_integer':str(a.hi),'binary_scale':BITS,'decimal_preview':a.approx()}
    def __repr__(a):return str(a.approx())

ZERO=I(0);ONE=I(1)
def maximum(*xs):return I(max(I(x).lo for x in xs),max(I(x).hi for x in xs),raw=True)
def sym(x):
    m=I(x).ab().hi;return I(-m,m,raw=True)
def expi(x:I)->I:
    # Taylor polynomial with an absolute tail; reduction keeps |x| <= 1.
    x=I(x);r=0
    while x.ab().hi>SCALE:
        x=x/2;r+=1
    term=ONE;s=ONE
    for n in range(1,181):term=term*x/n;s=s+term
    ratio=x.ab()/182
    tail=(term.ab()*x.ab()/181)/(1-ratio) # conservative: actual first denominator is 181
    s=s+sym(tail)
    for _ in range(r):s=s*s
    return s

def pi_interval()->I:
    def at(q):
        # Alternating exact rational series, next term bounds the error.
        n=180;s=sum((Fraction((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),Fraction(0))
        t=Fraction(1,(2*n+1)*q**(2*n+1))
        return I(s)+sym(I(t))
    return 16*at(5)-4*at(239)

class C:
    __slots__=('r','i')
    def __init__(self,r=0,i=0):self.r=I(r);self.i=I(i)
    def __add__(a,b):
        if not isinstance(b,C):b=C(b)
        return C(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a):return C(-a.r,-a.i)
    def __sub__(a,b):return a+-b
    def __mul__(a,b):
        if not isinstance(b,C):b=C(b)
        return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,C):return C(a.r/b,a.i/b)
        den=b.r*b.r+b.i*b.i
        return C((a.r*b.r+a.i*b.i)/den,(a.i*b.r-a.r*b.i)/den)

@lru_cache(None)
def M(l:int,j:int)->I:
    if l<0 or j<0:return ZERO
    d=l-j
    if d==-3:num,den=5*j*(j-1)*(j-2),2*(2*j-3)*(2*j-1)*(2*j+1)
    elif d==-1:num,den=3*j*(j-1)*(j+1),2*(2*j-3)*(2*j+1)*(2*j+3)
    elif d==1:num,den=3*j*(j+1)*(j+2),2*(2*j-1)*(2*j+1)*(2*j+5)
    elif d==3:num,den=5*(j+1)*(j+2)*(j+3),2*(2*j+1)*(2*j+3)*(2*j+5)
    else:return ZERO
    return I(Fraction(num,den))

def pol(n:int,x:I)->C:
    t=C(1);s=t
    for j in range(1,n+1):
        t=t*C(0,-x)*Fraction(2*(n-j+1),j*(2*n-j+1));s=s+t
    return s

def jnorm(n:int,x:I)->I:
    t=ONE;s=ONE
    for j in range(1,181):t=t*(-x*x)/(2*j*(2*n+2*j+1));s=s+t
    r=x.ab()**2/(2*181*(2*n+363))
    assert r.hi<SCALE
    tail=t.ab()*r/(1-r)
    return s+sym(tail)

def ipow(n:int)->C:
    return (C(1),C(0,1),C(-1),C(0,-1))[n%4]

def coeff_norm(rows):
    return maximum(*[sum((v.ab() for v in row.values()),ZERO) for row in rows])

def poly_eval(cs,d):
    z=ZERO
    for c in cs[::-1]:z=z*d+c
    return z

def det2(Cm):return Cm[0][0]*Cm[1][1]-Cm[0][1]*Cm[1][0]

def run(base:Path)->dict:
    start=time.monotonic()
    approx=json.loads((base/'approximants_200.json').read_text())
    bp=json.loads((base/'preconditioner_128.json').read_text())
    N=approx['N'];P=len(bp);assert(N,P)==(200,128)
    X=[[[I(s) for s in row] for row in mat] for mat in approx['X']]
    deg=len(X)-1;assert deg==6
    u0=I(approx['u0']);assert approx['u0']=='1.545345'
    rad=I('0.000005');du=sym(rad);U=u0+du
    B=[[I(Fraction(float.fromhex(s))) for s in row] for row in bp]
    pi=pi_interval();T=(-15+(160*pi*pi-375).sqrt())/4
    a=-pi+(pi*pi+T).sqrt();b=a+2*pi;q=a/b
    s0=-1/(a*a);alpha=-1/(a*b);v=I('0.1')
    count=N+16
    es=[pol(n,b)/pol(n,a) for n in range(count)]
    es[0]=C(1)
    beta=-1/(b*b*q**4*es[3].r)
    es[3]=C(es[3].r,0)
    assert a.lo>0 and q.hi<SCALE//2 and alpha.hi<0 and beta.lo>(-alpha).hi
    print('Built exact-interval physical constants and outgoing phases',flush=True)
    qp={n:q**n for n in range(-6,13)}
    S=b/q
    wa=[ONE];wS=[ONE]
    for n in range(1,count):wa.append(wa[-1]*a/(2*n-1));wS.append(wS[-1]*S/(2*n-1))
    V=[]
    for n in range(count):
        vn=ipow(n)*(C(q*q*wS[n]*jnorm(n,b))-es[n]*(q**3*wa[n]*jnorm(n,a)))
        V.append(C(0) if n in (0,3) else vn)
    rows=[];sr=[]
    for l in range(N+6):
        row={}
        for j in range(max(0,l-6),l+7):
            m=M(l,j)
            mjm=sum((M(l,r)*qp[r-l+3]*es[r].i*M(r,j) for r in range(max(0,l-3),l+4)),ZERO)
            # Do not multiply a structurally zero entry by an unavailable negative q power.
            rr=ZERO if m.hi==0 else v*m*(alpha*qp[3]*es[l].r-beta*qp[j-l+3]*es[j].r)
            x0=s0*(rr+(alpha*qp[3]*es[l].i if l==j else ZERO)+beta*v*v*mjm)
            x1=ZERO if m.hi==0 else s0*m*(alpha*qp[3]*es[l].i+beta*qp[j-l+3]*es[j].i)
            x2=s0*beta*mjm
            if x0.ab().hi or x1.ab().hi or x2.ab().hi:
                row[j]=[x0+u0*x1+u0*u0*x2,x1+2*u0*x2,x2]
        rows.append(row)
        mv=sum((V[r]*(M(l,r)*qp[r-l]) for r in range(max(0,l-3),l+4)),C(0))
        cc=V[l]*alpha+mv*C(beta*u0,-v*beta);dc=mv*beta
        sr.append([[cc.i,cc.r],[dc.i,dc.r]])
    # l=0 is an exact identity from e0,e3 and V0,V3, not a dropped numerical row.
    assert sr[0][0][0].lo<=0<=sr[0][0][0].hi
    print('Built all finite interval rows and complete-source enclosures',flush=True)

    # Full infinite left preconditioner: B on 128 head rows and 1/d_n on the tail.
    H=P+9
    head=[{j:poly_eval(row[j],du) for j in row} for row in rows[3:3+P]]
    bh_rows=[];berr=[]
    for i in range(P):
        rr=[ZERO for _ in range(H)]
        for t in range(P):
            bit=B[i][t]
            for j,gj in head[t].items():rr[j]=rr[j]+bit*gj
        for j in range(H):rr[j]=(ONE if i==j else ZERO)-rr[j]
        berr.append(sum((vv.ab() for vv in rr),ZERO))
    headerr=maximum(*berr)
    chi=(expi(b+a*a/6)*a**(2*P+1)+expi(b*b/6)*b**(2*P+1))
    # Divide incrementally by the exact double factorial product, avoiding huge interval powers.
    df=math.prod(range(1,2*P,2))*math.prod(range(1,2*P+2,2))
    chi=chi/df
    assert (b*b/((2*P+1)*(2*P+3))).hi<SCALE
    Rmax=expi(b*b/(P+1));modmin=expi(-a*a/(P+1))
    assert chi.hi<modmin.lo
    A=-alpha;den=A*q**3+beta;um=U.ab()
    deltaR=Rmax-1+chi
    off=I(Fraction(16,5))*Rmax*(3*A*q**3+beta*(q*q+q**4+q**6))/den
    jerr=I(Fraction(16,5))/v*chi*(A*q**3+4*um*(A*q**3+beta)+16*beta*(um*um+v*v))/den
    tailerr=deltaR+off+jerr
    err=maximum(headerr,tailerr)
    assert err.hi<SCALE,('no contraction',err)
    bnorm=maximum(*[sum((x.ab() for x in row),ZERO) for row in B])
    rnorm=maximum(bnorm,I(Fraction(16,5))/((-s0)*v*den))
    invnorm=rnorm/(1-err)
    # Invertibility of finite B itself is independently checked: I - B*G_head has norm < 1.
    # The preceding head estimate includes extra non-head columns, so it is stronger.
    assert headerr.hi<SCALE
    print('Infinite inverse certificate:', 'head',headerr,'tail',tailerr,'inverse',invnorm,flush=True)

    # Correlated polynomial residual of G(u) Xhat(u) - R_high(u).
    bounds=[ZERO]*(deg+3)
    for n in range(N+3):
        row=rows[n+3]
        for col in range(2):
            for t in range(deg+3):
                res=ZERO
                for j,cc in row.items():
                    if j>=N:continue
                    for k in range(3):
                        if 0<=t-k<=deg:res=res+cc[k]*X[t-k][j][col]
                if t<2:res=res-sr[n+3][t][col]
                bounds[t]=maximum(bounds[t],res.ab())
    n=N+3
    ep=expi(b*b/(2*(2*n+3)))-1+expi(a*a/6+b)*q**(2*n+1)
    source_tail=(A+4*beta*(u0.ab()+v))*(1+ep)*wS[n]/q
    source_tail1=4*beta*(1+ep)*wS[n]/q
    assert (S/(2*n+1)).hi<SCALE
    bounds[0]=maximum(bounds[0],source_tail)
    bounds[1]=maximum(bounds[1],source_tail1)
    resid=sum((bd*rad**j for j,bd in enumerate(bounds)),ZERO)
    residp=sum((j*bd*rad**(j-1) for j,bd in enumerate(bounds) if j),ZERO)
    xerr=invnorm*resid
    gp=maximum(*[sum(((c[1]+2*du*c[2]).ab() for c in row.values()),ZERO) for row in rows[3:N+6]])
    gp_tail=(-s0)*chi*(4*(A*q**3+beta)+32*beta*um)
    gp=maximum(gp,gp_tail)
    xerrp=invnorm*(residp+gp*xerr)
    print('Verified full residual and derivative:',resid,residp,'Xerror',xerr,flush=True)

    # Entire low rows evaluated with cancellation BEFORE substituting the parameter interval.
    cp=[[[ZERO for j in range(2)] for i in range(2)] for _ in range(deg+3)]
    for ii,l in enumerate([1,2]):
        for col in range(2):
            for t in range(deg+3):
                cc=sr[l][t][col] if t<2 else ZERO
                for j,kk in rows[l].items():
                    if j>=N:continue
                    for k in range(3):
                        if 0<=t-k<=deg:cc=cc-kk[k]*X[t-k][j][col]
                cp[t][ii][col]=cc
    knorm=maximum(*[sum((poly_eval(cc,du).ab() for cc in rows[l].values()),ZERO) for l in (1,2)])
    kpnorm=maximum(*[sum(((cc[1]+2*du*cc[2]).ab() for cc in rows[l].values()),ZERO) for l in (1,2)])
    cerr=knorm*xerr;cerrp=kpnorm*xerr+knorm*xerrp
    def getc(d):return [[poly_eval([cc[i][j] for cc in cp],d)+sym(cerr) for j in range(2)] for i in range(2)]
    allc=getc(du)
    allcp=[[poly_eval([t*cp[t][i][j] for t in range(1,len(cp))],du)+sym(cerrp) for j in range(2)] for i in range(2)]
    detleft=det2(getc(-rad));detright=det2(getc(rad))
    detprime=allcp[0][0]*allc[1][1]+allc[0][0]*allcp[1][1]-allcp[0][1]*allc[1][0]-allc[0][1]*allcp[1][0]
    assert detleft.lo>0 and detright.hi<0 and detprime.hi<0 and allc[0][0].lo>0, ('root test',detleft,detright,detprime,allc[0][0])
    # Human-readable coarsenings are asserted with rational endpoints, not rounded floats.
    def contained(x,lo,hi):
        assert x.lo>I(lo).hi and x.hi<I(hi).lo, (x,lo,hi)
    contained(detleft,'387676','387677')
    contained(detright,'-301393','-301392')
    contained(detprime,'-68950000000','-68860000000')
    contained(allc[0][0],'423553','423558')
    assert invnorm.hi<I('3.7800').lo
    assert xerr.hi<I('3.672e-16').lo and cerr.hi<I('3.122e-16').lo
    assert cerrp.hi<I('8.180e-13').lo
    print('PASS determinant endpoints:',detleft,detright,flush=True)
    print('PASS determinant derivative and rank witness:',detprime,allc[0][0],flush=True)
    inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (base/'approximants_200.json',base/'preconditioner_128.json')}
    return {'campaign_id':'WEB-B01-GOAL20-20260915','round':1,'scope':'Exact infinite reference linear compatibility at a NEW auxiliary source parameter, not a new numerical PDE point.',
      'interval_implementation':'integer dyadic outward rounding','precision_bits':BITS,
      'u_interval':['1.54534','1.54535'],'centre':'1.545345','degree':deg,'finite_solution_prefix':N,'finite_preconditioner_size':P,
      'constants':{k:x.dump() for k,x in dict(a=a,b=b,q=q,alpha=alpha,beta=beta,s0=s0).items()},
      'head_preconditioned_error':headerr.dump(),'infinite_tail_preconditioned_error':tailerr.dump(),'radiative_phase_tail_bound':chi.dump(),
      'preconditioner_norm':rnorm.dump(),'infinite_inverse_bound':invnorm.dump(),'residual_polynomial_bounds':[x.dump() for x in bounds],
      'full_solution_residual':resid.dump(),'residual_derivative':residp.dump(),'solution_error':xerr.dump(),'solution_derivative_error':xerrp.dump(),
      'low_matrix_error':cerr.dump(),'low_matrix_derivative_error':cerrp.dump(),
      'determinant_left':detleft.dump(),'determinant_right':detright.dump(),'determinant_derivative':detprime.dump(),'rank_witness_C00':allc[0][0].dump(),
      'C_whole_interval':[[x.dump() for x in row] for row in allc],
      'unique_simple_new_linear_compatibility_root':True,
      'row_zero_status':'Exact auxiliary identities e0=q, e3=-1/(b^2 beta), V0=V3=0; no numerical omission.',
      'infinite_tail_included':True,'new_nonlinear_point_numerically_certified':False,
      'independent_audit':'NOT_RUN','old_solvers_executed':False,'local_RH_action':'NONE','input_sha256':inputs}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parent/'data')
    args=ap.parse_args();dest=args.out/'secondary_bifurcation_certificate.json'
    if dest.exists():raise FileExistsError(dest)
    result=run(args.inputs)
    args.out.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();dest.write_bytes(data)
    print('certificate_sha256 =',hashlib.sha256(data).hexdigest(),flush=True)
if __name__=='__main__':main()
