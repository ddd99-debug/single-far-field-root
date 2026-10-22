"""Independent finite recurrence generation; no author coefficient input.

Exact QQ differential polynomial arithmetic; Laurent windows in the parameter.
Run only through: pharos compute computation/stage11r2a_a06_generate.py
All outputs are NEW files in computation/stage11r2a_a06_generated/.
"""
import json, time, hashlib
from pathlib import Path
from functools import lru_cache
from fractions import Fraction
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

OUT=Path(__file__).parent/'stage11r2a_a06_generated'
OUT.mkdir(exist_ok=True)
START=time.monotonic()
chains=['a','e','c','g','d1','d2','r1','r2','t1','t2','h1','h2','z1','z2',
        'l','u','v','x','y','I','J','V','K1','K2','K0','Km1']
names=['tau','k2']
successor={}
for base in chains:
    seq=[base]+[base+str(j) for j in range(1,9)]
    names.extend(seq)
    successor.update(zip(seq,seq[1:]))
assert len(names)==len(set(names))
PR,*gens=ring(','.join(names),QQ)
env=dict(zip(names,gens)); globals().update(env)
idx={s:i for i,s in enumerate(names)}
succ={idx[s]:idx[t] for s,t in successor.items()}
zero=PR.zero; one=PR.one
def D(p):
    ans={}
    for mon,coef in p.items():
        for i,power in enumerate(mon):
            if not power or i==idx['k2']: continue
            nm=list(mon)
            if i==idx['tau']:
                nm[idx['l']]+=1; val=-2*power*coef
            else:
                if i not in succ: raise ValueError('Insufficient jet: '+names[i])
                nm[i]-=1; nm[succ[i]]+=1; val=power*coef
            nm=tuple(nm); ans[nm]=ans.get(nm,QQ.zero)+val
    return PR.from_dict({m:c for m,c in ans.items() if c})
def A(j,p): return tau*(D(p)+2*j*u*p)
def addto(dic,key,val):
    if val:
        new=dic.get(key,zero)+val
        if new: dic[key]=new
        elif key in dic: del dic[key]
def plus(*arrays):
    out={}
    for ar in arrays:
        for key,val in ar.items(): addto(out,key,val)
    return out
def scale(ar,p): return {key:val*p for key,val in ar.items() if val*p}
def trim(ar,low): return {key:val for key,val in ar.items() if key[0]>=low and val}
def T(ar):
    out={}
    for (power,q,cs),val in ar.items():
        addto(out,(power,q,cs),D(val)+(l-u)*val)
        addto(out,(power+1,q,cs),-u*val)
        sign=1 if cs==0 else -1
        addto(out,(power,q,1-cs),sign*q*tau*val)
        addto(out,(power+1,q,1-cs),sign*tau*val)
    return out
def M(ar,b,c):
    out={}
    for (power,q,cs),val in ar.items():
        if cs==0:
            for shift,cc,ss in [(1,b,c),(-1,b,-c)]:
                addto(out,(power,q+shift,0),val*cc/2)
                addto(out,(power,q+shift,1),val*ss/2)
        else:
            for shift,cc,ss in [(1,-c,b),(-1,c,b)]:
                addto(out,(power,q+shift,0),val*cc/2)
                addto(out,(power,q+shift,1),val*ss/2)
    return out
def Mr(ar,count):
    for _ in range(count): ar=M(ar,x,y)
    return ar
xi1=D(x)-tau*y; xi2=D(y)+tau*x
eta1=D(xi1)-tau*xi2; eta2=D(xi2)+tau*xi1
def Q(ar,q):
    terms=[scale(Mr(T(T(ar)),q),PR(q+1)),
           scale(Mr(ar,q),(q+1)*(x*x+y*y)/4)]
    if q:
        terms += [scale(Mr(M(T(ar),xi1,xi2),q-1),PR(q*(q+1))),
                  scale(Mr(M(ar,eta1,eta2),q-1),PR(QQ(q*(q+1),4)))]
    if q>=2:
        terms += [scale(Mr(M(M(ar,xi1,xi2),xi1,xi2),q-2),
                        PR(QQ(5*q*(q-1)*(q+1),24)))]
    if q==0: terms.append(scale(ar,k2))
    return plus(*terms)

# Small parameter polynomials: exact rational coefficient dictionaries.
def nmul(p,q):
    out={}
    for i,a0 in p.items():
        for j,b0 in q.items(): out[i+j]=out.get(i+j,Fraction(0))+a0*b0
    return {i:v0 for i,v0 in out.items() if v0}
@lru_cache(None)
def binom_n(shift,h):
    p={0:Fraction(1)}
    for i in range(h): p=nmul(p,{1:Fraction(1,i+1),0:Fraction(shift-i,i+1)})
    return p
def binom_int(b,h):
    p=Fraction(1)
    for i in range(h): p*=Fraction(b-i,i+1)
    return p
@lru_cache(None)
def wallpoly(j,q,h):
    out={}
    for v0 in range(h+1):
        mul=(-1)**(h-v0)*binom_int((j-q)//2,h-v0)
        for p,cf in binom_n((j+q)//2,v0).items():
            out[p]=out.get(p,Fraction(0))+mul*cf
    return {p:QQ(cf.numerator,cf.denominator) for p,cf in out.items() if cf}
fw={1:{2:a,3:tau*u/2-v,4:c,5:d1,6:r1,7:t1,8:h1,9:z1},
    2:{2:e,3:tau*u/2+v,4:g,5:d2,6:r2,7:t2,8:h2,9:z2}}
@lru_cache(None)
def comp(i,m,h):
    if h==0: return one if m==0 else zero
    if m<h: return zero
    return sum((fw[i][v0+1]*comp(i,m-v0,h-1)
                for v0 in range(1,m-h+2)),zero)
def cosq(j): return (1,0,-1,0)[j%4]
def sinq(j): return (0,1,0,-1)[j%4]
def wall(Vs,r,low):
    out1={}; out2={}
    for j,ar in enumerate(Vs):
        for (power,q,cs),value in ar.items():
            for h in range(1,r-j+1):
                trig1=(cosq(h),sinq(h))[cs]
                trig2=(cosq(q+h),sinq(q+h))[cs]
                if not (trig1 or trig2): continue
                c1=comp(1,r-j,h)*trig1
                c2=comp(2,r-j,h)*trig2
                for p,cf in wallpoly(j,q,h).items():
                    if power+p<low: continue
                    addto(out1,power+p,cf*c1*value)
                    addto(out2,power+p,cf*c2*value)
    return out1,out2
def bulk(Vs,j,low):
    return trim(scale(plus(*(Q(Vs[j-2-q],q) for q in range(j-1))),-one),low)
def inverse(ar,j,low):
    out={}
    for (power,q,cs),val in ar.items():
        assert q<j and q>=2-j and (q-j)%2==0,(j,q)
        for r in range(max(0,power-low)):
            pp=power-1-r
            if pp<low: break
            cf=QQ((-1)**r*(j+q)**r,(j-q)*2**(r+1))
            addto(out,(pp,q,cs),cf*val)
    return out
def row(Vs,j,state=None):
    low=j-5
    raw=bulk(Vs,j,low+1) if j>1 else {}
    ar=inverse(raw,j,low)
    U1,U2=wall(Vs,j,low)
    for p,val in U1.items(): addto(ar,(p,j,0),-val)
    for (p,q,cs),val in list(ar.items()):
        if q<j and cs==0: addto(ar,(p,j,0),-val)
    if j%2:
        for p,val in U2.items(): addto(ar,(p,j,1),-sinq(j)*val)
        for (p,q,cs),val in list(ar.items()):
            if q<j and cs==1: addto(ar,(p,j,1),-sinq(j)*sinq(q)*val)
    elif state:
        for p,val in state.items():
            if p>=low: addto(ar,(p,j,1),val)
    print('row',j,'entries',len(ar),'terms',sum(map(len,ar.values())),
          'seconds',round(time.monotonic()-START,3),flush=True)
    return ar
Lam=(a*a-e*e)/2
H4=a**4-6*a*a*e*e+e**4
Zfirst={2:-Lam,1:-Lam-I,0:2*Lam-I-V,
        -1:-4*Lam+2*I-2*J+2*V,
        -2:8*Lam-4*I+6*J-4*V,
        -3:-16*Lam+8*I-14*J+8*V}
Zsecond={4:H4/24,3:I*Lam+H4/4-a*e*v,2:K2,1:K1,0:K0,-1:Km1}
def finish(Vs,r):
    low=r-5
    U1,U2=wall(Vs,r,low)
    W=plus(U1,scale(U2,PR(-1 if r%4==0 else 1)))
    raw=bulk(Vs,r,low+1)
    B={}
    for q in range(2-r,r,4):
        for (p,tag,cs),val in raw.items():
            if tag!=q or cs: continue
            for v0 in range(max(0,p-low)):
                pp=p-1-v0
                cf=QQ(2*(-1)**v0*(r+q)**v0,(r-q)*2**(v0+1))
                addto(B,pp,cf*val)
    return W,B,plus(W,B)
V2s=[{(0,0,1):one}]
for j in range(1,6): V2s.append(row(V2s,j,Zfirst if j==2 else None))
W2,B2,E2=finish(V2s,6)
print('second coefficients',[(j,len(E2.get(j,zero))) for j in range(6,0,-1)],flush=True)
V3s=V2s[:4]
for j in range(4,8): V3s.append(row(V3s,j,Zsecond if j==4 else None))
W3,B3,E3=finish(V3s,8)
print('third coefficients',[(j,len(E3.get(j,zero))) for j in range(8,2,-1)],flush=True)
output={'method':'independent exact QQ recurrence; NO coefficient table inputs',
        'names':names,'elapsed_seconds':time.monotonic()-START,
        'W2':{str(j):str(W2.get(j,zero)) for j in range(6,0,-1)},
        'B2':{str(j):str(B2.get(j,zero)) for j in range(6,0,-1)},
        'E2':{str(j):str(E2.get(j,zero)) for j in range(6,0,-1)},
        'W3':{str(j):str(W3.get(j,zero)) for j in range(8,2,-1)},
        'B3':{str(j):str(B3.get(j,zero)) for j in range(8,2,-1)},
        'E3':{str(j):str(E3.get(j,zero)) for j in range(8,2,-1)}}
(OUT/'raw_coefficients.json').write_text(json.dumps(output,indent=2)+'\n')
with (OUT/'RAW_CERTIFICATE.md').open('w') as fh:
    fh.write('# Independent finite-row coefficients\n\nAUTHOR_UNVERIFIED computational evidence.\n')
    for label in ['W2','B2','E2','W3','B3','E3']:
        fh.write('\n## '+label+'\n\n```text\n')
        for j,value in output[label].items(): fh.write(label+'['+j+'] = '+value+'\n\n')
        fh.write('```\n')
print('COMPLETE',OUT,'seconds',round(time.monotonic()-START,3),flush=True)
