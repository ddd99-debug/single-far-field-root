import numpy as np
from scipy.special import spherical_jn as j,spherical_yn as y,eval_legendre as p
from scipy.optimize import root
def scan(a):
 n=np.arange(int(1.6*a+30))
 z=j(n,a);g=z/(z+1j*y(n,a))*(2*n+1)*1j**n
 def U(Y):
  r,t=Y;t=t/a
  return np.exp(1j*r*np.cos(t)).squeeze()-(g*(j(n,r)+1j*y(n,r))*p(n,np.cos(t))).sum(-1)
 def f(Y):
  u=U(Y);return [u.real,u.imag]
 R=np.linspace(a+.03,3*a+1,int(6*a)+5)
 T=np.linspace(.01,np.pi*a-.01,int(8*a)+8)
 s,t=np.meshgrid(R,T);u=U([s[...,None],t[...,None]])
 m=u[1:,:]/u[:-1,:]
 s=(np.angle(m[:,1:])+np.angle(u[1:,:-1]/u[1:,1:])-np.angle(m[:,:-1])-np.angle(u[:-1,:-1]/u[:-1,1:]))/(2*np.pi)
 out=[]
 for i,l in zip(*np.where(abs(s)>.5)):
  sol=root(f,[(R[l]+R[l+1])/2,(T[i]+T[i+1])/2]);r,t=sol.x
  out.append([r*np.sin(t/a)-a,r*np.cos(t/a),r, t/a])
 print(a,len(out),max(out) if out else '-',flush=True)
if __name__=="__main__":
 for a in [2,4,6,8,10,12,15,20,25,30]:scan(a)
