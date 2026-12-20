"""Nonradial even-sector oblique tests. Floating point only."""
from upper_box import *
class Nonradial:
 def __init__(self,p=5,mmax=3,R=1.8,nang=40):
  self.p=p;self.mmax=mmax;self.R=R
  self.blocks=B=[op.Block(p,m,R) for m in range(mmax+1)]
  self.l=np.concatenate([b.l for b in B])
  self.n=sum(len(b.nodes) for b in B)
  self.ok=np.concatenate([b.ok for b in B])
  self.z=[len(b.nodes) for b in B]
  self.ind=[b.layout[0]+sum(self.z[:m]) for m,b in enumerate(B)]
  self.best=[b.edge[-1]+sum(self.z[:m]) for m,b in enumerate(B)]
  self.s=np.arange(nang)*2*np.pi/nang
  phase=np.outer(np.arange(mmax+1),self.s)
  self.cos=np.cos(phase)*np.sqrt(2.);self.cos[0]/=np.sqrt(2.)
  self.sin=-np.sin(phase)*np.sqrt(2.)*np.arange(mmax+1)[:,None]
 def profile(self,q,g,coef):
  r=q[:,None];t=1-r*r
  f,fr=g(r)
  f=f*np.ones_like(self.s);fr=fr*np.ones_like(self.s)
  fp=np.zeros_like(f)
  for n,x in enumerate(coef,1):
   z=x*t*t*r**n
   f+=z*np.cos(n*self.s)
   fr+=x*(-4*t*r**(n+1)+n*t*t*r**(n-1))*np.cos(n*self.s)
   fp-=n*z*np.sin(n*self.s)
  return f,fr,fp
 def pencil(self,g,coef):
  K=la.block_diag(*(b.K for b in self.blocks))
  M=la.block_diag(*(b.B for b in self.blocks))
  F=la.block_diag(*(b.proj for b in self.blocks))
  a,b,w,B,Dr,Dt=self.blocks[0].base
  q,h,N,D,j=self.blocks[0].edge
  C,S=self.cos,self.sin
  f,fr,ft=self.profile(q,g,coef)
  J=1.+f
  if np.min(J)<.1: raise ValueError('height')
  Z=(fr*fr+ft*ft/(q*q)[:,None])/J
  nt=len(q)
  def mean(A,B):
   return lambda p:(p@(A*B))/len(A)
  for i in range(self.mmax+1):
   for j in range(self.mmax+1):
    cc=mean(C[i],C[j]);ss=mean(S[i],S[j])
    sc=mean(S[i],C[j]);cs=mean(C[i],S[j])
    def W(alpha):return w*np.repeat(alpha,nt)
    def dd(D1,c,D2):return D1.T@(c[:,None]*D2)
    L=dd(Dr,W(cc(J)),Dr)+dd(B,W(ss(J))/(a*a),B)
    L+=dd(Dt,W(cc(1/J))+W(cc(Z))*(1-b)**2,Dt)
    L+=dd(Dr,W(cc(fr))*(1-b),Dt)+dd(Dt,W(cc(fr))*(1-b),Dr)
    L+=dd(B,W(sc(ft))*(1-b)/(a*a),Dt)+dd(Dt,W(cs(ft))*(1-b)/(a*a),B)
    ix=np.ix_(self.ind[i],self.ind[j])
    K[ix]+=L;M[ix]+=dd(B,W(cc(J)),B)
    jx=np.ix_(self.best[i],self.best[j])
    K[jx]+=dd(D,q*h*cc(fr),N)+dd(N,h*sc(ft)/q,N)
  ix=np.ix_(self.ok,self.ok)
  return K[ix],M[ix],F[:,self.ok]
 def mat(self,k,pencil):
  K,M,F=pencil
  return K-k*k*M-F.T@((self.R**2*op.sph_logder(k,self.R,self.l))[:,None]*F)
def compare():
 g=profile(1.2,2,0.,0.)
 b=Nonradial(5,3)
 op.graph=g
 A=b.pencil(g,[])
 B=list(zip(*(a.pencil(0.) for a in b.blocks)))
 return [float(abs(a-la.block_diag(*d)).max()) for a,d in zip(A,B)]
def valid(b,g,c):
 q=np.linspace(.0,1.,240)
 f,fr,ft=b.profile(q,g,c)
 return bool(f.min()>-.75 and f.max()<4.5 and f[0,0]>.01 and np.max(abs(fr))<32 and np.max((np.diff(np.sign(f),axis=0)!=0).sum(axis=0))==2)
if __name__=='__main__':
 print(compare(),flush=True)
 rng=np.random.default_rng(288315)
 b=Nonradial()
 with (root/'upper-nonradial.jsonl').open('w',encoding='utf8') as fp:
  for j in range(72):
   h=rng.uniform(.55,3.2);power=int(rng.integers(1,5))
   c=rng.uniform(-6,8);d=rng.uniform(-7,7)
   coef=rng.uniform(-1,1,3)*np.array([2.,4.,6.])
   g=profile(h,power,c,d)
   if not valid(b,g,coef):continue
   data=dict(h=h,power=power,c=c,d=d,coef=coef.tolist())
   pen=b.pencil(g,coef)
   v=approx(b,pen,L=14);v=v[(v.real>.1)&(v.real<7.2)]
   z=v[np.argmax(v.imag)]
   data['best']=[float(z.real),float(z.imag)]
   if z.imag>-.1:
    print(data,flush=True)
    data['steps']=newton(b,pen,z)
   print(json.dumps(data),file=fp,flush=True)
