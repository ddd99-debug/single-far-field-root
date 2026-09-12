import math,cmath,json
from pathlib import Path
from fractions import Fraction
from probe import jseq,hseq
from two import solve,Pair
p=Path(__file__).resolve().parent

def gaunt(l,m,n):
    if (l+m+n)%2 or n<abs(l-m) or n>l+m:return 0.
    g=(l+m+n)//2;f=math.factorial
    return float(Fraction(f(g)**2*f(2*g-2*l)*f(2*g-2*m)*f(2*g-2*n),f(g-l)**2*f(g-m)**2*f(g-n)**2*f(2*g+1)))

def matrix(a,c,N):
    j=jseq(a,N);ha=hseq(a,N);hh=hseq(2*c,2*N)
    return [[(2*m+1)*j[m]/ha[l]*sum((2*n+1)*1j**(m+l+n)*hh[n]*gaunt(l,m,n) for n in range(abs(l-m),l+m+1,2)) for l in range(N+1)] for m in range(N+1)]

if __name__=='__main__':
    a,c,N=5,8,30
    M=matrix(a,c,N);j=jseq(a,N)
    bc=solve([[(1 if m==l else 0)+M[m][l] for l in range(N+1)] for m in range(N+1)],[-(2*m+1)*j[m]*math.cos(c+m*math.pi/2) for m in range(N+1)])
    bs=solve([[(1 if m==l else 0)-M[m][l] for l in range(N+1)] for m in range(N+1)],[-(2*m+1)*j[m]*math.sin(c+m*math.pi/2) for m in range(N+1)])
    pair=Pair(a,c,N);coll=list(pair.co)
    pair.co=[(-1)**l*(bc[l]-1j*bs[l]) for l in range(N+1)]+[bc[l]+1j*bs[l] for l in range(N+1)]
    val=pair.eval(4.089043275649156,-2.3304270251843415)
    out={'status':'exploratory exact-formula floating evaluation, not a certificate','a':a,'c':c,'N':N,'coefficient_max_difference_from_collocation':max(abs(x-y) for x,y in zip(coll,pair.co)),'boundary_residual':pair.residual(),'root_values':[[z.real,z.imag] for z in val],'norm_bc':sum(abs(z) for z in bc),'norm_bs':sum(abs(z) for z in bs)}
    (p/'trans.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out,indent=2))
