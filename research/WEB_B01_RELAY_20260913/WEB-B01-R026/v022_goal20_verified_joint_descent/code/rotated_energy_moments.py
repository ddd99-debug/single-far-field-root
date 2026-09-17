from common import *
from fractions import Fraction
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92');H=I('9.92');s=I('1.003');dr=I('.0001');rlo=b-dr;N=192;Z=I(0);lam=1/(2*a)
mat=json.loads((RUN/'material_refined.json').read_text())
# P_n(cosh(2 log s)) has an exact positive Laurent expansion.
aa=[I(Fraction(math.comb(2*n,n),4**n)) for n in range(N)]
sp=[I(1)]
for n in range(2*N):sp.append(sp[-1]*s)
Pn=[];Tn=[];cheb=[]
for n in range(N):
 val=sum((aa[j]*aa[n-j]*(sp[2*(n-2*j)] if n>=2*j else 1/sp[2*(2*j-n)]) for j in range(n+1)),Z)
 assert val.lo>0
 Pn.append(val);Tn.append(ub(sp[n]*((2*n+1)/val).sqrt()));cheb.append(w.normalized_legendre(n).norm())
# For n>=1: a_n >=1/(2 sqrt(n)) => T_n<=2(n+1)^(3/4).
# a_n <=1/sqrt(3n+1) and positivity of Cheb coefficients =>
# ||P_n/H^n||_H <=2 sqrt(2)/[sqrt(3n+2)sqrt(1-H^-2)].
# Thus weighted operator tail is bounded by a concave fourth-moment sum.
res={'scope':'Entire layer-potential mode bounds using complex-rotation orthogonality; no PDE zero inferred','s':s.dump(),'H':H.dump(),'N':N,'radial_disk':dr.dump(),'positive_legendre_values':[x.dump() for x in Pn],'rotation_coefficient_factors':[x.dump() for x in Tn],'normalized_legendre_chebyshev_norms':[x.dump() for x in cheb],'families':{}}
for key in ('unit_parameter_family','full_parameter_family'):
 f=mat[key];d0,d1,d2=[iv(x) for x in f['family_d0_d1_d2']];Dp=a*(1+iv(f['normal_zeta'])).sqrt();Rb=a+d0;Rp=(d1+d2)/(2*s);ms=(s+1/s)/2;tt=H*Rb/(rlo*s);inv=iv(f['boundary_inverse']);terms=[]
 for n in range(N):
  hn=ar.expi(dr)*(cm(ar.pol(n,b))+dr*ar.expi(b+dr));jn=ar.expi(Rb*Rb/(2*(2*n+3)))
  ac=Rb*(n+Rb*Rb/(2*n+3))+lam*Rb*Dp+n*ms*Rp
  bc=Z if n==0 else I(2*n+1)/I(2*n-1)*s*Tn[n-1]*n*Rp
  terms.append(ub(hn*jn/(rlo*(2*n+1))*tt**n*(Tn[n]*ac+bc)))
 hn=ar.expi(dr)*(ar.expi(b*b/(N+1))+dr*ar.expi(b+dr));jn=ar.expi(Rb*Rb/(2*(2*N+3)))
 br=Rb/2+Rb**3/((2*N+1)*(2*N+3))+lam*Rb*Dp/(2*N+1)+ms*Rp/2+s*Rp*N/(2*N-1)
 tail=ub(hn*jn/rlo*br*4/(1-1/(H*H)).sqrt()*tt**N/(1-tt)*(N+1+tt/(1-tt)).sqrt().sqrt())
 total=ub(inv*(sum((x*y for x,y in zip(terms,cheb)),Z)+tail))
 res['families'][key]={'parameter_radius':f['parameter_radius'],'mode_ratio':tt.dump(),'density_inverse':inv.dump(),'weighted_legendre_mode_bounds_per_density':[x.dump() for x in terms],'full_Chebyshev_mode_tail_per_density':tail.dump(),'whole_Dirichlet_bound_A_H':total.dump()}
 print(key,'ENERGY_MAP',total.approx(),'OLD_MAP',iv(f['complete_Dirichlet_map']).approx(),flush=True)
r=ub(iv(mat['old_r0_bound'])+iv(mat['e1_bound'])+iv(mat['e2_bound'])+iv(mat['third_material_trace_remainder_r3']))
E1=iv(res['families']['unit_parameter_family']['whole_Dirichlet_bound_A_H']);ET=iv(res['families']['full_parameter_family']['whole_Dirichlet_bound_A_H']);T=iv(mat['full_parameter_family']['parameter_radius']);Vcor=ub(E1*iv(mat['e1_bound'])+ET*iv(mat['old_r0_bound'])/T)
rem=ub(iv(mat['V2_external_bound'])+ET*iv(mat['old_r0_bound'])/(T*T*(1-1/T))+ET*iv(mat['e1_bound'])/(T*(1-1/T))+E1*(iv(mat['e2_bound'])+iv(mat['third_material_trace_remainder_r3'])))
res['endpoint_inner_defect_upper']=r.dump();res['endpoint_full_correction_A_H']=ub(E1*r).dump();res['current_whole_step_Euler_derivative_error']=Vcor.dump();res['whole_joint_Euler_remainder']=rem.dump();res['new_F_zero']=False
print('ENDPOINT_CORR',(E1*r).approx(),'JOINT_REM',rem.approx(),flush=True)
(args.out/'rotated_energy_moments.json').write_text(json.dumps(res))
