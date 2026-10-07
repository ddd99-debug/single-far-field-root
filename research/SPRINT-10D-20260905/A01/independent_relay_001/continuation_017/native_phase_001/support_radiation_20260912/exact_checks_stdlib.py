"""Exact standard-library Laurent algebra; no numerical claims."""
from fractions import Fraction as Q

# Laurent polynomial dictionary (r exponent,k exponent)->rational coefficient.
def add(*polys):
    ans={}
    for poly in polys:
        for e,c in poly.items(): ans[e]=ans.get(e,Q(0))+c
    return {e:c for e,c in ans.items() if c}
def scale(poly,c=1,dr=0,dk=0):
    return {(a+dr,b+dk):Q(c)*v for (a,b),v in poly.items() if c*v}
def diff(poly):
    return {(a-1,b):a*v for (a,b),v in poly.items() if a*v}
# Pair (A,B) represents A sin(kr)+B cos(kr).
def D(pair):
    a,b=pair
    return add(diff(a),scale(b,-1,dk=1)),add(scale(a,dk=1),diff(b))
f=({(-3,-2):Q(1)},{(-2,-1):Q(-1)})
df=D(f)
ddf=D(df)
residual=tuple(add(ddf[j],scale(df[j],4,dr=-1),scale(f[j],dk=2)) for j in range(2))
print('f(r)=sin(kr)/(k^2 r^3)-cos(kr)/(k r^2)')
print('f double prime + 4 f prime/r + k^2 f, exact (sin,cos) coefficient dictionaries:',residual)
assert residual==({},{})

def matmul(a,b):
    return [[sum(a[i][h]*b[h][j] for h in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
I=[[1,0,0],[0,1,0],[0,0,1]]
s1=[[-1,0,0],[0,1,0],[0,0,1]]
s2=[[-1,0,0],[0,1,0],[0,0,-1]]
incoming=[[1],[2],[0]]
assert matmul(s1,s1)==I and matmul(s2,s2)==I
assert matmul(s1,incoming)==matmul(s2,incoming)
assert s1!=s2
print('Distinct real symmetric unitary matrices agree on incoming vector:',matmul(s1,incoming))
print('Exact checks passed. These are hostile identity tests, not a physical obstacle counterpair.')
