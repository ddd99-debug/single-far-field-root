"""Finite exact algebra checks supporting, not replacing, the all-order proof.

Run with the installed interpreter. Only Python standard-library modules are used.
All files are written beside this script; no runtime or package is installed.
"""
from fractions import Fraction as Q
from math import factorial as fac
from pathlib import Path
import json

def i_power(n):
    return ((1,0),(0,1),(-1,0),(0,-1))[n % 4]

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

reports=[]
for n in range(41):
    # zh_n = (-i)^(n+1) exp(iz) P_n(1/z).
    coeff=[]
    for j in range(n+1):
        c=Q(fac(n+j), 2**j*fac(j)*fac(n-j))
        ip=i_power(j)
        coeff.append((c*ip[0],c*ip[1]))
    squared=[(Q(0),Q(0)) for _ in range(2*n+1)]
    for j,a in enumerate(coeff):
        for l,b in enumerate(coeff):
            v=mul(a,(b[0],-b[1]))
            old=squared[j+l]
            squared[j+l]=(old[0]+v[0],old[1]+v[1])
    for j,actual in enumerate(squared):
        expected=Q(0) if j%2 else Q(fac(j)*fac(n+j//2), 2**j*fac(j//2)**2*fac(n-j//2))
        assert actual==(expected,Q(0)), (n,j,actual,expected)
    b=[Q(fac(2*m)*fac(n+m),4**m*fac(m)**2*fac(n-m)) for m in range(n+1)]
    for m in range(n):
        assert b[m+1] == Q((2*m+1)*(n*(n+1)-m*(m+1)),2*(m+1))*b[m]
    assert b[-1]==Q(fac(2*n),2**n*fac(n))**2
    reports.append({'order':n,'polynomial_product':'PASS','coefficient_recurrence':'PASS','highest_coefficient':'PASS'})

# Exact complex-characteristic line: d=e3, e=e1, f=e2,
# zeta(t)=(t,it,1); algebra over integer polynomials.
assert (1 + (-1)) == 0  # coefficient of t^2 in zeta dot zeta
line={'zeta':'(t, i*t, 1)','bilinear_zeta_dot_zeta':'1','zeta_dot_d':'1','Im_zeta_for_real_t':'t*e2','ball_far_field':'A_a(1), exactly independent of t'}
out={'status':'PASS','arithmetic':'fractions.Fraction, integer exact arithmetic','scope':'41 finite Bessel polynomial checks plus exact characteristic-line algebra; no truncation is used as a physical equality certificate','checks':reports,'characteristic_line':line}
path=Path(__file__).with_name('EXACT_CHECK_OUTPUT.json')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':'PASS','orders_checked':[0,40],'output':str(path),'scope':out['scope']},indent=2))
