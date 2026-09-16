#!/usr/bin/env python3
"""Full saved-candidate boundary enclosure and constructive outgoing correction.
Standard-library integer/dyadic arithmetic; Chebyshev-l1 balls and full tails.
No quadrature, field refit, old compatibility root, or hidden PDE solve.
"""
from __future__ import annotations
from pathlib import Path
import argparse, hashlib, importlib.util, json, math
from fractions import Fraction
BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('frozen_dyadic',BASE/'inputs/v014_interval_helpers_original.py')
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE
ceildiv=ar.ceildiv
def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
def cnorm(c):return (c.r.ab()+c.i.ab()).upper()
def ub(x):return I(x).upper()
def trig(x):
 def ser(p):
  term=I(x) if p else I(1);ans=term
  for j in range(1,181):
   term=term*(-x*x)/((2*j+p-1)*(2*j+p));ans=ans+term
  rat=x.ab()**2/((361+p)*(362+p));assert rat.hi<S
  return ans+ar.sym(term.ab()*rat/(1-rat))
 return ser(1),ser(0)
def trim(x):
 while len(x)>1 and x[-1]==0:x.pop()
 return x
class P:
 """Midpoint Chebyshev coefficients and a global l1 error, all scaled by 2^512."""
 __slots__=('a','e')
 def __init__(self,a=None,e=0):self.a=trim(list(a) if a is not None else [0]);self.e=int(e)
 @staticmethod
 def scalar(x):
  x=I(x);c=(x.lo+x.hi)//2
  return P([c],max(c-x.lo,x.hi-c))
 def normint(self):return sum(map(abs,self.a))+self.e
 def norm(self):return I(self.normint(),raw=True)
 def __add__(self,b):
  if not isinstance(b,P):b=P.scalar(b)
  c=[0]*max(len(self.a),len(b.a))
  for j,x in enumerate(self.a):c[j]+=x
  for j,x in enumerate(b.a):c[j]+=x
  return P(c,self.e+b.e)
 __radd__=__add__
 def __neg__(self):return P([-x for x in self.a],self.e)
 def __sub__(self,b):return self+(-b)
 def scale(self,b):
  b=I(b);c=(b.lo+b.hi)//2;r=max(c-b.lo,b.hi-c)
  out=[x*c//S for x in self.a]
  err=ceildiv(sum(map(abs,self.a))*r+abs(c)*self.e+self.e*r,S)+len(out)
  return P(out,err)
 def __mul__(self,b):
  if not isinstance(b,P):return self.scale(b)
  c=[0]*(len(self.a)+len(b.a)-1)
  for j,x in enumerate(self.a):
   if x:
    for k,y in enumerate(b.a):
     if y:
      z=x*y;c[j+k]+=z;c[abs(j-k)]+=z
  out=[x//(2*S) for x in c]
  err=ceildiv(sum(map(abs,self.a))*b.e+sum(map(abs,b.a))*self.e+self.e*b.e,S)+len(out)
  return P(out,err)
 __rmul__=__mul__
 def add_error(self,e):return P(self.a,self.e+ub(e).hi)
 def crop(self,n):return P(self.a[:n],self.e+sum(map(abs,self.a[n:])))
 def dump(self):return {'basis':'Chebyshev_T','binary_scale':512,'midpoint_integers':list(map(str,self.a)),'global_l1_error_integer':str(self.e),'l1_upper':self.norm().dump()}
class CP:
 __slots__=('r','i')
 def __init__(self,r=None,i=None):self.r=r if isinstance(r,P) else P.scalar(0 if r is None else r);self.i=i if isinstance(i,P) else P.scalar(0 if i is None else i)
 @staticmethod
 def scalar(c):return CP(P.scalar(c.r),P.scalar(c.i))
 def __add__(self,b):return CP(self.r+b.r,self.i+b.i)
 def __neg__(self):return CP(-self.r,-self.i)
 def scale(self,c):
  if not isinstance(c,C):c=C(c)
  return CP(self.r.scale(c.r)-self.i.scale(c.i),self.r.scale(c.i)+self.i.scale(c.r))
 def mulreal(self,p):return CP(self.r*p,self.i*p)
 def norm(self):return (self.r.norm()+self.i.norm()).upper()
def legendre(n):
 a=[0]*(n+1);e=0;den=1<<(2*n)
 for k in range(n//2+1):
  j=n-2*k;num=math.comb(2*k,k)*math.comb(2*(n-k),n-k)*(2 if j else 1)
  q=I(Fraction(num,den));mid=(q.lo+q.hi)//2;a[j]=mid;e+=max(mid-q.lo,q.hi-mid)
 return P(a,e)
def regular(n,x):
 df=1
 for j in range(1,n+1):df*=2*j+1
 return x**n/df*ar.jnorm(n,x)
def y3(x):
 sn,cs=trig(x)
 return ((6*x*x-15)*cs+(x**3-15*x)*sn)/(x**4)
def radial(n,r,y0,y1,J):
 out=[y0,y1]
 for j in range(J-1):
  a=out[j+1]*(2*r*(j+1)**2)+out[j]*(j*(j+1)+r*r-n*(n+1))
  if j>=1:a=a+out[j-1]*(2*r)
  if j>=2:a=a+out[j-2]
  out.append(-a/(r*r*(j+1)*(j+2)))
 return out[:J+1]
def plane_poly(r,L):
 mu=P([0,S]);po=P.scalar(1);ans=CP();t=C(1)
 for n in range(L+1):
  if n:t=t*C(0,r)/n
  ans=ans+CP(po.scale(t.r),po.scale(t.i));po=po*mu
 tail=ub(ar.expi(r.ab())*r.ab()**(L+1)/math.factorial(L+1))
 return CP(ans.r.add_error(tail),ans.i.add_error(tail))
def candidate_series(data,const,r,J,L,at_inner=False):
 a,b,al,be=[iv(const[k]) for k in ['a','b','alpha','beta']]
 N,M=data['N'],data['M'];MV=M+24
 u=I(data['unknowns'][N]);v=I('0.1');c=C(u,v)
 z=C(I(data['unknowns'][N+1])/I('1e17'),I(data['unknowns'][N+2])/I('1e17'))
 aa=[C(*pair) for pair in data['outgoing_corrections']]
 legs=[legendre(n) for n in range(max(MV,L+J+1))]
 pa=[ar.pol(n,a) for n in range(MV)]
 pr=pa if at_inner else [ar.pol(n,r) for n in range(MV)]
 jna=[regular(n,a) for n in range(MV)]
 hh=[C(1) if at_inner else (pr[n]/pa[n])*((a/r)**(n+1)) for n in range(MV)]
 out=[CP() for _ in range(J+1)];weights=[]
 for n in range(MV):
  w=(aa[n] if n<M else C())-z*ar.ipow(n)*(2*n+1)*jna[n];weights.append(w)
  if n==0:h1=hh[0]*C(-1/r,1)
  else:h1=hh[n-1]*(a/(2*n-1))*(pa[n-1]/pa[n])-hh[n]*((n+1)/r)
  co=radial(n,r,hh[n],h1,J)
  for j in range(J+1):
   ss=w*co[j];out[j]=out[j]+CP(legs[n].scale(ss.r),legs[n].scale(ss.i))
 y0=radial(0,r,C(),C(-1/(a*a) if at_inner else al),J)
 y3r=radial(3,r,C(),C(-1/(a*a) if at_inner else be),J)
 for j in range(J+1):
  ss=c*y3r[j]
  out[j]=out[j]+CP.scalar(y0[j])+CP(legs[3].scale(ss.r),legs[3].scale(ss.i))
 plane=plane_poly(r,L);mu=P([0,S]);po=P.scalar(1)
 for j in range(J+1):
  out[j]=out[j]+plane.mulreal(po).scale(z*ar.ipow(j)/math.factorial(j));po=po*mu
 return out,weights,{'u':u,'v':v,'c':c,'z':z,'a':a,'b':b,'alpha':al,'beta':be,'jna':jna}
def compose(series,p):
 ans=series[-1]
 for j in range(len(series)-2,-1,-1):ans=ans.mulreal(p)+series[j]
 return ans
def radius_majorant(d,weights,centre,rho):
 a=d['a'];rmin=centre-rho;rmax=centre+rho;assert rmin.lo>0
 yr3=(6*rmax**2+15+rmax**3+15*rmax)*ar.expi(rho)/(rmin**4)
 jr3=rmax**3/105*ar.expi(rmax*rmax/18)
 aux3=jr3*y3(a).ab()+yr3*d['jna'][3].ab()
 aux0=rho*ar.expi(rho)/(a*rmin);hbound=ar.expi(rmax+rho)
 total=aux0+cnorm(d['c'])*aux3+cnorm(d['z'])*ar.expi(rho)
 for n,w in enumerate(weights):total=total+cnorm(w)*hbound*(a/rmin)**(n+1)
 return total.upper()
def layer_bounds(kappa,const):
 a=iv(const['a']);b=iv(const['b']);pi=I(Fraction(355,113))
 ds=[sum((I(k).ab()*n**j for n,k in enumerate(kappa)),I(0)).upper() for j in range(3)]
 d,g,h=ds;lo=a-d;hi=a+d;dn=(hi*hi+g*g).sqrt().upper();area=hi*dn
 er=((pi/4)*g*g+hi*pi*pi*(h+g)/8)/(lo**3)+(d+g*g/(2*lo))/(2*a*lo)
 lam=1/(2*a);tm=lam+er;sing=area/lo
 kn=(tm*area+er*sing).upper();eta=2*kn;assert eta.hi<S
 inv=(2/(1-eta)).upper();sep=b-I('1e-6')-hi
 eva=(area*((1+lam)/sep+1/(sep*sep))).upper()
 grad=(area*((1+lam)/sep+(3+lam)/(sep**2)+3/(sep**3))).upper()
 return {'displacement':d,'spherical_gradient':g,'spherical_hessian':h,'min_radius':lo,'max_radius':hi,'area_over_4pi_upper':area.upper(),'normal_secant_deviation':er.upper(),'integral_kernel_norm_upper':kn,'neumann_contraction_upper':eta.upper(),'boundary_inverse_norm_upper':inv,'outer_eval_norm_upper':eva,'outer_gradient_norm_upper':grad,'far_field_eval_norm_upper':(area*(1+lam)).upper()}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--state',type=Path,default=BASE/'candidates/candidate_M256.json');ap.add_argument('--out',type=Path,required=True);ap.add_argument('--inner-order',type=int,default=14);ap.add_argument('--skip-outer',action='store_true');args=ap.parse_args()
 args.out.mkdir(parents=True,exist_ok=False)
 # Frozen source and candidate identities are checked before any accepted arithmetic.
 manifest=json.loads((BASE/'INPUT.json').read_text(encoding='utf-8'))
 for row in manifest['files']:
  p=BASE/row['path'];data0=p.read_bytes()
  if len(data0)!=row['bytes'] or hashlib.sha256(data0).hexdigest()!=row['sha256']:
   raise ValueError('Frozen input identity mismatch: '+row['path'])
 if args.state.resolve()!=(BASE/'candidates/candidate_M256.json').resolve():
  raise ValueError('This certificate is pinned to the saved M256 candidate; use a new version for a different candidate.')
 data=json.loads(args.state.read_text());const=json.loads((BASE/'inputs/v014_complete_certificate_original.json').read_text())['constants']
 N=data['N'];a=iv(const['a']);b=iv(const['b'])
 kap=sum((legendre(n).scale(I(x)) for n,x in enumerate(data['unknowns'][:N])),P())
 lb=layer_bounds(data['unknowns'][:N],const)
 print('LAYER',lb['neumann_contraction_upper'].approx(),lb['boundary_inverse_norm_upper'].approx(),flush=True)
 sj,weights,d=candidate_series(data,const,a,args.inner_order,160,True)
 res=compose(sj,kap)
 rr=I('0.01');ratio=kap.norm()/rr;major=radius_majorant(d,weights,a,rr);rem=ub(major*ratio**(args.inner_order+1)/(1-ratio));full=ub(res.norm()+rem)
 print('INNER_FULL_TRACE',full.approx(),'polynomial',res.norm().approx(),'remainder',rem.approx(),flush=True)
 report={'campaign_round':3,'candidate_sha256':hashlib.sha256(args.state.read_bytes()).hexdigest(),'arithmetic':'512-bit integer dyadic scalar intervals and Chebyshev-l1 polynomial balls','inner_taylor_order':args.inner_order,'inner_full_trace_upper':full.dump(),'inner_polynomial_real':res.r.dump(),'inner_polynomial_imag':res.i.dump(),'inner_radial_remainder_upper':rem.dump(),'inner_radial_disk_majorant':major.dump(),'inner_radial_disk_radius':rr.dump(),'geometry_and_full_layer_bounds':{k:v.dump() for k,v in lb.items()},'old_root_or_predictor_rerun':False,'quadrature_used':False,'new_physical_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 den=ub(lb['boundary_inverse_norm_upper']*full);wc=ub(lb['outer_eval_norm_upper']*den);wg=ub(lb['outer_gradient_norm_upper']*den)
 report['exact_dirichlet_correction']={'density_sup_upper':den.dump(),'outer_real_tube_field_upper':wc.dump(),'outer_real_tube_gradient_upper':wg.dump(),'far_field_upper':ub(lb['far_field_eval_norm_upper']*den).dump(),'series_definition':'density=2 sum_(j>=0)(-2K)^j r_minus','density_tail_after_J_terms':'<=2 eta^J ||r_minus||/(1-eta)','all_inner_trace_zero_for_corrected_field':True,'finite_density_coefficients_numerically_computed':False}
 if not args.skip_outer:
  so,wo,do=candidate_series(data,const,b,4,220,False)
  u,v,al=do['u'],do['v'],do['alpha'];Lu=ub((1+u.ab()/v)/(-al))
  ps=[(cc.r-cc.i.scale(u/v)).scale(1/al) for cc in so]
  hr=I('1e-11');disk=I('0.01');maj=radius_majorant(do,wo,b,disk)
  major_alg=ub(maj+cnorm(do['z'])*ar.expi(b+disk));xx=hr/disk
  orem=ub(major_alg*xx**5/(1-xx))
  lip=(ps[1]-P.scalar(1)).norm()+sum((ps[j].norm()*j*hr**(j-1) for j in range(2,5)),I(0))
  lip=ub(lip+Lu*major_alg/disk*xx**4*(5-4*xx)/(1-xx)**2)
  assert lip.hi<S;assert (ps[0].norm()+lip*hr).hi<hr.lo
  hp=P()
  for it in range(5):
   vv=ps[-1]
   for j in range(3,-1,-1):vv=vv*hp+ps[j]
   hp=(hp-vv).crop(900);assert hp.norm().hi<hr.lo
  val=compose(so,hp);project=(val.r-val.i.scale(u/v)).scale(1/al)
  rooterr=ub((project.norm()+Lu*orem)/(1-lip))
  dermax=ub(sum((so[j].norm()*j*hr**(j-1) for j in range(1,5)),I(0))+major_alg/disk*xx**4*(5-4*xx)/(1-xx)**2)
  fout=ub(val.norm()+orem+dermax*rooterr)
  true_derlo=I('0.9999997')-Lu*wg;assert true_derlo.lo>I('0.99').hi
  roots=ub(Lu*wc/true_derlo);xt=I('1e-6')/disk
  der_tube=ub(sum((so[j].norm()*j*I('1e-6')**(j-1) for j in range(1,5)),I(0))+major_alg/disk*xt**4*(5-4*xt)/(1-xt)**2)
  fphys=ub(fout+wc+(der_tube+wg)*roots)
  report['outer_candidate_whole_root']={'chebyshev_ball_radius':hr.dump(),'root_fixed_point_lipschitz':lip.dump(),'root_polynomial':hp.dump(),'root_approximation_error':rooterr.dump(),'candidate_full_outer_trace_upper':fout.dump(),'candidate_radial_derivative_bound_on_tube':der_tube.dump(),'radial_remainder_upper':orem.dump()}
  report['corrected_physical_outer']={'actual_scalar_root_derivative_lower':true_derlo.dump(),'distance_from_candidate_root_upper':roots.dump(),'entire_true_outer_trace_upper_at_actual_scalar_root':fphys.dump(),'complete_outer_trace_zero_certified':False,'all_c_fin_zero_certified':False,'matching_complex_domain_error_bound':False}
  # Improve the actual outer-root enclosure using the actual candidate radial phase.
  # Reference gamma has an explicit real-sphere lower bound, not a sampled minimum.
  # Use the *lower* endpoint of this interval in a rigorous lower bound.
  gaux_interval=(-al)*v/(u*u+v*v).sqrt()
  gamma=CP(P.scalar(al),P())+CP(legendre(3).scale((do['c']*do['beta']).r),legendre(3).scale((do['c']*do['beta']).i))
  delta_der=(so[1]+(-gamma)).norm()
  t2=ub(sum((so[j].norm()*j*(j-1)*I('1e-6')**(j-2) for j in range(2,5)),I(0))+major_alg/(disk**2)*xt**3*(20/(1-xt)+10*xt/(1-xt)**2+2*xt**2/(1-xt)**3))
  gtilde=gaux_interval-delta_der-t2*(hp.norm()+rooterr)
  assert gtilde.lo>I('0.01').hi
  eps0=ub(fout+wc);phase_shift=ub(2*eps0/gtilde)
  phase_deriv_err=ub((wg+t2*phase_shift)/gtilde)
  assert phase_deriv_err.hi<I('0.01').lo
  assert (hp.norm()+rooterr+phase_shift).hi<I('1e-6').lo
  phase_residual=ub(eps0+wg*phase_shift+t2*phase_shift**2/2)
  report['actual_phase_aligned_outer_root']={'definition':'Re[U_actual(r0(mu)+s,mu) conjugate(gammatilde(mu))]/|gammatilde(mu)|^2=0; gammatilde=partial_r Utilde(r0(mu),mu)','candidate_radial_derivative_modulus_lower':gtilde.dump(),'candidate_second_radial_derivative_bound':t2.dump(),'root_displacement_from_candidate_upper':phase_shift.dump(),'normalized_derivative_error_upper':phase_deriv_err.dump(),'entire_true_outer_trace_upper':phase_residual.dump(),'all_inner_trace_zero':True,'complete_outer_trace_zero_certified':False,'all_c_fin_zero_certified':False}
  print('OUTER_FULL_CANDIDATE',fout.approx(),'ROOTERR',rooterr.approx(),'CORRECTION',wc.approx(),'PHASE_ALIGNED_PHYSICAL',phase_residual.approx(),flush=True)
 # Check against the previous certified point without rerunning its program.
 old=json.loads((BASE/'inputs/v015_M256_point_certificate_original.json').read_text())
 point_checks={}
 for component,poly in [('real',res.r),('imag',res.i)]:
  centre=sum(poly.a);ee=poly.e+rem.hi;encl=I(centre-ee,centre+ee,raw=True)
  oldval=iv(old['inner_U_'+component])
  assert encl.lo<=oldval.lo and oldval.hi<=encl.hi
  point_checks[component]={'new_full_polynomial_point_enclosure':encl.dump(),'prior_point_interval_contained':True}
 report['prior_certified_point_consistency']=point_checks
 report['neumann_density_tail_bounds_not_numerically_executed']={str(j):ub(den*(lb['neumann_contraction_upper']**j)).dump() for j in [64,128,256,512]}
 report['input_sha256']={str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [args.state,BASE/'inputs/v014_complete_certificate_original.json',BASE/'inputs/v014_interval_helpers_original.py',BASE/'inputs/v015_M256_point_certificate_original.json']}
 # Safe displayed claims are proved by comparing integer interval endpoints.
 claims=[('whole_inner_trace',full,'9.083e-29'),
         ('neumann_contraction',lb['neumann_contraction_upper'],'0.822'),
         ('boundary_inverse',lb['boundary_inverse_norm_upper'],'11.201'),
         ('whole_real_tube_W',wc,'1.503e-28'),
         ('whole_real_tube_gradient_W',wg,'1.911e-28')]
 if not args.skip_outer:
  claims.extend([('whole_candidate_outer_trace',fout,'6.044e-39'),
                 ('whole_true_phase_aligned_outer_trace',phase_residual,'1.503e-28'),
                 ('true_outer_root_displacement',phase_shift,'2.293e-26')])
 for label,value,bound in claims:
  assert value.hi<I(bound).lo, label
 report['strict_display_upper_bounds']={label:bound for label,value,bound in claims}
 report['status']='ACTUAL_FULL_INNER_DIRICHLET_CORRECTION_CONSTRUCTED_WITH_UNIFORM_BOUNDS; OUTER_FULL_ZERO_NOT_CERTIFIED'
 (args.out/'full_dirichlet_correction_certificate.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
 print('FINISHED; author checked, not a double-zero certificate',flush=True)
if __name__=='__main__':main()
