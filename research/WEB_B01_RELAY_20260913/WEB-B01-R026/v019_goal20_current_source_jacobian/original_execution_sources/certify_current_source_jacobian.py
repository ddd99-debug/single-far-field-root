#!/usr/bin/env python3
"""Outward enclosures of ALL current source columns after moving outer-root elimination.
Uses the actual current non-spherical source fields, not the frozen sphere columns.
"""
from pathlib import Path
import importlib.util,json,math,argparse
R=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026');base=R/'v018_goal20_flux_bordered_step/inputs'
def loadmod(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ar=loadmod('arithmetic',base/'interval_helpers_original.py')
w=loadmod('weighted',R/'v017_goal20_paired_complex_correction/weighted_trace.py');w.setup(ar,'9.95')
I,C,S,P,CP,H=ar.I,ar.C,ar.SCALE,w.P,w.CP,w.RHO
ub,cm=w.ub,w.cm
CAP=512
iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
def cp_scale(x,c):
 if not isinstance(c,C):c=C(c)
 return CP(x.r.scale(c.r)-x.i.scale(c.i),x.r.scale(c.i)+x.i.scale(c.r))
def clip(x):return x.crop(CAP)
def cpclip(x):return CP(clip(x.r),clip(x.i))
def compose(arr,h):return w.compose(arr,h,CAP)
def normI(x):return ub(x.norm())
def inverse1(p):
 d=clip(p-P.scalar(1));nu=d.norm();assert nu.hi<I('.01').lo
 term=P.scalar(1);out=term
 for _ in range(7):term=clip(-(term*d));out=clip(out+term)
 return out.add_error(nu**8/(1-nu)),nu

def assemble(a,b,al,be,plane,phi0,phi3,weights,J=6,L=384):
 # All finite Hankel coefficients and full incident exponential retained.
 MV=len(weights);L=max(L,MV);basis=[w.normalized_legendre(n) for n in range(L)]
 pa=[ar.pol(n,a) for n in range(MV)];pb=[ar.pol(n,b) for n in range(MV)]
 q=a/b;eh=[(pb[n]/pa[n])*q*(q*H)**n for n in range(MV)]
 out=[CP() for _ in range(J+1)];jw=[];wn=I(1)
 if plane.r.hi or plane.i.hi or plane.r.lo or plane.i.lo:
  for n in range(L):
   if n:wn=wn*(b*H)/(2*n-1)
   jw.append(wn*ar.jnorm(n,b)/(2*n+1))
 for n in range(L):
  if n<MV:
   yh=eh[n]*C(-1/b,1) if n==0 else eh[n-1]*(a*H/(2*n-1))*(pa[n-1]/pa[n])-eh[n]*((n+1)/b)
   rr=w.radial(n,b,eh[n],yh,J)
  else:rr=[C() for _ in range(J+1)]
  if jw:
   yp=-jw[1]/H if n==0 else H*jw[n-1]-(n+1)/b*jw[n]
   rp=w.radial(n,b,C(jw[n]),C(yp),J)
  else:rp=[C() for _ in range(J+1)]
  for j in range(J+1):
   val=rp[j]*plane*ar.ipow(n)*(2*n+1)
   if n<MV:val+=rr[j]*weights[n]
   out[j]=out[j]+CP(basis[n].scale(val.r),basis[n].scale(val.i))
 a0=w.radial(0,b,C(),C(al),J);a3=w.radial(3,b,C(),C(be),J);p3=basis[3].scale(H**3)
 for j in range(J+1):
  v0=a0[j]*phi0;v3=a3[j]*phi3
  out[j]+=CP(P.scalar(v0.r)+p3.scale(v3.r),P.scalar(v0.i)+p3.scale(v3.i))
 disk=I('.01');rlo=b-disk;rhi=b+disk;mH=(H+1/H)/2
 major=2*cm(plane)*ar.expi(rhi*mH)
 for n,v in enumerate(weights):
  ph=cm(pb[n])+disk*ar.expi(rhi)
  major+=cm(v)*ar.expi(disk)*(a/rlo)*(a*H/rlo)**n*ph
 y3a=((6*a*a-15).ab()+(a**3-15*a).ab())/(a**4)
 y3r=(6*rhi*rhi+15+rhi**3+15*rhi)*ar.expi(disk)/(rlo**4)
 j3r=rhi**3/105*ar.expi(rhi*rhi/18);j3a=a**3/105*ar.jnorm(3,a)
 major+=cm(phi0)*disk*ar.expi(disk)/(a*rlo)+cm(phi3)*H**3*(j3r*y3a+y3r*j3a.ab());major=ub(major)
 wl=I(1)
 for n in range(1,L+1):wl=wl*(rhi*H)/(2*n-1)
 rat=rhi*H/(2*L+1);assert rat.hi<S
 at=ub(cm(plane)*wl*ar.expi(rhi*rhi/(2*(2*L+3)))/(1-rat))
 for j in range(J+1):out[j]=out[j].add_error(at/disk**j)
 return out,major,at,p3

def eval_series(arr,h,major,der=0):
 disk=I('.01');J=len(arr)-1;x=h.norm()/disk;assert x.hi<I('.00001').lo
 if der==0:
  z=compose(arr,h);err=major*x**(J+1)/(1-x)
 elif der==1:
  z=compose([cp_scale(arr[j],j) for j in range(1,J+1)],h)
  err=major/disk*x**J*((J+1)-J*x)/(1-x)**2
 elif der==2:
  z=compose([cp_scale(arr[j],j*(j-1)) for j in range(2,J+1)],h)
  # all omitted n>=J+1; safe derivative-tail bound
  err=major/disk**2*x**(J-1)*((J+1)*J/(1-x)+2*(J+1)*x/(1-x)**2+2*x*x/(1-x)**3)
 return z.add_error(ub(err)),ub(err)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--field-cert',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--weight',default='9.95',choices=['9.95','1']);ap.add_argument('--moments',type=Path);ap.add_argument('--a-approx',type=Path);ap.add_argument('--a-cert',type=Path);a0=ap.parse_args();a0.out.mkdir(exist_ok=True,parents=True)
 global H;w.setup(ar,a0.weight);H=w.RHO
 cand=json.loads((base/'candidate_M256_original.json').read_text());co=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants']
 old=json.loads((base/'round04_certificate_original.json').read_text());old5=json.loads((R/'v018_goal20_flux_bordered_step/run1/flux_border_certificate.json').read_text());old3=json.loads((base/'round03_certificate_original.json').read_text())
 sc=json.loads(a0.approx.read_text());cert=json.loads(a0.field_cert.read_text())
 a,b,al,be,q,s0=[iv(co[k]) for k in ['a','b','alpha','beta','q','s0']];u=I(cand['unknowns'][64]);v=I('.1');uc=I('1.545345');c=C(u,v);zc=C(I(cand['unknowns'][65])/I('1e17'),I(cand['unknowns'][66])/I('1e17'))
 jna=[a**n/math.prod(range(1,2*n+2,2))*ar.jnorm(n,a) for n in range(384)]
 corr=[C(*x) for x in cand['outgoing_corrections']]
 ww=[(corr[n] if n<256 else C())-zc*ar.ipow(n)*(2*n+1)*jna[n] for n in range(280)]
 if a0.a_approx:
  ac=json.loads(a0.a_approx.read_text());ca=json.loads(a0.a_cert.read_text());sa=[C(*x) for x in ac['source_a_corrections']];sb=[C(*x) for x in sc['source_b_corrections']];sp=[C(*x) for x in sc['source_p_corrections']]
  ww=[sa[n]+c*sb[n]+zc*sp[n] for n in range(len(sa))]
 arrays={};maj={};tail={};aux={}
 for name,pl,p0,p3,weights in [
  ('current',zc,C(1),c,ww),
  ('b_inc',C(),C(),C(1),[C(*x) for x in sc['source_b_corrections']]),
  ('plane',C(1),C(),C(),[C(*x) for x in sc['source_p_corrections']]),
  ('reference_plane',C(1),C(),C(),[-ar.ipow(n)*(2*n+1)*jna[n] for n in range(384)])]:
  cache=a0.out/(name+'_assembled.json')
  if cache.exists():
   raw=json.loads(cache.read_text());arrays[name]=[CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in raw['arrays']];maj[name]=iv(raw['major']);tail[name]=iv(raw['tail']);P3=w.normalized_legendre(3).scale(H**3)
   print('RESTORED',name,flush=True)
  else:
   print('ASSEMBLE',name,flush=True)
   arrays[name],maj[name],tail[name],P3=assemble(a,b,al,be,pl,p0,p3,weights)
   cache.write_text(json.dumps({'arrays':[{'r':{'a':list(map(str,x.r.a)),'e':str(x.r.e)},'i':{'a':list(map(str,x.i.a)),'e':str(x.i.e)}} for x in arrays[name]],'major':maj[name].dump(),'tail':tail[name].dump()}))
   print('SAVED',name,flush=True)
 moment=json.loads(a0.moments.read_text()) if a0.moments else None
 if a0.a_approx:
  bref0=ub(iv(ca['a_inc']['inner_real_full_trace_upper'])+cm(c)*iv(cert['b_inc']['inner_real_full_trace_upper'])+cm(zc)*iv(cert['plane']['inner_real_full_trace_upper']))
  brefH=ub(iv(ca['a_inc']['inner_rotated_full_trace_upper'])+cm(c)*iv(cert['b_inc']['inner_rotated_full_trace_upper'])+cm(zc)*iv(cert['plane']['inner_rotated_full_trace_upper']))
  moment['base_field_W_bound']=(iv(moment['entire_layer_map_A_H_per_rotated_boundary_defect'])*brefH).dump()
  current_W0=ub(iv(old3['geometry_and_full_layer_bounds']['boundary_inverse_norm_upper'])*iv(old3['geometry_and_full_layer_bounds']['outer_eval_norm_upper'])*bref0)
  current_Wr0=ub(iv(old3['geometry_and_full_layer_bounds']['boundary_inverse_norm_upper'])*iv(old3['geometry_and_full_layer_bounds']['outer_gradient_norm_upper'])*bref0)
 # Complete spherical scattering tail for the reference plane was not zeroed.
 # At fixed b, bound n>=384 with the full j_n(a) and H-ratio majorants.
 n=384;rst=b-I('.01');T=(a*a*H/rst);wn=I(1)
 for j in range(1,n+1):wn=wn*T/(2*j-1)
 rt=ub(ar.expi(a*a/6+b+I('.02'))*a/rst*wn/(1-T/(2*n+1)))
 for j in range(7):arrays['reference_plane'][j]=arrays['reference_plane'][j].add_error(rt/I('.01')**j)
 if a0.a_approx:
  # Approximation changed; the exact field U=A+cB+zP and its true root are unchanged.
  disk=I('.01');hr=I('1e-8');Lu=(1+u.ab()/v)/(-al);xx0=hr/disk
  ps=[(x.r-x.i.scale(u/v)).scale(1/al) for x in arrays['current']]
  lip=(ps[1]-P.scalar(1)).norm()+sum((ps[j].norm()*j*hr**(j-1) for j in range(2,len(ps))),I(0))
  JJ=len(ps)-1;drem=maj['current']/disk*xx0**JJ*((JJ+1)-JJ*xx0)/(1-xx0)**2
  lip=ub(lip+Lu*drem);assert lip.hi<I('.01').lo
  rem=maj['current']*xx0**(JJ+1)/(1-xx0)
  assert (ps[0].norm()+lip*hr+Lu*rem).hi<hr.lo
  center=P()
  for it in range(8):
   center=P(center.a,0)
   val,radrem=eval_series(arrays['current'],center,maj['current'],0)
   proj=(val.r-val.i.scale(u/v)).scale(1/al)
   nxt=clip(center-proj);center=P(nxt.a,0)
  val,radrem=eval_series(arrays['current'],center,maj['current'],0)
  proj=(val.r-val.i.scale(u/v)).scale(1/al);herror=ub(proj.norm()/(1-lip))
  MW=iv(moment['base_field_W_bound'])
  WC=MW/(1-hr/disk) if a0.weight!='1' else current_W0
  Wd=MW/disk/(1-hr/disk)**2 if a0.weight!='1' else current_Wr0
  sh=ub(Lu*WC/(1-lip-Lu*Wd));h=center.add_error(herror+sh)
  der=ub(sum((arrays['current'][j].norm()*j*hr**(j-1) for j in range(1,len(ps))),I(0))+drem)
  ferror=ub(der*herror+WC+(der+Wd)*sh)
  newroot={'candidate_center':center.dump(),'candidate_error':herror.dump(),'actual_shift_upper':sh.dump(),'actual_F_error_from_new_candidate_center':ferror.dump(),'candidate_root_lipschitz':lip.dump(),'current_base_field_correction_A_H':moment['base_field_W_bound'],'actual_inner_defect_of_refined_base_candidate':bref0.dump()}
  newm=clip(val.i.scale(1/v)).add_error(ferror/v)
 elif a0.weight=='1':
  oldh=old3['outer_candidate_whole_root']['root_polynomial']
  h=P(list(map(int,oldh['midpoint_integers'])),int(oldh['global_l1_error_integer']))
  h=clip(h).add_error(iv(old3['outer_candidate_whole_root']['root_approximation_error'])+iv(old3['corrected_physical_outer']['distance_from_candidate_root_upper']))
 else:
  oldh=old['outer_trace']['candidate_root_polynomial']
  h=P(list(map(int,oldh['midpoint_integers'])),int(oldh['global_weighted_l1_error_integer']))
  h=clip(h).add_error(iv(old['outer_trace']['candidate_root_approximation_error'])+iv(old['outer_trace']['corrected_root_shift_upper']))
 print('TRUE_ROOT_BALL',h.norm().approx(),flush=True)
 ur,_=eval_series(arrays['current'],h,maj['current'],1)
 wb=iv(moment['base_field_W_bound']) if moment else iv(old['paired_correction']['outer_weighted_field_bound']);xx=h.norm()/I('.01')
 wr=ub(wb/I('.01')/(1-xx)**2) if a0.weight!='1' else (current_Wr0 if a0.a_approx else iv(old3['exact_dirichlet_correction']['outer_real_tube_gradient_upper']));ur=ur.add_error(wr)
 d=clip((ur.r-ur.i.scale(u/v)).scale(1/al));dinv,dnu=inverse1(d)
 Hc=P.scalar(al*v)+P3.scale(be*v*(uc-u));factor=clip(Hc.scale(1/(al*v))*dinv)
 if a0.a_approx:
  m=newm
 elif a0.weight=='1':
  # Same actual constant-projection root as v017; a full real residual enclosure suffices.
  m=P.scalar(0).add_error(iv(old3['corrected_physical_outer']['entire_true_outer_trace_upper_at_actual_scalar_root'])/v)
 elif moment:
  m=newm
 else:
  oldm=old['outer_trace']['candidate_residual_polynomial_imag'];m=P(list(map(int,oldm['midpoint_integers'])),int(oldm['global_weighted_l1_error_integer'])).scale(1/v)
  m=clip(m).add_error(iv(old['outer_trace']['true_residual_error_from_saved_polynomial'])/v)
 fields={};columns={};errors={}
 for name in ['b_inc','plane']:
  val,rem=eval_series(arrays[name],h,maj[name],0)
  er=(iv(moment['source_fields'][name]) if moment else iv(cert[name]['outer_actual_response_error_A_9_95_disk_0_01']))/(1-xx) if a0.weight!='1' else iv(cert[name]['outer_actual_response_error_C0']);fields[name]=val.add_error(ub(er))
 B,PP=fields['b_inc'],fields['plane']
 cross_b=clip(ur.r*B.i-ur.i*B.r);cross_p=clip(ur.r*PP.i-ur.i*PP.r);dot_p=clip(ur.r*PP.r+ur.i*PP.i)
 mu_term=clip(factor*ur.i-P3.scale(be*v))
 columns['u']=clip(factor*cross_b+mu_term*m)
 columns['Re_z']=clip(factor*cross_p);columns['Im_z']=clip(factor*dot_p)
 # Construct the actual frozen-model phase source columns in the SAME Chebyshev A_H.
 V=arrays['reference_plane'][0];gammaR=P.scalar(al)+P3.scale(be*uc);gammaI=P3.scale(be*v)
 models={'Re_z':clip(gammaR*V.i-gammaI*V.r),'Im_z':clip(gammaR*V.r+gammaI*V.i)}
 Mmax=80;es=[(ar.pol(n,b)/ar.pol(n,a))*q**(n+1) for n in range(Mmax)];es[0]=C(q);es[3]=C(-1/(b*b*be))
 mod_u=P()
 for l in range(70):
  derivative=I(0)
  for j in range(max(0,l-6),min(64,l+7)):
   mm=ar.M(l,j)
   mjm=sum((ar.M(l,r)*es[r].i*ar.M(r,j) for r in range(max(0,l-3),l+4)),I(0))
   val=s0*(mm*(al*es[l].i+be*es[j].i)+2*be*uc*mjm)
   derivative+=val*I(cand['unknowns'][j])
  mod_u+=w.normalized_legendre(l).scale(-derivative*H**l)
 zVi=V.r.scale(zc.i)+V.i.scale(zc.r)
 models['u']=clip(mod_u+P3*zVi.scale(be))
 report={'arithmetic':'outward 512-bit weighted Chebyshev algebra with full source corrections and moving-root uncertainty','H':H.dump(),'true_root_ball':h.dump(),'true_radial_projection_minus_one_upper':dnu.dump(),'complete_base_radial_correction_upper':wr.dump(),'current_full_source_columns':{},'frozen_model_source_columns':{},'source_column_difference_A_H':{},'all_geometry_columns_certified':False,'current_complete_DF_inverse_certified':False,'new_F_zero':False,'local_RH_action':'NONE','independent_audit':'NOT_RUN'}
 if a0.a_approx:
  report['refined_same_root']=newroot
  report['current_true_phase']=clip(Hc*m).dump()
 diff={}
 for k in columns:
  diff[k]=ub((columns[k]-models[k]).norm());report['current_full_source_columns'][k]=columns[k].dump();report['frozen_model_source_columns'][k]=models[k].dump();report['source_column_difference_A_H'][k]=diff[k].dump()
  print('COLUMN',k,'ACTUAL',columns[k].norm().approx(),'MODEL',models[k].norm().approx(),'DIFF',diff[k].approx(),'ERROR',I(columns[k].e,raw=True).approx(),flush=True)
 if a0.weight!='1':
  du=iv(old5['proposed_update_admissibility']['source_change_u_upper']);sol=old5['full_model_delta_source_scaled_and_u']
  dzx=iv(sol[0]).ab()/I('1e17');dzy=iv(sol[1]).ab()/I('1e17')
  action=ub(diff['u']*du+diff['Re_z']*dzx+diff['Im_z']*dzy);rho=I('1.002');tt=rho/(q*H);Cnorm=ub((2/(1-tt)+7)/(q*H**3))
  normact=ub(Cnorm*action)
  report['complete_source_part_mismatch_action_A_H']=action.dump();report['complete_source_part_mismatch_action_normalized_high_X_rho']=normact.dump()
  report['source_part_after_frozen_high_inverse']=ub(iv(old['full_high_pre_correction']['full_frozen_high_inverse_norm'])*normact).dump()
  print('SOURCE_PART_STEP_MISMATCH',action.approx(),normact.approx(),flush=True)
 (a0.out/'current_source_jacobian_certificate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
