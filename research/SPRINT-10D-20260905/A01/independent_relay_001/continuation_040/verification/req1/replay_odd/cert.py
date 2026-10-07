from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys
L=32;N=200;lim=N+18
ja,ya=jy(a,lim);jb,yb=jy(b,lim)
er=[];ei=[]
for l in range(lim+1):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    er.append((jb[l]*ja[l]+yb[l]*ya[l])/den);ei.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
er[0]=q;er[3]=q**4*(15-6*b*b)/(15-6*a*a);ei[0]=ei[3]=I(0)
alpha=-1/(a*b);beta=-1/(b*b*er[3]);gamma=-1/(a*a);v=I('.1')
assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9) and D('-2.1')<gamma.lo<gamma.hi<D(-2)
def df(n):
    r=1
    for j in range(n,0,-2):r*=j
    return r
radial_checks=[]
for x,j,y in [(a,ja,ya),(b,jb,yb)]:
    rat=x*y[L]/((2*L-1)*y[L-1]);norm=(-y[L])*x**(L+1)/df(2*L-1)
    assert I('.97').lo<rat.lo and rat.hi<1
    assert 1<norm.lo<norm.hi<2
    radial_checks.append({'ratio32':rat.out(),'normalized_y32':norm.out()})
small=I(F(4*7**65,df(65)*df(63)))
assert small.hi<D('1e-20')
rho=I('1e-18');qp=I('.105');ar=I(F(21,800))
Qre=I(F(16,5))*(3*ar*qp**3+qp**2+qp**4+qp**6)
Qtail=(Qre*(1+rho)+I('10.24')*rho+I('.84')*rho*qp**3)/(1-I('1.001')*rho)
assert Qtail.hi<D('.04')
def mc(l):
    r={l+3:F(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5))}
    if l>=1:r[l+1]=F(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5))
    if l>=2:r[l-1]=F(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3))
    if l>=3:r[l-3]=F(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1))
    assert sum(r.values())==1 and all(x>=0 for x in r.values())
    return {j:I(x) for j,x in r.items()}
M=[mc(l) for l in range(lim+1)]
def mm(r,c):return M[c].get(r,I(0)) if 0<=c<=lim else I(0)
fr=[];fi=[]
for l in range(lim+1):
    xx=(2*l+1)*(jb[l]-er[l]*ja[l]);yy=-(2*l+1)*ei[l]*ja[l]
    if l in (0,3):xx=yy=I(0)
    fr.append([xx,-yy,-xx,yy][l%4]);fi.append([yy,xx,-yy,-xx][l%4])
def A(r,c,u):
    if r==0:return I(0)
    z=alpha*ei[r] if r==c else I(0)
    z=z+v*(alpha*er[r]-beta*er[c])*mm(r,c)+u*(alpha*ei[r]+beta*ei[c])*mm(r,c)
    z=z+(u*u+v*v)*beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
    return z
def rhs(r,u,ph=0):
    if r==0:return I(0)
    rr,ii=(fr,fi) if ph==0 else (fi,[-x for x in fr])
    return (alpha*ii[r]+u*beta*sum((mm(r,c)*ii[c] for c in range(max(0,r-3),r+4)),I(0))-v*beta*sum((mm(r,c)*rr[c] for c in range(max(0,r-3),r+4)),I(0)))/gamma
D0=[A(n+3,n,I(0)) for n in range(L)]
assert all(not d.lo<=0<=d.hi for d in D0)
def row(n,u):
    r=n+3;den=D0[n] if n<L else A(r,n,u)
    return {c:A(r,c,u)/den for c in range(max(0,n-3),n+10)},[rhs(r,u,ph)/den for ph in [0,1]]
def invert(mat):
    m=len(mat);a=[r[:]+[D(i==j) for j in range(m)] for i,r in enumerate(mat)]
    for j in range(m):
        z=max(range(j,m),key=lambda i:abs(a[i][j]));assert a[z][j]!=0
        a[z],a[j]=a[j],a[z];pv=a[j][j]
        for c in range(2*m):a[j][c]/=pv
        for i in range(m):
            if i==j:continue
            f=a[i][j]
            if f:
                for c in range(2*m):a[i][c]-=f*a[j][c]
    return [r[m:] for r in a]
def precondition(ul,uh):
    ui=I(ul,uh);um=I((D(ul)+D(uh))/2)
    hm=[row(n,um)[0] for n in range(L)]
    R=invert([[hm[n].get(c,I(0)).mid() for c in range(L)] for n in range(L)])
    hh=[row(n,ui)[0] for n in range(L)]
    mx=D(0);pmax=D(1)
    for i in range(L):
        sm=D(0);ps=D(0)
        for vv in R[i]:ps=UP.add(ps,vv.copy_abs())
        pmax=max(pmax,ps)
        for c in range(L+9):
            val=sum((I(R[i][j])*hh[j].get(c,I(0)) for j in range(L)),I(0))
            if c==i:val=val-1
            sm=UP.add(sm,val.mag())
        mx=max(mx,sm)
    return max(mx,Qtail.hi),pmax
cells=[]
def cover(lo,hi,depth=0):
    qq,pp=precondition(lo,hi)
    if qq<D('.8'):
        cells.append({'u':[str(lo),str(hi)],'q':str(qq),'Pnorm':str(pp)});return
    assert depth<12
    mid=(lo+hi)/2;cover(lo,mid,depth+1);cover(mid,hi,depth+1)


def solve_point(u):
    rr=[row(n,I(u)) for n in range(N+1)]
    mat=[[r.get(c,I(0)).mid() for c in range(N+1)]+[g[0].mid(),g[1].mid()] for r,g in rr]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+3):mat[i][c]-=f*mat[j][c]
    hs=[]
    for ph in [0,1]:
        h=[D(0)]*(N+1)
        for j in range(N,-1,-1):h[j]=(mat[j][N+1+ph]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
        hs.append(h)
    qq,pp=precondition(D(u),D(u));assert qq<1
    errors=[];compat=[]
    tail=I(F(20000*70**(N+4),df(2*(N+4)-1)))
    for ph,h in enumerate(hs):
        residual=tail.hi
        for n in range(N+4):
            r,g=row(n,I(u));z=sum((val*I(h[c]) for c,val in r.items() if c<=N),I(0))-g[ph]
            residual=max(residual,z.mag())
        err=(I(pp)*I(residual)/(1-I(qq))).hi
        errors.append(str(err));col=[]
        for r in [1,2]:
            z=sum((A(r,c,I(u))*I(h[c]) for c in range(r+7)),I(0))-rhs(r,I(u),ph)
            rowsum=sum((I(A(r,c,I(u)).mag()) for c in range(r+7)),I(0))
            ee=(rowsum*I(err)).hi;col.append(z+I(-ee,ee))
        compat.append(col)
    det=compat[0][0]*compat[1][1]-compat[1][0]*compat[0][1]
    return {'u':str(u),'inverse_q':str(qq),'inverse_Pnorm':str(pp),'global_solution_errors':errors,'compatibility_matrix':[[compat[0][j].out(),compat[1][j].out()] for j in [0,1]],'determinant':det.out()}

ns=globals()
def appsolve(rows,force):
    mat=[[rows[n].get(c,I(0)).mid() for c in range(N+1)]+[force[n].mid()] for n in range(N+1)]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+2):mat[i][c]-=f*mat[j][c]
    h=[D(0)]*(N+1)
    for j in range(N,-1,-1):h[j]=(mat[j][-1]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
    return h
def a2(r,c):return beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
def a1(r,c,u):return (alpha*ei[r]+beta*ei[c])*mm(r,c)+2*u*a2(r,c)
def r1(r):return beta*sum((mm(r,c)*ns['fi'][c] for c in range(max(0,r-3),r+4)),I(0))/gamma

um=I('.085');delta=I('.005');ui=I('.08','.09');degree=12
rows=[row(n,um)[0] for n in range(N+1)]
rrange=[1]+list(range(3,N+7))
cache={r:{c:(A(r,c,um),a1(r,c,um),a2(r,c)) for c in range(max(0,r-6),min(N,r+6)+1)} for r in rrange}
den0=[ns['D0'][n] if n<L else A(n+3,n,um) for n in range(N+1)]
hs=[appsolve(rows,[rhs(n+3,um,0)/den0[n] for n in range(N+1)])]
for m in range(1,degree+1):
    force=[]
    for n in range(N+1):
        r=n+3
        val=r1(r) if m==1 else I(0)
        val=val-sum((co[1]*I(hs[m-1][c]) for c,co in cache[r].items()),I(0))
        if m>=2:val=val-sum((co[2]*I(hs[m-2][c]) for c,co in cache[r].items()),I(0))
        force.append(val/den0[n])
    hs.append(appsolve(rows,force))
def polyfull(r):
    out=[]
    for m in range(degree+3):
        val=I(0)
        for c,co in cache[r].items():
            for j in range(3):
                if 0<=m-j<=degree:val=val+co[j]*I(hs[m-j][c])
        if m==0:val=val-rhs(r,um,0)
        if m==1:val=val-r1(r)
        out.append(val)
    return out
res=I(F(20000*70**(N+4),df(2*(N+4)-1))).hi;where=-1
for n in range(N+4):
    co=polyfull(n+3)
    den=ns['D0'][n] if n<L else A(n+3,n,ui)
    assert not den.lo<=0<=den.hi
    val=sum((I(x.mag())*delta**j for j,x in enumerate(co)),I(0))/I(min(abs(den.lo),abs(den.hi)))
    if val.hi>res:res=val.hi;where=n
cp=polyfull(1)
err=(I(8)*I(res)).hi
rowsum=sum((I(A(1,c,ui).mag()) for c in range(8)),I(0))
variation=sum((I(cp[j].mag())*delta**j for j in range(1,degree+3)),I(0))
extra=variation+rowsum*I(err)
bound=cp[0]+I(-extra.hi,extra.hi)
out={'scope':'Actual C00 for every u in [.08,.09], fixed angular N200, parameter-polynomial approximate solutions with FULL residual and infinite-tail error','degree_in_u':degree,'N':N,'parameter':['.08','.09'],'uniform_inverse_upper':'8','normalized_residual_upper':str(res),'max_row_n':where,'solution_error_upper':str(err),'center_C00':cp[0].out(),'C00_polynomial_variation_upper':str(variation.hi),'low_row_sum_upper':str(rowsum.hi),'C00_enclosure':bound.out(),'positive':bound.lo>0,'radial_matrix_source_sha256':'85306e5aea00b3b256ee60264c1792530d3616a282cfcc5898669b12c81df71d','prior_linear_enclosure':'ODD.json (inconclusive, preserved)'}
(p/'ODD2.json').write_bytes(json.dumps(out,indent=2).encode())
(p/'h2.json').write_bytes(json.dumps({'u':'.085','h':[[str(x) for x in h] for h in hs]}).encode())
print(json.dumps(out),flush=True)

assert bound.lo>D(202) and bound.hi<D(242)

