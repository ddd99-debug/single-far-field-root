"""Independently regenerate E3 powers n^8..n^5 from the complete finite row.
Default-tier pharos compute only. No sampling, no physical realization.
Hard internal 180-second alarm; partial progress is saved on interruption.
"""
from pathlib import Path
from functools import lru_cache
import json, signal, time
import sympy as S

root=Path(__file__).resolve().parents[1]
out=root/'computation/stage11a_round06_regenerate_high.json'
start=time.monotonic()
progress={'status':'RUNNING','rows_completed':[],'n3_checked':False}
def save():
    progress['elapsed_seconds']=round(time.monotonic()-start,3)
    out.write_text(json.dumps(progress,indent=2)+'\n')
def alarm_handler(*args):
    progress['status']='BOUNDED_TIMEOUT'; save(); raise SystemExit(2)
signal.signal(signal.SIGALRM,alarm_handler); signal.alarm(180)
sym={}
def atom(name):
    if name not in sym: sym[name]=S.Symbol(name)
    return sym[name]
a,e,tau,u,l,x,y,I,J,V,K1,K2,v,c,g,d1,d2=[atom(z) for z in
    ('a','e','tau','u','l','x','y','I','J','V','K1','K2','v','c','g','d1','d2')]
derivative_map={tau:-2*l*tau}
def d_atom(z):
    if z not in derivative_map: derivative_map[z]=atom(str(z)+'_s')
    return derivative_map[z]
@lru_cache(maxsize=12000)
def ds(expr):
    return S.expand(sum(S.diff(expr,z)*d_atom(z) for z in expr.free_symbols))
def clean(P,lo=-100):
    return {p:S.expand(vv) for p,vv in P.items() if p>=lo and vv!=0}
def add(*Ps,lo=-100):
    R={}
    for P in Ps:
        for p,vv in P.items():
            if p>=lo: R[p]=R.get(p,0)+vv
    return clean(R,lo)
def scale(P,z,shift=0,lo=-100):
    return clean({p+shift:z*vv for p,vv in P.items() if p+shift>=lo},lo)
def mul(P,Q,lo=-100):
    R={}
    for p,z in P.items():
        for q,t in Q.items():
            if p+q>=lo: R[p+q]=R.get(p+q,0)+z*t
    return clean(R,lo)
def pairadd(A,B,lo=-100): return (add(A[0],B[0],lo=lo),add(A[1],B[1],lo=lo))
def arrayadd(*As,lo=-100):
    R={}
    for Z in As:
        for q,pair in Z.items(): R[q]=pairadd(R.get(q,({},{})),pair,lo)
    return R
def arrayscale(A,z,lo=-100):
    return {q:(scale(C,z,lo=lo),scale(D,z,lo=lo)) for q,(C,D) in A.items()}
def transport(A):
    R={}
    for q,(C,D) in A.items():
        R[q]=(add({p:ds(z) for p,z in C.items()},scale(C,l-u),scale(C,-u,1),scale(D,-tau*q),scale(D,-tau,1)),
              add({p:ds(z) for p,z in D.items()},scale(D,l-u),scale(D,-u,1),scale(C,tau*q),scale(C,tau,1)))
    return R
def multlin(A,b0,c0):
    R={}
    for q,(C,D) in A.items():
        high=(scale(add(scale(C,b0),scale(D,-c0)),S.Rational(1,2)),scale(add(scale(C,c0),scale(D,b0)),S.Rational(1,2)))
        low=(scale(add(scale(C,b0),scale(D,c0)),S.Rational(1,2)),scale(add(scale(C,-c0),scale(D,b0)),S.Rational(1,2)))
        R[q+1]=pairadd(R.get(q+1,({},{})),high)
        R[q-1]=pairadd(R.get(q-1,({},{})),low)
    return R
def mpow(A,b0,c0,count):
    for j in range(count): A=multlin(A,b0,c0)
    return A
xi1=ds(x)-tau*y; xi2=ds(y)+tau*x
eta1=ds(xi1)-tau*xi2; eta2=ds(xi2)+tau*xi1
k2=atom('k2')
def Qop(q,A,lo):
    terms=[arrayscale(mpow(transport(transport(A)),x,y,q),q+1,lo),
           arrayscale(mpow(A,x,y,q),(q+1)*(x*x+y*y)/4,lo)]
    if q:
        terms += [arrayscale(mpow(multlin(transport(A),xi1,xi2),x,y,q-1),q*(q+1),lo),
                  arrayscale(mpow(multlin(A,eta1,eta2),x,y,q-1),S.Rational(q*(q+1),4),lo)]
    if q>=2: terms += [arrayscale(mpow(mpow(A,xi1,xi2,2),x,y,q-2),S.Rational(5*q*(q-1)*(q+1),24),lo)]
    if q==0: terms += [arrayscale(A,k2,lo)]
    return arrayadd(*terms,lo=lo)
walls={1:{2:a,3:tau*u/2-v,4:c,5:d1},2:{2:e,3:tau*u/2+v,4:g,5:d2}}
for wi in (1,2):
    for r in range(6,10): walls[wi][r]=atom('wall'+str(wi)+'_'+str(r))
@lru_cache(None)
def comps(wi,m,h):
    if h==0: return S.Integer(m==0)
    if m<h: return S.Integer(0)
    return S.expand(sum(walls[wi][j+1]*comps(wi,m-j,h-1) for j in range(1,m-h+2)))
N=S.Symbol('N')
@lru_cache(None)
def falling(c0,r):
    return S.prod(N+c0-j for j in range(r))/S.factorial(r)
@lru_cache(None)
def wall_n(j,q,h):
    b0=(j-q)//2; c0=(j+q)//2
    z=S.expand(sum((-1)**(h-r)*falling(c0,r)*S.binomial(b0,h-r) for r in range(h+1)))
    return {int(p[0]):vv for p,vv in S.Poly(z,N).terms() if vv}
def sn(j): return [0,1,0,-1][j%4]
def cs(j): return [1,0,-1,0][j%4]
columns={0:{0:({}, {0:S.Integer(1)})}}
def wallrow(wi,r,lo):
    terms=[]
    for j,A in columns.items():
        if j>=r: continue
        for q,(C,D) in A.items():
            for h in range(1,r-j+1):
                angle=h if wi==1 else q+h
                P=add(scale(C,cs(angle)),scale(D,sn(angle)))
                if P: terms.append(scale(mul(wall_n(j,q,h),P,lo),comps(wi,r-j,h),lo=lo))
    return add(*terms,lo=lo)
def inverse_pair(P,j,q,lo):
    b0=S.Rational(j+q,2); den=2*(j-q)
    def one(Z):
        R={}
        for p,z in Z.items():
            for power in range(lo,p):
                rr=p-power-1
                R[power]=R.get(power,0)+z*(-b0)**rr/den
        return clean(R,lo)
    return one(P[0]),one(P[1])
H4=a**4-6*a*a*e*e+e**4
H6=a**6-15*a**4*e*e+15*a*a*e**4-e**6
Lam=(a*a-e*e)/2
Z1={2:-Lam,1:-Lam-I,0:2*Lam-I-V,-1:-4*Lam+2*I-2*J+2*V}
Z2={4:H4/24,3:I*Lam+H4/4-a*e*v,2:K2,1:K1}
for j in range(1,8):
    lo=j-3
    src=arrayadd(*[arrayscale(Qop(q,columns[j-2-q],lo+1),-1,lo+1) for q in range(j-1)],lo=lo+1)
    result={q:inverse_pair(src.get(q,({},{})),j,q,lo) for q in range(2-j,j,2)} if j>=2 else {}
    U1=wallrow(1,j,lo); U2=wallrow(2,j,lo)
    topC=scale(add(U1,*[C for C,D in result.values()],lo=lo),-1)
    if j%2:
        topS=scale(add(U2,*[scale(D,sn(q)) for q,(C,D) in result.items()],lo=lo),-sn(j))
    else: topS=Z1 if j==2 else Z2 if j==4 else {}
    result[j]=(topC,clean(topS,lo)); columns[j]=result
    progress['rows_completed'].append(j); save()
    print('completed relative row',j,flush=True)
src=arrayadd(*[arrayscale(Qop(q,columns[6-q],6),-1,6) for q in range(7)],lo=6)
wall=add(wallrow(1,8,5),scale(wallrow(2,8,5),-1),lo=5)
bulk={}
for q,div,r0 in [(-6,14,1),(-2,10,3),(2,6,5),(6,2,7)]:
    for p,z in src[q][0].items():
        for pp in range(5,p):
            bulk[pp]=bulk.get(pp,0)+z*S.Rational((-r0)**(p-pp-1),div)
bulk=clean(bulk,5)
B=(2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2
   +tau*(a*ds(a)-e*ds(e))-a*e*tau*tau-ds(a)*ds(e)-tau*(ds(a)*y+ds(e)*x)
   -3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2
   +u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*ds(a*e)-ds(a)*x+ds(e)*y+ds(v))+v*tau*tau)
Q=d1-d2+B
At3=lambda z:tau*(ds(z)+6*u*z)
expected={8:S.Integer(0),7:S.Integer(0),6:At3(H6)/720,
          5:At3(7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)-5*a**4*(tau*(ds(I)+2*u*I)-Q)/24}
progress['checks']={}
certificate=[]
for p in (8,7,6,5):
    W=S.expand(wall.get(p,0)); BB=S.expand(bulk.get(p,0)); residual=S.expand(W+BB-expected[p])
    progress['checks']['complete_coefficient_'+str(p)]=residual==0
    if residual!=0: progress['checks']['residual_'+str(p)]=str(residual)
    certificate += ['W'+str(p)+' = '+str(W),'B'+str(p)+' = '+str(BB)]
(root/'computation/stage11a_round06_regenerated_certificate.txt').write_text('\n\n'.join(certificate)+'\n')
progress['status']='EXACT_FINITE_REGENERATION_COMPLETE'; save(); signal.alarm(0)
print(json.dumps(progress,indent=2))
