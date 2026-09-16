"""Bounds for the constructively defined model step; no double-zero acceptance."""
from fractions import Fraction as F

def run(ar,cst,cand,cols,errs,sol,sharp,invG,raw,old3):
 I,S=ar.I,ar.SCALE;Z=I(0)
 def iv(x):return I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
 def ub(x):return I(x).upper()
 a,b,al,be,s0=[cst[k] for k in ['a','b','alpha','beta','s0']]
 rho=I('1.002');v=I('.1');scale=I('1e17');ucur=I(cand['unknowns'][64]);cabs=(ucur*ucur+v*v).sqrt()
 ep=ub(errs[3]+invG*sharp['whole_high_forcing_error']+(errs[0]*sol[0].ab()+errs[1]*sol[1].ab())/scale+errs[2]*sol[2].ab())
 mids=[ub(cols[n][3].ab()+(cols[n][0].ab()*sol[0].ab()+cols[n][1].ab()*sol[1].ab())/scale+cols[n][2].ab()*sol[2].ab()) for n in range(len(cols))]
 def sums(R):
  t=R/rho
  sums=[1/(1-t),t/(1-t)**2,t*(1+t)/(1-t)**3]
  return [ub(sum((m*n**j*R**n for n,m in enumerate(mids)),Z)+ep*sums[j]) for j in range(3)]
 ds=sums(I(1));dr=sums(I('1.001'))
 # n**0=1 includes the constant coefficient.
 cur=[ub(sum((I(x).ab()*n**j for n,x in enumerate(cand['unknowns'][:64])),Z)) for j in range(3)]
 d0,d1,d2=[cur[j]+ds[j] for j in range(3)]
 Rmin=a-d0;Rmax=a+d0;Astar=Rmax*(Rmax**2+d1**2).sqrt();pi=I(F(355,113));lam=1/(2*a)
 es=(pi*d1**2/4+Rmax*pi*pi*(d2+d1)/8)/Rmin**3+(d0+d1**2/(2*Rmin))/(2*a*Rmin)
 eta=ub(2*(Astar*(lam+es)+Astar/Rmin*es));assert eta.hi<S
 Binv=ub(2/(1-eta));delta=I('1e-6');gap=b-delta-Rmax
 E0=ub(Astar*((1+lam)/gap+1/gap**2));E1=ub(Astar*((1+lam)/gap+(3+lam)/gap**2+3/gap**3))
 disk=I('.01');rat=d0/disk;M=iv(old3['inner_radial_disk_majorant'])
 auxder=(-s0)*(1+cabs)
 M1=ub(auxder+sharp['step_data']['inner_nonaux_radial_derivative']+2*M/disk**2*d0/(1-rat)**3)
 phi3=ub((-s0)*d0+sharp['step_data']['phi3_circle_majorant']*rat**2/(1-rat))
 dz=ub((sol[0].ab()+sol[1].ab())/scale);du=sol[2].ab()
 rnew=ub(iv(old3['inner_full_trace_upper'])+M1*ds[0]+du*phi3+dz)
 dens=ub(Binv*rnew);W=ub(E0*dens);Wr=ub(E1*dens)
 Lu=(1+(ucur.ab()+du)/v)/(-al)
 b0=ub(Lu*(sharp['step_data']['outer_nonaux_value_bound']+dz+W))
 b1=ub(Lu*(sharp['step_data']['outer_nonaux_derivative_bound']+dz+Wr))
 endpoint=b*delta*(1-delta**2/6)/(b+delta)
 base_der=b*(1-delta**2/2)/(b+delta)-b*delta/(b-delta)**2
 legal=bool(b0.hi<endpoint.lo and (base_der-b1).lo>0)
 phase_upper=al*v+be*v*((I('1.545345')-ucur).ab()+du)
 assert phase_upper.hi<0
 assert legal, 'Proposed outer-root admissibility gate failed'
 for x,upper in zip(ds,['8.003630e-10','6.280821e-8','8.203816e-6']): assert x.hi<I(upper).lo
 assert eta.hi<I('0.821484').lo and Binv.hi<I('11.203427').lo
 assert dz.hi<I('3.439941e-29').lo
 assert (base_der-b1).lo>I('0.9999989').hi
 zlo=I(cand['unknowns'][65])/scale-dz
 assert zlo.lo>0
 print('STEP_C0_C1_C2',[x.approx() for x in ds], 'MODEL_SOURCE_Z_CHANGE',dz.approx(),flush=True)
 print('PROPOSED_INNER_INVERSE',eta.approx(),Binv.approx(),'NEW_INNER_DEFECT_BOUND',rnew.approx(),flush=True)
 print('PROPOSED_OUTER_ROOT_TEST',b0.approx(),endpoint.approx(),'DERIVATIVE',(base_der-b1).approx(),'LEGAL',legal,flush=True)
 return {'complete_coefficient_uncertainty_norm':ep.dump(),'inner_increment_real_C0_C1_C2':[x.dump() for x in ds],'inner_increment_complex_rotation_1_001_C0_C1_C2':[x.dump() for x in dr],'source_change_u_upper':du.dump(),'source_change_z_l1_upper':dz.dump(),'new_source_real_z_lower_bound':zlo.dump(),'new_phase_multiplier_real_upper':phase_upper.dump(),'inner_radius_lower_bound':Rmin.dump(),'new_full_layer_neumann_bound':eta.dump(),'new_full_layer_inverse_bound':Binv.dump(),'new_candidate_inner_defect_upper':rnew.dump(),'new_true_field_correction_C0_outer_bound':W.dump(),'new_true_field_correction_C1_outer_bound':Wr.dump(),'outer_root_phase_perturbation_bound':b0.dump(),'outer_root_endpoint_margin':(endpoint-b0).dump(),'outer_root_derivative_lower':(base_der-b1).dump(),'new_phase_root_in_original_real_tube_certified':legal,'new_inner_geometry_constructively_defined':True,'new_parameters_constructively_defined':True,'numerical_layer_integration_executed':False,'new_outer_complex_trace_zero_certified':False,'accepted_new_double_zero':False}
