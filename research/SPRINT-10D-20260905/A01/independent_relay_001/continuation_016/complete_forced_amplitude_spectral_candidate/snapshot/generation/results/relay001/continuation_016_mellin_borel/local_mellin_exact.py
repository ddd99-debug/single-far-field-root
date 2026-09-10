"""Exact rational checks of beta powers, Mellin jets, and closure identities.
Finite diagnostics only; no Bessel theorem, native output, or mathematics
source code is executed or imported. Python standard library only.
"""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import json,hashlib

def mul(a,b,N):
    out=[F(0) for _ in range(N+1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<=N:out[i+j]+=x*y
    return out

def symbol_series(u,D,kind):
    ans=[F(1)]+[F(0)]*D
    for k in range(1,D+1):
        tail=[F(1)]+[F(0)]*(D-k)
        for j in range(1,k+1):
            w=F(2*j-1,2) if kind=='B' else -F(2*j+1,2)
            tail=mul(tail,[w**q for q in range(D-k+1)],D-k)
        scale=(u if kind=='B' else -u)**k/F(factorial(k))
        for q,value in enumerate(tail):ans[k+q]+=scale*value
    return ans

def jet(u,d,kind):
    total=F(0)
    for k in range(1,d+2):
        scale=(u if kind=='B' else -u)**k/F(factorial(k)*factorial(k-1))
        inner=F(0)
        for h in range(k):
            exponent=F(2*k-1,2)-h if kind=='B' else -F(3,2)-h
            inner+=(-1)**h*comb(k-1,h)*exponent**d
        total+=scale*inner
    return total

def convolution(a,b,D):
    out=[F(0)]*(D+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            d=i+j+1
            if d<=D:out[d]+=x*y*F(factorial(i)*factorial(j),factorial(d))
    return out

def inverse_kernel(c,a,D):
    out=[F(0)]*(D+1)
    for d in range(D+1):
        cross=sum((a[i]*out[d-1-i]*F(factorial(i)*factorial(d-1-i),factorial(d)) for i in range(d)),F(0))
        out[d]=-a[d]/(c*c)-cross/c
    return out

def polynomial_action_on_pure_kernel(q,a,D):
    poly=[F(0)]*max(1,len(q))
    kernel=[F(0)]*(D+1)
    for j,c in enumerate(q):
        for h in range(j):poly[j-1-h]+=c*factorial(h)*a[h]
        for d in range(D+1):kernel[d]+=c*F(factorial(d+j),factorial(d))*a[d+j]
    return poly,kernel

def run():
    checks={'beta_identity':0,'missing_beta_bound':0,'symbol_kernel_jet':0,
            'volterra_inverse_coefficient':0,'polynomial_divisor_identity':0}
    # theta is a rational square, so all half-integer endpoint powers are exact.
    for n in [12,24,32,64]:
        N=n//2;nu=F(2*n+1,2)
        for u in [F(1,3),F(4),F(16)]:
            for root_theta in [F(1,2),F(2,3)]:
                theta=root_theta**2;missing=F(0);bound_sum=F(0)
                for k in range(1,N):
                    beta=F(0);low=F(0)
                    for h in range(k):
                        exponent=nu-k+h
                        coefficient=F((-1)**h*comb(k-1,h))
                        beta+=coefficient/exponent
                        theta_power=root_theta**int(2*exponent)
                        low+=coefficient*theta_power/exponent
                    denom=F(1)
                    for j in range(1,k+1):denom*=nu-j
                    assert beta==F(factorial(k-1))/denom
                    assert low>=0
                    checks['beta_identity']+=1
                    scale=u**k/F(factorial(k)*factorial(k-1))
                    missing+=scale*low
                    bound_sum+=(u/theta)**k/F(factorial(k)*factorial(k-1))
                upper=F(2,n)*root_theta**(2*n+1)*bound_sum
                assert 0<=missing<=upper
                checks['missing_beta_bound']+=1
    first_jets={}
    D=14
    for kind in ['B','J']:
        for u in [F(0),F(1,3),F(3,2),F(16)]:
            series=symbol_series(u,D,kind)
            for d in range(D):
                assert series[d+1]==jet(u,d,kind)
                checks['symbol_kernel_jet']+=1
            first_jets[kind+':u='+str(u)]=[str(jet(u,d,kind)) for d in range(5)]
    # All coefficients of c*h+k/c+k*h vanish, including nonpolynomial B germs.
    for c in [F(1),F(-2),F(3,2)]:
        for u in [F(1,3),F(3,2),F(16)]:
            a=[jet(u,d,'B')/factorial(d) for d in range(D+1)]
            h=inverse_kernel(c,a,D);cross=convolution(a,h,D)
            for d in range(D+1):
                assert c*h[d]+a[d]/c+cross[d]==0
                checks['volterra_inverse_coefficient']+=1
    # (n-lambda)^m acting on its exact Laplace kernel must give constant one.
    for lam in [F(-2),F(0),F(1,3)]:
        for m in range(1,5):
            q=[F(comb(m,j))*(-lam)**(m-j) for j in range(m+1)]
            a=[F(0)]*(D+m+1)
            for d in range(m-1,D+m+1):a[d]=lam**(d-m+1)/F(factorial(m-1)*factorial(d-m+1))
            p,k=polynomial_action_on_pure_kernel(q,a,D)
            assert p[0]==1 and all(x==0 for x in p[1:]) and all(x==0 for x in k)
            checks['polynomial_divisor_identity']+=1
    result={'status':'EXACT_RATIONAL_FINITE_DIAGNOSTICS_PASSED','checks':checks,
       'first_kernel_derivative_jets':first_jets,
       'counterattacks':[
         {'claim':'bounded symbols closed under n multiplication','counterexample':'a_n=1; n*a_n=n is unbounded'},
         {'claim':'one fixed exponential cutoff survives polynomial multiplication','counterexample':'a_n=exp(-T0*n); (n*a_n)/exp(-T0*n)=n'},
         {'claim':'analytic Mellin germ determines exact sequence','counterexample':'exp(-n^2) has zero entire Mellin germ but is nonzero'},
         {'claim':'zero-constant nonzero symbol is automatically invertible in the polynomial class','counterexample':'exp(-n^2) has reciprocal exp(n^2)'},
         {'claim':'entire B kernel permits integration to infinity','counterexample':'for u>0 choose j+1/2>n; one positive term grows after weighting by exp(-n*s)'}],
       'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'scope':'Only exact finite algebra/endpoint checks. Infinite sums, uniform tails, analytic closure and all counterexample asymptotics are proved in PROOF.md. No native/fresh/Lean call, arbitrary-precision Bessel evaluation, or signed lower bound.'}
    path=Path(__file__).with_name('local_mellin_exact_output.json')
    assert not path.exists()
    path.write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode())
    print(json.dumps({'status':result['status'],'checks':checks,'source_sha256':result['source_sha256']},indent=2))

if __name__=='__main__':run()
