from two_ball import *
from math import factorial

def jseries(x,N):
    vals=[];df=1.
    for n in range(N+1):
        if n:df*=2*n+1
        lead=x**n/df;t=1.;s=1.
        for z in range(1,120):
            t*=-x*x/(2*z*(2*n+2*z+1));s+=t
            if abs(t)<2e-17*max(1,abs(s)):break
        vals.append(lead*s)
    return np.array(vals)

def translation(a,R,N):
    fac=[factorial(t) for t in range(4*N+2)]
    h=hankel(R,2*N)[0];ha=hankel(a,N)[0];j=jseries(a,N)
    T=np.empty((N+1,N+1),complex)
    for n in range(N+1):
      for l in range(N+1):
        v=0j
        for p in range(abs(n-l),n+l+1,2):
          s=(n+l+p)//2
          w=(fac[s]**2*fac[2*s-2*l]*fac[2*s-2*n]*fac[2*s-2*p])/(fac[s-l]**2*fac[s-n]**2*fac[s-p]**2*fac[2*s+1])
          v+=(2*p+1)*(1j**p)*w*h[p]
        # source above target: parity (-1)^(l+n)
        T[n,l]=math.sqrt((2*n+1)*(2*l+1))*(1j**(n-l))*(-1)**(n+l)*j[n]/ha[l]*v
    return T

def finite(a,gap,N):
 R=2*a+gap;T=translation(a,R,N);par=(-1.)**np.arange(N+1);Tb=par[:,None]*T*par[None,:]
 A=np.block([[np.eye(N+1),T],[Tb,np.eye(N+1)]])
 j=jseries(a,N);ha=hankel(a,N)[0];v=np.sqrt(2*np.arange(N+1)+1)*(1j**np.arange(N+1))*j
 f=-np.r_[v,np.exp(1j*R)*v]
 beta=np.linalg.solve(A,f)
 return A,beta,1j/(a*a*j*ha)

def geom_weight_tail(N,t,power):
    # Sum l>N (2l+1)^power t^l, accurately and with generous termination.
    l=N+1;s=0.
    while True:
      z=(2*l+1)**power*t**l;s+=z
      if z<1e-18*max(s,1e-300):return s
      l+=1

def hs_bound(a,s,M=180):
 ha=hankel(a,M)[0];hr=hankel(s,M)[0]
 z=np.sum((2*np.arange(M+1)+1)*abs(hr/ha)**2)
 return math.sqrt(float(z)+math.exp(2*s)*(a/s)**2*geom_weight_tail(M,(a/s)**2,1))

if __name__=='__main__':
 a=3.;gap=2.710564338967;mu=.7894904058377;R=6+gap;b=R/2;s=R-a
 for N in [12,22,32,48,64]:
   A,beta,D=finite(a,gap,N)
   P=leg(np.array(mu),N)[0]
   q=np.dot(np.sqrt(2*np.arange(N+1)+1)*P*D,beta[:N+1])
   ob=TwoBall(a,a,gap,N,M=4*N+21)
   bdiff=np.max(abs(beta.reshape(2,N+1)*np.sqrt(2*np.arange(N+1)+1)-ob.b))
   B=hs_bound(a,R-b,M=100)
   gam=1-b*b/(2*(2*(N+1)+3))
   out=(a/b)**(N+1)/gam*B
   inp=math.exp(s)*(a/s)*math.sqrt(geom_weight_tail(N,(a/s)**2,1))
   E=out+inp;iv=np.linalg.inv(A)
   inv2=float(np.linalg.norm(iv,2));invF=float(np.linalg.norm(iv,'fro'));M=max(1.,invF)
   resf=math.sqrt(2*sum((2*l+1)*(a**l/math.prod(range(1,2*l+2,2)))**2 for l in range(N+1,N+18)))
   errbeta=M/(1-M*E)*(out*float(np.linalg.norm(beta))+resf)
   nbeta=float(np.linalg.norm(beta))+errbeta
   errlow=float(np.linalg.norm(np.sqrt(2*np.arange(N+1)+1)*D))*errbeta
   errhigh=math.sqrt(geom_weight_tail(N,(a/b)**2,3))/(a*gam)*(1+B*nbeta)
   print('BUDGET',{'N':N,'q_low':str(q),'b_diff_quadrature':float(bdiff),'A_inv_norm2':inv2,'A_inv_Frobenius':invF,'aux_HS_upper_budget':B,'out_tail':out,'in_tail':inp,'M_E':M*E,'beta_error_budget':errbeta,'q_low_error_budget':errlow,'q_high_error_budget':errhigh,'q_total_error_budget':errlow+errhigh},flush=True)
