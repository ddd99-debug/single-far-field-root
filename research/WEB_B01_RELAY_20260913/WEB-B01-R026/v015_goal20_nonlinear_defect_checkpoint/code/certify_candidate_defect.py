#!/usr/bin/env python3
"""512-bit outward interval verification of an EXACT finite outgoing candidate field.
It proves an inner-boundary defect and global existence of its outer real root.
It does NOT certify that the corresponding true inner Dirichlet problem has F=0.
Only interval arithmetic helpers are imported from the frozen v014 verifier; its
old run/main, root scan, matrix inversion and old PDE computations are not executed.
"""
from pathlib import Path
from fractions import Fraction
import argparse,importlib.util,json,hashlib,time

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--state',type=Path,required=True);p.add_argument('--dependency',type=Path,required=True);p.add_argument('--base-certificate',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 spec=importlib.util.spec_from_file_location('frozen_v014_arithmetic',a.dependency);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 I,C=mod.I,mod.C;S=mod.SCALE;sym=mod.sym;start=time.time()
 def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
 def norm(c):return (c.r.ab()**2+c.i.ab()**2).sqrt().upper()
 def trig(x):
  # Entire sin and cos series with a ratio bound for each complete tail.
  def series(parity):
   term=x if parity else I(1);total=term
   for j in range(1,181):term=term*(-x*x)/((2*j+parity-1)*(2*j+parity));total=total+term
   ratio=x.ab()**2/((362+parity-1)*(362+parity))
   assert ratio.hi<S
   return total+sym(term.ab()*ratio/(1-ratio))
  return series(1),series(0)
 def legs(x,n):
  pp=[I(1)]
  if n>1:pp.append(x)
  for j in range(1,n-1):pp.append(((2*j+1)*x*pp[-1]-j*pp[-2])/(j+1))
  return pp
 def jn(n,x):
  df=1
  for j in range(1,n+1):df*=2*j+1
  return x**n/df*mod.jnorm(n,x)
 def y3(x):
  sn,cs=trig(x);return ((6*x*x-15)*cs+(x**3-15*x)*sn)/(x**4)
 braw=json.loads(a.base_certificate.read_text());rad=iv(braw['constants']['a']);rb=iv(braw['constants']['b']);al=iv(braw['constants']['alpha'])
 data=json.loads(a.state.read_text());N=data['N'];M=data['M'];MV=M+24;u=I(data['unknowns'][N]);z=C(I(data['unknowns'][N+1])/I('1e17'),I(data['unknowns'][N+2])/I('1e17'));v=I('0.1');c=C(u,v)
 kk=[I(x) for x in data['unknowns'][:N]];aa=[C(*x) for x in data['outgoing_corrections']]
 pa=[mod.pol(n,rad) for n in range(MV)];ja=[jn(n,rad) for n in range(MV)];sv=[mod.ipow(n)*(2*n+1)*ja[n] for n in range(MV)]
 mu=I(1);Pn=legs(mu,max(N,MV));kap=sum((kk[n]*Pn[n] for n in range(N)),I(0));r=rad+kap;si,co=trig(r-rad);ep=C(co,si)
 hs=[ep*((rad/r)**(n+1))*(mod.pol(n,r)/pa[n]) for n in range(MV)]
 phi0=-si/(rad*r);phi3=jn(3,r)*y3(rad)-y3(r)*ja[3]
 sp,cp=trig(r*mu);plane=C(cp,sp);vp=plane-sum((sv[n]*hs[n]*Pn[n] for n in range(MV)),C())
 U=C(phi0)+c*phi3*Pn[3]+z*vp+sum((aa[n]*hs[n]*Pn[n] for n in range(M)),C())
 nonzero=U.r.hi<0 or U.r.lo>0 or U.i.hi<0 or U.i.lo>0
 assert nonzero,'No strict defect demonstrated'
 # Uniform real-tube bounds on the exact candidate field, without sampling.
 delta=I('0.000001');rt=I(rb.lo-delta.hi,rb.hi+delta.hi,raw=True); elo=rt.lo;eu=[];du=[]
 for n in range(MV):
  ratio=mod.pol(n,rt)/pa[n]
  eu.append(((rad/rt)**(n+1)).upper()*norm(ratio))
  if n==0:du.append(eu[0]*(1+1/rt).upper())
  else:du.append(eu[n-1]*norm((pa[n-1]/pa[n])*(rad/(2*n-1)))+eu[n]*((n+1)/rt).upper())
 wz=[]
 for n in range(MV):wz.append((norm(aa[n]) if n<M else I(0))+norm(z)*norm(sv[n]))
 valbound=norm(z)+sum((wz[n]*eu[n] for n in range(MV)),I(0))
 derbound=norm(z)+sum((wz[n]*du[n] for n in range(MV)),I(0))
 factor=(1+u.ab()/v)/(-al);pert=(factor*valbound).upper();dpert=(factor*derbound).upper()
 sd,cd=trig(delta);edge=(rb/(rb+delta)*sd);base_der=rb/(rb+delta)*cd-rb/((rb-delta)**2)*sd
 assert edge.lo>pert.hi
 assert (base_der-dpert).lo>I('0.99').hi
 kbound=sum((k.ab() for k in kk),I(0)).upper();assert (rad-kbound).lo>0;assert (rb-delta-rad-kbound).lo>0
 out={'campaign_round':2,'input_state_sha256':hashlib.sha256(a.state.read_bytes()).hexdigest(),'dependency_sha256':hashlib.sha256(a.dependency.read_bytes()).hexdigest(),'base_certificate_sha256':hashlib.sha256(a.base_certificate.read_bytes()).hexdigest(),
  'arithmetic':'512-bit outward-rounded dyadic intervals; finite complete expressions and full Taylor remainders','old_verifier_run_executed':False,'source_constants_reused_not_reoptimized':True,
  'mu':'1','inner_radius':r.dump(),'inner_U_real':U.r.dump(),'inner_U_imag':U.i.dump(),'strict_inner_defect_proved':nonzero,
  'inner_global_radius_displacement_upper':kbound.dump(),'outer_tube_halfwidth':delta.dump(),'outer_projected_perturbation_upper':pert.dump(),'outer_projected_derivative_perturbation_upper':dpert.dump(),'reference_endpoint_lower':edge.dump(),'outer_root_derivative_lower':(base_der-dpert).dump(),
  'outer_scalar_root_exists_uniquely_for_every_real_angle':True,'complete_complex_outer_trace_zero_certified':False,'candidate_field_is_not_full_two_wall_solution':True,'true_inner_Dirichlet_field_defect_correction_not_computed':True,'underlying_geometry_pair_excluded_as_physical_zero':False,'new_original_plane_wave_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE','N':N,'M':M,'MV':MV}
 (a.out/'candidate_defect_certificate.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('INNER_U_REAL',U.r.approx());print('INNER_U_IMAG',U.i.approx());print('OUTER_BOUND',pert.approx(),'OUTER_DERIV_LOWER',(base_der-dpert).approx());print('STRICT INNER DEFECT: VERIFIED; NOT a physical zero certificate.')
if __name__=='__main__':main()
