"""Floating calibration only. No interval decisions. Run with Python and NumPy."""
import numpy as np
from numpy.polynomial import legendre as le
x,w=le.leggauss(148)
a=np.sqrt(1-x*x)
k,R=1.,1.5
t=k*R
l=np.arange(47)
H=[-1j*np.exp(1j*t)/t, -np.exp(1j*t)*(1+1j/t)/t]
for j in range(1,len(l)-1):
    H.append((2*j+1)/t*H[j]-H[j-1])
H=np.array(H)
# Downward recursion for regular j, independently from the outgoing ratio.
u=np.zeros(120)
u[-2]=1.
for j in range(len(u)-2,0,-1):
    u[j-1]=(2*j+1)/t*u[j]-u[j+1]
u*=np.sin(t)/t/u[0]
qcoef=-1j*k*(2*l+1)*1j**l/(t*t*H)
fcoef=1j/k*(2*l+1)*u[l]/H
q=le.legval(x,qcoef)
f=le.legval(x,fcoef)
W=(q.conj()*a*le.legval(x,le.legder(qcoef))/R).imag
def mean(z):
    return 2*np.pi*np.dot(w,z)
def wall(z):
    return R**2*mean(z)
J=-wall(a*x*W)
b0=wall(x*abs(q)**2)
print("sphere int aW, -abW, -b|q|^2")
print(*(format(v,'.11f') for v in [wall(a*W),J,-b0]))
print("Y flux: wall, far")
print(*(format(v,'.11f') for v in [J,k*mean(abs(1j*k*a*f)**2)]))
print("X flux: wall, far")
print(*(format(v,'.11f') for v in [-J-k*b0,k*mean(abs(1j*k*(x-1)*f)**2)]))
print("energy residuals")
for v in [J-k**3*mean((1-x*x)*abs(f)**2),-J-k*b0-k**3*mean((x-1)**2*abs(f)**2)]:
    print(format(v,'.3e'))
    assert abs(v)<1e-9
