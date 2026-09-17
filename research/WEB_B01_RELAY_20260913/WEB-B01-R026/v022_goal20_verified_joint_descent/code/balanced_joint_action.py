from common import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92');H=I('9.92');J=6;Z=I(0);disk=I('.0001');cap=900
mat=json.loads((RUN/'material_refined.json').read_text());en=json.loads((RUN/'rotated_energy_moments.json').read_text());da=json.loads((RUN/'outer_arrays.json').read_text());jc=json.loads((D/'run1/jac_H/current_source_jacobian_certificate.json').read_text());ep=json.loads((RUN/'true_endpoint_certificate.json').read_text())
xs={k:[read_cp(x) for x in v0] for k,v0 in da['arrays'].items()};maj={k:iv(x) for k,x in da['majorants'].items()};rad={k:I(x) for k,x in da['majorant_radii'].items()};du,dx,dy=[iv(x) for x in mat['joint_source_du_dx_dy']];dz=C(dx,dy);un=u+du
U=xs['current'];A1=[xs['V'][j]+cscale(xs['b_inc'][j],C(du))+cscale(xs['plane'][j],dz) for j in range(J+1)];p3=w.normalized_legendre(3).scale(H**3)
Pu=lambda x:(x.r-x.i.scale(u/v)).scale(1/alpha)
Qu=lambda x:x.i.scale(1/v)-p3*Pu(x).scale(beta)
Lu=(1+u.ab()/v)/(-alpha);Lunew=(1+u.ab()/v+du.ab()/v)/(-alpha);Lq=1/v+beta*p3.norm()*Lu;Lqnew=1/v+beta*p3.norm()*Lunew
N0=[Pu(x) for x in U];N1=[Pu(A1[j])-U[j].i.scale(du/(alpha*v)) for j in range(J+1)]
M0=[Qu(x) for x in U];M1=[Qu(A1[j])+p3*U[j].i.scale(beta*du/(alpha*v)) for j in range(J+1)]
errU=iv(jc['refined_same_root']['current_base_field_correction_A_H']);errV=iv(en['current_whole_step_Euler_derivative_error']);rem=iv(en['whole_joint_Euler_remainder'])
facV={'V':I(1),'b_inc':du.ab(),'plane':cm(dz)}
def scalar_tail(fac,rr,m):
 out=Z
 for n,f in fac.items():
  r=rad[n];x=rr/r;MM=f*maj[n]
  if m==0:t=MM*x**(J+1)/(1-x)
  elif m==1:t=MM/r*x**J*((J+1)-J*x)/(1-x)**2
  elif m==2:t=MM/r**2*x**(J-1)*((J+1)*J/(1-x)+2*(J+1)*x/(1-x)**2+2*x*x/(1-x)**3)
  else:raise ValueError
  out+=t
 return ub(out)
def corr(M,r,rr,m):return M*math.factorial(m)/r**m/(1-rr/r)**(m+1)
def eu(rr,m):return ub(scalar_tail({'current':I(1)},rr,m)+corr(errU,I('.01'),rr,m))
def ev(rr,m):return ub(scalar_tail(facV,rr,m)+corr(errV,disk,rr,m))
def erN0(rr,m):return Lu*eu(rr,m)
def erN1(rr,m):return Lu*ev(rr,m)+du.ab()/((-alpha)*v)*eu(rr,m)
def erM0(rr,m):return Lq*eu(rr,m)
def erM1(rr,m):return Lq*ev(rr,m)+beta*p3.norm()*du.ab()/((-alpha)*v)*eu(rr,m)
def bound(pol,err,rr,m):return ub(sum((pol[j].norm()*(math.factorial(j)//math.factorial(j-m))*rr**(j-m) for j in range(m,J+1)),Z)+err(rr,m))
def vi(rr,m):return bound([x.i for x in A1],ev,rr,m)
def n2(rr,m):return ub(Lunew*corr(rem,disk,rr,m)+du.ab()/((-alpha)*v)*vi(rr,m))
def m2(rr,m):return ub(Lqnew*corr(rem,disk,rr,m)+beta*p3.norm()*du.ab()/((-alpha)*v)*vi(rr,m))
def from_dump(x):return P(list(map(int,x['midpoint_integers'])),int(x['global_weighted_l1_error_integer']))
def lower_weight(x,H0):
 fac=I(1);rat=H/H0;out=[];e=x.e
 for a0 in x.a:
  a1=I(a0,raw=True)*fac;mm=(a1.lo+a1.hi)//2;out.append(mm);e+=max(mm-a1.lo,a1.hi-mm);fac*=rat
 return P(out,e)
rinfo=jc['refined_same_root'];h=lower_weight(from_dump(rinfo['candidate_center']),I('9.95')).add_error(iv(rinfo['candidate_error'])+iv(rinfo['actual_shift_upper']));h0=h.norm()
def comp(pol,er,h,m=0):
 xx=[pol[j].scale(math.factorial(j)//math.factorial(j-m)) for j in range(m,J+1)];out=xx[-1]
 for x in reversed(xx[:-1]):out=(out*h+x).crop(cap)
 return out.add_error(er(h.norm(),m))
nu=iv(jc['true_radial_projection_minus_one_upper']);inv0=ub(1/(1-nu));ball=I('1e-7');rr=h0+ball
n1zero=comp(N1,erN1,h).norm();n20=n2(h0,0);lip=ub(inv0*(bound(N0,erN0,rr,2)*ball+bound(N1,erN1,rr,1)+n2(rr,1)))
assert lip.hi<I('.01').lo;assert (inv0*(n1zero+n20)+lip*ball).hi<ball.lo
move=ub(inv0*(n1zero+n20)/(1-lip));rr=h0+move
rootrem=ub(inv0*(bound(N0,erN0,rr,2)*move**2/2+bound(N1,erN1,rr,1)*move+n2(rr,0)))
mrem=ub(bound(M0,erM0,h0,1)*rootrem+bound(M0,erM0,rr,2)*move**2/2+bound(M1,erM1,rr,1)*move+m2(rr,0))
mchange=ub(bound(M0,erM0,rr,1)*move+bound(M1,erM1,rr,0)+m2(rr,0))
Hc=P.scalar(alpha*v)+p3.scale(beta*v*(uc-u));dH=p3.scale(-beta*v*du)
gr=ub(Hc.norm()*mrem+dH.norm()*mchange)
print('BALANCED_MOVE',move.approx(),'ROOTREM',rootrem.approx(),'JOINT_PHASE_REM',gr.approx(),flush=True)
# Complete current action on the ENTIRE exact step (not a new column model).
dpol=comp(N0,erN0,h,1);ne=P.scalar(1)-dpol;ne_norm=ne.norm();assert ne_norm.hi<I('.01').lo
power=P.scalar(1);dinv=P.scalar(1)
for j in range(1,8):power=(power*ne).crop(cap);dinv=(dinv+power).crop(cap)
dinv=dinv.add_error(ne_norm**8/(1-ne_norm))
slin=-(dinv*comp(N1,erN1,h)).crop(cap)
mdot=comp(M1,erM1,h)+(comp(M0,erM0,h,1)*slin).crop(cap)
md0=comp(M0,erM0,h)
gdot=(Hc*mdot+dH*md0).crop(cap)
gold=from_dump(ep['old_phase_full_polynomial_ball']);act=gold+gdot
# Remove the LEGENDRE constant, not the Chebyshev constant. Exact average T_n=1/(1-n^2) for n even.
mean=I(0);powH=I(1)
for n,a0 in enumerate(act.a):
 if n%2==0:mean+=I(a0,raw=True)/(powH*(1-n*n))
 powH*=H
mean=I(mean.lo-act.e,mean.hi+act.e,raw=True)
pos=act-P.scalar(mean);lo=I(sum(map(abs,pos.a))-pos.e,raw=True);hi=pos.norm()
print('WHOLE_ACTION_ERROR',lo.approx(),hi.approx(),'VS_REMAINDER',gr.approx(),flush=True)
res={'scope':'Full current reduced derivative on the entire previously defined rank-one step, and balanced joint remainder; no complete derivative inverse or zero accepted','H':H.dump(),'input_step_is_same_exact_operator_step':True,'current_root':h.dump(),'root_derivative_inverse_polynomial':dinv.dump(),'complete_linear_root_velocity':slin.dump(),'current_true_m_polynomial_ball':md0.dump(),'complete_current_phase_derivative_on_step':gdot.dump(),'complete_positive_remaining_geometry_action':pos.dump(),'remaining_geometry_action_A_H_lower':lo.dump(),'remaining_geometry_action_A_H_upper':hi.dump(),'joint_root_displacement_bound':move.dump(),'joint_root_lipschitz':lip.dump(),'joint_root_linearization_remainder':rootrem.dump(),'balanced_m_remainder':mrem.dump(),'balanced_m_change':mchange.dump(),'whole_joint_phase_Taylor_remainder_A_H':gr.dump(),'whole_positive_phase_remainder_A_H':ub(2*gr).dump(),'geometry_action_cannot_be_cancelled_by_certified_joint_remainder':lo.lo>(2*gr).hi,'old_full_phase_norm_lower':ep['old_full_phase_norm_lower'],'repeated_iteration_contraction_certified':False,'all_c_fin_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
(args.out/'whole_step_action_certificate.json').write_text(json.dumps(res))
