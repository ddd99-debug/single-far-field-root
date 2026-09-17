from common import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92');H=I('9.92');J=6;Z=I(0)
ep=json.loads((RUN/'endpoint_candidate_root.json').read_text());em=json.loads((RUN/'rotated_energy_moments.json').read_text());arr=json.loads((RUN/'outer_arrays.json').read_text())
pp=lambda d:P(list(map(int,d['midpoint_integers'])),int(d['global_weighted_l1_error_integer']))
du,dx,dy=[iv(x) for x in ep['source_du_dx_dy']];un=u+du;p3=w.normalized_legendre(3).scale(H**3);Hc=P.scalar(alpha*v)+p3.scale(beta*v*(uc-un));Lu=(1+un.ab()/v)/(-alpha);Lq=1/v+beta*p3.norm()*Lu
qj=[pp(x) for x in ep['radial_jets']['balanced_q']];maj={k:iv(x) for k,x in arr['majorants'].items()};rad={k:I(x) for k,x in arr['majorant_radii'].items()};fac={'current':I(1),'b_inc':du.ab(),'plane':dx.ab()+dy.ab(),'V':I(1),'Q':I(1)}
def d_tail(rr):
 return ub(sum((fac[n]*maj[n]/rad[n]*(rr/rad[n])**J*((J+1)-J*rr/rad[n])/(1-rr/rad[n])**2 for n in fac),Z))
M=iv(em['endpoint_full_correction_A_H']);disk=I('.0001');ball=I('1e-7');lp=iv(ep['candidate_root_lipschitz']);hcand=iv(ep['candidate_root_norm']);dercor=ub(Lu*M/disk/(1-ball/disk)**2);ltrue=ub(lp+dercor);assert ltrue.hi<I('.01').lo
ps0=pp(ep['radial_jets']['p'][0]).norm();assert (ps0+Lu*M/(1-ball/disk)+ltrue*ball).hi<ball.lo
shift=ub(Lu*M/(1-ball/disk)/(1-lp));htrue=ub(hcand+shift);assert htrue.hi<ball.lo
qder=ub(sum((j*qj[j].norm()*htrue**(j-1) for j in range(1,J+1)),Z)+Lq*d_tail(htrue))
qerror=ub(qder*shift+Lq*M/(1-htrue/disk));gerror=ub(Hc.norm()*qerror)
g=pp(ep['candidate_phase_g']);centernorm=I(sum(abs(x) for x in g.a),raw=True);radius=I(g.e,raw=True)+gerror
newlo=centernorm-radius;newhi=centernorm+radius;assert newlo.lo>0
# Same fixed gamma_c and same A_H norm, old true phase has a full original ball.
jc=json.loads((D/'run1/jac_H/current_source_jacobian_certificate.json').read_text());og=jc['current_true_phase'];H0=iv(og['H']);t=I(1);ratio=H/H0;aa=[];ee=int(og['global_weighted_l1_error_integer'])
for a0 in og['midpoint_integers']:
 x=I(int(a0),raw=True)*t;m=(x.lo+x.hi)//2;aa.append(m);ee+=max(m-x.lo,x.hi-m);t=t*ratio
old=P(aa,ee);onorm=I(sum(map(abs,old.a)),raw=True);olo=onorm-I(old.e,raw=True);ohi=onorm+I(old.e,raw=True);assert olo.lo>0
contract=ub(newhi/olo);assert contract.hi<I(1).lo
# Explicit rational witness gates used below; decimals are not proof inputs.
res={'scope':'True endpoint entire reduced phase after full inner correction and complete outer root; nonzero but strict one-step residual decrease, not an infinite-iteration theorem','H':H.dump(),'same_fixed_phase_multiplier':True,'endpoint_current_complete_Dirichlet_correction':M.dump(),'endpoint_actual_root_lipschitz':ltrue.dump(),'endpoint_actual_root_norm':htrue.dump(),'actual_minus_finite_root_bound':shift.dump(),'balanced_phase_derivative_on_root_tube':qder.dump(),'balanced_phase_full_inner_correction_error':qerror.dump(),'full_true_phase_error_from_candidate':gerror.dump(),'old_phase_full_polynomial_ball':old.dump(),'old_full_phase_norm_lower':olo.dump(),'old_full_phase_norm_upper':ohi.dump(),'new_full_phase_norm_lower':newlo.dump(),'new_full_phase_norm_upper':newhi.dump(),'rigorous_full_phase_norm_ratio_upper':contract.dump(),'new_actual_inner_trace':'EXACT_ZERO','new_actual_outer_trace':'PROVED_NONZERO','one_step_decrease_certified':True,'repeated_iteration_contraction_certified':False,'all_c_fin_zero':False,'pure_plane_wave_terminal':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE','input_sha256':{p.name:fhash(p) for p in [RUN/'endpoint_candidate_root.json',RUN/'rotated_energy_moments.json',D/'run1/jac_H/current_source_jacobian_certificate.json']}}
print('OLD_TRUE_G_NORM',olo.approx(),ohi.approx(),flush=True);print('NEW_TRUE_G_NORM',newlo.approx(),newhi.approx(),flush=True);print('RATIO',contract.approx(),'INNER_EFFECT',gerror.approx(),'ROOT',htrue.approx(),flush=True)
(args.out/'true_endpoint_certificate.json').write_text(json.dumps(res))
