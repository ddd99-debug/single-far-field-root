from fractions import Fraction as F
from pathlib import Path
import json, math, time
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
S=10**60
def ceildiv(a,b):return -((-a)//b)
class I:
 def __init__(self,a,b=None,raw=False):
  if raw:self.lo,self.hi=a,b
  else:
   a=F(a);b=a if b is None else F(b)
   self.lo=(a.numerator*S)//a.denominator;self.hi=ceildiv(b.numerator*S,b.denominator)
 @staticmethod
 def co(x):return x if isinstance(x,I) else I(x)
 def __add__(x,y):
  y=I.co(y);return I(x.lo+y.lo,x.hi+y.hi,True)
 __radd__=__add__
 def __neg__(x):return I(-x.hi,-x.lo,True)
 def __sub__(x,y):return x+-I.co(y)
 def __rsub__(x,y):return I.co(y)+-x
 def __mul__(x,y):
  y=I.co(y);q=[x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi]
  return I(min(q)//S,ceildiv(max(q),S),True)
 __rmul__=__mul__
 def __truediv__(x,y):
  y=I.co(y);assert y.lo*y.hi>0
  q=[F(a*S,b) for a in (x.lo,x.hi) for b in (y.lo,y.hi)]
  lo=min(q);hi=max(q)
  return I(lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator),True)
 def pair(x):return [str(F(x.lo,S)),str(F(x.hi,S))]

def ci(re=0,im=0):return (I.co(re),I.co(im))
def ca(a,b):return (a[0]+b[0],a[1]+b[1])
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cs(a,b):return (a[0]*b,a[1]*b)
def trigpoint(x):
 u=s=I.co(x);v=c=I(1);xx=-I.co(x)*I.co(x)
 for m in range(1,91):
  u=u*xx/(2*m*(2*m+1));v=v*xx/((2*m-1)*2*m);s+=u;c+=v
 e=F(28)**181/math.factorial(181)
 return s+I(-e,e),c+I(-e,e)
def trigbox(x):
 mid=F(x.lo+x.hi,2*S);wid=F(x.hi-x.lo,2*S);s,c=trigpoint(I(mid));e=I(-wid,wid)
 return s+e,c+e
def sincbox(x):
 mid=F(x.lo+x.hi,2*S);wid=F(x.hi-x.lo,2*S);xx=-I(mid)*I(mid);u=v=I(1)
 for m in range(1,91):u=u*xx/(2*m*(2*m+1));v+=u
 e=F(20)**182/math.factorial(183)+wid/2
 return v+I(-e,e)
def jy(x,n):
 s,c=trigpoint(I(x));j=[s/x,s/(x*x)-c/x];y=[-c/x,-c/(x*x)-s/x]
 for l in range(1,n):j.append(F(2*l+1,x)*j[-1]-j[-2]);y.append(F(2*l+1,x)*y[-1]-y[-2])
 return j,y
N=28;a=4
ja,ya=jy(a,N)
rad=[]
for l in range(N+1):
 den=ja[l]*ja[l]+ya[l]*ya[l]
 t=ci(ja[l]*ja[l]/den,-ja[l]*ya[l]/den)
 A=cs(cm(ci(0,1),t),2*l+1);rr=[]
 for j in range(l+1):
  v=ci()
  for s in range(j,l+1):
   rat=F(math.factorial(l+s),math.factorial(s)*math.factorial(l-s)*2**s*a**(s+1-j))
   q=[ci(rat),ci(0,rat),ci(-rat),ci(0,-rat)][s%4]
   v=ca(v,q)
  rr.append(cs(cm(A,v),-1))
 rad.append(rr)
L=N+1;df=math.prod(range(1,2*L,2));q=F(a*(L+2),(L+1)*(2*L+1))
tail=F(81,4)*(L+1)*F(a)**L/df/(1-q)
assert tail<F(1,10**15)
def evaluate(rlo,rhi,mlo,mhi):
 r=I(rlo,rhi);mu=I(mlo,mhi);w=I(1)/r;P=[I(1),mu]
 for l in range(1,N):P.append(((2*l+1)*mu*P[-1]-l*P[-2])/(l+1))
 out=ci()
 for l,rr in enumerate(rad):
  v=ci()
  for b in reversed(rr):v=ca(cs(v,w),b)
  out=ca(out,cs(cs(v,w),P[l]))
 b=mu-1;phi=b*(r+a)/2;arg=b*(r-a)/2;s,c=trigbox(phi)
 plane=cs(ci(-s,c),b*sincbox(arg));out=ca(out,plane)
 e=I(-tail,tail);return out[0]+e,out[1]+e
def margin(x):return x.lo if x.lo>0 else -x.hi if x.hi<0 else 0
def run():
 t0=time.time();stack=[(F(4),F(24),F(-1),F(1),'')];leaves=[];count=0;low=S;maxdepth=0
 target=S//10000
 while stack:
  rlo,rhi,mlo,mhi,path=stack.pop();re,im=evaluate(rlo,rhi,mlo,mhi);mg=max(margin(re),margin(im));count+=1
  if mg>target:
   leaves.append(path);low=min(low,mg);maxdepth=max(maxdepth,len(path))
  else:
   assert len(path)<32,('depth_limit',str(rlo),str(rhi),str(mlo),str(mhi),re.pair(),im.pair())
   if rhi-rlo>10*(mhi-mlo):
    m=(rlo+rhi)/2;stack.extend([(rlo,m,mlo,mhi,path+'0'),(m,rhi,mlo,mhi,path+'1')])
   else:
    m=(mlo+mhi)/2;stack.extend([(rlo,rhi,mlo,m,path+'0'),(rlo,rhi,m,mhi,path+'1')])
  if count%2000==0:print(json.dumps({'tested':count,'accepted':len(leaves),'pending':len(stack),'seconds':time.time()-t0}),flush=True)
  assert count<300000,'work_bound_not_a_certificate'
 # Far exterior: monotonicity of |r h_l(r)| gives |us|<=3 M/r.
 M=I(0)
 for l,v in enumerate(ja):M+=I(0,max(abs(v.lo),abs(v.hi)),True)*(2*l+1)
 far_tail=F(a)**L/df/(1-F(a,2*L+1));M+=I(0,far_tail)
 assert M.hi<F(111,20)*S
 result={'status':'exhaustive integer-interval certificate','a':4,'domain_r':[4,24],'domain_mu':[-1,1],'N':N,'grid_denominator_exponent':60,'tested_boxes':count,'accepted_boxes':len(leaves),'maximum_depth':maxdepth,'minimum_certified_component':str(F(low,S)),'uniform_normalized_tail':str(tail),'sum_absolute_plane_coeff_upper':str(F(M.hi,S)),'far_exterior':'r>=24; |us|<=4*M/r<37/40','quotient':'Q=e^(-ir)V_4(r,mu)/(r-4), continuously extended to r=4','seconds':time.time()-t0}
 (p/'ann4_paths.txt').write_bytes(('\n'.join(leaves)+'\n').encode());(p/'ann4.json').write_bytes(json.dumps(result,indent=2).encode());print(json.dumps(result,indent=2),flush=True)
if __name__=='__main__':run()
