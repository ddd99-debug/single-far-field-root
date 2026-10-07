from root_certificate_library import *

def poly_tail(N,t,fun,degree):
 vals=[fun(N+1+j) for j in range(degree+1)];s=Fraction(0)
 for k in range(degree+1):
  s+=vals[0]*t**k/(1-t)**(k+1)
  vals=[vals[j+1]-vals[j] for j in range(len(vals)-1)]
 return t**(N+1)*s

def w1(l):return Fraction(l*(l+1),2)
def w2(l):return Fraction((l-1)*l*(l+1)*(l+2),8)

def derivative_budgets(N=80):
 a=Fraction(3);b=Fraction(87,20);g0=Fraction('2.710564338967');eps=Fraction(1,100000)
 Rmin=6+g0-eps;s=Rmin-a;rho=a/b;gam=1-b*b/(2*(2*N+5))
 assert gam>0
 out=I(3*rho**(N+1)/gam)
 inp=I(3**6*a/s)*I(exact_tail_sums(N,(a/s)**2,1)).sqrt()
 E=out+inp;assert (16*E).hi<Q
 l=N+1;df=mathprod(range(1,2*l+2,2));v0=Fraction((2*l+1)*3**(2*l),df*df)
 ratio=Fraction(9,(2*l+1)*(2*l+3));ftail=I(2*v0/(1-ratio)).sqrt()
 db=16/(1-16*E)*(2*out+ftail)
 result={}
 for name,w,p in [('mu',w1,7),('mumu',w2,11)]:
  kap2=Fraction(0)
  for l in range(1,N+1):
   gamma=1-Fraction(9,2*(2*l+3));kap2+=Fraction((2*l+1)**3,9)*w(l)**2/gamma**2
  kap=I(kap2).sqrt()
  low=kap*db
  high=I(poly_tail(N,rho*rho,lambda l:(2*l+1)**3*w(l)**2,p)).sqrt()*10/(3*I(gam))
  total=low+high
  print('DERIVATIVE_BUDGET',name,'low',low,'high',high,'total',total,flush=True)
  result[name]={'kappa':rawI(kap),'low':rawI(low),'high':rawI(high),'total':rawI(total)}
 return result

if __name__=='__main__':
 data=derivative_budgets()
 (ROOT/'derivative_budget_exact.json').write_text(json.dumps(data,indent=2))

