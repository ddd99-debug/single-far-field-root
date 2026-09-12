"""AUTHOR EXPLORATION, not an interval certificate or infinite-tail theorem.
Actual first-field second-order trace forcing; no arbitrary loads substituted.
"""
from pathlib import Path
from decimal import Decimal as D,getcontext
import importlib.util,json,time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
spec=importlib.util.spec_from_file_location('r17c2',p/'rad.py');rad=importlib.util.module_from_spec(spec);spec.loader.exec_module(rad)
getcontext().prec=300
a,b=rad.A,rad.B;eps=D('.1');zero=D(0)
class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z):self.r,self.i=r.r,r.i
        else:self.r,self.i=D(r),D(i)
    def __add__(x,y):y=Z(y);return Z(x.r+y.r,x.i+y.i)
    __radd__=__add__
    def __neg__(x):return Z(-x.r,-x.i)
    def __sub__(x,y):return x+-Z(y)
    def __rsub__(x,y):return Z(y)+-x
    def __mul__(x,y):y=Z(y);return Z(x.r*y.r-x.i*y.i,x.r*y.i+x.i*y.r)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=Z(y);dd=y.r*y.r+y.i*y.i
        return Z((x.r*y.r+x.i*y.i)/dd,(x.i*y.r-x.r*y.i)/dd)
    def mag(x):return (x.r*x.r+x.i*x.i).sqrt()
    def out(x):return [str(x.r),str(x.i)]
def solve(mat,gs):
    n=len(mat);m=len(gs);aa=[mat[j][:]+[g[j] for g in gs] for j in range(n)]
    for j in range(n):
        z=max(range(j,n),key=lambda i:abs(aa[i][j]));aa[z],aa[j]=aa[j],aa[z];pv=aa[j][j];assert pv
        for i in range(j+1,n):
            f=aa[i][j]/pv
            if f:
                for c in range(j,n+m):aa[i][c]-=f*aa[j][c]
    hs=[]
    for ph in range(m):
        h=[zero]*n
        for j in range(n-1,-1,-1):h[j]=(aa[j][n+ph]-sum(aa[j][c]*h[c] for c in range(j+1,n)))/aa[j][j]
        hs.append(h)
    return hs
class Eq:
    def __init__(s,N):
        s.N=N;s.lim=2*N+20
        s.ja,s.ya=rad.jy(a,s.lim);s.jb,s.yb=rad.jy(b,s.lim)
        s.E=[Z(jb,yb)/Z(ja,ya) for ja,ya,jb,yb in zip(s.ja,s.ya,s.jb,s.yb)]
        s.E[0]=Z(a/b);s.E[3]=Z((a/b)**4*(15-6*b*b)/(15-6*a*a))
        s.al=-1/(a*b);s.be=-1/(b*b*s.E[3].r);s.ga=-1/(a*a)
        s.M=[rad.zmul_column(l) for l in range(s.lim+1)]
        s.f=[]
        for l in range(s.lim+1):
            z=Z(s.jb[l])-s.E[l]*s.ja[l]
            s.f.append(z*[Z(1),Z(0,1),Z(-1),Z(0,-1)][l%4]*(2*l+1))
        s.f[0]=s.f[3]=Z()
    def m(s,r,c):return s.M[c].get(r,zero)
    def entry(s,r,c,u):
        if r==0:return zero
        E=s.E;z=s.al*E[r].i if r==c else zero
        z+=eps*(s.al*E[r].r-s.be*E[c].r)*s.m(r,c)+u*(s.al*E[r].i+s.be*E[c].i)*s.m(r,c)
        z+=(u*u+eps*eps)*s.be*sum(s.m(r,j)*E[j].i*cc for j,cc in s.M[c].items())
        return z
    def rhs(s,r,u,f):
        return (s.al*f[r].i+u*s.be*sum(s.m(r,c)*f[c].i for c in range(max(0,r-3),r+4))-eps*s.be*sum(s.m(r,c)*f[c].r for c in range(max(0,r-3),r+4)))/s.ga
    def run(s,u,fs=None):
        if fs is None:fs=[s.f,[z*Z(0,-1) for z in s.f]]
        mat=[];gs=[[] for _ in fs]
        for n in range(s.N+1):
            r=n+3;diag=s.entry(r,n,u);row=[zero]*(s.N+1)
            for c in range(max(0,n-3),min(s.N,n+9)+1):row[c]=s.entry(r,c,u)/diag
            mat.append(row)
            for g,f in zip(gs,fs):g.append(s.rhs(r,u,f)/diag)
        hs=solve(mat,gs)
        C=[[sum(s.entry(r,c,u)*h[c] for c in range(min(s.N,r+6)+1))-s.rhs(r,u,f) for h,f in zip(hs,fs)] for r in [0,1,2]]
        return hs,C
def det(C):return C[1][0]*C[2][1]-C[1][1]*C[2][0]
eq=Eq(80);lo=D('.08');hi=D('.09');fl=det(eq.run(lo)[1]);fh=det(eq.run(hi)[1])
rootlog=[]
for it in range(24):
    x=(lo*fh-hi*fl)/(fh-fl);fx=det(eq.run(x)[1]);rootlog.append([str(x),str(fx)])
    if abs(fx)<D('1e-100'):break
    lo,fl,hi,fh=hi,fh,x,fx
u=x
p.joinpath('C2_ROOT.json').write_bytes((json.dumps({'scope':'finite exploratory root, N=80','iterations':rootlog},indent=2)+'\n').encode('utf-8'))
print('finite root',str(u),flush=True)
def polys(n):
    ps=[[D(1)],[zero,D(1)]]
    for l in range(1,n):
        v=[zero]*(l+2)
        for j,c in enumerate(ps[-1]):v[j+1]+=(2*l+1)*c/(l+1)
        for j,c in enumerate(ps[-2]):v[j]-=l*c/(l+1)
        ps.append(v)
    return ps[:n+1]
def power(h,ps):
    out=[Z()] * len(h)
    for l,z in enumerate(h):
        for m,c in enumerate(ps[l]):out[m]=out[m]+Z(z)*c
    return out
def leg(h,ps):
    h=h[:];out=[Z()]*len(h)
    for l in range(len(h)-1,-1,-1):
        out[l]=h[l]/ps[l][-1]
        for m,c in enumerate(ps[l]):h[m]=h[m]-out[l]*c
    return out
def mul(a,b):
    out=[Z()]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=out[i+j]+Z(x)*y
    return out
def pad(h,n):return h+[Z()]*(n-len(h))
def add(a,b):n=max(len(a),len(b));return [x+y for x,y in zip(pad(a,n),pad(b,n))]
def scale(h,x):return [z*x for z in h]
answers=[]
for N in [160,200]:
    t0=time.time();eq=Eq(N);hs,C=eq.run(u);cs=C[1][1];sn=-C[1][0];norm=(cs*cs+sn*sn).sqrt();cs/=norm;sn/=norm
    h=[cs*x+sn*y for x,y in zip(hs[0],hs[1])];phase=Z(cs,-sn);zeta=Z(u,eps)
    ps=polys(2*N+20);hp=power(h,ps);Zp=[Z(1),zeta*D('-1.5'),Z(),zeta*D('2.5')];Bp=[Z(eq.al),zeta*(D('-1.5')*eq.be),Z(),zeta*(D('2.5')*eq.be)]
    zh=leg(mul(Zp,hp),ps);nt=len(zh)
    fa=[z*phase for z in eq.f]
    F=[fa[l]-eq.E[l]*eq.ga*zh[l] for l in range(nt)]
    Fp=power(F,ps);hbpower=[Z()]*(len(Fp)-3);rem=scale(Fp,-1)
    for l in range(len(Fp)-1,2,-1):
        co=rem[l]/Bp[3];hbpower[l-3]=co
        for j in range(4):rem[l-3+j]=rem[l-3+j]-co*Bp[j]
    hbcomplex=leg(hbpower,ps);imag=max(abs(z.i) for z in hbcomplex);hb=[z.r for z in hbcomplex];hbp=power(hb,ps)
    wa=[];wb=[]
    for l in range(nt):
        ha=Z(eq.ja[l],eq.ya[l]);hbH=Z(eq.jb[l],eq.yb[l])
        hap=ha*(D(l)/a)-Z(eq.ja[l+1],eq.ya[l+1]);hbpH=hbH*(D(l)/b)-Z(eq.jb[l+1],eq.yb[l+1])
        incphase=[Z(1),Z(0,1),Z(-1),Z(0,-1)][l%4]*phase*(2*l+1)
        otr=-eq.ga*zh[l]-incphase*eq.ja[l]
        la=hap/ha;lb=hbpH/hbH
        za=incphase*(D(l)*eq.ja[l]/a-eq.ja[l+1])+la*otr
        zb=incphase*(D(l)*eq.jb[l]/b-eq.jb[l+1])+lb*eq.E[l]*otr
        if l==0:za=za-eq.ga;zb=zb-eq.al
        if l==3:za=za-zeta*eq.ga;zb=zb-zeta*eq.be
        wa.append(za);wb.append(zb)
    ca=add(scale(mul(hp,power(wa,ps)),-2),scale(mul(Zp,mul(hp,hp)),2*eq.ga/a))
    cb=add(scale(mul(hbp,power(wb,ps)),-2),scale(mul(Bp,mul(hbp,hbp)),2/b))
    ca=leg(ca,ps);cb=leg(cb,ps);nn=max(len(ca),len(cb));ca=pad(ca,nn);cb=pad(cb,nn)
    f2=[eq.E[l]*ca[l]-cb[l] for l in range(nn)];f2=pad(f2,eq.lim+1)
    h2,C2=eq.run(u,[f2])
    item={'scope':'AUTHOR FINITE EXPLORATION; no interval root/product/tail certificate','N':N,'precision':getcontext().prec,'u':str(u),'cos_chi':str(cs),'sin_chi':str(sn),'first_compat':[str(cs*r[0]+sn*r[1]) for r in C],'h_a_max':str(max(map(abs,h))),'h_a_last10':[str(x) for x in h[-10:]],'h_b_max':str(max(map(abs,hb))),'h_b_imag_coeff_max':str(imag),'division_remainder':[z.out() for z in rem[:3]],'second_rhs_row0':str(eq.rhs(0,u,f2)),'second_compat_rows012':[str(r[0]) for r in C2],'seconds':time.time()-t0}
    answers.append(item);print(json.dumps(item),flush=True)
    p.joinpath('C2.json').write_bytes((json.dumps(answers,indent=2)+'\n').encode('utf-8'))
