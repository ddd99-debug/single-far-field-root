from common import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(exist_ok=True,parents=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('1.003');ss=I('1.003');rho=I('1.0033')
sp=V/'run1/reconstruction_refined/joint_step_reconstruction.json';step=json.loads(sp.read_text());mat=json.loads((V/'run1/joint_material/joint_material_certificate.json').read_text());ks=[iv(x) for x in step['geometry_coefficient_intervals']];kerr=iv(step['geometry_entire_error_Xrho']);du,dx,dy=[iv(x) for x in step['source_step_du_dx_dy']];dz=C(dx,dy)
k=P()
for n,x in enumerate(ks):k=k+w.normalized_legendre(n).scale(x*ss**n)
k=k.add_error(kerr/(1-ss/rho))
def cp(name):return read_cp(json.loads((V/f'run1/joint_material/composed_{name}.json').read_text()))
Ur,Urr,V0,Vr,Br,Pr,Q0=[cp(s) for s in ['U_1','U_2','V_0','V_1','B_1','P_1','V2_0']]
fc=json.loads((D/'run1/source_fields/source_fields_certificate.json').read_text());rb=iv(fc['b_inc']['inner_rotated_full_trace_upper']);rp=iv(fc['plane']['inner_rotated_full_trace_upper']);rot=(1+ss/I('1.02'))/(1-ss/I('1.02'))
e1=(V0+Ur.mul(k)).add_error(rot*(du.ab()*rb+cm(dz)*rp))
e2=Q0+(Vr+cscale(Br,C(du))+cscale(Pr,dz)).mul(k)+cscale(Urr.mul(k*k),C(I('0.5')))
# Old family and complete third-order remainder remain valid: the new step enclosure is a subset.
oldstep=json.loads((V/'run1/reconstruction/joint_step_reconstruction.json').read_text())
for old,new in zip(oldstep['geometry_coefficient_intervals'],step['geometry_coefficient_intervals']):
 assert iv(old).lo<=iv(new).lo<=iv(new).hi<=iv(old).hi
for old,new in zip(oldstep['source_step_du_dx_dy'],step['source_step_du_dx_dy']):assert iv(old).lo<=iv(new).lo<=iv(new).hi<=iv(old).hi
E=iv(mat['full_parameter_family']['complete_Dirichlet_map']);E1=iv(mat['unit_parameter_family']['complete_Dirichlet_map']);T=I(1024);r0=iv(mat['old_r0_bound']);r3=iv(mat['third_material_trace_remainder_r3']);Qext=iv(mat['V2_external_bound'])
rem=ub(Qext+E*r0/(T*T*(1-1/T))+E*e1.norm()/(T*(1-1/T))+E1*(e2.norm()+r3))
mat.update({'refined_step_source':fhash(sp),'geometry_in_A_s':k.dump(),'e1_real':e1.r.dump(),'e1_imag':e1.i.dump(),'e2_real':e2.r.dump(),'e2_imag':e2.i.dump(),'e1_bound':e1.norm().dump(),'e2_bound':e2.norm().dump(),'joint_source_du_dx_dy':[x.dump() for x in (du,dx,dy)],'complete_joint_Euler_Taylor_remainder':rem.dump(),'refinement_is_same_exact_step':True})
(args.out/'material_refined.json').write_text(json.dumps(mat,indent=2));print('E1',e1.norm().approx(),'E2',e2.norm().approx(),'REM',rem.approx(),flush=True)
