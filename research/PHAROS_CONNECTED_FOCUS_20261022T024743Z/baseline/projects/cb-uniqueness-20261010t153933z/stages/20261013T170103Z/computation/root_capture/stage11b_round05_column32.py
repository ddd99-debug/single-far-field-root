"""Full local Q3 third row: exact highest Laurent coefficients at n=infinity.
Adapted finite-array algebra from shared A04 code; author-exposed, NOT an independent audit.
Computational audit only. All jets are formal differential symbols; this
does not assign independent physical geometries or construct obstacles.
Run only with pharos compute, default tier.
"""
import sys, json, time
from pathlib import Path
from functools import lru_cache
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ as GroundQQ

DEFECT=int(sys.argv[1]) if len(sys.argv)>1 else 3
OUT=Path(__file__).with_name('stage11b_round05_column32_d'+str(DEFECT))
n=s.Symbol('n')
names='a e v c g d1 d2 r1 r2 t1 t2 h1 h2 j1 j2 x y tau u l I J V K2 K1'.split()
jet_names=[name+(str(j) if j else '') for name in names for j in range(7)]+['k2']
PR,*gens=ring(jet_names,GroundQQ)
rg=dict(zip(jet_names,gens))
sym={name:rg[name] for name in names}
globals().update(sym)
jets={rg[name+(str(j) if j else '')]:(name,j) for name in names for j in range(7)}
def ep(f): return PR(f)
def derivz(z):
    if z==rg['k2']: return PR.zero
    if z==tau: return -2*l*tau
    name,j=jets[z]
    return rg[name+str(j+1)]
def dx(f):
    f=ep(f)
    if not f: return PR.zero
    out=PR.zero
    for ii,dd in enumerate(f.degrees()):
        if dd: out += f.diff(gens[ii])*derivz(gens[ii])
    return out

MIN=-DEFECT-2
MAX=11
def tidy(A,lo=MIN,hi=MAX):
    return {p:ep(z) for p,z in A.items() if lo<=p<=hi and z!=0}
def add(*args):
    O={}
    for A in args:
        for p,z in A.items(): O[p]=O.get(p,0)+z
    return {p:z for p,z in tidy(O).items() if z!=0}
def scale(A,z): return tidy({p:c*z for p,c in A.items()})
def mul(A,B,lo=MIN):
    O={}
    for p,z in A.items():
        for q,vv in B.items():
            if lo<=p+q<=MAX: O[p+q]=O.get(p+q,0)+z*vv
    return {p:z for p,z in tidy(O).items() if z!=0}
def der(A): return {p:dx(z) for p,z in A.items() if dx(z)!=0}
def poly(z):
    return {int(k[0]):ep(v) for k,v in s.Poly(s.expand(z),n).terms()}
def invlin(c): return {-1-j:s.Rational(1,2)*(-s.Rational(c,2))**j for j in range(DEFECT+8)}

def arradd(*As):
    O={}
    for A in As:
        for q,(cc,ss) in A.items():
            oc,os=O.get(q,({},{})); O[q]=(add(oc,cc),add(os,ss))
    return O
def arrscale(A,z): return {q:(scale(cc,z),scale(ss,z)) for q,(cc,ss) in A.items()}
def TT(A,lo=MIN):
    O={}
    for q,(cc,ss) in A.items():
        ell={1:-u,0:l-u}; freq={1:tau,0:q*tau}
        O[q]=(add(der(cc),mul(ell,cc),scale(mul(freq,ss),-1)),
              add(der(ss),mul(ell,ss),mul(freq,cc)))
    return {q:(tidy(cc,lo),tidy(ss,lo)) for q,(cc,ss) in O.items()}
def MM(A,uu,vv):
    O={}
    for q,(cc,ss) in A.items():
        O=arradd(O,{q+1:(scale(add(scale(cc,uu),scale(ss,-vv)),s.Rational(1,2)),
                             scale(add(scale(cc,vv),scale(ss,uu)),s.Rational(1,2))),
                    q-1:(scale(add(scale(cc,uu),scale(ss,vv)),s.Rational(1,2)),
                             scale(add(scale(cc,-vv),scale(ss,uu)),s.Rational(1,2)))})
    return O
def Mr(A,j):
    for _ in range(j): A=MM(A,x,y)
    return A
xi1=dx(x)-tau*y; xi2=dx(y)+tau*x
eta1=dx(xi1)-tau*xi2; eta2=dx(xi2)+tau*xi1
K=x*x+y*y
k2=rg['k2']; jets[k2]=('k2',0)
def QQ(A,j,need=MIN):
    O=arrscale(Mr(TT(TT(A,need-1),need),j),j+1)
    O=arradd(O,arrscale(Mr({q:(tidy(cc,need),tidy(ss,need)) for q,(cc,ss) in A.items()},j),s.Rational(j+1,4)*K))
    if j:
        O=arradd(O,arrscale(Mr(MM(TT(A,need),xi1,xi2),j-1),j*(j+1)),
                   arrscale(Mr(MM(A,eta1,eta2),j-1),s.Rational(j*(j+1),4)))
    if j>=2: O=arradd(O,arrscale(Mr(MM(MM(A,xi1,xi2),xi1,xi2),j-2),s.Rational(5*j*(j-1)*(j+1),24)))
    if j==0: O=arradd(O,arrscale(A,k2))
    return O

wall={1:{1:a,2:tau*u/2-v,3:c,4:d1,5:r1,6:t1,7:h1,8:j1},
      2:{1:e,2:tau*u/2+v,3:g,4:d2,5:r2,6:t2,7:h2,8:j2}}
@lru_cache(None)
def comp(i,m,h):
    if h==0: return s.Integer(m==0)
    return ep(sum(wall[i].get(j,0)*comp(i,m-j,h-1) for j in range(1,m+1)))
def bn(z,h):
    O=s.Integer(1)
    for j in range(h): O*=z-j
    return s.expand(O/s.factorial(h))
@lru_cache(None)
def DD(j,q,h):
    return poly(sum((-1)**(h-vv)*bn(n+s.Rational(j+q,2),vv)*bn(s.Rational(j-q,2),h-vv) for vv in range(h+1)))
cos=[1,0,-1,0];sin=[0,1,0,-1]
def wallU(i,k,Vs):
    O={}
    for j in range(k):
        for q,(cc,ss) in Vs[j].items():
            for h in range(1,k-j+1):
                phase=h+(q if i==2 else 0)
                val=add(scale(cc,cos[phase%4]),scale(ss,sin[phase%4]))
                O=add(O,scale(mul(DD(j,q,h),val,lo=k-DEFECT),comp(i,k-j,h)))
    return O

# Full marked-origin constant freedom is used to replace DeltaLambda,
# DeltaV by Lambda,V. I=I0/w, J=IR/w, V=Vaux. This is a legal n-dependent
# choice of C because the integrated second period is independent of C.
A=(a*a-e*e)/2
r1={0:PR.one, **{-j-1:PR((-2)**j) for j in range(DEFECT+5)}}
inv2={-j-1:PR((-2)**j) for j in range(DEFECT+5)}
inv1={-j-1:PR((-1)**j) for j in range(DEFECT+5)}
Z=add(scale(mul({2:PR.one},r1),-A),scale(mul({1:PR.one},r1),-I),
      scale(mul({1:PR.one},inv2),-V),scale(mul(mul({1:PR.one},inv1),inv2),-2*J))
H4=a**4-6*a*a*e*e+e**4
Z2={4:H4/24,3:I*A+H4/4-a*e*v,2:K2,1:K1}
Vs=[{}, {}, {}, {}, {4:({}, {0:K1})}]
start=time.time()
for j in range(5,8):
    Gj=arrscale(arradd(*(QQ(Vs[j-2-aa],aa,j-DEFECT+1) for aa in range(j-1))),-1)
    Vj={}
    for qq in range(2-j,j,2):
        cc,ss=Gj.get(qq,({},{})); inv=scale(invlin(j+qq),s.Rational(1,j-qq))
        Vj[qq]=(tidy(mul(cc,inv),j-DEFECT),tidy(mul(ss,inv),j-DEFECT))
    U1=wallU(1,j,Vs);U2=wallU(2,j,Vs)
    hc=scale(add(U1,*(cc for cc,ss in Vj.values())),-1)
    if j%2: hs=scale(add(U2,*(scale(ss,sin[qq%4]) for qq,(cc,ss) in Vj.items())),-sin[j%4])
    elif j==2: hs=Z
    elif j==4: hs=Z2
    else: hs={}
    Vj[j]=(tidy(hc,j-DEFECT),tidy(hs,j-DEFECT))
    Vs.append(Vj)
    print('row',j,'seconds',round(time.time()-start,2),'terms',sum(len(ep(z)) for pair in Vj.values() for co in pair for z in co.values()),flush=True)

GG=arrscale(arradd(*(QQ(Vs[6-aa],aa,9-DEFECT) for aa in range(7))),-1)
WALL=add(wallU(1,8,Vs),scale(wallU(2,8,Vs),-1))
BULK={}
for qq,den in [(-6,14),(-2,10),(2,6),(6,2)]:
    cc=GG.get(qq,({},{}))[0]
    # denominator den*(n+(6+q)/2)
    BULK=add(BULK,scale(mul(cc,invlin(8+qq)),s.Rational(2,den)))
EN=add(WALL,BULK)
EN=tidy(EN,8-DEFECT,8)
lines=['# Full E_n Laurent coefficients; AUTHOR_UNVERIFIED computational audit',
       '# tau prime = -2*l*tau; delta=tau*u; I=I0/w,J=IR/w,V=Vaux',
       '# All actual curvature/wall variables retained symbolically.']
for p in range(8,7-DEFECT,-1):
    z=ep(EN.get(p,0))
    lines.append('E'+str(p)+' = '+str(z.as_expr()))
    print('E',p,'terms',len(ep(z)),'chars',len(str(z.as_expr())),flush=True)
OUT.with_suffix('.txt').write_text('\n\n'.join(lines)+'\n')
OUT.with_suffix('.json').write_text(json.dumps({'defect':DEFECT,'seconds':time.time()-start,'coefficients':{str(p):str(ep(EN.get(p,0)).as_expr()) for p in range(8,7-DEFECT,-1)}},indent=2))
cert=['# Exact finite expansion certificate, AUTHOR_UNVERIFIED',
      '# W_p=[n^p](U1,8-U2,8), B_p=[n^p](complete projected bulk)']
for pp in range(8,7-DEFECT,-1):
    cert.extend(['W'+str(pp)+' = '+str(ep(WALL.get(pp,0)).as_expr()),
                 'B'+str(pp)+' = '+str(ep(BULK.get(pp,0)).as_expr())])
OUT.with_name(OUT.name+'_certificate').with_suffix('.txt').write_text('\n\n'.join(cert)+'\n')
print('OUTPUT',str(OUT),flush=True)
