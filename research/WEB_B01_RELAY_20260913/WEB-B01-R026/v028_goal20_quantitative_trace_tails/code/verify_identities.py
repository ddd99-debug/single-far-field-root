#!/usr/bin/env python3
"""Exact-rational regression checks. Not an independent PDE audit."""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, math

def df(n):
    return math.prod(range(1,n+1,2)) if n>=1 else 1

def central(n):
    return F(math.comb(2*n,n),4**n)

def normalized_hankel_coefficient(n,p):
    # W_n(z) = exp(i z) sum_{j=0}^n A_nj (-i z)^j/j!.
    a=F(1); s=F(0)
    for j in range(min(n,p)+1):
        if j:
            a *= F(2*(n-j+1),2*n-j+1)
        s += a*F((-1)**j,math.factorial(j)*math.factorial(p-j))
    unit=[(1,0),(0,1),(-1,0),(0,-1)][p%4]
    return (unit[0]*s,unit[1]*s)

def toeplitz(symbol,x):
    y={}
    for m,a in symbol.items():
        for n,b in x.items():
            if n+m>=0:
                y[n+m]=y.get(n+m,F(0))+a*b
    return {n:v for n,v in y.items() if v}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    out=ap.parse_args().out;out.mkdir(parents=True,exist_ok=False)
    counts={}; records={}
    c=0
    for n in range(1,33):
        ev=F(1)
        for k in range(n+11):
            if k:ev /= 2*k*(2*n-2*k+1)
            assert normalized_hankel_coefficient(n,2*k)==(ev,F(0));c+=1
        for p in range(1,2*n,2):
            assert normalized_hankel_coefficient(n,p)==(0,0);c+=1
        odd=F(1,df(2*n-1)*df(2*n+1))
        for k in range(10):
            if k:odd *= F(-1,2*k*(2*n+2*k+1))
            assert normalized_hankel_coefficient(n,2*n+1+2*k)==(0,odd);c+=1
    counts['complete_hankel_even_odd_series_coefficients']=c
    c=0
    for n in range(1,65):
        for m in range(1,257):
            assert 2*m*abs(2*n-2*m+1)>=2*n;c+=1
    counts['coefficient_denominator_inequality_samples']=c
    c=0
    for n in range(513):
        an=central(n)
        assert an*an<=F(1,3*n+1);c+=1
        lhs=F(2*n+3,2)*central(n+1)**2
        rhs=F(2*n+1,2)*an**2
        assert lhs/rhs==1-F(1,4*(n+1)**2);c+=1
    counts['central_binomial_and_Wallis_ratio']=c
    c=0
    for n in range(65):
        for j in range(n+1):
            before=F(2*n+1,2)*central(n-j)**2*central(j)**2
            after=F(2*n+3,2)*central(n+1-j)**2*central(j)**2
            assert after<=before<=F(1,2);c+=1
    counts['monotone_diagonal_and_uniform_bounds']=c
    c=0
    for k in range(64):
        for last in [k+1,k+5,k+20]:
            lhs=sum((F(1,4*m*m-1) for m in range(k+1,last+1)),F(0))
            assert lhs==F(1,2*(2*k+1))-F(1,2*(2*last+1));c+=1
    counts['telescoping_Wallis_log_majorant']=c
    c=0
    for n in range(9):
        x={n:F(1)}
        assert toeplitz({-1:F(1)},toeplitz({1:F(1)},x))==x;c+=1
        rev=toeplitz({1:F(1)},toeplitz({-1:F(1)},x))
        assert rev==(x if n else {});c+=1
    counts['coanalytic_order_and_shift']=c
    records['wrong_order_countercheck']={
        'T_zbar_T_z_on_one':{'0':'1'},
        'T_z_T_zbar_on_one':{},
        'both_are_not_identical':True}
    assert normalized_hankel_coefficient(1,3)==(0,F(1,3))
    records['radiating_odd_part_cannot_be_deleted']={'n':1,'power':3,'coefficient':'i/3'}
    result={'scope':'finite exact algebra regression only; general operator proof is in RESULT.md',
            'counts':counts,'total_checks':sum(counts.values()),'counterchecks':records,
            'independent_audit':'NOT_RUN','PDE_zero_test_performed':False}
    (out/'identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print('EXACT_RATIONAL_CHECKS',result['total_checks'],'PASSED')
    print('NOT_AN_INDEPENDENT_PDE_AUDIT')
if __name__=='__main__':main()
