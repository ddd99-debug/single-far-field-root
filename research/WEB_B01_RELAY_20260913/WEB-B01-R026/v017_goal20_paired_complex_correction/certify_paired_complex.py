#!/usr/bin/env python3
"""Frozen M256 true correction: complex-rotation layer inverse and paired angular domain.
Uses copied interval arithmetic only; does not execute any earlier main/solver.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from pathlib import Path
from fractions import Fraction
BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('interval_original',BASE/'inputs/interval_helpers_original.py')
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE

def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
def ub(x):return I(x).upper()
def cm(c):return ub(c.r.ab()+c.i.ab())
def lower(x):return I(x.lo,raw=True)
def regular(n,x):
 df=math.prod(range(1,2*n+2,2))
 return x**n/df*ar.jnorm(n,x)
def cheb_weighted_mid(poly,R):
 out=I(0);p=I(1)
 for c in poly['midpoint_integers']:
  out+=I(abs(int(c)),raw=True)*p;p*=R
 return ub(out)
def rotation_geometry(kap,a,Rrot):
 pi=I(Fraction(355,113));ds=[ub(sum((I(x).ab()*(n**j)*(Rrot**n) for n,x in enumerate(kap)),I(0))) for j in range(3)]
 d,g,h=ds
 zD=ub(2*d/a+(d/a)**2+(g/a)**2)
 zL=ub(2*d/a+(d/a)**2+(pi*g/(2*a))**2)
 assert zD.hi<I('0.01').lo and zL.hi<I('0.01').lo
 Dmin=a*(1-zD).sqrt();Dmax=a*(1+zD).sqrt()
 A=ub((a+d)*Dmax)
 DD=ub(a*zD/(1+(1-zD).sqrt()))
 epsL=ub(zL/(1+(1-zL).sqrt()))
 er=ub((pi*g*g/4+(a+d)*pi*pi*(h+g)/8)/(Dmin*a*a*(1-zL))+DD/(2*a*Dmin))
 expL=ub(ar.expi(2*a*epsL))
 eta=ub(2*expL*A*(1/(2*a)+er+er/(a*(1-zL).sqrt())))
 assert eta.hi<S
 return {'d0':d,'d1':g,'d2':h,'distance_squared_relative_error':zL,'normal_squared_relative_error':zD,'Dmin':Dmin,'Dmax':Dmax,'complex_area_over_4pi':A,'normal_difference':DD,'sqrt_relative_difference':epsL,'normal_secant_error':er,'kernel_exponential':expL,'complex_neumann_contraction':eta,'complex_boundary_inverse':ub(2/(1-eta)),'complex_normal_euclidean_bound':ub((a+d+g)/Dmin)}
def inner_analytic_defect(data,const,old,Rrot,geo):
 a=iv(const['a']);u=I(data['unknowns'][data['N']]);z=C(I(data['unknowns'][data['N']+1])/I('1e17'),I(data['unknowns'][data['N']+2])/I('1e17'));c=C(u,I('0.1'))
 MV=data['M']+24
 jna=[regular(n,a) for n in range(MV)]
 aa=[C(*p) for p in data['outgoing_corrections']]
 weights=[(aa[n] if n<data['M'] else C())-z*ar.ipow(n)*(2*n+1)*jna[n] for n in range(MV)]
 # Old integer midpoints approximate a finite polynomial with support <=1161.
 # Their stored l1 error also bounds its finite arithmetic error; entire remainders added afresh.
 degree=14*(data['N']-1)+max(MV-1,160+14)
 assert degree==1161
 polbound=I(0)
 for part in ['inner_polynomial_real','inner_polynomial_imag']:
  p=old[part];assert len(p['midpoint_integers'])<=degree+1
  polbound+=cheb_weighted_mid(p,Rrot)+I(int(p['global_l1_error_integer']),raw=True)*(Rrot**degree)
 polbound=ub(polbound)
 disk=I('0.01');rmin=a-disk;rmax=a+disk;mu=(Rrot+1/Rrot)/2
 # Entire plane approximation used in the old finite radial Taylor polynomial (L=160).
 plane_error=ub(cm(z)*ar.expi(a*mu)*(a*mu)**161/math.factorial(161)*ar.expi(mu*geo['d0']))
 # y3(a) is fixed by the source; bound with exact sin/cos conservative real bound.
 y3bound=ub(((6*a*a-15).ab()+(a**3-15*a).ab())/(a**4))
 y3complex=ub((6*rmax*rmax+15+rmax**3+15*rmax)*ar.expi(disk)/(rmin**4))
 j3complex=ub((rmax**3)/105*ar.expi(rmax*rmax/18))
 aux3=ub(j3complex*y3bound+y3complex*jna[3].ab())
 major=ub(disk*ar.expi(disk)/(a*rmin)+cm(c)*aux3*Rrot**3+cm(z)*ar.expi(rmax*mu))
 ef=ar.expi(rmax+disk)
 for n,w in enumerate(weights):major=ub(major+cm(w)*ef*(a/rmin)**(n+1)*Rrot**n)
 rat=ub(geo['d0']/disk);assert rat.hi<S
 radial_error=ub(major*rat**15/(1-rat))
 defect=ub(polbound+plane_error+radial_error)
 return {'finite_polynomial_degree_bound':degree,'rotated_finite_polynomial_bound':polbound,'entire_plane_remainder':plane_error,'radial_cauchy_majorant':major,'radial_tail_bound':radial_error,'rotated_full_inner_defect':defect},weights,{'a':a,'u':u,'c':c,'z':z,'jna':jna}
def small_sphere_eval(a,rstar,geo):
 gap=rstar-a;d=geo['d0'];E=ub(2*d/gap+(d/gap)**2);assert E.hi<I('0.1').lo
 s=(1-E).sqrt();sd=ub((2*d+d*d/gap)/(1+s))
 vnorm=geo['complex_normal_euclidean_bound'];ratio=ub((1+d/gap)/s)
 logbound=I(7);assert ar.expi(logbound).lo>((rstar+a)/(rstar-a)).hi
 # Exact integrals of real-sphere inverse distances replace a much larger pointwise bound.
 val=ub(geo['complex_area_over_4pi']*ar.expi(sd)*((vnorm*ratio+1/(2*a))/(s*rstar)+vnorm*ratio*logbound/((1-E)*2*a*rstar)))
 return {'observation_radius':rstar,'observation_gap':gap,'observation_squared_relative_error':E,'observation_sqrt_shift':sd,'log_ratio_upper':logbound,'complex_sphere_evaluation_norm':val}
def paired_bound(a,b,Rrot,H,rstar,geo,defect,ev,disk):
 den=ub(geo['complex_boundary_inverse']*defect['rotated_full_inner_defect'])
 ms=ub(ev['complex_sphere_evaluation_norm']*den)
 coeff=ub(2*ms/(1-1/Rrot))
 t=ub(H*rstar/((b-disk)*Rrot));assert t.hi<S
 pref=ub(coeff*ar.expi(b+2*disk)*rstar/(b-disk))
 w=ub(pref*(1+t)/(1-t)**2)
 return {'complex_rotated_density_bound':den,'rotated_sphere_field_bound':ms,'Legendre_coefficient_prefactor':coeff,'outer_radial_disk':disk,'geometric_series_ratio':t,'outer_weighted_field_bound':w,'outer_matching_inner_radius':H*a/b,'available_outer_angular_radius':Rrot*(b-disk)/rstar}
def dumps(d):return {k:(v.dump() if isinstance(v,I) else v) for k,v in d.items()}
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
 args.out.mkdir(parents=True,exist_ok=False)
 manifest=json.loads((BASE/'INPUT.json').read_text())
 for row in manifest['files']:
  x=(BASE/row['path']).read_bytes();assert len(x)==row['bytes'] and hashlib.sha256(x).hexdigest()==row['sha256']
 data=json.loads((BASE/'inputs/candidate_M256_original.json').read_text());const=json.loads((BASE/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];old=json.loads((BASE/'inputs/round03_certificate_original.json').read_text())
 a=iv(const['a']);b=iv(const['b']);Rrot=I('1.02');H=I('9.95');rstar=a+I('0.002');disk=I('0.01')
 geo=rotation_geometry(data['unknowns'][:data['N']],a,Rrot)
 de,we,pars=inner_analytic_defect(data,const,old,Rrot,geo)
 ev=small_sphere_eval(a,rstar,geo)
 pair=paired_bound(a,b,Rrot,H,rstar,geo,de,ev,disk)
 print('ROTATED_INVERSE',geo['complex_neumann_contraction'].approx(),geo['complex_boundary_inverse'].approx(),flush=True)
 print('ROTATED_DEFECT',de['rotated_full_inner_defect'].approx(),'SPHERE',pair['rotated_sphere_field_bound'].approx(),flush=True)
 print('MATCHED_RADIUS',pair['outer_matching_inner_radius'].approx(),'AVAILABLE',pair['available_outer_angular_radius'].approx(),'W_NORM',pair['outer_weighted_field_bound'].approx(),flush=True)
 import weighted_trace as wt
 wt.ar=ar
 outer=wt.run(data,const,pair,we,pars,H,disk)
 import high_pre_correction as hp
 precorrection=hp.run(ar,wt,outer,const,json.loads((BASE/'inputs/auxiliary_constants_certificate_original.json').read_text()),H,pars['u'])
 import phase_domain_check as pd
 domains=pd.run(ar,const,geo,outer,H)
 report={'actual_phase_domains':domains,'full_high_pre_correction':precorrection,'outer_trace':outer,'campaign_round':4,'source_status':'author_checked_sources','rotation_radius':Rrot.dump(),'target_Bernstein_radius':H.dump(),'geometry':dumps(geo),'defect':dumps(de),'small_sphere_evaluation':dumps(ev),'paired_correction':dumps(pair),'old_solver_executed':False,'density_quadrature_executed':False,'new_physical_double_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 claims=[('rotation_contraction',geo['complex_neumann_contraction'],'0.953'),('rotated_inner_defect',de['rotated_full_inner_defect'],'7.458e-27'),('paired_W',pair['outer_weighted_field_bound'],'2.488e-16'),('true_outer_weighted_norm',iv(outer['corrected_full_weighted_outer_residual_bound']),'4.169e-7'),('precorrection_norm',iv(precorrection['full_inner_precorrection_norm_upper']),'5.591e-9')]
 for label,val,bound in claims: assert val.hi<I(bound).lo,label
 witness=iv(precorrection['current_true_outer_coefficient_witness']['interval'])
 assert witness.lo>I('-5.748e-8').hi and witness.hi<I('-5.712e-8').lo
 report['strict_display_upper_bounds']={label:bound for label,val,bound in claims}
 report['strict_weighted_coefficient_witness_display']=['-5.748e-8','-5.712e-8']
 (args.out/'paired_complex_certificate.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
