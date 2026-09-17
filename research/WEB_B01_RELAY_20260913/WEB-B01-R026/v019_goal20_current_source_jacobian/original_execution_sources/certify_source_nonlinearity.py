#!/usr/bin/env python3
"""Uniform complete source-only second-order remainder on the actual inner geometry.
The full field is affine in the ORIGINAL source, but its outer root is not frozen.
This does not bound the mixed shape/source or pure shape remainder.
"""
from pathlib import Path
import importlib.util,json,argparse,math
R=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026');base=R/'v018_goal20_flux_bordered_step'
s=importlib.util.spec_from_file_location('ar',base/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
s=importlib.util.spec_from_file_location('wt',R/'v017_goal20_paired_complex_correction/weighted_trace.py');w=importlib.util.module_from_spec(s);s.loader.exec_module(w);w.setup(ar,'9.95')
I,C,P,CP,S=ar.I,ar.C,w.P,w.CP,ar.SCALE
iv=lambda d:I(int(d['lo_integer']),int(d['hi_integer']),raw=True);ub=lambda x:I(x).upper();cap=512

def readarr(p):
 d=json.loads(p.read_text());return [CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in d['arrays']],iv(d['major'])
def errtail(M,x,disk,j,J):
 if j==0:return M*x**(J+1)/(1-x)
 if j==1:return M/disk*x**J*((J+1)-J*x)/(1-x)**2
 return M/disk**2*x**(J-1)*((J+1)*J/(1-x)+2*(J+1)*x/(1-x)**2+2*x*x/(1-x)**3)
# Keep the arithmetic above interval-valued; factorial quotients are exact integers.
def scalarbound(arr,major,s,der):
 return ub(sum((arr[n].norm()*(math.factorial(n)//math.factorial(n-der))*s**(n-der) for n in range(der,len(arr))),I(0))+errtail(major,s/I('.01'),I('.01'),der,len(arr)-1))
def evalp(arr,h,major):
 p=arr[-1]
 for x in reversed(arr[:-1]):p=(p*h+x).crop(cap)
 return p.add_error(errtail(major,h.norm()/I('.01'),I('.01'),0,len(arr)-1))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--jac-dir',type=Path,required=True);ap.add_argument('--moments',type=Path,required=True);ap.add_argument('--source-border',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(exist_ok=False,parents=True)
 jc=json.loads((a.jac_dir/'current_source_jacobian_certificate.json').read_text());mo=json.loads(a.moments.read_text());bo=json.loads(a.source_border.read_text());old=json.loads((base/'run1/flux_border_certificate.json').read_text());cand=json.loads((base/'inputs/candidate_M256_original.json').read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];al=iv(co['alpha']);be=iv(co['beta']);q=iv(co['q']);u=I(cand['unknowns'][64]);uc=I('1.545345');v=I('.1');H=I('9.95');Lu=(1+u.ab()/v)/(-al);disk=I('.01')
 arr={};maj={};cor={'current':iv(jc['refined_same_root']['current_base_field_correction_A_H']),'b_inc':iv(mo['source_fields']['b_inc']),'plane':iv(mo['source_fields']['plane'])}
 for name in arr.keys():pass
 for name in ['current','b_inc','plane']:
  arr[name],maj[name]=readarr(a.jac_dir/(name+'_assembled.json'))
  for j in range(len(arr[name])):arr[name][j]=arr[name][j].add_error(cor[name]/disk**j)
  maj[name]=ub(maj[name]+cor[name])
 U,B,Q=arr['current'],arr['b_inc'],arr['plane'];J=len(U)-1
 h0=jc['refined_same_root'];hh=h0['candidate_center'];h=P(list(map(int,hh['midpoint_integers'])),int(hh['global_weighted_l1_error_integer'])).add_error(iv(h0['candidate_error'])+iv(h0['actual_shift_upper']))
 # Reduced root equation is exactly N(s,t)=P_u U(r0+s)+t Q1(r0+s)+t² Q2(r0+s).
 PuU=[(x.r-x.i.scale(u/v)).scale(1/al) for x in U]
 Q1u=[(B[j].r-B[j].i.scale(u/v)-U[j].i.scale(1/v)).scale(1/al) for j in range(J+1)]
 Q1x=[(x.r-x.i.scale(u/v)).scale(1/al) for x in Q]
 Q1y=[(-x.i-x.r.scale(u/v)).scale(1/al) for x in Q]
 mq1u=ub((maj['b_inc']*(1+u.ab()/v)+maj['current']/v)/(-al));mq1z=ub(Lu*maj['plane'])
 q1zero=[evalp(xs,h,M).norm() for xs,M in [(Q1u,mq1u),(Q1x,mq1z),(Q1y,mq1z)]]
 nu=iv(jc['true_radial_projection_minus_one_upper']);inv0=1/(1-nu)
 res={'scope':'complete nonlinear source-only remainder at fixed CURRENT inner geometry; full actual outer root re-solved','current_full_shape_remainder_included':False,'boxes':{},'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 boxes={'previous_frozen_step':[iv(old['full_model_delta_source_scaled_and_u'][2]).ab(),iv(old['full_model_delta_source_scaled_and_u'][0]).ab()/I('1e17'),iv(old['full_model_delta_source_scaled_and_u'][1]).ab()/I('1e17')]}
 if bo.get('certified_invertible'):
  ds=bo['hybrid_complete_step_source_scaled_and_u'];boxes['current_source_hybrid_step']=[iv(ds[2]).ab(),iv(ds[0]).ab()/I('1e17'),iv(ds[1]).ab()/I('1e17')]
 for name,(du,dx,dy) in boxes.items():
  # Q2=-du*Im(du B+dx Q+dy iQ)/(alpha v), including the u dependence of projection.
  Q2parts=[([x.i for x in B],maj['b_inc'],du*du/((-al)*v)),([x.i for x in Q],maj['plane'],du*dx/((-al)*v)),([x.r for x in Q],maj['plane'],du*dy/((-al)*v))]
  # Norms are taken before summing: mixed source signs cannot be assumed positive.
  q20=ub(sum((weight*evalp(xs,h,M).norm() for xs,M,weight in Q2parts),I(0)))
  q10=ub(du*q1zero[0]+dx*q1zero[1]+dy*q1zero[2]);sb=ub(2*inv0*(q10+q20));r=h.norm()+sb;assert r.hi<I('.00001').lo
  N0ss=scalarbound(PuU,Lu*maj['current'],r,2)
  Q1r=ub(du*scalarbound(Q1u,mq1u,r,1)+dx*scalarbound(Q1x,mq1z,r,1)+dy*scalarbound(Q1y,mq1z,r,1))
  Q1rr=ub(du*scalarbound(Q1u,mq1u,r,2)+dx*scalarbound(Q1x,mq1z,r,2)+dy*scalarbound(Q1y,mq1z,r,2))
  Q2r=ub(sum((weight*scalarbound(xs,M,r,1) for xs,M,weight in Q2parts),I(0)));Q2rr=ub(sum((weight*scalarbound(xs,M,r,2) for xs,M,weight in Q2parts),I(0)))
  pert=ub(inv0*(N0ss*sb+Q1r+Q2r));assert pert.hi<I('.5').lo
  inv=ub(inv0/(1-pert));hprime=ub(inv*(q10+Q1r*sb+2*(q20+Q2r*sb)))
  hsecond=ub(inv*((N0ss+Q1rr+Q2rr)*hprime*hprime+2*(Q1r+2*Q2r)*hprime+2*(q20+Q2r*sb)))
  def cpnorm(name,der):
   return ub(scalarbound([x.r for x in arr[name]],maj[name],r,der)+scalarbound([x.i for x in arr[name]],maj[name],r,der))
  U1,U2=cpnorm('current',1),cpnorm('current',2);E1=ub(du*cpnorm('b_inc',1)+(dx+dy)*cpnorm('plane',1));E2=ub(du*cpnorm('b_inc',2)+(dx+dy)*cpnorm('plane',2))
  gamma=ub((-al)+be*(uc.ab()+v)*H**3)
  rem=ub(gamma*((U2+E2)*hprime*hprime+2*E1*hprime+(U1+E1)*hsecond)/2)
  rho=I('1.002');tr=rho/(q*H);normfactor=(2/(1-tr)+7)/(q*H**3)
  out={'source_box_du_dRe_z_dIm_z':[x.dump() for x in (du,dx,dy)],'root_displacement_A_H':sb.dump(),'root_map_preconditioned_lipschitz':pert.dump(),'root_t_derivative_bound':hprime.dump(),'root_tt_derivative_bound':hsecond.dump(),'complete_phase_Taylor_remainder_A_H':rem.dump(),'complete_normalized_high_remainder_X_rho':ub(normfactor*rem).dump()}
  res['boxes'][name]=out;print('SOURCE_BOX',name,'ROOT',sb.approx(),'LIP',pert.approx(),'REMAINDER',rem.approx(),'HIGH',(normfactor*rem).approx(),flush=True)
 (a.out/'source_nonlinearity_certificate.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':main()
