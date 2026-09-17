"""Finite implementation checks, not independent PDE review or infinite-sum validation."""
import argparse,random
from completion_common import *
from certify_reference import p3_times_legendre

def padd(a,b):
 r=list(a)+[Fraction(0)]*max(0,len(b)-len(a))
 for j,x in enumerate(b):r[j]+=x
 return r

def pscale(a,s):return [x*s for x in a]
def pmul(a,b):
 r=[Fraction(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r

def integral(a):return sum((x*Fraction(2,j+1)for j,x in enumerate(a)if j%2==0),Fraction(0))
def classical(kind,N):
 p=[[Fraction(1)],[Fraction(0),Fraction(2 if kind=='U' else 1)]]
 for n in range(1,N):
  if kind=='P':p.append(padd(pscale([0]+p[n],Fraction(2*n+1,n+1)),pscale(p[n-1],Fraction(-n,n+1))))
  else:p.append(padd(pscale([0]+p[n],2),pscale(p[n-1],-1)))
 return p

def check(yes,name,log):
 if not yes:raise AssertionError(name)
 log.append(name)

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out);log=[]
 U=classical('U',20);T=classical('T',30);Pp=classical('P',30)
 for j in range(15):
  for k in range(25):check(integral(pmul(U[j],T[k]))==sine_cosine_integral(j,k),f'sine_moment_{j}_{k}',log)
 for n in range(1,16):
  # exact normalized weighted U Gram matrix via beta moments divided by pi
  for m in range(16):
   poly=pmul(U[n],U[m]);val=sum((x*Fraction(comb(2*j,j),2*4**j*(j+1)) for power,x in enumerate(poly)if power%2==0 for j in [power//2]),Fraction(0))
   check(val==(Fraction(1,2)if n==m else 0),f'U_gram_{n}_{m}',log)
 for m in range(12):
  q=U[m]
  for n in range(m+1,25):check(integral(pmul(q,Pp[n]))==0,f'inner_y_annihilation_{m}_{n}',log)
  for n in range(m+4,25):check(integral(pmul(pmul(q,Pp[3]),Pp[n]))==0,f'inner_x_annihilation_{m}_{n}',log)
 for n in range(4,25):
  poly=[Fraction(0)]
  for j,c in p3_times_legendre(n).items():poly=padd(poly,pscale(Pp[j],c))
  check(poly==pmul(Pp[3],Pp[n]),f'P3_exact_band_{n}',log)
 rng=random.Random(180916)
 for j in range(200):
  x=Fraction(rng.randint(-1000,1000),rng.randint(1,101));y=Fraction(rng.randint(1,1000),rng.randint(1,101))
  for name,got,exact in [('sum',I(x)+I(y),x+y),('product',I(x)*I(y),x*y),('quotient',I(x)/I(y),x/y)]:check(got.lo()<=exact<=got.hi(),f'interval_{name}_{j}',log)
 for n in range(1,41):
  for j in range(4*n+4):check(abs((2*j+2)*(2*n-2*j-1))>=2*n,f'even_denominator_{n}_{j}',log)
 # The forcing extension sign: old U = T D + E; new E=E+C D, new T=T-C.
 for j in range(50):
  D=Fraction(rng.randint(1,50),rng.randint(1,50));TT=Fraction(rng.randint(-50,50));EE=Fraction(rng.randint(-50,50));CC=Fraction(rng.randint(-50,50));f=Fraction(rng.randint(-50,50))
  check(TT*f+EE*f/D==(TT-CC)*f+(EE+CC*D)*f/D,f'forcing_extension_sign_{j}',log)
 jsonout(a.out/'identity_checks.json',{'finite_exact_checks':len(log),'checks':log,'independent_PDE_audit':False,'general_infinite_identity_follows_from_proof_not_count':True})
 print('FINITE_EXACT_CHECKS',len(log),'PASS')
if __name__=='__main__':main()
