"""New finite Fraction transcription checks, not a tail/convergence proof."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import hashlib,json,sys
checks=[]
def check(name,a,b):
    ok=a==b
    checks.append({'name':name,'passed':ok})
    if not ok:raise AssertionError((name,a,b))
def D(l):return F(factorial(2*l),2**l*factorial(l))
def moment(n):return F(0) if n%2 else F(2,n+1)
psi_norm=moment(0)-moment(2)
psi_fourth=moment(0)-2*moment(2)+moment(4)
tpsi_norm=moment(2)-moment(4)
check('rank5_barPsi_projection',psi_fourth/psi_norm,F(4,5))
check('rank5_t_projection',tpsi_norm/moment(2),F(2,5))
check('real_rank5_diagonal_determinant',F(4,5)**2*F(2,5)**2,F(64,625))

# Exact reverse finite Hankel coefficients after removal of e^(ir).
# Each coefficient is (-i)^s times the real quantity compared below.
for l in range(41):
    for s in range(l+1):
        q=l-s
        reversed_coefficient=F(factorial(l+q),factorial(q)*factorial(l-q)*2**q)/D(l)
        product=F(1)
        for j in range(s):product*=F(2*(l-j),2*l-j)
        check(f'reverse_Hankel_l{l}_s{s}',reversed_coefficient,product/factorial(s))
        check(f'reverse_product_bound_l{l}_s{s}',F(0)<product<=1,True)
    for q in range(1,l+1):
        def A(q):
            return F(factorial(l+q),factorial(l-q))*F(factorial(2*q),4**q*factorial(q)**2)
        ratio=A(q-1)/A(q)
        check(f'positive_Hankel_backward_ratio_l{l}_q{q}',ratio,
              F(2*q,(2*q-1)*(l+q)*(l-q+1)))
        check(f'positive_Hankel_backward_bound_l{l}_q{q}',
              ratio<=F(2,(l+1)*(l-q+1)),True)

# A tiny exact symbolic ring in named commuting variables and epsilon.
def mon(*names):return tuple(sorted(names))
def add(p,q):
    out=dict(p)
    for key,a in q.items():out[key]=out.get(key,F(0))+a
    return {key:a for key,a in out.items() if a}
def mul(p,q):
    out={}
    for (e,m),a in p.items():
        for (f,n),b in q.items():
            if e+f<=3:
                key=(e+f,mon(*(m+n)))
                out[key]=out.get(key,F(0))+a*b
    return out
def scale(p,c):return {key:a*c for key,a in p.items()}
def var(name,e=0):return {(e,mon(name)):F(1)}
unit={(0,()):F(1)}
d=add(add(var('f',1),var('g',2)),var('h',3))
d2=mul(d,d);d3=mul(d2,d)
expansion={}
for term in [mul(d,var('U0_prime')),scale(mul(d2,var('U0_second')),F(1,2)),
             scale(mul(d3,var('U0_third')),F(1,6)),var('W',1),
             mul(d,var('W_prime',1)),scale(mul(d2,var('W_second',1)),F(1,2)),
             var('Z',2),mul(d,var('Z_prime',2)),var('T',3)]:
    expansion=add(expansion,term)
third={m:a for (e,m),a in expansion.items() if e==3}
expected={mon('T'):F(1),mon('f','Z_prime'):F(1),mon('g','W_prime'):F(1),
          mon('f','f','W_second'):F(1,2),mon('f','g','U0_second'):F(1),
          mon('f','f','f','U0_third'):F(1,6),mon('h','U0_prime'):F(1)}
check('whole_third_Taylor_coefficient',third,expected)

out={'result':'PASS','check_count':len(checks),'checks':checks,
     'scope':'Finite exact identities only; all-degree identities, flux, tails and finite-N realization are proved analytically.',
     'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'python':sys.version,'executable':sys.executable,
     'third_Taylor_terms':{' * '.join(m):str(a) for m,a in sorted(third.items())}}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='checks'},indent=2))

