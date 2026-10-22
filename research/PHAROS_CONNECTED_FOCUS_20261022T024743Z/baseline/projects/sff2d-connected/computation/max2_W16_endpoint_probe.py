"""Bounded diagnostic for the W16 text-only-certificate repair.

Determine a usable degree for R'+Q'R=A. Floating values are diagnostic
only; a later written rational residual identity is required for proof.
"""
import numpy as np
import sympy as sp
from numpy.polynomial import chebyshev as ch

z=sp.symbols('z')
den=1+z*z
C=(1-z*z)/den
Y=2*z/den
u=C*C
h=1+sp.Rational(89,24)*u**2-sp.Rational(81,40)*u**3
hp=-Y*(sp.Rational(89,6)*C**3-sp.Rational(243,20)*C**5)
p=sp.Rational(32,15)*Y*C**3*(27*u-20)
pp=sp.Rational(32,15)*u*(162*u**2-215*u+60)
fh=1+sp.Rational(89,2)*u-sp.Rational(931,8)*u**2+sp.Rational(567,8)*u**3
fp=-32*Y*C*(8-56*u+63*u*u)

for label,v,vp,f,eps in [('plus',h,hp,fh,sp.Rational(1,1000)),
                        ('minus',p,pp,fp,sp.Rational(9,100000))]:
    H=1+eps*v
    x=-H*C+eps*vp*Y
    y=H*Y+eps*vp*C
    Q=sp.cancel(2*(15*x-y))
    A=sp.cancel((-15*C-Y)*C*C*(1+eps*f)*2/den)
    Qp=sp.diff(Q,z)
    qfun=sp.lambdify(z,Q,'numpy')
    qp=sp.lambdify(z,Qp,'numpy')
    afun=sp.lambdify(z,A,'numpy')
    print(label,flush=True)
    print('Q numerator:',sp.Poly(sp.cancel(Q*den**7),z),flush=True)
    print('A numerator:',sp.Poly(sp.cancel(A*den**10),z),flush=True)
    for N in [32,48,64,80,96,128]:
        xx=np.cos(np.pi*np.arange(N+1)/N)
        V=ch.chebvander(xx,N)
        D=np.column_stack([ch.chebval(xx,ch.chebder(np.eye(N+1)[j]))
                           for j in range(N+1)])
        mat=D+qp(xx)[:,None]*V
        rhs=afun(xx)
        mat[N//2]=V[N//2]
        rhs[N//2]=0
        coeff=np.linalg.solve(mat,rhs)
        grid=np.linspace(-1,1,4001)
        residual=afun(grid)-ch.chebval(grid,ch.chebder(coeff))-qp(grid)*ch.chebval(grid,coeff)
        endpoint=ch.chebval(1,coeff)*np.exp(qfun(1))-ch.chebval(-1,coeff)*np.exp(qfun(-1))
        print('N',N,'max_residual',np.max(np.abs(residual)),
              'endpoint',endpoint,'tail',np.max(np.abs(coeff[-8:])),flush=True)
