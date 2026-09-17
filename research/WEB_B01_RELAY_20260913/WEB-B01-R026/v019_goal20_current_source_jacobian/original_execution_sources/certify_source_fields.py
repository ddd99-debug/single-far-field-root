#!/usr/bin/env python3
"""Complete inner traces for current original-source responses. Outward arithmetic.
Finite source approximants are untrusted; whole Chebyshev and radial tails included.
"""
from pathlib import Path
import importlib.util,json,hashlib,math,argparse
ROOT=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026')
s=importlib.util.spec_from_file_location('trace_helpers',ROOT/'v016_goal20_full_dirichlet_correction/certify_full_trace.py')
f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
I,C,S,ar,P,CP=f.I,f.C,f.S,f.ar,f.P,f.CP
iv,ub,cm=f.iv,f.ub,f.cnorm

def source_series(approx,const,J,L):
 a=iv(const['a']);M=approx['M'];s0=-1/(a*a)
 pa=[ar.pol(n,a) for n in range(M)]
 legs=[f.legendre(n) for n in range(max(M,L+J+1))]
 bcs=[C(*x) for x in approx['source_b_corrections']]
 pcs=[C(*x) for x in approx['source_p_corrections']]
 ob=[CP() for _ in range(J+1)];op=[CP() for _ in range(J+1)]
 for n in range(M):
  h1=C(-1/a,1) if n==0 else (pa[n-1]/pa[n])*(a/(2*n-1))-C((n+1)/a)
  rr=f.radial(n,a,C(1),h1,J)
  for j in range(J+1):
   vb=bcs[n]*rr[j];vp=pcs[n]*rr[j]
   ob[j]=ob[j]+CP(legs[n].scale(vb.r),legs[n].scale(vb.i))
   op[j]=op[j]+CP(legs[n].scale(vp.r),legs[n].scale(vp.i))
  if n%96==0:print('COEFFICIENT',n,flush=True)
 rb=f.radial(3,a,C(),C(s0),J)
 plane=f.plane_poly(a,L);mu=P([0,S]);powmu=P.scalar(1)
 for j in range(J+1):
  ob[j]=ob[j]+CP(legs[3].scale(rb[j].r),legs[3].scale(rb[j].i))
  op[j]=op[j]+plane.mulreal(powmu).scale(ar.ipow(j)/math.factorial(j));powmu=powmu*mu
 return ob,op,bcs,pcs

def norm_rot(pol,R,D):
 # The finite midpoint is reweighted exactly. Its propagated scalar uncertainty is
 # safely weighted by R**D; entire plane and radial remainders get separate bounds.
 return ub(sum((I(abs(x),raw=True)*R**n for n,x in enumerate(pol.a)),I(0))+I(pol.e,raw=True)*R**D)

def majors(a,rho,R,weights,isplane):
 rlo=a-rho;rhi=a+rho;mo=(R+1/R)/2
 ans=I(0)
 if isplane:ans=ar.expi(rhi*mo)
 else:
  y3a=f.y3(a).ab();jna3=f.regular(3,a)
  y3r=(6*rhi*rhi+15+rhi**3+15*rhi)*ar.expi(rho)/rlo**4
  j3r=rhi**3/105*ar.expi(rhi*rhi/18)
  ans=R**3*(j3r*y3a+y3r*jna3.ab())
 eh=ar.expi(rhi+rho)
 for n,w in enumerate(weights):ans+=cm(w)*eh*(a/rlo)**(n+1)*R**n
 return ub(ans)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--J',type=int,default=20);aa=ap.parse_args()
 aa.out.mkdir(parents=True,exist_ok=False)
 base=ROOT/'v018_goal20_flux_bordered_step/inputs'
 cand=json.loads((base/'candidate_M256_original.json').read_text());approx=json.loads(aa.approx.read_text())
 assert hashlib.sha256((base/'candidate_M256_original.json').read_bytes()).hexdigest()==approx['candidate_sha256']
 const=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants']
 old3=json.loads((base/'round03_certificate_original.json').read_text());old4=json.loads((base/'round04_certificate_original.json').read_text())
 a,b=[iv(const[n]) for n in ('a','b')];J=aa.J;L=220
 ob,op,bcs,pcs=source_series(approx,const,J,L)
 kap=sum((f.legendre(n).scale(I(x)) for n,x in enumerate(cand['unknowns'][:64])),P())
 db=f.compose(ob,kap);dp=f.compose(op,kap)
 D=J*63+max(approx['M']-1,L+J);rho=I('.01');Rot=I('1.02')
 report={'arithmetic':'512-bit outward dyadic, entire Chebyshev-l1 bounds','input_candidate_sha256':approx['candidate_sha256'],'source_approximant_sha256':hashlib.sha256(aa.approx.read_bytes()).hexdigest(),'M':approx['M'],'radial_order':J,'finite_polynomial_degree_bound':D,'full_incoming_sources_retained':True,'new_inner_geometry':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 rot=I('1.02'); H=I('9.95'); disk=I('.01')
 invrot=iv(old4['geometry']['complex_boundary_inverse'])
 Eobs=iv(old4['small_sphere_evaluation']['complex_sphere_evaluation_norm'])
 rstar=iv(old4['small_sphere_evaluation']['observation_radius'])
 tprop=H*rstar/((b-disk)*rot); assert tprop.hi<I(1).lo
 # Reconstruct the full operator norm product, never infer it by dividing two field upper bounds.
 scale_rot=ub(2*Eobs*invrot/(1-1/rot)*ar.expi(b+2*disk)*rstar/(b-disk)*(1+tprop)/(1-tprop)**2)
 scale0=iv(old3['geometry_and_full_layer_bounds']['boundary_inverse_norm_upper'])*iv(old3['geometry_and_full_layer_bounds']['outer_eval_norm_upper'])
 scale1=iv(old3['geometry_and_full_layer_bounds']['boundary_inverse_norm_upper'])*iv(old3['geometry_and_full_layer_bounds']['outer_gradient_norm_upper'])
 for name,poly,weights,pl in [('b_inc',db,bcs,False),('plane',dp,pcs,True)]:
  major=majors(a,rho,I(1),weights,pl);rr=kap.norm()/rho
  tail=ub(major*rr**(J+1)/(1-rr));bound=ub(poly.norm()+tail)
  rkap=ub(sum((I(x).ab()*Rot**n for n,x in enumerate(cand['unknowns'][:64])),I(0)))
  Mrot=majors(a,rho,Rot,weights,pl);rat=rkap/rho;rtail=ub(Mrot*rat**(J+1)/(1-rat))
  rb=ub(norm_rot(poly.r,Rot,D)+norm_rot(poly.i,Rot,D)+rtail)
  # Analytic plane tail included in polynomial error: reweighting it alone is not valid.
  # Add a direct full tail on E_Rot, regardless of that conservative finite-polynomial uncertainty.
  pt=I(0)
  if pl:
   mo=(Rot+1/Rot)/2
   pt=ub(ar.expi(a*mo)*(a*mo)**(L+1)/math.factorial(L+1)*ar.expi(mo*rkap))
   rb=ub(rb+pt)
  out={'inner_polynomial_real':poly.r.dump(),'inner_polynomial_imag':poly.i.dump(),'inner_real_full_trace_upper':bound.dump(),'inner_radial_majorant':major.dump(),'inner_real_radial_tail':tail.dump(),'inner_rotated_full_trace_upper':rb.dump(),'inner_rotated_radial_majorant':Mrot.dump(),'inner_rotated_radial_tail':rtail.dump(),'plane_rotated_entire_tail':pt.dump(),'outer_actual_response_error_C0':ub(scale0*bound).dump(),'outer_actual_response_error_C1':ub(scale1*bound).dump(),'outer_actual_response_error_A_9_95_disk_0_01':ub(scale_rot*rb).dump(),'exact_source_field':'approximate field - V_Gamma B_Gamma^{-1} full_inner_defect','corrected_inner_trace':'EXACT_ZERO_BY_CONVERGENT_FULL_LAYER_SERIES'}
  report[name]=out;print('FULL_SOURCE',name,'INNER',bound.approx(),'ROT',rb.approx(),'OUT_H',(scale_rot*rb).approx(),flush=True)
 (aa.out/'source_fields_certificate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 print('DONE all sources corrected on actual complete inner boundary, outer zeros not asserted',flush=True)
if __name__=='__main__':main()
