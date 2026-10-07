"""One fixed-pair diagnostic; Python stdlib only; no optimization or certificate claim."""
from pathlib import Path
from fractions import Fraction as Q
from math import pi,sqrt,sin,cos,isqrt,ceil
import cmath,json,time,hashlib
P=Path(__file__).resolve().parent
N=160
def fib(n,shift=0.):
    out=[]
    for j in range(n):
        z=1-2*(j+.5)/n;t=pi*(3-sqrt(5))*j+shift;s=sqrt(1-z*z)
        out.append((s*cos(t),s*sin(t),z))
    return out
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def dist(a,b):return sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def radius(n,outer):
    x,y,z=n
    return 5+.6*(3*z*z-1)/2+.4*x*(x*x-3*y*y)+.25*x*z+(pi if outer else 0)
def kernel(x,z):
    r=dist(x,z);return cmath.exp(1j*r)/(4*pi*r)
def gauss(A,b):
    A=[row[:]+[v] for row,v in zip(A,b)];n=len(b);pivots=[]
    for k in range(n):
        m=max(range(k,n),key=lambda j:abs(A[j][k]));A[k],A[m]=A[m],A[k]
        p=A[k][k];pivots.append(abs(p))
        if abs(p)<1e-16:raise ArithmeticError('tiny pivot, no repair')
        row=A[k]
        for j in range(k+1,n):
            v=A[j][k]/p; ar=A[j];ar[k]=0j
            for h in range(k+1,n+1):ar[h]-=v*row[h]
    c=[0j]*n
    for k in range(n-1,-1,-1):c[k]=(A[k][n]-sum(A[k][j]*c[j] for j in range(k+1,n)))/A[k][k]
    return c,min(pivots),max(pivots)
def sqrt_up(x,scale=10**6):
    """Exact rational upper sqrt; no floating-point decision."""
    x=Q(x);n=(x.numerator*scale*scale+x.denominator-1)//x.denominator
    r=isqrt(n)
    if r*r<n:r+=1
    return Q(r,scale)
def exact_error_bound(c,Z,outer):
    # Stored binary floating numbers now define exact dyadic source/coeff data.
    C=sum(Q(abs(v.real))+Q(abs(v.imag)) for v in c)
    zmax=max(sqrt_up(sum(Q(x)**2 for x in z)) for z in Z)
    rmin=Q(31,8)+(3 if outer else 0);R=Q(49,8)+(Q(22,7) if outer else 0);L=Q(13,4)
    delta=rmin-zmax
    if delta<=0:raise ArithmeticError('source containment certificate failed')
    E0=1+C/(12*delta);E1=(R+L)*(1+C/12*(1/delta+1/delta**2))
    J=R*(R+L); area_sqrt=sqrt_up(Q(88,7)*J);a0=rmin*rmin/(R+L)
    F=area_sqrt*E0;T=area_sqrt/rmin*E1
    Ct=2*R/a0+8*R*R/(a0*a0);Cf=8*(1+R)**2/(a0*a0)
    qnorm=sqrt_up(Ct)*T+sqrt_up(Cf)*F
    B=sqrt_up(J)*(F+qnorm)
    bound=ceil(B)
    return {'physical_far_error_integer_upper':bound,'source_radius_upper':str(zmax),'source_separation_lower':str(delta),'coefficient_l1_upper':str(C),'arithmetic':'exact Fraction bounds on chosen dyadic coefficients/sources; multiplier proof awaiting independent review','trace_sup_upper':float(E0),'angular_gradient_sup_upper':float(E1),'star_shaped_a0_lower':float(a0)}
def solve(outer):
    ds=fib(N);rmin=31/8+(pi if outer else 0);sr=.79*rmin
    Z=[tuple(sr*x for x in d) for d in ds]
    X=[tuple(radius(d,outer)*x for x in d) for d in ds]
    A=[[kernel(x,z) for z in Z] for x in X];b=[-cmath.exp(1j*x[2]) for x in X]
    c,pmin,pmax=gauss(A,b)
    fit=max(abs(sum(a*v for a,v in zip(row,c))-v) for row,v in zip(A,b))
    es=[]
    for d in fib(960,.017):
        x=tuple(radius(d,outer)*v for v in d)
        es.append(abs(cmath.exp(1j*x[2])+sum(v*kernel(x,z) for v,z in zip(c,Z))))
    info={'outer':outer,'N':N,'fit_max':fit,'holdout_max':max(es),'holdout_rms':sqrt(sum(e*e for e in es)/len(es)),'pivot_min':pmin,'pivot_max':pmax,'bounds':exact_error_bound(c,Z,outer)}
    print(json.dumps(info),flush=True)
    raw={'source_coordinates':Z,'coefficients':[[v.real,v.imag] for v in c],'info':info}
    (P/('outer_raw.json' if outer else 'inner_raw.json')).write_text(json.dumps(raw,indent=2),encoding='utf-8')
    return c,Z,info
def run():
    t=time.time();ci,zi,ii=solve(False);co,zo,io=solve(True);c=co+[-v for v in ci];Z=zo+zi
    # The sinc Gram expression is the COMPLETE angular integral for these
    # approximate outgoing fields. Its evaluation here is ordinary floating.
    gram=0j
    for a,ca in enumerate(c):
        for b,cb in enumerate(c):
            r=dist(Z[a],Z[b]);s=sin(r)/r if r else 1.
            gram+=ca.conjugate()*cb*s
    gram=gram.real/(4*pi)
    vals=[]
    for d in fib(1600,.113):
        val=sum(v*cmath.exp(-1j*dot(d,z)) for v,z in zip(c,Z))/(4*pi)
        vals.append(abs(val)**2)
    quad=4*pi*sum(vals)/len(vals)
    B=ii['bounds']['physical_far_error_integer_upper']+io['bounds']['physical_far_error_integer_upper']
    result={'grade':'EXPLORATORY_UNCERTIFIED_FLOAT_SOLVES; EXACT_RATIONAL_COARSE_ERROR_BOUND_PENDING_SIGN_REVIEW','geometry':'GEOMETRY.md','N_per_obstacle':N,'far_difference_L2_Gram':sqrt(max(0,gram)),'far_difference_L2_sampling':sqrt(quad),'physical_difference_error_upper':B,'bound_to_signal_ratio':B/sqrt(max(gram,1e-100)),'action':'STOP: coarse complete-boundary bound swamps far-field signal; no nonlinear correction, no near-root claim','elapsed_seconds':time.time()-t,'inner':ii,'outer':io}
    print(json.dumps(result,indent=2),flush=True)
    (P/'bounded_result.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
if __name__=='__main__':run()
