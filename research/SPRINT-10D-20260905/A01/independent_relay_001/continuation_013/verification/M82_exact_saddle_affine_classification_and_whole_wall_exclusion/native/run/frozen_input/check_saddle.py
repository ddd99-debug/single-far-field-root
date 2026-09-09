"""Exact finite checks for the separately proved all-order saddle theorem.
Standard library only. Outputs are exclusive; no frozen file is overwritten.
Finite truncations are checked against their NONZERO exact PDE remainder.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb, factorial
import argparse, hashlib, json, sys

def clean(p):return {e:c for e,c in p.items() if c}
def mon(e,c=1):return clean({tuple(e):F(c)})
def add(*ps):
    r={}
    for p in ps:
        for e,c in p.items():r[e]=r.get(e,F(0))+c
    return clean(r)
def scale(p,c):return clean({e:v*c for e,v in p.items()})
def mul(p,q):
    r={}
    for e,c in p.items():
        for f,d in q.items():
            h=tuple(a+b for a,b in zip(e,f));r[h]=r.get(h,F(0))+c*d
    return clean(r)
def deriv(p,j):
    r={}
    for e,c in p.items():
        if e[j]:
            h=list(e);h[j]-=1;r[tuple(h)]=c*e[j]
    return clean(r)
def lap(p):return add(*(deriv(deriv(p,j),j) for j in range(3)))
def helm(p,k):return add(lap(p),scale(p,k*k))
X,Y,Z=mon((1,0,0)),mon((0,1,0)),mon((0,0,1))
Q=add(Z,scale(mul(X,Y),-2))

def radial_power(n):
    return {(2*j,0,2*(n-j)):F(comb(n,j)) for j in range(n+1)}
def coefficient(k,n):return (-k*k/F(4))**n/F(factorial(n)*factorial(n+1))
def amplitude(k,N):return add(*(scale(radial_power(n),coefficient(k,n)) for n in range(N+1)))
def circle_mean(a,b):
    # Ordinary integral is 2*pi times this normalized mean.
    if a%2 or b%2:return F(0)
    u,v=a//2,b//2
    return F(factorial(2*u)*factorial(2*v),4**(u+v)*factorial(u)*factorial(v)*factorial(u+v))
def gaussian_mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def angular_wave_coefficient(a,b,c,k):
    # Intrinsic functional on omega_X^a omega_Y^b omega_z^c, c_amplitude=1.
    if b==0:moment=(F(0),-2*circle_mean(a,c+1)/k)
    elif b==1:moment=(4*circle_mean(a+1,c)/(k*k),F(0))
    else:moment=(F(0),F(0))
    degree=a+b+c;i_power=[(1,0),(0,1),(-1,0),(0,-1)][degree%4]
    factor=k**degree/F(factorial(a)*factorial(b)*factorial(c))
    return gaussian_mul(moment,(i_power[0]*factor,i_power[1]*factor))

def main():
    pa=argparse.ArgumentParser();pa.add_argument('--output',default='CHECKS.json');args=pa.parse_args()
    if Path(args.output).name!=args.output:raise ValueError('Simple new output name required')
    out=Path(__file__).resolve().parent/args.output
    if out.exists():raise FileExistsError(out)
    records=[];counts={'truncation_cases':0,'exact_polynomial_assertions':0,'angular_Taylor_coefficients':0,'disk_moment_coefficients':0,'next_system_cases':0}
    for k in [F(1),F(3,2),F(2)]:
        for N in range(15):
            A=amplitude(k,N);W=mul(Q,A);remainder=scale(radial_power(N),k*k*coefficient(k,N))
            assert helm(W,k)==mul(Q,remainder)
            assert helm(W,k), 'No finite truncation is being promoted to an exact wave'
            assert not deriv(deriv(W,1),1)
            assert not add(mul(X,deriv(A,2)),scale(mul(Z,deriv(A,0)),-1))
            assert add(mul(X,helm(A,k)),scale(deriv(A,0),2))==mul(X,remainder)
            assert add(mul(Z,helm(A,k)),scale(deriv(A,2),2))==mul(Z,remainder)
            counts['truncation_cases']+=1;counts['exact_polynomial_assertions']+=6
        W=mul(Q,amplitude(k,12));matched=0
        for degree in range(25):
            for a in range(degree+1):
                for b in range(degree-a+1):
                    c=degree-a-b;actual=angular_wave_coefficient(a,b,c,k)
                    assert actual==(W.get((a,b,c),F(0)),F(0))
                    matched+=1
        assert matched==comb(27,3)
        counts['angular_Taylor_coefficients']+=matched
        for a in range(13):
            for b in range(13-a):
                n=a+b
                disk_moment=k**(2*n)*F(factorial(2*a)*factorial(2*b),4**n*factorial(a)*factorial(b)*factorial(n+1))
                fourier_coefficient=(-1)**n*disk_moment/F(factorial(2*a)*factorial(2*b))
                assert fourier_coefficient==coefficient(k,n)*comb(n,a)
                counts['disk_moment_coefficients']+=1
        records.append({'k':str(k),'truncation_N_range':[0,14],
            'nonzero_residual_formula':'k^2 a_N (z-2XY)(X^2+z^2)^N',
            'all_angular_coefficients_through_total_degree':24,'angular_coefficients_checked':matched})
    # Independently exercise every coefficient of the proposed next system (15).
    for m in range(5):
        aa=[add(mon((j+1,0,2),F(j+2,3)),mon((2,0,j),F(1-j,5)),mon((0,0,0),F(1,7))) for j in range(m+1)]
        A=add(*(mul(mon((0,j,0)),a) for j,a in enumerate(aa)))
        actual=helm(mul(Q,A),F(3,2));predicted={}
        def a(j):return aa[j] if 0<=j<=m else {}
        for j in range(m+2):
            term=add(mul(Z,helm(a(j),F(3,2))),scale(deriv(a(j),2),2),
                scale(mul(Z,a(j+2)),(j+2)*(j+1)),scale(mul(X,helm(a(j-1),F(3,2))),-2),
                scale(deriv(a(j-1),0),-4),scale(mul(X,a(j+1)),-2*(j+1)*(j+2)))
            predicted=add(predicted,mul(mon((0,j,0)),term))
        assert actual==predicted
        counts['next_system_cases']+=1
    payload={'candidate':'M82_saddle_second_transverse_annihilator_classification',
        'arithmetic':'Python standard-library Fraction, exact integer factorial/binomial and Gaussian rational pairs',
        'all_checks_passed':True,'counts':counts,'records':records,
        'all_order_proof':'Complete convergent recurrence and exact distribution/Green argument in PROOF.md; these finite checks alone do not prove the theorem.',
        'nonzero_complex_amplitude':'c=1 checked numerically only in the exact algebra sense; arbitrary c follows by exact complex linearity in the proof; c=0 separated.',
        'next_system_scope':'Only coefficient formula (15) checked, no solution/injectivity conclusion for omega_Y^3 g=0.',
        'strict_cap_counterexample':False,'general_saddle_injectivity_claimed':False,'original_physical_goal_solved':False,
        'native_verifier_invoked':False,
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    raw=(json.dumps(payload,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    with out.open('xb') as f:f.write(raw)
    sys.stdout.buffer.write(raw)

if __name__=='__main__':main()
