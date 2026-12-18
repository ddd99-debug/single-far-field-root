"""Independent quadrature diagnostic. Python 3.12 with NumPy. No actual obstacle."""
import math
import sys
import numpy as np

def j0(x):
    # 0 <= x <= 2.5 in the diagnostic. No general-purpose Bessel evaluator.
    term=np.ones_like(x)
    s=term.copy()
    for j in range(1,32):
        term*=(-x*x/(4*j*j))
        s+=term
    return s

def solve_zero(F,a,b):
    assert F(a)*F(b)<0
    for _ in range(64):
        m=(a+b)/2
        if F(a)*F(m)<=0:
            b=m
        else:
            a=m
    return (a+b)/2

print("Numerical check only. Python",sys.version.split()[0],"NumPy",np.__version__)
for n in (96,168,256):
    mu,w=np.polynomial.legendre.leggauss(n)
    H=15*(1+mu**2)/28
    root=np.sqrt(1-mu**2)
    f=2j*H
    R=solve_zero(lambda r:1-np.dot(w,H*j0(r*root)),1.,2.)
    T=solve_zero(lambda t:math.cosh(t)-np.dot(w,H*j0(root)*np.exp(-mu*t)),0.2,1.4)
    d=2+0*mu
    data=[]
    def row(r,x,y,j,b):
        a=j0(r*root)*(1j*mu)**j*np.exp(1j*mu*x)
        u=a*np.cosh(mu*y)
        v=1j*a*np.sinh(mu*y)
        val=np.dot(w,H*a*np.exp(-mu*y))
        assert abs(val-b)<2e-13
        for z,rhs in ((u,b.real),(v,b.imag)):
            if np.max(np.abs(z))<1e-14:
                assert abs(rhs)<1e-14
            else:
                assert abs(np.dot(w,H*z)-rhs)<2e-13
                data.append((z.conjugate()/d,rhs))
    def cost():
        rep,b=zip(*data)
        rr=np.array(rep)
        gram=((rr*(w*d)) @ rr.conj().T).real
        x=np.linalg.pinv(gram,hermitian=True,rcond=1e-13)@b
        coeff=np.linalg.lstsq((rr*np.sqrt(w*d)).T,np.sqrt(w*d)*H,rcond=1e-13)[0]
        p=coeff@rr
        cost=float(np.dot(b,x))
        err=np.max(np.abs(gram@x-b))
        check=np.dot(w*d,abs(p)**2)
        assert abs(cost-check)<5e-10 and err<2e-10
        return cost,err,np.linalg.matrix_rank(gram)
    row(R,0,0,0,1.)
    row(R,0,0,1,0.)
    a,e1,r1=cost()
    row(1.,0,T,0,complex(math.cosh(T)))
    b,e2,r2=cost()
    actual=np.dot(w*d,H**2)
    print(f"n={n}, R={R:.13f}, T={T:.13f}, ranks=({r1},{r2})")
    print(f"  real={a:.13f}, joint={b:.13f}, actual={actual:.13f}, actual-joint={actual-b:.6e}")
    print(f"  max system residual={max(e1,e2):.3e}, optical residual={abs(2*(2*15*2/28)-np.dot(w,abs(f)**2)):.3e}")
    assert abs(a-2.14241267313)<2e-10 and abs(b-2.14285692593)<2e-10 and abs(actual-15/7)<1e-12
    assert actual>b>a
print("Not a physical shell, a tube exit or a proof.")
