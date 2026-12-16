"""Exploratory evaluation of a nonphysical interior effective density; a,b in wavelength-scaled coordinates. NOT a candidate pair."""
import numpy as np
def sph(r,n):
    y=np.empty(n); y[0]=-np.cos(r)/r; y[1]=y[0]/r-np.sin(r)/r
    for i in range(1,n-1):y[i+1]=(2*i+1)*y[i]/r-y[i-1]
    j=np.zeros(n+21);j[-1]=1
    for i in range(n+19,0,-1):j[i-1]=(2*i+1)*j[i]/r-j[i+1]
    j0=np.sin(r)/r; j1=(j0-np.cos(r))/r
    j*=j1/j[1] if abs(j1)>abs(j0) else j0/j[0]
    return j[:n],y
def values(a,b,n=50):
    m=np.arange(n); ja,ya=sph(a,n); jb,yb=sph(b,n)
    h=jb+1j*yb;X=ja*yb-jb*ya
    V=(1j**(m+1))*X/h
    load=-(1j**(m+1))*jb/ja/h
    e=-np.sum((2*m+1)*(V.conjugate()*load).real)
    p=-a*np.sum(m[1:]*(V[:-1].conjugate()*load[1:]+V[1:].conjugate()*load[:-1]).imag)
    return e,p
def root(b,lo=np.pi,hi=4.493409457909064):
    for _ in range(55):
        mid=(lo+hi)/2
        e,p=values(mid,b)
        if e>0:lo=mid
        else: hi=mid
    return mid,e,p
if __name__=='__main__':
    for b in np.arange(4.6,20.01,.2):
        a,e,p=root(b)
        print('%5.2f %.12f %.3g % .9f'%(b,a,e,p))
