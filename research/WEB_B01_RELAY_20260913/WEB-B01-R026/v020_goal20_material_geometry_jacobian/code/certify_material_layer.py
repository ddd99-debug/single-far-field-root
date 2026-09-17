#!/usr/bin/env python3
"""Complete material-layer family and Cauchy shape-derivative correction bounds.
The boundary datum r is fixed in material coordinates. All complex distance,
normal, area, and weak singular kernel terms remain in the uniform bounds.
"""
from pathlib import Path
import argparse,json,importlib.util
from fractions import Fraction
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--trace',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
D=args.input;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step/inputs';sp=importlib.util.spec_from_file_location('ar',base/'interval_helpers_original.py');ar=importlib.util.module_from_spec(sp);sp.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper();cm=lambda x:ub(x.r.ab()+x.i.ab())
can=json.loads((base/'candidate_M256_original.json').read_text());co=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants'];apx=json.loads(args.approx.read_text());tr=json.loads(args.trace.read_text());mo=json.loads((D/'run1/moments/direct_layer_moment_certificate.json').read_text());fsc=json.loads((D/'run1/source_fields/source_fields_certificate.json').read_text());fac=json.loads((D/'run1/source_a/source_a_certificate.json').read_text())
a,b=[iv(co[k]) for k in ('a','b')];la=1/(2*a);pi=I(Fraction(355,113));disk=I('.01');H=I('9.95');u=I(can['unknowns'][64]);c=C(u,I('.1'));z=C(I(can['unknowns'][65])/I('1e17'),I(can['unknowns'][66])/I('1e17'))
kap=list(map(I,can['unknowns'][:64]));xi=list(map(I,apx['direction_legendre_coefficients']))
def family(s,T):
 ds=[];ks=[];hs=[]
 for j in range(3):
  kk=ub(sum((x.ab()*n**j*s**n for n,x in enumerate(kap)),I(0)));hh=ub(sum((x.ab()*n**j*s**n for n,x in enumerate(xi)),I(0)));ks.append(kk);hs.append(hh);ds.append(ub(kk+T*hh))
 d0,d1,d2=ds
 zl=2*d0/a+(d0/a)**2+(pi*d1/(2*a))**2;zd=2*d0/a+(d0/a)**2+(d1/a)**2;assert zl.hi<I('.01').lo and zd.hi<I('.01').lo
 dm=a*(1-zd).sqrt();dx=a*(1+zd).sqrt();A=(a+d0)*dx;el=zl/(1+(1-zl).sqrt());dd=a*zd/(1+(1-zd).sqrt())
 es=(pi*d1*d1/4+(a+d0)*pi*pi*(d2+d1)/8)/(dm*a*a*(1-zl))+dd/(2*a*dm)
 eta=ub(2*ar.expi(2*a*el)*A*(la+es+es/(a*(1-zl).sqrt())));assert eta.hi<I(1).lo
 inv=ub(2/(1-eta));Rb=ub(a+d0)
 Rp=ub(sum(((n*(n+1)//2)*s**(n-1)*x.ab() for n,x in enumerate(kap) if n),I(0))+T*sum(((n*(n+1)//2)*s**(n-1)*x.ab() for n,x in enumerate(xi) if n),I(0)))
 out={'rotation_radius':s.dump(),'parameter_radius':T.dump(),'base_d0_d1_d2':[x.dump() for x in ks],'direction_d0_d1_d2':[x.dump() for x in hs],'family_d0_d1_d2':[x.dump() for x in ds],'distance_zeta':ub(zl).dump(),'normal_zeta':ub(zd).dump(),'secant_error':ub(es).dump(),'complete_boundary_contraction':eta.dump(),'complete_boundary_inverse':inv.dump(),'Dmax':ub(dx).dump(),'Rmax':Rb.dump(),'Rprime_mu_bound':Rp.dump()}
 if s.lo>I(1).hi:
  rlo=b-disk;rhi=b+disk;t=H*Rb/(rlo*s);assert t.hi<I(1).lo
  mf=(s+1/s)/2;Ccoeff=2/(1-1/s);N=192;terms=[]
  for n in range(N):
   jn=ar.expi(Rb*Rb/(2*(2*n+3)))
   hn=ub(ar.expi(disk)*(cm(ar.pol(n,b))+disk*ar.expi(rhi)))
   aa=Rb*(n+Rb*Rb/(2*n+3))+la*Rb*dx+n*mf*Rp
   bb=I(0) if n==0 else I(2*n+1)/I(2*n-1)*s*n*Rp*(I(2*n-1)/I(2*n+1)).sqrt()
   terms.append(ub(hn*jn*Ccoeff/(rlo*(2*n+1))*I(2*n+1).sqrt()*t**n*(aa+bb)))
  hn=ar.expi(disk)*(ar.expi(b*b/(N+1))+disk*ar.expi(rhi))
  br=Rb/2+Rb**3/((2*N+1)*(2*N+3))+la*Rb*dx/(2*N+1)+mf*Rp/2+s*Rp*N/(2*N-1)
  sq=t**N*((2*N+1)/(1-t)**2+2*t/(1-t)**3).sqrt()
  tail=ub(hn*ar.expi(Rb*Rb/(2*(2*N+3)))*Ccoeff/rlo*br*sq)
  ev=ub(sum(terms,I(0))+tail);out.update({'mode_ratio':t.dump(),'mode_bounds':[x.dump() for x in terms],'whole_mode_tail':tail.dump(),'complete_layer_evaluation_bound':ev.dump(),'complete_Dirichlet_propagation_bound':ub(ev*inv).dump()})
 else:
  # Common real exterior tube, while the material parameter itself remains complex.
  gap=b-disk-a;ze=2*d0/gap+(d0/gap)**2;se=(1-ze).sqrt();de=(2*d0+d0*d0/gap)/(1+se)
  cv=(1+d0/gap)/se;vn=(a+d0+d1)/dm
  ev=ub(A*ar.expi(de)*((vn*cv+la)/(se*gap)+vn*cv/(se*gap)**2))
  out.update({'evaluation_distance_zeta':ub(ze).dump(),'complete_layer_evaluation_bound':ev.dump(),'complete_Dirichlet_propagation_bound':ub(ev*inv).dump()})
 return out
famH=family(I('1.02'),I(128));fam0=family(I(1),I(2048))
base0=json.loads((base/'round03_certificate_original.json').read_text())['geometry_and_full_layer_bounds'];E0=iv(base0['boundary_inverse_norm_upper'])*iv(base0['outer_eval_norm_upper']);EH=iv(mo['entire_layer_map_A_H_per_rotated_boundary_defect'])
r0=ub(iv(fac['a_inc']['inner_real_full_trace_upper'])+cm(c)*iv(fsc['b_inc']['inner_real_full_trace_upper'])+cm(z)*iv(fsc['plane']['inner_real_full_trace_upper']))
rH=ub(iv(fac['a_inc']['inner_rotated_full_trace_upper'])+cm(c)*iv(fsc['b_inc']['inner_rotated_full_trace_upper'])+cm(z)*iv(fsc['plane']['inner_rotated_full_trace_upper']))
err0=ub(E0*iv(tr['bounds']['real']['entire_inner_error_bound'])+iv(fam0['complete_Dirichlet_propagation_bound'])*r0/I(2048))
errH=ub(EH*iv(tr['bounds']['rotated']['entire_inner_error_bound'])+iv(famH['complete_Dirichlet_propagation_bound'])*rH/I(128))
res={'arithmetic':'512-bit outward dyadic','scope':'full material geometry derivative in the pinned finite xi direction; no hypersingular trace substitution','exact_identity':'Udot=Vhat-E_R(Vhat|R+Uhat_r|R*xi)-(D_R E_R)[xi] r','complex_family':famH,'real_output_family':fam0,'current_refined_field_inner_defect_C0':r0.dump(),'current_refined_field_inner_defect_rotation':rH.dump(),'whole_geometry_Euler_field_error_C0':err0.dump(),'whole_geometry_Euler_field_error_A_H_radial_disk':errH.dump(),'H':H.dump(),'radial_disk':disk.dump(),'all_geometry_columns_certified':False,'current_full_DF_inverse_certified':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
args.out.mkdir(parents=True,exist_ok=False);(args.out/'material_layer_certificate.json').write_text(json.dumps(res,indent=2))
print('FAMILY_H',iv(famH['complete_boundary_contraction']).approx(),iv(famH['complete_Dirichlet_propagation_bound']).approx());print('FAMILY_REAL',iv(fam0['complete_boundary_contraction']).approx(),iv(fam0['complete_Dirichlet_propagation_bound']).approx());print('TRUE_GEOMETRY_FIELD_ERRORS',err0.approx(),errH.approx())
