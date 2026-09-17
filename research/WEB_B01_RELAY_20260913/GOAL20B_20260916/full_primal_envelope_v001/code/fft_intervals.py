"""Small directed192-bit complex interval FFT. Pure integer endpoints; no floating FFT.
An interval is [re_lo,re_hi,im_lo,im_hi]*2^-192.
"""
BITS=192
S=1<<BITS

def ceildiv(a,b):return -((-a)//b)
def add(a,b):return [a[i]+b[i] for i in range(4)]
def sub(a,b):return [a[0]-b[1],a[1]-b[0],a[2]-b[3],a[3]-b[2]]
def conj(a):return [a[0],a[1],-a[3],-a[2]]
def prodr(l,h,p,q):
 t=(l*p,l*q,h*p,h*q);return min(t),max(t)
def mul(a,b):
 acl,ach=prodr(a[0],a[1],b[0],b[1]);bdl,bdh=prodr(a[2],a[3],b[2],b[3]);adl,adh=prodr(a[0],a[1],b[2],b[3]);bcl,bch=prodr(a[2],a[3],b[0],b[1])
 return [(acl-bdh)//S,ceildiv(ach-bdl,S),(adl+bcl)//S,ceildiv(adh+bch,S)]
def divint(a,n):
 assert n>0
 return [a[0]//n,ceildiv(a[1],n),a[2]//n,ceildiv(a[3],n)]
def fft(x,root):
 n=len(x)
 if n&(n-1):raise ValueError('FFT length must be a power of two')
 out=[a[:] for a in x];j=0
 for i in range(1,n):
  b=n>>1
  while j&b:j^=b;b>>=1
  j^=b
  if i<j:out[i],out[j]=out[j],out[i]
 roots=[[S,S,0,0]]
 for j in range(1,n//2):roots.append(mul(roots[-1],root))
 L=2
 while L<=n:
  step=n//L
  for start in range(0,n,L):
   for j in range(L//2):
    u=out[start+j];v=out[start+j+L//2] if j==0 else mul(out[start+j+L//2],roots[j*step])
    out[start+j]=add(u,v);out[start+j+L//2]=sub(u,v)
  L*=2
 return [divint(a,n) for a in out]
