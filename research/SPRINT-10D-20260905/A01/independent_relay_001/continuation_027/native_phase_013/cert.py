from decimal import Decimal as D, getcontext, ROUND_CEILING
from fractions import Fraction as F
from pathlib import Path
import math,json,time,sys
p=Path(__file__).resolve().parent
getcontext().prec=100
getcontext().rounding=ROUND_CEILING
U=D('1e-70')
TINY=D('1e-300')

def norm(z):return abs(z[0])+abs(z[1])
def pa(a,b):return (a[0]+b[0],a[1]+b[1])
def pn(a):return (-a[0],-a[1])
def ps(a,b):return pa(a,pn(b))
def pm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pi(a):
    h=a[0]*a[0]+a[1]*a[1]
    return (a[0]/h,-a[1]/h)
def pd(a,b):return pm(a,pi(b))
ZERO=(D(0),D(0));ONE=(D(1),D(0))

class B:
    __slots__=('z','r')
    def __init__(self,a=0,b=0,r=0):self.z=(D(a),D(b));self.r=D(r)
    @classmethod
    def make(cls,z,r=0):return cls(z[0],z[1],r)
    def size(self):return norm(self.z)+self.r
    def __add__(a,b):
        if not isinstance(b,B):b=B(b)
        return B.make(pa(a.z,b.z),a.r+b.r+U*(norm(a.z)+norm(b.z)+TINY))
    __radd__=__add__
    def __neg__(a):return B.make(pn(a.z),a.r)
    def __sub__(a,b):return a+-b if isinstance(b,B) else a+B(-b)
    def __rsub__(a,b):return B(b)+-a
    def __mul__(a,b):
        if not isinstance(b,B):b=B(b)
        na,nb=norm(a.z),norm(b.z)
        return B.make(pm(a.z,b.z),na*b.r+nb*a.r+a.r*b.r+U*(na*nb+TINY))
    __rmul__=__mul__
    def inv(a):
        z=pi(a.z);v=norm(z)*(1+U)
        assert v*a.r<D('.01')
        return B.make(z,4*v*v*a.r+U*(v+TINY))
    def __truediv__(a,b):return a*(b if isinstance(b,B) else B(b)).inv()
    def __rtruediv__(a,b):return B(b)*a.inv()
    def rot(a,j):
        j%=4;x,y=a.z
        z=[(x,y),(-y,x),(-x,-y),(y,-x)][j]
        return B.make(z,a.r)
    def real(a):return B(a.z[0],0,a.r)
    def imag(a):return B(a.z[1],0,a.r)

def frac(n,d=1):
    q=D(n)/D(d)
    return B(q,0,U*(abs(q)+TINY))

def ei(x):
    x=x if isinstance(x,B) else B(x)
    term=B(1);s=B(1)
    for n in range(1,201):
        term=(term*x).rot(1)/n;s=s+term
    tail=2*(term*x/201).size()
    return B.make(s.z,s.r+tail)

def js(a,N):
    pref=B(1);out=[]
    for l in range(N):
        if l:pref=pref*a/(2*l+1)
        s=B(1);term=B(1)
        for j in range(1,101):
            term=term*(-a*a)/(2*j*(2*l+2*j+1));s=s+term
        tail=2*(term*(-a*a)/(202*(2*l+203))).size()
        out.append(pref*B.make(s.z,s.r+tail))
    return out

def hs(a,N):
    a=a if isinstance(a,B) else B(a)
    e=ei(a);v=[e.rot(3)/a,-e*(a+B(0,1))/(a*a)]
    for l in range(1,N):v.append(v[-1]*(2*l+1)/a-v[-2])
    return v

def legs(x,N):
    a=[B(1),x];b=[B(0),B(1)]
    for l in range(1,N):
        a.append(((2*l+1)*x*a[-1]-l*a[-2])/(l+1))
        b.append(((2*l+1)*(a[-2]+x*b[-1])-l*b[-2])/(l+1))
    return a,b

def invert(A):
    n=len(A);v=[list(row)+[ONE if i==j else ZERO for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        j=max(range(k,n),key=lambda j:norm(v[j][k]));v[k],v[j]=v[j],v[k]
        inv=pi(v[k][k])
        for j in range(k,2*n):v[k][j]=pm(v[k][j],inv)
        for i in range(n):
            if i==k:continue
            f=v[i][k]
            for j in range(k,2*n):v[i][j]=ps(v[i][j],pm(f,v[k][j]))
    return [row[n:] for row in v]

def cert_inverse(A):
    n=len(A);mid=[[v.z for v in row] for row in A];inv=invert(mid)
    beta=max(sum(norm(inv[i][j]) for i in range(n)) for j in range(n))
    cols=[D(0)]*n
    for i in range(n):
        for j in range(n):
            s=ZERO;r=D(0);work=D(0)
            for k in range(n):
                s=pa(s,pm(inv[i][k],A[k][j].z))
                r+=norm(inv[i][k])*A[k][j].r
                work+=norm(inv[i][k])*norm(A[k][j].z)
            z=ps(ONE if i==j else ZERO,s)
            cols[j]+=norm(z)+r+U*(n+2)*(work+1)
    q=max(cols)
    return inv,beta,q

def mv(A,b):
    return [sum_points(pm(v,w) for v,w in zip(row,b)) for row in A]
def sum_points(seq):
    s=ZERO
    for z in seq:s=pa(s,z)
    return s

def syscert(A,g,K,N):
    inv,beta,q0=cert_inverse(A);beta=max(beta,D(1))
    ratio=D(5)/8;tailop=2*K*ratio**N/(1-ratio)
    assert q0+beta*tailop<D('.5')
    x=mv(inv,[v.z for v in g]);res=D(0)
    for row,v in zip(A,g):
        sm=ZERO;er=v.r;work=norm(v.z)
        for a,z in zip(row,x):
            sm=pa(sm,pm(a.z,z));er+=a.r*norm(z);work+=norm(a.z)*norm(z)
        res+=norm(ps(sm,v.z))+er+U*(N+2)*(work+1)
    Dn=math.prod(range(1,2*N,2))
    force=243*D(5)**N/D(Dn)/(1-D(5)/(2*N+1))
    tailres=K*ratio**N/(1-ratio)*sum(ratio**l*norm(z) for l,z in enumerate(x))+force
    error=2*beta*(res+tailres)
    report={'inverse_norm_bound':str(beta),'finite_inverse_residual_bound':str(q0),
            'full_tail_operator_bound':str(tailop),'inverse_contraction_sum':str(q0+beta*tailop),
            'core_residual_bound':str(res),'tail_residual_bound':str(tailres),
            'full_l1_solution_error_bound':str(error),'approx_solution_l1_norm':str(sum(norm(z) for z in x))}
    return x,error,report

def evaluate(co,N,rho,z):
    rho=B(rho);z=B(z);u=ei(z);dx=B(0);dz=u.rot(1)
    ha=hs(5,N)
    for i,c in enumerate([-8,8]):
        zz=z-c;r2=rho*rho+zz*zz
        rv=(r2.z[0]).sqrt();r=B(rv,0,2*r2.r/rv+U*(rv+TINY))
        mu=zz/r;h=hs(r,N+1);P,Q=legs(mu,N)
        for l in range(N):
            coeff=B.make(co[i*N+l])/ha[l]
            ur=coeff*(l/r*h[l]-h[l+1])*P[l]
            um=coeff*h[l]*Q[l]
            u=u+coeff*h[l]*P[l]
            dx=dx+rho/r*ur-mu*rho/(r*r)*um
            dz=dz+mu*ur+(1-mu*mu)/r*um
    return u,dx,dz

def main(N):
    started=time.time();fac=[math.factorial(j) for j in range(4*N+2)]
    j=js(5,N);ha=hs(5,N);hh=hs(16,2*N);e8=ei(8);M=[]
    for m in range(N):
        row=[]
        for l in range(N):
            sm=B(0)
            for n in range(abs(l-m),l+m+1,2):
                g=(l+m+n)//2
                num=(2*n+1)*fac[g]**2*fac[2*g-2*l]*fac[2*g-2*m]*fac[2*g-2*n]
                den=fac[g-l]**2*fac[g-m]**2*fac[g-n]**2*fac[2*g+1]
                sm=sm+hh[n].rot(m+l+n)*frac(num,den)
            row.append(sm*(2*m+1)*j[m]/ha[l])
        M.append(row)
        if m%16==0:print('matrix row',m,'seconds',time.time()-started,flush=True)
    K=D(8000000000)
    gc=[-(2*m+1)*j[m]*e8.rot(m).real() for m in range(N)]
    gs=[-(2*m+1)*j[m]*e8.rot(m).imag() for m in range(N)]
    xc,ec,rc=syscert([[B(int(m==l))+M[m][l] for l in range(N)] for m in range(N)],gc,K,N)
    print('even inverse certified',rc,flush=True)
    xs,es,rs=syscert([[B(int(m==l))-M[m][l] for l in range(N)] for m in range(N)],gs,K,N)
    print('odd inverse certified',rs,flush=True)
    co=[]
    for i in [0,1]:
        for l in range(N):
            izi=(-xs[l][1],xs[l][0])
            z=ps(xc[l],izi) if i==0 else pa(xc[l],izi)
            if i==0 and l%2:z=pn(z)
            co.append(z)
    eco=2*(ec+es)+U*sum(norm(z) for z in co)
    rho=D('4.089043275649156');z=D('-2.3304270251843415')
    # Refine the center with Decimal evaluations; this is only a locator.
    for it in range(3):
        val,dx,dz=evaluate(co,N,rho,z)
        det=dx.z[0]*dz.z[1]-dx.z[1]*dz.z[0]
        dr=(val.z[0]*dz.z[1]-val.z[1]*dz.z[0])/det
        dd=(dx.z[0]*val.z[1]-dx.z[1]*val.z[0])/det
        rho-=dr;z-=dd
    val,dx,dz=evaluate(co,N,rho,z)
    assert D('4.08')<rho<D('4.10') and D('-2.34')<z<D('-2.32')
    # Exact rational inverse of the stored decimal Jacobian.
    A=[[F(dx.z[0]),F(dz.z[0])],[F(dx.z[1]),F(dz.z[1])]]
    detA=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    assert detA>0
    AA=[[A[1][1]/detA,-A[0][1]/detA],[-A[1][0]/detA,A[0][0]/detA]]
    Bnorm=max(sum(abs(x) for x in row) for row in AA)
    bn=D(Bnorm.numerator)/D(Bnorm.denominator)
    # Bound on the complex polydisk of radius eta=1/20.
    eta=D(1)/20;Mbound=D(6)/5
    for l in range(N):
        poly=sum(F(fac[l+j],fac[j]*fac[l-j])*F(5,68)**j for j in range(l+1))
        lead=F(math.prod(range(1,2*l,2)),5**(l+1))
        bound=F(6,5)*F(5,34)*poly/lead*F(6,5)**l
        bv=D(bound.numerator)/D(bound.denominator)
        Mbound+=bv*(norm(co[l])+norm(co[N+l]))
    Mbound+=D(2000000)*eco
    delta=D('1e-8')
    uerr=val.r+eco
    jerr=max(dx.r,dz.r)+D(40000000)*eco
    center=bn*(norm(val.z)+uerr)
    linear=bn*2*jerr*delta
    nonlinear=bn*10*Mbound*(delta/eta)**2
    total=center+linear+nonlinear
    assert delta/eta<D('.1')
    assert total<delta
    out={'status':'author computational certificate; independent verification required','N':N,'precision':100,'rounding':'ROUND_CEILING','roundoff_padding':str(U),
         'K':str(K),'q':'5/8','even':rc,'odd':rs,'combined_coefficient_error':str(eco),
         'rho_center':str(rho),'z_center':str(z),'U_center_mid':[str(v) for v in val.z],
         'U_center_radius':str(uerr),'Jacobian_mid':[[str(v) for v in dx.z],[str(v) for v in dz.z]],
         'Jacobian_entry_error_bound':str(jerr),'determinant_of_exact_decimal_Jacobian':str(detA),
         'inverse_Jacobian_infinity_norm_bound':str(bn),'complex_polydisk_radius':str(eta),
         'complex_field_bound':str(Mbound),'winding_square_radius':str(delta),
         'center_error_after_inverse':str(center),'linear_error_after_inverse':str(linear),
         'nonlinear_error_after_inverse':str(nonlinear),'total_boundary_error_after_inverse':str(total),
         'winding':1,'elapsed_seconds':time.time()-started}
    (p/f'cert{N}.json').write_bytes(json.dumps(out,indent=2).encode())
    (p/f'coef{N}.json').write_bytes(json.dumps({'co':[[str(v) for v in z] for z in co]},indent=2).encode())
    print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 128)
