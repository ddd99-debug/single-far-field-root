"""Exact rational enclosure of the ACTUAL infinite-series sphere density.

No floating-point number is used in any assertion.  See PROOF.md for the
analytic infinite-tail bound and the identification with the physical field.
"""
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path
import json

def add(z,w): return (z[0]+w[0],z[1]+w[1])
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def scale(z,c): return (c*z[0],c*z[1])
def div(z,w):
    n=w[0]*w[0]+w[1]*w[1]
    assert n>0
    return ((z[0]*w[0]+z[1]*w[1])/n,(z[1]*w[0]-z[0]*w[1])/n)
def ipow(l): return ((F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1)))[l%4]
def interval_mul(a,b):
    c=[a[i]*b[j] for i in (0,1) for j in (0,1)]
    return (min(c),max(c))
def interval_sub(a,b): return (a[0]-b[1],a[1]-b[0])
def det_box(z,w): return interval_sub(interval_mul(z[0],w[1]),interval_mul(z[1],w[0]))
def exponential_minus_i(t,N=80):
    # Taylor theorem in the real variable t; every derivative has modulus 1.
    z=(F(0),F(0))
    for n in range(N+1): z=add(z,scale(ipow(-n),t**n/F(factorial(n))))
    return z,abs(t)**(N+1)/F(factorial(N+1))

a=F(3); L=24
rs=[(F(0),-1/a),(-1/a,-1/a**2)] # h_l(a)=exp(ia)*r_l
for l in range(1,L): rs.append(add(scale(rs[-1],F(2*l+1)/a),scale(rs[-2],F(-1))))
# Independently check the exact positive modulus-square identity for each
# retained term.  Its all-l proof is given in PROOF.md.
for l,r in enumerate(rs):
    expected=sum(F(factorial(2*m)*factorial(l+m),2**(2*m)*factorial(m)**2*factorial(l-m))*a**(-2*m-2) for m in range(l+1))
    assert r[0]**2+r[1]**2==expected

n=L+1
first_tail=F(2*n+1)*a**(n-1)/F(prod(range(1,2*n,2)))
ratio=a*F(2*n+3,(2*n+1)**2)
assert ratio<F(1,2)
tail=2*first_tail
assert tail<F(1,10**17)

mus=[F(-1),F(1,2),F(1)]
coarse=[[(F(5788,10000),F(5789,10000)),(F(-21084,10000),F(-21083,10000))],
        [(F(4112,10000),F(4114,10000)),(F(-294,10000),F(-292,10000))],
        [(F(-1846,10000),F(-1844,10000)),(F(1398,10000),F(1401,10000))]]
rows=[]
for mu,box in zip(mus,coarse):
    ps=[F(1),mu]
    for l in range(1,L): ps.append((F(2*l+1)*mu*ps[-1]-F(l)*ps[-2])/F(l+1))
    s=(F(0),F(0))
    for l in range(L+1): s=add(s,scale(div(ipow(l),rs[l]),F(2*l+1)*ps[l]))
    s=mul((F(0),-1/a**2),s)
    e,er=exponential_minus_i(a*(1+mu))
    z=mul(e,s)
    error=(abs(s[0])+abs(s[1]))*er+tail
    intervals=[(c-error,c+error) for c in z]
    for c,b in zip(intervals,box): assert b[0]<c[0]<=c[1]<b[1]
    rows.append({'mu':str(mu),'finite_sum':[str(c) for c in s],
                 'exponential_remainder':str(er),'total_coordinate_error':str(error),
                 'coarse_boxes':[[str(c) for c in b] for b in box]})

dets=[det_box(coarse[j],coarse[(j+1)%3]) for j in range(3)]
assert all(d[0]>F(1,20) for d in dets)
# All three vertices have norm < 3, so every edge has length < 6.
# The three positive oriented determinants put 0 strictly inside, and its
# distance from every side is > (1/20)/6 = 1/120.
for z in coarse:
    assert sum(max(abs(c) for c in b)**2 for b in z)<9

out={'classification':'EXACT_RATIONAL_CERTIFICATE_WITH_PROVED_INFINITE_TAIL',
     'a':str(a),'L':L,'exponential_order':80,'tail_bound':str(tail),
     'rows':rows,'cyclic_determinant_intervals':[[str(c) for c in d] for d in dets],
     'certified_closed_disk_radius':'1/120','assertions':'ALL PASSED'}
Path(__file__).with_name('exact_phase_certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('ACTUAL SPHERE PHASE CERTIFICATE: ALL EXACT ASSERTIONS PASSED')
print('a=3, L=24, exponential Taylor degree=80; infinite tail < 10^-17')
for row in rows: print('mu='+row['mu']+' boxes='+str(row['coarse_boxes']))
print('cyclic determinant intervals:',[[str(c) for c in d] for d in dets])
print('Closed disk B(0,1/120) lies strictly inside the three-value convex hull.')
