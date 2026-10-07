"""Fresh finite exact checks supplementing, not replacing, the written code audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json, random
from dyadic_interval import I,C,Q,js,expi,legendre
from certify import pdot,exact_tail_sums

root=Path(__file__).resolve().parent
def bounds(a): return F(a.lo,Q),F(a.hi,Q)
def contains(a,v):
    l,h=bounds(a)
    assert l<=v<=h,(a,v)
def contains_interval(a,l,h):
    assert F(a.lo,Q)<=l<=h<=F(a.hi,Q)

comparisons={}
for file in ('certificate_core_exact.json','certificate_tail_exact.json'):
    actual=json.loads((root/file).read_text())
    supplied=json.loads((root/('supplied_'+file)).read_text())
    comparisons[file]={'all_values_identical':actual==supplied,'all_bytes_identical':(root/file).read_bytes()==(root/('supplied_'+file)).read_bytes()}
    assert actual==supplied,file

rng=random.Random(20260910)
arithmetic_cases=0
for _ in range(300):
    v=sorted(F(rng.randint(-2000,2000),rng.randint(1,511)) for _ in range(2))
    w=sorted(F(rng.randint(-2000,2000),rng.randint(1,511)) for _ in range(2))
    a,b=I(*v),I(*w)
    av,bv=bounds(a),bounds(b)
    for x,y in product(av,bv):
        contains(a+b,x+y);contains(a-b,x-y);contains(a*b,x*y)
    for x in av:contains(-a,-x);contains(a.sq(),x*x)
    if av[0]<=0<=av[1]:contains(a.sq(),F(0))
    if not av[0]<=0<=av[1]:
        for x in av:contains(a.inv(),1/x)
    s=a.sq().sqrt()
    sl,sh=bounds(s);al,ah=bounds(a.sq())
    assert sl>=0 and sl*sl<=al and sh*sh>=ah
    arithmetic_cases+=1

# Test complex pdot against every endpoint corner, using exact Fraction definitions.
pdot_cases=0
for _ in range(20):
    row=[];vec=[]
    for j in range(2):
        u=rng.randrange(-9,10)*(Q//16);v=rng.randrange(-9,10)*(Q//16)
        row.append((u,v))
        a=sorted(F(rng.randrange(-50,51),37) for k in range(2))
        b=sorted(F(rng.randrange(-50,51),29) for k in range(2))
        vec.append(C(I(*a),I(*b)))
    got=pdot(row,vec)
    choices=[list(product(bounds(v.re),bounds(v.im))) for v in vec]
    for pts in product(*choices):
        re=sum(F(u,Q)*x-F(v,Q)*y for (u,v),(x,y) in zip(row,pts))
        im=sum(F(u,Q)*y+F(v,Q)*x for (u,v),(x,y) in zip(row,pts))
        contains(got.re,re);contains(got.im,im)
    pdot_cases+=1

# Independently sum rational Bessel coefficients; dyadic arithmetic is not used here.
bessel_cases=0
vals=js(I(3),80)
lead=F(1)
for ell in range(81):
    if ell:lead*=F(3,2*ell+1)
    term=lead;s=term
    for n in range(1,161):
        term*=F(-9,2*n*(2*ell+2*n+1));s+=term
    nxt=term*F(-9,2*161*(2*ell+323))
    contains_interval(vals[ell],s-abs(nxt),s+abs(nxt))
    bessel_cases+=1

# Independent geometric-moment formulas p=1 and p=3 (no finite differences).
tail_cases=0
for n in (0,3,40,80):
    for t in (F(1,4),F(400,841),F(7,8)):
        w=2*(n+1)+1
        p1=t**(n+1)*(w/(1-t)+2*t/(1-t)**2)
        p3=t**(n+1)*(w**3/(1-t)+6*w*w*t/(1-t)**2+12*w*t*(1+t)/(1-t)**3+8*t*(1+4*t+t*t)/(1-t)**4)
        assert exact_tail_sums(n,t,1)==p1
        assert exact_tail_sums(n,t,3)==p3
        tail_cases+=2

# A separate rational exponential summation to degree 260 at all real endpoints.
# The 3^10 factor gives a rigorous bound on exp(|x|) for these |x| <= 10.
from math import factorial
exponential_cases=0
for x in (I(3),I(F('8.710564338967')),I(F('8.710554338967'),F('8.710574338967'))):
    got=expi(x)
    for z in bounds(x):
        re=F(1);im=F(0);tr=F(1);ti=F(0)
        for n in range(1,261):
            tr,ti=-ti*z/n,tr*z/n
            re+=tr;im+=ti
        rem=F(3**10)*abs(z)**261/factorial(261)
        contains_interval(got.re,re-rem,re+rem)
        contains_interval(got.im,im-rem,im+rem)
        exponential_cases+=1

result={'raw_endpoint_comparisons':comparisons,'real_interval_cases':arithmetic_cases,'complex_pdot_all_corner_cases':pdot_cases,'rational_bessel_reference_degrees':bessel_cases,'rational_geometric_moment_cases':tail_cases,'rational_exponential_endpoint_cases':exponential_cases,'all_checks_passed':True,'scope':'Finite exact checks and byte comparison supplement the analytical audit. They do not establish the infinite-system theorem by themselves.'}
(root/'independent_arithmetic_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
