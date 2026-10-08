"""One fixed exact rational angular calculation. No floating arithmetic.

Outputs are confined to the directory containing this file. All square roots
and Bessel evaluations have outward rational enclosures; the infinite angular
operator is controlled by the full residual and the proved spectral intervals.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
import hashlib
import traceback
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
BITS = 110
SQRT_BITS = 220
MAX_EVEN = 32
N_MODES = 12
BESSEL_TERMS = 80

def diag(l):
    return Q(l*(l+1)) + 4*(Q((l+1)**2,(2*l+1)*(2*l+3)) + Q(l*l,(2*l+1)*(2*l-1)))

def down(l):
    # Row l+2, column l.
    return Q(4*(l+1)*(l+2),(2*l+1)*(2*l+3))

def up(l):
    # Row l, column l+2.
    return Q(4*(l+1)*(l+2),(2*l+5)*(2*l+3))

def weight(l):
    return Q(2,2*l+1)

def sqrt_interval(x, bits=SQRT_BITS):
    assert x >= 0
    den = 1 << bits
    t = isqrt((x.numerator << (2*bits)) // x.denominator)
    lo = Q(t,den)
    hi = lo if lo*lo == x else Q(t+1,den)
    assert lo*lo <= x <= hi*hi
    return lo, hi

def sturm_count(ls, x):
    # Exact LDL pivots of a diagonally similar symmetric matrix.
    p = diag(ls[0])-x
    assert p != 0, 'exact-zero pivot requires an explicitly logged repair'
    count = int(p<0)
    for old,l in zip(ls,ls[1:]):
        p = diag(l)-x-down(old)*up(old)/p
        assert p != 0, 'exact-zero pivot requires an explicitly logged repair'
        count += int(p<0)
    return count

def finite_eigen_bracket(ls,n):
    j=n//2
    lo,hi=Q(n*(n+1)),Q(n*(n+1)+4)
    assert sturm_count(ls,lo)==j
    assert sturm_count(ls,hi)==j+1
    for _ in range(BITS+2):
        m=(lo+hi)/2
        if sturm_count(ls,m)<=j: lo=m
        else: hi=m
    assert hi-lo == Q(1,1<<BITS)
    return lo,hi

def anchored_vector(ls,n,m):
    # Solve both principal blocks exactly at m, leaving one residual at n.
    u={n:Q(1)}
    ratios={}
    for l in reversed([l for l in ls if l>n]):
        denom=diag(l)-m
        if l<ls[-1]: denom += up(l)*ratios[l+2]
        ratios[l]=-down(l-2)/denom
    for l in [l for l in ls if l>n]: u[l]=ratios[l]*u[l-2]
    ratios={}
    for l in [l for l in ls if l<n]:
        denom=diag(l)-m
        if l>ls[0]: denom += down(l-2)*ratios[l-2]
        ratios[l]=-up(l)/denom
    for l in reversed([l for l in ls if l<n]): u[l]=ratios[l]*u[l+2]
    return u

def bessel_j(l,z):
    # j_l(z)=sum_q (-1)^q z^(l+2q)/(2^q q! (2l+2q+1)!!).
    df=1
    for v in range(1,2*l+2,2): df*=v
    term=z**l/df
    s=Q(0)
    for q in range(BESSEL_TERMS):
        s+=term
        term *= -z*z/Q(2*(q+1)*(2*l+2*q+3))
    ratio=z*z/Q(2*(BESSEL_TERMS+1)*(2*l+2*BESSEL_TERMS+3))
    assert ratio<1
    err=abs(term)/(1-ratio)
    return s-err,s+err

def mul_scalar(a,b):
    vals=(a*b[0],a*b[1])
    return min(vals),max(vals)

def mul_intervals(a,b):
    vals=[x*y for x in a for y in b]
    return min(vals),max(vals)

def add_intervals(a,b): return a[0]+b[0],a[1]+b[1]

def enc(q): return str(q.numerator)+'/'+str(q.denominator)

def pair(q): return [enc(q[0]),enc(q[1])]

def outward_decimal(interval, places=22):
    s=10**places
    lo=(interval[0]*s).__floor__()
    hi=(interval[1]*s).__ceil__()
    def fmt(v):
        sign='-' if v<0 else ''
        v=abs(v)
        return sign+str(v//s)+'.'+str(v%s).zfill(places)
    return [fmt(lo),fmt(hi)]

def mode(n):
    ls=list(range(n%2,MAX_EVEN+(n%2)+1,2))
    fl,fh=finite_eigen_bracket(ls,n)
    m=(fl+fh)/2
    u=anchored_vector(ls,n,m)
    norm=sum(weight(l)*u[l]*u[l] for l in ls)
    residual={}
    for l in ls:
        r=(diag(l)-m)*u[l]
        if l>ls[0]: r+=down(l-2)*u[l-2]
        if l<ls[-1]: r+=up(l)*u[l+2]
        residual[l]=r
        if l!=n: assert r==0
    residual[ls[-1]+2]=down(ls[-1])*u[ls[-1]]
    rho2=sum(weight(l)*v*v for l,v in residual.items())/norm
    rho=sqrt_interval(rho2)[1]
    # g is distance of m to ALL other same-parity intervals. Nearest suffice.
    gaps=[Q((n+2)*(n+3))-m]
    if n>=2: gaps.append(m-Q((n-2)*(n-1)+4))
    g=min(gaps)
    assert g>0 and rho<g/4
    eigen_interval=(m-rho,m+rho)
    assert eigen_interval[0]>=n*(n+1) and eigen_interval[1]<=n*(n+1)+4
    e=2*rho/g
    endpoint_error=(Q(n*(n+1)+9))*e+2*rho
    nl,nh=sqrt_interval(norm)
    invnorm=(1/nh,1/nl)
    endpoint=mul_scalar(sum(u.values()),invnorm)
    sign=1
    if endpoint[1]<-endpoint_error:
        sign=-1
        u={l:-v for l,v in u.items()}
        endpoint=mul_scalar(sum(u.values()),invnorm)
    assert endpoint[0]>endpoint_error, 'endpoint orientation not certified'
    endpoint=(endpoint[0]-endpoint_error,endpoint[1]+endpoint_error)
    coeffs={}
    for l in ls:
        approx=mul_scalar(u[l],invnorm)
        err=e*sqrt_interval(1/weight(l))[1]
        coeffs[str(l)]=pair((approx[0]-err,approx[1]+err))
    projections={}
    for z in (Q(5,2),Q(6)):
        projection=(Q(0),Q(0))
        for l in ls:
            phase_sign=(-1)**((l-n%2)//2)
            projection=add_intervals(projection,mul_scalar(2*u[l]*phase_sign,bessel_j(l,z)))
        projection=mul_intervals(projection,invnorm)
        projection_error=sqrt_interval(Q(2))[1]*e
        projection=(projection[0]-projection_error,projection[1]+projection_error)
        projections[enc(z)]={'component':'real' if n%2==0 else 'imaginary','interval':pair(projection),'decimal':outward_decimal(projection)}
    return {
        'n':n,'degrees':ls,'finite_Ritz_interval':pair((fl,fh)),
        'center':enc(m),'full_eigenvalue_interval':pair(eigen_interval),
        'full_eigenvalue_decimal':outward_decimal(eigen_interval),
        'rational_P_coefficients':{str(l):enc(u[l]) for l in ls},
        'unnormalized_norm_squared':enc(norm),'normalization_sqrt_interval':pair((nl,nh)),
        'orientation_sign_applied':sign,'full_residual_squared':enc(rho2),
        'full_residual_upper':enc(rho),'full_residual_upper_decimal':outward_decimal((Q(0),rho),40)[1],
        'spectral_gap_lower':enc(g),'L2_eigenfunction_error_upper':enc(e),
        'endpoint_error_upper':enc(endpoint_error),'endpoint_interval':pair(endpoint),
        'endpoint_decimal':outward_decimal(endpoint),
        'actual_unit_S_P_coefficient_intervals':coeffs,
        'actual_original_plane_projections':projections,
        'infinite_tail_certificate':'Full residual includes escaped degree M+2; spectral theorem and endpoint graph norm proof in ANGULAR_CERTIFICATE_PROOF.md.'
    }

def main():
    start=datetime.now(timezone.utc).isoformat()
    results=[]
    for n in range(N_MODES):
        r=mode(n); results.append(r)
        brief={k:r[k] for k in ('n','full_eigenvalue_decimal','full_residual_upper_decimal','endpoint_decimal')}
        brief['projections']={z:d['decimal'] for z,d in r['actual_original_plane_projections'].items()}
        line=json.dumps(brief)
        with (OUT/'angular_certificate.actual.jsonl').open('a',encoding='utf-8') as log: log.write(line+'\n')
        (OUT/('MODE_'+str(n).zfill(2)+'.json')).write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
        print(line,flush=True)
    payload={'status':'AUTHOR_RESEARCH_NOT_REVIEWED','object':'J034/v1, c=2, original p=exp(i y3)',
        'fixed_parameters':{'max_even_degree':MAX_EVEN,'modes':N_MODES,'bisection_bits':BITS,'sqrt_bits':SQRT_BITS,'bessel_terms':BESSEL_TERMS},
        'start_utc':start,'end_utc':datetime.now(timezone.utc).isoformat(),'modes':results,
        'limitations':'No outgoing radial value, actual F coefficient, full outer n-tail, Theta sign, or review acceptance is certified by this file.'}
    path=OUT/'ANGULAR_CERTIFICATE.json'
    path.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
    print('OUTPUT_SHA256 '+hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    try: main()
    except BaseException:
        (OUT/'angular_certificate.python_error.txt').write_text(traceback.format_exc(),encoding='utf-8')
        raise
