"""Independent exact j+8 trace check, Python 3 and SymPy 1.14.
B=b^2, K=1/4-n^2, a=a4, c=c6, f=f7 and g=g9 in PA4a.
The symbolic j represents any allowed positive leading order.
"""
import sympy as s
from sympy import I, re, im, conjugate as bar, expand as ex, prod, factor as fact
from functools import lru_cache
j,B,K,a,c,f,g=s.symbols('j B K a c f g',real=True)
# z=(u+i a_phys)/(sqrt(2) b), R=1+((1-i)z+(1+i)zbar)/2
z=[0,1,(1-I)/4,0,(1+I)*a,0,(1-I)*c,I*f]
@lru_cache(None)
def powR(m,r,k):
    if r<k or k<0 or r<m:return s.S.Zero
    if m==0:return s.S.One if r==0 else s.S.Zero
    v=0
    for t in range(1,r+1):
        v+=(1-I)*z[t]*powR(m-1,r-t,k)+(1+I)*bar(z[t])*powR(m-1,r-t,k-t)
    return ex(v/2)
@lru_cache(None)
def pot0(r,k):
    if r<k or k<0:return s.S.Zero
    return ex(2*B*int(r==0)+2*K*sum((-1)**m*(m+1)*powR(m,r,k) for m in range(r+1)))
@lru_cache(None)
def pot(r,k):
    return ex(sum((i+1)*(l+1)*z[i+1]*bar(z[l+1])*pot0(r-i-l,k-l)
                  for i in range(r-k+1) for l in range(k+1)))
# pot(r,k) is the degree-r coefficient with k barred powers in
# 2 |z'|^2 (B+K/R^2). A[r,k]/P(r) multiplies W^(j+r-k) Wbar^k,
# with imaginary part taken last. P(r) clears all j denominators.
free=s.symbols("free", real=True)
P=lambda r:prod(j+t for t in range(1,r))
A={(0,0):s.S.One}
for r in range(1,9):
    for k in range(1,r):
        v=0
        for d in range(r-1):
            m=r-2-d
            for l in range(d+1):
                if (m,k-1-l) in A:
                    v+=pot(d,l)*A[m,k-1-l]*prod(j+t for t in range(max(1,m),r))
        A[r,k]=s.cancel(-v/(4*(j+r-k)*k))
        assert s.denom(A[r,k]).is_Integer
    trace=ex(im(sum(A[r,k] for k in range(1,r))))
    if r%4==0:
        print('r',r,'trace/P',s.factor(trace/P(r)),flush=True)
        if r==4:assert trace==0
        A[r,0]=free*P(4) if r==4 else 0
    else:
        # Harmonic correction with the required mirror symmetry.
        A[r,0]=ex(-trace*(I+[0,-1,0,1][r%4]))
        assert ex(im(A[r,0])+trace)==0
C=ex(s.cancel(trace/j)+g*P(8))
X=(j+3)*(j+5)
pred=g*X*(X-8)-X*(3*f*(B+K)+(a+6*c)*K)+2*a*(B*B-K*K-2*K)
assert s.expand(C-(j+2)*(j+4)*(j+6)*pred)==0
print("PA4a checked, including the arbitrary j+4 harmonic.")
