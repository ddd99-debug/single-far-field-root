"""Floating checks only. k=1. Unit sphere L2 normalization."""
import math as m
import numpy as np
n=48
def check(x,root=False):
    y=[-m.cos(x)/x]
    y.append((y[0]-m.sin(x))/x)
    for l in range(1,n): y.append((2*l+1)*y[-1]/x-y[-2])
    j=np.zeros(96)
    j[-2]=1
    for l in range(len(j)-2,0,-1): j[l-1]=(2*l+1)*j[l]/x-j[l+1]
    j*=m.sin(x)/x/j[0] if abs(m.sin(x))>0.01 else (m.sin(x)/x-m.cos(x))/x/j[1]
    l=np.arange(n)
    dp=l/x*j[:n]-j[1:n+1]
    j,y=j[:n],np.array(y[:n])
    v=(l[:-1]+1)/np.sqrt((2*l[:-1]+1)*(2*l[:-1]+3))
    B=np.diag(v,1)+np.diag(v,-1)
    H=np.diag(-2*x*x*dp*y)+2*x*x*B*j*j
    L=np.diag(2*x*x*dp*j)+2*x*x*B*j*y
    amp=(1j**l)*np.sqrt(4*m.pi*(2*l+1))
    q=-1j*amp/(x*x*(j+1j*y))
    p=amp*j
    S=1j*x*x*j*(j+1j*y)
    a=np.linalg.svd(H,compute_uv=False)[-1]
    defect=np.max(abs((H+1j*L)@q))
    print(f'x={x:.16g}  s_min(H_{n})={a:.16g}   max residual={defect:.5g}')
    assert defect<1e-13
    if root:
        r,s=np.zeros(n),np.zeros(n)
        r[1]=-x/(m.sqrt(3)*(1+x*x))
        s[0],s[1]=1,-x*x/(m.sqrt(3)*(1+x*x))
        row=S*(np.eye(n)[0]-p[0]*p.conj()/(4*m.pi))
        print('fake four residuals',*(float(max(abs(a))) for a in (H@r-2*r,L@r,H@s,L@s-2*r)))
        print('e0 S s, e0 R s:',S[0],row@s)
        print('real augmented s_min',np.linalg.svd(np.vstack([H,row.real,row.imag]),compute_uv=False)[-1])
        print('even far witness Im(f0 conj f2) in orthonormal basis:',float(((1j*amp[0]*j[0]/(j[0]+1j*y[0]))*np.conj(-1j*amp[2]*j[2]/(j[2]+1j*y[2]))).imag))
for a in (m.pi,4.493409457909064,2*m.pi):check(a,4<a<5)
