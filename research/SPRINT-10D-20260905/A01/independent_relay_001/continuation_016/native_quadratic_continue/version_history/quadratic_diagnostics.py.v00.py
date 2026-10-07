"""Finite Decimal M02 -> actual quadratic sources -> M13 diagnostics.

This is NOT an interval or infinite-tail certificate. Standard library only.
The separate certify_blocks.py and analytic proof establish operator inversion.
No imports from other lanes, no runtime changes, no bytecode writes.
"""
import sys
sys.dont_write_bytecode = True
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from pathlib import Path
import json
getcontext().prec = 220

class C:
    def __init__(self, r=0, i=0):
        if isinstance(r,C): self.r,self.i=r.r,r.i
        else: self.r,self.i=D(r),D(i)
    def __add__(self,z):
        z=C(z); return C(self.r+z.r,self.i+z.i)
    __radd__=__add__
    def __neg__(self): return C(-self.r,-self.i)
    def __sub__(self,z): return self+-C(z)
    def __rsub__(self,z): return C(z)+-self
    def __mul__(self,z):
        z=C(z); return C(self.r*z.r-self.i*z.i,self.r*z.i+self.i*z.r)
    __rmul__=__mul__
    def conj(self): return C(self.r,-self.i)
    def __truediv__(self,z):
        z=C(z); n=self*z.conj(); d=z.r*z.r+z.i*z.i
        return C(n.r/d,n.i/d)
    def mag(self): return (self.r*self.r+self.i*self.i).sqrt()
    def out(self): return [format(self.r,'.65E'),format(self.i,'.65E')]

def sc(x):
    ss=st=x; cc=ct=D(1)
    for n in range(1,400):
        st *= -x*x/D(2*n*(2*n+1)); ct *= -x*x/D((2*n-1)*2*n)
        ss+=st; cc+=ct
        if abs(st)+abs(ct)<D('1e-225'): break
    return ss,cc

def root(s):
    x=D(s)
    for _ in range(20):
        sn,cs=sc(x); dx=(sn-x*cs)/(x*sn); x-=dx
        if abs(dx)<D('1e-210'): break
    return x

def bessel(r,n):
    sn,cs=sc(r); y=[-cs/r,-cs/r**2-sn/r]
    for l in range(1,n): y.append(D(2*l+1)*y[-1]/r-y[-2])
    j=[]; lead=D(1)
    for l in range(n+1):
        if l: lead*=r/D(2*l+1)
        term=total=lead
        for m in range(1,400):
            term *= -r*r/D(2*m*(2*l+2*m+1)); total+=term
            if abs(term)<abs(lead)*D('1e-225'): break
        j.append(total)
    j[1]=D(0)
    h=[C(u,v) for u,v in zip(j,y)]
    dh=[-h[1]]+[h[l-1]-D(l+1)/r*h[l] for l in range(1,n+1)]
    dj=[-j[1]]+[j[l-1]-D(l+1)/r*j[l] for l in range(1,n+1)]
    return j,y,h,dj,dh

def phase(l): return [C(1),C(0,1),C(-1),C(0,-1)][l%4]

def operator(mode,n,a,b):
    ja,ya,ha,_,_=bessel(a,n+3); jb,yb,hb,_,_=bessel(b,n+3)
    q=[hb[l]/ha[l] for l in range(n+4)]
    de=[C(0,2*(yb[l]*ja[l]-jb[l]*ya[l])/(ja[l]**2+ya[l]**2)) for l in range(n+4)]
    kap=[D(l*(l-1))/D(2*(2*l+1)) if mode=='02' else D((l-1)*(l-2))/D(4*(2*l+1)) for l in range(n+4)]
    d=[q[l+2].conj()-q[l].conj() for l in range(n+2)]
    p=[kap[l]*de[l]/d[l] for l in range(n+2)]
    t=[-(kap[l+2]+1)*de[l+2]/d[l] for l in range(n+2)]
    return ja,ha,q,de,d,p,t

def inverse(start,n,p,t,f):
    x=[C() for _ in range(n+1)]
    for parity in (0,1):
        ns=list(range(start+parity,n+1,2)); pv=[]; up=[]; rhs=[]
        for i,l in enumerate(ns):
            diag=C(1)-t[l-2]+p[l]; value=f[l-2]-f[l]
            if i:
                mult=-p[l-2]/pv[-1]; diag-=mult*up[-1]; value-=mult*rhs[-1]
            pv.append(diag); up.append(t[l]); rhs.append(value)
        for i in range(len(ns)-1,-1,-1):
            x[ns[i]]=(rhs[i]-(up[i]*x[ns[i+1]] if i+1<len(ns) else C()))/pv[i]
    return x

def first(n,a,b):
    ja,ha,q,de,d,p,t=operator('02',n,a,b)
    g=[phase(l).conj()*ha[l]*de[l]/4 for l in range(n+4)]
    f=[(g[l]-g[l+2])/d[l] for l in range(n+2)]
    x=inverse(2,n,p,t,f); c=[]
    for l in range(n+1):
        v=(-l*(l-1)*x[l]+2*(2*l+1)*sum(x[l+2::2],C())-(2*l+1)*phase(l).conj()*ja[l])/ha[l].conj()
        c.append(v.conj())
    return [x[l]/ha[l] for l in range(n+1)],c,x

def poly_basis(n):
    ps=[[Q(1)],[Q(0),Q(1)]]
    for l in range(1,n):
        p=[Q(0)]*(l+2)
        for i,v in enumerate(ps[l]): p[i+1]+=Q(2*l+1,l+1)*v
        for i,v in enumerate(ps[l-1]): p[i]-=Q(l,l+1)*v
        ps.append(p)
    return ps

def add(a,b):
    c=list(a)+[C()] * max(0,len(b)-len(a))
    for i,v in enumerate(b): c[i]=c[i]+v
    return c
def mul(a,b):
    c=[C() for _ in range(len(a)+len(b)-1)]
    for i,v in enumerate(a):
        for j,w in enumerate(b): c[i+j]=c[i+j]+v*w
    return c
def omt(a): return add(a,[C(),C()]+[-v for v in a])
def fd(v): return D(v.numerator)/D(v.denominator)
def angular(coef,ps,deriv=0):
    out=[C() for _ in coef]
    for l,v in enumerate(coef):
        for i in range(deriv,len(ps[l])):
            w=ps[l][i]
            for z in range(deriv): w*=i-z
            out[i-deriv]=out[i-deriv]+v*fd(w)
    return out
def derivative(p): return [i*p[i] for i in range(1,len(p))]
def legendre(p,ps):
    rem=list(p); out=[C() for _ in p]
    for l in range(len(p)-1,-1,-1):
        v=rem[l]/fd(ps[l][l]); out[l]=v
        for i,w in enumerate(ps[l]): rem[i]=rem[i]-v*fd(w)
    return out
def R_projection(B,ps):
    # Antiderivative and ordinary Legendre expansion: B=sum S_l P_l'.
    return legendre([C()]+[v/(i+1) for i,v in enumerate(B)],ps)

def sources(r,e,c,ps):
    n=len(e)-1; j,y,h,dj,dh=bessel(r,n)
    E=angular([e[l]*h[l] for l in range(n+1)],ps,2)
    Er=angular([e[l]*dh[l] for l in range(n+1)],ps,2)
    U=angular([(2*l+1)*phase(l)*dj[l]+c[l]*dh[l] for l in range(n+1)],ps)
    A=j[0]
    # S/rho= -2 E (conj(U)-(1-t^2)Er)/A.
    Sbase=[-2*v/A for v in mul(E,add([v.conj() for v in U],[-v for v in omt(Er)]))]
    # g/rho= 2 Im(E U+(1-t^2)conj(E)Er)/A.
    Gbase=[C(2*v.i/A) for v in add(mul(E,U),omt(mul([v.conj() for v in E],Er)))]
    S=R_projection(Sbase,ps); g=R_projection(Gbase,ps)
    mismatch=[]
    for l in range(n+1):
        v=-l*(l-1)*e[l]*h[l]+2*(2*l+1)*sum((e[m]*h[m] for m in range(l+2,n+1,2)),C())
        u=(2*l+1)*phase(l)*j[l]+c[l]*h[l]
        mismatch.append((v-u.conj()).mag())
    return S,[v.r for v in g],max(mismatch)

def coupled(n,a,b,sa,sb):
    ja,ha,q,de,d,p,t=operator('13',n,a,b)
    sa=sa+[C()]*(n+4-len(sa)); sb=sb+[C()]*(n+4-len(sb))
    g=[(sb[l]-q[l].conj()*sa[l])/(4*(2*l+1)) for l in range(n+4)]
    f=[(g[l]-g[l+2])/d[l] for l in range(n+2)]
    x=inverse(3,n,p,t,f); dout=[]; residual=[]
    for l in range(1,n+1):
        dc=(-(l-1)*(l-2)*x[l]+4*(2*l+1)*sum(x[l+2::2],C())-sa[l])/ha[l].conj()
        dout.append(dc.conj()*ha[l])
        lhs=sum(((q[m]-q[l].conj())*x[m] for m in range(l+2,n+1,2)),C())
        rhs=D((l-1)*(l-2))/D(4*(2*l+1))*de[l]*x[l]+g[l]
        residual.append((lhs-rhs).mag()/q[l].mag())
    return x,[C()]+dout,max(residual)

def exact_identity_check(ps):
    for l in range(3,min(len(ps),41)):
        left=derivative(derivative(derivative(ps[l])))
        left=add(left,[Q(0),Q(0)]+[-v for v in left])
        right=[-(l-1)*(l-2)*v for v in derivative(ps[l])]
        for j in range(1,l-1):
            if (l-j)%2==0: right=add(right,[4*(2*j+1)*v for v in derivative(ps[j])])
        # add uses C zeros; compare exact rational entries before any conversion.
        for i in range(max(len(left),len(right))):
            a=left[i] if i<len(left) else Q(0); b=right[i] if i<len(right) else Q(0)
            assert a==b

def run(n):
    a,b=root('4.5'),root('7.7'); e,c,x=first(n,a,b)
    ps=poly_basis(2*n+5)
    # Exact L13 identity with rational-only arithmetic.
    checks=[]
    for l in range(3,41):
        p3=derivative(derivative(derivative(ps[l])))
        left=p3+[Q(0)]*2
        for i,v in enumerate(p3): left[i+2]-=v
        right=[-(l-1)*(l-2)*v for v in derivative(ps[l])]
        for j in range(1,l-1):
            if (l-j)%2==0:
                for i,v in enumerate(derivative(ps[j])): right[i]+=4*(2*j+1)*v
        assert left==right
        checks.append(l)
    sa,ga,ma=sources(a,e,c,ps); sb,gb,mb=sources(b,e,c,ps)
    nn=2*n+12; xx,dd,res=coupled(nn,a,b,sa,sb)
    ja,ya,ha,_,_=bessel(a,nn); jb,yb,hb,_,_=bessel(b,nn)
    scalar=[]
    for l in (2,3,4,8,12,20,30,40):
        det=ya[l]*jb[l]-yb[l]*ja[l]
        rr=(ga[l]*jb[l]-gb[l]*ja[l])/det
        ss=(ya[l]*gb[l]-yb[l]*ga[l])/det
        scalar.append({'degree':l,'r':str(rr),'s':str(ss),'J_regular_coefficient':C(0,ss).out(),'quadratic_outgoing_repaired_trace':(C(rr)*ha[l]).out(),'cubic_required_outgoing_trace':(C(3*rr,6*ss)*ha[l]).out()})
    return {'status':'DIAGNOSTIC_ONLY_NOT_CERTIFIED_NUMERIC','precision':getcontext().prec,'N_first':n,'N_coupled':nn,
        'roots':[str(a),str(b)],'linear_e2':e[2].out(),'first_wall_mismatch':[str(ma),str(mb)],
        'coupled_eliminated_residual_normalized':str(res),'exact_L13_identity_degrees':checks,
        'M13_selected':[{'degree':l,'E_h_inner':xx[l].out(),'D_h_inner':dd[l].out()} for l in (1,2,3,4,8,12,20,30,40,60) if l<=nn],
        'M13_all_E_h_inner':[v.out() for v in xx],'M13_all_D_h_inner':[v.out() for v in dd],
        'scalar_selected':scalar,'source_inner':[v.out() for v in sa],'source_outer':[v.out() for v in sb],
        'limitations':['Finite first-order plane expansion and finite second coupled solve.','Rounded Decimal data; no enclosure and no infinite-source lower bound.','No conclusion about QTAIL or exact physical far-field equality.']}

if __name__=='__main__':
    ns=[int(v) for v in (sys.argv[1] if len(sys.argv)>1 else '40,60').split(',')]
    reports=[]
    for n in ns:
        r=run(n); reports.append(r)
        print(json.dumps({k:r[k] for k in ['status','N_first','N_coupled','linear_e2','first_wall_mismatch','coupled_eliminated_residual_normalized','M13_selected']},indent=2),flush=True)
    out=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_quadratic_continue/quadratic_diagnostics.json'
    out.write_text(json.dumps(reports,indent=2)+'\n',encoding='utf-8')
    print(str(out),flush=True)
