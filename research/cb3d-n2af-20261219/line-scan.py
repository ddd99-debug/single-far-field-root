# Floating exploratory scan. No certificate. Only negative samples below -0.001 printed.
import numpy as np,math as m
def axial(x,z,N):
 l=np.arange(N)
 y=[-m.cos(x)/x]
 y.append((y[0]-m.sin(x))/x)
 for j in range(1,N):y.append((2*j+1)*y[-1]/x-y[-2])
 u=np.zeros(N+45);u[-2]=1
 for j in range(N+43,0,-1):u[j-1]=(2*j+1)*u[j]/x-u[j+1]
 u*=m.sin(x)/x/u[0] if abs(m.sin(x))>.02 else (m.sin(x)/x-m.cos(x))/x/u[1]
 coef=(1j**l)*(2*l+1)*u[:N]/(u[:N]+1j*np.array(y[:N]))
 h0=-1j*np.exp(1j*z)/z;h1=(1/z-1j)*h0
 w=np.exp(1j*z)-coef[0]*h0
 g=1j*np.exp(1j*z)+coef[0]*h1
 for j in range(1,N):
  h0,h1=h1,(2*j+1)*h1/z-h0
  w-=coef[j]*h0;g-=coef[j]*(j/z*h0-h1)
 return w,(g/w).imag
for x in np.arange(.1,22,.1):
 z=x+np.geomspace(.002,14,170)
 w,t=axial(x,z,int(2*x+25))
 if min(t)<-0.001:print(x,z[np.argmin(t)], min(t),w[np.argmin(t)])
print("scan finished")
