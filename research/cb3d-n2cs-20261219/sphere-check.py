"""Independent numerical check of the ordered imaginary kernel. Not a nested example."""
import numpy as np
import sys
print(sys.version.split()[0],np.__version__)
R=1.8
# h_0 and h_1, outgoing recurrence at x=R.
h=[-1j*np.exp(1j*R)/R,-np.exp(1j*R)*(1+1j/R)/R]
for l in range(1,37):
    h.append((2*l+1)*h[-1]/R-h[-2])
coeff=np.array([-1j*(2*l+1)*(1j**l)/(R**2*h[l]) for l in range(38)])
for n in [80,144,220]:
    mu,w=np.polynomial.legendre.leggauss(n)
    w*=2*np.pi*R**2
    q=np.polynomial.legendre.legval(mu,coeff)
    def row(z):
        r=np.sqrt(R*R+z*z-2*R*z*mu)
        return np.exp(1j*(r-z))/(4*np.pi*r)
    L=np.array([row(z)-row(.1) for z in [-.8,.9]])
    b=L@(q.conj()*w)
    c=L@(q*w)
    ds=np.triu(np.imag(q.conj()[:,None]*q[None,:])*np.outer(w,w),1)
    K=L.conj()@(ds-ds.T)@L.T/(2j)
    ref=np.outer(b.conj(),b)/4-np.outer(c.conj(),c)/4
    print("n",n,"∫ qL max",max(abs(c)),"∫ conjugate(q)L",b)
    print("K",K,"max square error",np.max(abs(K-ref)),"eig",np.linalg.eigvalsh(K))
    assert np.max(abs(K-ref))<1e-13
    assert max(abs(c))<4e-14
    assert abs(K[0,1]-(-.06355283+.09115916j))<1e-8
    assert abs(K[0,0]-.34506368)<1e-8 and abs(K[1,1]-.03578747)<1e-8
print("Single wall only. Floating point, no error certificate.")
