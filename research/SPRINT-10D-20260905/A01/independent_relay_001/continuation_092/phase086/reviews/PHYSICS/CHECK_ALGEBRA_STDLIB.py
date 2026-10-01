"""Exact auxiliary polynomial checks using only installed Python's standard library.
The prior SymPy attempt is retained unchanged. No physical scattering is solved.
"""
from fractions import Fraction as F

def trim(p):
    p=list(map(F,p))
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def addp(a,b):
    return trim([(a[j] if j<len(a) else 0)+(b[j] if j<len(b) else 0) for j in range(max(len(a),len(b)))])
def mulp(a,b):
    q=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): q[i+j]+=x*y
    return trim(q)
def deriv(p,n=1):
    for _ in range(n): p=trim([j*p[j] for j in range(1,len(p))] or [0])
    return p
def at(p,x): return sum(c*F(x)**j for j,c in enumerate(p))
def expr(*terms):
    q={}
    for a in terms:
        for key,c in a.items(): q[key]=q.get(key,F(0))+c
    return {key:c for key,c in q.items() if c}
def shift(q,n=0,scale=1): return { (power+n,basis):c*F(scale) for (power,basis),c in q.items() if c*scale }
def term(power,basis,c): return {(power,basis):F(c)} if c else {}
def integral(p,part):
    q={}
    # (-1)^j / i^(j+1): -i, 1, i, -1.
    phases=[(0,-1),(1,0),(0,1),(-1,0)]
    for j in range(len(p)):
        pj=deriv(p,j); high=at(pj,2); low=at(pj,0)
        re,im=phases[j%4]; power=-j-1
        if part=='cos':
            q=expr(q,term(power,'C',re*high),term(power,'S',-im*high),term(power,'1',-re*low))
        else:
            q=expr(q,term(power,'S',re*high),term(power,'C',im*high),term(power,'1',-im*low))
    return q
def check(name,q):
    assert not q,(name,q)
    print(name+': EXACT_ZERO')

for n in range(6):
    if n<4:
        W=[F(0)]*n+[F(1)]; M=[x/2 for x in W]
    else:
        W=[F(0)]; M=mulp([0,2,-1],[F(0)]*(n-4)+[F(1)])
    A=mulp([0,1],W); V=mulp([0,2,-1],M); W0=at(W,0); W2=at(W,2)
    assert at(deriv(V),0)==W0 and at(deriv(V),2)==-W2
    I=integral(A,'sin'); H=integral(V,'cos')
    r1=shift(expr(term(0,'S',at(deriv(A),2)),shift(integral(deriv(A,2),'sin'),scale=-1)),-2)
    r2=shift(expr(term(0,'S',-at(deriv(V,2),2)),integral(deriv(V,3),'sin')),-3)
    check('basis_%d_axial_IBP'%n,expr(I,term(-1,'C',2*W2),shift(r1,scale=-1)))
    check('basis_%d_transverse_IBP'%n,expr(H,term(-2,'C',W2),term(-2,'1',W0),shift(r2,scale=-1)))
    check('basis_%d_endpoint_elimination'%n,expr(H,shift(I,-1,F(-1,2)),term(-2,'1',W0),shift(r1,-1,F(1,2)),shift(r2,scale=-1)))
assert F(1,4)**2==F(1,16)
print('Squared 1/(4pi) far-field amplitude has exact coefficient 1/(16pi^2).')
print('18 exact polynomial identities passed. These are auxiliary algebra checks, not proof of physical realization or the all-smooth theorem.')
